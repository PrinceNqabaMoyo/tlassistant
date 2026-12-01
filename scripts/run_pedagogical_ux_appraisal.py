#!/usr/bin/env python3
"""Automated 3-Layer 9-Subject Pedagogical & UX Appraisal Engine (`MAS-14`).

Audits all 9 subjects and 30 Grade×Subject tracks (all 476 curriculum topics in
`caps_term_registry_data.json`) across:
  - Layer 1: Universal Single-Entity Coherence, Render Hygiene & Grading Round-Trip
  - Layer 2: 9 Subject-Specific Pedagogical Demand Profiles
  - Layer 3: 3-Stage Guidance Fading (`scaffold` -> `practice` -> `assessment`) & SimuLearn Readiness

Outputs machine-generated JSON evidence to `reports/data/pedagogical_ux_appraisal_report.json`.
Exits 0 when 0 violations remain (`--strict`), or 1 if any defect is detected.
"""
from __future__ import annotations

import argparse
import inspect
import json
import re
import sys
import time
from collections import defaultdict
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "caps-ai-backend"))

import asyncio
from app.services.bkt_dossier_service import (  # noqa: E402
    _extract_worked_solution,
    _normalize_question_for_grading,
    build_canonical_answer,
)
from app.services.caps_term_curriculum_registry import _ALL_TOPIC_RECORDS  # noqa: E402
from app.services.evaluation_service import grade_submission  # noqa: E402
from app.services.generator_registry import generate_variant  # noqa: E402

BANNED_META_RE = re.compile(
    r"\b(according to caps|according to the atp|dbe requirements|curriculum and assessment policy)\b",
    re.IGNORECASE,
)
RAW_CELL_COORD_RE = re.compile(r"\(r\d+_c\d+\)|\br\d+_c\d+\b")
BACKTICK_MARK_BADGE_RE = re.compile(r"`\[\d*[MCAmca][^\]]*\]`")
DIAGRAM_LEAK_RE = re.compile(r">\s*DIAGRAM\s*\[", re.IGNORECASE)


def _extract_prompt(q: Dict[str, Any]) -> str:
    return str(
        q.get("prompt")
        or q.get("question_text")
        or q.get("question")
        or q.get("instruction")
        or q.get("prompt_latex")
        or ""
    ).strip()


def _extract_worked(q: Dict[str, Any]) -> str:
    return _extract_worked_solution(q)


def _has_valid_3tier_hints(q: Dict[str, Any]) -> bool:
    h = q.get("hints")
    if isinstance(h, dict):
        t1 = str(h.get("tier_1") or h.get("tier1") or "").strip()
        t2 = str(h.get("tier_2") or h.get("tier2") or "").strip()
        t3 = str(h.get("tier_3") or h.get("tier3") or "").strip()
        return bool(t1 and t2 and t3)
    if isinstance(h, list) and len(h) >= 3:
        return all(bool(str(x).strip()) for x in h[:3])
    return False


def _is_simulearn_ready(q: Dict[str, Any]) -> bool:
    j_obj = q.get("journal") if isinstance(q.get("journal"), dict) else {}
    ts_obj = q.get("table_schema") if isinstance(q.get("table_schema"), dict) else {}
    rows = q.get("rows") or j_obj.get("rows") or ts_obj.get("rows")
    cmap = q.get("correct_map") or j_obj.get("correct_map")
    if isinstance(rows, list) and len(rows) > 0 and isinstance(cmap, dict) and len(cmap) > 0:
        return True
    cs = q.get("canonical_solution")
    steps = cs.get("steps") if isinstance(cs, dict) else None
    if isinstance(steps, list) and len(steps) > 0:
        return True
    if _extract_worked(q) or _has_valid_3tier_hints(q):
        return True
    return False


def _grade_roundtrip_ok(q: Dict[str, Any], subject: str) -> Tuple[bool, str]:
    ans = build_canonical_answer(q)
    q_copy, q_id, clean_ans = _normalize_question_for_grading(q, ans)
    report = asyncio.run(grade_submission([q_copy], {q_id: clean_ans}))
    res = (report.get("results") or {}).get(q_id) or {}
    total_marks = float(q.get("marks") or ((q.get("marking_schema") or {}) if isinstance(q.get("marking_schema"), dict) else {}).get("total_marks") or 1)
    score = float(res.get("score", 0))
    max_score = float(res.get("max_score", total_marks) or total_marks)
    is_corr = bool(res.get("is_correct", score >= max_score))
    if is_corr or (max_score > 0 and score >= max_score * 0.99):
        return True, "ok"
    return False, f"canonical answer scored {score}/{max_score} (is_correct={is_corr})"


def audit_question(
    q: Dict[str, Any],
    subject: str,
    grade: str,
    topic: str,
    stage: str,
) -> List[str]:
    errs: List[str] = []
    prompt = _extract_prompt(q)
    worked = _extract_worked(q)
    j_obj = q.get("journal") if isinstance(q.get("journal"), dict) else {}
    t_fields = j_obj.get("title_fields") if isinstance(j_obj.get("title_fields"), list) else []
    first_tf = t_fields[0] if (t_fields and isinstance(t_fields[0], dict)) else {}
    title = str(q.get("title") or first_tf.get("value", "") or "")
    d_spec = q.get("diagram_spec") if isinstance(q.get("diagram_spec"), dict) else {}
    svg = str(d_spec.get("svg") or "")
    blob = f"{title}\n{prompt}\n{worked}"

    # --- LAYER 1: Universal Hygiene, Anti-Leak & Coherence ---
    if len(prompt) < 12:
        errs.append("Prompt is empty or shorter than 12 characters")
    if RAW_CELL_COORD_RE.search(prompt) or RAW_CELL_COORD_RE.search(worked):
        errs.append("Raw cell coordinate token (e.g. r0_c2) leaked in prompt or worked_solution")
    if "Source Extract Figure" in blob or "Source Extract Figure" in svg:
        errs.append("Synthetic 'Source Extract Figure' placeholder leaked")
    if "AFS EXTRACT" in blob or "AFS EXTRACT" in svg:
        errs.append("Non-standard 'AFS EXTRACT' heading leaked")
    if "%%" in prompt or "%%" in worked:
        errs.append("Double percent '%%' formatting leak in prompt or worked_solution")
    if BACKTICK_MARK_BADGE_RE.search(worked):
        errs.append("Backtick-wrapped mark badge (e.g. `[1A]`) leaked in worked_solution")
    if worked.count("Memorandum & Worked Solution") > 1:
        errs.append("Duplicate 'Memorandum & Worked Solution' header in worked_solution")
    if BANNED_META_RE.search(blob):
        errs.append("Banned meta-curriculum phrase (Rule 26b) in prompt or worked_solution")
    if DIAGRAM_LEAK_RE.search(prompt):
        errs.append("Raw >DIAGRAM[...] description leaked into prompt (Rule 0d-14.4)")
    if re.search(r"\bNaN\b|\[object Object\]|:\s*undefined\b|=\s*undefined\b", f"{prompt}\n{worked}"):
        errs.append("Serialization token ('NaN', '[object Object]', or '= undefined') leaked in prompt/worked_solution")

    # 3-Tier Hints & SimuLearn Contract
    if not _has_valid_3tier_hints(q):
        errs.append("Missing complete 3-tier deterministic hints (tier_1, tier_2, tier_3)")
    if not _is_simulearn_ready(q):
        errs.append("Question lacks SimuLearn replay data (no table map, canonical steps, or worked solution)")

    # --- LAYER 2: Subject-Specific Pedagogical Demand Profiles ---
    subj_low = subject.lower()
    gr_int = int("".join(ch for ch in str(grade) if ch.isdigit()) or "10")

    if subj_low == "accounting":
        if gr_int == 10:
            for corp_tok in ("& Partners", "& Associates", " (Pty) Ltd", " Pty Ltd", " Ltd"):
                if corp_tok in blob:
                    errs.append(f"Grade 10 Sole Trader legal-entity violation: '{corp_tok}' found")
        if "vat" in topic.lower() and "registration" in str(q.get("subskill") or "").lower():
            if "Acid-Test Ratio" in blob or "Gross Profit on Sales" in blob:
                errs.append("Cross-topic chimera: Financial ratios grafted onto VAT registration subskill")
        rows = q.get("rows") or (q.get("journal") or {}).get("rows")
        if isinstance(rows, list) and rows:
            cmap = q.get("correct_map") or (q.get("journal") or {}).get("correct_map") or {}
            if not cmap:
                errs.append("Accounting ledger question has rows but empty correct_map")

    elif "business" in subj_low:
        if len(prompt) < 25:
            errs.append("Business Studies scenario prompt too short (<25 chars)")
        has_eval_schema = bool(
            q.get("options")
            or q.get("marking_schema")
            or q.get("content_rubric")
            or q.get("marking_points")
            or q.get("expected_answer")
            or q.get("model_answer")
        )
        if not has_eval_schema:
            errs.append("Business Studies question lacks rubric/marking_schema/options")

    elif subj_low in ("mathematics", "technical mathematics"):
        if subj_low == "mathematics" and gr_int < 12 and "argand" in blob.lower():
            errs.append("Matric Argand plane leaked into Grade < 12 Mathematics")
        cs = q.get("canonical_solution")
        has_cs = bool(cs.get("steps")) if isinstance(cs, dict) else bool(cs)
        if not worked and not has_cs:
            errs.append(f"{subject} question missing step-by-step worked solution")

    elif "literacy" in subj_low:
        if len(prompt) < 25:
            errs.append("Mathematical Literacy contextual prompt too short (<25 chars)")

    elif "sciences" in subj_low:
        if not worked:
            errs.append(f"{subject} question missing worked solution / scientific explanation")

    # Canonical Answer -> Evaluation Service Round-Trip (checked on practice sample)
    if stage == "practice":
        ok_grade, msg = _grade_roundtrip_ok(q, subject)
        if not ok_grade:
            errs.append(f"Evaluation round-trip failed: {msg}")

    return errs


def main() -> int:
    parser = argparse.ArgumentParser(description="Run 9-Subject Pedagogical & UX Appraisal Engine")
    parser.add_argument("--strict", action="store_true", help="Exit 1 on any violation")
    args = parser.parse_args()

    t0 = time.time()
    records = list(_ALL_TOPIC_RECORDS)
    tracks_seen = set()
    subjects_seen = set()
    violations: List[Dict[str, Any]] = []
    per_subject_counts: Dict[str, Dict[str, int]] = defaultdict(lambda: {"topics": 0, "questions": 0, "violations": 0})

    for idx, rec in enumerate(records):
        subject = str(rec["subject"])
        grade = str(rec["grade"])
        topic = str(rec["name"])
        tracks_seen.add((subject, grade))
        subjects_seen.add(subject)
        per_subject_counts[subject]["topics"] += 1

        # Test practice across 2 seeds on EVERY topic, plus scaffold & assessment stage checks on first topic of each track
        is_track_anchor = per_subject_counts[subject]["topics"] <= 2
        stage_seeds = [("practice", 101), ("practice", 102)]
        if is_track_anchor:
            stage_seeds.extend([("scaffold", 101), ("assessment", 101)])

        stage_qs: Dict[str, Dict[str, Any]] = {}
        for stage, seed in stage_seeds:
            try:
                qs = generate_variant(
                    topic=topic,
                    grade=grade,
                    subject=subject,
                    seed=seed,
                    count=1,
                    extra_config={"stage": stage},
                )
            except Exception as exc:
                violations.append({
                    "subject": subject,
                    "grade": grade,
                    "topic": topic,
                    "stage": stage,
                    "seed": seed,
                    "errors": [f"Generator exception: {exc}"],
                })
                per_subject_counts[subject]["violations"] += 1
                continue

            if not qs:
                violations.append({
                    "subject": subject,
                    "grade": grade,
                    "topic": topic,
                    "stage": stage,
                    "seed": seed,
                    "errors": ["Generator returned empty list"],
                })
                per_subject_counts[subject]["violations"] += 1
                continue

            q0 = qs[0]
            stage_qs[stage] = q0
            per_subject_counts[subject]["questions"] += 1
            q_errs = audit_question(q0, subject=subject, grade=grade, topic=topic, stage=stage)
            if q_errs:
                violations.append({
                    "subject": subject,
                    "grade": grade,
                    "topic": topic,
                    "stage": stage,
                    "seed": seed,
                    "subskill": q0.get("subskill"),
                    "errors": q_errs,
                })
                per_subject_counts[subject]["violations"] += len(q_errs)

        # Layer 3 Stage Differentiation Check on Accounting journal anchors
        if is_track_anchor and subject == "Accounting" and "scaffold" in stage_qs and "assessment" in stage_qs:
            r_scaf = len(stage_qs["scaffold"].get("rows") or [])
            r_exam = len(stage_qs["assessment"].get("rows") or [])
            if r_scaf > 0 and r_exam > 0 and r_exam < r_scaf:
                violations.append({
                    "subject": subject,
                    "grade": grade,
                    "topic": topic,
                    "stage": "scaffold->assessment",
                    "seed": 101,
                    "errors": [f"Exam rows ({r_exam}) fewer than Guided rows ({r_scaf})"],
                })
                per_subject_counts[subject]["violations"] += 1

    elapsed = round(time.time() - t0, 2)
    out_dir = ROOT / "reports" / "data"
    out_dir.mkdir(parents=True, exist_ok=True)
    report_path = out_dir / "pedagogical_ux_appraisal_report.json"

    report = {
        "timestamp_epoch": int(time.time()),
        "elapsed_seconds": elapsed,
        "subjects_audited": len(subjects_seen),
        "tracks_audited": len(tracks_seen),
        "topics_audited": len(records),
        "total_questions_audited": sum(v["questions"] for v in per_subject_counts.values()),
        "total_violation_records": len(violations),
        "per_subject": dict(per_subject_counts),
        "violations": violations[:100],
    }
    report_path.write_text(json.dumps(report, indent=2), encoding="utf-8")

    print(
        f"[APPRAISAL] Audited {len(subjects_seen)} subjects, {len(tracks_seen)} tracks, "
        f"{len(records)} topics ({report['total_questions_audited']} questions) in {elapsed}s — "
        f"violations={len(violations)}"
    )
    if violations:
        for v in violations[:15]:
            print(f"  [X] Gr{v['grade']} {v['subject']} | {v['topic']} ({v['stage']} s={v['seed']}): {v['errors']}")
        if args.strict:
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

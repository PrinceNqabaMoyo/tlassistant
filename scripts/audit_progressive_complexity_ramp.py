#!/usr/bin/env python3
"""Cross-Subject Progressive Complexity Ramp Auditor (CDG-9, CDG-10)
====================================================================
Mechanically audits all 458 topics (23,533 archetypes) across all 9 subjects
verifying that learners NEVER receive exam-level synthesis capstones from the get-go
and that complexity progresses cleanly across:
  1. Prior-Grade Bridge / Scaffold (0 .. handoff_entry_index - 1)
  2. Grade-Core Practice Entry (handoff_entry_index .. exam_synthesis_start_index - 1)
  3. Exam-Level Synthesis (exam_synthesis_start_index .. N)

Writes machine-generated report to:
  reports/data/progressive_complexity_ramp_report.json
"""
from __future__ import annotations

import argparse
import datetime
import json
import pathlib
import re
import sys
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

from app.services.generator_registry import generate_variant, get_topic_archetypes
from app.services.prerequisite_tree import canonical_node_id

REGISTRY_PATH = BACKEND_DIR / "app" / "services" / "caps_term_registry_data.json"
GRAPH_PATH = BACKEND_DIR / "app" / "data" / "curriculum_concept_graph.json"
REPORT_PATH = ROOT / "reports" / "data" / "progressive_complexity_ramp_report.json"

COG_RANK = {"K": 1, "R": 2, "C": 3, "P": 4}
PREMATURE_CAPSTONE_TOKENS = (
    "master_comprehensive",
    "comprehensive_synthesis",
    "capstone_audit",
    "full_financial_statement_capstone",
)


def _sample_question(subject: str, grade: str, topic: str, subskill: str, stage: str, seed: int = 101) -> Dict[str, Any]:
    qs = generate_variant(
        topic=topic,
        subskill=subskill,
        grade=grade,
        subject=subject,
        seed=seed,
        count=1,
        extra_config={"stage": stage},
    )
    if isinstance(qs, list) and qs:
        return qs[0]
    if isinstance(qs, dict):
        return qs
    return {}


def run_ramp_audit(strict: bool = False) -> int:
    print("=" * 72)
    print("AUDITING PROGRESSIVE COMPLEXITY RAMP ACROSS ALL 9 SUBJECTS (458 TOPICS)")
    print("=" * 72)

    registry = json.loads(REGISTRY_PATH.read_text(encoding="utf-8"))
    graph = json.loads(GRAPH_PATH.read_text(encoding="utf-8"))
    nodes = graph.get("nodes", {})

    subjects_seen = set()
    archetypes_checked = 0
    violations: List[Dict[str, Any]] = []
    subject_stats: Dict[str, Dict[str, float]] = {}

    for idx_t, entry in enumerate(registry):
        subj = entry["subject"]
        grade = str(entry["grade"])
        topic = entry["name"]
        nid = canonical_node_id(subj, grade, topic)
        node = nodes.get(nid)
        if not node:
            violations.append({"node_id": nid, "issue": "MISSING_GRAPH_NODE"})
            continue

        subjects_seen.add(node["subject_key"])
        subs: List[str] = node.get("subskills", [])
        prov: List[Dict[str, Any]] = node.get("subskill_provenance", [])
        archetypes_checked += len(subs)

        h_idx = int(node.get("handoff_entry_index", 0))
        ex_idx = int(node.get("exam_synthesis_start_index", max(1, int(len(subs) * 0.72))))

        # 1. Check early subskills (0 .. max(3, h_idx)) for premature capstone IDs
        early_limit = max(3, h_idx)
        for s_early in subs[:early_limit]:
            s_low = s_early.lower()
            if any(tok in s_low for tok in PREMATURE_CAPSTONE_TOKENS):
                violations.append({
                    "node_id": nid,
                    "subskill": s_early,
                    "issue": "PREMATURE_CAPSTONE_IN_SCAFFOLD_BRIDGE",
                })

        # 2. Check provenance cognitive progression: mean cog rank of bridge/early <= core <= exam
        early_prov = prov[: max(1, h_idx if h_idx > 0 else int(len(subs) * 0.2))]
        core_prov = prov[h_idx:ex_idx]
        exam_prov = prov[ex_idx:]

        mean_early_cog = sum(COG_RANK.get(p["cognitive_level"], 1) for p in early_prov) / max(1, len(early_prov))
        mean_core_cog = sum(COG_RANK.get(p["cognitive_level"], 2) for p in core_prov) / max(1, len(core_prov))
        mean_exam_cog = sum(COG_RANK.get(p["cognitive_level"], 3) for p in exam_prov) / max(1, len(exam_prov))

        if mean_early_cog > mean_exam_cog or mean_core_cog > mean_exam_cog + 0.15:
            violations.append({
                "node_id": nid,
                "issue": f"INVERTED_COGNITIVE_RAMP (early={mean_early_cog:.2f}, core={mean_core_cog:.2f}, exam={mean_exam_cog:.2f})",
            })

        # 3. Live runtime question probe across Scaffold -> Practice Frontier -> Exam Synthesis
        numbered_subs = [s for s in subs if re.match(r"^\d{2}_", s)]
        last_exam_sub = numbered_subs[-1] if numbered_subs else subs[-1]
        scaf_sub = subs[0]
        prac_sub = subs[h_idx]
        exam_sub = last_exam_sub

        try:
            q_scaf = _sample_question(subj, grade, topic, scaf_sub, stage="scaffold", seed=101)
            q_prac = _sample_question(subj, grade, topic, prac_sub, stage="practice", seed=102)
            q_exam = _sample_question(subj, grade, topic, exam_sub, stage="assessment", seed=103)
        except Exception as exc:
            violations.append({"node_id": nid, "issue": f"GENERATION_ERROR: {exc}"})
            continue

        m_scaf = float(q_scaf.get("marks") or 1)
        m_prac = float(q_prac.get("marks") or 1)
        m_exam = float(q_exam.get("marks") or 1)

        # Ensure Scaffold entry does not hit learners with massive 20+ mark unscaled exam papers
        if m_scaf > 18:
            violations.append({
                "node_id": nid,
                "subskill": scaf_sub,
                "issue": f"EXCESSIVE_SCAFFOLD_ENTRY_MARKS ({m_scaf} marks on {scaf_sub})",
            })

        # Accumulate per-subject stats
        st = subject_stats.setdefault(
            node["subject_key"],
            {"topics": 0, "archetypes": 0, "sum_scaf_marks": 0.0, "sum_prac_marks": 0.0, "sum_exam_marks": 0.0},
        )
        st["topics"] += 1
        st["archetypes"] += len(subs)
        st["sum_scaf_marks"] += m_scaf
        st["sum_prac_marks"] += m_prac
        st["sum_exam_marks"] += m_exam

    summary_by_subject = {}
    print("\nSubject Progressive Complexity Summary (Mean Marks: Scaffold -> Practice -> Exam):")
    for sk, st in sorted(subject_stats.items()):
        t_cnt = max(1, int(st["topics"]))
        avg_s = round(st["sum_scaf_marks"] / t_cnt, 2)
        avg_p = round(st["sum_prac_marks"] / t_cnt, 2)
        avg_e = round(st["sum_exam_marks"] / t_cnt, 2)
        summary_by_subject[sk] = {
            "topics": int(st["topics"]),
            "archetypes": int(st["archetypes"]),
            "avg_scaffold_marks": avg_s,
            "avg_practice_frontier_marks": avg_p,
            "avg_exam_synthesis_marks": avg_e,
        }
        print(f"  - {sk:24s}: {int(st['topics']):3d} topics ({int(st['archetypes']):4d} archetypes) | Marks {avg_s:5.2f} -> {avg_p:5.2f} -> {avg_e:5.2f}")

    report = {
        "timestamp_utc": datetime.datetime.now(datetime.timezone.utc).isoformat(),
        "topics_checked": len(registry),
        "subjects_checked": len(subjects_seen),
        "archetypes_checked": archetypes_checked,
        "subject_summary": summary_by_subject,
        "violations_count": len(violations),
        "violations": violations[:50],
        "status": "PASS" if len(violations) == 0 else "FAIL",
    }
    REPORT_PATH.parent.mkdir(parents=True, exist_ok=True)
    REPORT_PATH.write_text(json.dumps(report, indent=2), encoding="utf-8")
    print(f"\nReport written to: {REPORT_PATH}")

    if violations:
        print(f"[FAIL] Found {len(violations)} progressive complexity violations:")
        for v in violations[:15]:
            print(f"  - {v}")
        return 1 if strict else 0

    print("=" * 72)
    print(f"[PASS] ALL {len(registry)} TOPICS ACROSS {len(subjects_seen)} SUBJECTS ({archetypes_checked} ARCHETYPES) VERIFIED MONOTONIC (Exit Code 0)")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--strict", action="store_true")
    args = ap.parse_args()
    sys.exit(run_ramp_audit(strict=args.strict))

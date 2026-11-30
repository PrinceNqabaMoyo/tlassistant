#!/usr/bin/env python3
"""
Anti-Shortcut & Zero-Sampling Mechanical Referee (verify_23k_no_shortcuts.py)
=============================================================================
Physically blocks any agent (including Gemini 3.8 Flash) from:
  1. Slicing subskills (`subskills[:5]`) to sample 9.7% instead of scanning all 23,533 archetypes.
  2. Truncating flagged violation lists (`flagged[:100]`, `flagged_archetypes[:50]`) in JSON reports.
  3. Using no-op rubber-stamp counters (`strong_verified += 1` without verification assertions).
  4. Swallowing exceptions as passes (`except Exception: verified += 1` or `score: 5`).
  5. Adding length blinders (`len(ans) > 15`) that hide numeric or short-concept answer leaks.
  6. Re-introducing backend hint contamination in `generator_registry.py:_normalize_question`.
  7. Claiming Phase/Turn completion when `reports/data/audit_23k_*.json` has `questions_checked < 22900`.

Usage:
  python scripts/verify_23k_no_shortcuts.py --code-only
  python scripts/verify_23k_no_shortcuts.py --verify-reports
"""
from __future__ import annotations

import argparse
import json
import pathlib
import re
import sys
from typing import List

ROOT = pathlib.Path(__file__).resolve().parent.parent
REPORTS_DATA = ROOT / "reports" / "data"


def check_audit_scripts() -> List[str]:
    failures: List[str] = []

    # 1. Inspect scripts/audit_23k_quality.py
    p_23k = ROOT / "scripts" / "audit_23k_quality.py"
    if not p_23k.exists():
        failures.append("MISSING_SCRIPT: scripts/audit_23k_quality.py does not exist.")
    else:
        src = p_23k.read_text(encoding="utf-8")
        if re.search(r"subskills\s*\[\s*:\s*\d+\s*\]", src):
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Found `subskills[:N]` sampling slice. Must scan 100% of subskills.")
        if re.search(r"flagged(?:_subskills)?\s*\[\s*:\s*\d+\s*\]", src):
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Found `flagged[:N]` report truncation. Must write 100% of flagged items.")
        if "len(ans) > 15" in src:
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Found `len(ans) > 15` leak blinder.")
        if "def _verify_single_question_answer" not in src or "_verify_single_question_answer(" not in src:
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Missing `_verify_single_question_answer` active verification function.")
        if "def _audit_modality_memo_contract" not in src or "_audit_modality_memo_contract(" not in src:
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Missing `_audit_modality_memo_contract` modality memo verifier.")
        if re.search(r"except\s+Exception[^:]*:\s*\n\s*(?:weak_consistency_verified|strong_verified)\s*\+=\s*1", src):
            failures.append("SHORTCUT_DETECTED(audit_23k_quality.py): Found exception-swallowing pass increment inside `except Exception`.")

    # 2. Inspect scripts/run_universal_comprehensive_diagram_audit.py (Stage D6)
    p_diag = ROOT / "scripts" / "run_universal_comprehensive_diagram_audit.py"
    if not p_diag.exists():
        failures.append("MISSING_SCRIPT: scripts/run_universal_comprehensive_diagram_audit.py does not exist.")
    else:
        src_d = p_diag.read_text(encoding="utf-8")
        d6_idx = src_d.find("def run_stage_d6")
        if d6_idx == -1:
            failures.append("SHORTCUT_DETECTED(run_universal_comprehensive_diagram_audit.py): `run_stage_d6` is missing.")
        else:
            d6_src = src_d[d6_idx:]
            if re.search(r"subskills\s*\[\s*:\s*\d+\s*\]", d6_src):
                failures.append("SHORTCUT_DETECTED(run_stage_d6): Found `subskills[:N]` sampling slice in Stage D6.")
            if re.search(r"flagged_archetypes\s*\[\s*:\s*\d+\s*\]", d6_src):
                failures.append("SHORTCUT_DETECTED(run_stage_d6): Found `flagged_archetypes[:N]` truncation in Stage D6.")

    # 3. Inspect scripts/audit_coherence_cloud_judge.py
    p_judge = ROOT / "scripts" / "audit_coherence_cloud_judge.py"
    if not p_judge.exists():
        failures.append("MISSING_SCRIPT: scripts/audit_coherence_cloud_judge.py does not exist.")
    else:
        src_j = p_judge.read_text(encoding="utf-8")
        if re.search(r"except\s+Exception[^:]*:[\s\S]{0,250}[\"']score[\"']\s*:\s*5", src_j):
            failures.append("SHORTCUT_DETECTED(audit_coherence_cloud_judge.py): Found `score: 5` returned inside `except Exception`.")

    # 4. Inspect caps-ai-backend/app/services/generator_registry.py (_normalize_question hint contaminator)
    p_reg = ROOT / "caps-ai-backend" / "app" / "services" / "generator_registry.py"
    if p_reg.exists():
        src_r = p_reg.read_text(encoding="utf-8")
        if "Worked step verification: {expected_answer" in src_r or "arrive at {exp_str_clean" in src_r:
            failures.append("SHORTCUT_DETECTED(generator_registry.py): `_normalize_question` still interpolates `expected_answer` into Tier 3 hints.")
        if 'base_hint = str(q.get("explanation")' in src_r:
            failures.append("SHORTCUT_DETECTED(generator_registry.py): `_normalize_question` still copies `q.get('explanation')` into `base_hint`.")

    return failures


def check_reports_on_disk() -> List[str]:
    failures: List[str] = []
    required_reports = [
        ("audit_23k_hints.json", "total_flagged_questions"),
        ("audit_23k_semantic.json", "total_flagged_questions"),
        ("audit_23k_answers.json", "total_flagged_questions"),
        ("audit_23k_memo.json", "total_flagged_questions"),
        ("audit_23k_simulearn.json", "total_flagged_questions"),
        ("diagram_stage_d6_report.json", "total_flagged_diagrams"),
    ]

    for fname, count_key in required_reports:
        fpath = REPORTS_DATA / fname
        if not fpath.exists():
            failures.append(f"MISSING_REPORT: reports/data/{fname} does not exist.")
            continue
        try:
            data = json.loads(fpath.read_text(encoding="utf-8"))
        except Exception as e:
            failures.append(f"CORRUPT_REPORT: reports/data/{fname} failed JSON parse: {e}")
            continue

        if data.get("is_pilot") is True:
            failures.append(f"PILOT_ONLY_REPORT: reports/data/{fname} was generated with `--pilot` instead of full 458-topic corpus.")
            continue

        topics_scanned = int(data.get("topics_scanned") or 0)
        if topics_scanned < 458:
            failures.append(f"INCOMPLETE_TOPICS({fname}): topics_scanned={topics_scanned}, required=458.")

        q_checked = int(data.get("questions_checked") or 0)
        if q_checked < 22900:
            failures.append(
                f"SAMPLED_CORPUS_VIOLATION({fname}): questions_checked={q_checked}, required >= 22900 (all 23,533 archetypes). "
                f"9.7% sampling (`2,290`) is strictly blocked."
            )

        if "flagged" not in data or not isinstance(data.get("flagged"), list):
            failures.append(f"TRUNCATED_BACKLOG_VIOLATION({fname}): Missing untruncated `flagged` array.")
        else:
            expected_flagged = int(data.get(count_key) or 0)
            actual_flagged = len(data["flagged"])
            if actual_flagged != expected_flagged:
                failures.append(
                    f"TRUNCATED_BACKLOG_VIOLATION({fname}): len(flagged)={actual_flagged} != {count_key}={expected_flagged}."
                )

    return failures


def main() -> int:
    parser = argparse.ArgumentParser(description="Anti-Shortcut & Zero-Sampling Mechanical Referee")
    parser.add_argument("--code-only", action="store_true", help="Verify audit script AST/source integrity only")
    parser.add_argument("--verify-reports", action="store_true", help="Verify both audit scripts and full 23k reports on disk")
    args = parser.parse_args()

    failures = check_audit_scripts()
    if args.verify_reports or not args.code_only:
        failures.extend(check_reports_on_disk())

    if failures:
        print("=" * 72)
        print(f"[FAIL] ANTI-SHORTCUT REFEREE DETECTED {len(failures)} VIOLATION(S):")
        print("=" * 72)
        for f in failures:
            print(f"  [X] {f}")
        return 1

    print("=" * 72)
    print("[PASS] Exit Code 0 — Zero audit shortcuts, zero sampling, zero truncation.")
    print("=" * 72)
    return 0


if __name__ == "__main__":
    sys.exit(main())

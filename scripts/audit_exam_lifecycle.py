#!/usr/bin/env python3
"""
Audit Exam Lifecycle & Post-Exam Triage (MV-11)
=============================================
Verifies:
1. Stratified K/R/C/P Cognitive Distribution in generate_calendar_mock_exam()
2. Strict Calendar Guardrail (topics.term <= selected_term)
3. Zero Hint Leakage into Exams (q.hints is None across 100% of exam items)
4. Dynamic Remediation Bundles in generate_post_exam_triage_report()
   (Zero hardcoded VAT math for non-VAT subjects)
"""
from __future__ import annotations

import argparse
import pathlib
import sys
from typing import Any, Dict, List

ROOT = pathlib.Path(__file__).resolve().parent.parent
BACKEND_DIR = ROOT / "caps-ai-backend"
if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

from app.services.exam_engine import (
    generate_calendar_mock_exam,
    generate_post_exam_triage_report,
)


def audit_exam_stratification_and_isolation(subject: str, grade: str, term: int = 1) -> List[str]:
    violations: List[str] = []
    exam = generate_calendar_mock_exam(
        subject=subject,
        grade=grade,
        term=term,
        paper=1,
        total_marks=30,
        seed=101,
    )

    if not exam.get("success"):
        violations.append("EXAM_GENERATION_FAILED")
        return violations

    questions = exam.get("questions", [])
    if not questions:
        violations.append("NO_QUESTIONS_RETURNED")
        return violations

    # Check 1: Zero hints on all exam items
    for idx, q in enumerate(questions):
        if q.get("hints") is not None:
            violations.append(f"HINT_LEAK_IN_EXAM(Q{idx + 1}_has_hints)")

    # Check 2: Calendar guardrail (all items must have term <= selected_term)
    for idx, q in enumerate(questions):
        q_term = int(q.get("term") or 1)
        if q_term > term:
            violations.append(f"CALENDAR_TERM_VIOLATION(Q{idx + 1}_term_{q_term}_gt_{term})")

    # Check 3: Cognitive distribution presence (K, R, C, P)
    cog_dist = exam.get("cognitive_distribution", {})
    if not all(k in cog_dist for k in ("K", "R", "C", "P")):
        violations.append("MISSING_STRATIFIED_COGNITIVE_BUCKETS")

    k_marks = cog_dist.get("K", 0)
    r_marks = cog_dist.get("R", 0)
    c_marks = cog_dist.get("C", 0)
    p_marks = cog_dist.get("P", 0)
    total_m = exam.get("total_marks", 0)

    if total_m < 20:
        violations.append(f"INSUFFICIENT_TOTAL_MARKS({total_m})")

    # Verify at least 3 cognitive buckets are populated in a 30-mark sample
    active_buckets = sum(1 for v in (k_marks, r_marks, c_marks, p_marks) if v > 0)
    if active_buckets < 3:
        violations.append(f"INSUFFICIENT_COGNITIVE_DIVERSITY({active_buckets}_buckets)")

    return violations


def audit_dynamic_triage_bundle() -> List[str]:
    violations: List[str] = []

    # Mock submission result for a non-VAT subject (Grade 11 Mathematics Trigonometry)
    mock_submissions = [
        {
            "id": "q_trig_1",
            "topic": "Trigonometry",
            "subskill": "01_reduction_formulae",
            "prompt": "Simplify cos(180 - x) + sin(90 - x)",
            "student_answer": "cos(x) + cos(x)",
            "correct_answer": "-cos(x) + cos(x) = 0",
            "marks": 4,
            "marks_awarded": 0,
            "misconception_tags": ["sign_error_in_second_quadrant"],
            "explanation": "In quadrant 2, cos is negative so cos(180 - x) = -cos(x).\nCo-function sin(90 - x) = cos(x).\nTherefore -cos(x) + cos(x) = 0.",
        }
    ]

    report = generate_post_exam_triage_report(
        submission_results=mock_submissions,
        exam_metadata={"subject": "Mathematics", "grade": "11"},
    )

    bundle = report.get("primary_remediation_bundle")
    if not bundle:
        violations.append("MISSING_PRIMARY_REMEDIATION_BUNDLE")
        return violations

    # Check 1: Dynamic topic matches Trigonometry, not VAT
    if bundle.get("topic") != "Trigonometry":
        violations.append(f"TOPIC_MISMATCH({bundle.get('topic')})")

    # Check 2: Conflict probe is present and has options
    probe = bundle.get("conflict_probe")
    if not probe or not probe.get("options") or len(probe["options"]) < 2:
        violations.append("INVALID_CONFLICT_PROBE")
    else:
        # Must not contain hardcoded VAT references
        probe_str = str(probe)
        if "1,150" in probe_str or "15%" in probe_str or "VAT" in probe_str:
            violations.append("HARDCODED_VAT_LEAK_IN_NON_VAT_TRIAGE")

    # Check 3: SimuLearn worked solution steps
    steps = bundle.get("worked_solution_steps", [])
    if not steps or len(steps) < 3:
        violations.append(f"INSUFFICIENT_WORKED_STEPS({len(steps)})")

    # Check 4: 2 Isomorphic verification drills
    drills = bundle.get("verification_drills", [])
    if not drills or len(drills) < 2:
        violations.append(f"INSUFFICIENT_VERIFICATION_DRILLS({len(drills)})")

    return violations


def main() -> int:
    parser = argparse.ArgumentParser(description="Audit Exam Lifecycle & Post-Exam Triage")
    parser.add_argument("--strict", action="store_true", help="Exit 1 if any violation found")
    args = parser.parse_args()

    print("======================================================================")
    print("   FUNDILE EXAM LIFECYCLE & DYNAMIC POST-EXAM TRIAGE AUDITOR (MV-11)  ")
    print("======================================================================")

    test_targets = [
        ("Mathematics", "10", 1),
        ("Physical Sciences", "11", 1),
        ("Accounting", "10", 2),
    ]

    all_violations: Dict[str, List[str]] = {}

    for subj, gr, term in test_targets:
        key = f"{subj} Gr{gr} Term {term}"
        print(f"[*] Auditing Stratified Exam Assembly & Isolation: {key}...")
        v_list = audit_exam_stratification_and_isolation(subject=subj, grade=gr, term=term)
        if v_list:
            all_violations[key] = v_list
            print(f"  [FAIL] {len(v_list)} violation(s): {v_list}")
        else:
            print("  [PASS] 0 violations. Stratified K/R/C/P verified, 0 hint leaks, term guardrail met.")

    print("[*] Auditing Dynamic Post-Exam Triage Engine (Zero Hardcoded VAT)...")
    triage_v = audit_dynamic_triage_bundle()
    if triage_v:
        all_violations["post_exam_triage"] = triage_v
        print(f"  [FAIL] {len(triage_v)} violation(s): {triage_v}")
    else:
        print("  [PASS] 0 violations. Dynamic remediation bundle generated cleanly without VAT leakage.")

    print("----------------------------------------------------------------------")
    if all_violations:
        print(f"[FAIL] Audit failed with violations in {len(all_violations)} target(s).")
        return 1 if args.strict else 0

    print("[PASS] ALL EXAM LIFECYCLE & POST-EXAM TRIAGE CHECKS PASSED (Exit Code 0).")
    return 0


if __name__ == "__main__":
    sys.exit(main())

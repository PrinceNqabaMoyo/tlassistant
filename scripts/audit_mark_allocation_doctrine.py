#!/usr/bin/env python3
"""
Deterministic Cross-Subject Mark Allocation Doctrine & Diagnostic Bank Auditor.

Enforces docs/mark_allocation_doctrine.md across:
  1. Individual question payloads & planted-defect self-tests (--self-test)
  2. Frontend fallback bank src/data/authenticDiagnosticBank.js (--check-diagnostic-bank)
  3. All registered backend generators across Grades 7-12 and all 9 subjects (--all [--strict])
"""

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any, Dict, List, Tuple

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "caps-ai-backend"))


def validate_question_mark_doctrine(q: Dict[str, Any], context_label: str = "") -> List[str]:
    """Validate a single question dict against docs/mark_allocation_doctrine.md."""
    issues: List[str] = []
    prefix = f"[{context_label}] " if context_label else ""

    marks = q.get("marks")
    if not isinstance(marks, (int, float)) or marks <= 0:
        issues.append(f"{prefix}Invalid or non-positive marks: {marks!r}")
        return issues

    # 1. Check hints key structure (tier_1, tier_2, tier_3)
    hints = q.get("hints")
    if isinstance(hints, dict):
        if any(k in hints for k in ("tier1", "tier2", "tier3")) and "tier_1" not in hints:
            issues.append(f"{prefix}Malformed hint keys {sorted(hints.keys())}; expected tier_1, tier_2, tier_3")

    # 2. Check cross-grade entity bleed in Grade 10 Sole Trader Accounting
    grade_str = str(q.get("grade") or "")
    subj_str = str(q.get("subject") or "").lower()
    prompt_str = str(q.get("prompt") or q.get("question") or q.get("question_text") or "")
    if grade_str == "10" and "account" in subj_str:
        if re.search(r"\b(Pty\s+Ltd|\(Pty\)\s*Ltd|Public\s+Company|[A-Z][A-Za-z]+\s+Ltd)\b", prompt_str):
            issues.append(f"{prefix}Grade 10 Sole Trader Accounting contains company entity ('Ltd') in prompt")

    # 3. Check ledger / tabular mark sum invariant & memo completeness
    journal = q.get("journal") if isinstance(q.get("journal"), dict) else {}
    cmap = q.get("correct_map") or journal.get("correct_map") or {}
    has_ledger = bool(cmap or q.get("modality") == "ledger" or journal or q.get("table_schema"))

    if has_ledger and isinstance(cmap, dict) and len(cmap) > 0:
        cell_marks = q.get("cell_marks") or journal.get("cell_marks")
        if isinstance(cell_marks, dict) and cell_marks:
            expected_sum = sum(float(v) for v in cell_marks.values())
            for cid, cm in cell_marks.items():
                if float(cm) > 4:
                    issues.append(f"{prefix}Cell {cid} carries {cm} marks (max 4 per doctrine)")
            if abs(float(marks) - expected_sum) > 1e-6:
                issues.append(f"{prefix}Ledger marks ({marks}) != sum(cell_marks) ({expected_sum})")
        else:
            # Without explicit multi-step cell_marks, 1 cell cannot exceed 3 marks (and total marks <= 3 * len(cmap))
            if len(cmap) == 1 and float(marks) > 3:
                issues.append(
                    f"{prefix}Single-cell ledger ({list(cmap.keys())[0]}) has inflated marks={marks} without multi-step cell_marks"
                )
            elif float(marks) > len(cmap) * 3:
                issues.append(
                    f"{prefix}Ledger marks={marks} exceeds max plausible {len(cmap) * 3} for {len(cmap)} required cells"
                )

        # Check memorandum is non-empty and includes a markdown table
        ws = str(q.get("worked_solution") or q.get("explanation") or q.get("sample_answer") or "").strip()
        if not ws or ws == "Complete standard marking steps.":
            issues.append(f"{prefix}Ledger question has empty or placeholder memorandum")
        elif "|" not in ws:
            issues.append(f"{prefix}Ledger memorandum missing completed Markdown table ('|')")

    # 4. Check MCQ mark bounds (1 to 5 marks max; never > 5)
    opts = q.get("options")
    if isinstance(opts, list) and len(opts) >= 2 and not has_ledger:
        if float(marks) > 5:
            issues.append(f"{prefix}MCQ carries inflated marks={marks} (max 5)")

    return issues


def audit_diagnostic_bank() -> Tuple[bool, List[str]]:
    """Parse and audit src/data/authenticDiagnosticBank.js across all 9 subjects."""
    bank_path = ROOT / "src" / "data" / "authenticDiagnosticBank.js"
    if not bank_path.exists():
        return False, ["Missing src/data/authenticDiagnosticBank.js"]

    text = bank_path.read_text(encoding="utf-8")
    issues: List[str] = []

    if re.search(r"\btier1\s*:", text) or re.search(r"\btier2\s*:", text) or re.search(r"\btier3\s*:", text):
        issues.append("[authenticDiagnosticBank.js] Contains legacy tier1/tier2/tier3 hint keys instead of tier_1/tier_2/tier_3")

    if "Phambili Solutions Ltd" in text:
        issues.append("[authenticDiagnosticBank.js] Grade 10 Accounting uses company 'Phambili Solutions Ltd' instead of Sole Trader")

    # Use Node to load the ES module directly and validate every subject entry
    import subprocess
    node_probe = (
        "import('./src/data/authenticDiagnosticBank.js').then(m => {"
        "console.log(JSON.stringify(m.AUTHENTIC_DIAGNOSTIC_BANK));"
        "}).catch(e => { console.error(e); process.exit(1); });"
    )
    p = subprocess.run(
        ["node", "--input-type=module", "-e", node_probe],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode != 0:
        issues.append(f"[authenticDiagnosticBank.js] Node import failed: {p.stderr.strip()}")
        return False, issues

    bank = json.loads(p.stdout.strip())
    for subj_key, q in bank.items():
        q_copy = dict(q)
        q_copy.setdefault("subject", subj_key)
        if subj_key == "accounting":
            q_copy.setdefault("grade", "10")
        issues.extend(validate_question_mark_doctrine(q_copy, f"diag_bank:{subj_key}"))

    return len(issues) == 0, issues


def run_self_test() -> Tuple[bool, str]:
    """Verify detector catches planted defects and passes compliant questions."""
    # Planted defect 1: The exact FET_accounting_workspace_issues.md bug (1 cell = 6 marks, Ltd in Gr10, tier1, no memo)
    bad_crj = {
        "id": "planted_bad_crj",
        "subject": "accounting",
        "grade": "10",
        "modality": "ledger",
        "prompt": "Phambili Solutions Ltd received R11 500 cash.",
        "marks": 6,
        "correct_map": {"r1_c4": "11500.00"},
        "hints": {"tier1": "a", "tier2": "b", "tier3": "c"},
    }
    errs_bad = validate_question_mark_doctrine(bad_crj, "planted_bad_crj")
    if len(errs_bad) < 4:
        return False, f"Self-test failed: expected >=4 planted defects caught, got {len(errs_bad)}: {errs_bad}"

    # Valid calibrated Sole Trader CRJ question (4 marks across 3 required cells: 1 + 2 + 1)
    good_crj = {
        "id": "valid_crj",
        "subject": "accounting",
        "grade": "10",
        "modality": "ledger",
        "prompt": "Phambili Traders (owner S. Dlamini) received R11 500 cash (inclusive of 15% VAT) for cash sales.",
        "marks": 4,
        "correct_map": {"r1_c4": "11500.00", "r1_c5": "10000.00", "r1_c6": "1500.00"},
        "cell_marks": {"r1_c4": 1, "r1_c5": 2, "r1_c6": 1},
        "hints": {"tier_1": "Check Bank column.", "tier_2": "Use 100/115 for Sales.", "tier_3": "11500 * 100/115 = 10000."},
        "worked_solution": (
            "**Accounting Rule:** Cash sales increase Asset (Bank Dr) and Owner's Equity (Sales Cr) + Liability (Output VAT Cr).\n\n"
            "**Calculations:** Sales = R11 500 × 100/115 = R10 000,00 ✓✓; Output VAT = R1 500,00 ☑\n\n"
            "| Doc | Details | Bank | Sales | Output VAT |\n|---|---|---|---|---|\n"
            "| CRR1 | Cash Sales | **11 500,00** ✓ | **10 000,00** ✓✓ | **1 500,00** ☑ |"
        ),
    }
    errs_good = validate_question_mark_doctrine(good_crj, "valid_crj")
    if errs_good:
        return False, f"Self-test failed on valid CRJ payload: {errs_good}"

    return True, f"PASS: Self-test caught {len(errs_bad)} planted defects and passed calibrated Sole Trader CRJ (0 false positives)."


def audit_all_generators(strict: bool = False) -> Tuple[bool, List[str], int]:
    from app.services.generator_registry import get_curriculum_archetypes_catalog, generate_variant

    catalog = get_curriculum_archetypes_catalog()
    issues: List[str] = []
    checked = 0

    for info in catalog:
        archs = info.get("archetypes") or [None]
        sample_archs = archs if strict else archs[:5]
        for a_id in sample_archs:
            try:
                qs = generate_variant(
                    topic=info["topic"],
                    grade=info["grade"],
                    subject=info["subject"],
                    seed=101,
                    count=1,
                    subskill=a_id,
                )
                q = dict(qs[0]) if qs else {}
                q.setdefault("subject", info["subject"])
                q.setdefault("grade", str(info["grade"]))
                checked += 1
                issues.extend(
                    validate_question_mark_doctrine(q, f"Gr{info['grade']} {info['subject']} | {info['topic']} | {a_id}")
                )
            except Exception as exc:
                issues.append(f"[Gr{info['grade']} {info['subject']} | {info['topic']} | {a_id}] Generation error: {exc}")

    return len(issues) == 0, issues, checked


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--self-test", action="store_true", help="Run planted-defect self-test")
    ap.add_argument("--check-diagnostic-bank", action="store_true", help="Audit src/data/authenticDiagnosticBank.js")
    ap.add_argument("--all", action="store_true", help="Audit generators across Grades 7-12 and diagnostic bank")
    ap.add_argument("--strict", action="store_true", help="Inspect every archetype in every topic")
    args = ap.parse_args()

    if args.self_test:
        ok, msg = run_self_test()
        print(msg)
        return 0 if ok else 1

    if args.check_diagnostic_bank:
        ok, errs = audit_diagnostic_bank()
        if ok:
            print("PASS: authenticDiagnosticBank.js passes Mark Allocation Doctrine across all 9 subjects.")
            return 0
        print(f"FAIL: {len(errs)} issues in authenticDiagnosticBank.js:")
        for e in errs:
            print(f"  - {e}")
        return 1

    if args.all:
        ok_self, msg_self = run_self_test()
        ok_bank, errs_bank = audit_diagnostic_bank()
        ok_gen, errs_gen, checked = audit_all_generators(strict=args.strict)
        all_errs = ([] if ok_self else [msg_self]) + errs_bank + errs_gen
        if not all_errs:
            print(f"PASS: {checked} generator archetypes + 9 diagnostic bank items passed Mark Allocation Doctrine (0 violations).")
            return 0
        print(f"FAIL: {len(all_errs)} violations across {checked} checked questions:")
        for e in all_errs[:30]:
            print(f"  - {e}")
        return 1

    ok, msg = run_self_test()
    print(msg)
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())

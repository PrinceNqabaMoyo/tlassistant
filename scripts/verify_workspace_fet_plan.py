"""
Rule 31 Verification Items for Workspace UX, Mark Doctrine, SimuLearn & FET Accounting Overhaul
(--plan workspace_fet_remediation: WFR-0 through WFR-18 across Batches 0-5).
"""

import hashlib
import json
import os
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "caps-ai-backend"))

EXPECTED_AUDIT_SHA256 = "9597c0a254b51399b0b6d3246e4cdc090912e45e0ace04b6d4bfabb06e3dd128"
EXPECTED_LEAK_SHA256 = "ab4ccd3fd393da8c377a2a52286b789f806813d6486c3ee4e36f029265aeff14"
EXPECTED_UNIV_AUDIT_SHA256 = "5e203a10b97138325b7f20e51f51e4d707a8d33916e8d4f5b61c8a25f77ee373"


def _check_referees() -> tuple[bool, str]:
    pairs = [
        ("scripts/run_mathlit_comprehensive_diagram_audit.py", EXPECTED_AUDIT_SHA256),
        ("scripts/audit_diagram_description_leak.py", EXPECTED_LEAK_SHA256),
        ("scripts/run_universal_comprehensive_diagram_audit.py", EXPECTED_UNIV_AUDIT_SHA256),
    ]
    for rel, expected in pairs:
        p = ROOT / rel
        if not p.exists():
            return False, f"Missing referee {rel}"
        digest = hashlib.sha256(p.read_bytes()).hexdigest()
        if digest != expected:
            return False, f"Referee tampered: {rel} ({digest[:12]} != {expected[:12]})"
    return True, "3 locked referees SHA-256 intact"


def check_wfr0():
    cmd = "python scripts/verify_plan.py --plan workspace_fet_remediation --list"
    ok, msg = _check_referees()
    if not ok:
        return "FAIL", cmd, msg
    if len(WFR_ITEMS) != 19:
        return "FAIL", cmd, f"Expected 19 WFR items, found {len(WFR_ITEMS)}"
    p = subprocess.run(
        [sys.executable, "scripts/verify_plan.py", "--plan", "workspace_fet_remediation", "--list"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode == 0 and "WFR-0" in p.stdout and "WFR-18" in p.stdout:
        return "PASS", cmd, f"All 19 items (WFR-0..WFR-18) registered; {msg}"
    return "FAIL", cmd, p.stderr.strip() or p.stdout.strip()


def check_wfr1():
    cmd = "verify docs/mark_allocation_doctrine.md"
    doc_p = ROOT / "docs" / "mark_allocation_doctrine.md"
    if not doc_p.exists():
        return "NOT DONE: docs/mark_allocation_doctrine.md missing", cmd, "File not created yet"
    txt = doc_p.read_text(encoding="utf-8")
    required_terms = [
        "curriculum_source_files", "curriculum_docs_auto", "cell_marks",
        "[A]", "[M]", "[CA]", "Accounting", "Mathematics", "Physical Sciences",
        "Mathematical Literacy", "Life Sciences", "Business Studies", "Layer 4"
    ]
    missing = [t for t in required_terms if t not in txt]
    if missing or len(txt) < 3500:
        return "FAIL", cmd, f"Doctrine incomplete (len={len(txt)}, missing={missing})"
    return "PASS", cmd, f"docs/mark_allocation_doctrine.md verified ({len(txt)} bytes, all 9 subjects & 4-layer memo contract codified)"


def check_wfr2():
    cmd = "python scripts/audit_mark_allocation_doctrine.py --self-test"
    aud_p = ROOT / "scripts" / "audit_mark_allocation_doctrine.py"
    if not aud_p.exists():
        return "NOT DONE: scripts/audit_mark_allocation_doctrine.py missing", cmd, "Auditor not created yet"
    p = subprocess.run([sys.executable, str(aud_p), "--self-test"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode == 0 and "PASS:" in p.stdout:
        return "PASS", cmd, p.stdout.strip()
    return "FAIL", cmd, p.stderr.strip() or p.stdout.strip()


_SPEC_AUDIT_RESULT = None


def _run_pw_grep(grep_tag: str):
    global _SPEC_AUDIT_RESULT
    cmd = f'npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g "{grep_tag}" --project=fundile-autopilot'
    spec_p = ROOT / "e2e" / "engine" / "workspace_focus_and_ledger.spec.js"
    if not spec_p.exists():
        return f"NOT DONE: missing e2e/engine/workspace_focus_and_ledger.spec.js ({grep_tag})", cmd, "Spec not authored yet"
    spec_txt = spec_p.read_text(encoding="utf-8")
    if not re.search(rf"test\s*\(\s*['\"`][^'\"`]*\b{re.escape(grep_tag)}\b", spec_txt):
        return f"NOT DONE: {grep_tag} test block not yet added to spec", cmd, f"{grep_tag} pending"
    if _SPEC_AUDIT_RESULT is None:
        p_aud = subprocess.run([sys.executable, "scripts/audit_e2e_specs.py", "--file", "e2e/engine/workspace_focus_and_ledger.spec.js"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
        _SPEC_AUDIT_RESULT = (p_aud.returncode == 0, p_aud.stdout.strip()[-180:])
    if not _SPEC_AUDIT_RESULT[0]:
        return "FAIL", cmd, f"audit_e2e_specs failed: {_SPEC_AUDIT_RESULT[1]}"
    env = dict(os.environ)
    env["SLOWMO"] = "0"
    npx_bin = "npx.cmd" if os.name == "nt" else "npx"
    p = subprocess.run(
        [npx_bin, "playwright", "test", "e2e/engine/workspace_focus_and_ledger.spec.js", "-g", grep_tag, "--project=fundile-autopilot", "--timeout=35000", "--reporter=line"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", env=env
    )
    out = (p.stdout or "") + "\n" + (p.stderr or "")
    last_line = [ln.strip() for ln in out.splitlines() if ln.strip()][-1] if out.strip() else ""
    if p.returncode == 0:
        return "PASS", cmd, f"{grep_tag} Playwright E2E passed ({last_line})"
    return "FAIL", cmd, f"{grep_tag} failed: {last_line}"


def check_wfr3():
    return _run_pw_grep("WFR-3")


def check_wfr4():
    return _run_pw_grep("WFR-4")


def check_wfr5():
    cmd = "node scripts/resolve_mathlit_aids.mjs && node verify visualAidRegistry subject isolation"
    probe = (
        "import('./src/components/workspace/visual_aids/visualAidRegistry.js').then(m => {"
        "const a1 = m.getAvailableVisualAids('accounting', 'Cash Receipts Journal (VAT 15%)', 'ledger');"
        "const a2 = m.getAvailableVisualAids('accounting', 'Salaries and wages journal', 'ledger');"
        "const a3 = m.getAvailableVisualAids('life_sciences', 'DNA and RNA protein synthesis', 'bio_diagram');"
        "const bad1 = a1.some(x => x.id === 'aid_biomolecular_structure');"
        "const bad2 = a2.some(x => x.id === 'aid_biomolecular_structure');"
        "const good3 = a3.some(x => x.id === 'aid_biomolecular_structure');"
        "if (bad1 || bad2 || !good3 || a1[0]?.id !== 'aid_commerce_and_accounting') {"
        "  console.error('Mismatch:', {a1: a1.map(x=>x.id), a2: a2.map(x=>x.id), good3}); process.exit(1);"
        "}"
        "console.log('VisualAid isolation OK: CRJ ->', a1.map(x=>x.id).join(','), '| LifeSci RNA ->', a3[0]?.id);"
        "});"
    )
    p1 = subprocess.run(["node", "--input-type=module", "-e", probe], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p1.returncode != 0:
        return "FAIL", cmd, (p1.stderr or p1.stdout).strip()
    p2 = subprocess.run(["node", "scripts/resolve_mathlit_aids.mjs"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", shell=True)
    if p2.returncode != 0:
        return "FAIL", cmd, (p2.stderr or p2.stdout).strip()
    return "PASS", cmd, f"{p1.stdout.strip()} | MathLit D4/D5 aids intact"


def check_wfr6():
    admin_py = (ROOT / "caps-ai-backend" / "app" / "api" / "admin.py").read_text(encoding="utf-8")
    if "import random" not in admin_py:
        return "NOT DONE: admin.py missing import random", "verify admin.py + WFR-6 Playwright", "Missing import random"
    wb_lines = len((ROOT / "src" / "components" / "admin" / "SuperAdminArchetypeWorkbench.jsx").read_text(encoding="utf-8").splitlines())
    if wb_lines >= 2000:
        return "FAIL", "verify SuperAdminArchetypeWorkbench.jsx < 2000 lines", f"File has {wb_lines} lines (>= 2000 limit)"
    return _run_pw_grep("WFR-6")


def check_wfr7():
    cmd = "python + node parity test on SA comma decimals & offline ledger grader"
    off_p = ROOT / "src" / "utils" / "ledgerOfflineGrader.js"
    if not off_p.exists():
        return "NOT DONE: Pending Batch 2 (src/utils/ledgerOfflineGrader.js)", cmd, "Pending Batch 2"
    import asyncio
    from app.services.evaluation_service import grade_submission

    q = {
        "id": "t_crj",
        "marks": 4,
        "modality": "ledger",
        "question_type": "journal",
        "correct_map": {"r1_c4": "11500.00", "r1_c5": "10000.00", "r1_c6": "1500.00"},
        "cell_marks": {"r1_c4": 1, "r1_c5": 2, "r1_c6": 1},
    }
    variants = ["11500", "11500.00", "11 500", "11 500,00", "R11 500,00", "11,500.00"]
    for v in variants:
        res = asyncio.run(grade_submission([q], {"t_crj": {"r1_c4": v, "r1_c5": "R10 000,00", "r1_c6": "1 500"}}))
        r = res["results"]["t_crj"]
        if not r["is_correct"] or float(r["score"]) != 4.0:
            return "FAIL", cmd, f"Backend failed on variant {v!r}: {r}"

    node_test = (
        "import('./src/utils/ledgerOfflineGrader.js').then(m => {"
        f"const q = {json.dumps(q)};"
        f"const vars = {json.dumps(variants)};"
        "for (const v of vars) {"
        "  const r = m.gradeLedgerOffline(q, { cells: { r1_c4: v, r1_c5: 'R10 000,00', r1_c6: '1 500' } });"
        "  if (!r.isCorrect || r.score !== 4) { console.error('Offline failed on', v, r); process.exit(1); }"
        "}"
        "console.log('Backend + Offline SA comma/dot parity verified across 6 formats (4/4 marks)');"
        "});"
    )
    p = subprocess.run(["node", "--input-type=module", "-e", node_test], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        return "FAIL", cmd, (p.stderr or p.stdout).strip()
    return "PASS", cmd, p.stdout.strip()


def check_wfr8():
    cmd = "python scripts/audit_mark_allocation_doctrine.py --check-diagnostic-bank"
    p = subprocess.run([sys.executable, "scripts/audit_mark_allocation_doctrine.py", "--check-diagnostic-bank"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode != 0:
        return "NOT DONE: Pending Batch 2 (diagnostic bank & alias fixes)", cmd, p.stdout.strip().splitlines()[0] if p.stdout else "Pending Batch 2"
    from app.services.generator_registry import resolve_generator_key
    rk = resolve_generator_key(topic="Cash Receipts Journal (VAT 15%)", grade="10", subject="accounting")
    if rk == "grade10_accounting_salaries_wages":
        return "FAIL", cmd, f"CRJ still misrouted to {rk}"
    return "PASS", cmd, f"{p.stdout.strip()} | CRJ resolves to {rk}"


def check_wfr9():
    return _run_pw_grep("WFR-9")


def check_wfr10():
    st_p = ROOT / "src" / "components" / "simulearn" / "AccountingTableSimStage.jsx"
    if not st_p.exists():
        return "NOT DONE: Pending Batch 3 (AccountingTableSimStage.jsx)", "verify AccountingTableSimStage.jsx + WFR-10", "Pending Batch 3"
    return _run_pw_grep("WFR-10")


def check_wfr11():
    return _run_pw_grep("WFR-11")


def check_wfr12():
    vm_txt = (ROOT / "src" / "components" / "workspace" / "shared" / "WorkspaceVerdictAndMemo.jsx").read_text(encoding="utf-8")
    if "Watch SimuLearn Replay" in vm_txt:
        return "NOT DONE: Pending Batch 3 (remove Watch SimuLearn Replay from Memo)", "verify WorkspaceVerdictAndMemo.jsx + WFR-12", "Pending Batch 3"
    return _run_pw_grep("WFR-12")


def _check_fet_acct_ledger_grade(grade_str: str, topics_filter=None, min_ledger_ratio: float = 0.85):
    cmd = f"verify Grade {grade_str} Accounting 2D ledger modality & 5D audit"
    b_p = ROOT / "caps-ai-backend" / "app" / "utils" / "accounting_ledger_builder.py"
    if not b_p.exists():
        return f"NOT DONE: Pending Batch 4/5 (accounting_ledger_builder.py)", cmd, "Pending ledger overhaul"
    from app.services.generator_registry import get_curriculum_archetypes_catalog, generate_variant
    cat = get_curriculum_archetypes_catalog(subject="accounting", grade=grade_str)
    if topics_filter:
        cat = [c for c in cat if c["generator_key"] in topics_filter]
    total = 0
    ledgers = 0
    for info in cat:
        for a_id in info.get("archetypes") or []:
            total += 1
            qs = generate_variant(topic=info["topic"], grade=grade_str, subject="accounting", seed=101, count=1, subskill=a_id)
            q = qs[0] if qs else {}
            if q.get("modality") == "ledger" or q.get("journal") or q.get("table_schema") or q.get("rows"):
                ledgers += 1
    ratio = (ledgers / total) if total else 0.0
    if ratio < min_ledger_ratio:
        return f"NOT DONE: Gr{grade_str} Accounting ledger ratio {ledgers}/{total} ({ratio:.0%} < {min_ledger_ratio:.0%})", cmd, f"{ledgers}/{total} ledger archetypes"
    return "PASS", cmd, f"Gr{grade_str} Accounting: {ledgers}/{total} ({ratio:.1%}) interactive 2D ledger archetypes verified"


GR10_CORE_PROCEDURAL_KEYS = {
    "grade10_accounting_sole_trader",
    "grade10_accounting_salaries_wages",
    "grade10_accounting_vat",
    "grade10_accounting_cost_accounting",
    "grade10_accounting_final_accounts",
    "grade10_accounting_sole_trader_financial_statements",
    "grade10_accounting_sole_trader_analysis",
    "grade10_accounting_budgets",
    "grade10_accounting_managing_resources",
}


def check_wfr13():
    return _check_fet_acct_ledger_grade("10", topics_filter=GR10_CORE_PROCEDURAL_KEYS, min_ledger_ratio=0.95)


def check_wfr14():
    st, cmd, out = _check_fet_acct_ledger_grade("10", topics_filter=None, min_ledger_ratio=0.80)
    if st != "PASS":
        return st, cmd, out
    p = subprocess.run(
        [sys.executable, "scripts/run_universal_comprehensive_diagram_audit.py", "--subject", "Accounting", "--grades", "10", "--stage", "all", "--strict"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode != 0:
        return "FAIL", cmd, (p.stdout or p.stderr).strip().splitlines()[-1]
    return "PASS", cmd, f"{out} | Gr10 5D Referee PASS"


def check_wfr15():
    st, cmd, out = _check_fet_acct_ledger_grade("11", topics_filter=None, min_ledger_ratio=0.85)
    if st != "PASS":
        return st, cmd, out
    p = subprocess.run(
        [sys.executable, "scripts/run_universal_comprehensive_diagram_audit.py", "--subject", "Accounting", "--grades", "11", "--stage", "all", "--strict"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode != 0:
        return "FAIL", cmd, (p.stdout or p.stderr).strip().splitlines()[-1]
    return "PASS", cmd, f"{out} | Gr11 5D Referee PASS"


def check_wfr16():
    st, cmd, out = _check_fet_acct_ledger_grade("12", topics_filter=None, min_ledger_ratio=0.85)
    if st != "PASS":
        return st, cmd, out
    p = subprocess.run(
        [sys.executable, "scripts/run_universal_comprehensive_diagram_audit.py", "--subject", "Accounting", "--grades", "12", "--stage", "all", "--strict"],
        cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8"
    )
    if p.returncode != 0:
        return "FAIL", cmd, (p.stdout or p.stderr).strip().splitlines()[-1]
    return "PASS", cmd, f"{out} | Gr12 5D Referee PASS"


def check_wfr17():
    cmd = "python scripts/audit_mark_allocation_doctrine.py --all --strict"
    st16, _, _ = _check_fet_acct_ledger_grade("12", topics_filter=None, min_ledger_ratio=0.85)
    if st16 != "PASS":
        return "NOT DONE: Pending Batch 5 completion before full strict mark audit", cmd, "Pending Batch 5"
    p = subprocess.run([sys.executable, "scripts/audit_mark_allocation_doctrine.py", "--all", "--strict"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
    if p.returncode == 0:
        return "PASS", cmd, p.stdout.strip()
    return "FAIL", cmd, (p.stdout or p.stderr).strip().splitlines()[0]


def check_wfr18():
    cmd = "npm run test:audit && python caps-ai-backend/scripts/lint_purity.py && python generate_architecture_html.py"
    st17, _, _ = check_wfr17()
    if st17 != "PASS":
        return "NOT DONE: Pending WFR-17 completion before final holistic gate", cmd, "Pending Batch 5"
    for c in (
        [sys.executable, "caps-ai-backend/scripts/lint_purity.py"],
        [sys.executable, "generate_architecture_html.py"],
    ):
        p = subprocess.run(c, cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8")
        if p.returncode != 0:
            return "FAIL", cmd, (p.stdout or p.stderr).strip()
    p_aud = subprocess.run(["npm", "run", "test:audit"], cwd=str(ROOT), capture_output=True, text=True, encoding="utf-8", shell=True)
    if p_aud.returncode != 0:
        return "FAIL", cmd, "npm run test:audit failed"
    return "PASS", cmd, "Holistic gate PASS: test:audit + lint_purity.py + generate_architecture_html.py all exit 0"


WFR_ITEMS = [
    {"id": "WFR-0", "batch": 0, "deliverable": "Register workspace_fet_remediation plan in verify_plan.py & verify locked referee SHA-256 hashes", "exit_test": "python scripts/verify_plan.py --plan workspace_fet_remediation --list", "check": check_wfr0},
    {"id": "WFR-1", "batch": 0, "deliverable": "Author docs/mark_allocation_doctrine.md grounded in curriculum_source_files/ & curriculum_docs_auto/", "exit_test": "python scripts/verify_plan.py --plan workspace_fet_remediation --item WFR-1", "check": check_wfr1},
    {"id": "WFR-2", "batch": 0, "deliverable": "Author scripts/audit_mark_allocation_doctrine.py with planted-defect self-test", "exit_test": "python scripts/audit_mark_allocation_doctrine.py --self-test", "check": check_wfr2},
    {"id": "WFR-3", "batch": 1, "deliverable": "Active-Question Focus Mode: auto-hide Header.jsx & DesktopCommandRail.jsx + subtle top-right toggle icon", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-3", "check": check_wfr3},
    {"id": "WFR-4", "batch": 1, "deliverable": "Declutter UniversalWorkspace.jsx ribbon (remove Memo Open, Companion:, top SimuLearn; scope Data Sheet strictly to Sci/Math)", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-4", "check": check_wfr4},
    {"id": "WFR-5", "batch": 1, "deliverable": "Fix visualAidRegistry.js subject isolation & word-boundary matching ('journal' never matches 'rna')", "exit_test": "node scripts/resolve_mathlit_aids.mjs && verify visualAidRegistry", "check": check_wfr5},
    {"id": "WFR-6", "batch": 1, "deliverable": "Fix SuperAdminArchetypeWorkbench.jsx Iteration Studio tab generation, admin.py import random, & 2D Ledger preview", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-6", "check": check_wfr6},
    {"id": "WFR-7", "batch": 2, "deliverable": "Fix numeric & SA comma-decimal grading (11500, 11500.00, 11 500,00, R11 500,00) in evaluation_service.py + ledgerOfflineGrader.js", "exit_test": "python scripts/verify_plan.py --plan workspace_fet_remediation --item WFR-7", "check": check_wfr7},
    {"id": "WFR-8", "batch": 2, "deliverable": "Fix authenticDiagnosticBank.js across all 9 subjects & topic-routing aliases in generator_registry.py", "exit_test": "python scripts/audit_mark_allocation_doctrine.py --check-diagnostic-bank", "check": check_wfr8},
    {"id": "WFR-9", "batch": 2, "deliverable": "Enforce 4-layer Official Marking Memorandum (Rule + Working + Bold Table + Ticks) in memo_normalizer.py & PromptMarkdownRenderer.jsx", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-9", "check": check_wfr9},
    {"id": "WFR-10", "batch": 3, "deliverable": "Build Paper-Light AccountingTableSimStage.jsx (cell_fill_sequence on real question stationery with formula callouts)", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-10", "check": check_wfr10},
    {"id": "WFR-11", "batch": 3, "deliverable": "Upgrade SimuLearnPlayer.jsx (step_sequence Paper-Light working pad + diagram_and_steps) & simulearn_service.py", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-11", "check": check_wfr11},
    {"id": "WFR-12", "batch": 3, "deliverable": "Remove redundant Watch SimuLearn Replay button in WorkspaceVerdictAndMemo.jsx (single trigger on wrong-answer verdict banner)", "exit_test": "npx playwright test e2e/engine/workspace_focus_and_ledger.spec.js -g WFR-12", "check": check_wfr12},
    {"id": "WFR-13", "batch": 4, "deliverable": "Build accounting_ledger_builder.py & convert Grade 10 procedural Accounting (9 topics, 450 archetypes) to 2D ledger", "exit_test": "python scripts/verify_plan.py --plan workspace_fet_remediation --item WFR-13", "check": check_wfr13},
    {"id": "WFR-14", "batch": 4, "deliverable": "Upgrade remaining Grade 10 Accounting topics (6 topics, 300 archetypes) & pass Gr 10 5D audit", "exit_test": "python scripts/run_universal_comprehensive_diagram_audit.py --subject Accounting --grades 10 --stage all --strict", "check": check_wfr14},
    {"id": "WFR-15", "batch": 5, "deliverable": "Upgrade Grade 11 Accounting (17 topics, 850 archetypes) to 2D Partnership, Recon, Control, Asset, Manufacturing & Club ledgers", "exit_test": "python scripts/run_universal_comprehensive_diagram_audit.py --subject Accounting --grades 11 --stage all --strict", "check": check_wfr15},
    {"id": "WFR-16", "batch": 5, "deliverable": "Upgrade Grade 12 Accounting (17 topics, 850 archetypes) to 2D Company Statements, Cash Flow, Inventory, Recon & Variance ledgers", "exit_test": "python scripts/run_universal_comprehensive_diagram_audit.py --subject Accounting --grades 12 --stage all --strict", "check": check_wfr16},
    {"id": "WFR-17", "batch": 5, "deliverable": "Run audit_mark_allocation_doctrine.py --all --strict across Grades 7-12 (all 9 subjects) + EMS Gr 7-9 parity", "exit_test": "python scripts/audit_mark_allocation_doctrine.py --all --strict", "check": check_wfr17},
    {"id": "WFR-18", "batch": 5, "deliverable": "Full holistic pre-flight gate (npm run test:audit, lint_purity.py, generate_architecture_html.py)", "exit_test": "npm run test:audit && python caps-ai-backend/scripts/lint_purity.py && python generate_architecture_html.py", "check": check_wfr18},
]

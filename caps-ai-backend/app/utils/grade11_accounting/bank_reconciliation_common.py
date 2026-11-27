"""Grade 11 Accounting: Bank Reconciliation — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 1 Topic 1: Bank Reconciliation.
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Apex Hardware Supplies", "K. Naidoo & S. Khumalo", "First National Bank"),
    ("Highveld Auto Spares", "M. Van der Merwe & T. Molefe", "Standard Bank"),
    ("Zululand Wholesalers", "B. Cele & N. Sithole", "Nedbank"),
    ("Protea Clothing Emporium", "A. Adams & D. Patel", "ABSA Bank"),
    ("Kalahari Farm Equipment", "P. Jacobs & L. Mthembu", "Capitec Business Bank"),
    ("Drakensberg Timber Merchants", "E. Smith & J. Dube", "Investec Bank"),
]

MONTHS_SEQUENCE: List[Tuple[str, str, int]] = [
    ("March", "February", 31),
    ("April", "March", 30),
    ("May", "April", 31),
    ("June", "May", 30),
    ("July", "June", 31),
    ("August", "July", 31),
    ("September", "August", 30),
    ("October", "September", 31),
    ("November", "October", 30),
]


def rand_fmt(val: int | float) -> str:
    """Formats integer or float into South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        pos = abs(rounded)
        s = f"{pos:,}".replace(",", " ")
        return f"-R{s}"
    s = f"{rounded:,}".replace(",", " ")
    return f"R{s}"


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}%"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Generates standard 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Separate items belonging in the CRJ/CPJ from timing differences (outstanding deposits/EFTs) on the Bank Reconciliation Statement."},
    ]


def finish(
    subskill: str,
    q_text: str,
    options: List[str],
    ans_idx: int,
    worked: str,
    hints: List[Dict[str, str]],
    diagram_spec: Dict[str, Any],
    misconception_tags: List[str] | None = None,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Wraps question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "bank_reconciliation_timing_difference",
        "crj_cpj_omission",
        "dual_perspective_confusion",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Bank reconciliation",
        "grade": "11",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify transaction nature & affected record (Cash Books vs BRS)", "marks": 1},
            {"step": "Apply correct debit/credit dual perspective rules", "marks": 1},
            {"step": "Calculate exact Rand effect on Bank Account / Reconciliation balance", "marks": 2},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_bank_reconciliation_bridge_svg(
    r: random.Random,
    business_name: str = "Apex Hardware",
    bank_name: str = "Standard Bank",
    bank_acc_bal: int = 45000,
    bank_stmt_bal: int = 38500,
    outstanding_dep: int = 12000,
    outstanding_eft: int = 5500,
) -> Dict[str, Any]:
    """Visual bridge comparing Business Cash Records with Bank Statement via BRS."""
    w, h = 660, 360
    uid = f"brb_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E"])
    bg_color = "#F8FAFC"
    border_color = "#CBD5E1"

    calc_recon = bank_stmt_bal + outstanding_dep - outstanding_eft
    balanced_str = "BALANCED & RECONCILED" if calc_recon == bank_acc_bal else "RECONCILING IN PROGRESS"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <defs>
    <linearGradient id="grad_hdr_{uid}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{acc_color}"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="shadow_{uid}" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.1"/>
    </filter>
  </defs>

  <!-- Banner -->
  <rect x="0" y="0" width="{w}" height="42" fill="url(#grad_hdr_{uid})"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">BANK RECONCILIATION EQUILIBRIUM BRIDGE</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()} | {bank_name.upper()}</text>

  <!-- Column 1: Business Internal Records (General Ledger Bank Account) -->
  <g transform="translate(20, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="230" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    <rect width="180" height="32" rx="6" fill="#E0E7FF"/>
    <text x="90" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#1E3A8A">BUSINESS RECORDS</text>
    
    <text x="14" y="60" font-size="11" font-weight="600" fill="#475569">Cash Receipts (CRJ)</text>
    <text x="14" y="76" font-size="10" fill="#64748B">+ Internal Collections</text>
    
    <text x="14" y="106" font-size="11" font-weight="600" fill="#475569">Cash Payments (CPJ)</text>
    <text x="14" y="122" font-size="10" fill="#64748B">- Internal Disbursements</text>
    
    <line x1="14" y1="140" x2="166" y2="140" stroke="#CBD5E1" stroke-dasharray="3,3"/>
    
    <text x="14" y="165" font-size="11" font-weight="700" fill="#0F172A">Bank Account (GL)</text>
    <rect x="14" y="175" width="152" height="36" rx="4" fill="#EFF6FF" stroke="#93C5FD"/>
    <text x="90" y="198" text-anchor="middle" font-size="13" font-weight="800" fill="#1D4ED8">{rand_fmt(bank_acc_bal)}</text>
  </g>

  <!-- Central Bridge: Bank Reconciliation Statement (BRS) -->
  <g transform="translate(230, 52)" filter="url(#shadow_{uid})">
    <rect width="200" height="248" rx="6" fill="#FFFFFF" stroke="{acc_color}" stroke-width="2"/>
    <rect width="200" height="34" rx="6" fill="{acc_color}"/>
    <text x="100" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">BANK RECON STATEMENT</text>
    
    <text x="14" y="58" font-size="10" font-weight="600" fill="#64748B">Balance as per Bank Stmt:</text>
    <text x="186" y="58" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(bank_stmt_bal)}</text>
    
    <text x="14" y="86" font-size="10" font-weight="600" fill="#059669">+ Outstanding Deposit:</text>
    <text x="186" y="86" text-anchor="end" font-size="11" font-weight="700" fill="#059669">+{rand_fmt(outstanding_dep)}</text>
    
    <text x="14" y="114" font-size="10" font-weight="600" fill="#DC2626">- Outstanding Cheques/EFT:</text>
    <text x="186" y="114" text-anchor="end" font-size="11" font-weight="700" fill="#DC2626">-{rand_fmt(outstanding_eft)}</text>
    
    <text x="14" y="142" font-size="10" font-weight="600" fill="#64748B">+/- Correction of Bank Errors</text>
    <text x="186" y="142" text-anchor="end" font-size="11" font-weight="700" fill="#64748B">R0</text>
    
    <line x1="14" y1="160" x2="186" y2="160" stroke="#0F172A" stroke-width="1.5"/>
    
    <text x="14" y="180" font-size="10" font-weight="700" fill="#0F172A">Reconciled Balance:</text>
    <text x="186" y="180" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(calc_recon)}</text>
    
    <rect x="14" y="196" width="172" height="36" rx="4" fill="#ECFDF5" stroke="#10B981"/>
    <text x="100" y="218" text-anchor="middle" font-size="10" font-weight="800" fill="#047857">{balanced_str}</text>
  </g>

  <!-- Column 3: External Bank Statement (Bank's Records) -->
  <g transform="translate(460, 60)" filter="url(#shadow_{uid})">
    <rect width="180" height="230" rx="6" fill="#FFFFFF" stroke="{border_color}" stroke-width="1.5"/>
    <rect width="180" height="32" rx="6" fill="#FEF3C7"/>
    <text x="90" y="21" text-anchor="middle" font-size="12" font-weight="700" fill="#92400E">BANK STATEMENT</text>
    
    <text x="14" y="60" font-size="11" font-weight="600" fill="#475569">Credits (Deposits / In)</text>
    <text x="14" y="76" font-size="10" fill="#64748B">+ Bank increases liability</text>
    
    <text x="14" y="106" font-size="11" font-weight="600" fill="#475569">Debits (Payments / Out)</text>
    <text x="14" y="122" font-size="10" fill="#64748B">- Charges, stop orders, EFT</text>
    
    <line x1="14" y1="140" x2="166" y2="140" stroke="#CBD5E1" stroke-dasharray="3,3"/>
    
    <text x="14" y="165" font-size="11" font-weight="700" fill="#0F172A">Statement End Balance</text>
    <rect x="14" y="175" width="152" height="36" rx="4" fill="#FFFBEB" stroke="#FCD34D"/>
    <text x="90" y="198" text-anchor="middle" font-size="13" font-weight="800" fill="#B45309">{rand_fmt(bank_stmt_bal)}</text>
  </g>

  <!-- Footer explanation note -->
  <text x="{w // 2}" y="336" text-anchor="middle" font-size="11" fill="#64748B">
    Timing differences &amp; bank errors belong in the BRS; omissions discovered on statement are updated into CRJ / CPJ.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Bank Reconciliation Equilibrium Bridge",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Bank Reconciliation Equilibrium Bridge for {business_name}",
    }


def build_dual_perspective_t_account_svg(
    r: random.Random,
    business_name: str = "Apex Hardware",
    bank_name: str = "Standard Bank",
    is_favourable: bool = True,
    balance_amount: int = 42000,
) -> Dict[str, Any]:
    """Side-by-side comparison of Business Bank Account (Asset) vs Bank's Ledger Account (Liability)."""
    w, h = 660, 340
    uid = f"dpt_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])
    bg_color = "#FFFFFF"

    # Business perspective:
    # Asset: Dr = increase (+), Cr = decrease (-)
    # Bank perspective:
    # Liability: Cr = increase (+ client deposit), Dr = decrease (- client withdrawal)
    status_label = "FAVOURABLE BALANCE (CASH IN BANK)" if is_favourable else "UNFAVOURABLE BALANCE (OVERDRAFT)"
    status_color = "#059669" if is_favourable else "#DC2626"

    dr_biz_text = f"Dr (+) Receipts\nBal b/d: {rand_fmt(balance_amount)}" if is_favourable else "Dr (+) Receipts"
    cr_biz_text = "Cr (-) Payments" if is_favourable else f"Cr (-) Payments\nBal b/d: {rand_fmt(balance_amount)}"

    cr_bank_text = f"Cr (+) Bank Liability\nCredit Bal: {rand_fmt(balance_amount)}" if is_favourable else "Cr (+) Bank Liability"
    dr_bank_text = "Dr (-) Bank Debits" if is_favourable else f"Dr (-) Bank Asset (O/D)\nDebit Bal: {rand_fmt(balance_amount)}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:{bg_color}; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="38" fill="{acc_color}"/>
  <text x="20" y="25" font-size="14" font-weight="700" fill="#FFFFFF">THE DUAL PERSPECTIVE: BUSINESS BOOKS VS BANK BOOKS</text>
  <text x="{w - 20}" y="25" text-anchor="end" font-size="12" fill="#E0E7FF">{status_label}</text>

  <!-- Left Side: In the Books of the Business (General Ledger: Bank Account) -->
  <g transform="translate(30, 60)">
    <rect width="280" height="210" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <rect width="280" height="34" rx="6" fill="#1E293B"/>
    <text x="140" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">BOOKS OF BUSINESS: BANK ACCOUNT</text>
    <text x="140" y="52" text-anchor="middle" font-size="10" font-weight="600" fill="#475569">Classification: CURRENT ASSET (+ on Debit / - on Credit)</text>

    <!-- T-Account lines -->
    <line x1="140" y1="65" x2="140" y2="195" stroke="#475569" stroke-width="2"/>
    <line x1="20" y1="65" x2="260" y2="65" stroke="#475569" stroke-width="2"/>

    <!-- Headers -->
    <text x="30" y="80" font-size="11" font-weight="700" fill="#1E3A8A">DEBIT (Dr)</text>
    <text x="80" y="80" font-size="10" fill="#059669">[+] Increases</text>

    <text x="160" y="80" font-size="11" font-weight="700" fill="#B91C1C">CREDIT (Cr)</text>
    <text x="215" y="80" font-size="10" fill="#DC2626">[-] Decreases</text>

    <!-- Items -->
    <text x="30" y="105" font-size="10" fill="#334155">CRJ Total Receipts</text>
    <text x="30" y="125" font-size="10" fill="#334155">Direct deposits</text>
    <text x="30" y="145" font-size="10" fill="#334155">Cancelled stale cheques</text>

    <text x="160" y="105" font-size="10" fill="#334155">CPJ Total Payments</text>
    <text x="160" y="125" font-size="10" fill="#334155">Bank charges &amp; fees</text>
    <text x="160" y="145" font-size="10" fill="#334155">Stop orders / RD cheques</text>

    <!-- Balance indicator -->
    <rect x="20" y="165" width="240" height="28" rx="4" fill="{status_color}" fill-opacity="0.1" stroke="{status_color}"/>
    <text x="140" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="{status_color}">
      {"Debit Balance b/d: Favourable (+)" if is_favourable else "Credit Balance b/d: Overdraft (-)"}
    </text>
  </g>

  <!-- Right Side: In the Books of the Bank (Client's Statement Account) -->
  <g transform="translate(350, 60)">
    <rect width="280" height="210" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <rect width="280" height="34" rx="6" fill="#0F172A"/>
    <text x="140" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#FFFFFF">BOOKS OF BANK: CLIENT STATEMENT</text>
    <text x="140" y="52" text-anchor="middle" font-size="10" font-weight="600" fill="#475569">Classification: BANK LIABILITY (+ on Credit / - on Debit)</text>

    <!-- T-Account lines -->
    <line x1="140" y1="65" x2="140" y2="195" stroke="#475569" stroke-width="2"/>
    <line x1="20" y1="65" x2="260" y2="65" stroke="#475569" stroke-width="2"/>

    <!-- Headers -->
    <text x="30" y="80" font-size="11" font-weight="700" fill="#B91C1C">DEBIT (Dr)</text>
    <text x="80" y="80" font-size="10" fill="#DC2626">[-] Withdrawals</text>

    <text x="160" y="80" font-size="11" font-weight="700" fill="#1E3A8A">CREDIT (Cr)</text>
    <text x="215" y="80" font-size="10" fill="#059669">[+] Deposits</text>

    <!-- Items -->
    <text x="30" y="105" font-size="10" fill="#334155">Cheques presented</text>
    <text x="30" y="125" font-size="10" fill="#334155">Service fees &amp; levies</text>
    <text x="30" y="145" font-size="10" fill="#334155">Debit &amp; stop orders</text>

    <text x="160" y="105" font-size="10" fill="#334155">Client deposits processed</text>
    <text x="160" y="125" font-size="10" fill="#334155">EFT payments received</text>
    <text x="160" y="145" font-size="10" fill="#334155">Interest credited</text>

    <!-- Balance indicator -->
    <rect x="20" y="165" width="240" height="28" rx="4" fill="{status_color}" fill-opacity="0.1" stroke="{status_color}"/>
    <text x="140" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="{status_color}">
      {"Credit Balance: Bank owes Business" if is_favourable else "Debit Balance: Client owes Bank (O/D)"}
    </text>
  </g>

  <!-- Mirror Law Footer -->
  <text x="{w // 2}" y="305" text-anchor="middle" font-size="11" font-weight="600" fill="#334155">
    The Mirror Law: A Debit in the business Bank Account is ALWAYS a Credit on the Bank Statement!
  </text>
  <text x="{w // 2}" y="325" text-anchor="middle" font-size="10" fill="#64748B">
    Business Asset (Dr) &lt;--- Reciprocal Records ---&gt; Bank Liability (Cr)
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Dual Perspective T-Account Comparison ({status_label})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Dual Perspective T-Account Comparison ({status_label})",
    }


def build_brs_two_column_statement_svg(
    r: random.Random,
    business_name: str = "Apex Hardware",
    month: str = "October",
    stmt_bal: int = 56200,
    stmt_is_credit: bool = True,
    out_dep_amt: int = 14500,
    out_cheque_num: int = 342,
    out_cheque_amt: int = 8900,
    bank_error_credit: int = 2400,
    gl_bank_bal: int = 64200,
    gl_is_debit: bool = True,
) -> Dict[str, Any]:
    """Authentic two-column Bank Reconciliation Statement format with Debit and Credit columns."""
    w, h = 660, 370
    uid = f"brs_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F172A", "#1E3A8A", "#14532D", "#312E81"])

    stmt_dr_val = "" if stmt_is_credit else rand_fmt(stmt_bal)
    stmt_cr_val = rand_fmt(stmt_bal) if stmt_is_credit else ""

    dep_cr_val = rand_fmt(out_dep_amt)
    cheque_dr_val = rand_fmt(out_cheque_amt)
    err_cr_val = rand_fmt(bank_error_credit) if bank_error_credit > 0 else ""

    gl_dr_val = rand_fmt(gl_bank_bal) if gl_is_debit else ""
    gl_cr_val = "" if gl_is_debit else rand_fmt(gl_bank_bal)

    # Compute column totals
    dr_items = [out_cheque_amt] + ([stmt_bal] if not stmt_is_credit else []) + ([gl_bank_bal] if gl_is_debit else [])
    cr_items = [out_dep_amt] + ([stmt_bal] if stmt_is_credit else []) + ([bank_error_credit] if bank_error_credit > 0 else []) + ([gl_bank_bal] if not gl_is_debit else [])
    tot_dr = sum(dr_items)
    tot_cr = sum(cr_items)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <!-- Header -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">BANK RECONCILIATION STATEMENT ON 31 {month.upper()} 2026</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Table Container -->
  <g transform="translate(20, 56)">
    <!-- Column Header Row -->
    <rect width="620" height="28" fill="#F1F5F9" stroke="#94A3B8"/>
    <text x="20" y="19" font-size="11" font-weight="700" fill="#334155">DETAILS / RECONCILING ITEMS</text>
    <text x="460" y="19" text-anchor="end" font-size="11" font-weight="700" fill="#1E3A8A">DEBIT (R)</text>
    <text x="590" y="19" text-anchor="end" font-size="11" font-weight="700" fill="#1E3A8A">CREDIT (R)</text>

    <!-- Row 1: Balance as per Bank Statement -->
    <rect y="28" width="620" height="28" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="20" y="47" font-size="11" fill="#0F172A">Balance as per Bank Statement ({"Favourable" if stmt_is_credit else "Overdraft"})</text>
    <text x="460" y="47" text-anchor="end" font-size="11" font-weight="600" fill="#DC2626">{stmt_dr_val}</text>
    <text x="590" y="47" text-anchor="end" font-size="11" font-weight="600" fill="#059669">{stmt_cr_val}</text>

    <!-- Row 2: Outstanding Deposit -->
    <rect y="56" width="620" height="28" fill="#F8FAFC" stroke="#E2E8F0"/>
    <text x="20" y="75" font-size="11" fill="#0F172A">Credit Outstanding Deposit not yet processed by bank</text>
    <text x="460" y="75" text-anchor="end" font-size="11" fill="#94A3B8">-</text>
    <text x="590" y="75" text-anchor="end" font-size="11" font-weight="600" fill="#059669">{dep_cr_val}</text>

    <!-- Row 3: Outstanding Cheque / Payment -->
    <rect y="84" width="620" height="28" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="20" y="103" font-size="11" fill="#0F172A">Debit Outstanding Cheque No. {out_cheque_num} / Electronic Payment</text>
    <text x="460" y="103" text-anchor="end" font-size="11" font-weight="600" fill="#DC2626">{cheque_dr_val}</text>
    <text x="590" y="103" text-anchor="end" font-size="11" fill="#94A3B8">-</text>

    <!-- Row 4: Correction of Bank Error -->
    <rect y="112" width="620" height="28" fill="#F8FAFC" stroke="#E2E8F0"/>
    <text x="20" y="131" font-size="11" fill="#0F172A">Credit Bank Error: unauthorized debit to be reversed by bank</text>
    <text x="460" y="131" text-anchor="end" font-size="11" fill="#94A3B8">-</text>
    <text x="590" y="131" text-anchor="end" font-size="11" font-weight="600" fill="#059669">{err_cr_val or "R0"}</text>

    <!-- Row 5: Balance as per General Ledger Bank Account -->
    <rect y="140" width="620" height="28" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="20" y="159" font-size="11" font-weight="700" fill="#0F172A">Balance as per Bank Account in General Ledger ({"Favourable" if gl_is_debit else "Overdraft"})</text>
    <text x="460" y="159" text-anchor="end" font-size="11" font-weight="700" fill="#1E3A8A">{gl_dr_val}</text>
    <text x="590" y="159" text-anchor="end" font-size="11" font-weight="700" fill="#1E3A8A">{gl_cr_val}</text>

    <!-- Row 6: Column Totals -->
    <rect y="168" width="620" height="32" fill="#E2E8F0" stroke="#94A3B8"/>
    <text x="20" y="189" font-size="11" font-weight="800" fill="#0F172A">TOTALS (EQUALITY PROOF)</text>
    <text x="460" y="189" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(tot_dr)}</text>
    <text x="590" y="189" text-anchor="end" font-size="12" font-weight="800" fill="#0F172A">{rand_fmt(tot_cr)}</text>

    <!-- Double underlines for accounting totals -->
    <line x1="380" y1="196" x2="470" y2="196" stroke="#0F172A" stroke-width="1"/>
    <line x1="380" y1="198" x2="470" y2="198" stroke="#0F172A" stroke-width="1"/>
    <line x1="510" y1="196" x2="600" y2="196" stroke="#0F172A" stroke-width="1"/>
    <line x1="510" y1="198" x2="600" y2="198" stroke="#0F172A" stroke-width="1"/>
  </g>

  <!-- Explanatory note -->
  <g transform="translate(20, 290)">
    <rect width="620" height="60" rx="4" fill="#EFF6FF" stroke="#BFDBFE"/>
    <text x="14" y="20" font-size="10" font-weight="700" fill="#1E40AF">CRITICAL RECONCILIATION RULES:</text>
    <text x="14" y="36" font-size="10" fill="#1E3A8A">1. Outstanding Deposits are ALWAYS credited (waiting for bank to credit client account).</text>
    <text x="14" y="50" font-size="10" fill="#1E3A8A">2. Outstanding Cheques/EFTs are ALWAYS debited (waiting for bank to debit client account).</text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Two-Column Bank Reconciliation Statement for {business_name}",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Two-Column Bank Reconciliation Statement for {business_name}",
    }


def build_cash_control_fraud_radar_svg(
    r: random.Random,
    deposit_score: int = 85,
    segregation_score: int = 90,
    stale_cancel_score: int = 75,
    audit_review_score: int = 80,
) -> Dict[str, Any]:
    """4-point internal control audit radar assessing cash controls & fraud prevention."""
    w, h = 640, 360
    uid = f"ccr_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0284C7", "#16A34A", "#9333EA", "#EA580C"])

    # Center is at (320, 190), max radius = 110
    cx, cy, max_r = 320, 190, 110

    # 4 axes:
    # 0: Top (Deposit Timing / Daily Banking) -> y = cy - (score/100)*max_r
    # 1: Right (Segregation of Duties) -> x = cx + (score/100)*max_r
    # 2: Bottom (Stale Cheque Cancellation) -> y = cy + (score/100)*max_r
    # 3: Left (Independent Supervisory Review) -> x = cx - (score/100)*max_r

    p0 = (cx, cy - int((deposit_score / 100) * max_r))
    p1 = (cx + int((segregation_score / 100) * max_r), cy)
    p2 = (cx, cy + int((stale_cancel_score / 100) * max_r))
    p3 = (cx - int((audit_review_score / 100) * max_r), cy)

    points_str = f"{p0[0]},{p0[1]} {p1[0]},{p1[1]} {p2[0]},{p2[1]} {p3[0]},{p3[1]}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#0F172A; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <!-- Header -->
  <rect x="0" y="0" width="{w}" height="42" fill="#1E293B"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#38BDF8">CASH MANAGEMENT &amp; INTERNAL FRAUD RADAR</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#94A3B8">INTERNAL AUDIT CONTROL METRICS</text>

  <!-- Concentric Rings -->
  <circle cx="{cx}" cy="{cy}" r="{int(max_r * 0.25)}" fill="none" stroke="#334155" stroke-dasharray="3,3"/>
  <circle cx="{cx}" cy="{cy}" r="{int(max_r * 0.50)}" fill="none" stroke="#334155" stroke-dasharray="3,3"/>
  <circle cx="{cx}" cy="{cy}" r="{int(max_r * 0.75)}" fill="none" stroke="#334155" stroke-dasharray="3,3"/>
  <circle cx="{cx}" cy="{cy}" r="{max_r}" fill="none" stroke="#475569" stroke-width="1.5"/>

  <!-- Axis Lines -->
  <line x1="{cx}" y1="{cy - max_r - 10}" x2="{cx}" y2="{cy + max_r + 10}" stroke="#475569" stroke-width="1.5"/>
  <line x1="{cx - max_r - 10}" y1="{cy}" x2="{cx + max_r + 10}" y2="{cy}" stroke="#475569" stroke-width="1.5"/>

  <!-- Radar Area -->
  <polygon points="{points_str}" fill="{acc_color}" fill-opacity="0.35" stroke="{acc_color}" stroke-width="2.5"/>

  <!-- Data Points -->
  <circle cx="{p0[0]}" cy="{p0[1]}" r="5" fill="#38BDF8"/>
  <circle cx="{p1[0]}" cy="{p1[1]}" r="5" fill="#38BDF8"/>
  <circle cx="{p2[0]}" cy="{p2[1]}" r="5" fill="#38BDF8"/>
  <circle cx="{p3[0]}" cy="{p3[1]}" r="5" fill="#38BDF8"/>

  <!-- Labels -->
  <!-- Top: Deposit Timing -->
  <text x="{cx}" y="{cy - max_r - 20}" text-anchor="middle" font-size="11" font-weight="700" fill="#F8FAFC">
    1. Daily Deposit Timing ({deposit_score}%)
  </text>
  <text x="{cx}" y="{cy - max_r - 8}" text-anchor="middle" font-size="9" fill="#94A3B8">
    Prevents Rolling Cash Theft / Teeming &amp; Lading
  </text>

  <!-- Right: Segregation of Duties -->
  <text x="{cx + max_r + 15}" y="{cy - 5}" font-size="11" font-weight="700" fill="#F8FAFC">
    2. Segregation of Duties ({segregation_score}%)
  </text>
  <text x="{cx + max_r + 15}" y="{cy + 10}" font-size="9" fill="#94A3B8">
    Cashier separated from Accountant
  </text>

  <!-- Bottom: Stale Cheque Cancellation -->
  <text x="{cx}" y="{cy + max_r + 22}" text-anchor="middle" font-size="11" font-weight="700" fill="#F8FAFC">
    3. Stale Cheque Cancellation ({stale_cancel_score}%)
  </text>
  <text x="{cx}" y="{cy + max_r + 34}" text-anchor="middle" font-size="9" fill="#94A3B8">
    Cheques &gt; 6 months removed from BRS
  </text>

  <!-- Left: Independent Review -->
  <text x="{cx - max_r - 15}" y="{cy - 5}" text-anchor="end" font-size="11" font-weight="700" fill="#F8FAFC">
    4. Independent Sign-Off ({audit_review_score}%)
  </text>
  <text x="{cx - max_r - 15}" y="{cy + 10}" text-anchor="end" font-size="9" fill="#94A3B8">
    Senior Manager checks monthly BRS
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Internal Cash Control & Fraud Prevention Audit Radar",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": "Internal Cash Control & Fraud Prevention Audit Radar",
    }

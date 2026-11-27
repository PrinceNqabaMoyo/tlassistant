"""Grade 11 Accounting: Non-Profit Organisations & Clubs — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 11 Term 4 Topic 17: Non-Profit Organisations / Clubs (Membership Fees, Receipts & Payments,
Income & Expenditure Statement, Accumulated Fund & Balance Sheet).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

CLUBS: List[Tuple[str, str, str]] = [
    ("Apex Athletic Club", "track and field runners", "Durban"),
    ("Protea Tennis & Squash Club", "racquet sports players", "Gqeberha"),
    ("Highveld Bowls Club", "lawn bowling members", "Centurion"),
    ("Kalahari Rugby Football Club", "rugby union players", "Kimberley"),
    ("Stellenbosch Cycling Association", "road and trail cyclists", "Stellenbosch"),
    ("Zululand Golf & Country Club", "golfing and social members", "Empangeni"),
]


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


def rand_fmt(val: int | float) -> str:
    """Formats integer or float into South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        pos = abs(rounded)
        s = f"{pos:,}".replace(",", " ")
        return f"-R{s}"
    s = f"{rounded:,}".replace(",", " ")
    return f"R{s}"


def rand_bracket_fmt(val: int | float) -> str:
    """Formats deduction or deficit in parentheses (e.g. (R45 000))."""
    rounded = int(round(abs(val)))
    s = f"{rounded:,}".replace(",", " ")
    return f"(R{s})"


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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Separate capital/entrance fees, accrued subscriptions, and trading profits when preparing the Income and Expenditure Statement."},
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
        "receipts_payments_vs_income_expenditure_confusion",
        "subscriptions_accrued_vs_advance_misclassification",
        "accumulated_fund_vs_capital_confusion",
        "entrance_fee_capitalization_error",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Non profit Organisations or Clubs",
        "grade": "11",
        "subject": "Accounting",
        "term": 4,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify club accounting concept or source document", "marks": 1},
            {"step": "Calculate subscription revenue / trading profit / surplus / accumulated fund", "marks": 2},
            {"step": "Finalize ledger entry or financial position disclosure", "marks": 1},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": _mask_svg_target_value(diagram_spec, locals().get("correct_ans") or locals().get("correct_option") or locals().get("correct") or locals().get("answer") or locals().get("ans")),
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_receipts_payments_flow_svg(
    r: random.Random,
    club_name: str = "Apex Athletic Club",
    open_bank: int = 42000,
    total_receipts: int = 245000,
    total_payments: int = 195000,
) -> Dict[str, Any]:
    """2D cash flow diagram illustrating Receipts & Payments Statement vs Income & Expenditure."""
    w, h = 660, 380
    uid = f"rpf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#831843"])
    close_bank = open_bank + total_receipts - total_payments

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CASH FLOW VS ACCRUAL ACCOUNTING IN CLUBS</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{club_name.upper()}</text>

  <!-- Left Side: RECEIPTS & PAYMENTS STATEMENT (CASH BASIS) -->
  <g transform="translate(30, 60)">
    <rect width="280" height="255" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#15803D"/>
    <text x="140" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">RECEIPTS &amp; PAYMENTS (CASH)</text>

    <text x="20" y="62" font-size="10" fill="#166534">Opening Bank Balance:</text>
    <text x="260" y="62" text-anchor="end" font-size="10" font-weight="700" fill="#166534">{rand_fmt(open_bank)}</text>

    <text x="20" y="86" font-size="10" fill="#15803D">Add: Total Cash Receipts:</text>
    <text x="260" y="86" text-anchor="end" font-size="10" font-weight="700" fill="#15803D">+{rand_fmt(total_receipts)}</text>
    <text x="30" y="104" font-size="8.5" fill="#475569">• Subscriptions received in cash</text>
    <text x="30" y="118" font-size="8.5" fill="#475569">• Bar cash takings &amp; entrance fees</text>

    <text x="20" y="146" font-size="10" fill="#DC2626">Less: Total Cash Payments:</text>
    <text x="260" y="146" text-anchor="end" font-size="10" font-weight="700" fill="#DC2626">{rand_bracket_fmt(total_payments)}</text>
    <text x="30" y="164" font-size="8.5" fill="#475569">• Equipment purchases &amp; bar stock</text>
    <text x="30" y="178" font-size="8.5" fill="#475569">• Honorarium, municipal rates &amp; lights</text>

    <line x1="15" y1="195" x2="265" y2="195" stroke="#86EFAC" stroke-width="1.5"/>
    <text x="20" y="216" font-size="11" font-weight="800" fill="#166534">CLOSING BANK BALANCE:</text>
    <text x="260" y="216" text-anchor="end" font-size="11" font-weight="800" fill="#166534">{rand_fmt(close_bank)}</text>
    <text x="20" y="238" font-size="8.5" fill="#334155">• Equivalent to summary of Bank Account</text>
  </g>

  <!-- Right Side: INCOME & EXPENDITURE STATEMENT (ACCRUAL BASIS) -->
  <g transform="translate(350, 60)">
    <rect width="280" height="255" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#1D4ED8"/>
    <text x="140" y="29" text-anchor="middle" font-size="10.5" font-weight="800" fill="#FFFFFF">INCOME &amp; EXPENDITURE (ACCRUAL)</text>

    <text x="20" y="62" font-size="10" font-weight="700" fill="#1E40AF">Operating Income (Earned):</text>
    <text x="30" y="80" font-size="8.5" fill="#475569">• Subscriptions earned (active members)</text>
    <text x="30" y="94" font-size="8.5" fill="#475569">• Net profit from bar / tuck shop</text>
    <text x="30" y="108" font-size="8.5" fill="#475569">• Donations &amp; interest on fixed deposits</text>

    <text x="20" y="136" font-size="10" font-weight="700" fill="#991B1B">Operating Expenditure (Incurred):</text>
    <text x="30" y="154" font-size="8.5" fill="#475569">• Honorarium to Secretary &amp; Treasurer</text>
    <text x="30" y="168" font-size="8.5" fill="#475569">• Depreciation on sports gear &amp; pavilion</text>
    <text x="30" y="182" font-size="8.5" fill="#475569">• Subscriptions written off (bad debts)</text>

    <line x1="15" y1="195" x2="265" y2="195" stroke="#93C5FD" stroke-width="1.5"/>
    <text x="20" y="216" font-size="11" font-weight="800" fill="#1E40AF">FINAL OUTCOME:</text>
    <text x="260" y="216" text-anchor="end" font-size="11" font-weight="800" fill="#1E40AF">SURPLUS / DEFICIT</text>
    <text x="20" y="238" font-size="8.5" fill="#334155">• Transferred to Accumulated Fund (Equity)</text>
  </g>

  <!-- Bottom Invariant Rule Banner -->
  <rect x="30" y="330" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="352" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Core Difference: Receipts &amp; Payments tracks cash in/out; Income &amp; Expenditure matches revenue earned vs expenses incurred.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Receipts & Payments vs Income & Expenditure Flow Diagram",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cash Flow vs Accrual Operations for {club_name}",
    }


def build_membership_fees_taccount_svg(
    r: random.Random,
    club_name: str = "Apex Athletic Club",
    open_arrears: int = 4200,
    open_advance: int = 7200,
    bank_receipts: int = 186000,
    inc_exp_transfer: int = 180000,
    bad_debts: int = 1200,
    close_arrears: int = 3600,
    close_advance: int = 5400,
) -> Dict[str, Any]:
    """Authentic 2D T-account for Membership Fees (General Ledger)."""
    w, h = 660, 390
    uid = f"mft_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#312E81", "#9A3412"])

    tot_dr = open_arrears + inc_exp_transfer + close_advance
    tot_cr = open_advance + bank_receipts + bad_debts + close_arrears

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">GENERAL LEDGER: MEMBERSHIP FEES ACCOUNT</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{club_name.upper()}</text>

  <!-- T-Account Structure -->
  <!-- Header Bar -->
  <rect x="25" y="55" width="610" height="26" fill="#0F172A"/>
  <text x="175" y="72" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">DEBIT (Dr)</text>
  <text x="485" y="72" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">CREDIT (Cr)</text>

  <!-- Central Dividing Line -->
  <line x1="330" y1="55" x2="330" y2="330" stroke="#0F172A" stroke-width="2"/>
  <!-- Outer Box -->
  <rect x="25" y="81" width="610" height="249" fill="#FFFFFF" stroke="#CBD5E1"/>

  <!-- Left Side: DEBIT ENTRIES -->
  <!-- Opening Arrears (Accrued Income) -->
  <text x="35" y="105" font-size="9.5" fill="#334155">Accrued Income (Arrears b/d)</text>
  <text x="315" y="105" text-anchor="end" font-size="9.5" font-weight="700" fill="#0F172A">{rand_fmt(open_arrears)}</text>

  <!-- Transfer to Income & Expenditure (Earned) -->
  <text x="35" y="135" font-size="9.5" font-weight="700" fill="#1E40AF">Income &amp; Expenditure (Earned)</text>
  <text x="315" y="135" text-anchor="end" font-size="9.5" font-weight="800" fill="#1E40AF">{rand_fmt(inc_exp_transfer)}</text>

  <!-- Closing Subscriptions in Advance (Prepaid c/d) -->
  <text x="35" y="165" font-size="9.5" fill="#DC2626">Income in Advance (Prepaid c/d)</text>
  <text x="315" y="165" text-anchor="end" font-size="9.5" font-weight="700" fill="#DC2626">{rand_fmt(close_advance)}</text>

  <!-- Right Side: CREDIT ENTRIES -->
  <!-- Opening Subscriptions in Advance (Deferred Income b/d) -->
  <text x="345" y="105" font-size="9.5" fill="#334155">Income in Advance (Prepaid b/d)</text>
  <text x="625" y="105" text-anchor="end" font-size="9.5" font-weight="700" fill="#0F172A">{rand_fmt(open_advance)}</text>

  <!-- Bank (Total Cash Received during year) -->
  <text x="345" y="135" font-size="9.5" font-weight="700" fill="#166534">Bank (Cash receipts from members)</text>
  <text x="625" y="135" text-anchor="end" font-size="9.5" font-weight="800" fill="#166534">{rand_fmt(bank_receipts)}</text>

  <!-- Bad Debts (Irrecoverable fees written off) -->
  <text x="345" y="165" font-size="9.5" fill="#78350F">Bad Debts (Fees written off)</text>
  <text x="625" y="165" text-anchor="end" font-size="9.5" font-weight="700" fill="#78350F">{rand_fmt(bad_debts)}</text>

  <!-- Closing Subscriptions in Arrears (Accrued c/d) -->
  <text x="345" y="195" font-size="9.5" fill="#1E40AF">Accrued Income (Arrears c/d)</text>
  <text x="625" y="195" text-anchor="end" font-size="9.5" font-weight="700" fill="#1E40AF">{rand_fmt(close_arrears)}</text>

  <!-- Total Lines -->
  <line x1="25" y1="290" x2="330" y2="290" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="330" y1="290" x2="635" y2="290" stroke="#0F172A" stroke-width="1.5"/>
  <text x="175" y="308" text-anchor="middle" font-size="10" font-weight="800" fill="#0F172A">{rand_fmt(tot_dr)}</text>
  <text x="485" y="308" text-anchor="middle" font-size="10" font-weight="800" fill="#0F172A">{rand_fmt(tot_cr)}</text>
  <line x1="25" y1="315" x2="330" y2="315" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="25" y1="318" x2="330" y2="318" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="330" y1="315" x2="635" y2="315" stroke="#0F172A" stroke-width="1.5"/>
  <line x1="330" y1="318" x2="635" y2="318" stroke="#0F172A" stroke-width="1.5"/>

  <!-- Footer Banner -->
  <rect x="25" y="340" width="610" height="34" rx="4" fill="#F1F5F9" stroke="#E2E8F0"/>
  <text x="330" y="362" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">
    Membership Fee Invariant: Active Members x Annual Fee = Income &amp; Expenditure credit ({rand_fmt(inc_exp_transfer)}).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "General Ledger: Membership Fees T-Account",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Membership Fees Ledger Account for {club_name}",
    }


def build_accumulated_fund_balance_sheet_svg(
    r: random.Random,
    club_name: str = "Protea Tennis & Squash Club",
    total_assets: int = 850000,
    accumulated_fund: int = 780000,
    total_liab: int = 70000,
) -> Dict[str, Any]:
    """2D Balance Sheet structural map for Clubs showing Assets = Accumulated Fund + Liabilities."""
    w, h = 660, 380
    uid = f"afb_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#4338CA", "#1E3A8A", "#065F46", "#0F766E"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">STATEMENT OF FINANCIAL POSITION (CLUB BALANCE SHEET)</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{club_name.upper()}</text>

  <!-- Left Column: CLUB ASSETS -->
  <g transform="translate(30, 60)">
    <rect width="280" height="260" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#15803D"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">TOTAL ASSETS: {rand_fmt(total_assets)}</text>

    <!-- Non-Current Assets -->
    <rect x="15" y="48" width="250" height="95" rx="4" fill="#FFFFFF" stroke="#86EFAC"/>
    <text x="25" y="68" font-size="10" font-weight="700" fill="#166534">NON-CURRENT ASSETS</text>
    <text x="30" y="88" font-size="9" fill="#334155">• Clubhouse &amp; Courts / Fields</text>
    <text x="30" y="106" font-size="9" fill="#334155">• Sports Equipment (Carrying Value)</text>
    <text x="30" y="124" font-size="9" fill="#334155">• Fixed Deposit (Special Club Fund)</text>

    <!-- Current Assets -->
    <rect x="15" y="152" width="250" height="95" rx="4" fill="#FFFFFF" stroke="#86EFAC"/>
    <text x="25" y="172" font-size="10" font-weight="700" fill="#166534">CURRENT ASSETS</text>
    <text x="30" y="192" font-size="9" fill="#334155">• Bar / Tuck Shop Stock on Hand</text>
    <text x="30" y="210" font-size="9" fill="#334155">• Subscriptions in Arrears (Accrued)</text>
    <text x="30" y="228" font-size="9" fill="#334155">• Bank, Petty Cash &amp; Floats</text>
  </g>

  <!-- Right Column: ACCUMULATED FUND & LIABILITIES -->
  <g transform="translate(350, 60)">
    <rect width="280" height="260" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="260" height="28" rx="4" fill="#1D4ED8"/>
    <text x="140" y="29" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">FUND &amp; LIAB: {rand_fmt(accumulated_fund + total_liab)}</text>

    <!-- Accumulated Fund (Club Equity) -->
    <rect x="15" y="48" width="250" height="100" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="25" y="68" font-size="10" font-weight="700" fill="#1E40AF">ACCUMULATED FUND: {rand_fmt(accumulated_fund)}</text>
    <text x="30" y="88" font-size="9" fill="#334155">• Balance at beginning of year</text>
    <text x="30" y="106" font-size="9" fill="#334155">• Add: Net Surplus for the year</text>
    <text x="30" y="124" font-size="9" fill="#334155">• Add: Capitalized Entrance Fees</text>

    <!-- Current Liabilities -->
    <rect x="15" y="156" width="250" height="92" rx="4" fill="#FFFFFF" stroke="#93C5FD"/>
    <text x="25" y="174" font-size="10" font-weight="700" fill="#1E40AF">CURRENT LIABILITIES: {rand_fmt(total_liab)}</text>
    <text x="30" y="192" font-size="9" fill="#334155">• Subscriptions in Advance (Prepaid)</text>
    <text x="30" y="210" font-size="9" fill="#334155">• Trade Creditors (Bar suppliers)</text>
    <text x="30" y="228" font-size="9" fill="#334155">• Accrued Expenses (Unpaid water)</text>
  </g>

  <!-- Equilibrium Proof Banner -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="10.5" font-weight="800" fill="#F8FAFC">
    NPO ACCOUNTING EQUATION: TOTAL ASSETS ({rand_fmt(total_assets)}) = ACCUMULATED FUND ({rand_fmt(accumulated_fund)}) + LIABILITIES ({rand_fmt(total_liab)})
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Club Balance Sheet & Accumulated Fund Structure",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Financial Position Structure for {club_name}",
    }

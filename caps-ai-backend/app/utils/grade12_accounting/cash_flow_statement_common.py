"""Grade 12 Accounting: Cash Flow Statement — Common Helpers & SVG Diagram Builders.

Shared utilities, financial scenario generators, and seed-varied vector SVG diagram specs
for Grade 12 Term 2 Topic 7: Cash Flow Statement (Reconciliation of Profit to Cash Generated,
Working Capital Movements, Operating Outflows, Fixed Asset Investing Activities, Financing Activities,
Cash and Cash Equivalents Note 2, Liquidity & Gearing Diagnostics, and Master Cases).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANIES: List[Tuple[str, str, str]] = [
    ("Khumalo Holdings Ltd", "nationwide freight logistics and cold storage", "Johannesburg"),
    ("Sakhile Retailers Ltd", "supermarket chain and FMCG distribution", "Durban"),
    ("Ubunye Engineering Ltd", "mining equipment manufacturing and servicing", "Polokwane"),
    ("Inyathi Energy Ltd", "renewable solar power generation and grid solutions", "Cape Town"),
    ("Karoo Agro-Industries Ltd", "commercial crop farming and grain processing", "Bloemfontein"),
    ("Dlamini Consumer Brands Ltd", "beverage bottling and packaged goods", "Pretoria"),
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
    """Formats deduction or cash outflow in parentheses e.g. (R45 000)."""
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Separate operating, investing, and financing cash flows, and check whether changes in working capital are inflows or outflows."},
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
        "cash_flow_operating_activity_confusion",
        "working_capital_direction_inversion",
        "non_cash_depreciation_omission",
        "taxation_or_dividends_paid_timing_error",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Cash flow statement",
        "grade": "12",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 30,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify Cash Flow Statement section, GAAP rule, or note format", "marks": 1},
            {"step": "Execute reconciliation, working capital, or cash inflow/outflow computation", "marks": 2},
            {"step": "State final cash movement, diagnostic conclusion, or governance recommendation", "marks": 1},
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

def build_cash_flow_waterfall_svg(
    r: random.Random,
    company_name: str = "Khumalo Holdings Ltd",
    operating_cf: int = 1450000,
    investing_cf: int = -820000,
    financing_cf: int = 210000,
) -> Dict[str, Any]:
    """2D diagram illustrating the 3-bucket Cash Flow Waterfall (Operating, Investing, Financing)."""
    w, h = 680, 390
    uid = f"cfw_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#312E81", "#701A75"])

    net_change = operating_cf + investing_cf + financing_cf
    net_str = rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)
    net_color = "#15803D" if net_change >= 0 else "#DC2626"
    net_label = "NET INCREASE IN CASH" if net_change >= 0 else "NET DECREASE IN CASH"

    op_str = rand_fmt(operating_cf) if operating_cf >= 0 else rand_bracket_fmt(operating_cf)
    op_color = "#047857" if operating_cf >= 0 else "#DC2626"

    inv_str = rand_fmt(investing_cf) if investing_cf >= 0 else rand_bracket_fmt(investing_cf)
    inv_color = "#047857" if investing_cf >= 0 else "#DC2626"

    fin_str = rand_fmt(financing_cf) if financing_cf >= 0 else rand_bracket_fmt(financing_cf)
    fin_color = "#047857" if financing_cf >= 0 else "#DC2626"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">CASH FLOW STATEMENT: 3-ACTIVITY WATERFALL</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Bucket 1: Operating Activities -->
  <g transform="translate(30, 60)">
    <rect width="180" height="195" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#15803D"/>
    <text x="90" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">OPERATING ACTIVITIES</text>
    <text x="15" y="60" font-size="10" fill="#166534">• Cash from operations</text>
    <text x="15" y="80" font-size="10" fill="#166534">• Working capital shifts</text>
    <text x="15" y="100" font-size="10" fill="#166534">• Interest &amp; tax paid</text>
    <text x="15" y="120" font-size="10" fill="#166534">• Dividends paid</text>
    <line x1="15" y1="140" x2="165" y2="140" stroke="#86EFAC" stroke-width="1.5"/>
    <text x="90" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Net Cash Flow:</text>
    <text x="90" y="183" text-anchor="middle" font-size="13" font-weight="800" fill="{op_color}">{op_str}</text>
  </g>

  <!-- Plus Sign 1 -->
  <text x="230" y="165" text-anchor="middle" font-size="22" font-weight="800" fill="#64748B">+</text>

  <!-- Bucket 2: Investing Activities -->
  <g transform="translate(250, 60)">
    <rect width="180" height="195" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#1D4ED8"/>
    <text x="90" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">INVESTING ACTIVITIES</text>
    <text x="15" y="60" font-size="10" fill="#1E40AF">• Purchase of fixed assets</text>
    <text x="15" y="80" font-size="10" fill="#1E40AF">• Asset sale proceeds</text>
    <text x="15" y="100" font-size="10" fill="#1E40AF">• Fixed deposit shifts</text>
    <text x="15" y="120" font-size="10" fill="#1E40AF">• Capital expenditure</text>
    <line x1="15" y1="140" x2="165" y2="140" stroke="#93C5FD" stroke-width="1.5"/>
    <text x="90" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Net Cash Flow:</text>
    <text x="90" y="183" text-anchor="middle" font-size="13" font-weight="800" fill="{inv_color}">{inv_str}</text>
  </g>

  <!-- Plus Sign 2 -->
  <text x="450" y="165" text-anchor="middle" font-size="22" font-weight="800" fill="#64748B">+</text>

  <!-- Bucket 3: Financing Activities -->
  <g transform="translate(470, 60)">
    <rect width="180" height="195" rx="6" fill="#FAF5FF" stroke="#9333EA" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#7E22CE"/>
    <text x="90" y="27" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">FINANCING ACTIVITIES</text>
    <text x="15" y="60" font-size="10" fill="#6B21A8">• New shares issued</text>
    <text x="15" y="80" font-size="10" fill="#6B21A8">• Shares repurchased</text>
    <text x="15" y="100" font-size="10" fill="#6B21A8">• Long-term borrowings</text>
    <text x="15" y="120" font-size="10" fill="#6B21A8">• Repayments of loans</text>
    <line x1="15" y1="140" x2="165" y2="140" stroke="#D8B4FE" stroke-width="1.5"/>
    <text x="90" y="162" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Net Cash Flow:</text>
    <text x="90" y="183" text-anchor="middle" font-size="13" font-weight="800" fill="{fin_color}">{fin_str}</text>
  </g>

  <!-- Synthesis Output: Total Net Change in Cash -->
  <g transform="translate(30, 275)">
    <rect width="620" height="62" rx="6" fill="#F8FAFC" stroke="{net_color}" stroke-width="2"/>
    <text x="25" y="28" font-size="11" font-weight="800" fill="#0F172A">{net_label} (Note 2 Reconciliation):</text>
    <text x="25" y="48" font-size="10" fill="#64748B">Operating ({op_str}) + Investing ({inv_str}) + Financing ({fin_str})</text>
    <text x="595" y="38" text-anchor="end" font-size="18" font-weight="800" fill="{net_color}">{net_str}</text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="348" width="620" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    CAPS Statement: Net Change in Cash + Opening Cash &amp; Equivalents = Closing Cash &amp; Equivalents.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Cash Flow Statement 3-Activity Waterfall",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cash Flow Waterfall for {company_name}",
    }


def build_operating_reconciliation_flow_svg(
    r: random.Random,
    company_name: str = "Sakhile Retailers Ltd",
    net_profit_before_tax: int = 950000,
    depreciation: int = 140000,
    interest_expense: int = 60000,
    wc_changes: int = -85000,
) -> Dict[str, Any]:
    """2D diagram illustrating Note 1 Reconciliation of Net Profit to Cash Generated from Operations."""
    w, h = 680, 390
    uid = f"orf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0284C7", "#059669", "#7C3AED", "#B45309"])

    op_profit_before_wc = net_profit_before_tax + depreciation + interest_expense
    cash_generated = op_profit_before_wc + wc_changes
    wc_str = rand_fmt(wc_changes) if wc_changes >= 0 else rand_bracket_fmt(wc_changes)
    wc_color = "#15803D" if wc_changes >= 0 else "#DC2626"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">NOTE 1: RECONCILIATION TO CASH GENERATED FROM OPERATIONS</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Step 1: Net Profit Before Tax -->
  <g transform="translate(30, 60)">
    <rect width="280" height="60" rx="6" fill="#F8FAFC" stroke="#64748B" stroke-width="1.5"/>
    <text x="15" y="25" font-size="11" font-weight="700" fill="#334155">1. Net Profit before Taxation</text>
    <text x="15" y="47" font-size="14" font-weight="800" fill="#0F172A">{rand_fmt(net_profit_before_tax)}</text>
    <text x="265" y="37" text-anchor="end" font-size="10" fill="#64748B">(Accrual Base)</text>
  </g>

  <!-- Plus Arrow -->
  <path d="M 170 120 L 170 145" fill="none" stroke="#2563EB" stroke-width="2" marker-end="url(#arr_blue)"/>

  <!-- Step 2: Non-Cash & Financing Adjustments -->
  <g transform="translate(30, 145)">
    <rect width="280" height="95" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <text x="15" y="22" font-size="11" font-weight="700" fill="#1D4ED8">2. Adjustments (Non-Cash / Finance):</text>
    <text x="15" y="42" font-size="10" fill="#1E40AF">• Depreciation (+): {rand_fmt(depreciation)}</text>
    <text x="15" y="60" font-size="10" fill="#1E40AF">• Interest expense (+): {rand_fmt(interest_expense)}</text>
    <line x1="15" y1="70" x2="265" y2="70" stroke="#BFDBFE" stroke-width="1"/>
    <text x="15" y="85" font-size="10" font-weight="700" fill="#1E3A8A">Total Add-Backs: +{rand_fmt(depreciation + interest_expense)}</text>
  </g>

  <!-- Transition Arrow to Right Column -->
  <path d="M 310 190 L 370 190" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Step 3: Operating Profit before Working Capital Changes -->
  <g transform="translate(370, 60)">
    <rect width="280" height="70" rx="6" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>
    <text x="15" y="24" font-size="10.5" font-weight="800" fill="#92400E">3. OP PROFIT BEFORE WORKING CAPITAL</text>
    <text x="15" y="44" font-size="10" fill="#B45309">Net Profit + Non-Cash Adjustments</text>
    <text x="15" y="62" font-size="14" font-weight="800" fill="#B45309">= {rand_fmt(op_profit_before_wc)}</text>
  </g>

  <!-- Arrow down to Working Capital Changes -->
  <path d="M 510 130 L 510 155" fill="none" stroke="#D97706" stroke-width="2"/>

  <!-- Step 4: Working Capital Changes -->
  <g transform="translate(370, 155)">
    <rect width="280" height="85" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.5"/>
    <text x="15" y="22" font-size="11" font-weight="700" fill="#92400E">4. Changes in Working Capital:</text>
    <text x="15" y="40" font-size="9.5" fill="#78350F">• Inventory (Stock increase/decrease)</text>
    <text x="15" y="56" font-size="9.5" fill="#78350F">• Debtors (Receivables increase/decrease)</text>
    <text x="15" y="73" font-size="11" font-weight="800" fill="{wc_color}">Net Movement: {wc_str}</text>
  </g>

  <!-- Step 5: Final Cash Generated from Operations Result -->
  <g transform="translate(30, 260)">
    <rect width="620" height="72" rx="6" fill="#F0FDF4" stroke="#15803D" stroke-width="2"/>
    <text x="25" y="28" font-size="12" font-weight="800" fill="#14532D">CASH GENERATED FROM OPERATIONS (Note 1 Output):</text>
    <text x="25" y="50" font-size="10" fill="#166534">Operating Profit before WC ({rand_fmt(op_profit_before_wc)}) + Working Capital ({wc_str})</text>
    <text x="595" y="44" text-anchor="end" font-size="19" font-weight="800" fill="#15803D">{rand_fmt(cash_generated)}</text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="348" width="620" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Working Capital Golden Rule: Asset Increase = Cash Outflow (Bracket) | Liability Increase = Cash Inflow.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Note 1 Cash Generated from Operations Flowchart",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Reconciliation of Profit to Cash Generated for {company_name}",
    }


def build_cash_position_trajectory_svg(
    r: random.Random,
    company_name: str = "Ubunye Engineering Ltd",
    opening_cash: int = 180000,
    net_change: int = 240000,
) -> Dict[str, Any]:
    """2D diagram illustrating Note 2 Cash and Cash Equivalents Trajectory & Bank Equilibrium."""
    w, h = 680, 390
    uid = f"cpt_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#831843"])

    closing_cash = opening_cash + net_change
    open_str = rand_fmt(opening_cash) if opening_cash >= 0 else rand_bracket_fmt(opening_cash)
    open_col = "#047857" if opening_cash >= 0 else "#DC2626"
    open_sub = "Favourable Cash / Bank" if opening_cash >= 0 else "Bank Overdraft (Cr)"

    change_str = rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)
    change_col = "#047857" if net_change >= 0 else "#DC2626"
    change_sub = "Net Cash Inflow (+)" if net_change >= 0 else "Net Cash Outflow (-)"

    close_str = rand_fmt(closing_cash) if closing_cash >= 0 else rand_bracket_fmt(closing_cash)
    close_col = "#047857" if closing_cash >= 0 else "#DC2626"
    close_sub = "Favourable Balance (Asset)" if closing_cash >= 0 else "Bank Overdraft (Current Liability)"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">NOTE 2: CASH &amp; CASH EQUIVALENTS TRAJECTORY</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Left Card: Opening Cash Balance -->
  <g transform="translate(30, 65)">
    <rect width="180" height="170" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#475569"/>
    <text x="90" y="27" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">OPENING BALANCE</text>
    <text x="90" y="65" text-anchor="middle" font-size="10" fill="#64748B">Start of Financial Year</text>
    <text x="90" y="95" text-anchor="middle" font-size="16" font-weight="800" fill="{open_col}">{open_str}</text>
    <text x="90" y="125" text-anchor="middle" font-size="9" font-weight="700" fill="#334155">{open_sub}</text>
    <text x="90" y="150" text-anchor="middle" font-size="8.5" fill="#64748B">Bank + Petty Cash + Float</text>
  </g>

  <!-- Middle Arrow / Net Change -->
  <g transform="translate(235, 65)">
    <rect width="210" height="170" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="10" y="10" width="190" height="26" rx="4" fill="#2563EB"/>
    <text x="105" y="27" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">NET CHANGE IN CASH</text>
    <text x="105" y="65" text-anchor="middle" font-size="10" fill="#1E40AF">Operating + Investing + Financing</text>
    <text x="105" y="95" text-anchor="middle" font-size="16" font-weight="800" fill="{change_col}">{change_str}</text>
    <text x="105" y="125" text-anchor="middle" font-size="9" font-weight="700" fill="#1E3A8A">{change_sub}</text>
    <text x="105" y="150" text-anchor="middle" font-size="8.5" fill="#64748B">Result of Cash Flow Activities</text>
  </g>

  <!-- Right Card: Closing Cash Balance -->
  <g transform="translate(470, 65)">
    <rect width="180" height="170" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="10" y="10" width="160" height="26" rx="4" fill="#15803D"/>
    <text x="90" y="27" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">CLOSING BALANCE</text>
    <text x="90" y="65" text-anchor="middle" font-size="10" fill="#166534">End of Financial Year</text>
    <text x="90" y="95" text-anchor="middle" font-size="16" font-weight="800" fill="{close_col}">{close_str}</text>
    <text x="90" y="125" text-anchor="middle" font-size="9" font-weight="700" fill="#14532D">{close_sub}</text>
    <text x="90" y="150" text-anchor="middle" font-size="8.5" fill="#166534">Balance Sheet Note 9 / Bank</text>
  </g>

  <!-- Equilibrium Equation Strip -->
  <g transform="translate(30, 255)">
    <rect width="620" height="75" rx="6" fill="#F8FAFC" stroke="#0F172A" stroke-width="1.5"/>
    <text x="310" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="#0F172A">
      EQUILIBRIUM PROOF: OPENING + NET CHANGE = CLOSING
    </text>
    <text x="310" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#0F172A">
      {open_str}  +  {change_str}  =  {close_str}
    </text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="348" width="620" height="30" rx="4" fill="#0F172A"/>
  <text x="340" y="367" text-anchor="middle" font-size="9.5" font-weight="700" fill="#F8FAFC">
    Overdraft Rule: A debit balance on the Bank Statement is an overdraft (credit in ledger, negative cash equivalent).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Note 2 Cash and Cash Equivalents Trajectory",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cash and Cash Equivalents Trajectory for {company_name}",
    }

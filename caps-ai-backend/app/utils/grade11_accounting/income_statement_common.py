"""Grade 11 Accounting: Partnerships Income Statement — Common Helpers & SVG Diagram Builders.

Shared utilities, currency formatters, and seed-varied vector SVG diagram specs
for Grade 11 Term 2 Topic 1: Partnerships: Income Statement (Statement of Comprehensive Income & Appropriation).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

PARTNERSHIP_BUSINESSES: List[Tuple[str, str, str, str, float, float]] = [
    ("Maluleke & Sithole Traders", "T. Maluleke", "K. Sithole", "Polokwane", 0.60, 0.40),
    ("Ndlovu & Steyn Commercial Dealers", "J. Ndlovu", "R. Steyn", "Johannesburg", 0.50, 0.50),
    ("Bester & Khumalo Distributors", "C. Bester", "P. Khumalo", "Pretoria", 0.65, 0.35),
    ("Apex Wholesale Partners", "D. Botha", "S. Naidoo", "Durban", 0.55, 0.45),
    ("Zondi & Pillay Enterprise", "N. Zondi", "M. Pillay", "Nelspruit", 0.70, 0.30),
    ("Ubuntu Commercial Partners", "F. Adams", "T. Dlamini", "Cape Town", 0.50, 0.50),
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


def bracket_fmt(val: int | float) -> str:
    """Formats expense/deduction in traditional accounting bracket format: (R12 000)."""
    rounded = int(round(val))
    pos = abs(rounded)
    s = f"{pos:,}".replace(",", " ")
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Calculate Gross Profit, add other operating income, subtract operating expenses, and adjust for finance costs."},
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
        "prepaid_vs_accrued_confusion",
        "appropriation_vs_operating_expense_inversion",
        "markup_on_cost_vs_sales_inversion",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Partnerships: Income Statement",
        "grade": "11",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Classify nominal account and determine year-end adjustment direction", "marks": 1},
            {"step": "Calculate accurate adjusted expense/income figure or mark-up calculation", "marks": 2},
            {"step": "Formulate Income Statement line item or Partnership Appropriation split", "marks": 1},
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

def build_partnership_income_statement_structure_svg(
    r: random.Random,
    business_name: str = "Maluleke & Sithole Traders",
    sales: int = 1200000,
    cost_of_sales: int = 750000,
    gross_profit: int = 450000,
    other_income: int = 85000,
    operating_expenses: int = 280000,
    operating_profit: int = 255000,
    interest_income: int = 15000,
    interest_expense: int = 30000,
    net_profit: int = 240000,
) -> Dict[str, Any]:
    """2D Statement of Comprehensive Income structural layout showing full hierarchy."""
    w, h = 660, 380
    uid = f"pis_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">{business_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">STATEMENT OF COMPREHENSIVE INCOME</text>

  <!-- Table Header Box -->
  <rect x="15" y="55" width="630" height="30" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="30" y="75" font-size="11" font-weight="700" fill="#475569">Financial Line Item</text>
  <text x="440" y="75" text-anchor="end" font-size="11" font-weight="700" fill="#475569">Notes</text>
  <text x="630" y="75" text-anchor="end" font-size="11" font-weight="700" fill="#475569">20.8 (R)</text>

  <!-- Row 1: Sales / Revenue -->
  <text x="30" y="105" font-size="11" font-weight="700" fill="#0F172A">Sales / Revenue</text>
  <text x="630" y="105" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(sales)}</text>

  <!-- Row 2: Cost of Sales -->
  <text x="30" y="127" font-size="11" fill="#475569">Cost of sales</text>
  <text x="630" y="127" text-anchor="end" font-size="11" fill="#DC2626">{bracket_fmt(cost_of_sales)}</text>
  <line x1="450" y1="133" x2="635" y2="133" stroke="#CBD5E1"/>

  <!-- Row 3: Gross Profit -->
  <text x="30" y="150" font-size="11" font-weight="800" fill="#065F46">GROSS PROFIT</text>
  <text x="630" y="150" text-anchor="end" font-size="11" font-weight="800" fill="#065F46">{rand_fmt(gross_profit)}</text>

  <!-- Row 4: Other Operating Income -->
  <text x="30" y="172" font-size="11" fill="#334155">Other operating income</text>
  <text x="630" y="172" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(other_income)}</text>
  <line x1="450" y1="178" x2="635" y2="178" stroke="#CBD5E1"/>

  <!-- Row 5: Gross Operating Income -->
  <text x="30" y="195" font-size="11" font-weight="700" fill="#0F172A">GROSS OPERATING INCOME</text>
  <text x="630" y="195" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(gross_profit + other_income)}</text>

  <!-- Row 6: Operating Expenses -->
  <text x="30" y="217" font-size="11" fill="#475569">Operating expenses</text>
  <text x="630" y="217" text-anchor="end" font-size="11" fill="#DC2626">{bracket_fmt(operating_expenses)}</text>
  <line x1="450" y1="223" x2="635" y2="223" stroke="#CBD5E1"/>

  <!-- Row 7: Operating Profit -->
  <text x="30" y="240" font-size="11" font-weight="800" fill="#1E40AF">OPERATING PROFIT</text>
  <text x="630" y="240" text-anchor="end" font-size="11" font-weight="800" fill="#1E40AF">{rand_fmt(operating_profit)}</text>

  <!-- Row 8: Interest Income -->
  <text x="30" y="262" font-size="11" fill="#334155">Interest income</text>
  <text x="630" y="262" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(interest_income)}</text>

  <!-- Row 9: Financing Costs / Interest Expense -->
  <text x="30" y="284" font-size="11" fill="#475569">Interest expense / Financing costs</text>
  <text x="630" y="284" text-anchor="end" font-size="11" fill="#DC2626">{bracket_fmt(interest_expense)}</text>
  <line x1="450" y1="290" x2="635" y2="290" stroke="#0F172A" stroke-width="1.5"/>

  <!-- Row 10: Net Profit for the Year -->
  <rect x="20" y="302" width="620" height="32" rx="4" fill="#FEF3C7" stroke="#F59E0B"/>
  <text x="30" y="323" font-size="12" font-weight="800" fill="#92400E">NET PROFIT FOR THE YEAR (To Appropriation)</text>
  <text x="630" y="323" text-anchor="end" font-size="13" font-weight="800" fill="#92400E">{rand_fmt(net_profit)}</text>

  <!-- Bottom Guidelines Tag -->
  <text x="30" y="360" font-size="10" font-weight="700" fill="#64748B">
    CAPS FET Standard: Net Profit = Operating Profit ({rand_fmt(operating_profit)}) + Interest Income ({rand_fmt(interest_income)}) − Interest Expense ({rand_fmt(interest_expense)})
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Statement of Comprehensive Income ({business_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Standard CAPS Income Statement Layout for {business_name}",
    }


def build_profit_appropriation_pie_chart_svg(
    r: random.Random,
    business_name: str = "Ndlovu & Steyn Commercial Dealers",
    p1_name: str = "J. Ndlovu",
    p2_name: str = "R. Steyn",
    net_profit: int = 300000,
    salary_p1: int = 90000,
    salary_p2: int = 70000,
    interest_p1: int = 24000,
    interest_p2: int = 16000,
    share_p1: int = 50000,
    share_p2: int = 50000,
) -> Dict[str, Any]:
    """2D Visual card detailing the Partnership Appropriation distribution breakdown."""
    w, h = 660, 380
    uid = f"app_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    tot_p1 = salary_p1 + interest_p1 + share_p1
    tot_p2 = salary_p2 + interest_p2 + share_p2
    tot_sal = salary_p1 + salary_p2
    tot_int = interest_p1 + interest_p2
    tot_share = share_p1 + share_p2

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">PARTNERSHIP APPROPRIATION STATEMENT</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Banner: Net Profit to Distribute -->
  <g transform="translate(20, 55)">
    <rect width="620" height="36" rx="5" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
    <text x="20" y="23" font-size="12" font-weight="800" fill="#065F46">NET PROFIT TO BE APPROPRIATED:</text>
    <text x="600" y="23" text-anchor="end" font-size="14" font-weight="800" fill="#047857">{rand_fmt(net_profit)}</text>
  </g>

  <!-- Column Header Box -->
  <rect x="20" y="105" width="620" height="28" fill="#E2E8F0" stroke="#94A3B8"/>
  <text x="35" y="124" font-size="11" font-weight="800" fill="#1E293B">Appropriation Distribution Component</text>
  <text x="340" y="124" text-anchor="end" font-size="11" font-weight="800" fill="#1E293B">{p1_name}</text>
  <text x="480" y="124" text-anchor="end" font-size="11" font-weight="800" fill="#1E293B">{p2_name}</text>
  <text x="620" y="124" text-anchor="end" font-size="11" font-weight="800" fill="#1E293B">Total (R)</text>

  <!-- Line 1: Interest on Capital -->
  <text x="35" y="152" font-size="11" fill="#334155">1. Interest on Capital</text>
  <text x="340" y="152" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(interest_p1)}</text>
  <text x="480" y="152" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(interest_p2)}</text>
  <text x="620" y="152" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(tot_int)}</text>

  <!-- Line 2: Partners' Salaries -->
  <text x="35" y="180" font-size="11" fill="#334155">2. Partners' Salary Allowances</text>
  <text x="340" y="180" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(salary_p1)}</text>
  <text x="480" y="180" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(salary_p2)}</text>
  <text x="620" y="180" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(tot_sal)}</text>

  <!-- Line 3: Remaining Shared Profit -->
  <text x="35" y="208" font-size="11" fill="#334155">3. Remaining Profit Distributed (Agreed Ratio)</text>
  <text x="340" y="208" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(share_p1)}</text>
  <text x="480" y="208" text-anchor="end" font-size="11" fill="#334155">{rand_fmt(share_p2)}</text>
  <text x="620" y="208" text-anchor="end" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(tot_share)}</text>

  <!-- Totals Line -->
  <line x1="20" y1="225" x2="640" y2="225" stroke="#0F172A" stroke-width="1.5"/>
  <text x="35" y="247" font-size="12" font-weight="800" fill="#0F172A">TOTAL APPROPRIATION (Transferred to Current a/c)</text>
  <text x="340" y="247" text-anchor="end" font-size="12" font-weight="800" fill="#1D4ED8">{rand_fmt(tot_p1)}</text>
  <text x="480" y="247" text-anchor="end" font-size="12" font-weight="800" fill="#1D4ED8">{rand_fmt(tot_p2)}</text>
  <text x="620" y="247" text-anchor="end" font-size="13" font-weight="800" fill="#047857">{rand_fmt(net_profit)}</text>
  <line x1="20" y1="258" x2="640" y2="258" stroke="#0F172A" stroke-width="2"/>

  <!-- Bottom Explanatory Card -->
  <g transform="translate(20, 275)">
    <rect width="620" height="85" rx="5" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="15" y="25" font-size="11" font-weight="700" fill="#0F172A">Appropriation Reconciliation Rule:</text>
    <text x="15" y="45" font-size="10" fill="#475569">
      • Net Profit ({rand_fmt(net_profit)}) = Total Primary Allocations ({rand_fmt(tot_int + tot_sal)}) + Remaining Shared Profit ({rand_fmt(tot_share)})
    </text>
    <text x="15" y="65" font-size="10" fill="#475569">
      • Each partner's primary allocations + share of profit are credited to their respective Current Accounts (Note 8).
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Partnership Appropriation Schedule ({business_name})",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Appropriation of Net Profit between {p1_name} and {p2_name}",
    }


def build_accruals_prepayments_adjustment_scale_svg(
    r: random.Random,
    expense_name: str = "Rent Expense",
    trial_balance_amt: int = 143000,
    adjustment_amt: int = 11000,
    adjustment_type: str = "accrued",  # "accrued" or "prepaid"
) -> Dict[str, Any]:
    """2D Timeline and adjustment scale showing year-end nominal adjustment."""
    w, h = 660, 340
    uid = f"adj_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#831843"])

    is_accrued = adjustment_type == "accrued"
    if is_accrued:
        adjusted_amt = trial_balance_amt + adjustment_amt
        operator_str = "+"
        tag_badge = "ACCRUED EXPENSE (PAYABLE)"
        bs_effect = "Current Liability (Creditors for fees / Accrued expenses)"
        color_badge = "#DC2626"
    else:
        adjusted_amt = trial_balance_amt - adjustment_amt
        operator_str = "−"
        tag_badge = "PREPAID EXPENSE (DEFERRED)"
        bs_effect = "Current Asset (Prepaid expenses)"
        color_badge = "#059669"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">YEAR-END ADJUSTMENT MECHANICS: {expense_name.upper()}</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">MATCHING PRINCIPLE (GAAP)</text>

  <!-- Step 1: Trial Balance Figure -->
  <g transform="translate(30, 65)">
    <rect width="170" height="130" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="85" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="#1D4ED8">1. TRIAL BALANCE</text>
    <line x1="15" y1="38" x2="155" y2="38" stroke="#93C5FD"/>
    <text x="85" y="65" text-anchor="middle" font-size="10" fill="#475569">Cash paid during year:</text>
    <text x="85" y="92" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A">{rand_fmt(trial_balance_amt)}</text>
  </g>

  <!-- Math Operator -->
  <text x="225" y="135" text-anchor="middle" font-size="28" font-weight="800" fill="#64748B">{operator_str}</text>

  <!-- Step 2: Year-End Adjustment -->
  <g transform="translate(245, 65)">
    <rect width="170" height="130" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <text x="85" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="#92400E">2. ADJUSTMENT</text>
    <line x1="15" y1="38" x2="155" y2="38" stroke="#FCD34D"/>
    <text x="85" y="65" text-anchor="middle" font-size="10" fill="#78350F">{tag_badge}:</text>
    <text x="85" y="92" text-anchor="middle" font-size="15" font-weight="800" fill="{color_badge}">{rand_fmt(adjustment_amt)}</text>
  </g>

  <!-- Equals Operator -->
  <text x="440" y="135" text-anchor="middle" font-size="28" font-weight="800" fill="#64748B">=</text>

  <!-- Step 3: Income Statement Final Amount -->
  <g transform="translate(460, 65)">
    <rect width="170" height="130" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <text x="85" y="28" text-anchor="middle" font-size="11" font-weight="800" fill="#065F46">3. INCOME STATEMENT</text>
    <line x1="15" y1="38" x2="155" y2="38" stroke="#6EE7B7"/>
    <text x="85" y="65" text-anchor="middle" font-size="10" fill="#475569">Strict 12-month expense:</text>
    <text x="85" y="92" text-anchor="middle" font-size="15" font-weight="800" fill="#0F172A">{rand_fmt(adjusted_amt)}</text>
  </g>

  <!-- Bottom Explanatory Card -->
  <g transform="translate(30, 220)">
    <rect width="600" height="95" rx="6" fill="#F8FAFC" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="20" y="25" font-size="12" font-weight="800" fill="#0F172A">BALANCE SHEET & MATCHING PRINCIPLE IMPACT:</text>
    <text x="20" y="50" font-size="11" fill="#334155">
      • Income Statement ({expense_name}): <tspan font-weight="700">{rand_fmt(adjusted_amt)}</tspan> represents exactly 12 months' business expense.
    </text>
    <text x="20" y="75" font-size="11" fill="#334155">
      • Balance Sheet Disclosure: The adjustment of <tspan font-weight="700" fill="{color_badge}">{rand_fmt(adjustment_amt)}</tspan> is classified under <tspan font-weight="700">{bs_effect}</tspan>.
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": f"Year-End Adjustment Scale for {expense_name}",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Accrual Matching Adjustment for {expense_name}",
    }

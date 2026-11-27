"""Grade 11 Accounting Term 2 Topic 9: Analysis and Interpretation of Financial Statements — Common Helpers & SVG Builders.

Shared utilities, ratio formatters, financial indicator calculators, and
seed-varied vector SVG diagram specs for Grade 11 Term 2: Analysis & Interpretation.
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Analysis and Intepretation of financial statements.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mokoena & Dlamini Traders", "S. Mokoena & L. Dlamini", "Johannesburg"),
    ("Naidoo & Botha Wholesalers", "R. Naidoo & P. Botha", "Durban"),
    ("Khumalo & Van Wyk Suppliers", "B. Khumalo & J. Van Wyk", "Cape Town"),
    ("Ndlovu & Pillay Outfitters", "L. Ndlovu & M. Pillay", "Gqeberha"),
    ("Sithole & Meyer Merchants", "B. Sithole & H. Meyer", "Pretoria"),
    ("Cele & Venter Distributors", "Z. Cele & G. Venter", "Bloemfontein"),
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
    """Formats a number into a South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        s = f"{abs(rounded):,}".replace(",", " ")
        return f"-R{s}"
    return "R" + f"{rounded:,}".replace(",", " ")


def pct_fmt(val: float | int) -> str:
    """Formats a percentage using a comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    return f"{val:.1f}".replace(".", ",") + "%"


def ratio_fmt(val: float | int) -> str:
    """Formats a ratio to one decimal place with South African comma decimal (e.g. 2,1:1)."""
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}:1"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from a sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, Any]]:
    """Standard deterministic 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Compare the calculated ratio or percentage against liquidity, solvency, profitability, and gearing benchmarks."},
    ]


def md_table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    """Builds a complete Markdown table for worked memorandums."""
    out = ["| " + " | ".join(str(h) for h in headers) + " |"]
    out.append("| " + " | ".join(":---" if i == 0 else "---:" for i in range(len(headers))) + " |")
    for row in rows:
        out.append("| " + " | ".join(str(c) for c in row) + " |")
    return "\n".join(out)


def shuffle_options(r: random.Random, correct: str, wrongs: Sequence[str]) -> Tuple[List[str], int]:
    """Places the correct option at a seeded random position among 3 unique distractors."""
    uniq: List[str] = []
    for w in wrongs:
        if w != correct and w not in uniq:
            uniq.append(w)
    uniq = uniq[:3]
    opts = uniq + [correct]
    r.shuffle(opts)
    return opts, opts.index(correct)


def finish(
    subskill: str,
    q_text: str,
    options: List[str],
    ans_idx: int,
    worked: str,
    hints: List[Dict[str, Any]],
    diagram_spec: Dict[str, Any],
    misconception_tags: List[str] | None = None,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Wraps question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "ratio_formula_inversion_misconception",
        "markup_on_cost_vs_margin_on_sales_confusion",
        "current_ratio_vs_acid_test_inventory_confusion",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Analysis and Intepretation of financial statements",
        "grade": "11",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "State the standard CAPS formula for the financial indicator", "marks": 1},
            {"step": "Substitute exact figures extracted from financial statement notes", "marks": 1},
            {"step": "Calculate indicator with correct unit (%, days, times, or :1) and benchmark commentary", "marks": 2},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": _mask_svg_target_value(diagram_spec, options[ans_idx]),
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY
# =====================================================================

_ACCENTS = ["#1E40AF", "#047857", "#4338CA", "#0F766E", "#7C3AED", "#B45309", "#BE123C"]


def _open(r: random.Random, prefix: str, w: int, h: int, title: str, sub: str) -> Tuple[str, str, str]:
    uid = f"{prefix}_{r.randint(1000, 9999)}"
    acc = pick(r, _ACCENTS)
    head = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" '
        f'style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">\n'
        f'  <!-- seed_entropy:{uid} -->\n'
        f'  <rect x="0" y="0" width="{w}" height="40" fill="{acc}"/>\n'
        f'  <text x="16" y="25" font-size="14" font-weight="700" fill="#FFFFFF">{title}</text>\n'
        f'  <text x="{w - 16}" y="25" text-anchor="end" font-size="11" fill="#E2E8F0">{sub}</text>\n'
    )
    return uid, acc, head


def _spec(svg: str, uid: str, kind_label: str) -> Dict[str, Any]:
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "diagram_id": uid,
        "diagram_type": kind_label,
        "seed_variant": uid,
        "svg": svg,
    }


def build_liquidity_thermometer_gauge_svg(
    r: random.Random,
    current_ratio: float = 2.1,
    acid_test_ratio: float = 1.1,
    firm_name: str = "Mokoena & Dlamini Traders",
) -> Dict[str, Any]:
    """2D dual gauge displaying Current Ratio (2:1 norm) and Acid-Test Ratio (1:1 norm)."""
    w, h = 660, 320
    uid, acc, head = _open(r, "ltg", w, h, "LIQUIDITY BENCHMARK INDICATOR GAUGES", firm_name.upper()[:32])

    cr_str = ratio_fmt(current_ratio)
    at_str = ratio_fmt(acid_test_ratio)

    cr_status = "Optimal" if current_ratio >= 1.8 else "Caution" if current_ratio >= 1.2 else "Critical Risk"
    at_status = "Optimal" if acid_test_ratio >= 1.0 else "Caution" if acid_test_ratio >= 0.7 else "Severe Illiquidity"

    cr_color = "#047857" if current_ratio >= 1.8 else "#D97706" if current_ratio >= 1.2 else "#DC2626"
    at_color = "#047857" if acid_test_ratio >= 1.0 else "#D97706" if acid_test_ratio >= 0.7 else "#DC2626"

    body = f"""
  <!-- Left Gauge: Current Ratio -->
  <g transform="translate(40, 60)">
    <rect width="260" height="230" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="260" height="34" rx="8" fill="#EFF6FF"/>
    <text x="130" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">CURRENT RATIO (CA : CL)</text>

    <!-- Gauge Bar -->
    <rect x="25" y="60" width="210" height="24" rx="4" fill="#E2E8F0"/>
    <rect x="25" y="60" width="70" height="24" fill="#FCA5A5"/>
    <rect x="95" y="60" width="70" height="24" fill="#FDE68A"/>
    <rect x="165" y="60" width="70" height="24" rx="4" fill="#A7F3D0"/>

    <!-- Benchmark Marker at 2:1 -->
    <line x1="165" y1="52" x2="165" y2="92" stroke="#0F172A" stroke-width="3"/>
    <text x="165" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Norm 2:1</text>

    <!-- Result Display -->
    <text x="130" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="{cr_color}">{cr_str}</text>
    <rect x="50" y="165" width="160" height="28" rx="14" fill="{cr_color}22"/>
    <text x="130" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{cr_color}">{cr_status}</text>

    <text x="130" y="212" text-anchor="middle" font-size="10" fill="#64748B">Formula: Current Assets / Current Liabilities</text>
  </g>

  <!-- Right Gauge: Acid-Test Ratio -->
  <g transform="translate(360, 60)">
    <rect width="260" height="230" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="260" height="34" rx="8" fill="#EFF6FF"/>
    <text x="130" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">ACID-TEST RATIO ((CA-Inv) : CL)</text>

    <!-- Gauge Bar -->
    <rect x="25" y="60" width="210" height="24" rx="4" fill="#E2E8F0"/>
    <rect x="25" y="60" width="70" height="24" fill="#FCA5A5"/>
    <rect x="95" y="60" width="70" height="24" fill="#FDE68A"/>
    <rect x="165" y="60" width="70" height="24" rx="4" fill="#A7F3D0"/>

    <!-- Benchmark Marker at 1:1 -->
    <line x1="165" y1="52" x2="165" y2="92" stroke="#0F172A" stroke-width="3"/>
    <text x="165" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Norm 1:1</text>

    <!-- Result Display -->
    <text x="130" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="{at_color}">{at_str}</text>
    <rect x="50" y="165" width="160" height="28" rx="14" fill="{at_color}22"/>
    <text x="130" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{at_color}">{at_status}</text>

    <text x="130" y="212" text-anchor="middle" font-size="10" fill="#64748B">Excludes slow-moving inventories</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "liquidity_thermometer_gauge")


def build_profitability_cascade_waterfall_svg(
    r: random.Random,
    sales: int = 1000000,
    cost_of_sales: int = 600000,
    operating_expenses: int = 250000,
    net_profit: int = 150000,
) -> Dict[str, Any]:
    """2D waterfall chart displaying Sales -> Cost of Sales -> Gross Profit -> Op Expenses -> Net Profit."""
    w, h = 660, 320
    uid, acc, head = _open(r, "pcw", w, h, "PROFITABILITY CASCADE & MARGINS WATERFALL", "INCOME STATEMENT PROPORTIONS")

    gp = sales - cost_of_sales
    gp_pct = (gp / sales) * 100
    np_pct = (net_profit / sales) * 100

    body = f"""
  <!-- Grid lines -->
  <line x1="80" y1="60" x2="600" y2="60" stroke="#E2E8F0"/>
  <line x1="80" y1="120" x2="600" y2="120" stroke="#E2E8F0"/>
  <line x1="80" y1="180" x2="600" y2="180" stroke="#E2E8F0"/>
  <line x1="80" y1="240" x2="600" y2="240" stroke="#CBD5E1" stroke-width="2"/>

  <!-- Bar 1: Sales -->
  <g transform="translate(100, 60)">
    <rect width="70" height="180" rx="4" fill="#3B82F6"/>
    <text x="35" y="-10" text-anchor="middle" font-size="11" font-weight="700" fill="#1D4ED8">{rand_fmt(sales)}</text>
    <text x="35" y="195" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Sales (100%)</text>
  </g>

  <!-- Bar 2: Cost of Sales (Deduction) -->
  <g transform="translate(200, 60)">
    <rect y="0" width="70" height="108" rx="4" fill="#EF4444"/>
    <text x="35" y="-10" text-anchor="middle" font-size="11" font-weight="700" fill="#B91C1C">-{rand_fmt(cost_of_sales)}</text>
    <text x="35" y="195" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Cost of Sales</text>
  </g>

  <!-- Bar 3: Gross Profit -->
  <g transform="translate(300, 132)">
    <rect width="70" height="108" rx="4" fill="#10B981"/>
    <text x="35" y="-10" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">{rand_fmt(gp)}</text>
    <text x="35" y="125" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Gross Profit</text>
    <text x="35" y="137" text-anchor="middle" font-size="9" font-weight="700" fill="#047857">{pct_fmt(gp_pct)}</text>
  </g>

  <!-- Bar 4: Operating Expenses -->
  <g transform="translate(400, 132)">
    <rect y="0" width="70" height="45" rx="4" fill="#F59E0B"/>
    <text x="35" y="-10" text-anchor="middle" font-size="11" font-weight="700" fill="#B45309">-{rand_fmt(operating_expenses)}</text>
    <text x="35" y="125" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Op Expenses</text>
  </g>

  <!-- Bar 5: Net Profit -->
  <g transform="translate(500, 177)">
    <rect width="70" height="63" rx="4" fill="#6366F1"/>
    <text x="35" y="-10" text-anchor="middle" font-size="11" font-weight="700" fill="#4338CA">{rand_fmt(net_profit)}</text>
    <text x="35" y="80" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Net Profit</text>
    <text x="35" y="92" text-anchor="middle" font-size="9" font-weight="700" fill="#4338CA">{pct_fmt(np_pct)}</text>
  </g>

  <!-- Bottom Metric Summary -->
  <rect x="80" y="275" width="510" height="30" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="335" y="295" text-anchor="middle" font-size="11" font-weight="700" fill="{acc}">
    Gross Margin: {pct_fmt(gp_pct)}  |  Markup on Cost: {pct_fmt((gp / cost_of_sales) * 100)}  |  Net Profit on Sales: {pct_fmt(np_pct)}
  </text>
</svg>"""
    return _spec(head + body, uid, "profitability_cascade_waterfall")


def build_working_capital_cycle_timeline_svg(
    r: random.Random,
    stock_holding_days: int = 45,
    debtors_collection_days: int = 35,
    creditors_payment_days: int = 60,
    firm_name: str = "Mokoena & Dlamini Traders",
) -> Dict[str, Any]:
    """2D timeline displaying the Cash Conversion Cycle across inventory, debtors, and creditors."""
    w, h = 660, 300
    uid, acc, head = _open(r, "wcc", w, h, "WORKING CAPITAL CASH CONVERSION CYCLE", firm_name.upper()[:32])

    operating_cycle = stock_holding_days + debtors_collection_days
    cash_cycle = operating_cycle - creditors_payment_days

    body = f"""
  <!-- Operating Cycle Bar -->
  <g transform="translate(60, 70)">
    <rect width="540" height="50" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="270" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#1D4ED8">OPERATING CYCLE ({operating_cycle} DAYS)</text>

    <!-- Stock Holding Segment -->
    <rect x="10" y="28" width="280" height="16" rx="3" fill="#60A5FA"/>
    <text x="150" y="40" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">Stock Holding Period ({stock_holding_days} days)</text>

    <!-- Debtors Collection Segment -->
    <rect x="295" y="28" width="235" height="16" rx="3" fill="#34D399"/>
    <text x="412" y="40" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">Debtors Collection ({debtors_collection_days} days)</text>
  </g>

  <!-- Creditors Financing Window Bar -->
  <g transform="translate(60, 140)">
    <rect width="380" height="42" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
    <text x="190" y="26" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">
      Creditors Payment Period ({creditors_payment_days} days supplier credit)
    </text>
  </g>

  <!-- Cash Financing Gap / Cash Conversion Cycle -->
  <g transform="translate(445, 140)">
    <rect width="155" height="42" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="77" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">CASH DEFICIT GAP</text>
    <text x="77" y="34" text-anchor="middle" font-size="12" font-weight="800" fill="#DC2626">{cash_cycle} DAYS</text>
  </g>

  <!-- Explanatory Footer -->
  <g transform="translate(60, 205)">
    <rect width="540" height="65" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="270" y="25" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">
      Cash Conversion Cycle = Stock Days ({stock_holding_days}) + Debtor Days ({debtors_collection_days}) - Creditor Days ({creditors_payment_days}) = {cash_cycle} days
    </text>
    <text x="270" y="48" text-anchor="middle" font-size="11" fill="#475569">
      {f"The business must finance {cash_cycle} days of working capital using bank overdraft." if cash_cycle > 0 else "Negative cycle: Supplier credit completely funds working capital!"}
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "working_capital_cycle_timeline")


def build_solvency_gearing_gauge_svg(
    r: random.Random,
    solvency_ratio: float = 2.4,
    debt_equity_ratio: float = 0.5,
    firm_name: str = "Mokoena & Dlamini Traders",
) -> Dict[str, Any]:
    """2D dual gauge displaying Solvency Ratio (norm > 1:1, benchmark 2:1) and Debt-Equity Gearing."""
    w, h = 660, 320
    uid, acc, head = _open(r, "sgg", w, h, "SOLVENCY & GEARING FINANCIAL RISK GAUGES", firm_name.upper()[:32])

    solv_str = ratio_fmt(solvency_ratio)
    de_str = ratio_fmt(debt_equity_ratio)

    solv_status = "Soundly Solvent" if solvency_ratio >= 2.0 else "Solvent (Low Buffer)" if solvency_ratio >= 1.2 else "Risk of Insolvency"
    solv_color = "#047857" if solvency_ratio >= 2.0 else "#D97706" if solvency_ratio >= 1.2 else "#DC2626"

    gearing_status = "Low Gearing (Conservative)" if debt_equity_ratio <= 0.5 else "Moderate Gearing" if debt_equity_ratio <= 1.0 else "High Gearing (Aggressive Risk)"
    gearing_color = "#047857" if debt_equity_ratio <= 0.5 else "#D97706" if debt_equity_ratio <= 1.0 else "#DC2626"

    body = f"""
  <!-- Left Gauge: Solvency Ratio -->
  <g transform="translate(40, 60)">
    <rect width="260" height="230" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="260" height="34" rx="8" fill="#EFF6FF"/>
    <text x="130" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">SOLVENCY (TOTAL ASSETS : LIABILITIES)</text>

    <!-- Benchmark visual zones -->
    <rect x="25" y="60" width="210" height="24" rx="4" fill="#E2E8F0"/>
    <rect x="25" y="60" width="70" height="24" fill="#FCA5A5"/>
    <rect x="95" y="60" width="70" height="24" fill="#FDE68A"/>
    <rect x="165" y="60" width="70" height="24" rx="4" fill="#A7F3D0"/>

    <line x1="165" y1="52" x2="165" y2="92" stroke="#0F172A" stroke-width="3"/>
    <text x="165" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Norm 2:1</text>

    <text x="130" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="{solv_color}">{solv_str}</text>
    <rect x="35" y="165" width="190" height="28" rx="14" fill="{solv_color}22"/>
    <text x="130" y="184" text-anchor="middle" font-size="12" font-weight="700" fill="{solv_color}">{solv_status}</text>
    <text x="130" y="212" text-anchor="middle" font-size="10" fill="#64748B">Must exceed 1:1 to avoid bankruptcy</text>
  </g>

  <!-- Right Gauge: Debt-Equity Ratio -->
  <g transform="translate(360, 60)">
    <rect width="260" height="230" rx="8" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="260" height="34" rx="8" fill="#EFF6FF"/>
    <text x="130" y="22" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">DEBT-EQUITY GEARING (NCL : EQUITY)</text>

    <!-- Benchmark visual zones: inverted (lower is safer) -->
    <rect x="25" y="60" width="210" height="24" rx="4" fill="#E2E8F0"/>
    <rect x="25" y="60" width="105" height="24" rx="4" fill="#A7F3D0"/>
    <rect x="130" y="60" width="55" height="24" fill="#FDE68A"/>
    <rect x="185" y="60" width="50" height="24" rx="4" fill="#FCA5A5"/>

    <line x1="130" y1="52" x2="130" y2="92" stroke="#0F172A" stroke-width="3"/>
    <text x="130" y="106" text-anchor="middle" font-size="10" font-weight="700" fill="#0F172A">Ceiling 1:1</text>

    <text x="130" y="145" text-anchor="middle" font-size="28" font-weight="800" fill="{gearing_color}">{de_str}</text>
    <rect x="20" y="165" width="220" height="28" rx="14" fill="{gearing_color}22"/>
    <text x="130" y="184" text-anchor="middle" font-size="11" font-weight="700" fill="{gearing_color}">{gearing_status}</text>
    <text x="130" y="212" text-anchor="middle" font-size="10" fill="#64748B">Higher debt = higher interest commitments</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "solvency_gearing_gauge")


def build_partner_equity_rope_bar_svg(
    r: random.Random,
    overall_rope: float = 16.5,
    fixed_deposit_rate: float = 8.5,
    partner_a_name: str = "S. Mokoena",
    partner_a_rope: float = 19.2,
    partner_b_name: str = "L. Dlamini",
    partner_b_rope: float = 14.1,
    firm_name: str = "Mokoena & Dlamini Traders",
) -> Dict[str, Any]:
    """2D comparative bar chart showing ROPE vs Alternative Bank Fixed Deposit and per-partner returns."""
    w, h = 660, 320
    uid, acc, head = _open(r, "rpe", w, h, "RETURN ON PARTNERS' EQUITY (ROPE) BENCHMARK", firm_name.upper()[:32])

    max_val = max(overall_rope, fixed_deposit_rate, partner_a_rope, partner_b_rope, 25.0)
    scale = 160.0 / max_val

    h_fd = int(fixed_deposit_rate * scale)
    h_tot = int(overall_rope * scale)
    h_a = int(partner_a_rope * scale)
    h_b = int(partner_b_rope * scale)

    body = f"""
  <!-- Baseline grid line -->
  <line x1="60" y1="240" x2="600" y2="240" stroke="#CBD5E1" stroke-width="2"/>

  <!-- Benchmark Fixed Deposit Line -->
  <line x1="60" y1="{240 - h_fd}" x2="600" y2="{240 - h_fd}" stroke="#94A3B8" stroke-dasharray="4" stroke-width="1.5"/>
  <text x="590" y="{235 - h_fd}" text-anchor="end" font-size="10" font-weight="600" fill="#64748B">Bank Fixed Deposit: {pct_fmt(fixed_deposit_rate)}</text>

  <!-- Bar 1: Bank Fixed Deposit -->
  <g transform="translate(100, {240 - h_fd})">
    <rect width="70" height="{h_fd}" rx="4" fill="#94A3B8"/>
    <text x="35" y="-8" text-anchor="middle" font-size="12" font-weight="800" fill="#475569">{pct_fmt(fixed_deposit_rate)}</text>
    <text x="35" y="{h_fd + 18}" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">Fixed Deposit</text>
    <text x="35" y="{h_fd + 30}" text-anchor="middle" font-size="9" fill="#64748B">(Alt. Risk-Free)</text>
  </g>

  <!-- Bar 2: Overall Firm ROPE -->
  <g transform="translate(220, {240 - h_tot})">
    <rect width="70" height="{h_tot}" rx="4" fill="#3B82F6"/>
    <text x="35" y="-8" text-anchor="middle" font-size="12" font-weight="800" fill="#1D4ED8">{pct_fmt(overall_rope)}</text>
    <text x="35" y="{h_tot + 18}" text-anchor="middle" font-size="10" font-weight="700" fill="#1E40AF">Overall ROPE</text>
    <text x="35" y="{h_tot + 30}" text-anchor="middle" font-size="9" fill="#64748B">(Total Firm)</text>
  </g>

  <!-- Bar 3: Partner A ROPE -->
  <g transform="translate(360, {240 - h_a})">
    <rect width="70" height="{h_a}" rx="4" fill="#10B981"/>
    <text x="35" y="-8" text-anchor="middle" font-size="12" font-weight="800" fill="#047857">{pct_fmt(partner_a_rope)}</text>
    <text x="35" y="{h_a + 18}" text-anchor="middle" font-size="10" font-weight="700" fill="#065F46">{partner_a_name[:12]}</text>
    <text x="35" y="{h_a + 30}" text-anchor="middle" font-size="9" fill="#64748B">Return on Equity</text>
  </g>

  <!-- Bar 4: Partner B ROPE -->
  <g transform="translate(480, {240 - h_b})">
    <rect width="70" height="{h_b}" rx="4" fill="#8B5CF6"/>
    <text x="35" y="-8" text-anchor="middle" font-size="12" font-weight="800" fill="#5B21B6">{pct_fmt(partner_b_rope)}</text>
    <text x="35" y="{h_b + 18}" text-anchor="middle" font-size="10" font-weight="700" fill="#5B21B6">{partner_b_name[:12]}</text>
    <text x="35" y="{h_b + 30}" text-anchor="middle" font-size="9" fill="#64748B">Return on Equity</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "partner_equity_rope_bar")

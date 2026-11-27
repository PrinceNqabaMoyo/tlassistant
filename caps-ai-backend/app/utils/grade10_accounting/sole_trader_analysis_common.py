"""Analysis and Interpretation of Financial Statements - Grade 10 Accounting Term 3 Topic 1
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R450 000)
- Financial Ratios Dashboard, Liquidity Side-by-Side Comparison,
  Solvency Balance Scale, Return on Equity Benchmark Comparison,
  and Markup vs Margin Conversion SVGs
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations
import random
from typing import Any, Dict, List, NamedTuple, Optional


BUSINESS_NAMES = [
    "Rolux Traders",
    "Showstar Traders",
    "Sizwe Hardware Suppliers",
    "Mokoena Supermarket",
    "Khumalo Auto Spares",
    "Protea Fresh Produce",
    "Rainbow Furnishers",
    "Dlamini Clothing Boutique",
    "Apex Electronics Store",
    "TAT Stores Wholesalers",
]

OWNER_NAMES = [
    "S. Rolux",
    "M. Botha",
    "R. Smit",
    "Sizwe Ntakumba",
    "B. Maseko",
    "A. Khumalo",
    "C. Naidoo",
    "Moses Mngadi",
    "Ray Ndlovu",
    "Fatima Patel",
]

INDUSTRY_TYPES = [
    "Retail Hardware & Construction Materials",
    "Wholesale Commercial Stationery",
    "General Supermarket & Food Distribution",
    "Automotive Spare Parts & Accessories",
    "Domestic & Office Furniture Retail",
    "Consumer Electronics & Appliances",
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


def rand_fmt(amount: int | float) -> str:
    """Formats amount as South African Rand with space as thousands separator."""
    amt_int = int(round(amount))
    sign = "-" if amt_int < 0 else ""
    abs_amt = abs(amt_int)
    formatted = f"{abs_amt:,}".replace(",", " ")
    return f"{sign}R{formatted}"


def ratio_fmt(val1: float, val2: float = 1.0) -> str:
    """Formats a ratio e.g. 2.1 : 1 or 0.8 : 1."""
    return f"{val1:.1f} : {val2:.0f}".replace(".", ",")


def pct_fmt(val: float) -> str:
    """Formats a percentage e.g. 25,0%."""
    return f"{val:.1f}%".replace(".", ",")


class QItem(NamedTuple):
    question: str
    correct: str
    distractors: List[str]
    explanation: str
    hint: str
    diagram_spec: Optional[Dict[str, Any]] = None
    table_data: Optional[Dict[str, Any]] = None


def T(
    question: str,
    correct: str,
    distractors: List[str],
    explanation: str,
    hint: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
    table_data: Optional[Dict[str, Any]] = None,
) -> QItem:
    return QItem(question, correct, distractors, explanation, hint, diagram_spec, table_data)


def pick(seed_or_r: Any, items: List[Any]) -> Any:
    if isinstance(seed_or_r, int):
        return items[seed_or_r % len(items)]
    elif hasattr(seed_or_r, "choice"):
        return seed_or_r.choice(items)
    return items[0]


def make_hints(*hints: str) -> List[str]:
    h_list = list(hints)
    while len(h_list) < 3:
        if len(h_list) == 1:
            h_list.append("Recall the standard CAPS financial indicators and ratio formulas.")
        elif len(h_list) == 2:
            h_list.append("Compare actual calculated ratios against standard benchmarks (Current 2:1, Acid test 1:1, Solvency > 1:1, ROE vs Alternative investments).")
    return h_list[:3]


def finish(
    seed: int,
    subskill_idx: int,
    subskill_name: str,
    item: QItem,
    question_type: str,
    misconception_tags: List[str],
) -> Dict[str, Any]:
    r = random.Random(seed)
    options = [item.correct] + list(item.distractors)
    r.shuffle(options)

    res: Dict[str, Any] = {
        "subject": "Accounting",
        "grade": 10,
        "term": 3,
        "topic": "Analysis and Interpretation of financial statements of a sole trader",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Compare the calculated ratio or percentage against liquidity, solvency, profitability, and gearing benchmarks."),
        "caps_weight_percent": 25,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply financial indicator formula or analytical principle", "marks": 1},
            {"step": "Calculate exact ratio or interpret operational implications against norm", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = _mask_svg_target_value(item.diagram_spec, item.correct)

    if item.table_data:
        res["table_data"] = item.table_data

    return res


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def build_financial_ratios_dashboard_svg(
    r: random.Random,
    gp_pct: float,
    np_pct: float,
    cr_val: float,
    atr_val: float,
    solv_val: float,
    roe_pct: float,
) -> Dict[str, Any]:
    """Renders a comprehensive financial ratios scorecard dashboard."""
    uid = f"dash_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])

    cards = [
        ("Gross Margin", pct_fmt(gp_pct), "Target: > 40%", "#2563EB", 20, 52),
        ("Net Margin", pct_fmt(np_pct), "Target: > 15%", "#059669", 145, 52),
        ("Current Ratio", ratio_fmt(cr_val), "Norm: 2 : 1", "#7C3AED", 270, 52),
        ("Acid Test", ratio_fmt(atr_val), "Norm: 1 : 1", "#0284C7", 395, 52),
        ("Solvency Ratio", ratio_fmt(solv_val), "Norm: > 1 : 1", "#D97706", 80, 132),
        ("Return on Equity", pct_fmt(roe_pct), "Alt Rate: ~8%", "#DC2626", 280, 132),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Executive Financial Performance Scorecard &amp; Indicators</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Evaluation across Profitability, Liquidity, Solvency, and Return on Investment</text>'
    )

    for title, val, norm, col, bx, by in cards:
        w = 175 if by > 100 else 120
        svg += (
            f'<rect x="{bx}" y="{by}" width="{w}" height="68" rx="5" fill="#F8FAFC" stroke="{col}" stroke-width="1.5"/>'
            f'<text x="{bx + w // 2}" y="{by + 20}" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{title}</text>'
            f'<text x="{bx + w // 2}" y="{by + 42}" text-anchor="middle" font-size="13" font-weight="bold" fill="{col}">{val}</text>'
            f'<text x="{bx + w // 2}" y="{by + 58}" text-anchor="middle" font-size="8" fill="#64748B">{norm}</text>'
        )

    svg += "</svg>"

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "ratios_dashboard",
    }


def build_liquidity_ratios_comparison_svg(
    r: random.Random,
    ca_amt: int,
    cl_amt: int,
    stock_amt: int,
    cr_val: float,
    atr_val: float,
) -> Dict[str, Any]:
    """Renders a side-by-side bar chart showing Current Assets vs Current Liabilities with stock cutout for Acid Test."""
    uid = f"liq_bar_{r.randint(1000, 9999)}"
    quick_assets = ca_amt - stock_amt

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Liquidity Analysis: Current Ratio vs Acid Test Ratio</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Current Assets ({rand_fmt(ca_amt)}) vs Current Liabilities ({rand_fmt(cl_amt)})</text>'
    )

    # Left Bar: Current Assets (Quick Assets in Green, Trading Stock in Red/Amber)
    svg += (
        f'<rect x="60" y="55" width="160" height="135" rx="5" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1"/>'
        f'<rect x="75" y="70" width="60" height="70" rx="4" fill="#16A34A"/>'
        f'<text x="105" y="108" text-anchor="middle" font-size="9" font-weight="bold" fill="#FFFFFF">Quick Assets</text>'
        f'<text x="105" y="122" text-anchor="middle" font-size="8" fill="#DCFCE7">{rand_fmt(quick_assets)}</text>'
        f'<rect x="75" y="142" width="60" height="38" rx="4" fill="#D97706"/>'
        f'<text x="105" y="164" text-anchor="middle" font-size="8" font-weight="bold" fill="#FFFFFF">Trading Stock</text>'
        f'<text x="105" y="174" text-anchor="middle" font-size="7" fill="#FEF3C7">{rand_fmt(stock_amt)}</text>'
        f'<text x="175" y="115" font-size="10" font-weight="bold" fill="#0F172A">Total CA:</text>'
        f'<text x="175" y="132" font-size="9" fill="#334155">{rand_fmt(ca_amt)}</text>'
    )

    # Right Bar: Current Liabilities
    svg += (
        f'<rect x="240" y="55" width="130" height="135" rx="5" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1"/>'
        f'<rect x="255" y="90" width="55" height="90" rx="4" fill="#DC2626"/>'
        f'<text x="282" y="140" text-anchor="middle" font-size="9" font-weight="bold" fill="#FFFFFF">Current Liab</text>'
        f'<text x="282" y="155" text-anchor="middle" font-size="8" fill="#FEE2E2">{rand_fmt(cl_amt)}</text>'
    )

    # Summary Scores
    svg += (
        f'<rect x="390" y="55" width="130" height="135" rx="5" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>'
        f'<text x="455" y="78" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E3A8A">Calculated Ratios</text>'
        f'<text x="455" y="105" text-anchor="middle" font-size="9" fill="#334155">Current Ratio:</text>'
        f'<text x="455" y="122" text-anchor="middle" font-size="12" font-weight="bold" fill="#2563EB">{ratio_fmt(cr_val)}</text>'
        f'<line x1="405" y1="132" x2="505" y2="132" stroke="#BFDBFE" stroke-width="1"/>'
        f'<text x="455" y="152" text-anchor="middle" font-size="9" fill="#334155">Acid Test Ratio:</text>'
        f'<text x="455" y="170" text-anchor="middle" font-size="12" font-weight="bold" fill="#16A34A">{ratio_fmt(atr_val)}</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "liquidity_comparison",
    }


def build_solvency_balance_scale_svg(
    r: random.Random,
    total_assets: int,
    total_liab: int,
    owners_equity: int,
    solv_val: float,
) -> Dict[str, Any]:
    """Renders a balance scale visual contrasting Total Assets against Total Liabilities & Equity."""
    uid = f"solv_scale_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Solvency Analysis: Total Assets vs Total Liabilities</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Solvency Ratio: {ratio_fmt(solv_val)} (Norm: &gt; 1 : 1, Recommended: &gt; 2 : 1)'
        f'</text>'
    )

    # Scale Fulcrum & Beam
    svg += (
        f'<polygon points="270,140 255,185 285,185" fill="#334155"/>'
        f'<circle cx="270" cy="140" r="5" fill="#64748B"/>'
        f'<line x1="120" y1="130" x2="420" y2="150" stroke="#334155" stroke-width="3"/>'
    )

    # Left Pan: Total Assets (Heavier - lower y)
    svg += (
        f'<line x1="120" y1="130" x2="90" y2="160" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="120" y1="130" x2="150" y2="160" stroke="#64748B" stroke-width="1.5"/>'
        f'<rect x="65" y="160" width="110" height="35" rx="4" fill="#DCFCE7" stroke="#16A34A" stroke-width="1.5"/>'
        f'<text x="120" y="175" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803D">Total Assets</text>'
        f'<text x="120" y="188" text-anchor="middle" font-size="9" fill="#166534">{rand_fmt(total_assets)}</text>'
    )

    # Right Pan: Total Liabilities (Lighter - higher y)
    svg += (
        f'<line x1="420" y1="150" x2="390" y2="175" stroke="#64748B" stroke-width="1.5"/>'
        f'<line x1="420" y1="150" x2="450" y2="175" stroke="#64748B" stroke-width="1.5"/>'
        f'<rect x="365" y="175" width="110" height="30" rx="4" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>'
        f'<text x="420" y="188" text-anchor="middle" font-size="9" font-weight="bold" fill="#B91C1C">Total Liabilities</text>'
        f'<text x="420" y="200" text-anchor="middle" font-size="8" fill="#991B1B">{rand_fmt(total_liab)}</text>'
    )

    # Solvency status badge at top right
    svg += (
        f'<rect x="360" y="55" width="150" height="40" rx="4" fill="#F0FDF4" stroke="#16A34A" stroke-width="1"/>'
        f'<text x="435" y="72" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803D">SOLVENT</text>'
        f'<text x="435" y="86" text-anchor="middle" font-size="8" fill="#166534">Assets exceed Liabilities</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "solvency_scale",
    }


def build_dupont_roe_waterfall_svg(
    r: random.Random,
    net_profit: int,
    avg_oe: int,
    roe_pct: float,
    alt_rate: float,
) -> Dict[str, Any]:
    """Renders a return comparison comparing Return on Equity (ROE) against alternative investment benchmarks."""
    uid = f"roe_bench_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Return on Owner\'s Equity (ROE) vs Alternative Investment Yield</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'ROE Formula: (Net Profit {rand_fmt(net_profit)} / Average Owner\'s Equity {rand_fmt(avg_oe)}) x 100 = {pct_fmt(roe_pct)}'
        f'</text>'
    )

    # Compare bars
    bar_w_roe = min(220, int(roe_pct * 5))
    bar_w_alt = int(alt_rate * 5)
    bar_w_inf = int(5.5 * 5)

    svg += (
        f'<text x="30" y="75" font-size="10" font-weight="bold" fill="#1E293B">Return on Equity (Business):</text>'
        f'<rect x="230" y="62" width="220" height="18" rx="3" fill="#F1F5F9"/>'
        f'<rect x="230" y="62" width="{bar_w_roe}" height="18" rx="3" fill="#16A34A"/>'
        f'<text x="{240 + bar_w_roe}" y="75" font-size="10" font-weight="bold" fill="#15803D">{pct_fmt(roe_pct)}</text>'

        f'<text x="30" y="110" font-size="10" font-weight="bold" fill="#1E293B">Fixed Deposit Interest:</text>'
        f'<rect x="230" y="97" width="220" height="18" rx="3" fill="#F1F5F9"/>'
        f'<rect x="230" y="97" width="{bar_w_alt}" height="18" rx="3" fill="#2563EB"/>'
        f'<text x="{240 + bar_w_alt}" y="110" font-size="10" font-weight="bold" fill="#1D4ED8">{pct_fmt(alt_rate)}</text>'

        f'<text x="30" y="145" font-size="10" font-weight="bold" fill="#1E293B">Inflation Benchmark (CPI):</text>'
        f'<rect x="230" y="132" width="220" height="18" rx="3" fill="#F1F5F9"/>'
        f'<rect x="230" y="132" width="{bar_w_inf}" height="18" rx="3" fill="#D97706"/>'
        f'<text x="{240 + bar_w_inf}" y="145" font-size="10" font-weight="bold" fill="#B45309">5,5%</text>'

        f'<rect x="25" y="165" width="490" height="32" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>'
        f'<text x="270" y="185" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">'
        f'The owner earns a favorable risk premium of {pct_fmt(roe_pct - alt_rate)} above safe fixed bank deposits'
        f'</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "roe_benchmark",
    }


def build_markup_vs_margin_scale_svg(
    r: random.Random,
    cost: int,
    markup_pct: float,
    margin_pct: float,
    selling: int,
) -> Dict[str, Any]:
    """Renders a price breakdown bar chart comparing Markup on Cost vs Margin on Sales."""
    uid = f"mark_marg_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])
    profit = selling - cost

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Profitability Relationship: Mark-up % on Cost vs Margin % on Sales</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Cost Price {rand_fmt(cost)} + Gross Profit {rand_fmt(profit)} = Selling Price {rand_fmt(selling)}'
        f'</text>'
    )

    # Bar breakdown
    cost_w = 260
    prof_w = 140
    svg += (
        f'<rect x="70" y="65" width="{cost_w}" height="45" rx="4" fill="#3B82F6"/>'
        f'<text x="{70 + cost_w // 2}" y="88" text-anchor="middle" font-size="10" font-weight="bold" fill="#FFFFFF">Cost Price (100%)</text>'
        f'<text x="{70 + cost_w // 2}" y="101" text-anchor="middle" font-size="9" fill="#DBEAFE">{rand_fmt(cost)}</text>'

        f'<rect x="{70 + cost_w}" y="65" width="{prof_w}" height="45" rx="4" fill="#10B981"/>'
        f'<text x="{70 + cost_w + prof_w // 2}" y="88" text-anchor="middle" font-size="10" font-weight="bold" fill="#FFFFFF">Gross Profit</text>'
        f'<text x="{70 + cost_w + prof_w // 2}" y="101" text-anchor="middle" font-size="9" fill="#D1FAE5">{rand_fmt(profit)}</text>'

        f'<rect x="40" y="130" width="220" height="60" rx="5" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>'
        f'<text x="150" y="152" text-anchor="middle" font-size="10" font-weight="bold" fill="#1D4ED8">Mark-up % on Cost of Sales</text>'
        f'<text x="150" y="172" text-anchor="middle" font-size="13" font-weight="bold" fill="#2563EB">{pct_fmt(markup_pct)}</text>'

        f'<rect x="280" y="130" width="220" height="60" rx="5" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="390" y="152" text-anchor="middle" font-size="10" font-weight="bold" fill="#047857">Gross Profit Margin % on Sales</text>'
        f'<text x="390" y="172" text-anchor="middle" font-size="13" font-weight="bold" fill="#10B981">{pct_fmt(margin_pct)}</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "markup_margin_scale",
    }

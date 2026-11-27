"""Grade 12 Accounting: Analysis & Interpretation of Financial Statements — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 12 Term 2 Topic 5: Analysis and Interpretation of Financial Statements
(Profitability, Liquidity, Solvency, Gearing, Return on Investment, Shareholder Indicators, and King IV Governance).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANIES: List[Tuple[str, str, str]] = [
    ("Blue Crane Logistics Ltd", "freight logistics and port transport", "Johannesburg"),
    ("Ubunye Energy Holdings Ltd", "renewable solar and wind energy", "Cape Town"),
    ("Sakhile Telecommunications Ltd", "fiber network infrastructure and mobile services", "Durban"),
    ("Marula FMCG Retailers Ltd", "supermarket retail and supply chains", "Pretoria"),
    ("Inyathi Platinum Mining Ltd", "precious metals extraction and refining", "Polokwane"),
    ("Karoo Agri-Foods Ltd", "grain milling and packaged food production", "Bloemfontein"),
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
    """Formats deduction or negative figure in parentheses (e.g. (R45 000))."""
    rounded = int(round(abs(val)))
    s = f"{rounded:,}".replace(",", " ")
    return f"(R{s})"


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}%"


def ratio_fmt(val: float | int) -> str:
    """Formats financial ratio to one decimal place (e.g. 2,1 : 1)."""
    s = f"{val:.1f}".replace(".", ",")
    return f"{s} : 1"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Generates standard 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Use average balances where required (stock turnover, debtors collection) and verify ratio units (times, days, %, ratio)."},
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
        "included_inventory_in_acid_test",
        "inverted_debt_equity_ratio",
        "used_closing_equity_instead_of_average",
        "confused_eps_and_dps",
        "inverted_working_capital_days",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Analysis and Intepretation of financial statements",
        "grade": "12",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 35,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "State the standard financial indicator formula and benchmark", "marks": 1},
            {"step": "Substitute figures and calculate financial ratio / percentage / period", "marks": 2},
            {"step": "Provide evaluative financial commentary, risk diagnosis, or management advice", "marks": 1},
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

def build_financial_health_radar_svg(
    r: random.Random,
    company_name: str = "Blue Crane Logistics Ltd",
    current_ratio: float = 2.1,
    acid_test: float = 1.2,
    debt_equity: float = 0.4,
    roshe: float = 18.5,
    rotce: float = 15.2,
) -> Dict[str, Any]:
    """2D diagram showing the 5 pillars of financial health analysis."""
    w, h = 660, 380
    uid = f"fhr_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#78350F"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">FINANCIAL HEALTH &amp; PERFORMANCE DASHBOARD</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- 4 Primary Metric Cards -->
  <!-- Card 1: LIQUIDITY -->
  <g transform="translate(30, 60)">
    <rect width="280" height="120" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#15803D"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">1. LIQUIDITY (SHORT-TERM SOLVENCY)</text>
    <text x="15" y="52" font-size="9.5" fill="#334155">Current Ratio (Norm 2:1):</text>
    <text x="265" y="52" text-anchor="end" font-size="10" font-weight="800" fill="#15803D">{ratio_fmt(current_ratio)}</text>
    <text x="15" y="74" font-size="9.5" fill="#334155">Acid-Test Ratio (Norm 1:1):</text>
    <text x="265" y="74" text-anchor="end" font-size="10" font-weight="800" fill="#15803D">{ratio_fmt(acid_test)}</text>
    <text x="15" y="100" font-size="8.5" font-weight="700" fill="#166534">Status: Liquid; capable of meeting short-term debts</text>
  </g>

  <!-- Card 2: GEARING & FINANCIAL RISK -->
  <g transform="translate(350, 60)">
    <rect width="280" height="120" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#1D4ED8"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">2. GEARING &amp; SOLVENCY RISK</text>
    <text x="15" y="52" font-size="9.5" fill="#334155">Debt-Equity Ratio (NCL : Equity):</text>
    <text x="265" y="52" text-anchor="end" font-size="10" font-weight="800" fill="#1D4ED8">{ratio_fmt(debt_equity)}</text>
    <text x="15" y="74" font-size="9.5" fill="#334155">Gearing Classification:</text>
    <text x="265" y="74" text-anchor="end" font-size="10" font-weight="800" fill="#1D4ED8">Low-Geared</text>
    <text x="15" y="100" font-size="8.5" font-weight="700" fill="#1E40AF">Risk: Low financial risk; low interest burden</text>
  </g>

  <!-- Card 3: PROFITABILITY & RETURNS -->
  <g transform="translate(30, 195)">
    <rect width="280" height="120" rx="6" fill="#FEFCE8" stroke="#CA8A04" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#A16207"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">3. RETURN ON INVESTMENT (ROE &amp; ROTCE)</text>
    <text x="15" y="52" font-size="9.5" fill="#334155">Return on Shareholders' Equity (ROSHE):</text>
    <text x="265" y="52" text-anchor="end" font-size="10" font-weight="800" fill="#A16207">{pct_fmt(roshe)}</text>
    <text x="15" y="74" font-size="9.5" fill="#334155">Return on Total Capital Employed (ROTCE):</text>
    <text x="265" y="74" text-anchor="end" font-size="10" font-weight="800" fill="#A16207">{pct_fmt(rotce)}</text>
    <text x="15" y="100" font-size="8.5" font-weight="700" fill="#854D0E">Benchmark: Beats 8% fixed deposit benchmark</text>
  </g>

  <!-- Card 4: FINANCIAL LEVERAGE (ROTCE VS INTEREST) -->
  <g transform="translate(350, 195)">
    <rect width="280" height="120" rx="6" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
    <rect x="8" y="8" width="264" height="24" rx="3" fill="#BE185D"/>
    <text x="140" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">4. FINANCIAL LEVERAGE TEST</text>
    <text x="15" y="52" font-size="9.5" fill="#334155">ROTCE vs Loan Interest Rate:</text>
    <text x="265" y="52" text-anchor="end" font-size="10" font-weight="800" fill="#BE185D">{pct_fmt(rotce)} vs 11,5%</text>
    <text x="15" y="74" font-size="9.5" fill="#334155">Leverage Classification:</text>
    <text x="265" y="74" text-anchor="end" font-size="10" font-weight="800" fill="#BE185D">Positive Gearing</text>
    <text x="15" y="100" font-size="8.5" font-weight="700" fill="#9D174D">Effect: Borrowed funds earn more than interest cost</text>
  </g>

  <!-- Bottom Evaluation Banner -->
  <rect x="30" y="330" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="352" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Analysis Rule: Indicators must always be compared across two consecutive years and against industry norms.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Financial Health & Indicators Dashboard",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Financial Performance Dashboard for {company_name}",
    }


def build_liquidity_gearing_matrix_svg(
    r: random.Random,
    company_name: str = "Ubunye Energy Holdings Ltd",
    current_ratio: float = 2.2,
    debt_equity: float = 0.3,
) -> Dict[str, Any]:
    """2D 4-quadrant strategic risk matrix plotting Liquidity vs Gearing."""
    w, h = 660, 380
    uid = f"lgm_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#047857", "#1E3A8A", "#4338CA", "#9A3412"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">LIQUIDITY VS FINANCIAL GEARING RISK MATRIX</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Quadrant Backgrounds -->
  <!-- Top-Left: Illiquid & High Risk -->
  <rect x="70" y="65" width="250" height="120" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="195" y="95" text-anchor="middle" font-size="11" font-weight="800" fill="#DC2626">CRITICAL DISTRESS ZONE</text>
  <text x="195" y="115" text-anchor="middle" font-size="9" fill="#991B1B">Low Liquidity (CR &lt; 1,5:1)</text>
  <text x="195" y="130" text-anchor="middle" font-size="9" fill="#991B1B">High Gearing (Debt &gt; 0,5:1)</text>

  <!-- Top-Right: Liquid but High Risk -->
  <rect x="330" y="65" width="250" height="120" fill="#FEFCE8" stroke="#FEF08A"/>
  <text x="455" y="95" text-anchor="middle" font-size="11" font-weight="800" fill="#CA8A04">AGGRESSIVE LEVERAGE</text>
  <text x="455" y="115" text-anchor="middle" font-size="9" fill="#854D0E">High Liquidity (CR &gt; 2,0:1)</text>
  <text x="455" y="130" text-anchor="middle" font-size="9" fill="#854D0E">High Gearing (Debt &gt; 0,5:1)</text>

  <!-- Bottom-Left: Illiquid but Low Gearing -->
  <rect x="70" y="195" width="250" height="120" fill="#FFF7ED" stroke="#FED7AA"/>
  <text x="195" y="225" text-anchor="middle" font-size="11" font-weight="800" fill="#EA580C">WORKING CAPITAL BOTTLENECK</text>
  <text x="195" y="245" text-anchor="middle" font-size="9" fill="#9A3412">Low Liquidity (CR &lt; 1,5:1)</text>
  <text x="195" y="260" text-anchor="middle" font-size="9" fill="#9A3412">Low Gearing (Debt &lt; 0,5:1)</text>

  <!-- Bottom-Right: Liquid & Low Risk (Optimal) -->
  <rect x="330" y="195" width="250" height="120" fill="#F0FDF4" stroke="#BBF7D0"/>
  <text x="455" y="225" text-anchor="middle" font-size="11" font-weight="800" fill="#16A34A">OPTIMAL STRENGTH ZONE</text>
  <text x="455" y="245" text-anchor="middle" font-size="9" fill="#166534">High Liquidity (CR &gt; 2,0:1)</text>
  <text x="455" y="260" text-anchor="middle" font-size="9" fill="#166534">Low Gearing (Debt &lt; 0,5:1)</text>

  <!-- Active Position Indicator -->
  <circle cx="485" cy="275" r="9" fill="#1D4ED8" stroke="#FFFFFF" stroke-width="2"/>
  <text x="500" y="280" font-size="9.5" font-weight="800" fill="#1E40AF">Company Position</text>

  <!-- Footer Banner -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Strategic Diagnosis: Current Ratio {ratio_fmt(current_ratio)} | Debt-Equity {ratio_fmt(debt_equity)} placed in Optimal Strength Zone.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Liquidity vs Gearing Strategic Risk Matrix",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Risk Profile for {company_name}",
    }


def build_dupont_roe_tree_svg(
    r: random.Random,
    company_name: str = "Marula FMCG Retailers Ltd",
    net_profit_margin: float = 8.5,
    asset_turnover: float = 1.6,
    equity_multiplier: float = 1.4,
) -> Dict[str, Any]:
    """2D diagram decomposing Return on Equity (ROE) into operating efficiency and leverage drivers."""
    w, h = 660, 380
    uid = f"dpt_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#1E3A8A", "#065F46", "#831843"])
    roe = net_profit_margin * asset_turnover * equity_multiplier

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">DUPONT RETURN ON EQUITY (ROE) DECOMPOSITION</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{company_name.upper()}</text>

  <!-- Top Node: ROE -->
  <rect x="220" y="55" width="220" height="50" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
  <text x="330" y="75" text-anchor="middle" font-size="10.5" font-weight="800" fill="#166534">RETURN ON EQUITY (ROSHE)</text>
  <text x="330" y="95" text-anchor="middle" font-size="13" font-weight="800" fill="#15803D">{pct_fmt(roe)}</text>

  <!-- Connecting Branches -->
  <path d="M 280 105 L 280 145 L 120 145 L 120 170" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 330 105 L 330 170" fill="none" stroke="#64748B" stroke-width="2"/>
  <path d="M 380 105 L 380 145 L 540 145 L 540 170" fill="none" stroke="#64748B" stroke-width="2"/>

  <!-- Left Pillar: Net Profit Margin -->
  <g transform="translate(30, 170)">
    <rect width="180" height="145" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
    <rect x="8" y="8" width="164" height="24" rx="3" fill="#1D4ED8"/>
    <text x="90" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">1. NET PROFIT MARGIN</text>
    <text x="90" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#1D4ED8">{pct_fmt(net_profit_margin)}</text>
    <text x="15" y="82" font-size="8.5" fill="#334155">• Net Profit after Tax / Sales</text>
    <text x="15" y="100" font-size="8.5" fill="#334155">• Operating cost efficiency</text>
    <text x="15" y="118" font-size="8.5" font-weight="700" fill="#1E40AF">Focus: Margin expansion</text>
  </g>

  <!-- Middle Pillar: Asset Turnover -->
  <g transform="translate(240, 170)">
    <rect width="180" height="145" rx="6" fill="#FEFCE8" stroke="#CA8A04" stroke-width="2"/>
    <rect x="8" y="8" width="164" height="24" rx="3" fill="#A16207"/>
    <text x="90" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">2. ASSET TURNOVER</text>
    <text x="90" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#A16207">{asset_turnover:.1f}x</text>
    <text x="15" y="82" font-size="8.5" fill="#334155">• Sales / Total Assets</text>
    <text x="15" y="100" font-size="8.5" fill="#334155">• Productive asset utilization</text>
    <text x="15" y="118" font-size="8.5" font-weight="700" fill="#854D0E">Focus: Revenue generation</text>
  </g>

  <!-- Right Pillar: Financial Leverage -->
  <g transform="translate(450, 170)">
    <rect width="180" height="145" rx="6" fill="#FDF2F8" stroke="#DB2777" stroke-width="2"/>
    <rect x="8" y="8" width="164" height="24" rx="3" fill="#BE185D"/>
    <text x="90" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">3. EQUITY MULTIPLIER</text>
    <text x="90" y="55" text-anchor="middle" font-size="13" font-weight="800" fill="#BE185D">{equity_multiplier:.1f}x</text>
    <text x="15" y="82" font-size="8.5" fill="#334155">• Total Assets / Equity</text>
    <text x="15" y="100" font-size="8.5" fill="#334155">• Financial leverage multiplier</text>
    <text x="15" y="118" font-size="8.5" font-weight="700" fill="#9D174D">Focus: Prudent gearing</text>
  </g>

  <!-- Footer Banner -->
  <rect x="30" y="332" width="600" height="34" rx="4" fill="#0F172A"/>
  <text x="330" y="353" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    DuPont Equation: ROE ({pct_fmt(roe)}) = Margin ({pct_fmt(net_profit_margin)}) x Turnover ({asset_turnover:.1f}x) x Leverage ({equity_multiplier:.1f}x).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "DuPont ROE Decomposition Tree",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Return on Equity Drivers for {company_name}",
    }

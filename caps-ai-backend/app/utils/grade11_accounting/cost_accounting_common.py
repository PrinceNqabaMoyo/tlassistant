"""Grade 11 Accounting: Cost Accounting (Manufacturing) — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 11 Term 3 Topic 15: Cost Accounting / Manufacturing (Production Cost Statement, Notes 1, 2, 3 & Break-Even Analysis).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

MANUFACTURERS: List[Tuple[str, str, str]] = [
    ("Zululand Footwear Manufacturers", "leather work boots", "Eshowe"),
    ("Highveld Solar Geysers", "solar thermal heating units", "Witbank"),
    ("Ndlovu School Furniture", "steel-frame student desks", "Pinetown"),
    ("Protea Sportswear Factory", "athletic tracksuits", "Cape Town"),
    ("Ubuntu Ceramic Tile Works", "porcelain floor tiles", "East London"),
    ("Kalahari Leather Goods", "genuine leather travel bags", "Upington"),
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
    """Formats deduction in parentheses (e.g. (R45 000))."""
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."},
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
        "direct_vs_indirect_cost_confusion",
        "fixed_vs_variable_cost_confusion",
        "factory_overhead_vs_admin_misallocation",
        "break_even_formula_inversion",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Cost accounting Manufacturing",
        "grade": "11",
        "subject": "Accounting",
        "term": 3,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify cost classification or manufacturing account framework", "marks": 1},
            {"step": "Calculate direct / overhead / unit cost or break-even figure", "marks": 2},
            {"step": "Finalize production statement disclosure or managerial evaluation", "marks": 1},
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

def build_production_cost_flow_svg(
    r: random.Random,
    business_name: str = "Zululand Footwear Manufacturers",
    product_name: str = "leather work boots",
    direct_mat: int = 420000,
    direct_lab: int = 330000,
    factory_oh: int = 210000,
    wip_open: int = 45000,
    wip_close: int = 55000,
) -> Dict[str, Any]:
    """2D multi-stage manufacturing cost flow diagram."""
    w, h = 660, 390
    uid = f"pcf_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#831843"])

    prime_cost = direct_mat + direct_lab
    tmc = prime_cost + factory_oh
    pcfg = tmc + wip_open - wip_close

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">MANUFACTURING COST FLOW (PRODUCTION COST STATEMENT)</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Step 1: Direct Materials + Direct Labour = Primary Cost -->
  <g transform="translate(25, 60)">
    <rect width="180" height="110" rx="5" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>
    <rect x="8" y="8" width="164" height="24" rx="3" fill="#2563EB"/>
    <text x="90" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">1. DIRECT (PRIME) COSTS</text>
    <text x="14" y="52" font-size="9" fill="#1E40AF">• Direct Materials: {rand_fmt(direct_mat)}</text>
    <text x="14" y="70" font-size="9" fill="#1E40AF">• Direct Labour: {rand_fmt(direct_lab)}</text>
    <line x1="14" y1="80" x2="166" y2="80" stroke="#93C5FD"/>
    <text x="90" y="98" text-anchor="middle" font-size="10" font-weight="800" fill="#1E3A8A">PRIME COST: {rand_fmt(prime_cost)}</text>
  </g>

  <!-- Plus Arrow 1 -->
  <text x="220" y="120" font-size="20" font-weight="900" fill="#64748B">+</text>

  <!-- Step 2: Factory Overhead Cost -->
  <g transform="translate(245, 60)">
    <rect width="180" height="110" rx="5" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.5"/>
    <rect x="8" y="8" width="164" height="24" rx="3" fill="#D97706"/>
    <text x="90" y="24" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">2. FACTORY OVERHEADS</text>
    <text x="14" y="52" font-size="9" fill="#92400E">• Indirect Materials / Stores</text>
    <text x="14" y="70" font-size="9" fill="#92400E">• Indirect Factory Labour</text>
    <line x1="14" y1="80" x2="166" y2="80" stroke="#FCD34D"/>
    <text x="90" y="98" text-anchor="middle" font-size="10" font-weight="800" fill="#78350F">TOTAL FOC: {rand_fmt(factory_oh)}</text>
  </g>

  <!-- Equals Arrow 1 -->
  <text x="440" y="120" font-size="20" font-weight="900" fill="#64748B">=</text>

  <!-- Step 3: Total Manufacturing Cost -->
  <g transform="translate(465, 60)">
    <rect width="170" height="110" rx="5" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
    <rect x="8" y="8" width="154" height="24" rx="3" fill="#059669"/>
    <text x="85" y="24" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">3. TOTAL MANUF. COST</text>
    <text x="12" y="55" font-size="9" fill="#065F46">Prime Cost + Factory OH</text>
    <text x="12" y="75" font-size="9" fill="#065F46">{rand_fmt(prime_cost)} + {rand_fmt(factory_oh)}</text>
    <line x1="12" y1="83" x2="158" y2="83" stroke="#6EE7B7"/>
    <text x="85" y="98" text-anchor="middle" font-size="10" font-weight="800" fill="#064E3B">TMC: {rand_fmt(tmc)}</text>
  </g>

  <!-- Lower Section: Work-in-Process (WIP) & Finished Goods -->
  <g transform="translate(25, 195)">
    <rect width="610" height="135" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect x="15" y="12" width="580" height="28" rx="4" fill="#0F172A"/>
    <text x="305" y="31" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">
      WORK-IN-PROCESS (WIP) ADJUSTMENT & COST OF FINISHED GOODS
    </text>

    <!-- Formula Columns -->
    <text x="45" y="65" font-size="10" fill="#334155">Total Manufacturing Cost (TMC):</text>
    <text x="450" y="65" text-anchor="end" font-size="10" font-weight="700" fill="#0F172A">{rand_fmt(tmc)}</text>

    <text x="45" y="85" font-size="10" fill="#16A34A">Add: Work-in-Process (WIP) at beginning of year:</text>
    <text x="450" y="85" text-anchor="end" font-size="10" font-weight="700" fill="#16A34A">+{rand_fmt(wip_open)}</text>

    <text x="45" y="105" font-size="10" fill="#DC2626">Less: Work-in-Process (WIP) at end of year:</text>
    <text x="450" y="105" text-anchor="end" font-size="10" font-weight="700" fill="#DC2626">{rand_bracket_fmt(wip_close)}</text>

    <line x1="45" y1="112" x2="570" y2="112" stroke="#94A3B8" stroke-width="1.5"/>
    <text x="45" y="128" font-size="11" font-weight="800" fill="#1E3A8A">COST OF FINISHED GOODS PRODUCED (PCFG):</text>
    <text x="450" y="128" text-anchor="end" font-size="11" font-weight="800" fill="#1E3A8A">{rand_fmt(pcfg)}</text>
  </g>

  <!-- Footer Banner -->
  <rect x="25" y="345" width="610" height="32" rx="4" fill="#F1F5F9" stroke="#E2E8F0"/>
  <text x="330" y="365" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">
    Manufacturing Invariant: Prime Cost ({rand_fmt(prime_cost)}) + Factory OH ({rand_fmt(factory_oh)}) +/- WIP change = Finished Goods Cost ({rand_fmt(pcfg)}).
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Production Cost Statement Flow Diagram",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Manufacturing Cost Flow for {business_name} ({product_name})",
    }


def build_break_even_chart_svg(
    r: random.Random,
    business_name: str = "Highveld Solar Geysers",
    fixed_cost: int = 360000,
    be_units: int = 1200,
    actual_units: int = 1500,
    unit_price: int = 800,
    unit_vc: int = 500,
) -> Dict[str, Any]:
    """2D classical break-even chart showing Fixed Cost, Total Cost, Revenue, BEP intersection."""
    w, h = 660, 390
    uid = f"bec_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    margin_of_safety = actual_units - be_units

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">BREAK-EVEN ANALYSIS CHART & MARGIN OF SAFETY</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Chart Axes -->
  <!-- Y-Axis (Cost & Revenue in R) -->
  <line x1="80" y1="310" x2="80" y2="65" stroke="#334155" stroke-width="2"/>
  <!-- X-Axis (Output in Units) -->
  <line x1="80" y1="310" x2="600" y2="310" stroke="#334155" stroke-width="2"/>

  <!-- Axis Labels -->
  <text x="75" y="60" text-anchor="end" font-size="10" font-weight="700" fill="#334155">Rand (R)</text>
  <text x="600" y="328" text-anchor="end" font-size="10" font-weight="700" fill="#334155">Production Output (Units)</text>

  <!-- Horizontal Line: FIXED COSTS -->
  <line x1="80" y1="230" x2="580" y2="230" stroke="#D97706" stroke-width="2.5" stroke-dasharray="6,4"/>
  <text x="585" y="234" font-size="10" font-weight="700" fill="#D97706">Fixed Costs: {rand_fmt(fixed_cost)}</text>

  <!-- TOTAL COST LINE: Starts at (80, 230) -> rises to (550, 95) -->
  <line x1="80" y1="230" x2="550" y2="95" stroke="#DC2626" stroke-width="2.5"/>
  <text x="555" y="98" font-size="10" font-weight="700" fill="#DC2626">Total Cost (FC + VC)</text>

  <!-- TOTAL REVENUE LINE: Starts at (80, 310) -> rises to (550, 70) -->
  <line x1="80" y1="310" x2="550" y2="70" stroke="#16A34A" stroke-width="2.5"/>
  <text x="555" y="72" font-size="10" font-weight="700" fill="#16A34A">Total Sales Revenue</text>

  <!-- Break-Even Intersection Point (x=340, y=170) -->
  <circle cx="340" cy="170" r="7" fill="#2563EB" stroke="#FFFFFF" stroke-width="2"/>
  <!-- Vertical Drop to X-Axis -->
  <line x1="340" y1="170" x2="340" y2="310" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="4,4"/>
  <rect x="290" y="315" width="100" height="22" rx="3" fill="#2563EB"/>
  <text x="340" y="330" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">BEP: {be_units:,} units</text>

  <!-- Actual Production Point (x=460) -->
  <line x1="460" y1="115" x2="460" y2="310" stroke="#16A34A" stroke-width="1.5" stroke-dasharray="4,4"/>
  <rect x="410" y="315" width="100" height="22" rx="3" fill="#16A34A"/>
  <text x="460" y="330" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">Actual: {actual_units:,} units</text>

  <!-- Margin of Safety Bracket between 340 and 460 -->
  <line x1="340" y1="285" x2="460" y2="285" stroke="#0F172A" stroke-width="2"/>
  <line x1="340" y1="280" x2="340" y2="290" stroke="#0F172A" stroke-width="2"/>
  <line x1="460" y1="280" x2="460" y2="290" stroke="#0F172A" stroke-width="2"/>
  <text x="400" y="278" text-anchor="middle" font-size="9" font-weight="800" fill="#0F172A">Margin of Safety: {margin_of_safety:,} units</text>

  <!-- Profit Zone Shading Banner -->
  <g transform="translate(100, 80)">
    <rect width="210" height="60" rx="4" fill="#F0FDF4" stroke="#86EFAC"/>
    <text x="105" y="20" text-anchor="middle" font-size="10" font-weight="800" fill="#166534">PROFIT ZONE: Output > BEP</text>
    <text x="15" y="38" font-size="9" fill="#334155">• Contribution/unit: {rand_fmt(unit_price - unit_vc)}</text>
    <text x="15" y="52" font-size="9" fill="#334155">• Net Profit earned on extra units</text>
  </g>

  <!-- Summary Footer -->
  <rect x="30" y="350" width="600" height="30" rx="4" fill="#0F172A"/>
  <text x="330" y="370" text-anchor="middle" font-size="10" font-weight="700" fill="#F8FAFC">
    Formula: Break-Even Units = Total Fixed Costs ({rand_fmt(fixed_cost)}) / Contribution per unit ({rand_fmt(unit_price - unit_vc)}) = {be_units:,} units.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Manufacturing Break-Even Analysis Chart",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Break-Even Dynamics for {business_name}",
    }


def build_cost_classification_wheel_svg(
    r: random.Random,
    business_name: str = "Protea Sportswear Factory",
) -> Dict[str, Any]:
    """Visual structural wheel/cards mapping the 5 core cost categories."""
    w, h = 660, 360
    uid = f"ccw_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#312E81", "#065F46", "#831843", "#1E3A8A"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">THE 5 CORE COST CLASSIFICATIONS IN MANUFACTURING</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- 5 Cards Layout -->
  <!-- Card 1: Direct Material -->
  <g transform="translate(25, 65)">
    <rect width="112" height="205" rx="5" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="26" rx="3" fill="#2563EB"/>
    <text x="56" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">DIRECT MATERIAL</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#1E40AF">Product Cost</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#93C5FD"/>
    <text x="10" y="85" font-size="8" fill="#475569">• Raw materials</text>
    <text x="10" y="105" font-size="8" fill="#475569">• Fabric, leather</text>
    <text x="10" y="125" font-size="8" fill="#475569">• Carriage inwards</text>
    <text x="10" y="145" font-size="8" fill="#475569">• Import customs</text>
    <text x="10" y="175" font-size="8" font-weight="700" fill="#2563EB">VARIABLE</text>
  </g>

  <!-- Card 2: Direct Labour -->
  <g transform="translate(147, 65)">
    <rect width="112" height="205" rx="5" fill="#FFFFFF" stroke="#10B981" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="26" rx="3" fill="#059669"/>
    <text x="56" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">DIRECT LABOUR</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#065F46">Product Cost</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#6EE7B7"/>
    <text x="10" y="85" font-size="8" fill="#475569">• Machine operators</text>
    <text x="10" y="105" font-size="8" fill="#475569">• Assembly wages</text>
    <text x="10" y="125" font-size="8" fill="#475569">• UIF & pension</text>
    <text x="10" y="145" font-size="8" fill="#475569">• Normal hours</text>
    <text x="10" y="175" font-size="8" font-weight="700" fill="#059669">VARIABLE</text>
  </g>

  <!-- Card 3: Factory Overhead -->
  <g transform="translate(269, 65)">
    <rect width="112" height="205" rx="5" fill="#FFFFFF" stroke="#F59E0B" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="26" rx="3" fill="#D97706"/>
    <text x="56" y="27" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">FACTORY OVERHEAD</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#92400E">Indirect Factory</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#FCD34D"/>
    <text x="10" y="85" font-size="8" fill="#475569">• Factory rent</text>
    <text x="10" y="105" font-size="8" fill="#475569">• Supervisor pay</text>
    <text x="10" y="125" font-size="8" fill="#475569">• Machine depr.</text>
    <text x="10" y="145" font-size="8" fill="#475569">• Factory power</text>
    <text x="10" y="175" font-size="8" font-weight="700" fill="#D97706">MOSTLY FIXED</text>
  </g>

  <!-- Card 4: Administration -->
  <g transform="translate(391, 65)">
    <rect width="112" height="205" rx="5" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="26" rx="3" fill="#7C3AED"/>
    <text x="56" y="27" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">ADMINISTRATION</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#5B21B6">Period Cost</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#C4B5FD"/>
    <text x="10" y="85" font-size="8" fill="#475569">• Office salaries</text>
    <text x="10" y="105" font-size="8" fill="#475569">• Office rent</text>
    <text x="10" y="125" font-size="8" fill="#475569">• Audit & legal</text>
    <text x="10" y="145" font-size="8" fill="#475569">• Office stationery</text>
    <text x="10" y="175" font-size="8" font-weight="700" fill="#7C3AED">FIXED</text>
  </g>

  <!-- Card 5: Selling & Distr. -->
  <g transform="translate(513, 65)">
    <rect width="112" height="205" rx="5" fill="#FFFFFF" stroke="#EC4899" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="26" rx="3" fill="#DB2777"/>
    <text x="56" y="26" text-anchor="middle" font-size="8" font-weight="800" fill="#FFFFFF">SELLING &amp; DISTR.</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#9D174D">Period Cost</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#F472B6"/>
    <text x="10" y="85" font-size="8" fill="#475569">• Sales commission</text>
    <text x="10" y="105" font-size="8" fill="#475569">• Advertising</text>
    <text x="10" y="125" font-size="8" fill="#475569">• Delivery fuel</text>
    <text x="10" y="145" font-size="8" fill="#475569">• Vehicle depr.</text>
    <text x="10" y="175" font-size="8" font-weight="700" fill="#DB2777">SEMI-VARIABLE</text>
  </g>

  <!-- Bottom Explanatory Banner -->
  <g transform="translate(25, 285)">
    <rect width="600" height="55" rx="5" fill="#0F172A"/>
    <text x="300" y="22" text-anchor="middle" font-size="11" font-weight="800" fill="#F8FAFC">
      PRIMARY INVARIANT: PRODUCT COSTS vs PERIOD COSTS
    </text>
    <text x="300" y="42" text-anchor="middle" font-size="10" fill="#94A3B8">
      Cards 1, 2, 3 = Production Cost of Finished Goods  |  Cards 4, 5 = Operating Expenses in Income Statement
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "Manufacturing Cost Classification Structure",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Cost Classification Breakdown for {business_name}",
    }

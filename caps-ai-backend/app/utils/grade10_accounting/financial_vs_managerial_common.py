"""Difference Between Financial and Managerial Accounting - Grade 10 Accounting Term 4 Topic 2
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R450 000, negative (R12 000) or -R12 000)
- Financial vs Managerial Accounting 6-Dimension Comparative Matrix SVG
- Total Cost Classification Hierarchy (Direct vs Indirect, Fixed vs Variable) SVG
- 2D Cost-Volume-Profit (CVP) Break-Even Chart with Margin of Safety SVG
- 5-Stage Budgetary Control Cycle SVG
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, NamedTuple, Optional, Tuple


BUSINESS_NAMES = [
    "Mzansi Wooden Furniture Manufacturers",
    "Sizwe Uniforms & Textile Factory",
    "Khumalo Leathercraft Works",
    "Baobab Sweet & Confectionery Producers",
    "Protea Steel Fabricators",
    "Cape Coast Seafood Canners",
    "Highveld Plastic Mouldings",
    "Karoo Artisanal Dairy Works",
    "Dlamini Commercial Printing Press",
    "Tshwane Electronic Assemblers",
]

MANAGER_NAMES = [
    "S. Dlamini (Factory Operations Manager)",
    "P. Khumalo (Production Cost Accountant)",
    "H. van der Merwe (Financial Director)",
    "N. Sithole (Chief Managing Director)",
    "B. Mthembu (Senior Workshop Supervisor)",
    "M. Patel (Budget Controller)",
    "L. Ndlovu (Procurement Manager)",
    "A. Botha (General Works Manager)",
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


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors so all MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def rand_fmt(amount: int | float, bracket_negative: bool = False) -> str:
    """Formats amount as South African Rand with space as thousands separator."""
    amt_int = int(round(amount))
    if amt_int < 0:
        abs_amt = abs(amt_int)
        formatted = f"{abs_amt:,}".replace(",", " ")
        return f"(R{formatted})" if bracket_negative else f"-R{formatted}"
    formatted = f"{amt_int:,}".replace(",", " ")
    return f"R{formatted}"


def pct_fmt(val: float) -> str:
    """Formats a percentage e.g. 25,0% with comma decimal separator."""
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
            h_list.append("Recall the fundamental distinctions between external compliance and internal decision-making.")
        elif len(h_list) == 2:
            h_list.append("Remember the key cost formulas: Prime Cost = Direct Material + Direct Labour; Total Cost = Fixed + Variable.")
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
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer") or (options[locals().get("ans_idx", 0)] if isinstance(options, list) and options else None))
    r.shuffle(options)
    res: Dict[str, Any] = {
        "subject": "Accounting",
        "grade": 10,
        "term": 4,
        "topic": "Difference between financial and managerial accounting",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Contrast external statutory reporting for stakeholders (financial accounting) against internal costing/budgeting (managerial)."),
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply accounting classification criterion, cost behaviour principle, or decision formula", "marks": 1},
            {"step": "Calculate exact figure, identify correct classification, or evaluate managerial implication", "marks": 1},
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

def build_financial_vs_managerial_matrix_svg(
    seed: int,
    highlight_dimension: str = "Primary Users",
) -> Dict[str, Any]:
    """Renders a 2-column comparative matrix across 6 core accounting dimensions."""
    r = random.Random(seed)
    uid = f"fvm_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"fa": "#1E40AF", "ma": "#047857", "hl": "#FEF3C7", "bg": "#F8FAFC"},
        {"fa": "#312E81", "ma": "#B45309", "hl": "#EEF2FF", "bg": "#F0FDF4"},
        {"fa": "#1F2937", "ma": "#7C3AED", "hl": "#FDF4FF", "bg": "#FAF5FF"},
        {"fa": "#0F766E", "ma": "#C026D3", "hl": "#FFFBEB", "bg": "#FEFCE8"},
    ]
    pal = palettes[seed % len(palettes)]

    dims = [
        ("Primary Users", "External (SARS, Banks, Suppliers)", "Internal (Managers, Proprietors, Foremen)"),
        ("Primary Purpose", "Stewardship & Statutory Compliance", "Planning, Cost Control & Decision-Making"),
        ("Time Focus", "Past / Historical Financial Results", "Future / Budgets, Forecasts & Projections"),
        ("Governing Rules", "Strict Compliance with GAAP / IFRS", "Unregulated / Tailored to Management Utility"),
        ("Information Scope", "Enterprise-Wide Consolidated Totals", "Segmental / Granular Products, Jobs & Depts"),
        ("Reporting Speed", "Periodic (Annual/Interim) with Delay", "Continuous / Weekly / Real-Time on Demand"),
    ]

    rows_svg = []
    y_start = 58
    row_h = 40

    for i, (dim, fa_val, ma_val) in enumerate(dims):
        y = y_start + (i * row_h)
        is_hl = highlight_dimension.lower() in dim.lower()
        bg_fill = pal["hl"] if is_hl else ("#FFFFFF" if i % 2 == 0 else "#F8FAFC")
        border_w = "2" if is_hl else "1"
        stroke_col = "#F59E0B" if is_hl else "#CBD5E1"

        rows_svg.append(
            f'<rect x="20" y="{y}" width="560" height="{row_h - 4}" rx="4" fill="{bg_fill}" stroke="{stroke_col}" stroke-width="{border_w}" />'
            f'<text x="30" y="{y + 23}" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B">{dim}</text>'
            f'<text x="210" y="{y + 23}" font-family="sans-serif" font-size="10.5" fill="{pal["fa"]}">{fa_val}</text>'
            f'<text x="400" y="{y + 23}" font-family="sans-serif" font-size="10.5" fill="{pal["ma"]}">{ma_val}</text>'
        )

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["fa"]}" />'
        f'    <stop offset="100%" stop-color="{pal["ma"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">FINANCIAL VS MANAGERIAL ACCOUNTING COMPARATIVE MATRIX</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: FVM-G10-S{seed}</text>'
        # Header Row
        f'<rect x="20" y="36" width="560" height="20" fill="#E2E8F0" />'
        f'<text x="30" y="50" font-family="sans-serif" font-size="10" font-weight="700" fill="#334155">DIMENSION</text>'
        f'<text x="210" y="50" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["fa"]}">FINANCIAL ACCOUNTING</text>'
        f'<text x="400" y="50" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["ma"]}">MANAGERIAL ACCOUNTING</text>'
        + "".join(rows_svg)
        + f'<text x="300" y="310" font-family="sans-serif" font-size="10.5" fill="#64748B" text-anchor="middle">Focus Dimension Highlighted: {highlight_dimension} | External GAAP Compliance vs Internal Decision Agility</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_cost_classification_hierarchy_svg(
    seed: int,
    highlight_branch: str = "Prime Cost",
    dm_amt: int = 120000,
    dl_amt: int = 80000,
    foh_amt: int = 60000,
) -> Dict[str, Any]:
    """Renders a hierarchy tree of Total Manufacturing Costs."""
    r = random.Random(seed)
    uid = f"cost_tree_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"root": "#0F172A", "prime": "#2563EB", "foh": "#D97706", "tot": "#059669", "bg": "#F8FAFC"},
        {"root": "#1E3A8A", "prime": "#7C3AED", "foh": "#DC2626", "tot": "#0D9488", "bg": "#F0FDF4"},
        {"root": "#374151", "prime": "#0284C7", "foh": "#EA580C", "tot": "#16A34A", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    prime_cost = dm_amt + dl_amt
    tot_manuf_cost = prime_cost + foh_amt

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="c_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["root"]}" />'
        f'    <stop offset="100%" stop-color="{pal["tot"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#c_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">MANUFACTURING COST CLASSIFICATION HIERARCHY</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: MC-G10-S{seed}</text>'
        # Top Root: Total Cost of Production
        f'<rect x="180" y="44" width="240" height="38" rx="6" fill="#FFFFFF" stroke="{pal["tot"]}" stroke-width="2" />'
        f'<text x="300" y="61" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="middle">TOTAL MANUFACTURING COST</text>'
        f'<text x="300" y="75" font-family="monospace" font-size="11" font-weight="700" fill="{pal["tot"]}" text-anchor="middle">{rand_fmt(tot_manuf_cost)}</text>'
        # Connecting lines from root
        f'<line x1="240" y1="82" x2="150" y2="120" stroke="#94A3B8" stroke-width="2" />'
        f'<line x1="360" y1="82" x2="450" y2="120" stroke="#94A3B8" stroke-width="2" />'
        # Middle Tier: Prime Cost vs Factory Overheads
        # Prime Cost Box
        f'<rect x="50" y="120" width="200" height="42" rx="6" fill="#FFFFFF" stroke="{pal["prime"]}" stroke-width="2" />'
        f'<text x="150" y="138" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="middle">PRIME COST (DIRECT)</text>'
        f'<text x="150" y="154" font-family="monospace" font-size="11" font-weight="700" fill="{pal["prime"]}" text-anchor="middle">{rand_fmt(prime_cost)}</text>'
        # Factory Overheads Box
        f'<rect x="350" y="120" width="200" height="42" rx="6" fill="#FFFFFF" stroke="{pal["foh"]}" stroke-width="2" />'
        f'<text x="450" y="138" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="middle">FACTORY OVERHEADS (INDIRECT)</text>'
        f'<text x="450" y="154" font-family="monospace" font-size="11" font-weight="700" fill="{pal["foh"]}" text-anchor="middle">{rand_fmt(foh_amt)}</text>'
        # Connecting lines to bottom tier
        f'<line x1="100" y1="162" x2="60" y2="200" stroke="#94A3B8" stroke-width="1.5" />'
        f'<line x1="200" y1="162" x2="220" y2="200" stroke="#94A3B8" stroke-width="1.5" />'
        f'<line x1="450" y1="162" x2="450" y2="200" stroke="#94A3B8" stroke-width="1.5" />'
        # Bottom Tier 1: Direct Material
        f'<rect x="15" y="200" width="130" height="75" rx="5" fill="#FFFFFF" stroke="#CBD5E1" />'
        f'<text x="80" y="218" font-family="sans-serif" font-size="10.5" font-weight="700" fill="{pal["prime"]}" text-anchor="middle">Direct Material</text>'
        f'<text x="80" y="234" font-family="monospace" font-size="10.5" font-weight="700" fill="#0F172A" text-anchor="middle">{rand_fmt(dm_amt)}</text>'
        f'<text x="80" y="250" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Raw materials</text>'
        f'<text x="80" y="264" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">physically in product</text>'
        # Bottom Tier 2: Direct Labour
        f'<rect x="160" y="200" width="130" height="75" rx="5" fill="#FFFFFF" stroke="#CBD5E1" />'
        f'<text x="225" y="218" font-family="sans-serif" font-size="10.5" font-weight="700" fill="{pal["prime"]}" text-anchor="middle">Direct Labour</text>'
        f'<text x="225" y="234" font-family="monospace" font-size="10.5" font-weight="700" fill="#0F172A" text-anchor="middle">{rand_fmt(dl_amt)}</text>'
        f'<text x="225" y="250" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Machine operators</text>'
        f'<text x="225" y="264" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">&amp; factory artisans</text>'
        # Bottom Tier 3: Factory Overheads Breakdown
        f'<rect x="310" y="200" width="270" height="75" rx="5" fill="#FFFFFF" stroke="#CBD5E1" />'
        f'<text x="445" y="218" font-family="sans-serif" font-size="10.5" font-weight="700" fill="{pal["foh"]}" text-anchor="middle">Indirect Factory Costs</text>'
        f'<text x="445" y="234" font-family="monospace" font-size="10.5" font-weight="700" fill="#0F172A" text-anchor="middle">{rand_fmt(foh_amt)}</text>'
        f'<text x="445" y="250" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Indirect materials + Indirect labour</text>'
        f'<text x="445" y="264" font-family="sans-serif" font-size="9" fill="#64748B" text-anchor="middle">+ Factory rent, power &amp; depreciation</text>'
        # Footer
        f'<rect x="20" y="286" width="560" height="24" rx="4" fill="#F1F5F9" />'
        f'<text x="300" y="302" font-family="sans-serif" font-size="10" font-weight="600" fill="#475569" text-anchor="middle">Formula: Total Manufacturing Cost = Prime Cost ({rand_fmt(prime_cost)}) + Factory Overheads ({rand_fmt(foh_amt)})</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_cvp_break_even_graph_svg(
    seed: int,
    fixed_cost: int = 150000,
    var_cost_per_unit: int = 30,
    selling_price: int = 55,
    bep_units: int = 6000,
) -> Dict[str, Any]:
    """Renders a 2D Cost-Volume-Profit (CVP) Break-Even Chart with Margin of Safety."""
    r = random.Random(seed)
    uid = f"cvp_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"rev": "#059669", "tc": "#DC2626", "fc": "#475569", "bep": "#2563EB", "bg": "#F8FAFC"},
        {"rev": "#0284C7", "tc": "#B91C1C", "fc": "#6B7280", "bep": "#7C3AED", "bg": "#F0FDF4"},
        {"rev": "#0D9488", "tc": "#C026D3", "fc": "#334155", "bep": "#D97706", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    bep_sales_rand = bep_units * selling_price
    cm_unit = selling_price - var_cost_per_unit

    # SVG Chart Coordinates
    # Origin: (70, 260), Width: 480, Height: 200
    # X-axis: 0 to 10 000 units -> x = 70 + (units / 10000 * 480)
    # Y-axis: 0 to R550 000 -> y = 260 - (rands / 550000 * 200)

    x_bep = 70 + int((bep_units / 10000) * 480)
    y_bep = 260 - int((bep_sales_rand / 550000) * 200)
    y_fc = 260 - int((fixed_cost / 550000) * 200)

    # Total cost at 10 000 units = FC + 10000 * VC
    tc_10k = fixed_cost + (10000 * var_cost_per_unit)
    y_tc_end = 260 - int((tc_10k / 550000) * 200)

    # Revenue at 10 000 units = 10000 * SP
    rev_10k = 10000 * selling_price
    y_rev_end = 260 - int((min(rev_10k, 550000) / 550000) * 200)

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="cvp_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["bep"]}" />'
        f'    <stop offset="100%" stop-color="{pal["rev"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#cvp_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">COST-VOLUME-PROFIT (CVP) BREAK-EVEN CHART</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: CVP-G10-S{seed}</text>'
        # Chart Axes
        f'<line x1="70" y1="260" x2="560" y2="260" stroke="#334155" stroke-width="2" />'
        f'<line x1="70" y1="260" x2="70" y2="45" stroke="#334155" stroke-width="2" />'
        f'<text x="315" y="295" font-family="sans-serif" font-size="10.5" font-weight="700" fill="#334155" text-anchor="middle">Production &amp; Sales Volume (Units)</text>'
        f'<text x="25" y="150" font-family="sans-serif" font-size="10.5" font-weight="700" fill="#334155" transform="rotate(-90 25,150)" text-anchor="middle">Revenue &amp; Costs (Rand)</text>'
        # Fixed Cost Line
        f'<line x1="70" y1="{y_fc}" x2="550" y2="{y_fc}" stroke="{pal["fc"]}" stroke-width="2" stroke-dasharray="4" />'
        f'<text x="75" y="{y_fc - 5}" font-family="sans-serif" font-size="9.5" font-weight="600" fill="{pal["fc"]}">Fixed Costs ({rand_fmt(fixed_cost)})</text>'
        # Total Cost Line (from y_fc to y_tc_end)
        f'<line x1="70" y1="{y_fc}" x2="550" y2="{y_tc_end}" stroke="{pal["tc"]}" stroke-width="2.5" />'
        f'<text x="490" y="{y_tc_end - 8}" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["tc"]}">Total Cost</text>'
        # Total Revenue Line (from (70, 260) to (550, y_rev_end))
        f'<line x1="70" y1="260" x2="550" y2="{y_rev_end}" stroke="{pal["rev"]}" stroke-width="2.5" />'
        f'<text x="490" y="{y_rev_end + 15}" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["rev"]}">Total Revenue</text>'
        # Break-Even Point Intersection
        f'<circle cx="{x_bep}" cy="{y_bep}" r="6" fill="{pal["bep"]}" stroke="#FFFFFF" stroke-width="2" />'
        f'<line x1="{x_bep}" y1="{y_bep}" x2="{x_bep}" y2="260" stroke="{pal["bep"]}" stroke-dasharray="3" />'
        f'<line x1="{x_bep}" y1="{y_bep}" x2="70" y2="{y_bep}" stroke="{pal["bep"]}" stroke-dasharray="3" />'
        f'<text x="{x_bep}" y="275" font-family="monospace" font-size="10" font-weight="700" fill="{pal["bep"]}" text-anchor="middle">{bep_units:,} units</text>'
        f'<text x="65" y="{y_bep + 4}" font-family="monospace" font-size="9.5" font-weight="700" fill="{pal["bep"]}" text-anchor="end">{rand_fmt(bep_sales_rand)}</text>'
        # Break-Even Annotation Callout
        f'<rect x="{x_bep - 75}" y="{y_bep - 42}" width="150" height="26" rx="4" fill="#FFFFFF" stroke="{pal["bep"]}" stroke-width="1.5" />'
        f'<text x="{x_bep}" y="{y_bep - 25}" font-family="sans-serif" font-size="10" font-weight="800" fill="{pal["bep"]}" text-anchor="middle">BREAK-EVEN POINT</text>'
        # Profit Zone and Loss Zone
        f'<text x="420" y="110" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["rev"]}">PROFIT ZONE</text>'
        f'<text x="140" y="210" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["tc"]}">LOSS ZONE</text>'
        # Footer Summary
        f'<text x="300" y="312" font-family="sans-serif" font-size="10" fill="#64748B" text-anchor="middle">BEP = Fixed Costs ({rand_fmt(fixed_cost)}) &divide; Contribution per unit ({rand_fmt(cm_unit)}) = {bep_units:,} units</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_budget_control_cycle_svg(
    seed: int,
    active_stage: str = "Variance Analysis",
) -> Dict[str, Any]:
    """Renders a 5-stage management budgetary control cycle."""
    r = random.Random(seed)
    uid = f"cycle_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"pri": "#2563EB", "sec": "#10B981", "act": "#D97706", "bg": "#F8FAFC"},
        {"pri": "#0F766E", "sec": "#059669", "act": "#7C3AED", "bg": "#F0FDF4"},
        {"pri": "#4338CA", "sec": "#0284C7", "act": "#DC2626", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    stages = [
        ("1. Set Objectives & Plan", "Draft Operating & Cash Budgets", 25),
        ("2. Execute & Direct Operations", "Deploy Resources & Produce Goods", 135),
        ("3. Record Actual Transactions", "Collect Operational & Cost Data", 245),
        ("4. Variance Analysis", "Compare Actuals against Budget (F / U)", 355),
        ("5. Corrective Action", "Eliminate Inefficiencies & Revise Plans", 465),
    ]

    cards_svg = []
    for title, desc, x_pos in stages:
        is_active = active_stage.lower() in title.lower() or active_stage.lower() in desc.lower()
        fill_col = "#FEF3C7" if is_active else "#FFFFFF"
        border_w = "2.5" if is_active else "1"
        stroke_col = pal["act"] if is_active else "#CBD5E1"
        badge_col = pal["act"] if is_active else pal["pri"]

        cards_svg.append(
            f'<rect x="{x_pos}" y="70" width="105" height="175" rx="6" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{border_w}" />'
            f'<rect x="{x_pos}" y="70" width="105" height="24" rx="6" fill="{badge_col}" />'
            f'<text x="{x_pos + 52}" y="86" font-family="sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">STAGE</text>'
            f'<text x="{x_pos + 8}" y="115" font-family="sans-serif" font-size="9.5" font-weight="700" fill="#1E293B">{title}</text>'
            f'<line x1="{x_pos + 8}" y1="140" x2="{x_pos + 97}" y2="140" stroke="#E2E8F0" />'
            f'<text x="{x_pos + 8}" y="160" font-family="sans-serif" font-size="8.5" fill="#64748B">{desc[:18]}</text>'
            f'<text x="{x_pos + 8}" y="174" font-family="sans-serif" font-size="8.5" fill="#64748B">{desc[18:36]}</text>'
            f'<text x="{x_pos + 8}" y="188" font-family="sans-serif" font-size="8.5" fill="#64748B">{desc[36:54]}</text>'
        )

    # Arrows between cards
    arrows_svg = []
    for x_arr in [130, 240, 350, 460]:
        arrows_svg.append(
            f'<path d="M {x_arr} 157 L {x_arr + 5} 153 L {x_arr + 5} 155 L {x_arr + 5} 160 L {x_arr + 5} 161 Z" fill="{pal["pri"]}" />'
            f'<line x1="{x_arr - 5}" y1="157" x2="{x_arr + 5}" y2="157" stroke="{pal["pri"]}" stroke-width="2" />'
        )

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="cyc_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["pri"]}" />'
        f'    <stop offset="100%" stop-color="{pal["sec"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#cyc_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">THE CONTINUOUS BUDGETARY CONTROL CYCLE</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: BC-G10-S{seed}</text>'
        + "".join(cards_svg)
        + "".join(arrows_svg)
        + f'<path d="M 520 250 C 520 280, 80 280, 80 250" fill="none" stroke="{pal["sec"]}" stroke-width="2" stroke-dasharray="4" />'
        f'<text x="300" y="280" font-family="sans-serif" font-size="10" font-weight="600" fill="{pal["sec"]}" text-anchor="middle">&larr; Continuous Feedback Loop into Next Budget Cycle &larr;</text>'
        f'<text x="300" y="308" font-family="sans-serif" font-size="10.5" fill="#64748B" text-anchor="middle">Active Focus Stage: {active_stage} | Management Governance &amp; Operating Performance</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }

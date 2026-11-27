"""Financial Statements of a Sole Trader - Grade 10 Accounting Term 3 Topic 4
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R450 000, negative (R12 000) or -R12 000)
- Statement of Comprehensive Income (Income Statement) Waterfall
- Statement of Financial Position (Balance Sheet) Accounting Equation Architecture
- Note 3: Tangible / Fixed Assets Movement Schedule
- Note 4–8: Inventories, Trade Receivables, Cash & Equivalents, Owner's Equity, and Trade Payables
- Working Capital & Liquidity Breakdown Visualizations
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, NamedTuple, Optional, Tuple


BUSINESS_NAMES = [
    "Khaya Retail Traders",
    "Sipho General Dealer",
    "Khumalo Outfitters",
    "Protea Hardware Supplies",
    "Baobab Stationers & Books",
    "Zululand Commercial Emporium",
    "Rainbow Furnishers",
    "Cape Coast Grocers",
    "Highveld Auto Spares",
    "Karoo Farm Supplies",
    "Dlamini Electronic Solutions",
    "Tshwane Wholesalers",
]

OWNER_NAMES = [
    "K. Khaya",
    "Sipho Mthembu",
    "J. Khumalo",
    "H. van der Merwe",
    "L. Ndlovu",
    "B. Sithole",
    "M. Patel",
    "N. Dlamini",
    "P. Govender",
    "T. Mokoena",
    "A. Botha",
    "R. Naicker",
]

FINANCIAL_YEARS = [
    ("28 February 2024", "1 March 2023"),
    ("30 June 2024", "1 July 2023"),
    ("31 December 2023", "1 January 2023"),
    ("28 February 2025", "1 March 2024"),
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
            h_list.append("Recall the standard CAPS format for sole trader financial statements and notes.")
        elif len(h_list) == 2:
            h_list.append("Check the fundamental accounting equation: Assets = Owner's Equity + Liabilities.")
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
        "term": 3,
        "topic": "Financial statements of a sole trader",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Verify Statement of Comprehensive Income and Statement of Financial Position classifications and year-end adjustments."),
        "caps_weight_percent": 25,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply financial statement structure, accounting equation, or note principle", "marks": 1},
            {"step": "Calculate exact disclosure amount or explain presentation treatment", "marks": 1},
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

def build_income_statement_waterfall_svg(
    seed: int,
    active_tier: str = "Operating Profit",
    sales_amt: int = 480000,
    gp_amt: int = 192000,
    op_amt: int = 98000,
    np_amt: int = 86000,
) -> Dict[str, Any]:
    """Renders a vertical Income Statement waterfall showing key profit levels."""
    r = random.Random(seed)
    uid = f"is_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"p": "#1E3A8A", "s": "#3B82F6", "a": "#10B981", "bg": "#F8FAFC"},
        {"p": "#14532D", "s": "#22C55E", "a": "#6366F1", "bg": "#F0FDF4"},
        {"p": "#4C1D95", "s": "#8B5CF6", "a": "#F59E0B", "bg": "#FAF5FF"},
        {"p": "#0F766E", "s": "#14B8A6", "a": "#EC4899", "bg": "#F0FDFA"},
    ]
    pal = palettes[seed % len(palettes)]

    tiers = [
        ("Turnover (Net Sales)", rand_fmt(sales_amt), 40, pal["p"]),
        ("Cost of Sales", rand_fmt(sales_amt - gp_amt, bracket_negative=True), 95, "#DC2626"),
        ("Gross Profit", rand_fmt(gp_amt), 150, pal["s"]),
        ("Operating Profit", rand_fmt(op_amt), 205, "#D97706"),
        ("Net Profit for Year", rand_fmt(np_amt), 260, pal["a"]),
    ]

    tier_svgs = []
    for label, amt_str, y_pos, color in tiers:
        is_active = active_tier.lower() in label.lower()
        border_w = "3" if is_active else "1"
        fill_col = "#FEF3C7" if is_active else "#FFFFFF"
        stroke_col = "#D97706" if is_active else "#CBD5E1"

        tier_svgs.append(
            f'<rect x="25" y="{y_pos}" width="550" height="42" rx="6" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{border_w}" />'
            f'<circle cx="45" cy="{y_pos + 21}" r="7" fill="{color}" />'
            f'<text x="65" y="{y_pos + 26}" font-family="sans-serif" font-size="14" font-weight="600" fill="#1E293B">{label}</text>'
            f'<text x="555" y="{y_pos + 26}" font-family="monospace" font-size="14" font-weight="700" fill="#0F172A" text-anchor="end">{amt_str}</text>'
        )

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="340" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["p"]}" />'
        f'    <stop offset="100%" stop-color="{pal["s"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="34" fill="url(#hdr_{uid})" />'
        f'<text x="20" y="22" font-family="sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">STATEMENT OF COMPREHENSIVE INCOME ARCHITECTURE</text>'
        f'<text x="580" y="22" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: IS-G10-S{seed}</text>'
        + "".join(tier_svgs)
        + f'<line x1="25" y1="315" x2="575" y2="315" stroke="#94A3B8" stroke-dasharray="4" />'
        f'<text x="300" y="330" font-family="sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Trading Account Equilibrium &rarr; Operating Overhead Absorption &rarr; Final Net Surplus</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_balance_sheet_structure_svg(
    seed: int,
    active_section: str = "Equity & Liabilities",
    nca_amt: int = 340000,
    ca_amt: int = 160000,
    oe_amt: int = 320000,
    ncl_amt: int = 110000,
    cl_amt: int = 70000,
) -> Dict[str, Any]:
    """Renders a 2-column Balance Sheet (Statement of Financial Position) architecture."""
    r = random.Random(seed)
    uid = f"bs_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"prim": "#0F766E", "sec": "#14B8A6", "acc": "#F59E0B", "bg": "#F8FAFC"},
        {"prim": "#1E40AF", "sec": "#3B82F6", "acc": "#10B981", "bg": "#F0F9FF"},
        {"prim": "#6B21A8", "sec": "#A855F7", "acc": "#EC4899", "bg": "#FAF5FF"},
        {"prim": "#854D0E", "sec": "#EAB308", "acc": "#06B6D4", "bg": "#FEFCE8"},
    ]
    pal = palettes[seed % len(palettes)]

    tot_assets = nca_amt + ca_amt
    tot_eq_liab = oe_amt + ncl_amt + cl_amt

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="340" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="bs_grad_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["prim"]}" />'
        f'    <stop offset="100%" stop-color="{pal["sec"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="34" fill="url(#bs_grad_{uid})" />'
        f'<text x="20" y="22" font-family="sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">STATEMENT OF FINANCIAL POSITION (A = OE + L)</text>'
        f'<text x="580" y="22" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: BS-G10-S{seed}</text>'
        # Left Panel: Assets
        f'<rect x="20" y="48" width="270" height="240" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="20" y="48" width="270" height="28" rx="6" fill="{pal["prim"]}" />'
        f'<text x="35" y="67" font-family="sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">ASSETS (CAPITAL EMPLOYED)</text>'
        f'<text x="35" y="105" font-family="sans-serif" font-size="13" font-weight="600" fill="#334155">Non-Current Assets</text>'
        f'<text x="275" y="105" font-family="monospace" font-size="13" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(nca_amt)}</text>'
        f'<text x="45" y="125" font-family="sans-serif" font-size="11" fill="#64748B">&bull; Tangible Assets &amp; Financial Inv</text>'
        f'<text x="35" y="165" font-family="sans-serif" font-size="13" font-weight="600" fill="#334155">Current Assets</text>'
        f'<text x="275" y="165" font-family="monospace" font-size="13" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(ca_amt)}</text>'
        f'<text x="45" y="185" font-family="sans-serif" font-size="11" fill="#64748B">&bull; Inventories, Debtors, Bank &amp; Cash</text>'
        f'<line x1="30" y1="225" x2="280" y2="225" stroke="{pal["prim"]}" stroke-width="1.5" />'
        f'<text x="35" y="255" font-family="sans-serif" font-size="13" font-weight="800" fill="{pal["prim"]}">TOTAL ASSETS</text>'
        f'<text x="275" y="255" font-family="monospace" font-size="14" font-weight="800" fill="{pal["prim"]}" text-anchor="end">{rand_fmt(tot_assets)}</text>'
        # Right Panel: Equity & Liabilities
        f'<rect x="310" y="48" width="270" height="240" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="310" y="48" width="270" height="28" rx="6" fill="{pal["sec"]}" />'
        f'<text x="325" y="67" font-family="sans-serif" font-size="12" font-weight="700" fill="#FFFFFF">EQUITY &amp; LIABILITIES</text>'
        f'<text x="325" y="98" font-family="sans-serif" font-size="12" font-weight="600" fill="#334155">Owner\'s Equity (Note 7)</text>'
        f'<text x="565" y="98" font-family="monospace" font-size="13" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(oe_amt)}</text>'
        f'<text x="325" y="138" font-family="sans-serif" font-size="12" font-weight="600" fill="#334155">Non-Current Liabilities</text>'
        f'<text x="565" y="138" font-family="monospace" font-size="13" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(ncl_amt)}</text>'
        f'<text x="325" y="178" font-family="sans-serif" font-size="12" font-weight="600" fill="#334155">Current Liabilities (Note 8)</text>'
        f'<text x="565" y="178" font-family="monospace" font-size="13" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(cl_amt)}</text>'
        f'<line x1="320" y1="225" x2="570" y2="225" stroke="{pal["sec"]}" stroke-width="1.5" />'
        f'<text x="325" y="255" font-family="sans-serif" font-size="13" font-weight="800" fill="{pal["sec"]}">TOTAL EQUITY &amp; LIAB</text>'
        f'<text x="565" y="255" font-family="monospace" font-size="14" font-weight="800" fill="{pal["sec"]}" text-anchor="end">{rand_fmt(tot_eq_liab)}</text>'
        # Footer
        f'<rect x="20" y="300" width="560" height="28" rx="4" fill="#E2E8F0" />'
        f'<text x="300" y="318" font-family="sans-serif" font-size="12" font-weight="700" fill="#334155" text-anchor="middle">Equilibrium Check: Total Assets ({rand_fmt(tot_assets)}) = Total Equity &amp; Liabilities ({rand_fmt(tot_eq_liab)})</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_tangible_assets_note_grid_svg(
    seed: int,
    highlight_asset: str = "Vehicles",
    land_amt: int = 240000,
    veh_cost: int = 150000,
    veh_depr: int = 45000,
    eq_cost: int = 80000,
    eq_depr: int = 24000,
) -> Dict[str, Any]:
    """Renders Note 3: Tangible / Fixed Assets Movement Schedule."""
    r = random.Random(seed)
    uid = f"tan_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"header": "#312E81", "accent": "#4F46E5", "highlight": "#EEF2FF", "bg": "#F8FAFC"},
        {"header": "#064E3B", "accent": "#059669", "highlight": "#ECFDF5", "bg": "#F0FDF4"},
        {"header": "#701A75", "accent": "#C026D3", "highlight": "#FDF4FF", "bg": "#FAF5FF"},
        {"header": "#78350F", "accent": "#D97706", "highlight": "#FFFBEB", "bg": "#FEFCE8"},
    ]
    pal = palettes[seed % len(palettes)]

    veh_carrying = veh_cost - veh_depr
    eq_carrying = eq_cost - eq_depr
    tot_carrying = land_amt + veh_carrying + eq_carrying

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="tan_grad_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["header"]}" />'
        f'    <stop offset="100%" stop-color="{pal["accent"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="34" fill="url(#tan_grad_{uid})" />'
        f'<text x="20" y="22" font-family="sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">NOTE 3: TANGIBLE (FIXED) ASSETS MOVEMENT SCHEDULE</text>'
        f'<text x="580" y="22" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: TA-G10-S{seed}</text>'
        # Header Row
        f'<rect x="20" y="45" width="560" height="28" fill="#E2E8F0" stroke="#CBD5E1" />'
        f'<text x="30" y="64" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B">ASSET CATEGORY</text>'
        f'<text x="210" y="64" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="end">Land &amp; Bldgs</text>'
        f'<text x="330" y="64" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="end">Vehicles</text>'
        f'<text x="450" y="64" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="end">Equipment</text>'
        f'<text x="570" y="64" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B" text-anchor="end">TOTAL</text>'
        # Row 1: Cost
        f'<rect x="20" y="73" width="560" height="30" fill="#FFFFFF" stroke="#E2E8F0" />'
        f'<text x="30" y="93" font-family="sans-serif" font-size="12" fill="#334155">Cost</text>'
        f'<text x="210" y="93" font-family="monospace" font-size="12" fill="#0F172A" text-anchor="end">{rand_fmt(land_amt)}</text>'
        f'<text x="330" y="93" font-family="monospace" font-size="12" fill="#0F172A" text-anchor="end">{rand_fmt(veh_cost)}</text>'
        f'<text x="450" y="93" font-family="monospace" font-size="12" fill="#0F172A" text-anchor="end">{rand_fmt(eq_cost)}</text>'
        f'<text x="570" y="93" font-family="monospace" font-size="12" font-weight="700" fill="#0F172A" text-anchor="end">{rand_fmt(land_amt + veh_cost + eq_cost)}</text>'
        # Row 2: Accumulated Depreciation
        f'<rect x="20" y="103" width="560" height="30" fill="#F8FAFC" stroke="#E2E8F0" />'
        f'<text x="30" y="123" font-family="sans-serif" font-size="12" fill="#DC2626">Accumulated Depreciation</text>'
        f'<text x="210" y="123" font-family="monospace" font-size="12" fill="#DC2626" text-anchor="end">(0)</text>'
        f'<text x="330" y="123" font-family="monospace" font-size="12" fill="#DC2626" text-anchor="end">{rand_fmt(veh_depr, bracket_negative=True)}</text>'
        f'<text x="450" y="123" font-family="monospace" font-size="12" fill="#DC2626" text-anchor="end">{rand_fmt(eq_depr, bracket_negative=True)}</text>'
        f'<text x="570" y="123" font-family="monospace" font-size="12" font-weight="700" fill="#DC2626" text-anchor="end">{rand_fmt(veh_depr + eq_depr, bracket_negative=True)}</text>'
        # Row 3: Carrying Value
        f'<rect x="20" y="133" width="560" height="32" fill="{pal["highlight"]}" stroke="{pal["accent"]}" stroke-width="1.5" />'
        f'<text x="30" y="154" font-family="sans-serif" font-size="12" font-weight="700" fill="{pal["header"]}">Carrying Value</text>'
        f'<text x="210" y="154" font-family="monospace" font-size="12" font-weight="700" fill="{pal["header"]}" text-anchor="end">{rand_fmt(land_amt)}</text>'
        f'<text x="330" y="154" font-family="monospace" font-size="12" font-weight="700" fill="{pal["header"]}" text-anchor="end">{rand_fmt(veh_carrying)}</text>'
        f'<text x="450" y="154" font-family="monospace" font-size="12" font-weight="700" fill="{pal["header"]}" text-anchor="end">{rand_fmt(eq_carrying)}</text>'
        f'<text x="570" y="154" font-family="monospace" font-size="13" font-weight="800" fill="{pal["header"]}" text-anchor="end">{rand_fmt(tot_carrying)}</text>'
        # Movements section preview
        f'<rect x="20" y="175" width="560" height="85" fill="#FFFFFF" stroke="#CBD5E1" />'
        f'<text x="30" y="198" font-family="sans-serif" font-size="12" font-weight="600" fill="#334155">Movements during financial year:</text>'
        f'<text x="45" y="222" font-family="sans-serif" font-size="11" fill="#475569">&bull; Additions at cost (Cash CJ purchases + Credit purchases)</text>'
        f'<text x="45" y="242" font-family="sans-serif" font-size="11" fill="#475569">&bull; Disposals at carrying value (Asset Disposal account entries)</text>'
        f'<text x="330" y="222" font-family="sans-serif" font-size="11" fill="#475569">&bull; Depreciation expense for current financial year</text>'
        f'<text x="330" y="242" font-family="sans-serif" font-size="11" fill="#475569">&bull; Land &amp; buildings are NOT subject to depreciation</text>'
        # Note
        f'<rect x="20" y="270" width="560" height="36" rx="4" fill="#F1F5F9" />'
        f'<text x="300" y="292" font-family="sans-serif" font-size="11" font-weight="600" fill="#475569" text-anchor="middle">Carrying Value = Cost &minus; Accumulated Depreciation | Highlighted: {highlight_asset}</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_working_capital_breakdown_svg(
    seed: int,
    ca_amt: int = 180000,
    cl_amt: int = 90000,
    inv_amt: int = 80000,
    rec_amt: int = 65000,
    cash_amt: int = 35000,
) -> Dict[str, Any]:
    """Renders a Working Capital (Current Assets vs Current Liabilities) visual schedule."""
    r = random.Random(seed)
    uid = f"wc_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"pri": "#1E3A8A", "sec": "#059669", "net": "#7C3AED", "bg": "#F8FAFC"},
        {"pri": "#0F766E", "sec": "#DC2626", "net": "#2563EB", "bg": "#F0FDF4"},
        {"pri": "#4338CA", "sec": "#B45309", "net": "#059669", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    wc_net = ca_amt - cl_amt

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="wc_grad_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["pri"]}" />'
        f'    <stop offset="100%" stop-color="{pal["sec"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="34" fill="url(#wc_grad_{uid})" />'
        f'<text x="20" y="22" font-family="sans-serif" font-size="13" font-weight="700" fill="#FFFFFF">WORKING CAPITAL &amp; LIQUIDITY BREAKDOWN</text>'
        f'<text x="580" y="22" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: WC-G10-S{seed}</text>'
        # Left Panel: Current Assets
        f'<rect x="25" y="50" width="260" height="200" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="25" y="50" width="260" height="26" rx="6" fill="{pal["pri"]}" />'
        f'<text x="35" y="68" font-family="sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">CURRENT ASSETS ({rand_fmt(ca_amt)})</text>'
        f'<text x="40" y="105" font-family="sans-serif" font-size="12" fill="#334155">Note 4: Inventories</text>'
        f'<text x="270" y="105" font-family="monospace" font-size="12" font-weight="600" fill="#0F172A" text-anchor="end">{rand_fmt(inv_amt)}</text>'
        f'<text x="40" y="145" font-family="sans-serif" font-size="12" fill="#334155">Note 5: Trade Receivables</text>'
        f'<text x="270" y="145" font-family="monospace" font-size="12" font-weight="600" fill="#0F172A" text-anchor="end">{rand_fmt(rec_amt)}</text>'
        f'<text x="40" y="185" font-family="sans-serif" font-size="12" fill="#334155">Note 6: Cash &amp; Equivalents</text>'
        f'<text x="270" y="185" font-family="monospace" font-size="12" font-weight="600" fill="#0F172A" text-anchor="end">{rand_fmt(cash_amt)}</text>'
        f'<line x1="35" y1="210" x2="275" y2="210" stroke="#CBD5E1" />'
        f'<text x="40" y="235" font-family="sans-serif" font-size="12" font-weight="700" fill="{pal["pri"]}">Total Current Assets</text>'
        f'<text x="270" y="235" font-family="monospace" font-size="13" font-weight="700" fill="{pal["pri"]}" text-anchor="end">{rand_fmt(ca_amt)}</text>'
        # Right Panel: Current Liabilities
        f'<rect x="315" y="50" width="260" height="200" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="315" y="50" width="260" height="26" rx="6" fill="#DC2626" />'
        f'<text x="325" y="68" font-family="sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">CURRENT LIABILITIES ({rand_fmt(cl_amt)})</text>'
        f'<text x="330" y="105" font-family="sans-serif" font-size="12" fill="#334155">Note 8: Trade &amp; Other Payables</text>'
        f'<text x="560" y="105" font-family="monospace" font-size="12" font-weight="600" fill="#0F172A" text-anchor="end">{rand_fmt(int(cl_amt * 0.75))}</text>'
        f'<text x="330" y="145" font-family="sans-serif" font-size="12" fill="#334155">Short-term borrowings / Overdraft</text>'
        f'<text x="560" y="145" font-family="monospace" font-size="12" font-weight="600" fill="#0F172A" text-anchor="end">{rand_fmt(int(cl_amt * 0.25))}</text>'
        f'<line x1="325" y1="210" x2="565" y2="210" stroke="#CBD5E1" />'
        f'<text x="330" y="235" font-family="sans-serif" font-size="12" font-weight="700" fill="#DC2626">Total Current Liabilities</text>'
        f'<text x="560" y="235" font-family="monospace" font-size="13" font-weight="700" fill="#DC2626" text-anchor="end">{rand_fmt(cl_amt)}</text>'
        # Bottom Summary Card: Net Working Capital
        f'<rect x="25" y="262" width="550" height="42" rx="6" fill="#F1F5F9" stroke="{pal["net"]}" stroke-width="1.5" />'
        f'<text x="40" y="288" font-family="sans-serif" font-size="13" font-weight="700" fill="#1E293B">Net Working Capital (CA &minus; CL):</text>'
        f'<text x="320" y="288" font-family="monospace" font-size="14" font-weight="800" fill="{pal["net"]}">{rand_fmt(wc_net)}</text>'
        f'<text x="560" y="288" font-family="sans-serif" font-size="11" font-weight="600" fill="#64748B" text-anchor="end">Buffer for Short-Term Solvency</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }

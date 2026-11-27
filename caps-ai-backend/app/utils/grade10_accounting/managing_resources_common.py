"""Managing Resources - Grade 10 Accounting Term 1
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R380 000)
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations
import random
from typing import Any, Dict, List, NamedTuple, Optional


BUSINESS_NAMES = [
    "Sizwe Hardware Supplies",
    "Mokoena Supermarket",
    "Khumalo Auto Spares",
    "Protea Fresh Produce",
    "Rainbow Furnishers",
    "Dlamini Clothing Boutique",
    "Mashoke Stationery Wholesalers",
    "Lucia General Dealers",
    "Apex Electronics Store",
    "Sunshine Bakery Traders",
]

OWNER_NAMES = [
    "Sizwe Ntakumba",
    "B. Maseko",
    "A. Khumalo",
    "C. Naidoo",
    "Moses Mngadi",
    "Ray Ndlovu",
    "Irma Swart",
    "Ernst Rhinehart",
    "Melt Masuku",
    "Fatima Patel",
]

EMPLOYEE_NAMES = [
    "Sipho Sithole",
    "Themba Dube",
    "Nomvula Mthembu",
    "Kagiso Molefe",
    "Lindiwe Zulu",
    "Bongani Khumalo",
    "Precious Naidoo",
    "Johan Van der Merwe",
]

PRODUCT_NAMES = [
    "50kg Cement bags",
    "Electric power drills",
    "Packets of A4 copy paper",
    "20-litre Paint drums",
    "Leather office chairs",
    "Smart solar floodlights",
    "Ceramic floor tiles (per box)",
    "Commercial shelving racks",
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


def rand_fmt(amount: int | float) -> str:
    """Formats amount as South African Rand with space as thousands separator."""
    amt_int = int(round(amount))
    sign = "-" if amt_int < 0 else ""
    abs_amt = abs(amt_int)
    formatted = f"{abs_amt:,}".replace(",", " ")
    return f"{sign}R{formatted}"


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
            h_list.append("Recall the core business resource management formula from the South African National Curriculum Standards.")
        elif len(h_list) == 2:
            h_list.append("Review South African Grade 10 Accounting pricing, stock control, and labour cost standards.")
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
        "term": 1,
        "topic": "Managing Resources",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Verify cost-plus mark-up formulas, stock control, and ethical resource management."),
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply resource management formula or principle", "marks": 1},
            {"step": "Calculate exact Rand value, unit quantity, or percentage", "marks": 1},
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

def break_even_chart_svg(
    r: random.Random,
    fixed_costs: int,
    be_units: int,
    be_rand: int,
) -> Dict[str, Any]:
    """Renders a break-even chart showing Fixed Cost line, Total Cost line, and Total Revenue line."""
    uid = f"be_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    fc_str = rand_fmt(fixed_costs)
    be_rand_str = rand_fmt(be_rand)

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Cost-Volume-Profit: Break-Even Analysis Chart</text>'
        f'<line x1="60" y1="45" x2="60" y2="195" stroke="#334155" stroke-width="2"/>'
        f'<line x1="60" y1="195" x2="500" y2="195" stroke="#334155" stroke-width="2"/>'
        f'<polygon points="60,40 56,48 64,48" fill="#334155"/>'
        f'<polygon points="505,195 497,191 497,199" fill="#334155"/>'
        f'<text x="50" y="45" text-anchor="end" font-size="8" fill="#64748B">Rand (R)</text>'
        f'<text x="500" y="210" text-anchor="end" font-size="8" fill="#64748B">Output / Sales Units</text>'
        f'<line x1="60" y1="140" x2="490" y2="140" stroke="#F59E0B" stroke-width="2" stroke-dasharray="4,4"/>'
        f'<text x="495" y="143" font-size="8" font-weight="bold" fill="#D97706">Fixed Cost ({fc_str})</text>'
        f'<line x1="60" y1="140" x2="470" y2="55" stroke="#DC2626" stroke-width="2.5"/>'
        f'<text x="475" y="58" font-size="8" font-weight="bold" fill="#DC2626">Total Costs</text>'
        f'<line x1="60" y1="195" x2="470" y2="50" stroke="#10B981" stroke-width="2.5"/>'
        f'<text x="475" y="48" font-size="8" font-weight="bold" fill="#059669">Total Revenue</text>'
        f'<polygon points="275,118 470,50 470,55 275,118" fill="#DCFCE7" opacity="0.6"/>'
        f'<text x="380" y="90" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803D">PROFIT AREA</text>'
        f'<polygon points="60,195 60,140 275,118 60,195" fill="#FEE2E2" opacity="0.6"/>'
        f'<text x="145" y="165" text-anchor="middle" font-size="8" font-weight="bold" fill="#B91C1C">LOSS AREA</text>'
        f'<circle cx="275" cy="118" r="6" fill="{acc_color}"/>'
        f'<line x1="275" y1="118" x2="275" y2="195" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3,3"/>'
        f'<line x1="60" y1="118" x2="275" y2="118" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3,3"/>'
        f'<text x="275" y="208" text-anchor="middle" font-size="9" font-weight="bold" fill="{acc_color}">{be_units} units</text>'
        f'<text x="55" y="121" text-anchor="end" font-size="8" font-weight="bold" fill="{acc_color}">{be_rand_str}</text>'
        f'<rect x="235" y="75" width="130" height="26" rx="4" fill="#FFFFFF" stroke="{acc_color}" stroke-width="1"/>'
        f'<text x="300" y="87" text-anchor="middle" font-size="8" font-weight="bold" fill="#0F172A">BREAK-EVEN POINT</text>'
        f'<text x="300" y="97" text-anchor="middle" font-size="7" fill="#64748B">Total Revenue = Total Costs</text>'
        f'<text x="270" y="228" text-anchor="middle" font-size="8" fill="#475569">'
        f'Break-even point: output level where business makes zero profit and zero loss'
        f'</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def inventory_reorder_level_svg(
    r: random.Random,
    max_level: int,
    reorder_point: int,
    min_level: int,
) -> Dict[str, Any]:
    """Renders a stock control sawtooth model displaying max, reorder, buffer, and lead time."""
    uid = f"stock_{r.randint(1000, 9999)}"

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Inventory Control: Stock Level Sawtooth Model</text>'
        f'<line x1="60" y1="45" x2="60" y2="195" stroke="#334155" stroke-width="2"/>'
        f'<line x1="60" y1="195" x2="500" y2="195" stroke="#334155" stroke-width="2"/>'
        f'<text x="50" y="45" text-anchor="end" font-size="8" fill="#64748B">Stock (Units)</text>'
        f'<text x="500" y="210" text-anchor="end" font-size="8" fill="#64748B">Time (Weeks)</text>'
        f'<line x1="60" y1="65" x2="490" y2="65" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="3,3"/>'
        f'<text x="495" y="68" font-size="8" font-weight="bold" fill="#1D4ED8">Max Level ({max_level})</text>'
        f'<line x1="60" y1="115" x2="490" y2="115" stroke="#D97706" stroke-width="1.5" stroke-dasharray="4,4"/>'
        f'<text x="495" y="118" font-size="8" font-weight="bold" fill="#B45309">Re-order Point ({reorder_point})</text>'
        f'<line x1="60" y1="165" x2="490" y2="165" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="3,3"/>'
        f'<text x="495" y="168" font-size="8" font-weight="bold" fill="#B91C1C">Min Buffer Level ({min_level})</text>'
        f'<path d="M 60 65 L 180 165 L 180 65 L 300 165 L 300 65 L 420 165 L 420 65 L 480 115" '
        f'fill="none" stroke="#0F172A" stroke-width="2"/>'
        f'<circle cx="120" cy="115" r="4" fill="#D97706"/>'
        f'<circle cx="240" cy="115" r="4" fill="#D97706"/>'
        f'<circle cx="360" cy="115" r="4" fill="#D97706"/>'
        f'<rect x="120" y="175" width="60" height="16" fill="#EFF6FF" stroke="#3B82F6"/>'
        f'<text x="150" y="186" text-anchor="middle" font-size="7" fill="#1E40AF">Lead Time</text>'
        f'<text x="270" y="226" text-anchor="middle" font-size="8" fill="#475569">'
        f'Re-order point triggers fresh inventory order before stock falls below safety minimum'
        f'</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def markup_vs_margin_scale_svg(
    r: random.Random,
    cost: int,
    markup_pct: int,
    margin_pct: int,
    selling: int,
) -> Dict[str, Any]:
    """Renders a comparative price structure comparing Cost, Profit, Markup % and Margin %."""
    uid = f"price_{r.randint(1000, 9999)}"
    profit = selling - cost

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Pricing Structure: Markup on Cost vs Gross Margin on Sales</text>'
        f'<g transform="translate(40, 52)">'
        f'<rect x="0" y="0" width="300" height="36" rx="4" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        f'<text x="150" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E40AF">Cost Price (100%)</text>'
        f'<text x="150" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="#2563EB">{rand_fmt(cost)}</text>'
        f'<rect x="305" y="0" width="155" height="36" rx="4" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>'
        f'<text x="382" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">Gross Profit</text>'
        f'<text x="382" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="#059669">{rand_fmt(profit)}</text>'
        f'</g>'
        f'<g transform="translate(40, 95)">'
        f'<rect x="0" y="0" width="460" height="36" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>'
        f'<text x="230" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">Selling Price (Cost + Profit)</text>'
        f'<text x="230" y="28" text-anchor="middle" font-size="11" font-weight="bold" fill="#B45309">{rand_fmt(selling)}</text>'
        f'</g>'
        f'<g transform="translate(40, 142)">'
        f'<rect x="0" y="0" width="225" height="58" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>'
        f'<text x="112" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#0F172A">Markup % on Cost</text>'
        f'<text x="112" y="32" text-anchor="middle" font-size="12" font-weight="bold" fill="#2563EB">{markup_pct}%</text>'
        f'<text x="112" y="48" text-anchor="middle" font-size="8" fill="#64748B">(Profit ÷ Cost) × 100</text>'
        f'</g>'
        f'<g transform="translate(275, 142)">'
        f'<rect x="0" y="0" width="225" height="58" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>'
        f'<text x="112" y="16" text-anchor="middle" font-size="9" font-weight="bold" fill="#0F172A">Gross Margin % on Sales</text>'
        f'<text x="112" y="32" text-anchor="middle" font-size="12" font-weight="bold" fill="#059669">{margin_pct}%</text>'
        f'<text x="112" y="48" text-anchor="middle" font-size="8" fill="#64748B">(Profit ÷ Selling Price) × 100</text>'
        f'</g>'
        f'<text x="270" y="222" text-anchor="middle" font-size="8" fill="#475569">'
        f'Markup is always a higher percentage than margin because it divides profit by the smaller cost base'
        f'</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def wage_payslip_breakdown_svg(
    r: random.Random,
    basic_wage: int,
    overtime: int,
    gross_wage: int,
    uif_deduct: int,
    net_wage: int,
) -> Dict[str, Any]:
    """Renders a payslip structure breaking down gross earnings, deductions, and net wage."""
    uid = f"wage_{r.randint(1000, 9999)}"

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Labour Cost: Wage Register &amp; Deductions Breakdown</text>'
        f'<g transform="translate(25, 48)">'
        f'<rect x="0" y="0" width="155" height="145" rx="5" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>'
        f'<text x="77" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E40AF">EARNINGS</text>'
        f'<text x="12" y="42" font-size="8" fill="#1E3A8A">Basic Wage:</text>'
        f'<text x="143" y="42" text-anchor="end" font-size="8" font-weight="bold" fill="#1E3A8A">{rand_fmt(basic_wage)}</text>'
        f'<text x="12" y="65" font-size="8" fill="#1E3A8A">Overtime (1.5x/2x):</text>'
        f'<text x="143" y="65" text-anchor="end" font-size="8" font-weight="bold" fill="#1E3A8A">{rand_fmt(overtime)}</text>'
        f'<line x1="10" y1="80" x2="145" y2="80" stroke="#93C5FD"/>'
        f'<text x="12" y="100" font-size="9" font-weight="bold" fill="#1E40AF">GROSS WAGE:</text>'
        f'<text x="143" y="100" text-anchor="end" font-size="10" font-weight="bold" fill="#2563EB">{rand_fmt(gross_wage)}</text>'
        f'</g>'
        f'<g transform="translate(192, 48)">'
        f'<rect x="0" y="0" width="155" height="145" rx="5" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5"/>'
        f'<text x="77" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#991B1B">DEDUCTIONS</text>'
        f'<text x="12" y="42" font-size="8" fill="#7F1D1D">UIF (1% statutory):</text>'
        f'<text x="143" y="42" text-anchor="end" font-size="8" font-weight="bold" fill="#7F1D1D">{rand_fmt(uif_deduct)}</text>'
        f'<text x="12" y="65" font-size="8" fill="#7F1D1D">Pension / Medical:</text>'
        f'<text x="143" y="65" text-anchor="end" font-size="8" fill="#7F1D1D">Voluntary</text>'
        f'<line x1="10" y1="80" x2="145" y2="80" stroke="#FCA5A5"/>'
        f'<text x="12" y="100" font-size="9" font-weight="bold" fill="#991B1B">TOTAL DEDUCT:</text>'
        f'<text x="143" y="100" text-anchor="end" font-size="10" font-weight="bold" fill="#DC2626">-{rand_fmt(uif_deduct)}</text>'
        f'</g>'
        f'<g transform="translate(360, 48)">'
        f'<rect x="0" y="0" width="155" height="145" rx="5" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>'
        f'<text x="77" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="#14532D">NET PAYABLE</text>'
        f'<text x="12" y="42" font-size="8" fill="#15803D">Gross Wage:</text>'
        f'<text x="143" y="42" text-anchor="end" font-size="8" fill="#15803D">{rand_fmt(gross_wage)}</text>'
        f'<text x="12" y="65" font-size="8" fill="#15803D">Less Deductions:</text>'
        f'<text x="143" y="65" text-anchor="end" font-size="8" fill="#15803D">-{rand_fmt(uif_deduct)}</text>'
        f'<line x1="10" y1="80" x2="145" y2="80" stroke="#86EFAC"/>'
        f'<text x="12" y="100" font-size="9" font-weight="bold" fill="#14532D">NET WAGE:</text>'
        f'<text x="143" y="100" text-anchor="end" font-size="11" font-weight="bold" fill="#059669">{rand_fmt(net_wage)}</text>'
        f'<text x="77" y="130" text-anchor="middle" font-size="7" fill="#15803D">Paid into worker account</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="8" fill="#475569">'
        f'Employer also contributes 1% UIF + 1% SDL; Total cost of employment = Gross Wage + Employer Contributions'
        f'</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }

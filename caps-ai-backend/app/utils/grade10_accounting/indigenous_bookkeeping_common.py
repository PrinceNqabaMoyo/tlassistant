"""Informal or Indigenous Bookkeeping Systems - Grade 10 Accounting Term 4 Topic 3
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R450, negative (R120) or -R120)
- Informal Daily Cash Cycle (Cash In -> Bulk Market Replenishment -> Taxi Transport -> Retail Sales) SVG
- Bulk-Breaking Economics & Unit Fractioning Packaging Schedule SVG
- Authentic 2D Single-Entry Notebook / Daily Cash Summary Sheet SVG
- Informal-to-Formal Accounting Progression Bridge SVG
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, NamedTuple, Optional, Tuple


TRADER_PROFILES = [
    ("Mama Thandi Sithole", "Fresh Produce Street Stall", "Warwick Junction, Durban"),
    ("Bra Joe Molefe", "Corner Tuck-shop & Spaza", "Soweto, Johannesburg"),
    ("Sipho Mkhize", "Haircuts & Phone Accessories Booth", "Mitchells Plain, Cape Town"),
    ("Aunty Fatima Patel", "Home-baked Roti & Samosa Stall", "Chatsworth, Durban"),
    ("Bongani Khumalo", "Wholesale Vegetable Fractioning Vendor", "Tshwane CBD"),
    ("Zanele Dlamini", "Stationery & Snacks Kiosk", "Umlazi, KwaZulu-Natal"),
    ("Solomon Ndlovu", "Traditional Wooden Utensils & Crafts Stall", "Polokwane, Limpopo"),
    ("Gogo Nomsa Buthelezi", "Fruit & Sweet Vendor outside Station", "Germiston, Gauteng"),
]

STOKVEL_NAMES = [
    "Masakhane Women's Savings Club",
    "Bambanani Grocery Stokvel",
    "Sinomonde Rotating Credit Club (Umgalelo)",
    "Zamani Micro-traders Mutual Scheme",
    "Phakamani Street Vendors Association",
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
            h_list.append("Recall the daily cash turnaround cycle and survivalist goals of informal traders.")
        elif len(h_list) == 2:
            h_list.append("Remember the bulk-breaking formula: Total Selling Revenue minus (Bulk Cost + Packaging + Transport) = Net Profit.")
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
        "topic": "Informal or indigenous bookkeeping systems",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Contrast informal stokvel/ubuntu recordkeeping practices with formal double-entry accounting controls."),
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply informal bookkeeping concept, bulk-breaking calculation, or internal control rule", "marks": 1},
            {"step": "Calculate exact Rand amount or evaluate commercial/formalization implication", "marks": 1},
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

def build_informal_cash_cycle_svg(
    seed: int,
    highlight_step: str = "Wholesale Stock Purchases",
) -> Dict[str, Any]:
    """Renders the 4-phase Daily Cash Turnaround Cycle of an informal trader."""
    r = random.Random(seed)
    uid = f"icc_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"p1": "#D97706", "p2": "#059669", "p3": "#2563EB", "p4": "#7C3AED", "bg": "#F8FAFC"},
        {"p1": "#EA580C", "p2": "#10B981", "p3": "#0284C7", "p4": "#4F46E5", "bg": "#F0FDF4"},
        {"p1": "#B45309", "p2": "#0D9488", "p3": "#4338CA", "p4": "#C026D3", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    steps = [
        ("1. Early Morning Cash", "Opening cash float + yesterday's savings", 30, 60, pal["p1"]),
        ("2. Wholesale Stocking", "Bulk fresh produce market / wholesale cash purchases", 310, 60, pal["p2"]),
        ("3. Retail Trading Day", "Stall setup, bulk-breaking & daily cash customer sales", 310, 180, pal["p3"]),
        ("4. Evening Reconciliation", "Till tally, drawings for food & tomorrow's stock cash", 30, 180, pal["p4"]),
    ]

    cards_svg = []
    for title, desc, x, y, col in steps:
        is_hl = highlight_step.lower() in title.lower() or highlight_step.lower() in desc.lower()
        fill_col = "#FEF3C7" if is_hl else "#FFFFFF"
        border_w = "2.5" if is_hl else "1"
        stroke_col = "#D97706" if is_hl else "#CBD5E1"

        cards_svg.append(
            f'<rect x="{x}" y="{y}" width="255" height="95" rx="6" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{border_w}" />'
            f'<circle cx="{x + 20}" cy="{y + 24}" r="10" fill="{col}" />'
            f'<text x="{x + 38}" y="{y + 28}" font-family="sans-serif" font-size="11.5" font-weight="700" fill="#1E293B">{title}</text>'
            f'<line x1="{x + 15}" y1="{y + 44}" x2="{x + 240}" y2="{y + 44}" stroke="#E2E8F0" />'
            f'<text x="{x + 15}" y="{y + 64}" font-family="sans-serif" font-size="10" fill="#475569">{desc[:36]}</text>'
            f'<text x="{x + 15}" y="{y + 80}" font-family="sans-serif" font-size="10" fill="#475569">{desc[36:72]}</text>'
        )

    # Connecting Cycle Arrows
    arrows = [
        f'<path d="M 288 107 L 305 107" stroke="{pal["p1"]}" stroke-width="2.5" marker-end="url(#arr)" />',
        f'<path d="M 437 158 L 437 175" stroke="{pal["p2"]}" stroke-width="2.5" />',
        f'<path d="M 305 227 L 288 227" stroke="{pal["p3"]}" stroke-width="2.5" />',
        f'<path d="M 157 175 L 157 158" stroke="{pal["p4"]}" stroke-width="2.5" />',
    ]

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="icc_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["p1"]}" />'
        f'    <stop offset="100%" stop-color="{pal["p3"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#icc_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">THE INFORMAL TRADER DAILY CASH TURNAROUND CYCLE</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: ICC-G10-S{seed}</text>'
        + "".join(cards_svg)
        + "".join(arrows)
        + f'<rect x="25" y="286" width="550" height="26" rx="4" fill="#F1F5F9" />'
        f'<text x="300" y="303" font-family="sans-serif" font-size="10" font-weight="600" fill="#475569" text-anchor="middle">Active Cycle Phase: {highlight_step} | Continuous 24-Hour Survivalist Liquidity</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_bulk_breaking_economics_svg(
    seed: int,
    bulk_cost: int = 120,
    packet_count: int = 20,
    packet_price: int = 10,
    profit_amt: int = 65,
) -> Dict[str, Any]:
    """Renders a visual schedule of Bulk Breaking and Unit Fractioning Economics."""
    r = random.Random(seed)
    uid = f"bbe_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"bulk": "#B45309", "pack": "#059669", "costs": "#DC2626", "bg": "#F8FAFC"},
        {"bulk": "#7C2D12", "pack": "#0D9488", "costs": "#B91C1C", "bg": "#F0FDF4"},
        {"bulk": "#4C1D95", "pack": "#2563EB", "costs": "#EA580C", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    tot_sales = packet_count * packet_price
    cost_per_packet = bulk_cost / packet_count

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="bbe_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["bulk"]}" />'
        f'    <stop offset="100%" stop-color="{pal["pack"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#bbe_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">UNIT FRACTIONING &amp; BULK-BREAKING ECONOMICS</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: BBE-G10-S{seed}</text>'
        # Left Panel: Wholesale Bulk Purchase
        f'<rect x="25" y="48" width="220" height="225" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="25" y="48" width="220" height="26" rx="6" fill="{pal["bulk"]}" />'
        f'<text x="135" y="66" font-family="sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">WHOLESALE BULK SACK</text>'
        # Sack Illustration Graphic
        f'<rect x="65" y="90" width="140" height="95" rx="12" fill="#FEF3C7" stroke="{pal["bulk"]}" stroke-width="2" />'
        f'<text x="135" y="125" font-family="sans-serif" font-size="13" font-weight="800" fill="{pal["bulk"]}" text-anchor="middle">50 kg SACK</text>'
        f'<text x="135" y="145" font-family="sans-serif" font-size="10.5" fill="#78350F" text-anchor="middle">Fresh Market Produce</text>'
        f'<text x="135" y="165" font-family="monospace" font-size="13" font-weight="700" fill="#1E293B" text-anchor="middle">Cost: {rand_fmt(bulk_cost)}</text>'
        f'<text x="35" y="215" font-family="sans-serif" font-size="10" fill="#64748B">&bull; Transport fare: R15 / sack</text>'
        f'<text x="35" y="235" font-family="sans-serif" font-size="10" fill="#64748B">&bull; Plastic packets: R10 / pack</text>'
        f'<text x="35" y="255" font-family="sans-serif" font-size="10.5" font-weight="700" fill="{pal["costs"]}">Total Input Cost: {rand_fmt(bulk_cost + 25)}</text>'
        # Arrow: Unit Fractioning / Repackaging
        f'<path d="M 255 160 L 290 160" stroke="#64748B" stroke-width="3" />'
        f'<polygon points="295,160 285,153 285,167" fill="#64748B" />'
        f'<text x="275" y="148" font-family="sans-serif" font-size="9" font-weight="700" fill="#475569" text-anchor="middle">FRACTION</text>'
        # Right Panel: Retail Customer Packets
        f'<rect x="305" y="48" width="270" height="225" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" />'
        f'<rect x="305" y="48" width="270" height="26" rx="6" fill="{pal["pack"]}" />'
        f'<text x="440" y="66" font-family="sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">CONSUMER RETAIL PACKETS</text>'
        # Small packet representation
        f'<rect x="325" y="90" width="65" height="50" rx="4" fill="#F0FDF4" stroke="{pal["pack"]}" stroke-width="1.5" />'
        f'<text x="357" y="112" font-family="sans-serif" font-size="9.5" font-weight="700" fill="{pal["pack"]}" text-anchor="middle">2 kg Pkt</text>'
        f'<text x="357" y="128" font-family="monospace" font-size="9.5" font-weight="700" fill="#1E293B" text-anchor="middle">{rand_fmt(packet_price)}</text>'
        f'<rect x="400" y="90" width="65" height="50" rx="4" fill="#F0FDF4" stroke="{pal["pack"]}" stroke-width="1.5" />'
        f'<text x="432" y="112" font-family="sans-serif" font-size="9.5" font-weight="700" fill="{pal["pack"]}" text-anchor="middle">2 kg Pkt</text>'
        f'<text x="432" y="128" font-family="monospace" font-size="9.5" font-weight="700" fill="#1E293B" text-anchor="middle">{rand_fmt(packet_price)}</text>'
        f'<rect x="475" y="90" width="85" height="50" rx="4" fill="#F8FAFC" stroke="#CBD5E1" stroke-dasharray="3" />'
        f'<text x="517" y="120" font-family="sans-serif" font-size="11" font-weight="700" fill="#64748B" text-anchor="middle">... x {packet_count}</text>'
        f'<text x="325" y="165" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B">Yield: {packet_count} packets @ {rand_fmt(packet_price)} each</text>'
        f'<text x="325" y="185" font-family="monospace" font-size="12" font-weight="700" fill="{pal["pack"]}">Total Retail Sales: {rand_fmt(tot_sales)}</text>'
        f'<line x1="320" y1="200" x2="560" y2="200" stroke="#CBD5E1" />'
        f'<text x="325" y="222" font-family="sans-serif" font-size="10.5" fill="#334155">Less: Bulk Stock &amp; Transport ({rand_fmt(bulk_cost + 25)})</text>'
        f'<text x="325" y="248" font-family="sans-serif" font-size="12" font-weight="800" fill="{pal["pack"]}">NET TRADER PROFIT: {rand_fmt(profit_amt)}</text>'
        # Footer
        f'<rect x="25" y="286" width="550" height="26" rx="4" fill="#F1F5F9" />'
        f'<text x="300" y="303" font-family="sans-serif" font-size="10" font-weight="600" fill="#475569" text-anchor="middle">Economic Value: Affordable Micro-Quantities for Low-Income Township Households</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_single_entry_cash_book_svg(
    seed: int,
    highlight_row: str = "Closing Cash",
    open_float: int = 150,
    total_in: int = 680,
    total_out: int = 490,
    close_cash: int = 340,
) -> Dict[str, Any]:
    """Renders an authentic 2D Single-Entry Columnar Notebook layout."""
    r = random.Random(seed)
    uid = f"sec_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"hdr": "#1E3A8A", "inc": "#059669", "exp": "#DC2626", "bg": "#F8FAFC"},
        {"hdr": "#064E3B", "inc": "#10B981", "exp": "#B91C1C", "bg": "#F0FDF4"},
        {"hdr": "#4C1D95", "inc": "#2563EB", "exp": "#EA580C", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    entries = [
        ("06:00", "Opening cash float in till tin", rand_fmt(open_float), "-", rand_fmt(open_float)),
        ("07:30", "Mini-bus taxi transport to city market", "-", rand_fmt(35), rand_fmt(open_float - 35)),
        ("08:15", "Wholesale purchase of 2 x vegetable sacks", "-", rand_fmt(240), rand_fmt(open_float - 35 - 240)),
        ("12:00", "Morning cash sales of repackaged packets", rand_fmt(380), "-", rand_fmt(open_float - 35 - 240 + 380)),
        ("15:30", "Plastic packaging bags bought", "-", rand_fmt(25), rand_fmt(open_float - 35 - 240 + 380 - 25)),
        ("17:00", "Afternoon peak-hour commuter sales", rand_fmt(300), "-", rand_fmt(close_cash)),
    ]

    rows_svg = []
    y_start = 68
    row_h = 28

    for i, (time_str, desc, in_val, out_val, bal_val) in enumerate(entries):
        y = y_start + (i * row_h)
        is_hl = highlight_row.lower() in desc.lower()
        bg_col = "#FEF3C7" if is_hl else ("#FFFFFF" if i % 2 == 0 else "#F8FAFC")
        border_w = "1.5" if is_hl else "0.5"

        rows_svg.append(
            f'<rect x="25" y="{y}" width="550" height="{row_h - 2}" fill="{bg_col}" stroke="#CBD5E1" stroke-width="{border_w}" />'
            f'<text x="35" y="{y + 18}" font-family="monospace" font-size="10.5" fill="#475569">{time_str}</text>'
            f'<text x="90" y="{y + 18}" font-family="sans-serif" font-size="10.5" fill="#1E293B">{desc}</text>'
            f'<text x="370" y="{y + 18}" font-family="monospace" font-size="10.5" fill="{pal["inc"]}" text-anchor="end">{in_val}</text>'
            f'<text x="460" y="{y + 18}" font-family="monospace" font-size="10.5" fill="{pal["exp"]}" text-anchor="end">{out_val}</text>'
            f'<text x="560" y="{y + 18}" font-family="monospace" font-size="10.5" font-weight="700" fill="#0F172A" text-anchor="end">{bal_val}</text>'
        )

    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="sec_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["hdr"]}" />'
        f'    <stop offset="100%" stop-color="{pal["inc"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#sec_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">SINGLE-ENTRY INFORMAL CASH BOOK / DAILY TALLY</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: SEC-G10-S{seed}</text>'
        # Header Row
        f'<rect x="25" y="44" width="550" height="22" fill="#E2E8F0" />'
        f'<text x="35" y="58" font-family="sans-serif" font-size="10" font-weight="700" fill="#334155">TIME</text>'
        f'<text x="90" y="58" font-family="sans-serif" font-size="10" font-weight="700" fill="#334155">DESCRIPTION OF TRANSACTION</text>'
        f'<text x="370" y="58" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["inc"]}" text-anchor="end">CASH IN</text>'
        f'<text x="460" y="58" font-family="sans-serif" font-size="10" font-weight="700" fill="{pal["exp"]}" text-anchor="end">CASH OUT</text>'
        f'<text x="560" y="58" font-family="sans-serif" font-size="10" font-weight="700" fill="#1E293B" text-anchor="end">BALANCE</text>'
        + "".join(rows_svg)
        + f'<rect x="25" y="244" width="550" height="32" rx="4" fill="#F1F5F9" stroke="#94A3B8" />'
        f'<text x="35" y="264" font-family="sans-serif" font-size="11" font-weight="700" fill="#1E293B">DAILY TALLY TOTALS:</text>'
        f'<text x="370" y="264" font-family="monospace" font-size="11" font-weight="700" fill="{pal["inc"]}" text-anchor="end">{rand_fmt(total_in)}</text>'
        f'<text x="460" y="264" font-family="monospace" font-size="11" font-weight="700" fill="{pal["exp"]}" text-anchor="end">{rand_fmt(total_out)}</text>'
        f'<text x="560" y="264" font-family="monospace" font-size="12" font-weight="800" fill="#1E293B" text-anchor="end">{rand_fmt(close_cash)}</text>'
        # Footer
        f'<text x="300" y="302" font-family="sans-serif" font-size="10" fill="#64748B" text-anchor="middle">Simplicity Standard: Eliminates Complex Ledger Postings while Safeguarding Daily Cash</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }


def build_informal_to_formal_bridge_svg(
    seed: int,
    active_stage: str = "Micro-business Single-Entry",
) -> Dict[str, Any]:
    """Renders the 4-stage progression bridge from Informal Trader to Formal GAAP Enterprise."""
    r = random.Random(seed)
    uid = f"ifb_{r.randint(1000, 9999)}_{seed}"
    palettes = [
        {"s1": "#D97706", "s2": "#059669", "s3": "#2563EB", "s4": "#7C3AED", "bg": "#F8FAFC"},
        {"s1": "#EA580C", "s2": "#10B981", "s3": "#0284C7", "s4": "#4F46E5", "bg": "#F0FDF4"},
        {"s1": "#B45309", "s2": "#0D9488", "s3": "#4338CA", "s4": "#C026D3", "bg": "#FAF5FF"},
    ]
    pal = palettes[seed % len(palettes)]

    stages = [
        ("STAGE 1: Street Stall", "Cash-only, mental arithmetic, daily turnaround", 25, pal["s1"]),
        ("STAGE 2: Notebook", "Single-entry cash record, till slips in shoebox", 165, pal["s2"]),
        ("STAGE 3: Banking & SME", "Dedicated bank account, CRJ/CPJ journals, SEDA aid", 305, pal["s3"]),
        ("STAGE 4: Formal GAAP", "Double entry, Annual Financial Statements, SARS tax", 445, pal["s4"]),
    ]

    cards_svg = []
    for title, desc, x, col in stages:
        is_hl = active_stage.lower() in title.lower() or active_stage.lower() in desc.lower()
        fill_col = "#FEF3C7" if is_hl else "#FFFFFF"
        border_w = "2.5" if is_hl else "1"
        stroke_col = col if is_hl else "#CBD5E1"

        cards_svg.append(
            f'<rect x="{x}" y="65" width="130" height="185" rx="6" fill="{fill_col}" stroke="{stroke_col}" stroke-width="{border_w}" />'
            f'<rect x="{x}" y="65" width="130" height="26" rx="6" fill="{col}" />'
            f'<text x="{x + 65}" y="82" font-family="sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">PROGRESSION</text>'
            f'<text x="{x + 10}" y="112" font-family="sans-serif" font-size="10" font-weight="700" fill="#1E293B">{title[:15]}</text>'
            f'<text x="{x + 10}" y="126" font-family="sans-serif" font-size="9.5" font-weight="700" fill="#1E293B">{title[15:]}</text>'
            f'<line x1="{x + 10}" y1="140" x2="{x + 120}" y2="140" stroke="#E2E8F0" />'
            f'<text x="{x + 10}" y="162" font-family="sans-serif" font-size="9" fill="#475569">{desc[:20]}</text>'
            f'<text x="{x + 10}" y="176" font-family="sans-serif" font-size="9" fill="#475569">{desc[20:40]}</text>'
            f'<text x="{x + 10}" y="190" font-family="sans-serif" font-size="9" fill="#475569">{desc[40:60]}</text>'
        )

    # Bridge Progression Line
    svg_content = (
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="320" style="background:{pal["bg"]}; border-radius:8px;">'
        f'<defs>'
        f'  <linearGradient id="ifb_hdr_{uid}" x1="0" y1="0" x2="1" y2="0">'
        f'    <stop offset="0%" stop-color="{pal["s1"]}" />'
        f'    <stop offset="100%" stop-color="{pal["s4"]}" />'
        f'  </linearGradient>'
        f'</defs>'
        f'<rect x="0" y="0" width="600" height="32" fill="url(#ifb_hdr_{uid})" />'
        f'<text x="20" y="21" font-family="sans-serif" font-size="12.5" font-weight="700" fill="#FFFFFF">INFORMAL-TO-FORMAL ENTERPRISE PROGRESSION BRIDGE</text>'
        f'<text x="580" y="21" font-family="sans-serif" font-size="11" fill="#E2E8F0" text-anchor="end">Audit Ref: IFB-G10-S{seed}</text>'
        + "".join(cards_svg)
        + f'<path d="M 90 262 L 510 262" stroke="#64748B" stroke-width="2.5" stroke-dasharray="4" />'
        f'<polygon points="518,262 506,257 506,267" fill="#64748B" />'
        f'<text x="300" y="280" font-family="sans-serif" font-size="10.5" font-weight="700" fill="#334155" text-anchor="middle">Formalization Trajectory: Unlocks Micro-Loans, Bank Credit &amp; Government Tenders</text>'
        f'<text x="300" y="306" font-family="sans-serif" font-size="10" fill="#64748B" text-anchor="middle">Current Development Anchor: {active_stage}</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg_content,
        "diagram_role": "context",
        "seed_variant": seed,
    }

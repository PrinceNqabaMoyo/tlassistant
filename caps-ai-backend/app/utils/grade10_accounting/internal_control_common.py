"""Internal Control - Grade 10 Accounting Term 2 Topic 2
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R45 000)
- 4-Step Control Process Cycle, Separation of Duties Matrix, Inventory Sawtooth,
  Three-Way Matching Flowchart, Cash Control Cycle, and Debtor Age Analysis SVGs
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations
import random
from typing import Any, Dict, List, NamedTuple, Optional


BUSINESS_NAMES = [
    "MM Deliveries Logistics",
    "Sizwe Hardware Suppliers",
    "Mokoena Supermarket",
    "Khumalo Auto Spares",
    "Protea Fresh Produce Traders",
    "Rainbow Furnishers",
    "Dlamini Clothing Boutique",
    "Mashoke Stationery Wholesalers",
    "Apex Electronics Store",
    "Sunshine Bakery Supplies",
]

OWNER_NAMES = [
    "Moses Mngadi",
    "Sizwe Ntakumba",
    "B. Maseko",
    "A. Khumalo",
    "C. Naidoo",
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
    "Delivery vans and utility vehicles",
    "50kg Cement bags",
    "Electric power tools",
    "Packets of A4 copy paper",
    "20-litre Paint drums",
    "Office computer workstations",
    "Commercial display freezers",
    "Industrial warehouse shelving racks",
]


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
            h_list.append("Recall the core internal control principles from the Grade 10 Accounting curriculum.")
        elif len(h_list) == 2:
            h_list.append("Consider separation of duties, physical asset safeguarding, and prompt verification controls.")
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
        "term": 2,
        "topic": "Internal control",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Check separation of duties, authorisation, physical safeguarding, and independent verification controls."),
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "Identify or apply internal control principle", "marks": 1},
            {"step": "Evaluate operational risk or execute remedial control procedure", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = item.diagram_spec

    if item.table_data:
        res["table_data"] = item.table_data

    return res


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def build_control_process_cycle_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the 4-step internal control process cycle diagram."""
    uid = f"ctrl_cycle_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])
    bg_color = "#FFFFFF"

    steps = [
        ("1. Set Objectives", "Define short & long-term targets", 30, 40),
        ("2. Information Gathering", "Identify strengths & shortcomings", 280, 40),
        ("3. Analysis", "Evaluate causes of variances & waste", 280, 130),
        ("4. Action", "Execute remedial control protocols", 30, 130),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="{bg_color}" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Internal Control Process Cycle (4-Step Sequential Protocol)</text>'
    )

    # Add 4 boxes
    for title, desc, bx, by in steps:
        svg += (
            f'<rect x="{bx}" y="{by}" width="230" height="65" rx="5" fill="#F1F5F9" stroke="{acc_color}" stroke-width="1.5"/>'
            f'<text x="{bx + 115}" y="{by + 24}" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E293B">{title}</text>'
            f'<text x="{bx + 115}" y="{by + 45}" text-anchor="middle" font-size="9" fill="#64748B">{desc}</text>'
        )

    # Connecting workflow arrows
    svg += (
        f'<line x1="260" y1="72" x2="278" y2="72" stroke="{acc_color}" stroke-width="2"/>'
        f'<polygon points="278,68 285,72 278,76" fill="{acc_color}"/>'
        f'<line x1="395" y1="105" x2="395" y2="128" stroke="{acc_color}" stroke-width="2"/>'
        f'<polygon points="391,128 395,135 399,128" fill="{acc_color}"/>'
        f'<line x1="280" y1="162" x2="262" y2="162" stroke="{acc_color}" stroke-width="2"/>'
        f'<polygon points="262,158 255,162 262,166" fill="{acc_color}"/>'
        f'<line x1="145" y1="130" x2="145" y2="107" stroke="{acc_color}" stroke-width="2"/>'
        f'<polygon points="141,107 145,100 149,107" fill="{acc_color}"/>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "process_cycle",
    }


def build_separation_of_duties_matrix_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the 4-pillar separation of duties governance matrix."""
    uid = f"sep_duties_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#4F46E5", "#0D9488", "#C026D3", "#EA580C"])

    pillars = [
        ("1. Authorization", "Manager / Owner", "Approves orders, credit limits & EFTs", 20),
        ("2. Custody", "Cashier / Storekeeper", "Holds physical cash, keys & inventory", 145),
        ("3. Recording", "Bookkeeper / Clerk", "Enters invoices, journals & ledgers", 270),
        ("4. Reconciling", "Internal Auditor", "Verifies bank reconciliations & counts", 395),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 210" width="100%" height="200" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="190" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Internal Governance: Segregation of Duties Matrix</text>'
        f'<text x="270" y="42" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Independent functional pillars preventing fraud, collusion, and unauthorized transactions</text>'
    )

    for title, role, desc, bx in pillars:
        svg += (
            f'<rect x="{bx}" y="52" width="120" height="135" rx="5" fill="#F8FAFC" stroke="{acc_color}" stroke-width="1.5"/>'
            f'<rect x="{bx}" y="52" width="120" height="26" rx="4" fill="{acc_color}"/>'
            f'<text x="{bx + 60}" y="69" text-anchor="middle" font-size="10" font-weight="bold" fill="#FFFFFF">{title}</text>'
            f'<text x="{bx + 60}" y="95" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E293B">Responsible:</text>'
            f'<text x="{bx + 60}" y="110" text-anchor="middle" font-size="9" fill="{acc_color}">{role}</text>'
            f'<line x1="{bx + 10}" y1="120" x2="{bx + 110}" y2="120" stroke="#CBD5E1" stroke-width="1"/>'
            f'<foreignObject x="{bx + 5}" y="125" width="110" height="55">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px; color:#475569; text-align:center; line-height:1.2;">{desc}</div>'
            f'</foreignObject>'
        )

    svg += "</svg>"

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "segregation_matrix",
    }


def build_stock_reorder_sawtooth_svg(
    r: random.Random,
    max_stock: int,
    reorder_pt: int,
    min_stock: int,
) -> Dict[str, Any]:
    """Renders an inventory control sawtooth model illustrating max, re-order, safety stock, and lead time."""
    uid = f"stock_saw_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 230" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Inventory Control: Continuous Review Sawtooth Model</text>'
        f'<line x1="70" y1="40" x2="70" y2="180" stroke="#334155" stroke-width="2"/>'
        f'<line x1="70" y1="180" x2="500" y2="180" stroke="#334155" stroke-width="2"/>'
        f'<text x="60" y="45" text-anchor="end" font-size="10" fill="#64748B">Stock Units</text>'
        f'<text x="500" y="195" text-anchor="end" font-size="10" fill="#64748B">Time (Weeks)</text>'
    )

    # Reference lines
    # Max stock (y=55), Reorder pt (y=110), Min safety stock (y=155)
    svg += (
        f'<line x1="70" y1="55" x2="500" y2="55" stroke="#059669" stroke-width="1.5" stroke-dasharray="4,4"/>'
        f'<text x="505" y="59" font-size="9" font-weight="bold" fill="#059669">Max Level: {max_stock} units</text>'
        f'<line x1="70" y1="110" x2="500" y2="110" stroke="{acc_color}" stroke-width="1.5" stroke-dasharray="4,4"/>'
        f'<text x="505" y="114" font-size="9" font-weight="bold" fill="{acc_color}">Re-Order Point: {reorder_pt} units</text>'
        f'<line x1="70" y1="155" x2="500" y2="155" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,4"/>'
        f'<text x="505" y="159" font-size="9" font-weight="bold" fill="#DC2626">Minimum / Safety: {min_stock} units</text>'
    )

    # Sawtooth wave cycles
    # Cycle 1: (70, 55) -> (200, 155) -> (200, 55)
    # Cycle 2: (200, 55) -> (330, 155) -> (330, 55)
    # Cycle 3: (330, 55) -> (460, 155)
    path_d = "M 70 55 L 200 155 L 200 55 L 330 155 L 330 55 L 460 155"
    svg += (
        f'<path d="{path_d}" fill="none" stroke="{acc_color}" stroke-width="2.5"/>'
        f'<line x1="145" y1="110" x2="145" y2="180" stroke="#94A3B8" stroke-width="1" stroke-dasharray="2,2"/>'
        f'<line x1="200" y1="155" x2="200" y2="180" stroke="#94A3B8" stroke-width="1" stroke-dasharray="2,2"/>'
        f'<rect x="145" y="183" width="55" height="14" rx="2" fill="#E2E8F0"/>'
        f'<text x="172" y="193" text-anchor="middle" font-size="8" fill="#334155">Lead Time</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "sawtooth_inventory",
    }


def build_three_way_match_flowchart_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the 3-way matching internal control flowchart for creditor procurement."""
    uid = f"match3_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0284C7"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Procurement Internal Control: Three-Way Matching Verification</text>'
        f'<text x="270" y="40" text-anchor="middle" font-size="10" fill="#64748B">'
        f'All three independent documents must agree prior to authorizing creditor payment</text>'
    )

    docs = [
        ("1. Purchase Order (PO)", "Purchasing Department", "Verifies approved items, price & quantity ordered", 20),
        ("2. Goods Received (GRN)", "Warehouse Receiving Clerk", "Verifies physical arrival, count & quality", 190),
        ("3. Supplier Invoice", "External Supplier", "Verifies billing rate, discounts & banking details", 360),
    ]

    for title, dept, desc, bx in docs:
        svg += (
            f'<rect x="{bx}" y="50" width="160" height="75" rx="5" fill="#F1F5F9" stroke="{acc_color}" stroke-width="1.5"/>'
            f'<text x="{bx + 80}" y="68" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E293B">{title}</text>'
            f'<text x="{bx + 80}" y="82" text-anchor="middle" font-size="9" fill="{acc_color}">{dept}</text>'
            f'<foreignObject x="{bx + 5}" y="88" width="150" height="35">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px; color:#64748B; text-align:center; line-height:1.2;">{desc}</div>'
            f'</foreignObject>'
        )

    # Match central node
    svg += (
        f'<line x1="100" y1="125" x2="230" y2="155" stroke="{acc_color}" stroke-width="2"/>'
        f'<line x1="270" y1="125" x2="270" y2="148" stroke="{acc_color}" stroke-width="2"/>'
        f'<line x1="440" y1="125" x2="310" y2="155" stroke="{acc_color}" stroke-width="2"/>'
        f'<rect x="180" y="150" width="180" height="50" rx="6" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>'
        f'<text x="270" y="170" text-anchor="middle" font-size="11" font-weight="bold" fill="#15803D">Three-Way Match Check</text>'
        f'<text x="270" y="188" text-anchor="middle" font-size="9" fill="#166534">PASS: Authorize EFT / Cheque Payment</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "three_way_match",
    }


def build_cash_control_architecture_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the end-to-end cash safeguarding and banking control architecture."""
    uid = f"cash_ctrl_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0284C7", "#059669", "#7C3AED", "#D97706"])

    nodes = [
        ("1. Till Point", "Issue receipt immediately; locked audit roll", 20),
        ("2. Daily Count", "Cashier till count reconciled to audit tape", 150),
        ("3. Drop Safe", "Locked overnight safe; delay time-lock", 280),
        ("4. Banking Intact", "Deposit total intact at commercial bank", 410),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 210" width="100%" height="200" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="190" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Cash Management: Daily Inflow Control & Banking Protocol</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Zero cash payments from till; 100% daily receipts banked intact without delay</text>'
    )

    for idx, (title, desc, bx) in enumerate(nodes):
        svg += (
            f'<rect x="{bx}" y="55" width="110" height="85" rx="5" fill="#F8FAFC" stroke="{acc_color}" stroke-width="1.5"/>'
            f'<text x="{bx + 55}" y="75" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E293B">{title}</text>'
            f'<foreignObject x="{bx + 5}" y="85" width="100" height="50">'
            f'<div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px; color:#64748B; text-align:center; line-height:1.2;">{desc}</div>'
            f'</foreignObject>'
        )
        if idx < len(nodes) - 1:
            svg += (
                f'<line x1="{bx + 110}" y1="97" x2="{bx + 148}" y2="97" stroke="{acc_color}" stroke-width="2"/>'
                f'<polygon points="{bx + 144},93 {bx + 150},97 {bx + 144},101" fill="{acc_color}"/>'
            )

    svg += (
        f'<rect x="70" y="152" width="400" height="35" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="1"/>'
        f'<text x="270" y="173" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">'
        f'Detective Control: Monthly Bank Reconciliation prepared independently by non-cashier</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "cash_control_flow",
    }


def build_debtor_age_analysis_svg(
    r: random.Random,
    current_amt: int,
    d30_amt: int,
    d60_amt: int,
    d90_amt: int,
    d120_amt: int,
) -> Dict[str, Any]:
    """Renders a debtor age analysis schedule visualizing credit risk brackets."""
    uid = f"age_ana_{r.randint(1000, 9999)}"

    buckets = [
        ("Current (0-30d)", current_amt, "#16A34A", "Normal credit terms"),
        ("30 Days", d30_amt, "#2563EB", "Discount incentive period"),
        ("60 Days", d60_amt, "#D97706", "Reminder notice sent"),
        ("90 Days", d90_amt, "#EA580C", "Credit stopped; interest charged"),
        ("120+ Days", d120_amt, "#DC2626", "Legal handover / Bad debt"),
    ]

    total_debt = sum([b[1] for b in buckets]) or 1

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 230" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Debtors Age Analysis & Credit Risk Schedule</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Total Outstanding Debtors Balance: {rand_fmt(total_debt)}</text>'
    )

    for idx, (label, amt, col, action) in enumerate(buckets):
        by = 52 + idx * 31
        bar_w = max(10, int((amt / total_debt) * 200))
        pct = int(round((amt / total_debt) * 100))

        svg += (
            f'<text x="25" y="{by + 16}" font-size="9" font-weight="bold" fill="#334155">{label}</text>'
            f'<rect x="125" y="{by + 5}" width="200" height="15" rx="3" fill="#F1F5F9"/>'
            f'<rect x="125" y="{by + 5}" width="{bar_w}" height="15" rx="3" fill="{col}"/>'
            f'<text x="335" y="{by + 16}" font-size="9" font-weight="bold" fill="#0F172A">{rand_fmt(amt)} ({pct}%)</text>'
            f'<text x="440" y="{by + 16}" font-size="8" fill="{col}">{action}</text>'
        )

    svg += "</svg>"

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "debtor_age_analysis",
    }

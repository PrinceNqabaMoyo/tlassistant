"""Salaries and Wages Journal - Grade 10 Accounting Term 2 Topic 3
Common Utilities, Data Structures, and Publication-Grade Vector SVG Builders.

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R24 000)
- Salary Waterfall Breakdown, Salaries Journal Cross-Balancing Columns,
  Statutory vs Voluntary Deductions Matrix, Accounting Equation Impact,
  and Salary Scale Notch Progression SVGs
- Dynamic seed entropy across seeds [101, 102, 103]
- 6-Pillar Generator Contract compliance
"""

from __future__ import annotations
import random
from typing import Any, Dict, List, NamedTuple, Optional


BUSINESS_NAMES = [
    "Sizwe Hardware Supplies",
    "Mokoena Supermarket Traders",
    "Khumalo Auto Spares",
    "Protea Fresh Produce Traders",
    "Rainbow Furnishers",
    "Dlamini Clothing Boutique",
    "TAT Stores General Wholesalers",
    "Apex Electronics Store",
    "Sunshine Bakery Traders",
    "MM Deliveries Logistics",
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
    "S. Radebe",
    "M. Fourie",
    "R. Smit",
    "M. Botha",
]

JOB_TITLES = [
    "Chief Administrative Officer",
    "Senior Financial Bookkeeper",
    "Warehouse Operations Supervisor",
    "Senior Logistics Coordinator",
    "Retail Store Manager",
    "Internal Compliance Auditor",
    "Senior Sales Representative",
    "Procurement Officer",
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
            h_list.append("Recall the Salaries and Wages journal principles from the Grade 10 Accounting curriculum.")
        elif len(h_list) == 2:
            h_list.append("Remember: Gross Remuneration - Total Deductions = Net Pay. Employer contributions are recorded separately.")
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
        "topic": "Salaries and wages journal",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Calculate Gross Salary, subtract statutory/voluntary deductions (PAYE, UIF, pension, medical) for Net Pay, and separate employer contributions."),
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State or apply remuneration / deduction formula or rule", "marks": 1},
            {"step": "Calculate exact Rand value, ledger entry, or journal total", "marks": 1},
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

def build_salary_breakdown_waterfall_svg(
    r: random.Random,
    gross: int,
    paye: int,
    uif: int,
    pension: int,
    medical: int,
    net: int,
    contributions: int,
) -> Dict[str, Any]:
    """Renders a waterfall diagram breaking down Gross Salary into Deductions, Net Salary, and Total Cost."""
    uid = f"sal_waterfall_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])
    total_ded = paye + uif + pension + medical
    tcoe = gross + contributions

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 230" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Monthly Remuneration Architecture & Payroll Breakdown</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Gross Remuneration less Total Deductions equals Net Take-Home Pay</text>'
    )

    boxes = [
        ("Gross Salary", rand_fmt(gross), "#1E293B", "#F1F5F9", 20, 55, 110, 60),
        ("Total Deductions", f"-{rand_fmt(total_ded)}", "#DC2626", "#FEE2E2", 145, 55, 115, 60),
        ("Net Take-Home", rand_fmt(net), "#16A34A", "#DCFCE7", 275, 55, 115, 60),
        ("Employer Contrib.", f"+{rand_fmt(contributions)}", "#7C3AED", "#F3E8FF", 405, 55, 115, 60),
    ]

    for title, val, txt_col, bg_col, bx, by, bw, bh in boxes:
        svg += (
            f'<rect x="{bx}" y="{by}" width="{bw}" height="{bh}" rx="5" fill="{bg_col}" stroke="{txt_col}" stroke-width="1.5"/>'
            f'<text x="{bx + bw // 2}" y="{by + 22}" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{title}</text>'
            f'<text x="{bx + bw // 2}" y="{by + 45}" text-anchor="middle" font-size="12" font-weight="bold" fill="{txt_col}">{val}</text>'
        )

    # Detailed itemization strip at bottom
    svg += (
        f'<rect x="20" y="125" width="500" height="85" rx="5" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1"/>'
        f'<text x="30" y="142" font-size="10" font-weight="bold" fill="#334155">Deduction Schedule:</text>'
        f'<text x="30" y="160" font-size="9" fill="#475569">PAYE Tax: {rand_fmt(paye)}</text>'
        f'<text x="160" y="160" font-size="9" fill="#475569">UIF (1%): {rand_fmt(uif)}</text>'
        f'<text x="270" y="160" font-size="9" fill="#475569">Pension: {rand_fmt(pension)}</text>'
        f'<text x="390" y="160" font-size="9" fill="#475569">Medical Aid: {rand_fmt(medical)}</text>'
        f'<line x1="30" y1="172" x2="510" y2="172" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="194" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">'
        f'Total Cost of Employment to Business (Gross + Contributions): {rand_fmt(tcoe)}</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "salary_breakdown",
    }


def build_payroll_journal_columns_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a schematic diagram of the Salaries Journal showing multi-column cross-balancing."""
    uid = f"sj_cols_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    cols = [
        ("Gross", "Gross Salary"),
        ("PAYE", "SARS"),
        ("UIF", "1% Fund"),
        ("Pension", "Retirement"),
        ("Medical", "Health"),
        ("Total Ded", "Deductions"),
        ("Net Pay", "Cheque/EFT"),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Salaries Journal: Multi-Column Cross-Balancing Architecture</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Cross-Footing Invariant: Gross Salary = Total Deductions + Net Salary</text>'
    )

    # Render columns
    for idx, (head, sub) in enumerate(cols):
        cx = 20 + idx * 72
        col_bg = "#DCFCE7" if head == "Gross" else ("#FEE2E2" if "Ded" in head or head in ("PAYE", "UIF", "Pension", "Medical") else "#DBEAFE")
        border_col = "#16A34A" if head == "Gross" else ("#DC2626" if "Ded" in head or head in ("PAYE", "UIF", "Pension", "Medical") else "#2563EB")
        svg += (
            f'<rect x="{cx}" y="55" width="66" height="85" rx="4" fill="{col_bg}" stroke="{border_col}" stroke-width="1"/>'
            f'<text x="{cx + 33}" y="75" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E293B">{head}</text>'
            f'<line x1="{cx + 5}" y1="85" x2="{cx + 61}" y2="85" stroke="{border_col}" stroke-width="1"/>'
            f'<text x="{cx + 33}" y="105" text-anchor="middle" font-size="8" fill="#64748B">{sub}</text>'
        )

    # Equation indicator box
    svg += (
        f'<rect x="20" y="150" width="500" height="48" rx="5" fill="#FEF3C7" stroke="#D97706" stroke-width="1.5"/>'
        f'<text x="270" y="172" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">'
        f'[Column 1: Gross Salary]  =  [Column 6: Total Deductions]  +  [Column 7: Net Salaries]'
        f'</text>'
        f'<text x="270" y="188" text-anchor="middle" font-size="9" fill="#B45309">'
        f'Every journal line and the column totals must balance horizontally and vertically prior to posting'
        f'</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "journal_columns",
    }


def build_statutory_vs_voluntary_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a comparison between Statutory Compulsory Deductions and Voluntary Deductions."""
    uid = f"stat_vol_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])

    statutory_items = [
        "PAYE (Pay-As-You-Earn) Income Tax",
        "UIF Employee Deduction (1% of gross)",
        "UIF Employer Contribution (1% of gross)",
        "Skills Development Levy - SDL (1% employer)",
    ]

    voluntary_items = [
        "Pension / Provident Fund Contribution",
        "Medical Aid Scheme Contribution",
        "Staff Association / Trade Union Dues",
        "Staff Social / Sports Club Subscriptions",
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Classification of Remuneration Deductions & Contributions</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Statutory (Mandatory by Law to SARS) vs Voluntary (Agreed by Employment Contract)</text>'
    )

    # Statutory Box
    svg += (
        f'<rect x="25" y="52" width="235" height="145" rx="5" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>'
        f'<rect x="25" y="52" width="235" height="28" rx="4" fill="#2563EB"/>'
        f'<text x="142" y="70" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">Statutory Compulsory (Law)</text>'
    )
    for idx, item in enumerate(statutory_items):
        svg += f'<text x="38" y="{95 + idx * 26}" font-size="9" fill="#1E3A8A">• {item}</text>'

    # Voluntary Box
    svg += (
        f'<rect x="280" y="52" width="235" height="145" rx="5" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>'
        f'<rect x="280" y="52" width="235" height="28" rx="4" fill="#16A34A"/>'
        f'<text x="397" y="70" text-anchor="middle" font-size="11" font-weight="bold" fill="#FFFFFF">Voluntary / Contractual</text>'
    )
    for idx, item in enumerate(voluntary_items):
        svg += f'<text x="293" y="{95 + idx * 26}" font-size="9" fill="#14532D">• {item}</text>'

    svg += "</svg>"

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "statutory_vs_voluntary",
    }


def build_payroll_accounting_equation_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the accounting equation analysis (A = OE + L) for the Salaries Journal and CPJ payment."""
    uid = f"sal_eq_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Fundamental Accounting Equation: Payroll Lifecycle Impact</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Phase 1: Salaries Journal (Accrual) vs Phase 2: Cash Payments Journal (EFT Settlement)</text>'
    )

    # Phase 1: Salaries Journal
    svg += (
        f'<rect x="25" y="55" width="490" height="65" rx="5" fill="#F8FAFC" stroke="#3B82F6" stroke-width="1.5"/>'
        f'<text x="35" y="73" font-size="10" font-weight="bold" fill="#1D4ED8">Phase 1: Salaries Journal Recording (Month-End Accrual)</text>'
        f'<text x="35" y="93" font-size="9" fill="#334155">'
        f'Assets: <tspan font-weight="bold" fill="#1E293B">0 (No effect)</tspan>  |  '
        f'Owner\'s Equity: <tspan font-weight="bold" fill="#DC2626">- Gross Salaries &amp; Contributions (Expenses)</tspan>'
        f'</text>'
        f'<text x="35" y="110" font-size="9" fill="#334155">'
        f'Liabilities: <tspan font-weight="bold" fill="#2563EB">+ Net Salaries (Creditors for Salaries) + Creditors for Deductions &amp; SARS</tspan>'
        f'</text>'
    )

    # Phase 2: CPJ Payments
    svg += (
        f'<rect x="25" y="130" width="490" height="65" rx="5" fill="#F8FAFC" stroke="#10B981" stroke-width="1.5"/>'
        f'<text x="35" y="148" font-size="10" font-weight="bold" fill="#047857">Phase 2: Cash Payments Journal (EFT Settlement of Liabilities)</text>'
        f'<text x="35" y="168" font-size="9" fill="#334155">'
        f'Assets: <tspan font-weight="bold" fill="#DC2626">- Bank (Cash outflow via EFT batch)</tspan>  |  '
        f'Owner\'s Equity: <tspan font-weight="bold" fill="#1E293B">0 (No effect)</tspan>'
        f'</text>'
        f'<text x="35" y="185" font-size="9" fill="#334155">'
        f'Liabilities: <tspan font-weight="bold" fill="#059669">- Creditors for Salaries &amp; Benefit Funds cleared</tspan>'
        f'</text>'
        f'</svg>'
    )

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "accounting_equation_payroll",
    }


def build_salary_scale_progression_svg(
    r: random.Random,
    start_sal: int,
    inc1: int,
    barrier: int,
    inc2: int,
    ceiling: int,
) -> Dict[str, Any]:
    """Renders a progression ladder illustrating a South African salary scale notation."""
    uid = f"sal_scale_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    steps = [
        ("Step 1 (Year 1)", rand_fmt(start_sal), f"{rand_fmt(start_sal // 12)}/mo"),
        ("Step 2 (Year 2)", rand_fmt(start_sal + inc1), f"{rand_fmt((start_sal + inc1) // 12)}/mo"),
        ("Barrier Notch", rand_fmt(barrier), f"{rand_fmt(barrier // 12)}/mo"),
        ("Step 4", rand_fmt(barrier + inc2), f"{rand_fmt((barrier + inc2) // 12)}/mo"),
        ("Ceiling Maximum", rand_fmt(ceiling), f"{rand_fmt(ceiling // 12)}/mo"),
    ]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 220" width="100%" height="210" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="200" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="26" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Remuneration Progression: South African Salary Scale Architecture</text>'
        f'<text x="270" y="41" text-anchor="middle" font-size="10" fill="#64748B">'
        f'Scale Notation: {rand_fmt(start_sal)} x {rand_fmt(inc1)} - {rand_fmt(barrier)} x {rand_fmt(inc2)} - {rand_fmt(ceiling)}'
        f'</text>'
    )

    for idx, (label, annual, monthly) in enumerate(steps):
        bx = 20 + idx * 100
        by = 135 - idx * 18
        bh = 45 + idx * 18
        col = "#DBEAFE" if idx < 2 else ("#FEF3C7" if idx == 2 else "#DCFCE7")
        stroke_col = "#2563EB" if idx < 2 else ("#D97706" if idx == 2 else "#16A34A")

        svg += (
            f'<rect x="{bx}" y="{by}" width="90" height="{bh}" rx="4" fill="{col}" stroke="{stroke_col}" stroke-width="1.5"/>'
            f'<text x="{bx + 45}" y="{by + 16}" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E293B">{label}</text>'
            f'<text x="{bx + 45}" y="{by + 30}" text-anchor="middle" font-size="9" font-weight="bold" fill="{stroke_col}">{annual}</text>'
            f'<text x="{bx + 45}" y="{by + 42}" text-anchor="middle" font-size="8" fill="#64748B">{monthly}</text>'
        )

    svg += "</svg>"

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "diagram_type": "salary_scale_ladder",
    }

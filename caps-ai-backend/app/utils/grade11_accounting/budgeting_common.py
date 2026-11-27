"""Grade 11 Accounting Term 3 Topic 14: Budgeting — Common Helpers & SVG Builders.

Shared utilities, formatters, and seed-varied vector SVG diagram specs for Grade 11: Budgeting.
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 3/01. Budgeting.md and 01. Cash Budget Variance Analysis.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Banda & Dube Logistics", "J. Banda & S. Dube", "Durban"),
    ("Mokoena & Naidoo Merchants", "T. Mokoena & K. Naidoo", "Johannesburg"),
    ("Van Zyl & Ndlovu Suppliers", "P. Van Zyl & L. Ndlovu", "Cape Town"),
    ("Khumalo & Venter Retailers", "M. Khumalo & A. Venter", "Pretoria"),
    ("Govender & Botha Outlets", "R. Govender & D. Botha", "Gqeberha"),
    ("Pillay & Modise Traders", "C. Pillay & N. Modise", "Bloemfontein"),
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
    """Formats a ratio to one decimal place with South African comma decimal."""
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Distinguish cash inflows/outflows in the Cash Budget from non-cash items like depreciation and bad debts."},
    ]


def md_table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    """Builds a complete Markdown table for worked memorandums."""
    out = ["| " + " | ".join(str(h) for h in headers) + " |"]
    out.append("| " + " | ".join(":---" if i == 0 else "---:" if i == len(headers) - 1 else ":---" for i in range(len(headers))) + " |")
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
        "cash_vs_profit_depreciation_confusion",
        "debtors_collection_lag_calculation_error",
        "cash_budget_bank_balance_carry_forward_misconception",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Budgeting",
        "grade": "11",
        "subject": "Accounting",
        "term": 3,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Extract relevant turnover, collection percentage, or payment schedule parameters", "marks": 1},
            {"step": "Apply correct monthly timing, cash discount deduction, or escalation calculation", "marks": 1},
            {"step": "State final budgeted Rand amount or managerial variance evaluation", "marks": 2},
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

_ACCENTS = ["#1E40AF", "#047857", "#4338CA", "#0F766E", "#7C3AED", "#B45309", "#991B1B"]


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


def build_cash_budget_flow_svg(
    r: random.Random,
    m1_net: int = 15000,
    m2_net: int = -25000,
    m3_net: int = 40000,
    m1_bank: int = 65000,
    m2_bank: int = 40000,
    m3_bank: int = 80000,
    firm_name: str = "Banda & Dube Logistics",
) -> Dict[str, Any]:
    """2D monthly cash flow waterfall/bar chart showing Receipts, Payments, Net Cash Flow, and Bank trajectory."""
    w, h = 660, 320
    uid, acc, head = _open(r, "cbf", w, h, "THREE-MONTH CASH BUDGET TRAJECTORY", firm_name.upper()[:32])

    months = [("Month 1", m1_net, m1_bank), ("Month 2", m2_net, m2_bank), ("Month 3", m3_net, m3_bank)]

    body = '  <g transform="translate(30, 55)">\n'
    # Baseline
    body += '    <line x1="20" y1="180" x2="580" y2="180" stroke="#CBD5E1" stroke-width="2"/>\n'

    x = 40
    for m_label, net_flow, bank_end in months:
        net_col = "#10B981" if net_flow >= 0 else "#EF4444"
        bank_col = "#1D4ED8" if bank_end >= 0 else "#B91C1C"
        bar_h = min(110, int(abs(net_flow) / 800))
        y_net = 180 - bar_h if net_flow >= 0 else 180

        body += f"""    <!-- Column: {m_label} -->
    <rect x="{x}" y="20" width="160" height="230" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect x="{x}" y="20" width="160" height="30" rx="8" fill="#EFF6FF"/>
    <text x="{x + 80}" y="40" text-anchor="middle" font-size="11" font-weight="700" fill="#1E40AF">{m_label.upper()}</text>

    <!-- Net Cash Flow Indicator -->
    <rect x="{x + 35}" y="{y_net}" width="90" height="{max(10, bar_h)}" rx="4" fill="{net_col}"/>
    <text x="{x + 80}" y="{y_net - 8 if net_flow >= 0 else y_net + bar_h + 14}" text-anchor="middle" font-size="11" font-weight="800" fill="{net_col}">
      {rand_fmt(net_flow)}
    </text>
    <text x="{x + 80}" y="195" text-anchor="middle" font-size="9" fill="#64748B">Net Cash Flow</text>

    <!-- Closing Bank Balance Card -->
    <rect x="{x + 10}" y="210" width="140" height="32" rx="6" fill="{bank_col}18" stroke="{bank_col}" stroke-width="1"/>
    <text x="{x + 80}" y="225" text-anchor="middle" font-size="9" font-weight="600" fill="#475569">Closing Bank</text>
    <text x="{x + 80}" y="238" text-anchor="middle" font-size="11" font-weight="800" fill="{bank_col}">{rand_fmt(bank_end)}</text>
"""
        x += 190

    body += f"""    <!-- Explanatory Footer -->
    <text x="300" y="270" text-anchor="middle" font-size="10.5" font-weight="600" fill="{acc}">
      Formula: Closing Bank Balance = Opening Bank Balance + Net Cash Flow (Surplus / Deficit)
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "cash_budget_flow")


def build_debtors_collection_lag_flow_svg(
    r: random.Random,
    m0_pct: int = 20,
    m1_pct: int = 50,
    m2_pct: int = 28,
    bad_debt_pct: int = 2,
    firm_name: str = "Banda & Dube Logistics",
) -> Dict[str, Any]:
    """2D flow diagram showing credit sales spreading across Month 0, Month 1, Month 2, and Bad Debts."""
    w, h = 660, 310
    uid, acc, head = _open(r, "dcl", w, h, "DEBTORS COLLECTION SCHEDULE LAG PROFILE", firm_name.upper()[:32])

    stages = [
        ("MONTH OF SALE (M0)", f"{m0_pct}% collected", "Less prompt cash settlement discount", "#3B82F6"),
        ("1ST MONTH AFTER (M1)", f"{m1_pct}% collected", "Normal 30-day customer settlements", "#10B981"),
        ("2ND MONTH AFTER (M2)", f"{m2_pct}% collected", "Slow-paying 60-day customer collections", "#F59E0B"),
        ("BAD DEBTS (LOSS)", f"{bad_debt_pct}% written off", "Irrecoverable defaults (non-cash)", "#EF4444"),
    ]

    body = '  <g transform="translate(30, 60)">\n'
    body += """    <!-- Master Source Credit Sales Box -->
    <rect x="200" y="0" width="200" height="42" rx="6" fill="#1E293B"/>
    <text x="300" y="25" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">TOTAL CREDIT SALES (100%)</text>
"""

    x = 10
    card_w = 135
    for title, pct_str, subtitle, col in stages:
        body += f"""    <!-- Flow to: {title} -->
    <line x1="300" y1="42" x2="{x + card_w / 2}" y2="90" stroke="#94A3B8" stroke-width="1.5" stroke-dasharray="3"/>
    <rect x="{x}" y="90" width="{card_w}" height="120" rx="8" fill="#FFFFFF" stroke="{col}" stroke-width="2"/>
    <rect x="{x}" y="90" width="{card_w}" height="28" rx="8" fill="{col}"/>
    <text x="{x + card_w / 2}" y="108" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">{title[:16]}</text>

    <text x="{x + card_w / 2}" y="145" text-anchor="middle" font-size="20" font-weight="900" fill="{col}">{pct_str}</text>
    <text x="{x + card_w / 2}" y="175" text-anchor="middle" font-size="8.5" fill="#475569" width="{card_w - 10}">{subtitle}</text>
"""
        x += card_w + 14

    body += f"""    <!-- Bottom Summary Box -->
    <rect x="10" y="225" width="580" height="30" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="300" y="244" text-anchor="middle" font-size="10.5" font-weight="700" fill="{acc}">
      {m0_pct}% + {m1_pct}% + {m2_pct}% Cash Inflow + {bad_debt_pct}% Bad Debt Write-Off = 100% Credit Sales
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "debtors_collection_lag_flow")


def build_budget_variance_radar_svg(
    r: random.Random,
    budgeted: int = 150000,
    actual: int = 135000,
    item_name: str = "Cash Receipts from Debtors",
    firm_name: str = "Banda & Dube Logistics",
) -> Dict[str, Any]:
    """2D comparative bar chart plotting Budgeted vs Actual with colour-coded variance indicators."""
    w, h = 660, 310
    uid, acc, head = _open(r, "bvr", w, h, "BUDGET VARIANCE AUDIT COMPARISON", firm_name.upper()[:32])

    variance = actual - budgeted
    is_favourable = (variance >= 0) if "Receipt" in item_name or "Sales" in item_name else (variance <= 0)
    var_label = "FAVOURABLE (F)" if is_favourable else "UNFAVOURABLE (U)"
    var_col = "#047857" if is_favourable else "#DC2626"

    max_v = max(budgeted, actual, 1000)
    w_bud = int((budgeted / max_v) * 360)
    w_act = int((actual / max_v) * 360)

    body = f"""
  <g transform="translate(50, 60)">
    <!-- Header Item Name -->
    <text x="280" y="20" text-anchor="middle" font-size="13" font-weight="800" fill="#0F172A">{item_name.upper()}</text>

    <!-- Bar 1: Budgeted -->
    <text x="0" y="65" font-size="11" font-weight="700" fill="#3B82F6">BUDGETED:</text>
    <rect x="90" y="50" width="{w_bud}" height="28" rx="4" fill="#3B82F6"/>
    <text x="{90 + w_bud + 12}" y="68" font-size="12" font-weight="800" fill="#1D4ED8">{rand_fmt(budgeted)}</text>

    <!-- Bar 2: Actual -->
    <text x="0" y="115" font-size="11" font-weight="700" fill="#10B981">ACTUAL:</text>
    <rect x="90" y="100" width="{w_act}" height="28" rx="4" fill="#10B981"/>
    <text x="{90 + w_act + 12}" y="118" font-size="12" font-weight="800" fill="#047857">{rand_fmt(actual)}</text>

    <!-- Variance Assessment Box -->
    <rect x="40" y="150" width="480" height="60" rx="8" fill="{var_col}15" stroke="{var_col}" stroke-width="1.5"/>
    <text x="280" y="174" text-anchor="middle" font-size="12" font-weight="700" fill="{var_col}">
      VARIANCE: {rand_fmt(abs(variance))} — {var_label}
    </text>
    <text x="280" y="194" text-anchor="middle" font-size="10.5" fill="#475569">
      {f"Actual collections fell short of budget by {rand_fmt(abs(variance))}." if not is_favourable else f"Operations outperformed budget expectations by {rand_fmt(abs(variance))}."}
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "budget_variance_radar")

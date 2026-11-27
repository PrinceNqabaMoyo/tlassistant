"""Grade 11 Accounting Term 2 Topic 12: Internal Control — Common Helpers & SVG Builders.

Shared utilities, formatters, and seed-varied vector SVG diagram specs for Grade 11: Internal Control.
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Internal Control.md and the COSO framework.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Maharaj & Nkosi Wholesalers", "P. Maharaj & T. Nkosi", "Durban"),
    ("Van der Merwe & Sithole Distributors", "C. Van der Merwe & K. Sithole", "Pretoria"),
    ("Mabaso & Pillay Supermarket", "S. Mabaso & D. Pillay", "Johannesburg"),
    ("Fourie & Baloyi Hardware", "H. Fourie & M. Baloyi", "Polokwane"),
    ("Jacobs & Khanyile Outfitters", "A. Jacobs & N. Khanyile", "Cape Town"),
    ("Du Plessis & Zungu Logistics", "E. Du Plessis & B. Zungu", "Gqeberha"),
]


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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Check separation of duties, authorisation, physical safeguarding, and independent verification controls."},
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
        "segregation_of_duties_violation_misconception",
        "preventive_vs_detective_control_confusion",
        "cash_skimming_and_authorization_misconception",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Internal Control",
        "grade": "11",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify the specific internal control breakdown or vulnerable business process", "marks": 1},
            {"step": "Evaluate the financial risk, fraud vulnerability, or accounting principle violated", "marks": 1},
            {"step": "State the concrete, actionable remedial internal control policy required", "marks": 2},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY
# =====================================================================

_ACCENTS = ["#0F766E", "#1E40AF", "#4338CA", "#047857", "#7C3AED", "#B45309", "#991B1B"]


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


def build_coso_pyramid_svg(
    r: random.Random,
    highlight_layer: int = 1,
    firm_name: str = "Maharaj & Nkosi Wholesalers",
) -> Dict[str, Any]:
    """2D architectural pyramid visual representing the 5 COSO internal control components."""
    w, h = 660, 320
    uid, acc, head = _open(r, "coso", w, h, "COSO INTERNAL CONTROL INTEGRATED FRAMEWORK", firm_name.upper()[:32])

    layers = [
        (5, "MONITORING ACTIVITIES", "Ongoing evaluations, internal audits, management reviews", "#6366F1"),
        (4, "INFORMATION & COMMUNICATION", "Accurate records, timely financial reporting, policy manuals", "#3B82F6"),
        (3, "CONTROL ACTIVITIES", "Segregation of duties, physical safeguards, authorizations, recons", "#10B981"),
        (2, "RISK ASSESSMENT", "Identifying operational, fraud, credit, and inventory vulnerabilities", "#F59E0B"),
        (1, "CONTROL ENVIRONMENT (FOUNDATION)", "Tone at the top, ethical values, governance oversight, integrity", "#047857"),
    ]

    body = '  <g transform="translate(40, 50)">\n'
    y = 10
    total_w = 580
    for idx, name, desc, color in layers:
        is_hl = (idx == highlight_layer)
        stroke_w = 3 if is_hl else 1.5
        stroke_col = "#0F172A" if is_hl else "#CBD5E1"
        bar_fill = color if is_hl else f"{color}33"
        text_fill = "#FFFFFF" if is_hl else "#0F172A"

        body += f"""    <!-- Layer {idx}: {name} -->
    <rect x="10" y="{y}" width="{total_w}" height="42" rx="6" fill="{bar_fill}" stroke="{stroke_col}" stroke-width="{stroke_w}"/>
    <text x="25" y="{y + 20}" font-size="12" font-weight="800" fill="{text_fill}">{idx}. {name}</text>
    <text x="25" y="{y + 35}" font-size="10" font-weight="{ '700' if is_hl else '500' }" fill="{ '#E2E8F0' if is_hl else '#475569' }">{desc}</text>
"""
        y += 50
    body += "  </g>\n</svg>"
    return _spec(head + body, uid, "coso_pyramid")


def build_internal_control_cycle_flow_svg(
    r: random.Random,
    active_stage: int = 2,
    firm_name: str = "Maharaj & Nkosi Wholesalers",
) -> Dict[str, Any]:
    """2D multi-stage flow diagram showing the 5-step control loop."""
    w, h = 660, 310
    uid, acc, head = _open(r, "icc", w, h, "5-STEP INTERNAL CONTROL CYCLE", firm_name.upper()[:32])

    stages = [
        (1, "1. POLICY SETTING", "Standard Procedures & Authorizations", "#3B82F6"),
        (2, "2. SEGREGATION OF DUTIES", "Independent Execution & Custody", "#10B981"),
        (3, "3. PHYSICAL SAFEGUARDS", "Locks, Passwords & Access Cards", "#F59E0B"),
        (4, "4. INDEPENDENT CHECKS", "Stocktakes & Bank Reconciliations", "#8B5CF6"),
        (5, "5. REMEDIATION", "Disciplinary Action & System Updates", "#EF4444"),
    ]

    body = '  <g transform="translate(20, 70)">\n'
    x = 10
    card_w = 110
    for idx, title, subtitle, col in stages:
        is_active = (idx == active_stage)
        fill = col if is_active else "#FFFFFF"
        text_col = "#FFFFFF" if is_active else "#0F172A"
        sub_col = "#E2E8F0" if is_active else "#64748B"
        body += f"""    <!-- Step {idx} -->
    <rect x="{x}" y="20" width="{card_w}" height="140" rx="8" fill="{fill}" stroke="{col}" stroke-width="{ '3' if is_active else '1.5' }"/>
    <rect x="{x}" y="20" width="{card_w}" height="28" rx="8" fill="{col}"/>
    <text x="{x + card_w / 2}" y="38" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">STAGE {idx}</text>
    <text x="{x + 8}" y="68" font-size="10" font-weight="700" fill="{text_col}">{title.split('. ')[1]}</text>
    <text x="{x + 8}" y="105" font-size="8.5" fill="{sub_col}" width="{card_w - 16}">{subtitle}</text>
"""
        if idx < 5:
            body += f"""    <line x1="{x + card_w + 2}" y1="90" x2="{x + card_w + 14}" y2="90" stroke="#94A3B8" stroke-width="2"/>
    <polygon points="{x + card_w + 14},86 {x + card_w + 20},90 {x + card_w + 14},94" fill="#94A3B8"/>
"""
        x += card_w + 14

    body += f"""    <!-- Explanatory Banner -->
    <rect x="10" y="180" width="600" height="40" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="310" y="205" text-anchor="middle" font-size="11" font-weight="700" fill="{acc}">
      Target Step {active_stage}: {stages[active_stage - 1][1]} — Essential to mitigate fraud and financial loss
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "internal_control_cycle_flow")


def build_fraud_vulnerability_matrix_svg(
    r: random.Random,
    cash_risk: str = "High",
    inv_risk: str = "High",
    debtors_risk: str = "Medium",
    assets_risk: str = "Low",
    firm_name: str = "Maharaj & Nkosi Wholesalers",
) -> Dict[str, Any]:
    """2D 4-quadrant risk matrix plotting Vulnerability vs Financial Impact across core business areas."""
    w, h = 660, 320
    uid, acc, head = _open(r, "fvm", w, h, "INTERNAL CONTROL FRAUD VULNERABILITY MATRIX", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(50, 55)">
    <!-- Quadrant 1: Low Impact, Low Likelihood -->
    <rect x="0" y="110" width="260" height="110" fill="#DCFCE7" stroke="#86EFAC"/>
    <text x="15" y="130" font-size="11" font-weight="700" fill="#15803D">LOW RISK ZONE</text>
    <text x="15" y="150" font-size="10" fill="#166534">• Fixed Assets: Tagged, low mobility ({assets_risk} Risk)</text>
    <text x="15" y="168" font-size="10" fill="#166534">• Consumable stationery stores</text>

    <!-- Quadrant 2: High Likelihood, Low Impact -->
    <rect x="0" y="0" width="260" height="110" fill="#FEF3C7" stroke="#FDE047"/>
    <text x="15" y="20" font-size="11" font-weight="700" fill="#B45309">OPERATIONAL LEAKAGE</text>
    <text x="15" y="40" font-size="10" fill="#92400E">• Minor petty cash slippage</text>
    <text x="15" y="58" font-size="10" fill="#92400E">• Small damaged goods returns</text>

    <!-- Quadrant 3: Low Likelihood, High Impact -->
    <rect x="270" y="110" width="280" height="110" fill="#FED7AA" stroke="#FDBA74"/>
    <text x="285" y="130" font-size="11" font-weight="700" fill="#C2410C">SUBSTANTIAL EXPOSURE</text>
    <text x="285" y="150" font-size="10" fill="#9A3412">• Trade Debtors: Unvetted credit ({debtors_risk} Risk)</text>
    <text x="285" y="168" font-size="10" fill="#9A3412">• Major default / bad debt write-offs</text>

    <!-- Quadrant 4: High Likelihood, High Impact -->
    <rect x="270" y="0" width="280" height="110" fill="#FEE2E2" stroke="#FCA5A5"/>
    <text x="285" y="20" font-size="11" font-weight="700" fill="#B91C1C">CRITICAL DANGER ZONE</text>
    <text x="285" y="40" font-size="10" font-weight="700" fill="#7F1D1D">• Cash & Bank: Skimming / Teeming & Lading ({cash_risk})</text>
    <text x="285" y="58" font-size="10" font-weight="700" fill="#7F1D1D">• Inventory: Shrinkage & Hijacked Stock ({inv_risk})</text>

    <!-- Axes Labels -->
    <text x="275" y="235" text-anchor="middle" font-size="11" font-weight="700" fill="#475569">FINANCIAL IMPACT (POTENTIAL RAND LOSS) ---></text>
    <text x="-110" y="-12" text-anchor="middle" transform="rotate(-90)" font-size="11" font-weight="700" fill="#475569">PROBABILITY / EASE OF THEFT ---></text>
  </g>
</svg>"""
    return _spec(head + body, uid, "fraud_vulnerability_matrix")

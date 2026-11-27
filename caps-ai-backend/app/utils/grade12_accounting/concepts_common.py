"""Grade 12 Accounting Term 1 Topic 1: Basic concepts of accounting — Common Helpers & SVG Builders.

Shared utilities, formatters, and seed-varied vector SVG diagram specs for Grade 12: Basic concepts of accounting.
Grounded in curriculum_docs_auto/Accounting_Gr12/Term 1/01. Basic concepts of accounting.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

COMPANY_NAMES: List[Tuple[str, str, str]] = [
    ("Apex Holdings Ltd", "T. Dlamini (CEO)", "Johannesburg"),
    ("Bokamoso Retail Ltd", "N. Mokoena (CFO)", "Pretoria"),
    ("Capesun Logistics Ltd", "R. Van der Merwe (Director)", "Cape Town"),
    ("Durban Gateway Ports Ltd", "K. Naidoo (Audit Chair)", "Durban"),
    ("Eskom Stakeholder Services", "M. Khumalo (Governance Officer)", "Bloemfontein"),
    ("Fundile Enterprise Ltd", "S. Botha (Managing Director)", "Gqeberha"),
    ("Goldcrest Mining Ltd", "P. Ndlovu (Chief Accountant)", "Polokwane"),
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


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from a sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, Any]]:
    """Standard deterministic 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Apply IFRS/GAAP concepts, DEAD CLIC debit/credit rules, and subsidiary ledger posting conventions."},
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
        "accounting_equation_sign_confusion",
        "accrued_vs_prepaid_expense_misclassification",
        "gaap_prudence_vs_matching_principle_confusion",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Basic concepts of accounting",
        "grade": "12",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify the underlying accounting concept, GAAP principle, or King IV governance standard", "marks": 1},
            {"step": "Analyze debit/credit mechanics or calculate accounting equation values", "marks": 1},
            {"step": "State the correct classification, financial statement effect, or ethical evaluation", "marks": 2},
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

_ACCENTS = ["#1E3A8A", "#065F46", "#581C87", "#9A3412", "#991B1B", "#155E75", "#374151"]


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


def build_accounting_equation_scales_svg(
    r: random.Random,
    firm_name: str = "Apex Holdings Ltd",
    assets: int = 850000,
    equity: int = 550000,
    liabilities: int = 300000,
) -> Dict[str, Any]:
    """2D balance scale diagram showing the Fundamental Accounting Equation: Assets = Equity + Liabilities."""
    w, h = 660, 310
    uid, acc, head = _open(r, "aes", w, h, "THE FUNDAMENTAL ACCOUNTING EQUATION BALANCE", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(30, 55)">
    <!-- Base Fulcrum Structure -->
    <polygon points="300,190 280,240 320,240" fill="#475569"/>
    <rect x="230" y="240" width="140" height="12" rx="4" fill="#334155"/>
    <circle cx="300" cy="190" r="8" fill="#1E293B"/>

    <!-- Balance Beam -->
    <rect x="40" y="186" width="520" height="8" rx="4" fill="#0284C7"/>

    <!-- Left Pan: ASSETS (A) -->
    <line x1="120" y1="190" x2="80" y2="120" stroke="#94A3B8" stroke-width="2"/>
    <line x1="120" y1="190" x2="160" y2="120" stroke="#94A3B8" stroke-width="2"/>
    <rect x="50" y="50" width="140" height="70" rx="8" fill="#FFFFFF" stroke="#0284C7" stroke-width="2"/>
    <rect x="50" y="50" width="140" height="24" rx="8" fill="#0284C7"/>
    <text x="120" y="66" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">ASSETS (A)</text>
    <text x="120" y="98" text-anchor="middle" font-size="16" font-weight="900" fill="#0369A1">{rand_fmt(assets)}</text>
    <text x="120" y="112" text-anchor="middle" font-size="8.5" fill="#64748B">Debit increases (+)</text>

    <!-- Equals Sign at Fulcrum -->
    <rect x="280" y="130" width="40" height="40" rx="20" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="300" y="156" text-anchor="middle" font-size="20" font-weight="900" fill="#0F172A">=</text>

    <!-- Right Pan: EQUITY + LIABILITIES (O + L) -->
    <line x1="480" y1="190" x2="410" y2="120" stroke="#94A3B8" stroke-width="2"/>
    <line x1="480" y1="190" x2="550" y2="120" stroke="#94A3B8" stroke-width="2"/>

    <!-- Box: Equity -->
    <rect x="360" y="50" width="115" height="70" rx="8" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <rect x="360" y="50" width="115" height="24" rx="8" fill="#059669"/>
    <text x="417" y="66" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">EQUITY (O)</text>
    <text x="417" y="98" text-anchor="middle" font-size="14" font-weight="900" fill="#065F46">{rand_fmt(equity)}</text>
    <text x="417" y="112" text-anchor="middle" font-size="8" fill="#64748B">Credit inc (+)</text>

    <!-- Plus sign -->
    <text x="487" y="92" text-anchor="middle" font-size="18" font-weight="900" fill="#475569">+</text>

    <!-- Box: Liabilities -->
    <rect x="500" y="50" width="115" height="70" rx="8" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="500" y="50" width="115" height="24" rx="8" fill="#D97706"/>
    <text x="557" y="66" text-anchor="middle" font-size="9.5" font-weight="800" fill="#FFFFFF">LIABILITIES (L)</text>
    <text x="557" y="98" text-anchor="middle" font-size="14" font-weight="900" fill="#B45309">{rand_fmt(liabilities)}</text>
    <text x="557" y="112" text-anchor="middle" font-size="8" fill="#64748B">Credit inc (+)</text>

    <!-- Footer Equation Rule -->
    <text x="300" y="270" text-anchor="middle" font-size="11" font-weight="700" fill="{acc}">
      Mathematical Invariant: {rand_fmt(assets)} Assets = {rand_fmt(equity)} Equity + {rand_fmt(liabilities)} Liabilities
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "accounting_equation_scales")


def build_debit_credit_matrix_svg(
    r: random.Random,
    firm_name: str = "Bokamoso Retail Ltd",
) -> Dict[str, Any]:
    """2D matrix table displaying the universal rules of Debit and Credit across all 5 account classes."""
    w, h = 660, 310
    uid, acc, head = _open(r, "dcm", w, h, "RULES OF DEBIT & CREDIT LEDGER MATRIX", firm_name.upper()[:32])

    rows = [
        ("ASSETS (Non-Current & Current)", "+ (INCREASES)", "− (DECREASES)", "Debit Balance", "#0284C7"),
        ("EXPENSES (Cost of Sales, Overheads)", "+ (INCREASES / Decreases Equity)", "− (DECREASES)", "Debit Balance", "#DC2626"),
        ("LIABILITIES (Loans, Creditors)", "− (DECREASES)", "+ (INCREASES)", "Credit Balance", "#D97706"),
        ("OWNER'S EQUITY / CAPITAL", "− (DECREASES)", "+ (INCREASES)", "Credit Balance", "#059669"),
        ("INCOME (Sales, Rent Income)", "− (DECREASES)", "+ (INCREASES / Increases Equity)", "Credit Balance", "#7C3AED"),
    ]

    body = '  <g transform="translate(25, 55)">\n'
    body += """    <!-- Header Bar -->
    <rect x="0" y="0" width="610" height="28" rx="6" fill="#1E293B"/>
    <text x="15" y="18" font-size="10.5" font-weight="800" fill="#FFFFFF">ACCOUNT CATEGORY</text>
    <text x="270" y="18" font-size="10.5" font-weight="800" fill="#60A5FA" text-anchor="middle">DEBIT (DR) SIDE</text>
    <text x="420" y="18" font-size="10.5" font-weight="800" fill="#34D399" text-anchor="middle">CREDIT (CR) SIDE</text>
    <text x="545" y="18" font-size="10.5" font-weight="800" fill="#FCD34D" text-anchor="middle">NORMAL BALANCE</text>
"""
    y = 35
    for cat, dr, cr, bal, col in rows:
        body += f"""    <!-- Row: {cat[:20]} -->
    <rect x="0" y="{y}" width="610" height="38" rx="4" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="0" y="{y}" width="6" height="38" fill="{col}"/>
    <text x="15" y="{y + 24}" font-size="10.5" font-weight="700" fill="#1E293B">{cat}</text>
    <text x="270" y="{y + 24}" font-size="10" font-weight="700" fill="#1D4ED8" text-anchor="middle">{dr}</text>
    <text x="420" y="{y + 24}" font-size="10" font-weight="700" fill="#047857" text-anchor="middle">{cr}</text>
    <text x="545" y="{y + 24}" font-size="10" font-weight="800" fill="#92400E" text-anchor="middle">{bal}</text>
"""
        y += 44

    body += f"""    <!-- Footer Note -->
    <text x="305" y="270" text-anchor="middle" font-size="10" font-weight="600" fill="{acc}">
      Golden Rule: Total Value of Debits MUST Always Equal Total Value of Credits in the General Ledger.
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "debit_credit_matrix")


def build_gaap_governance_pyramid_svg(
    r: random.Random,
    firm_name: str = "Capesun Logistics Ltd",
) -> Dict[str, Any]:
    """2D pyramid and pillars diagram showing GAAP / IFRS underlying principles and King IV Governance foundations."""
    w, h = 660, 310
    uid, acc, head = _open(r, "ggp", w, h, "GAAP PRINCIPLES & KING IV GOVERNANCE PILLARS", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(30, 55)">
    <!-- Apex: King IV Governance Principles -->
    <polygon points="300,10 180,90 420,90" fill="#1E293B"/>
    <text x="300" y="50" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">KING IV CORPORATE GOVERNANCE</text>
    <text x="300" y="68" text-anchor="middle" font-size="9" fill="#93C5FD">Transparency • Accountability • Integrity • Fairness</text>

    <!-- Middle Tier: Qualitative Characteristics of Financial Reporting -->
    <polygon points="180,95 420,95 480,160 120,160" fill="#0284C7"/>
    <text x="300" y="125" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">IFRS & GAAP QUALITATIVE CRITERIA</text>
    <text x="300" y="142" text-anchor="middle" font-size="9" fill="#E0F2FE">Relevance • Faithful Representation • Comparability • Verifiability</text>

    <!-- Base Foundation: Fundamental Accounting Concepts -->
    <polygon points="120,165 480,165 540,240 60,240" fill="#065F46"/>
    <text x="300" y="195" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">UNDERLYING GAAP ACCOUNTING PRINCIPLES</text>
    <text x="300" y="215" text-anchor="middle" font-size="9.5" fill="#A7F3D0">
      Historical Cost • Prudence • Matching • Going Concern • Materiality • Business Entity • Consistency
    </text>

    <!-- Explanatory Footnote -->
    <text x="300" y="270" text-anchor="middle" font-size="10.5" font-weight="700" fill="{acc}">
      Accounting statements reflect faithful adherence from ethical governance down to basic double-entry rules.
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "gaap_governance_pyramid")

"""Grade 11 Accounting: The Accounting Equation — Common Helpers & SVG Diagram Builders.

Shared utilities, Rand formatters, tabular equation analysis generators, and
seed-varied vector SVG diagram specs for Grade 11 Term 1 Topic 7: The Accounting Equation ($A = O + L$).
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. The accounting equation.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mokoena & Dlamini Traders", "S. Mokoena & L. Dlamini", "Johannesburg"),
    ("Naidoo & Botha Wholesalers", "R. Naidoo & P. Botha", "Durban"),
    ("Khumalo & Van Wyk Suppliers", "B. Khumalo & J. Van Wyk", "Cape Town"),
    ("Ndlovu & Pillay Outfitters", "L. Ndlovu & M. Pillay", "Gqeberha"),
    ("Sithole & Meyer Merchants", "B. Sithole & H. Meyer", "Pretoria"),
    ("Cele & Venter Distributors", "Z. Cele & G. Venter", "Bloemfontein"),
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."},
    ]


def md_table(headers: Sequence[str], rows: Sequence[Sequence[Any]]) -> str:
    """Builds a complete Markdown table for worked memorandums."""
    out = ["| " + " | ".join(str(h) for h in headers) + " |"]
    out.append("| " + " | ".join(":---" if i == 0 else "---:" for i in range(len(headers))) + " |")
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


def money_options(r: random.Random, correct: int, wrongs: Sequence[int]) -> Tuple[List[str], int]:
    """Rand-formatted numeric MCQ options with seeded answer position."""
    fixed: List[int] = []
    for w in wrongs:
        if w != correct and w not in fixed:
            fixed.append(w)
    bump = 1
    while len(fixed) < 3:
        cand = correct + bump * 1000
        if cand != correct and cand not in fixed:
            fixed.append(cand)
        bump += 1
    return shuffle_options(r, rand_fmt(correct), [rand_fmt(w) for w in fixed])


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
        "accounting_equation_equilibrium_misconception",
        "debit_credit_rule_reversal",
        "assets_vs_equity_classification_confusion",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "The accounting equation",
        "grade": "11",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify accounts debited and credited with source document", "marks": 1},
            {"step": "Classify accounts under Assets, Owner's Equity, or Liabilities", "marks": 1},
            {"step": "Calculate exact monetary impact (+ / - / 0) preserving A = O + L equilibrium", "marks": 2},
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

_ACCENTS = ["#1E40AF", "#047857", "#4338CA", "#0F766E", "#7C3AED", "#B45309", "#BE123C"]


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
    assets_val: int = 500000,
    equity_val: int = 350000,
    liab_val: int = 150000,
    firm_name: str = "Mokoena & Dlamini Traders",
) -> Dict[str, Any]:
    """Balance scale comparing Assets on left vs Owner's Equity + Liabilities on right."""
    w, h = 660, 360
    uid, acc, head = _open(r, "aes", w, h, "ACCOUNTING EQUATION EQUILIBRIUM SCALES", firm_name.upper()[:32])

    body = f"""
  <!-- Central Fulcrum & Base -->
  <polygon points="330,140 310,290 350,290" fill="#64748B"/>
  <rect x="250" y="290" width="160" height="20" rx="4" fill="#334155"/>
  <circle cx="330" cy="140" r="10" fill="{acc}"/>

  <!-- Beam (Horizontal Balance) -->
  <line x1="120" y1="140" x2="540" y2="140" stroke="#0F172A" stroke-width="6"/>

  <!-- Left Scale: ASSETS -->
  <line x1="120" y1="140" x2="80" y2="210" stroke="#94A3B8" stroke-width="2"/>
  <line x1="120" y1="140" x2="160" y2="210" stroke="#94A3B8" stroke-width="2"/>
  <path d="M 60,210 Q 120,240 180,210 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>
  <g transform="translate(70, 70)">
    <rect width="100" height="60" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="50" y="24" text-anchor="middle" font-size="12" font-weight="700" fill="#1D4ED8">ASSETS (A)</text>
    <text x="50" y="46" text-anchor="middle" font-size="13" font-weight="800" fill="#0F172A">{rand_fmt(assets_val)}</text>
  </g>

  <!-- Right Scale: EQUITY + LIABILITIES -->
  <line x1="540" y1="140" x2="500" y2="210" stroke="#94A3B8" stroke-width="2"/>
  <line x1="540" y1="140" x2="580" y2="210" stroke="#94A3B8" stroke-width="2"/>
  <path d="M 480,210 Q 540,240 600,210 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>
  <g transform="translate(435, 60)">
    <rect width="100" height="42" rx="4" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
    <text x="50" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#047857">EQUITY (O)</text>
    <text x="50" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(equity_val)}</text>
  </g>
  <g transform="translate(545, 60)">
    <rect width="100" height="42" rx="4" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5"/>
    <text x="50" y="18" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">LIABILITIES (L)</text>
    <text x="50" y="34" text-anchor="middle" font-size="11" font-weight="700" fill="#0F172A">{rand_fmt(liab_val)}</text>
  </g>

  <!-- Bottom Equilibrium Banner -->
  <rect x="140" y="320" width="380" height="30" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="330" y="340" text-anchor="middle" font-size="12" font-weight="700" fill="{acc}">
    A ({rand_fmt(assets_val)}) = O ({rand_fmt(equity_val)}) + L ({rand_fmt(liab_val)})
  </text>
</svg>"""
    return _spec(head + body, uid, "accounting_equation_scales")


def build_tabular_equation_analysis_grid_svg(
    r: random.Random,
    txn_desc: str = "Cash sales of goods",
    src_doc: str = "CRT / Invoice",
    journal: str = "CRJ",
    dr_acct: str = "Bank",
    cr_acct: str = "Sales",
    a_eff: str = "+R15 000",
    o_eff: str = "+R15 000",
    l_eff: str = "0",
) -> Dict[str, Any]:
    """Authentic South African curriculum 8-column tabular analysis grid."""
    w, h = 660, 240
    uid, acc, head = _open(r, "tag", w, h, "TABULAR ACCOUNTING EQUATION ANALYSIS", f"JOURNAL: {journal}")

    headers = [
        ("Source Doc", 100),
        ("Journal", 60),
        ("Account Debited", 120),
        ("Account Credited", 120),
        ("Assets (A)", 80),
        ("Equity (O)", 80),
        ("Liabilities (L)", 80),
    ]

    body = f"""
  <!-- Transaction prompt header -->
  <rect x="20" y="52" width="620" height="30" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>
  <text x="30" y="72" font-size="12" font-weight="600" fill="#1E293B">Transaction: {txn_desc[:65]}</text>

  <!-- Table Header Row -->
  <g transform="translate(20, 94)">
    <rect width="620" height="34" fill="{acc}"/>
    <text x="50" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Source Doc</text>
    <text x="130" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Journal</text>
    <text x="220" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Account Debited</text>
    <text x="340" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Account Credited</text>
    <text x="440" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Assets</text>
    <text x="515" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Equity</text>
    <text x="585" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#FFFFFF">Liab</text>
  </g>

  <!-- Table Data Row -->
  <g transform="translate(20, 130)">
    <rect width="620" height="44" fill="#FFFFFF" stroke="#CBD5E1"/>
    <text x="50" y="27" text-anchor="middle" font-size="11" fill="#334155">{src_doc}</text>
    <text x="130" y="27" text-anchor="middle" font-size="11" font-weight="700" fill="#1E40AF">{journal}</text>
    <text x="220" y="27" text-anchor="middle" font-size="11" fill="#0F172A">{dr_acct}</text>
    <text x="340" y="27" text-anchor="middle" font-size="11" fill="#0F172A">{cr_acct}</text>
    <text x="440" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="{"#047857" if "+" in a_eff else "#DC2626" if "-" in a_eff else "#64748B"}">{a_eff}</text>
    <text x="515" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="{"#047857" if "+" in o_eff else "#DC2626" if "-" in o_eff else "#64748B"}">{o_eff}</text>
    <text x="585" y="27" text-anchor="middle" font-size="12" font-weight="700" fill="{"#047857" if "+" in l_eff else "#DC2626" if "-" in l_eff else "#64748B"}">{l_eff}</text>
  </g>

  <!-- Equilibrium Validation Footer -->
  <g transform="translate(20, 185)">
    <rect width="620" height="34" rx="4" fill="#EFF6FF" stroke="#93C5FD"/>
    <text x="310" y="22" text-anchor="middle" font-size="11" font-weight="700" fill="#1D4ED8">
      Dual Equilibrium Check: Effect on Assets ({a_eff}) = Effect on Equity ({o_eff}) + Effect on Liabilities ({l_eff})
    </text>
  </g>
</svg>"""
    return _spec(head + body, uid, "tabular_equation_analysis_grid")


def build_equity_expansion_cycle_svg(
    r: random.Random,
    capital_amt: int = 250000,
    profit_amt: int = 90000,
    drawings_amt: int = 40000,
) -> Dict[str, Any]:
    """Flowchart displaying how Capital, Profit (Income - Expenses), and Drawings drive Equity."""
    w, h = 660, 260
    uid, acc, head = _open(r, "eec", w, h, "OWNER'S EQUITY DETERMINATION CYCLE", "O = CAPITAL + PROFIT - DRAWINGS")

    net_eq = capital_amt + profit_amt - drawings_amt
    body = f"""
  <!-- Capital Box -->
  <g transform="translate(30, 70)">
    <rect width="120" height="70" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <text x="60" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#1D4ED8">+ CAPITAL</text>
    <text x="60" y="44" text-anchor="middle" font-size="10" fill="#64748B">Contributions</text>
    <text x="60" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(capital_amt)}</text>
  </g>
  <text x="175" y="112" font-size="20" font-weight="800" fill="#3B82F6">+</text>

  <!-- Net Profit Box -->
  <g transform="translate(200, 60)">
    <rect width="140" height="90" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <text x="70" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">+ NET PROFIT</text>
    <text x="70" y="44" text-anchor="middle" font-size="10" fill="#065F46">Income (+) - Exp (-)</text>
    <line x1="15" y1="52" x2="125" y2="52" stroke="#A7F3D0"/>
    <text x="70" y="74" text-anchor="middle" font-size="13" font-weight="800" fill="#047857">{rand_fmt(profit_amt)}</text>
  </g>
  <text x="365" y="112" font-size="20" font-weight="800" fill="#DC2626">-</text>

  <!-- Drawings Box -->
  <g transform="translate(390, 70)">
    <rect width="120" height="70" rx="6" fill="#FEF2F2" stroke="#EF4444" stroke-width="2"/>
    <text x="60" y="24" text-anchor="middle" font-size="11" font-weight="700" fill="#B91C1C">- DRAWINGS</text>
    <text x="60" y="44" text-anchor="middle" font-size="10" fill="#64748B">Personal Use</text>
    <text x="60" y="60" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">{rand_fmt(drawings_amt)}</text>
  </g>
  <text x="530" y="112" font-size="20" font-weight="800" fill="#0F172A">=</text>

  <!-- Final Equity Box -->
  <g transform="translate(545, 65)">
    <rect width="90" height="80" rx="6" fill="{acc}"/>
    <text x="45" y="26" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">EQUITY</text>
    <text x="45" y="42" text-anchor="middle" font-size="9" fill="#E2E8F0">Closing Net Worth</text>
    <text x="45" y="64" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">{rand_fmt(net_eq)}</text>
  </g>

  <!-- Summary Banner -->
  <rect x="30" y="180" width="605" height="50" rx="6" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="332" y="202" text-anchor="middle" font-size="12" font-weight="700" fill="#0F172A">
    Closing Equity = Opening Capital ({rand_fmt(capital_amt)}) + Net Profit ({rand_fmt(profit_amt)}) - Drawings ({rand_fmt(drawings_amt)})
  </text>
  <text x="332" y="220" text-anchor="middle" font-size="11" fill="#475569">
    Total Net Equity generated = {rand_fmt(net_eq)}
  </text>
</svg>"""
    return _spec(head + body, uid, "equity_expansion_cycle")


def build_financial_elements_classification_wheel_svg(
    r: random.Random,
    highlight_elem: str = "Assets",
) -> Dict[str, Any]:
    """Visual classification map separating Non-Current/Current Assets, Equity, and Liabilities."""
    w, h = 660, 260
    uid, acc, head = _open(r, "few", w, h, "CLASSIFICATION OF FINANCIAL ELEMENTS", "ASSETS = EQUITY + LIABILITIES")

    body = f"""
  <!-- Non-Current Assets -->
  <g transform="translate(20, 60)">
    <rect width="140" height="170" rx="6" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.5"/>
    <rect width="140" height="30" rx="6" fill="#EFF6FF"/>
    <text x="70" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#1D4ED8">NON-CURRENT ASSETS</text>
    <text x="14" y="55" font-size="10" fill="#334155">&#8226; Land and buildings</text>
    <text x="14" y="75" font-size="10" fill="#334155">&#8226; Vehicles</text>
    <text x="14" y="95" font-size="10" fill="#334155">&#8226; Equipment</text>
    <text x="14" y="115" font-size="10" fill="#334155">&#8226; Fixed deposits (>12m)</text>
    <rect x="10" y="135" width="120" height="24" rx="4" fill="#DBEAFE"/>
    <text x="70" y="151" text-anchor="middle" font-size="10" font-weight="700" fill="#1E40AF">Increase: DEBIT (+)</text>
  </g>

  <!-- Current Assets -->
  <g transform="translate(180, 60)">
    <rect width="140" height="170" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="140" height="30" rx="6" fill="#F0F9FF"/>
    <text x="70" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#0369A1">CURRENT ASSETS</text>
    <text x="14" y="55" font-size="10" fill="#334155">&#8226; Trading stock</text>
    <text x="14" y="75" font-size="10" fill="#334155">&#8226; Debtors control</text>
    <text x="14" y="95" font-size="10" fill="#334155">&#8226; Bank (favourable)</text>
    <text x="14" y="115" font-size="10" fill="#334155">&#8226; Petty cash &amp; float</text>
    <rect x="10" y="135" width="120" height="24" rx="4" fill="#E0F2FE"/>
    <text x="70" y="151" text-anchor="middle" font-size="10" font-weight="700" fill="#0284C7">Increase: DEBIT (+)</text>
  </g>

  <!-- Owner's Equity -->
  <g transform="translate(340, 60)">
    <rect width="140" height="170" rx="6" fill="#FFFFFF" stroke="#10B981" stroke-width="1.5"/>
    <rect width="140" height="30" rx="6" fill="#ECFDF5"/>
    <text x="70" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#047857">OWNER'S EQUITY</text>
    <text x="14" y="55" font-size="10" fill="#334155">&#8226; Capital (+ Cr)</text>
    <text x="14" y="75" font-size="10" fill="#334155">&#8226; Income (+ Cr)</text>
    <text x="14" y="95" font-size="10" fill="#DC2626">&#8226; Expenses (- Dr)</text>
    <text x="14" y="115" font-size="10" fill="#DC2626">&#8226; Drawings (- Dr)</text>
    <rect x="10" y="135" width="120" height="24" rx="4" fill="#D1FAE5"/>
    <text x="70" y="151" text-anchor="middle" font-size="10" font-weight="700" fill="#047857">Net Worth = A - L</text>
  </g>

  <!-- Liabilities (Non-Current & Current) -->
  <g transform="translate(500, 60)">
    <rect width="140" height="170" rx="6" fill="#FFFFFF" stroke="#EF4444" stroke-width="1.5"/>
    <rect width="140" height="30" rx="6" fill="#FEF2F2"/>
    <text x="70" y="20" text-anchor="middle" font-size="11" font-weight="700" fill="#B91C1C">LIABILITIES</text>
    <text x="14" y="55" font-size="10" fill="#334155">&#8226; Mortgage Loan (>12m)</text>
    <text x="14" y="75" font-size="10" fill="#334155">&#8226; Creditors control</text>
    <text x="14" y="95" font-size="10" fill="#334155">&#8226; Bank overdraft (&lt;12m)</text>
    <text x="14" y="115" font-size="10" fill="#334155">&#8226; SARS (VAT payable)</text>
    <rect x="10" y="135" width="120" height="24" rx="4" fill="#FEE2E2"/>
    <text x="70" y="151" text-anchor="middle" font-size="10" font-weight="700" fill="#B91C1C">Increase: CREDIT (+)</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "financial_elements_classification_wheel")

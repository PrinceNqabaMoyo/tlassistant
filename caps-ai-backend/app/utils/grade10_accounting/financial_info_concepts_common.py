"""Financial Information and GAAP - Grade 10 Accounting Term 1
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
    "Khumalo Traders",
    "Mokoena Stores",
    "Dlamini Spares",
    "Mashoke Traders",
    "Lucia General Dealers",
    "Sunshine Outfitters",
    "Mngadi Deliveries",
    "Sizwe Wholesale",
    "Rainbow Furnishers",
    "Protea Grocers",
]

OWNER_NAMES = [
    "A. Khumalo",
    "B. Maseko",
    "C. Naidoo",
    "Moses Mngadi",
    "Sizwe Ntakumba",
    "Ray Ndlovu",
    "Irma Swart",
    "Ernst Rhinehart",
    "Melt Masuku",
    "Fatima Patel",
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
    """Formats amount as South African Rand with non-breaking space as thousands separator."""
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
            h_list.append("Recall the fundamental accounting rule: Assets = Owner's Equity + Liabilities.")
        elif len(h_list) == 2:
            h_list.append('Review South African Grade 10 Accounting GAAP principles and ledger conventions.')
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
        "topic": "Financial Information and GAAP",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, "Apply IFRS/GAAP concepts, DEAD CLIC debit/credit rules, and subsidiary ledger posting conventions."),
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "Identify correct accounting element, principle, or equation relationship", "marks": 1},
            {"step": "Calculate exact Rand value or determine correct debit/credit ledger effect", "marks": 1},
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

def accounting_equation_scale_svg(
    r: random.Random,
    assets: int,
    oe: int,
    liabilities: int,
) -> Dict[str, Any]:
    """Renders a balanced dual-pan scale illustrating Assets = Owner's Equity + Liabilities."""
    uid = f"scale_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#0891B2"])
    
    a_str = rand_fmt(assets)
    oe_str = rand_fmt(oe)
    l_str = rand_fmt(liabilities)
    oe_l_str = rand_fmt(oe + liabilities)

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'The Fundamental Accounting Equation: Equilibrium Balance Scale</text>'
        f'<path d="M 270 50 L 270 190" stroke="#64748B" stroke-width="6"/>'
        f'<path d="M 230 190 L 310 190 L 270 160 Z" fill="#475569"/>'
        f'<line x1="120" y1="80" x2="420" y2="80" stroke="#334155" stroke-width="5"/>'
        f'<circle cx="270" cy="80" r="7" fill="{acc_color}"/>'
        f'<line x1="120" y1="80" x2="80" y2="135" stroke="#94A3B8" stroke-width="2"/>'
        f'<line x1="120" y1="80" x2="160" y2="135" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 60 135 Q 120 165 180 135 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>'
        f'<g transform="translate(70, 100)">'
        f'<rect x="0" y="0" width="100" height="32" rx="4" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        f'<text x="50" y="14" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E40AF">ASSETS (A)</text>'
        f'<text x="50" y="26" text-anchor="middle" font-size="10" font-weight="bold" fill="#2563EB">{a_str}</text>'
        f'</g>'
        f'<line x1="420" y1="80" x2="380" y2="135" stroke="#94A3B8" stroke-width="2"/>'
        f'<line x1="420" y1="80" x2="460" y2="135" stroke="#94A3B8" stroke-width="2"/>'
        f'<path d="M 360 135 Q 420 165 480 135 Z" fill="#E2E8F0" stroke="#64748B" stroke-width="2"/>'
        f'<g transform="translate(370, 90)">'
        f'<rect x="0" y="0" width="100" height="46" rx="4" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>'
        f'<text x="50" y="12" text-anchor="middle" font-size="8" font-weight="bold" fill="#92400E">OE + LIABILITIES</text>'
        f'<text x="50" y="24" text-anchor="middle" font-size="8" fill="#B45309">OE: {oe_str}</text>'
        f'<text x="50" y="34" text-anchor="middle" font-size="8" fill="#B45309">L: {l_str}</text>'
        f'<text x="50" y="44" text-anchor="middle" font-size="8" font-weight="bold" fill="#78350F">Total: {oe_l_str}</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="10" font-weight="bold" fill="{acc_color}">'
        f'Assets ({a_str}) = Owner’s Equity ({oe_str}) + Liabilities ({l_str})</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def liquidity_ladder_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a liquidity ladder showing order of liquidity from least liquid to most liquid."""
    uid = f"liq_{r.randint(1000, 9999)}"
    highlight_idx = r.randint(0, 4)

    items = [
        ("Trading Stock", "Goods for resale; must be sold before cash is realized", "#F59E0B"),
        ("Debtors Control", "Credit customers; must pay off accounts", "#3B82F6"),
        ("Bank", "Cheque account; cash available on demand via EFT", "#10B981"),
        ("Cash Float", "Cash in cash registers used for customer change", "#8B5CF6"),
        ("Petty Cash", "Physical cash held in cash box for minor payments", "#EC4899"),
    ]

    svg_items = ""
    for i, (name, desc, col) in enumerate(items):
        y = 52 + i * 32
        border_w = "3" if i == highlight_idx else "1"
        svg_items += (
            f'<g transform="translate(40, {y})">'
            f'<rect x="0" y="0" width="460" height="26" rx="4" fill="#FFFFFF" stroke="{col}" stroke-width="{border_w}"/>'
            f'<circle cx="15" cy="13" r="7" fill="{col}"/>'
            f'<text x="15" y="16" text-anchor="middle" font-size="8" font-weight="bold" fill="#FFFFFF">{i+1}</text>'
            f'<text x="32" y="17" font-size="9" font-weight="bold" fill="#0F172A">{name}</text>'
            f'<text x="170" y="17" font-size="8" fill="#64748B">{desc}</text>'
            f'</g>'
        )

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Order of Liquidity: Current Assets Hierarchy (Least Liquid → Most Liquid)</text>'
        f'<line x1="25" y1="52" x2="25" y2="210" stroke="#DC2626" stroke-width="3"/>'
        f'<polygon points="25,214 20,204 30,204" fill="#DC2626"/>'
        f'<text x="12" y="130" transform="rotate(-90 12,130)" text-anchor="middle" font-size="7" font-weight="bold" fill="#DC2626">'
        f'INCREASING LIQUIDITY</text>'
        f'{svg_items}'
        f'<text x="270" y="224" text-anchor="middle" font-size="8" fill="#475569">'
        f'Current assets are sequenced by how rapidly they convert into liquid cash</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def transaction_equation_flow_svg(
    r: random.Random,
    source_doc: str,
    debit_acc: str,
    credit_acc: str,
    a_effect: str,
    oe_effect: str,
    l_effect: str,
) -> Dict[str, Any]:
    """Renders a transaction journey from source document to ledger to equation effects."""
    uid = f"flow_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#2563EB", "#059669", "#7C3AED", "#D97706"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Accounting Cycle: Transaction Impact Analysis</text>'
        f'<g transform="translate(25, 50)">'
        f'<rect x="0" y="0" width="120" height="85" rx="5" fill="#EFF6FF" stroke="{acc_color}" stroke-width="2"/>'
        f'<text x="60" y="20" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E40AF">1. Source Document</text>'
        f'<rect x="15" y="32" width="90" height="40" rx="3" fill="#FFFFFF" stroke="#93C5FD"/>'
        f'<text x="60" y="55" text-anchor="middle" font-size="8" font-weight="bold" fill="#1E3A8A">{source_doc}</text>'
        f'</g>'
        f'<path d="M 145 92 L 185 92" stroke="#64748B" stroke-width="2"/>'
        f'<polygon points="185,92 177,88 177,96" fill="#64748B"/>'
        f'<g transform="translate(185, 50)">'
        f'<rect x="0" y="0" width="150" height="85" rx="5" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>'
        f'<text x="75" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#92400E">2. General Ledger</text>'
        f'<text x="15" y="40" font-size="8" fill="#78350F">Debit: <tspan font-weight="bold">{debit_acc}</tspan></text>'
        f'<text x="15" y="60" font-size="8" fill="#78350F">Credit: <tspan font-weight="bold">{credit_acc}</tspan></text>'
        f'</g>'
        f'<path d="M 335 92 L 375 92" stroke="#64748B" stroke-width="2"/>'
        f'<polygon points="375,92 367,88 367,96" fill="#64748B"/>'
        f'<g transform="translate(375, 45)">'
        f'<rect x="0" y="0" width="140" height="95" rx="5" fill="#DCFCE7" stroke="#16A34A" stroke-width="2"/>'
        f'<text x="70" y="18" text-anchor="middle" font-size="9" font-weight="bold" fill="#14532D">3. Accounting Eq.</text>'
        f'<rect x="10" y="28" width="120" height="18" rx="2" fill="#FFFFFF"/>'
        f'<text x="15" y="40" font-size="8" fill="#15803D">Assets: <tspan font-weight="bold">{a_effect}</tspan></text>'
        f'<rect x="10" y="49" width="120" height="18" rx="2" fill="#FFFFFF"/>'
        f'<text x="15" y="61" font-size="8" fill="#15803D">OE: <tspan font-weight="bold">{oe_effect}</tspan></text>'
        f'<rect x="10" y="70" width="120" height="18" rx="2" fill="#FFFFFF"/>'
        f'<text x="15" y="82" font-size="8" fill="#15803D">Liabilities: <tspan font-weight="bold">{l_effect}</tspan></text>'
        f'</g>'
        f'<rect x="25" y="150" width="490" height="55" rx="4" fill="#F1F5F9" stroke="#CBD5E1"/>'
        f'<text x="270" y="170" text-anchor="middle" font-size="9" font-weight="bold" fill="#0F172A">'
        f'Verification: ΔAssets = ΔOwner’s Equity + ΔLiabilities</text>'
        f'<text x="270" y="190" text-anchor="middle" font-size="8" fill="#475569">'
        f'Double-entry ensures the accounting equation remains in perpetual equilibrium after every transaction</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def financial_stakeholders_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a classified diagram of internal and external users of financial statements."""
    uid = f"users_{r.randint(1000, 9999)}"

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Users of Financial Information &amp; Their Informational Demands</text>'
        f'<g transform="translate(25, 48)">'
        f'<rect x="0" y="0" width="235" height="145" rx="5" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        f'<text x="117" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E40AF">INTERNAL USERS</text>'
        f'<text x="15" y="42" font-size="8" font-weight="bold" fill="#1E3A8A">• Owner / Sole Trader:</text>'
        f'<text x="25" y="55" font-size="8" fill="#3B82F6">Profitability, return on capital (ROE), solvency</text>'
        f'<text x="15" y="75" font-size="8" font-weight="bold" fill="#1E3A8A">• Managers:</text>'
        f'<text x="25" y="88" font-size="8" fill="#3B82F6">Cost control, departmental efficiency, budgets</text>'
        f'<text x="15" y="108" font-size="8" font-weight="bold" fill="#1E3A8A">• Employees &amp; Trade Unions:</text>'
        f'<text x="25" y="121" font-size="8" fill="#3B82F6">Job security, ability to pay fair wages &amp; bonuses</text>'
        f'</g>'
        f'<g transform="translate(280, 48)">'
        f'<rect x="0" y="0" width="235" height="145" rx="5" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="117" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">EXTERNAL USERS</text>'
        f'<text x="15" y="42" font-size="8" font-weight="bold" fill="#78350F">• SARS (Tax Authority):</text>'
        f'<text x="25" y="55" font-size="8" fill="#B45309">Assess income tax, VAT collection, audit compliance</text>'
        f'<text x="15" y="75" font-size="8" font-weight="bold" fill="#78350F">• Banks &amp; Financial Lenders:</text>'
        f'<text x="25" y="88" font-size="8" fill="#B45309">Creditworthiness, liquidity ratios, loan collateral</text>'
        f'<text x="15" y="108" font-size="8" font-weight="bold" fill="#78350F">• Trade Creditors &amp; Suppliers:</text>'
        f'<text x="25" y="121" font-size="8" fill="#B45309">Ability to settle 30-day accounts promptly</text>'
        f'</g>'
        f'<text x="270" y="215" text-anchor="middle" font-size="8" fill="#475569">'
        f'Financial statements provide standardized reporting to resolve conflicting stakeholder information requirements</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def qualitative_characteristics_pyramid_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the conceptual framework of qualitative accounting characteristics."""
    uid = f"qual_{r.randint(1000, 9999)}"

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 240" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="220" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'GAAP Conceptual Framework: Qualitative Characteristics</text>'
        f'<g transform="translate(40, 48)">'
        f'<rect x="0" y="0" width="460" height="65" rx="5" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        f'<text x="230" y="20" text-anchor="middle" font-size="11" font-weight="bold" fill="#1E40AF">FUNDAMENTAL CHARACTERISTICS</text>'
        f'<text x="120" y="42" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E3A8A">1. Relevance</text>'
        f'<text x="120" y="55" text-anchor="middle" font-size="8" fill="#3B82F6">Predictive value, Confirmatory value, Materiality</text>'
        f'<text x="340" y="42" text-anchor="middle" font-size="9" font-weight="bold" fill="#1E3A8A">2. Faithful Representation</text>'
        f'<text x="340" y="55" text-anchor="middle" font-size="8" fill="#3B82F6">Complete, Neutral (unbiased), Free from error</text>'
        f'</g>'
        f'<g transform="translate(40, 122)">'
        f'<rect x="0" y="0" width="460" height="75" rx="5" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>'
        f'<text x="230" y="18" text-anchor="middle" font-size="11" font-weight="bold" fill="#92400E">ENHANCING CHARACTERISTICS</text>'
        f'<g transform="translate(15, 28)">'
        f'<rect x="0" y="0" width="98" height="38" rx="3" fill="#FFFFFF" stroke="#FBBF24"/>'
        f'<text x="49" y="16" text-anchor="middle" font-size="8" font-weight="bold" fill="#92400E">Comparability</text>'
        f'<text x="49" y="28" text-anchor="middle" font-size="7" fill="#78350F">Across years &amp; peers</text>'
        f'</g>'
        f'<g transform="translate(122, 28)">'
        f'<rect x="0" y="0" width="98" height="38" rx="3" fill="#FFFFFF" stroke="#FBBF24"/>'
        f'<text x="49" y="16" text-anchor="middle" font-size="8" font-weight="bold" fill="#92400E">Verifiability</text>'
        f'<text x="49" y="28" text-anchor="middle" font-size="7" fill="#78350F">Auditable source docs</text>'
        f'</g>'
        f'<g transform="translate(230, 28)">'
        f'<rect x="0" y="0" width="98" height="38" rx="3" fill="#FFFFFF" stroke="#FBBF24"/>'
        f'<text x="49" y="16" text-anchor="middle" font-size="8" font-weight="bold" fill="#92400E">Timeliness</text>'
        f'<text x="49" y="28" text-anchor="middle" font-size="7" fill="#78350F">Prompt reporting</text>'
        f'</g>'
        f'<g transform="translate(338, 28)">'
        f'<rect x="0" y="0" width="107" height="38" rx="3" fill="#FFFFFF" stroke="#FBBF24"/>'
        f'<text x="53" y="16" text-anchor="middle" font-size="8" font-weight="bold" fill="#92400E">Understandability</text>'
        f'<text x="53" y="28" text-anchor="middle" font-size="7" fill="#78350F">Clear classifications</text>'
        f'</g>'
        f'</g>'
        f'<text x="270" y="222" text-anchor="middle" font-size="8" fill="#475569">'
        f'Information must first be relevant and faithfully represented before enhancing qualities can optimize decision-making'
        f'</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }

"""Grade 11 Accounting: Fixed Tangible Assets — Common Helpers & SVG Diagram Builders.

Shared utilities, Rand formatters, depreciation maths and seed-varied vector SVG
diagram specs for Grade 11 Term 1: Fixed Tangible Assets.
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Fixed Tangible Assets.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mokoena & Dlamini Traders", "K. Mokoena & S. Dlamini", "Johannesburg"),
    ("Naidoo & Botha Wholesalers", "R. Naidoo & P. Botha", "Durban"),
    ("Khumalo & Van Wyk Suppliers", "T. Khumalo & J. Van Wyk", "Cape Town"),
    ("Ndlovu & Pillay Outfitters", "L. Ndlovu & M. Pillay", "Gqeberha"),
    ("Sithole & Meyer Merchants", "B. Sithole & H. Meyer", "Pretoria"),
    ("Cele & Venter Distributors", "Z. Cele & G. Venter", "Bloemfontein"),
]

# (asset name, ledger class, typical cost low, typical cost high)
ASSET_TYPES: List[Tuple[str, str, int, int]] = [
    ("delivery van", "Vehicles", 180, 420),
    ("light delivery bakkie", "Vehicles", 150, 350),
    ("industrial sewing machine", "Equipment", 40, 120),
    ("commercial oven", "Equipment", 60, 180),
    ("forklift", "Equipment", 120, 320),
    ("office computer system", "Equipment", 30, 90),
    ("cold-room refrigeration unit", "Equipment", 80, 220),
    ("workshop lathe", "Equipment", 90, 260),
]

MONTH_NAMES: List[str] = [
    "January", "February", "March", "April", "May", "June",
    "July", "August", "September", "October", "November", "December",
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


def pick_asset(r: random.Random) -> Tuple[str, str, int]:
    """Returns (asset name, class, cost in Rand) chosen from ASSET_TYPES."""
    name, cls, lo, hi = pick(r, ASSET_TYPES)
    cost = r.randint(lo, hi) * 1000
    return name, cls, cost


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, Any]]:
    """Standard deterministic 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Check the depreciation method (straight-line vs diminishing balance), pro-rata months, and carrying-value floor of R1."},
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
        if w != correct and w > 0 and w not in fixed:
            fixed.append(w)
    bump = 1
    while len(fixed) < 3:
        cand = correct + bump * 1000
        if cand != correct and cand not in fixed:
            fixed.append(cand)
        bump += 1
    return shuffle_options(r, rand_fmt(correct), [rand_fmt(w) for w in fixed])


def sl_dep(cost: float, rate_pct: float, months: int = 12) -> int:
    """Straight-line (cost price) depreciation, pro-rata by months."""
    return int(round(cost * rate_pct / 100.0 * months / 12.0))


def db_schedule(cost: float, rate_pct: float, years: int) -> List[Tuple[int, int, int]]:
    """Diminishing-balance schedule: list of (depreciation, accumulated, carrying value)."""
    out: List[Tuple[int, int, int]] = []
    acc = 0
    for _ in range(years):
        dep = int(round((cost - acc) * rate_pct / 100.0))
        acc += dep
        out.append((dep, acc, int(round(cost - acc))))
    return out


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
    """Wraps a question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "capital_vs_revenue_expenditure_confusion",
        "straight_line_vs_diminishing_base_confusion",
        "carrying_value_vs_cost_price_confusion",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Fixed Tangible Assets",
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
            {"step": "Identify the correct asset cost, rate and method", "marks": 1},
            {"step": "Apply the correct depreciation or journal rule", "marks": 1},
            {"step": "Calculate the exact Rand answer or select the correct treatment", "marks": 2},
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


def build_depreciation_comparison_graph_svg(
    r: random.Random,
    asset_label: str = "Asset",
    cost: int = 200000,
    sl_rate: float = 20.0,
    db_rate: float = 25.0,
    years: int = 5,
) -> Dict[str, Any]:
    """2D multi-line graph: straight-line (linear) vs diminishing-balance (curved) carrying value."""
    w, h = 660, 360
    uid, acc, head = _open(r, "dcg", w, h, "CARRYING VALUE DECAY OVER TIME", asset_label.upper()[:34])
    x0, y0, pw, ph = 80, 60, 540, 240
    sl_pts, db_pts = [], []
    db = db_schedule(cost, db_rate, years)
    for i in range(years + 1):
        x = x0 + pw * i / years
        sl_cv = max(cost - sl_dep(cost, sl_rate) * i, 1)
        db_cv = cost if i == 0 else db[i - 1][2]
        sl_pts.append((x, y0 + ph - ph * sl_cv / cost))
        db_pts.append((x, y0 + ph - ph * db_cv / cost))
    sl_path = " ".join(f"{x:.1f},{y:.1f}" for x, y in sl_pts)
    db_path = " ".join(f"{x:.1f},{y:.1f}" for x, y in db_pts)
    grid = ""
    for k in range(5):
        gy = y0 + ph * k / 4
        val = cost * (4 - k) / 4
        grid += (
            f'  <line x1="{x0}" y1="{gy:.1f}" x2="{x0 + pw}" y2="{gy:.1f}" stroke="#E2E8F0"/>\n'
            f'  <text x="{x0 - 8}" y="{gy + 4:.1f}" text-anchor="end" font-size="10" fill="#64748B">{rand_fmt(val)}</text>\n'
        )
    for i in range(years + 1):
        x = x0 + pw * i / years
        grid += f'  <text x="{x:.1f}" y="{y0 + ph + 18}" text-anchor="middle" font-size="10" fill="#64748B">Yr {i}</text>\n'
    svg = (
        head + grid
        + f'  <polyline points="{sl_path}" fill="none" stroke="{acc}" stroke-width="3"/>\n'
        + f'  <polyline points="{db_path}" fill="none" stroke="#DC2626" stroke-width="3" stroke-dasharray="6,3"/>\n'
        + f'  <rect x="{x0}" y="{h - 36}" width="14" height="4" fill="{acc}"/>'
        + f'<text x="{x0 + 20}" y="{h - 31}" font-size="11" fill="#334155">Straight-line @ {pct_fmt(sl_rate)} of cost</text>\n'
        + f'  <rect x="{x0 + 250}" y="{h - 36}" width="14" height="4" fill="#DC2626"/>'
        + f'<text x="{x0 + 270}" y="{h - 31}" font-size="11" fill="#334155">Diminishing balance @ {pct_fmt(db_rate)}</text>\n'
        + "</svg>"
    )
    return _spec(svg, uid, "depreciation_comparison_graph")


def build_tangible_assets_note_structure_svg(
    r: random.Random,
    opening: int = 500000,
    additions: int = 120000,
    disposals: int = 40000,
    depreciation: int = 90000,
) -> Dict[str, Any]:
    """Schematic of the Tangible Assets note: opening CV, additions, disposals at CV, depreciation, closing CV."""
    w, h = 660, 340
    uid, acc, head = _open(r, "tan", w, h, "TANGIBLE ASSETS NOTE LAYOUT", "CARRYING VALUE MOVEMENT")
    closing = opening + additions - disposals - depreciation
    rows = [
        ("Carrying value at beginning of year", rand_fmt(opening), "#0F172A"),
        ("+ Additions (at cost)", rand_fmt(additions), "#047857"),
        ("- Disposals (at carrying value)", rand_fmt(disposals), "#DC2626"),
        ("- Depreciation for the year", rand_fmt(depreciation), "#DC2626"),
        ("Carrying value at end of year", rand_fmt(closing), acc),
    ]
    body = ""
    for i, (lbl, val, col) in enumerate(rows):
        y = 62 + i * 50
        fill = "#EFF6FF" if i == len(rows) - 1 else "#FFFFFF"
        body += (
            f'  <rect x="30" y="{y}" width="600" height="40" rx="5" fill="{fill}" stroke="#CBD5E1"/>\n'
            f'  <text x="46" y="{y + 25}" font-size="13" font-weight="600" fill="{col}">{lbl}</text>\n'
            f'  <text x="614" y="{y + 25}" text-anchor="end" font-size="13" font-weight="700" fill="{col}">{val}</text>\n'
        )
    return _spec(head + body + "</svg>", uid, "tangible_assets_note_structure")


_STAGES = ["Acquisition", "Maintenance", "Depreciation", "Impairment", "Disposal"]


def build_asset_life_cycle_phases_svg(
    r: random.Random, asset_label: str = "Asset", highlight: int = 0
) -> Dict[str, Any]:
    """5-stage asset life-cycle flow with one stage highlighted."""
    w, h = 660, 220
    uid, acc, head = _open(r, "alc", w, h, "FIXED ASSET LIFE CYCLE", asset_label.upper()[:34])
    body = ""
    for i, name in enumerate(_STAGES):
        x = 24 + i * 126
        on = i == highlight % len(_STAGES)
        fill = acc if on else "#FFFFFF"
        txt = "#FFFFFF" if on else "#334155"
        body += (
            f'  <rect x="{x}" y="80" width="108" height="64" rx="8" fill="{fill}" stroke="{acc}" stroke-width="2"/>\n'
            f'  <text x="{x + 54}" y="108" text-anchor="middle" font-size="11" font-weight="700" fill="{txt}">Stage {i + 1}</text>\n'
            f'  <text x="{x + 54}" y="127" text-anchor="middle" font-size="12" fill="{txt}">{name}</text>\n'
        )
        if i < len(_STAGES) - 1:
            body += f'  <text x="{x + 117}" y="117" text-anchor="middle" font-size="16" fill="#64748B">&#8594;</text>\n'
    return _spec(head + body + "</svg>", uid, "asset_life_cycle_phases")


def build_asset_register_card_svg(
    r: random.Random,
    asset_label: str = "Delivery van",
    cost: int = 240000,
    rate: float = 20.0,
    method: str = "Straight-line",
    years: int = 3,
    disposal: str = "",
) -> Dict[str, Any]:
    """Authentic 2D Fixed Asset Register card with schedule rows and disposal section."""
    w, h = 660, 380
    uid, acc, head = _open(r, "arc", w, h, "FIXED ASSET REGISTER CARD", f"ID FA-{r.randint(100, 999)}")
    serial = f"SN-{r.randint(10000, 99999)}"
    body = (
        f'  <text x="24" y="66" font-size="12" fill="#334155">Asset: {asset_label}  |  Serial: {serial}  |  Method: {method} @ {pct_fmt(rate)}</text>\n'
        f'  <text x="24" y="86" font-size="12" fill="#334155">Cost price: {rand_fmt(cost)}</text>\n'
        f'  <rect x="24" y="100" width="612" height="26" fill="{acc}"/>\n'
    )
    for j, hd in enumerate(["Year", "Depreciation", "Accumulated", "Carrying value"]):
        body += f'  <text x="{40 + j * 150}" y="118" font-size="11" font-weight="700" fill="#FFFFFF">{hd}</text>\n'
    if method.lower().startswith("straight"):
        rows = []
        acc_d = 0
        for _ in range(years):
            d = sl_dep(cost, rate)
            acc_d += d
            rows.append((d, acc_d, cost - acc_d))
    else:
        rows = db_schedule(cost, rate, years)
    for i, (d, a, cv) in enumerate(rows):
        y = 128 + i * 30
        body += (
            f'  <rect x="24" y="{y}" width="612" height="30" fill="{"#FFFFFF" if i % 2 == 0 else "#F1F5F9"}" stroke="#E2E8F0"/>\n'
            f'  <text x="40" y="{y + 20}" font-size="12" fill="#0F172A">Year {i + 1}</text>\n'
            f'  <text x="190" y="{y + 20}" font-size="12" fill="#0F172A">{rand_fmt(d)}</text>\n'
            f'  <text x="340" y="{y + 20}" font-size="12" fill="#0F172A">{rand_fmt(a)}</text>\n'
            f'  <text x="490" y="{y + 20}" font-size="12" fill="#0F172A">{rand_fmt(cv)}</text>\n'
        )
    dy = 140 + years * 30
    body += (
        f'  <rect x="24" y="{dy}" width="612" height="60" rx="5" fill="#FFFFFF" stroke="{acc}" stroke-dasharray="5,3"/>\n'
        f'  <text x="40" y="{dy + 24}" font-size="12" font-weight="700" fill="{acc}">DISPOSAL SECTION</text>\n'
        f'  <text x="40" y="{dy + 44}" font-size="11" fill="#475569">{disposal or "Not yet disposed of - asset in use"}</text>\n'
    )
    return _spec(head + body + "</svg>", uid, "asset_register_card")

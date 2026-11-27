"""Grade 11 Accounting Term 4 Topic 16: Inventory systems — Common Helpers & SVG Builders.

Shared utilities, formatters, and seed-varied vector SVG diagram specs for Grade 11: Inventory systems.
Grounded in curriculum_docs_auto/Accounting_Gr11/Term 4/01. Inventory systems.md.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

BUSINESS_NAMES: List[Tuple[str, str, str]] = [
    ("Mbedzi Hardware Stores", "T. Mbedzi", "Polokwane"),
    ("Sefatsa Sports Outfitters", "K. Sefatsa", "Bloemfontein"),
    ("Mthombeni Wholesale Traders", "S. Mthombeni", "Durban"),
    ("Mathe Appliance World", "P. Mathe", "Johannesburg"),
    ("Smith Sun Hat Retailers", "S. Smith", "Cape Town"),
    ("H&H Gifting Merchants", "H. Harold", "Pretoria"),
    ("Zion Building Supplies", "D. Zion", "Gqeberha"),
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
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Apply FIFO or weighted-average valuation rules accurately and verify closing stock units and cost per unit."},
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
        "perpetual_vs_periodic_cost_of_sales_timing_confusion",
        "purchases_vs_trading_stock_account_misclassification",
        "fifo_vs_weighted_average_closing_stock_calculation_error",
    ]
    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Inventory systems",
        "grade": "11",
        "subject": "Accounting",
        "term": 4,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": options[ans_idx],
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify applicable inventory system (perpetual vs periodic) or valuation method (FIFO / WAC)", "marks": 1},
            {"step": "Apply correct inventory formula (Cost of Sales, closing stock valuation, or turnover)", "marks": 1},
            {"step": "State final Rand value, unit cost, or managerial evaluation", "marks": 2},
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

_ACCENTS = ["#0284C7", "#059669", "#7C3AED", "#D97706", "#DC2626", "#0D9488", "#4338CA"]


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


def build_perpetual_vs_periodic_comparison_svg(
    r: random.Random,
    firm_name: str = "Mbedzi Hardware Stores",
    perpetual_stock: int = 180000,
    periodic_purchases: int = 240000,
) -> Dict[str, Any]:
    """2D comparison diagram showing structural workflow differences between Perpetual and Periodic inventory systems."""
    w, h = 660, 310
    uid, acc, head = _open(r, "pvc", w, h, "INVENTORY SYSTEMS COMPARISON WORKFLOW", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(25, 55)">
    <!-- Column 1: Perpetual Inventory System -->
    <rect x="0" y="0" width="295" height="230" rx="8" fill="#FFFFFF" stroke="#0284C7" stroke-width="2"/>
    <rect x="0" y="0" width="295" height="32" rx="8" fill="#0284C7"/>
    <text x="147" y="21" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">PERPETUAL INVENTORY SYSTEM</text>

    <!-- Key Attributes -->
    <text x="14" y="55" font-size="10" font-weight="700" fill="#0F172A">• Continuous updating of inventory balances</text>
    <text x="14" y="75" font-size="10" fill="#334155">• Ledger Account: <tspan font-weight="700" fill="#0284C7">Trading Stock (B6)</tspan></text>
    <text x="14" y="95" font-size="10" fill="#334155">• Cost of Sales recorded: <tspan font-weight="700" fill="#059669">At time of every sale</tspan></text>
    <text x="14" y="115" font-size="10" fill="#334155">• Carriage on purchases: <tspan font-weight="700">Debited to Trading Stock</tspan></text>
    <text x="14" y="135" font-size="10" fill="#334155">• Stocktake role: <tspan font-weight="700" fill="#DC2626">Detects Deficit / Surplus</tspan></text>

    <rect x="14" y="155" width="267" height="60" rx="6" fill="#F0F9FF" stroke="#BAE6FD"/>
    <text x="147" y="174" text-anchor="middle" font-size="10" font-weight="800" fill="#0284C7">Continuous Book Balance</text>
    <text x="147" y="196" text-anchor="middle" font-size="15" font-weight="900" fill="#0369A1">{rand_fmt(perpetual_stock)}</text>

    <!-- Column 2: Periodic Inventory System -->
    <rect x="315" y="0" width="295" height="230" rx="8" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <rect x="315" y="0" width="295" height="32" rx="8" fill="#D97706"/>
    <text x="462" y="21" text-anchor="middle" font-size="11.5" font-weight="800" fill="#FFFFFF">PERIODIC INVENTORY SYSTEM</text>

    <!-- Key Attributes -->
    <text x="329" y="55" font-size="10" font-weight="700" fill="#0F172A">• Periodic updating at financial year-end</text>
    <text x="329" y="75" font-size="10" fill="#334155">• Ledger Account: <tspan font-weight="700" fill="#D97706">Purchases (N3)</tspan></text>
    <text x="329" y="95" font-size="10" fill="#334155">• Cost of Sales: <tspan font-weight="700" fill="#DC2626">Calculated at year-end only</tspan></text>
    <text x="329" y="115" font-size="10" fill="#334155">• Carriage: <tspan font-weight="700">Separate expense account</tspan></text>
    <text x="329" y="135" font-size="10" fill="#334155">• Stocktake role: <tspan font-weight="700" fill="#059669">Determines Closing Stock</tspan></text>

    <rect x="329" y="155" width="267" height="60" rx="6" fill="#FFFBEB" stroke="#FDE68A"/>
    <text x="462" y="174" text-anchor="middle" font-size="10" font-weight="800" fill="#D97706">Annual Net Purchases</text>
    <text x="462" y="196" text-anchor="middle" font-size="15" font-weight="900" fill="#B45309">{rand_fmt(periodic_purchases)}</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "perpetual_vs_periodic_comparison")


def build_stock_card_valuation_svg(
    r: random.Random,
    firm_name: str = "Sefatsa Sports Outfitters",
    method_name: str = "FIFO (FIRST-IN, FIRST-OUT)",
    opening_qty: int = 150,
    opening_price: int = 80,
    purch_qty: int = 200,
    purch_price: int = 95,
    sold_qty: int = 220,
    closing_qty: int = 130,
    closing_val: int = 12350,
) -> Dict[str, Any]:
    """2D inventory stock valuation ledger card showing Opening, Purchases, Issues, and Closing Stock."""
    w, h = 660, 310
    uid, acc, head = _open(r, "scv", w, h, f"STOCK VALUATION CARD — {method_name}", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(25, 55)">
    <!-- Master Stock Card Table -->
    <rect x="0" y="0" width="610" height="230" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>

    <!-- Table Header Bar -->
    <rect x="0" y="0" width="610" height="28" rx="8" fill="#F1F5F9"/>
    <text x="15" y="18" font-size="10" font-weight="800" fill="#475569">STAGE / TRANSACTION</text>
    <text x="210" y="18" font-size="10" font-weight="800" fill="#475569" text-anchor="middle">UNITS</text>
    <text x="320" y="18" font-size="10" font-weight="800" fill="#475569" text-anchor="middle">UNIT COST</text>
    <text x="440" y="18" font-size="10" font-weight="800" fill="#475569" text-anchor="middle">TOTAL COST</text>
    <text x="545" y="18" font-size="10" font-weight="800" fill="#475569" text-anchor="middle">METHOD</text>
    <line x1="0" y1="28" x2="610" y2="28" stroke="#CBD5E1" stroke-width="1"/>

    <!-- Row 1: Opening Stock -->
    <text x="15" y="55" font-size="11" font-weight="700" fill="#1E293B">Opening Stock (1 June)</text>
    <text x="210" y="55" font-size="11" fill="#334155" text-anchor="middle">{opening_qty} units</text>
    <text x="320" y="55" font-size="11" fill="#334155" text-anchor="middle">{rand_fmt(opening_price)}</text>
    <text x="440" y="55" font-size="11" font-weight="700" fill="#0284C7" text-anchor="middle">{rand_fmt(opening_qty * opening_price)}</text>
    <text x="545" y="55" font-size="9" fill="#64748B" text-anchor="middle">Earliest Batch</text>
    <line x1="10" y1="68" x2="600" y2="68" stroke="#F1F5F9" stroke-width="1"/>

    <!-- Row 2: Purchases -->
    <text x="15" y="95" font-size="11" font-weight="700" fill="#1E293B">New Purchases (Batch 2)</text>
    <text x="210" y="95" font-size="11" fill="#334155" text-anchor="middle">{purch_qty} units</text>
    <text x="320" y="95" font-size="11" fill="#334155" text-anchor="middle">{rand_fmt(purch_price)}</text>
    <text x="440" y="95" font-size="11" font-weight="700" fill="#0284C7" text-anchor="middle">{rand_fmt(purch_qty * purch_price)}</text>
    <text x="545" y="95" font-size="9" fill="#64748B" text-anchor="middle">Latest Batch</text>
    <line x1="10" y1="108" x2="600" y2="108" stroke="#F1F5F9" stroke-width="1"/>

    <!-- Row 3: Sales (Issues) -->
    <text x="15" y="135" font-size="11" font-weight="700" fill="#DC2626">Units Sold (Cost of Sales)</text>
    <text x="210" y="135" font-size="11" font-weight="700" fill="#DC2626" text-anchor="middle">{sold_qty} units</text>
    <text x="320" y="135" font-size="11" fill="#64748B" text-anchor="middle">Layered</text>
    <text x="440" y="135" font-size="11" font-weight="700" fill="#DC2626" text-anchor="middle">{rand_fmt((opening_qty * opening_price + purch_qty * purch_price) - closing_val)}</text>
    <text x="545" y="135" font-size="9" fill="#DC2626" text-anchor="middle">Earliest First</text>
    <line x1="10" y1="148" x2="600" y2="148" stroke="#CBD5E1" stroke-width="1.5"/>

    <!-- Highlighted Closing Stock Summary Box -->
    <rect x="10" y="160" width="590" height="55" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>
    <text x="25" y="185" font-size="12" font-weight="800" fill="#065F46">CLOSING INVENTORY ON HAND:</text>
    <text x="25" y="202" font-size="10" fill="#047857">{closing_qty} units remaining from latest batch ({rand_fmt(purch_price)} each)</text>
    <text x="580" y="195" font-size="17" font-weight="900" fill="#047857" text-anchor="end">{rand_fmt(closing_val)}</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "stock_card_valuation")


def build_inventory_turnover_flow_svg(
    r: random.Random,
    firm_name: str = "Mthombeni Wholesale Traders",
    cos: int = 420000,
    avg_stock: int = 35000,
    turnover_rate: float = 12.0,
    holding_days: int = 30,
) -> Dict[str, Any]:
    """2D efficiency and liquidity flow diagram showing Stock Turnover Rate and Holding Period in Days."""
    w, h = 660, 310
    uid, acc, head = _open(r, "itf", w, h, "INVENTORY VELOCITY & HOLDING PERIOD AUDIT", firm_name.upper()[:32])

    body = f"""
  <g transform="translate(25, 55)">
    <!-- Box 1: Cost of Sales Flow -->
    <rect x="10" y="10" width="270" height="95" rx="8" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect x="10" y="10" width="270" height="26" rx="8" fill="#E0F2FE"/>
    <text x="145" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#0369A1">ANNUAL COST OF SALES</text>
    <text x="145" y="65" text-anchor="middle" font-size="18" font-weight="900" fill="#0284C7">{rand_fmt(cos)}</text>
    <text x="145" y="90" text-anchor="middle" font-size="9.5" fill="#64748B">Total cost of inventory sold during the year</text>

    <!-- Box 2: Average Inventory Flow -->
    <rect x="330" y="10" width="270" height="95" rx="8" fill="#FFFFFF" stroke="#7C3AED" stroke-width="1.5"/>
    <rect x="330" y="10" width="270" height="26" rx="8" fill="#EDE9FE"/>
    <text x="465" y="27" text-anchor="middle" font-size="10.5" font-weight="800" fill="#6D28D9">AVERAGE INVENTORY HELD</text>
    <text x="465" y="65" text-anchor="middle" font-size="18" font-weight="900" fill="#7C3AED">{rand_fmt(avg_stock)}</text>
    <text x="465" y="90" text-anchor="middle" font-size="9.5" fill="#64748B">½ × (Opening Inventory + Closing Inventory)</text>

    <!-- KPI Summary Cards -->
    <!-- Card A: Rate of Stock Turnover -->
    <rect x="10" y="125" width="270" height="95" rx="8" fill="#F0FDF4" stroke="#16A34A" stroke-width="2"/>
    <text x="145" y="148" text-anchor="middle" font-size="11" font-weight="800" fill="#15803D">RATE OF STOCK TURNOVER</text>
    <text x="145" y="180" text-anchor="middle" font-size="22" font-weight="900" fill="#16A34A">{turnover_rate:.1f} times / yr</text>
    <text x="145" y="205" text-anchor="middle" font-size="9" fill="#166534">Cost of Sales ÷ Average Inventory</text>

    <!-- Card B: Stock Holding Period in Days -->
    <rect x="330" y="125" width="270" height="95" rx="8" fill="#FFFBEB" stroke="#D97706" stroke-width="2"/>
    <text x="465" y="148" text-anchor="middle" font-size="11" font-weight="800" fill="#B45309">STOCK HOLDING PERIOD</text>
    <text x="465" y="180" text-anchor="middle" font-size="22" font-weight="900" fill="#D97706">{holding_days} days</text>
    <text x="465" y="205" text-anchor="middle" font-size="9" fill="#92400E">(Average Inventory ÷ Cost of Sales) × 365</text>
  </g>
</svg>"""
    return _spec(head + body, uid, "inventory_turnover_flow")

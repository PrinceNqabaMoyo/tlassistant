"""Grade 12 Accounting Term 3 Topic 13: Inventories.
Common Utilities, Formatters, Vector 2D SVG Spec Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple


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


def rand_fmt(val: float | int) -> str:
    """Formats monetary amounts with standard South African format (e.g. R50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        formatted = f"{int(abs_val):,}".replace(",", " ")
        return f"{sign}R{formatted}"
    formatted = f"{abs_val:,.2f}".replace(",", " ").replace(".", ",")
    return f"{sign}R{formatted}"


def num_fmt(val: float | int) -> str:
    """Formats raw numbers with space grouping (e.g. 50 000)."""
    sign = "-" if val < 0 else ""
    abs_val = abs(val)
    if isinstance(abs_val, int) or abs_val.is_integer():
        return f"{sign}{int(abs_val):,}".replace(",", " ")
    return f"{sign}{abs_val:,.2f}".replace(",", " ").replace(".", ",")


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal if fractional."""
    if isinstance(val, int) or val.is_integer():
        return f"{int(val)}%"
    return f"{val:.1f}%".replace(".", ",")


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_valuation_comparison_bar_svg(
    product_name: str,
    fifo_val: int,
    wavg_val: int,
    units_on_hand: int,
    seed: int,
) -> str:
    """Emits an SVG comparing FIFO vs Weighted Average Closing Stock Valuation."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    diff = fifo_val - wavg_val
    max_val = max(fifo_val, wavg_val, 1)
    fifo_h = int((fifo_val / max_val) * 140)
    wavg_h = int((wavg_val / max_val) * 140)
    base_y = 230

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVal" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVal)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Inventory Valuation Comparison: {product_name[:30]}</text>

  <!-- Baseline -->
  <line x1="80" y1="{base_y}" x2="520" y2="{base_y}" stroke="#64748B" stroke-width="2"/>

  <!-- FIFO Bar -->
  <rect x="150" y="{base_y - fifo_h}" width="100" height="{fifo_h}" fill="#2563EB" rx="4"/>
  <text x="200" y="{base_y - fifo_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(fifo_val)}</text>
  <text x="200" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#2563EB">FIFO</text>

  <!-- Weighted Average Bar -->
  <rect x="350" y="{base_y - wavg_h}" width="100" height="{wavg_h}" fill="#059669" rx="4"/>
  <text x="400" y="{base_y - wavg_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(wavg_val)}</text>
  <text x="400" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#059669">Weighted Avg</text>

  <!-- Summary Banner -->
  <rect x="40" y="265" width="520" height="38" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="60" y="288" font-family="system-ui, sans-serif" font-size="11.5" fill="#334155">Stock on hand: <tspan font-weight="bold">{num_fmt(units_on_hand)} units</tspan></text>
  <text x="500" y="288" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" text-anchor="end" fill="{'#2563EB' if diff > 0 else '#059669'}">
    FIFO exceeds WA by {rand_fmt(abs(diff))}
  </text>
</svg>"""


def build_inventory_flow_batches_svg(
    product_name: str,
    batches: List[Tuple[str, int, int]],  # (Month, units, unit_cost)
    closing_units: int,
    seed: int,
) -> str:
    """Emits an SVG showing purchase batches and cost escalation over time."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#047857", "#1E40AF", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    batch_cards = []
    for idx, (mth, u, cost) in enumerate(batches[:4]):
        x = 30 + idx * 135
        tot = u * cost
        batch_cards.append(f"""
    <g transform="translate({x}, 70)">
      <rect x="0" y="0" width="125" height="150" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
      <rect x="0" y="0" width="125" height="28" fill="#E2E8F0" rx="6"/>
      <text x="62" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">{mth[:12]}</text>
      <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Units: <tspan font-weight="bold" fill="#0F172A">{num_fmt(u)}</tspan></text>
      <text x="12" y="85" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Unit Cost:</text>
      <text x="12" y="105" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="{accent}">{rand_fmt(cost)}</text>
      <line x1="10" y1="118" x2="115" y2="118" stroke="#E2E8F0"/>
      <text x="12" y="136" font-family="system-ui, sans-serif" font-size="10.5" fill="#64748B">Tot: {rand_fmt(tot)}</text>
    </g>""")

    cards_joined = "".join(batch_cards)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradBatches" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradBatches)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Purchase Batches &amp; Price Trajectory: {product_name[:30]}</text>

  {cards_joined}

  <!-- Footer Banner -->
  <rect x="30" y="240" width="540" height="60" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="50" y="265" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Closing Inventory Target: <tspan fill="{accent}">{num_fmt(closing_units)} units</tspan></text>
  <text x="50" y="285" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">FIFO: Value from newest batches | Weighted Avg: Total cost ÷ Total units</text>
</svg>"""


def build_stock_holding_timeline_svg(
    product_name: str,
    holding_days: int,
    target_days: int,
    seed: int,
) -> str:
    """Emits an SVG visual gauge showing Stock Holding Period vs target norm."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    is_overstocked = holding_days > target_days + 15
    is_understocked = holding_days < target_days - 15
    status_col = "#DC2626" if is_overstocked else ("#D97706" if is_understocked else "#047857")
    status_text = "OVERSTOCKED (Risk of holding costs & obsolescence)" if is_overstocked else ("STOCK-OUT RISK (Risk of lost sales)" if is_understocked else "OPTIMAL STOCK TURNOVER")

    max_days = max(holding_days, target_days, 120)
    target_x = int(60 + (target_days / max_days) * 440)
    actual_x = int(60 + (holding_days / max_days) * 440)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradTimeline" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradTimeline)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Stock Holding Period Indicator: {product_name[:30]}</text>

  <!-- Gauge Track -->
  <rect x="60" y="110" width="480" height="24" fill="#E2E8F0" rx="12"/>
  <rect x="60" y="110" width="{actual_x - 60}" height="24" fill="{status_col}" rx="12"/>

  <!-- Target Marker -->
  <line x1="{target_x}" y1="85" x2="{target_x}" y2="155" stroke="#1E293B" stroke-width="2.5" stroke-dasharray="4,3"/>
  <text x="{target_x}" y="80" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Target: {target_days} days</text>

  <!-- Actual Pointer -->
  <circle cx="{actual_x}" cy="122" r="8" fill="#FFFFFF" stroke="{status_col}" stroke-width="3"/>
  <text x="{actual_x}" y="175" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" text-anchor="middle" fill="{status_col}">{holding_days} days</text>

  <!-- Summary Box -->
  <rect x="40" y="210" width="520" height="85" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="60" y="240" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="{status_col}">{status_text}</text>
  <text x="60" y="265" font-family="system-ui, sans-serif" font-size="11.5" fill="#475569">Formula: (Average Inventories ÷ Cost of Sales) × 365 days</text>
  <text x="60" y="283" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Benchmarked against industry target of {target_days} days.</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_inventory_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "bar",
    bar_vals: Optional[Tuple[str, int, int, int]] = None,
    batches_vals: Optional[Tuple[str, List[Tuple[str, int, int]], int]] = None,
    timeline_vals: Optional[Tuple[str, int, int]] = None,
    misconception_tags: Optional[List[str]] = None,
    marks: int = 5,
    difficulty: str = "medium",
    mode: str = "compound",
) -> Dict[str, Any]:
    """Factory creating fully-compliant 6-pillar question payload with dynamic vector SVG diagram."""
    rng = random.Random(seed)
    shuffled_options = list(distractors[:3])
    shuffled_options.append(correct)
    rng.shuffle(shuffled_options)
    correct_idx = shuffled_options.index(correct)

    if diagram_type == "batches" and batches_vals is not None:
        svg_content = build_inventory_flow_batches_svg(batches_vals[0], batches_vals[1], batches_vals[2], seed)
    elif diagram_type == "timeline" and timeline_vals is not None:
        svg_content = build_stock_holding_timeline_svg(timeline_vals[0], timeline_vals[1], timeline_vals[2], seed)
    elif bar_vals is not None:
        svg_content = build_valuation_comparison_bar_svg(bar_vals[0], bar_vals[1], bar_vals[2], bar_vals[3], seed)
    else:
        svg_content = build_valuation_comparison_bar_svg("Trading Inventory", 120_000, 112_000, 250, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Inventories",
        "grade": "12",
        "subject": "Accounting",
        "term": 3,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "difficulty": difficulty,
        "mode": mode,
        "title": title,
        "question_text": prompt,
        "options": shuffled_options,
        "correct_answer": correct,
        "correct_option_index": correct_idx,
        "solution_steps": steps_text,
        "marking_schema": {
            "type": "standard_marking",
            "marks_allocated": marks,
            "distribution": [
                {"step": "Identification of inventory valuation principle & formulas", "marks": 2},
                {"step": "Unit cost, batch allocation, or indicator calculation", "marks": 2},
                {"step": "Final closing inventory, Cost of Sales, or ratio deduction", "marks": 1},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"inventory_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": _mask_svg_target_value(svg_content, locals().get("correct") or locals().get("ans") or locals().get("answer")),
        },
        "misconception_tags": misconception_tags or ["inventory_valuation_mechanics"],
        "accounting_format": {
            "modality": "inventory_valuation_schedule",
            "requires_t_account": False,
            "requires_ledger": False,
            "currency": "ZAR",
        },
    }

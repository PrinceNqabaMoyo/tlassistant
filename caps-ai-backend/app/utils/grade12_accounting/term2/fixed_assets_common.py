"""Grade 12 Accounting Term 4 Topic 17: Fixed Assets.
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

def build_note3_tangible_assets_tree_svg(
    co_name: str,
    land_val: int,
    veh_val: int,
    equip_val: int,
    total_val: int,
    seed: int,
) -> str:
    """Emits an SVG showing Note 3 Property, Plant and Equipment Carrying Values."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradNote3" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradNote3)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Note 3: Property, Plant &amp; Equipment — {co_name[:30]}</text>

  <!-- 3 Asset Category Blocks -->
  <g transform="translate(35, 65)">
    <rect x="0" y="0" width="160" height="135" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="160" height="28" fill="#E2E8F0" rx="6"/>
    <text x="80" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Land &amp; Buildings</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Cost (Indefinite life):</text>
    <text x="12" y="75" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">{rand_fmt(land_val)}</text>
    <text x="12" y="102" font-family="system-ui, sans-serif" font-size="10.5" fill="#64748B">Accum Depr: R0 (0%)</text>
    <text x="12" y="122" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="{accent}">CV: {rand_fmt(land_val)}</text>
  </g>

  <g transform="translate(220, 65)">
    <rect x="0" y="0" width="160" height="135" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="160" height="28" fill="#E2E8F0" rx="6"/>
    <text x="80" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Vehicles (Fleet)</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Net Carrying Value:</text>
    <text x="12" y="75" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#2563EB">{rand_fmt(veh_val)}</text>
    <text x="12" y="102" font-family="system-ui, sans-serif" font-size="10.5" fill="#64748B">Diminishing Balance</text>
    <text x="12" y="122" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#2563EB">Rate: 20% p.a. CV</text>
  </g>

  <g transform="translate(405, 65)">
    <rect x="0" y="0" width="160" height="135" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="160" height="28" fill="#E2E8F0" rx="6"/>
    <text x="80" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Equipment</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Net Carrying Value:</text>
    <text x="12" y="75" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#059669">{rand_fmt(equip_val)}</text>
    <text x="12" y="102" font-family="system-ui, sans-serif" font-size="10.5" fill="#64748B">Cost Price Method</text>
    <text x="12" y="122" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#059669">Rate: 15% p.a. Cost</text>
  </g>

  <!-- Total Summary Banner -->
  <rect x="35" y="225" width="530" height="70" fill="#FFFFFF" stroke="{border}" stroke-width="1.5" rx="6"/>
  <text x="55" y="252" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Total Carrying Value at Balance Sheet Date (Note 3):</text>
  <text x="55" y="278" font-family="system-ui, sans-serif" font-size="15" font-weight="bold" fill="{accent}">{rand_fmt(total_val)}</text>
  <text x="545" y="265" font-family="system-ui, sans-serif" font-size="11.5" text-anchor="end" fill="#64748B">Land ({rand_fmt(land_val)}) + Vehicles ({rand_fmt(veh_val)}) + Equipment ({rand_fmt(equip_val)})</text>
</svg>"""


def build_depreciation_comparison_curve_svg(
    asset_name: str,
    cost: int,
    sl_depr: int,
    db_depr: int,
    seed: int,
) -> str:
    """Emits an SVG comparing Straight-Line vs Diminishing-Balance depreciation."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    base_y = 220
    sl_bar_h = 100
    db_bar_h = int((db_depr / max(sl_depr, db_depr, 1)) * 100)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradCurve" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradCurve)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Depreciation Comparison: {asset_name[:32]}</text>

  <!-- Baseline -->
  <line x1="80" y1="{base_y}" x2="520" y2="{base_y}" stroke="#64748B" stroke-width="2"/>

  <!-- Straight-Line Bar -->
  <rect x="150" y="{base_y - sl_bar_h}" width="100" height="{sl_bar_h}" fill="#2563EB" rx="4"/>
  <text x="200" y="{base_y - sl_bar_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(sl_depr)}</text>
  <text x="200" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" text-anchor="middle" fill="#2563EB">Straight-Line</text>
  <text x="200" y="{base_y + 36}" font-family="system-ui, sans-serif" font-size="10.5" text-anchor="middle" fill="#64748B">(Cost Price)</text>

  <!-- Diminishing Balance Bar -->
  <rect x="350" y="{base_y - db_bar_h}" width="100" height="{db_bar_h}" fill="#059669" rx="4"/>
  <text x="400" y="{base_y - db_bar_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(db_depr)}</text>
  <text x="400" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" text-anchor="middle" fill="#059669">Diminishing Balance</text>
  <text x="400" y="{base_y + 36}" font-family="system-ui, sans-serif" font-size="10.5" text-anchor="middle" fill="#64748B">(Carrying Value)</text>

  <!-- Bottom Details -->
  <rect x="50" y="270" width="500" height="36" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="70" y="292" font-family="system-ui, sans-serif" font-size="11.5" fill="#334155">Cost: <tspan font-weight="bold">{rand_fmt(cost)}</tspan> | SL remains constant; DB declines annually with carrying value.</text>
</svg>"""


def build_asset_register_card_svg(
    asset_name: str,
    cost_price: int,
    rate_desc: str,
    accum_depr: int,
    carrying_val: int,
    seed: int,
) -> str:
    """Emits an SVG representing an individual Fixed Asset Register Card."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#047857", "#1E40AF", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradCard" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradCard)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Fixed Asset Register Card: {asset_name[:32]}</text>

  <!-- Register Card Form -->
  <rect x="40" y="60" width="520" height="185" fill="#FFFFFF" stroke="#94A3B8" rx="6"/>
  <rect x="40" y="60" width="520" height="32" fill="#E2E8F0" rx="6"/>
  <text x="60" y="81" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Asset Specification &amp; Depreciation Schedule</text>

  <text x="60" y="118" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Original Historical Cost Price:</text>
  <text x="540" y="118" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" text-anchor="end" fill="#0F172A">{rand_fmt(cost_price)}</text>
  <line x1="40" y1="130" x2="560" y2="130" stroke="#E2E8F0"/>

  <text x="60" y="152" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Depreciation Method &amp; Rate:</text>
  <text x="540" y="152" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="end" fill="{accent}">{rate_desc}</text>
  <line x1="40" y1="165" x2="560" y2="165" stroke="#E2E8F0"/>

  <text x="60" y="188" font-family="system-ui, sans-serif" font-size="12" fill="#475569">Total Accumulated Depreciation to Date:</text>
  <text x="540" y="188" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" text-anchor="end" fill="#DC2626">({rand_fmt(accum_depr)})</text>
  <line x1="40" y1="200" x2="560" y2="200" stroke="#E2E8F0"/>

  <text x="60" y="226" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">Current Net Carrying Value (Book Value):</text>
  <text x="540" y="226" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" text-anchor="end" fill="#047857">{rand_fmt(carrying_val)}</text>

  <!-- Banner footer -->
  <rect x="40" y="258" width="520" height="46" fill="#FFFFFF" stroke="{border}" rx="6"/>
  <text x="60" y="286" font-family="system-ui, sans-serif" font-size="11.5" fill="#475569">Carrying value cannot drop below <tspan font-weight="bold" fill="#1E293B">R1 residual scrap value</tspan> while asset remains in operational use.</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_fixed_assets_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "note3",
    note3_vals: Optional[Tuple[str, int, int, int, int]] = None,
    curve_vals: Optional[Tuple[str, int, int, int]] = None,
    card_vals: Optional[Tuple[str, int, str, int, int]] = None,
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

    if diagram_type == "curve" and curve_vals is not None:
        svg_content = build_depreciation_comparison_curve_svg(curve_vals[0], curve_vals[1], curve_vals[2], curve_vals[3], seed)
    elif diagram_type == "card" and card_vals is not None:
        svg_content = build_asset_register_card_svg(card_vals[0], card_vals[1], card_vals[2], card_vals[3], card_vals[4], seed)
    elif note3_vals is not None:
        svg_content = build_note3_tangible_assets_tree_svg(note3_vals[0], note3_vals[1], note3_vals[2], note3_vals[3], note3_vals[4], seed)
    else:
        svg_content = build_note3_tangible_assets_tree_svg("Trading Enterprise Ltd", 1_500_000, 600_000, 400_000, 2_500_000, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Fixed Assets",
        "grade": "12",
        "subject": "Accounting",
        "term": 4,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 4,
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
                {"step": "Identification of fixed asset principles & depreciation formulas", "marks": 2},
                {"step": "Calculation of pro-rata depreciation, carrying value, or Note 3 movements", "marks": 2},
                {"step": "Final Note 3 schedule completion, asset register update, or ratio deduction", "marks": 1},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"fixed_assets_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["fixed_assets_note3_depreciation"],
        "accounting_format": {
            "modality": "tangible_assets_note_schedule",
            "requires_t_account": True,
            "requires_ledger": True,
            "currency": "ZAR",
        },
    }

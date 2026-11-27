"""Grade 12 Accounting Term 3 Topic 12: Cash Budget Variance Analysis.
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

def build_budget_vs_actual_bar_svg(
    item_label: str,
    budgeted: int,
    actual: int,
    is_receipt: bool,
    seed: int,
) -> str:
    """Emits an SVG side-by-side bar chart comparing Budgeted vs Actual cash flow with variance badge."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    diff = actual - budgeted
    abs_diff = abs(diff)
    pct = round((abs_diff / max(abs(budgeted), 1)) * 100, 1)

    if diff == 0:
        status = "ON TARGET (0%)"
        badge_color = "#475569"
    elif (is_receipt and diff > 0) or (not is_receipt and diff < 0):
        status = f"FAVOURABLE: {rand_fmt(abs_diff)} ({pct_fmt(pct)})"
        badge_color = "#047857"
    else:
        status = f"UNFAVOURABLE (ADVERSE): {rand_fmt(abs_diff)} ({pct_fmt(pct)})"
        badge_color = "#DC2626"

    max_val = max(abs(budgeted), abs(actual), 1)
    b_h = int((abs(budgeted) / max_val) * 145)
    a_h = int((abs(actual) / max_val) * 145)
    base_y = 240

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVarBar" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVarBar)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Budget vs Actual Variance: {item_label[:35]}</text>

  <!-- Chart Area -->
  <line x1="80" y1="{base_y}" x2="520" y2="{base_y}" stroke="#64748B" stroke-width="2"/>

  <!-- Budgeted Bar -->
  <rect x="150" y="{base_y - b_h}" width="100" height="{b_h}" fill="#3B82F6" rx="4"/>
  <text x="200" y="{base_y - b_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(budgeted)}</text>
  <text x="200" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="12" font-weight="600" text-anchor="middle" fill="#334155">Budgeted</text>

  <!-- Actual Bar -->
  <rect x="350" y="{base_y - a_h}" width="100" height="{a_h}" fill="{badge_color}" rx="4"/>
  <text x="400" y="{base_y - a_h - 10}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="#1E293B">{rand_fmt(actual)}</text>
  <text x="400" y="{base_y + 20}" font-family="system-ui, sans-serif" font-size="12" font-weight="600" text-anchor="middle" fill="#334155">Actual</text>

  <!-- Bottom Variance Summary Banner -->
  <rect x="40" y="272" width="520" height="34" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="300" y="294" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="{badge_color}">{status}</text>
</svg>"""


def build_variance_schedule_matrix_svg(
    company: str,
    rows: List[Tuple[str, int, int, str]],
    seed: int,
) -> str:
    """Emits an SVG Budget vs Actual Variance Schedule Table."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#047857", "#1E40AF", "#4338CA", "#0F766E"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    row_svg = []
    for idx, (label, bud, act, status) in enumerate(rows[:4]):
        y = 65 + idx * 45
        diff = abs(act - bud)
        s_col = "#047857" if "FAV" in status.upper() else ("#DC2626" if "UNFAV" in status.upper() or "ADV" in status.upper() else "#475569")
        row_svg.append(f"""
    <text x="14" y="{y}" font-family="system-ui, sans-serif" font-size="11.5" fill="#1E293B">{label[:26]}</text>
    <text x="220" y="{y}" font-family="system-ui, sans-serif" font-size="11.5" fill="#334155">{rand_fmt(bud)}</text>
    <text x="320" y="{y}" font-family="system-ui, sans-serif" font-size="11.5" fill="#334155">{rand_fmt(act)}</text>
    <text x="415" y="{y}" font-family="system-ui, sans-serif" font-size="11.5" font-weight="600" fill="{s_col}">{rand_fmt(diff)}</text>
    <text x="495" y="{y}" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="{s_col}">{status[:8]}</text>
    <line x1="14" y1="{y + 14}" x2="546" y2="{y + 14}" stroke="#F1F5F9" stroke-width="1"/>""")

    rows_joined = "".join(row_svg)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVarMat" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVarMat)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Cash Budget Variance Report: {company[:30]}</text>

  <g transform="translate(20, 54)">
    <rect x="0" y="0" width="560" height="246" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="560" height="32" fill="#E2E8F0" rx="6"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">Cash Budget Item</text>
    <text x="220" y="21" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">Budgeted</text>
    <text x="320" y="21" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">Actual</text>
    <text x="415" y="21" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">Variance</text>
    <text x="495" y="21" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">Status</text>
    <line x1="0" y1="32" x2="560" y2="32" stroke="#CBD5E1" stroke-width="1"/>
    {rows_joined}
  </g>
</svg>"""


def build_cash_trajectory_forecast_svg(
    company: str,
    b_start: int,
    b_end: int,
    a_end: int,
    seed: int,
) -> str:
    """Emits an SVG trajectory plot comparing Budgeted vs Actual Ending Bank Balance."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    diff = a_end - b_end
    status_col = "#047857" if diff >= 0 else "#DC2626"
    status_lbl = f"FAVOURABLE CASH POSITION (+{rand_fmt(diff)})" if diff >= 0 else f"ADVERSE CASH DEFICIT ({rand_fmt(diff)})"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradTraj" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradTraj)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Cash Balance Trajectory: {company[:32]}</text>

  <!-- Plot Box -->
  <rect x="40" y="60" width="520" height="190" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <line x1="90" y1="155" x2="510" y2="155" stroke="#94A3B8" stroke-dasharray="4,4" stroke-width="1.5"/>
  <text x="95" y="148" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">Opening Balance Baseline ({rand_fmt(b_start)})</text>

  <!-- Trajectory Lines -->
  <polyline points="110,155 300,120 480,100" fill="none" stroke="#2563EB" stroke-width="3"/>
  <circle cx="110" cy="155" r="5" fill="#2563EB"/>
  <circle cx="480" cy="100" r="5" fill="#2563EB"/>
  <text x="470" y="86" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" text-anchor="end" fill="#2563EB">Budgeted End: {rand_fmt(b_end)}</text>

  <polyline points="110,155 300,165 480,{125 if diff >= 0 else 195}" fill="none" stroke="{status_col}" stroke-width="3" stroke-dasharray="6,3"/>
  <circle cx="480" cy="{125 if diff >= 0 else 195}" r="5" fill="{status_col}"/>
  <text x="470" y="{142 if diff >= 0 else 214}" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" text-anchor="end" fill="{status_col}">Actual End: {rand_fmt(a_end)}</text>

  <!-- Summary Banner -->
  <rect x="40" y="266" width="520" height="36" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="300" y="289" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" text-anchor="middle" fill="{status_col}">{status_lbl}</text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_variance_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "bar",
    bar_vals: Optional[Tuple[str, int, int, bool]] = None,
    matrix_vals: Optional[Tuple[str, List[Tuple[str, int, int, str]]]] = None,
    traj_vals: Optional[Tuple[str, int, int, int]] = None,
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

    if diagram_type == "matrix" and matrix_vals is not None:
        svg_content = build_variance_schedule_matrix_svg(matrix_vals[0], matrix_vals[1], seed)
    elif diagram_type == "traj" and traj_vals is not None:
        svg_content = build_cash_trajectory_forecast_svg(traj_vals[0], traj_vals[1], traj_vals[2], traj_vals[3], seed)
    elif bar_vals is not None:
        svg_content = build_budget_vs_actual_bar_svg(bar_vals[0], bar_vals[1], bar_vals[2], bar_vals[3], seed)
    else:
        svg_content = build_budget_vs_actual_bar_svg("Cash Budget Variance", 100_000, 112_000, True, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Cash Budget Variance Analysis",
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
                {"step": "Identification of variance direction (Favourable vs Unfavourable)", "marks": 2},
                {"step": "Calculation of Rand and Percentage variance", "marks": 2},
                {"step": "Managerial interpretation & remedial recommendation", "marks": 1},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"cash_budget_variance_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["cash_budget_variance_mechanics"],
        "accounting_format": {
            "modality": "cash_budget_variance_schedule",
            "requires_t_account": False,
            "requires_ledger": False,
            "currency": "ZAR",
        },
    }

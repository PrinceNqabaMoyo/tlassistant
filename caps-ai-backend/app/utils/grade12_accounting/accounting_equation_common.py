"""Grade 12 Accounting Term 1 Topic 4: The accounting equation.
Common utilities, formatting helpers, and dynamic seed-varied vector 2D SVG builders.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks (figures are drawn, not narrated as text)
- South African South African National Curriculum Standards standards
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional, Tuple


def rand_fmt(val: float | int) -> str:
    """Formats numeric amounts as South African Rand (e.g. R1 250 000 or R25 400)."""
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


def change_fmt(val: int) -> str:
    """Formats signed change in accounting equation (e.g. +R50 000 or -R25 000 or 0)."""
    if val > 0:
        return f"+{rand_fmt(val)}"
    elif val < 0:
        return f"-{rand_fmt(abs(val))}"
    return "0"


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_equation_balance_beam_svg(
    asset_val: int,
    equity_val: int,
    liab_val: int,
    seed: int,
) -> str:
    """Emits an SVG balance beam diagram representing A = O + L."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#065F46", "#4338CA", "#0F766E"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    balanced = (asset_val == equity_val + liab_val)
    status_text = "BALANCED: ASSETS = OWNERS' EQUITY + LIABILITIES" if balanced else "INEQUALITY DETECTED"
    status_col = "#047857" if balanced else "#DC2626"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradEq1" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradEq1)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Accounting Equation Fundamental Law: A = O + L</text>

  <!-- Central Fulcrum -->
  <polygon points="300,180 280,240 320,240" fill="#475569" stroke="#1E293B" stroke-width="1.5"/>
  <rect x="250" y="240" width="100" height="15" rx="3" fill="#334155"/>

  <!-- Horizontal Beam -->
  <rect x="70" y="175" width="460" height="10" rx="4" fill="#64748B" stroke="#334155" stroke-width="1"/>
  <circle cx="300" cy="180" r="5" fill="#F8FAFC" stroke="#0F172A" stroke-width="1.5"/>

  <!-- Left Scale Pan: Assets -->
  <line x1="140" y1="185" x2="140" y2="215" stroke="#94A3B8" stroke-width="1.5"/>
  <rect x="50" y="215" width="180" height="55" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8"/>
  <text x="140" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E40AF">ASSETS (A)</text>
  <text x="140" y="258" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="bold" fill="#1D4ED8">{rand_fmt(asset_val)}</text>

  <!-- Right Scale Pan: Equity + Liabilities -->
  <line x1="460" y1="185" x2="460" y2="215" stroke="#94A3B8" stroke-width="1.5"/>
  <rect x="370" y="215" width="180" height="55" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8"/>
  <text x="460" y="235" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#065F46">EQUITY + LIABILITIES</text>
  <text x="460" y="258" text-anchor="middle" font-family="system-ui, sans-serif" font-size="15" font-weight="bold" fill="#047857">{rand_fmt(equity_val + liab_val)}</text>

  <!-- Formula Details Above -->
  <rect x="70" y="60" width="460" height="95" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.2"/>
  <text x="90" y="85" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">Economic Resource Equilibrium Breakdown:</text>
  <text x="90" y="110" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Assets (Bank, Debtors, Stock, Equipment) = {rand_fmt(asset_val)}</text>
  <text x="90" y="132" font-family="system-ui, sans-serif" font-size="11" fill="#334155">Equity (Share Capital, Retained Income: {rand_fmt(equity_val)}) + Liabilities (Creditors, Loans: {rand_fmt(liab_val)})</text>

  <!-- Status banner -->
  <rect x="50" y="280" width="500" height="28" rx="5" fill="#FFFFFF" stroke="{status_col}" stroke-width="1.5"/>
  <text x="300" y="299" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="{status_col}">✓ {status_text}</text>
</svg>"""


def build_equation_transaction_table_svg(
    trans_title: str,
    asset_change: int,
    equity_change: int,
    liab_change: int,
    seed: int,
) -> str:
    """Emits an SVG tabular diagram depicting transaction impact on A, O, and L."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#2563EB", "#0D9488", "#7C3AED", "#D97706"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    a_str = change_fmt(asset_change)
    o_str = change_fmt(equity_change)
    l_str = change_fmt(liab_change)

    a_col = "#1D4ED8" if asset_change != 0 else "#64748B"
    o_col = "#047857" if equity_change != 0 else "#64748B"
    l_col = "#B45309" if liab_change != 0 else "#64748B"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradEq2" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradEq2)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Accounting Equation Analysis Matrix</text>

  <!-- Transaction Banner -->
  <rect x="40" y="55" width="520" height="45" rx="6" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.2"/>
  <text x="55" y="75" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#64748B">TRANSACTION / ADJUSTMENT:</text>
  <text x="55" y="92" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">{trans_title[:55]}</text>

  <!-- Three Columns: Assets, Owners' Equity, Liabilities -->
  <!-- Assets Box -->
  <rect x="40" y="115" width="160" height="130" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.8"/>
  <rect x="40" y="115" width="160" height="30" rx="6" fill="#2563EB"/>
  <text x="120" y="135" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">ASSETS (A)</text>
  <text x="120" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="bold" fill="{a_col}">{a_str}</text>
  <text x="120" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" fill="#475569">Economic Resources</text>

  <!-- Equals Symbol -->
  <circle cx="215" cy="180" r="14" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>
  <text x="215" y="185" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="#0F172A">=</text>

  <!-- Owners' Equity Box -->
  <rect x="245" y="115" width="160" height="130" rx="6" fill="#F0FDF4" stroke="#10B981" stroke-width="1.8"/>
  <rect x="245" y="115" width="160" height="30" rx="6" fill="#059669"/>
  <text x="325" y="135" text-anchor="middle" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF">OWNERS' EQUITY (O)</text>
  <text x="325" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="bold" fill="{o_col}">{o_str}</text>
  <text x="325" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" fill="#475569">Capital &amp; Reserves</text>

  <!-- Plus Symbol -->
  <circle cx="420" cy="180" r="14" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>
  <text x="420" y="186" text-anchor="middle" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="#0F172A">+</text>

  <!-- Liabilities Box -->
  <rect x="450" y="115" width="110" height="130" rx="6" fill="#FFFBEB" stroke="#F59E0B" stroke-width="1.8"/>
  <rect x="450" y="115" width="110" height="30" rx="6" fill="#D97706"/>
  <text x="505" y="135" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF">LIABILITIES (L)</text>
  <text x="505" y="180" text-anchor="middle" font-family="system-ui, sans-serif" font-size="18" font-weight="bold" fill="{l_col}">{l_str}</text>
  <text x="505" y="215" text-anchor="middle" font-family="system-ui, sans-serif" font-size="10" fill="#475569">External Debt</text>

  <!-- Bottom Proof Line -->
  <rect x="40" y="260" width="520" height="40" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.2"/>
  <text x="300" y="285" text-anchor="middle" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">Mathematical Proof: ({a_str}) = ({o_str}) + ({l_str})</text>
</svg>"""


# ---------------------------------------------------------------------------
# Standard Question Factory Function
# ---------------------------------------------------------------------------

def make_equation_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "table",
    balance_vals: Optional[Tuple[int, int, int]] = None,
    table_vals: Optional[Tuple[str, int, int, int]] = None,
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

    # Build vector diagram based on requested type
    if diagram_type == "balance" and balance_vals is not None:
        svg_content = build_equation_balance_beam_svg(balance_vals[0], balance_vals[1], balance_vals[2], seed)
    elif table_vals is not None:
        svg_content = build_equation_transaction_table_svg(table_vals[0], table_vals[1], table_vals[2], table_vals[3], seed)
    else:
        svg_content = build_equation_balance_beam_svg(1_000_000, 600_000, 400_000, seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "The accounting equation",
        "grade": "12",
        "subject": "Accounting",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "difficulty": difficulty,
        "mode": mode,
        "question_title": title,
        "question_text": prompt,
        "options": shuffled_options,
        "correct_answer": correct,
        "answer_index": correct_idx,
        "marking_schema": [
            {"step": f"Selection of correct answer: {correct}", "marks": marks}
        ],
        "marks": marks,
        "worked_solution": (
            f"**Step-by-Step Accounting Equation Analysis:**\n\n"
            f"{steps_text}\n\n"
            f"**Conclusion:**\nThe correct impact on the accounting equation is **{correct}**."
        ),
        "canonical_solution": correct,
        "hints": hints,
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "diagram_type": f"accounting_equation_{diagram_type}",
            "seed_variant": f"seed_{seed}",
            "svg": svg_content,
            "svg_content": svg_content,
        },
        "misconception_tags": misconception_tags or ["accounting_equation_analysis_error"],
    }

"""Grade 12 Accounting Term 2 Topic 10: Reconciliations (Creditors Reconciliation).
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


# ---------------------------------------------------------------------------
# Vector 2D SVG Spec Builders
# ---------------------------------------------------------------------------

def build_mirror_image_reconciliation_svg(
    supplier_name: str,
    ledger_balance: int,
    statement_balance: int,
    seed: int,
) -> str:
    """Emits an SVG comparing Creditors Ledger (Business Books) vs Monthly Statement (Creditor Books)."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    diff = abs(ledger_balance - statement_balance)
    status_text = "BALANCES AGREE" if diff == 0 else f"DISCREPANCY: {rand_fmt(diff)}"
    status_color = "#047857" if diff == 0 else "#DC2626"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradRecon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradRecon)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Creditors Reconciliation: Mirror-Image Analysis ({supplier_name[:24]})</text>

  <!-- Left Column: Creditors Ledger (In Books of Business) -->
  <g transform="translate(20, 56)">
    <rect x="0" y="0" width="265" height="195" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="265" height="32" fill="#E2E8F0" rx="6"/>
    <text x="12" y="21" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Creditors Ledger (Business Books)</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Account Type: <tspan font-weight="bold" fill="#0F172A">Liability</tspan></text>
    <text x="12" y="78" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Debit (-): Payments, Returns, Discounts</text>
    <text x="12" y="100" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Credit (+): Invoices (Credit Purchases), Interest</text>
    <line x1="12" y1="120" x2="253" y2="120" stroke="#CBD5E1" stroke-width="1"/>
    <text x="12" y="145" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Closing Balance (Credit):</text>
    <text x="12" y="172" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="{accent}">{rand_fmt(ledger_balance)}</text>
  </g>

  <!-- Right Column: Creditors Statement (In Books of Supplier) -->
  <g transform="translate(315, 56)">
    <rect x="0" y="0" width="265" height="195" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    <rect x="0" y="0" width="265" height="32" fill="#E2E8F0" rx="6"/>
    <text x="12" y="21" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Monthly Statement (Creditor Books)</text>
    <text x="12" y="55" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Account Type: <tspan font-weight="bold" fill="#0F172A">Asset (Receivable)</tspan></text>
    <text x="12" y="78" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Debit (+): Invoices, Interest</text>
    <text x="12" y="100" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Credit (-): Payments received, Credit notes</text>
    <line x1="12" y1="120" x2="253" y2="120" stroke="#CBD5E1" stroke-width="1"/>
    <text x="12" y="145" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Statement Balance (Debit):</text>
    <text x="12" y="172" font-family="system-ui, sans-serif" font-size="16" font-weight="bold" fill="#047857">{rand_fmt(statement_balance)}</text>
  </g>

  <!-- Bottom Reconciliation Status Bar -->
  <rect x="20" y="265" width="560" height="40" fill="#FFFFFF" stroke="#CBD5E1" rx="6"/>
  <text x="35" y="290" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#334155">Status: <tspan fill="{status_color}">{status_text}</tspan></text>
  <text x="380" y="290" font-family="system-ui, sans-serif" font-size="11" fill="#64748B">Objective: Ledger Credit = Statement Debit</text>
</svg>"""


def build_creditors_reconciliation_statement_svg(
    supplier: str,
    statement_bal: int,
    payments_in_transit: int,
    returns_in_transit: int,
    reconciled_bal: int,
    seed: int,
) -> str:
    """Emits an SVG showing the Creditors Reconciliation Statement format."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#047857", "#1E40AF", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradStmt" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradStmt)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">Creditors Reconciliation Statement: {supplier[:25]}</text>

  <!-- Table Structure -->
  <g transform="translate(20, 55)">
    <rect x="0" y="0" width="560" height="245" fill="#FFFFFF" stroke="#94A3B8" stroke-width="1.5" rx="6"/>
    
    <!-- Header Row -->
    <rect x="0" y="0" width="560" height="32" fill="#E2E8F0" rx="6"/>
    <text x="16" y="21" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Details / Reconciling Items</text>
    <text x="360" y="21" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Debit (R)</text>
    <text x="465" y="21" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">Credit (R)</text>
    <line x1="0" y1="32" x2="560" y2="32" stroke="#CBD5E1" stroke-width="1"/>

    <!-- Row 1: Statement Balance -->
    <text x="16" y="65" font-family="system-ui, sans-serif" font-size="12" fill="#1E293B">Balance as per Creditor's Statement (Dr)</text>
    <text x="360" y="65" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#0F172A">{rand_fmt(statement_bal)}</text>
    <line x1="16" y1="80" x2="544" y2="80" stroke="#F1F5F9" stroke-width="1"/>

    <!-- Row 2: Outstanding Payments in Transit -->
    <text x="16" y="105" font-family="system-ui, sans-serif" font-size="12" fill="#1E293B">Less: Payment in transit (EFT)</text>
    <text x="465" y="105" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#DC2626">({rand_fmt(payments_in_transit)})</text>
    <line x1="16" y1="120" x2="544" y2="120" stroke="#F1F5F9" stroke-width="1"/>

    <!-- Row 3: Outstanding Returns / Credit Notes -->
    <text x="16" y="145" font-family="system-ui, sans-serif" font-size="12" fill="#1E293B">Less: Debit note / Goods returned in transit</text>
    <text x="465" y="145" font-family="system-ui, sans-serif" font-size="12" font-weight="600" fill="#DC2626">({rand_fmt(returns_in_transit)})</text>
    <line x1="16" y1="160" x2="544" y2="160" stroke="#F1F5F9" stroke-width="1"/>

    <!-- Total Row -->
    <rect x="0" y="185" width="560" height="60" fill="#F8FAFC" rx="0"/>
    <line x1="0" y1="185" x2="560" y2="185" stroke="#94A3B8" stroke-width="1"/>
    <text x="16" y="215" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">Reconciled Agreed Balance</text>
    <text x="360" y="215" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="{accent}">{rand_fmt(reconciled_bal)}</text>
    <text x="16" y="235" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">Equal to Corrected Creditors Ledger Account Balance</text>
  </g>
</svg>"""


def build_reconciliation_scales_svg(
    title: str,
    left_val: int,
    right_val: int,
    seed: int,
) -> str:
    """Emits an SVG balance scale comparing Creditors Ledger vs Statement Balance."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0D9488"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    diff = left_val - right_val
    tilt = 0 if diff == 0 else (-8 if diff > 0 else 8)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradScales" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradScales)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">{title[:45]}</text>

  <!-- Center Fulcrum -->
  <polygon points="300,120 280,240 320,240" fill="#64748B"/>
  <circle cx="300" cy="120" r="8" fill="#1E293B"/>

  <!-- Tilted Balance Beam -->
  <g transform="rotate({tilt}, 300, 120)">
    <rect x="80" y="116" width="440" height="8" fill="#334155" rx="4"/>
    <!-- Left Pan: Creditors Ledger -->
    <line x1="120" y1="120" x2="120" y2="180" stroke="#475569" stroke-width="2"/>
    <path d="M70,180 Q120,210 170,180 Z" fill="#E2E8F0" stroke="#475569" stroke-width="1.5"/>
    <!-- Right Pan: Creditors Statement -->
    <line x1="480" y1="120" x2="480" y2="180" stroke="#475569" stroke-width="2"/>
    <path d="M430,180 Q480,210 530,180 Z" fill="#E2E8F0" stroke="#475569" stroke-width="1.5"/>
  </g>

  <!-- Labels -->
  <text x="120" y="240" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Creditors Ledger</text>
  <text x="120" y="260" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" text-anchor="middle" fill="{accent}">{rand_fmt(left_val)}</text>

  <text x="480" y="240" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="#1E293B">Creditor's Statement</text>
  <text x="480" y="260" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" text-anchor="middle" fill="#047857">{rand_fmt(right_val)}</text>

  <rect x="200" y="280" width="200" height="28" fill="#FFFFFF" stroke="#CBD5E1" rx="4"/>
  <text x="300" y="298" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="middle" fill="{'#047857' if diff == 0 else '#DC2626'}">
    {'AGREED & RECONCILED' if diff == 0 else f'DIFFERENCE: {rand_fmt(abs(diff))}'}
  </text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_reconciliation_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "mirror",
    mirror_vals: Optional[Tuple[str, int, int]] = None,
    stmt_vals: Optional[Tuple[str, int, int, int, int]] = None,
    scales_vals: Optional[Tuple[str, int, int]] = None,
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
    if diagram_type == "stmt" and stmt_vals is not None:
        svg_content = build_creditors_reconciliation_statement_svg(
            stmt_vals[0], stmt_vals[1], stmt_vals[2], stmt_vals[3], stmt_vals[4], seed
        )
    elif diagram_type == "scales" and scales_vals is not None:
        svg_content = build_reconciliation_scales_svg(
            scales_vals[0], scales_vals[1], scales_vals[2], seed
        )
    elif mirror_vals is not None:
        svg_content = build_mirror_image_reconciliation_svg(
            mirror_vals[0], mirror_vals[1], mirror_vals[2], seed
        )
    else:
        svg_content = build_mirror_image_reconciliation_svg(
            "Supplier Reconciliation", 85_000, 85_000, seed
        )

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Reconciliations",
        "grade": "12",
        "subject": "Accounting",
        "term": 2,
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
                {"step": "Identification of accounting perspectives & mirror image logic", "marks": 2},
                {"step": "Calculation of reconciling adjustments & corrections", "marks": 2},
                {"step": "Final reconciled balance verification", "marks": 1},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"creditors_recon_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["creditors_reconciliation_mechanics"],
        "accounting_format": {
            "modality": "creditors_reconciliation_schedule",
            "requires_t_account": False,
            "requires_ledger": True,
            "currency": "ZAR",
        },
    }

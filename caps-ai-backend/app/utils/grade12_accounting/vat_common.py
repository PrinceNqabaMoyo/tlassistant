"""Grade 12 Accounting Term 4 Topic 15: Value Added Tax (VAT).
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

def build_vat_control_account_flow_svg(
    output_tot: int,
    input_tot: int,
    net_payable: int,
    seed: int,
) -> str:
    """Emits an SVG representing the VAT Control T-Account in General Ledger."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA", "#0F766E"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    is_payable = net_payable >= 0
    status_text = f"NET OWED TO SARS: {rand_fmt(abs(net_payable))}" if is_payable else f"NET REFUND DUE FROM SARS: {rand_fmt(abs(net_payable))}"
    status_col = "#DC2626" if is_payable else "#047857"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVat" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVat)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">General Ledger: VAT Control Account (B10)</text>

  <!-- T-Account Structure -->
  <line x1="300" y1="52" x2="300" y2="245" stroke="#475569" stroke-width="2"/>
  <line x1="30" y1="75" x2="570" y2="75" stroke="#475569" stroke-width="2"/>

  <!-- Column Headers -->
  <text x="40" y="68" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#334155">Debit (Input Tax / Decreases Liability)</text>
  <text x="310" y="68" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#334155">Credit (Output Tax / Increases Liability)</text>

  <!-- Debit entries -->
  <text x="40" y="105" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Total Input Tax (Purchases/Expenses)</text>
  <text x="280" y="105" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#047857">{rand_fmt(input_tot)}</text>
  <text x="40" y="130" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Debtors returns &amp; allowances</text>
  <text x="40" y="155" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Bad debts written off</text>
  <text x="40" y="180" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Discount allowed to debtors</text>

  <!-- Credit entries -->
  <text x="310" y="105" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Total Output Tax (Sales/Services)</text>
  <text x="560" y="105" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" text-anchor="end" fill="#DC2626">{rand_fmt(output_tot)}</text>
  <text x="310" y="130" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Drawings of stock by owner</text>
  <text x="310" y="155" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Creditors returns &amp; allowances</text>
  <text x="310" y="180" font-family="system-ui, sans-serif" font-size="11" fill="#475569">• Bad debts recovered</text>

  <!-- Summary Box -->
  <rect x="30" y="255" width="540" height="50" fill="#FFFFFF" stroke="{border}" stroke-width="1.5" rx="6"/>
  <text x="50" y="285" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="{status_col}">{status_text}</text>
  <text x="550" y="285" font-family="system-ui, sans-serif" font-size="11.5" text-anchor="end" fill="#64748B">Output Tax - Input Tax = Net Settlement</text>
</svg>"""


def build_vat_rate_breakdown_pie_svg(
    exclusive_amt: int,
    vat_amt: int,
    inclusive_amt: int,
    category_name: str,
    seed: int,
) -> str:
    """Emits an SVG showing 100% Exclusive + 15% VAT = 115% Inclusive structure."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#1E40AF", "#047857", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    # Bar widths
    excl_w = 360
    vat_w = 120
    base_x = 60
    base_y = 110

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVatRate" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVatRate)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">VAT 15% Composition: {category_name[:35]}</text>

  <!-- Combined Visual Bar -->
  <rect x="{base_x}" y="{base_y}" width="{excl_w}" height="36" fill="#2563EB" rx="4"/>
  <rect x="{base_x + excl_w}" y="{base_y}" width="{vat_w}" height="36" fill="#DC2626" rx="0"/>

  <text x="{base_x + excl_w // 2}" y="{base_y + 22}" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Exclusive (100%): {rand_fmt(exclusive_amt)}</text>
  <text x="{base_x + excl_w + vat_w // 2}" y="{base_y + 22}" font-family="system-ui, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">VAT 15%: {rand_fmt(vat_amt)}</text>

  <!-- Formula Callouts -->
  <rect x="50" y="175" width="240" height="65" fill="#FFFFFF" stroke="#94A3B8" rx="6"/>
  <text x="65" y="198" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">From Exclusive Amount (100%):</text>
  <text x="65" y="218" font-family="system-ui, sans-serif" font-size="11" fill="#475569">VAT = Amount × 15 ÷ 100</text>
  <text x="65" y="233" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Inclusive = Amount × 115 ÷ 100</text>

  <rect x="310" y="175" width="240" height="65" fill="#FFFFFF" stroke="#94A3B8" rx="6"/>
  <text x="325" y="198" font-family="system-ui, sans-serif" font-size="11.5" font-weight="bold" fill="#1E293B">From Inclusive Amount (115%):</text>
  <text x="325" y="218" font-family="system-ui, sans-serif" font-size="11" fill="#475569">VAT = Amount × 15 ÷ 115</text>
  <text x="325" y="233" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Exclusive = Amount × 100 ÷ 115</text>

  <!-- Total Summary -->
  <rect x="40" y="255" width="520" height="45" fill="#FFFFFF" stroke="{border}" rx="6"/>
  <text x="60" y="282" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#1E293B">Total Inclusive Amount (115%): <tspan fill="{accent}">{rand_fmt(inclusive_amt)}</tspan></text>
</svg>"""


def build_vat_reconciliation_schedule_svg(
    tax_period: str,
    output_tot: int,
    input_tot: int,
    net_val: int,
    seed: int,
) -> str:
    """Emits an SVG showing the bi-monthly VAT 201 Return Schedule."""
    rng = random.Random(seed)
    w, h = 600, 320
    accent = rng.choice(["#047857", "#1E40AF", "#4338CA"])
    bg = "#F8FAFC"
    border = "#CBD5E1"

    is_payable = net_val >= 0
    res_label = "PAYABLE TO SARS" if is_payable else "REFUNDABLE FROM SARS"
    res_col = "#DC2626" if is_payable else "#047857"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" style="max-width:{w}px;background:{bg};border-radius:8px;border:1px solid {border};">
  <defs>
    <linearGradient id="headerGradVatRecon" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="{accent}" stop-opacity="0.95"/>
      <stop offset="100%" stop-color="{accent}" stop-opacity="0.75"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="{w}" height="42" fill="url(#headerGradVatRecon)" rx="8"/>
  <text x="20" y="26" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">SARS VAT 201 Return Summary: {tax_period}</text>

  <!-- Table Layout -->
  <rect x="40" y="65" width="520" height="175" fill="#FFFFFF" stroke="#94A3B8" rx="6"/>
  <rect x="40" y="65" width="520" height="32" fill="#E2E8F0" rx="6"/>

  <text x="60" y="86" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B">VAT Return Calculation Category</text>
  <text x="540" y="86" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#1E293B" text-anchor="end">Amount (ZAR)</text>

  <text x="60" y="122" font-family="system-ui, sans-serif" font-size="12" fill="#334155">1. Total Output Tax (Sales, Services, Adjustments)</text>
  <text x="540" y="122" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#DC2626" text-anchor="end">{rand_fmt(output_tot)}</text>
  <line x1="40" y1="138" x2="560" y2="138" stroke="#E2E8F0"/>

  <text x="60" y="162" font-family="system-ui, sans-serif" font-size="12" fill="#334155">2. Less: Total Input Tax (Purchases, Operating Expenses)</text>
  <text x="540" y="162" font-family="system-ui, sans-serif" font-size="12" font-weight="bold" fill="#047857" text-anchor="end">({rand_fmt(input_tot)})</text>
  <line x1="40" y1="178" x2="560" y2="178" stroke="#E2E8F0"/>

  <text x="60" y="210" font-family="system-ui, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">3. Net VAT Settlement ({res_label})</text>
  <text x="540" y="210" font-family="system-ui, sans-serif" font-size="14" font-weight="bold" fill="{res_col}" text-anchor="end">{rand_fmt(abs(net_val))}</text>

  <!-- Banner footer -->
  <rect x="40" y="255" width="520" height="48" fill="#FFFFFF" stroke="{border}" rx="6"/>
  <text x="60" y="284" font-family="system-ui, sans-serif" font-size="11.5" fill="#475569">Statutory Due Date: <tspan font-weight="bold" fill="#1E293B">25th (manual) or last business day of following month (eFiling)</tspan></text>
</svg>"""


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_vat_question(
    subskill: str,
    title: str,
    prompt: str,
    correct: str,
    distractors: List[str],
    solution_steps: List[str],
    hints: List[str],
    seed: int,
    diagram_type: str = "rate",
    control_vals: Optional[Tuple[int, int, int]] = None,
    rate_vals: Optional[Tuple[int, int, int, str]] = None,
    recon_vals: Optional[Tuple[str, int, int, int]] = None,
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

    if diagram_type == "control" and control_vals is not None:
        svg_content = build_vat_control_account_flow_svg(control_vals[0], control_vals[1], control_vals[2], seed)
    elif diagram_type == "recon" and recon_vals is not None:
        svg_content = build_vat_reconciliation_schedule_svg(recon_vals[0], recon_vals[1], recon_vals[2], recon_vals[3], seed)
    elif rate_vals is not None:
        svg_content = build_vat_rate_breakdown_pie_svg(rate_vals[0], rate_vals[1], rate_vals[2], rate_vals[3], seed)
    else:
        svg_content = build_vat_rate_breakdown_pie_svg(100_000, 15_000, 115_000, "Standard Supply", seed)

    steps_text = "\n".join(f"{i + 1}. {s}" for i, s in enumerate(solution_steps))

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Value added tax",
        "grade": "12",
        "subject": "Accounting",
        "term": 4,
        "caps_weight_percent": 10,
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
                {"step": "Identification of VAT principle, rate, or category", "marks": 2},
                {"step": "Calculation of VAT portion, exclusive/inclusive amounts, or ledger entry", "marks": 2},
                {"step": "Final net VAT payable/refundable determination or management conclusion", "marks": 1},
            ],
        },
        "hints": hints[:3],
        "diagram_spec": {
            "kind": "inline_svg",
            "diagram_role": "context",
            "diagram_type": f"vat_{diagram_type}",
            "diagram_id": f"diagram_{subskill}_{seed}",
            "seed_variant": seed,
            "svg": svg_content,
        },
        "misconception_tags": misconception_tags or ["vat_calculation_and_recording"],
        "accounting_format": {
            "modality": "vat_reconciliation_schedule",
            "requires_t_account": True,
            "requires_ledger": True,
            "currency": "ZAR",
        },
    }

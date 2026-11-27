"""Grade 12 Accounting Term 4 Topic 16: Disposal of Tangible Assets.
Common formatting helpers, question factory, and dynamic seed-varied vector SVG diagram generators.

Completely compliant with the 6-Pillar Generator Contract and Zero-Meta-Curriculum Law.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


def fmt_curr(val: float | int) -> str:
    """Format currency in South African convention with non-breaking space for thousands."""
    rounded = int(round(val))
    if rounded < 0:
        return f"-R{abs(rounded):,}".replace(",", " ")
    return f"R{rounded:,}".replace(",", " ")


def fmt_num(val: float | int, decimals: int = 0) -> str:
    """Format numeric quantity."""
    if decimals == 0:
        return f"{int(round(val)):,}".replace(",", " ")
    s = f"{val:,.{decimals}f}".replace(",", " ")
    return s.replace(".", ",")


def fmt_pct(val: float | int, decimals: int = 1) -> str:
    """Format percentage with South African comma."""
    if decimals == 0 or (isinstance(val, float) and val.is_integer()):
        return f"{int(round(val))}%"
    s = f"{val:.{decimals}f}".replace(".", ",")
    return f"{s}%"


def make_disposal_question(
    subskill_id: str,
    title: str,
    question_text: str,
    diagram_spec: Optional[Dict[str, Any]],
    solution_steps: List[str],
    final_answer: str,
    marks: int,
    hints: List[str],
    misconception_tags: List[str],
    seed: int,
    mode: str = "compound",
    suggested_duration_mins: int = 5,
    extra_props: Optional[Dict[str, Any]] = None,
) -> Dict[str, Any]:
    """Assembles a standard 6-pillar compliant question payload."""
    payload: Dict[str, Any] = {
        "id": f"g12_acct_disposal_{subskill_id}_{seed}",
        "topic": "Disposal of tangible assets",
        "subskill": subskill_id,
        "mode": mode,
        "term": 4,
        "caps_weight_percent": 15,
        "suggested_duration_mins": suggested_duration_mins,
        "title": title,
        "question_text": question_text,
        "instruction": "Study the asset records and answer the questions according to South African National Curriculum Standards.",
        "marking_schema": {
            "total_marks": marks,
            "steps": solution_steps,
            "final_answer": final_answer,
        },
        "solution_steps": solution_steps,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "seed": seed,
    }

    if diagram_spec:
        payload["diagram_spec"] = diagram_spec

    if extra_props:
        payload.update(extra_props)

    return payload


# --------------------------------------------------------------------------- #
# Dynamic Seed-Varied Vector SVG Builders (Surface 1 / Static 2D Figures)     #
# --------------------------------------------------------------------------- #

def build_asset_disposal_flow_svg(
    cost_price: int,
    accum_deprec: int,
    proceeds: int,
    profit_or_loss: int,
    is_profit: bool,
    title: str = "Asset Disposal 5-Step Accounting Cycle",
) -> Dict[str, Any]:
    """Renders a publication-grade SVG flow diagram of the 5-step Asset Disposal procedure."""
    carrying_val = cost_price - accum_deprec
    res_label = "Profit on Sale" if is_profit else "Loss on Sale"
    res_color = "#059669" if is_profit else "#DC2626"
    res_sign = "+" if is_profit else "-"

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="280" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="320" fill="#FFFFFF"/>',
        f'<text x="300" y="24" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        # Step 1 Box (Pro-rata Depr)
        f'<rect x="25" y="50" width="165" height="75" rx="6" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>',
        f'<text x="107" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#1D4ED8">Step 1: Pro-Rata Depr.</text>',
        f'<text x="107" y="90" font-size="10" text-anchor="middle" fill="#1E293B">Dr Depreciation</text>',
        f'<text x="107" y="108" font-size="10" text-anchor="middle" fill="#1E293B">Cr Accum. Depr.</text>',
        # Arrow 1->2
        f'<path d="M 190 87 L 220 87" stroke="#64748B" stroke-width="2" marker-end="url(#arrow)" fill="none"/>',
        # Step 2 Box (Cost Transfer)
        f'<rect x="220" y="50" width="165" height="75" rx="6" fill="#F5F3FF" stroke="#8B5CF6" stroke-width="1.5"/>',
        f'<text x="302" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#6D28D9">Step 2: Transfer Cost</text>',
        f'<text x="302" y="90" font-size="10" text-anchor="middle" fill="#1E293B">Dr Asset Disposal: R{cost_price:,}</text>',
        f'<text x="302" y="108" font-size="10" text-anchor="middle" fill="#1E293B">Cr Asset Account</text>',
        # Arrow 2->3
        f'<path d="M 385 87 L 415 87" stroke="#64748B" stroke-width="2" fill="none"/>',
        # Step 3 Box (Accum Depr Transfer)
        f'<rect x="415" y="50" width="165" height="75" rx="6" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.5"/>',
        f'<text x="497" y="70" font-size="11" font-weight="700" text-anchor="middle" fill="#B45309">Step 3: Transfer Acc. Depr.</text>',
        f'<text x="497" y="90" font-size="10" text-anchor="middle" fill="#1E293B">Dr Accum. Depr: R{accum_deprec:,}</text>',
        f'<text x="497" y="108" font-size="10" text-anchor="middle" fill="#1E293B">Cr Asset Disposal</text>',
        # Arrow down from step 3 to step 4
        f'<path d="M 497 125 L 497 165 L 385 165" stroke="#64748B" stroke-width="2" fill="none"/>',
        # Step 4 Box (Proceeds)
        f'<rect x="220" y="145" width="165" height="80" rx="6" fill="#ECFDF5" stroke="#10B981" stroke-width="1.5"/>',
        f'<text x="302" y="165" font-size="11" font-weight="700" text-anchor="middle" fill="#047857">Step 4: Record Proceeds</text>',
        f'<text x="302" y="185" font-size="10" text-anchor="middle" fill="#1E293B">Dr Bank / Debtors: R{proceeds:,}</text>',
        f'<text x="302" y="205" font-size="10" text-anchor="middle" fill="#1E293B">Cr Asset Disposal</text>',
        # Arrow 4->5
        f'<path d="M 220 185 L 190 185" stroke="#64748B" stroke-width="2" fill="none"/>',
        # Step 5 Box (Profit/Loss Result)
        f'<rect x="25" y="145" width="165" height="80" rx="6" fill="#FFF1F2" stroke="{res_color}" stroke-width="1.5"/>',
        f'<text x="107" y="165" font-size="11" font-weight="700" text-anchor="middle" fill="{res_color}">Step 5: {res_label}</text>',
        f'<text x="107" y="185" font-size="10" text-anchor="middle" fill="#1E293B">Carrying Val: R{carrying_val:,}</text>',
        f'<text x="107" y="205" font-size="10" font-weight="700" text-anchor="middle" fill="{res_color}">{res_label}: {res_sign}R{profit_or_loss:,}</text>',
        # Bottom Summary Banner
        f'<rect x="25" y="245" width="555" height="50" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>',
        f'<text x="300" y="266" font-size="11" font-weight="600" text-anchor="middle" fill="#334155">Cost: R{cost_price:,} − Accum Depr: R{accum_deprec:,} = Carrying Value: R{carrying_val:,}</text>',
        f'<text x="300" y="284" font-size="11" font-weight="700" text-anchor="middle" fill="{res_color}">Proceeds: R{proceeds:,} ⇒ {res_label}: R{profit_or_loss:,}</text>',
        f'</svg>',
    ]

    raw_svg = "".join(svg_parts)
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 320,
        "seed_entropy": abs(hash(title)) % 10000,
        "caption": title,
    }


def build_accumulated_depreciation_timeline_svg(
    cost_price: int,
    deprec_years: List[tuple[str, int, int]],  # [(Year_label, annual_depr, accum_depr)]
    selling_price: int,
    title: str = "Asset Depreciation & Carrying Value Lifecycle",
) -> Dict[str, Any]:
    """Renders a publication-grade SVG chart tracking carrying value deterioration until disposal."""
    num_pts = len(deprec_years)
    ox, oy = 75, 230
    plot_w, plot_h = 480, 160

    max_cost = cost_price * 1.05

    def get_coords(idx: int, val: float) -> tuple[float, float]:
        cx = ox + (idx / max(num_pts - 1, 1)) * plot_w
        cy = oy - (val / max_cost) * plot_h
        return cx, cy

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="100%" height="270" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="300" fill="#FFFFFF"/>',
        f'<text x="300" y="24" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        # Axes
        f'<line x1="{ox}" y1="{oy}" x2="{ox + plot_w + 15}" y2="{oy}" stroke="#64748B" stroke-width="2"/>',
        f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - plot_h - 15}" stroke="#64748B" stroke-width="2"/>',
        f'<text x="{ox + plot_w + 10}" y="{oy + 20}" font-size="10" font-weight="600" text-anchor="end" fill="#64748B">Time (Financial Years)</text>',
        f'<text x="{ox - 8}" y="{oy - plot_h - 6}" font-size="10" font-weight="600" text-anchor="end" fill="#64748B">Rand (R)</text>',
        # Cost ceiling line
        f'<line x1="{ox}" y1="{oy - plot_h}" x2="{ox + plot_w}" y2="{oy - plot_h}" stroke="#94A3B8" stroke-width="1" stroke-dasharray="4,4"/>',
        f'<text x="{ox + 10}" y="{oy - plot_h - 5}" font-size="10" font-weight="600" fill="#64748B">Original Cost: R{cost_price:,}</text>',
    ]

    # Carrying value line
    path_cv = []
    final_cv = 0
    final_x, final_y = 0, 0
    for i, (yr, ann, acc) in enumerate(deprec_years):
        cv = cost_price - acc
        final_cv = cv
        cx, cy = get_coords(i, cv)
        if i == len(deprec_years) - 1:
            final_x, final_y = cx, cy
        if i == 0:
            path_cv.append(f"M {cx:.1f} {cy:.1f}")
        else:
            path_cv.append(f"L {cx:.1f} {cy:.1f}")

        svg_parts.extend([
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="#2563EB"/>',
            f'<text x="{cx:.1f}" y="{cy - 8:.1f}" font-size="9" font-weight="600" text-anchor="middle" fill="#1E293B">CV: R{cv:,}</text>',
            f'<text x="{cx:.1f}" y="{oy + 16:.1f}" font-size="9" font-weight="500" text-anchor="middle" fill="#64748B">{yr}</text>',
        ])

    svg_parts.append(f'<path d="{" ".join(path_cv)}" fill="none" stroke="#2563EB" stroke-width="2.5"/>')

    # Disposal marker
    is_profit = selling_price >= final_cv
    diff = abs(selling_price - final_cv)
    m_color = "#059669" if is_profit else "#DC2626"
    m_label = "Profit" if is_profit else "Loss"
    sp_cx, sp_cy = get_coords(num_pts - 1, selling_price)

    svg_parts.extend([
        f'<circle cx="{sp_cx:.1f}" cy="{sp_cy:.1f}" r="5" fill="{m_color}" stroke="#FFFFFF" stroke-width="1.5"/>',
        f'<line x1="{final_x:.1f}" y1="{final_y:.1f}" x2="{sp_cx:.1f}" y2="{sp_cy:.1f}" stroke="{m_color}" stroke-width="2" stroke-dasharray="3,2"/>',
        f'<text x="{sp_cx - 10:.1f}" y="{sp_cy - 8:.1f}" font-size="10" font-weight="700" text-anchor="end" fill="{m_color}">Sold: R{selling_price:,} ({m_label}: R{diff:,})</text>',
        f'</svg>',
    ])

    raw_svg = "".join(svg_parts)
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": abs(hash(title)) % 10000,
        "caption": title,
    }


def build_asset_register_card_svg(
    asset_name: str,
    asset_id: str,
    cost_price: int,
    deprec_rate_str: str,
    rows: List[tuple[str, int, int, int]],  # [(Period, Annual, Accum, Carrying)]
    title: str = "Fixed Asset Register Ledger Card",
) -> Dict[str, Any]:
    """Renders a publication-grade SVG table mimicking an authentic South African Asset Register card."""
    card_w = 560
    start_x = 20
    start_y = 45

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="100%" height="270" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="300" fill="#FFFFFF"/>',
        f'<text x="300" y="24" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        # Card container
        f'<rect x="{start_x}" y="{start_y}" width="{card_w}" height="240" rx="6" fill="#F8FAFC" stroke="#CBD5E1" stroke-width="1.5"/>',
        # Header info
        f'<rect x="{start_x}" y="{start_y}" width="{card_w}" height="45" fill="#EEF2F6" rx="6"/>',
        f'<text x="{start_x + 15}" y="{start_y + 18}" font-size="11" font-weight="700" fill="#1E293B">Asset: {asset_name} ({asset_id})</text>',
        f'<text x="{start_x + 15}" y="{start_y + 35}" font-size="10" font-weight="500" fill="#475569">Cost Price: R{cost_price:,} | Depr Policy: {deprec_rate_str}</text>',
        # Table Header
        f'<rect x="{start_x}" y="{start_y + 45}" width="{card_w}" height="28" fill="#E2E8F0"/>',
        f'<text x="{start_x + 15}" y="{start_y + 63}" font-size="10" font-weight="700" fill="#334155">Financial Period</text>',
        f'<text x="{start_x + 160}" y="{start_y + 63}" font-size="10" font-weight="700" fill="#334155">Depreciation (R)</text>',
        f'<text x="{start_x + 300}" y="{start_y + 63}" font-size="10" font-weight="700" fill="#334155">Accum. Depr (R)</text>',
        f'<text x="{start_x + 440}" y="{start_y + 63}" font-size="10" font-weight="700" fill="#334155">Carrying Value (R)</text>',
    ]

    row_y = start_y + 73
    for i, (period, ann, acc, cv) in enumerate(rows[:5]):
        bg = "#FFFFFF" if i % 2 == 0 else "#F8FAFC"
        svg_parts.extend([
            f'<rect x="{start_x}" y="{row_y}" width="{card_w}" height="28" fill="{bg}"/>',
            f'<text x="{start_x + 15}" y="{row_y + 18}" font-size="10" fill="#1E293B">{period}</text>',
            f'<text x="{start_x + 160}" y="{row_y + 18}" font-size="10" fill="#1E293B">R{ann:,}</text>',
            f'<text x="{start_x + 300}" y="{row_y + 18}" font-size="10" fill="#1E293B">R{acc:,}</text>',
            f'<text x="{start_x + 440}" y="{row_y + 18}" font-size="10" font-weight="600" fill="#2563EB">R{cv:,}</text>',
            f'<line x1="{start_x}" y1="{row_y + 28}" x2="{start_x + card_w}" y2="{row_y + 28}" stroke="#E2E8F0" stroke-width="1"/>',
        ])
        row_y += 28

    svg_parts.append('</svg>')
    raw_svg = "".join(svg_parts)
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": abs(hash(title)) % 10000,
        "caption": title,
    }

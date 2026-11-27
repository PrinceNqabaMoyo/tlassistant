"""Grade 12 Accounting Term 3 Topic 14: Manufacturing / Cost Accounting.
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


def make_cost_accounting_question(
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
        "id": f"g12_acct_cost_{subskill_id}_{seed}",
        "topic": "Manufacturing",
        "subskill": subskill_id,
        "mode": mode,
        "term": 3,
        "caps_weight_percent": 20,
        "suggested_duration_mins": suggested_duration_mins,
        "title": title,
        "question_text": question_text,
        "instruction": "Study the manufacturing records and answer the question according to standard CAPS guidelines.",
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

def build_production_cost_waterfall_svg(
    direct_materials: int,
    direct_labour: int,
    factory_overheads: int,
    wip_beginning: int,
    wip_ending: int,
    title: str = "Production Cost Breakdown Waterfall",
) -> str:
    """Renders a publication-grade SVG waterfall chart showing manufacturing cost accumulation."""
    prime_cost = direct_materials + direct_labour
    tmc = prime_cost + factory_overheads
    wip_adj = wip_beginning - wip_ending
    tcpfg = tmc + wip_adj

    max_val = max(tcpfg, tmc, prime_cost, 1)

    # 6 columns: DM, DL, Prime, FOH, TMC, TCPFG
    col_w = 75
    gap = 18
    chart_h = 190
    base_y = 230
    start_x = 40

    bars_data = [
        ("Direct Mat.", direct_materials, "#2563EB"),
        ("Direct Lab.", direct_labour, "#10B981"),
        ("Prime Cost", prime_cost, "#6366F1"),
        ("Factory OH", factory_overheads, "#8B5CF6"),
        ("Tot Mfg Cost", tmc, "#F59E0B"),
        ("Finished Gds", tcpfg, "#059669"),
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="100%" height="260" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="300" fill="#FFFFFF"/>',
        f'<text x="300" y="28" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        f'<line x1="30" y1="{base_y}" x2="570" y2="{base_y}" stroke="#94A3B8" stroke-width="1.5"/>',
    ]

    for i, (label, val, color) in enumerate(bars_data):
        bx = start_x + i * (col_w + gap)
        bh = max(10, int((val / max_val) * chart_h))
        by = base_y - bh

        val_label = f"R{val // 1000}k" if val >= 1000 else f"R{val}"
        svg_parts.extend([
            f'<rect x="{bx}" y="{by}" width="{col_w}" height="{bh}" fill="{color}" rx="4" />',
            f'<text x="{bx + col_w / 2}" y="{by - 6}" font-size="11" font-weight="600" text-anchor="middle" fill="#0F172A">{val_label}</text>',
            f'<text x="{bx + col_w / 2}" y="{base_y + 18}" font-size="10" font-weight="500" text-anchor="middle" fill="#475569">{label}</text>',
        ])

    # WIP indicator note
    wip_sign = "+" if wip_adj >= 0 else "-"
    svg_parts.extend([
        f'<text x="300" y="{base_y + 44}" font-size="11" font-weight="600" text-anchor="middle" fill="#334155">WIP Adj: {wip_sign}R{abs(wip_adj):,} (Beg: R{wip_beginning:,} | End: R{wip_ending:,})</text>',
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


def build_break_even_analysis_svg(
    fixed_costs: int,
    variable_cost_per_unit: float,
    selling_price_per_unit: float,
    break_even_units: int,
    current_production: int,
    title: str = "Break-Even Point & Margin of Safety Chart",
) -> str:
    """Renders a publication-grade SVG 2D coordinate break-even analysis chart."""
    max_q = max(int(break_even_units * 1.5), int(current_production * 1.3), 100)
    max_rev = max_q * selling_price_per_unit
    max_cost = fixed_costs + (max_q * variable_cost_per_unit)
    y_max_val = max(max_rev, max_cost, 1)

    ox, oy = 80, 240
    plot_w, plot_h = 470, 180

    def get_coords(q: float, rand_val: float) -> tuple[float, float]:
        cx = ox + (q / max_q) * plot_w
        cy = oy - (rand_val / y_max_val) * plot_h
        return cx, cy

    # Coordinates
    fc_x0, fc_y0 = get_coords(0, fixed_costs)
    fc_x1, fc_y1 = get_coords(max_q, fixed_costs)

    tc_x0, tc_y0 = get_coords(0, fixed_costs)
    tc_x1, tc_y1 = get_coords(max_q, max_cost)

    tr_x0, tr_y0 = get_coords(0, 0)
    tr_x1, tr_y1 = get_coords(max_q, max_rev)

    bep_x, bep_y = get_coords(break_even_units, break_even_units * selling_price_per_unit)
    act_x, _ = get_coords(current_production, 0)

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="280" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="320" fill="#FFFFFF"/>',
        f'<text x="300" y="24" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        # Axes
        f'<line x1="{ox}" y1="{oy}" x2="{ox + plot_w + 20}" y2="{oy}" stroke="#475569" stroke-width="2"/>',
        f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - plot_h - 20}" stroke="#475569" stroke-width="2"/>',
        f'<text x="{ox + plot_w + 10}" y="{oy + 22}" font-size="11" font-weight="600" text-anchor="end" fill="#475569">Production Volume (Units)</text>',
        f'<text x="{ox - 10}" y="{oy - plot_h - 10}" font-size="11" font-weight="600" text-anchor="end" fill="#475569">Rands (R)</text>',
        # Fixed Cost line (red dashed)
        f'<line x1="{fc_x0}" y1="{fc_y0}" x2="{fc_x1}" y2="{fc_y1}" stroke="#EF4444" stroke-width="2" stroke-dasharray="6,4"/>',
        f'<text x="{fc_x1 - 10}" y="{fc_y1 - 6}" font-size="10" font-weight="600" fill="#EF4444">Total Fixed Costs (R{fixed_costs:,})</text>',
        # Total Cost line (purple)
        f'<line x1="{tc_x0}" y1="{tc_y0}" x2="{tc_x1}" y2="{tc_y1}" stroke="#8B5CF6" stroke-width="2.5"/>',
        f'<text x="{tc_x1 - 10}" y="{tc_y1 - 6}" font-size="10" font-weight="600" fill="#8B5CF6">Total Costs (TC)</text>',
        # Total Revenue line (green)
        f'<line x1="{tr_x0}" y1="{tr_y0}" x2="{tr_x1}" y2="{tr_y1}" stroke="#10B981" stroke-width="2.5"/>',
        f'<text x="{tr_x1 - 10}" y="{tr_y1 - 6}" font-size="10" font-weight="600" fill="#10B981">Total Revenue (TR)</text>',
        # BEP point & drop lines
        f'<line x1="{bep_x}" y1="{bep_y}" x2="{bep_x}" y2="{oy}" stroke="#3B82F6" stroke-width="1.5" stroke-dasharray="4,3"/>',
        f'<circle cx="{bep_x}" cy="{bep_y}" r="5" fill="#3B82F6" stroke="#1D4ED8" stroke-width="2"/>',
        f'<text x="{bep_x}" y="{bep_y - 12}" font-size="11" font-weight="700" text-anchor="middle" fill="#1D4ED8">BEP: {break_even_units:,} units</text>',
    ]

    # Actual production & Margin of Safety
    if current_production > break_even_units:
        mos = current_production - break_even_units
        svg_parts.extend([
            f'<line x1="{act_x}" y1="{oy - plot_h}" x2="{act_x}" y2="{oy}" stroke="#059669" stroke-width="1.5" stroke-dasharray="4,3"/>',
            f'<rect x="{bep_x}" y="{oy + 8}" width="{act_x - bep_x}" height="14" fill="#A7F3D0" opacity="0.8" rx="2"/>',
            f'<text x="{(bep_x + act_x) / 2}" y="{oy + 19}" font-size="10" font-weight="700" text-anchor="middle" fill="#065F46">Margin of Safety: {mos:,} units</text>',
            f'<text x="{act_x}" y="{oy + 38}" font-size="10" font-weight="600" text-anchor="middle" fill="#059669">Actual: {current_production:,}</text>',
        ])
    else:
        svg_parts.append(
            f'<text x="{act_x}" y="{oy + 22}" font-size="10" font-weight="600" text-anchor="middle" fill="#DC2626">Actual: {current_production:,} (Operating at Loss)</text>'
        )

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


def build_unit_cost_volume_curve_svg(
    fixed_costs: int,
    variable_cost_per_unit: float,
    volumes: List[int],
    title: str = "Economies of Scale & Unit Cost Dilution Curve",
) -> str:
    """Renders a publication-grade SVG showing how fixed cost per unit dilutes as volume increases."""
    max_q = max(volumes[-1], 100)
    # Unit costs at volumes
    unit_costs = [(q, variable_cost_per_unit + (fixed_costs / q)) for q in volumes]
    max_uc = max(uc[1] for uc in unit_costs)
    min_uc = variable_cost_per_unit

    ox, oy = 80, 240
    plot_w, plot_h = 470, 180

    def get_coords(q: float, uc: float) -> tuple[float, float]:
        cx = ox + (q / max_q) * plot_w
        cy = oy - ((uc - min_uc * 0.7) / (max_uc * 1.15 - min_uc * 0.7)) * plot_h
        return cx, cy

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="280" style="background:#FFFFFF; font-family:system-ui, -apple-system, sans-serif;">',
        f'<rect width="600" height="320" fill="#FFFFFF"/>',
        f'<text x="300" y="24" font-size="14" font-weight="700" text-anchor="middle" fill="#1E293B">{title}</text>',
        # Axes
        f'<line x1="{ox}" y1="{oy}" x2="{ox + plot_w + 20}" y2="{oy}" stroke="#475569" stroke-width="2"/>',
        f'<line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy - plot_h - 20}" stroke="#475569" stroke-width="2"/>',
        f'<text x="{ox + plot_w + 10}" y="{oy + 22}" font-size="11" font-weight="600" text-anchor="end" fill="#475569">Production Output (Units)</text>',
        f'<text x="{ox - 10}" y="{oy - plot_h - 10}" font-size="11" font-weight="600" text-anchor="end" fill="#475569">Unit Cost (R)</text>',
    ]

    # Baseline: Variable cost per unit asymptote
    vc_x0, vc_y0 = get_coords(0, variable_cost_per_unit)
    vc_x1, vc_y1 = get_coords(max_q, variable_cost_per_unit)
    svg_parts.extend([
        f'<line x1="{ox}" y1="{vc_y0}" x2="{vc_x1}" y2="{vc_y1}" stroke="#10B981" stroke-width="2" stroke-dasharray="5,4"/>',
        f'<text x="{vc_x1 - 10}" y="{vc_y1 - 6}" font-size="10" font-weight="600" fill="#10B981">Variable Cost Floor: R{variable_cost_per_unit:.2f}/u</text>',
    ])

    # Plot points and connecting curve
    path_d = []
    for i, (q, uc) in enumerate(unit_costs):
        cx, cy = get_coords(q, uc)
        if i == 0:
            path_d.append(f"M {cx:.1f} {cy:.1f}")
        else:
            path_d.append(f"L {cx:.1f} {cy:.1f}")

        svg_parts.extend([
            f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="4" fill="#2563EB" />',
            f'<text x="{cx:.1f}" y="{cy - 8:.1f}" font-size="9" font-weight="600" text-anchor="middle" fill="#1E293B">R{uc:.1f}</text>',
            f'<text x="{cx:.1f}" y="{oy + 16:.1f}" font-size="9" font-weight="500" text-anchor="middle" fill="#64748B">{q:,}</text>',
        ])

    svg_parts.extend([
        f'<path d="{" ".join(path_d)}" fill="none" stroke="#2563EB" stroke-width="2.5" />',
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

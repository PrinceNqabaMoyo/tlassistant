"""Common utilities, context builders, and vector SVG diagram generators
for Grade 10 Accounting: Cost Accounting (Introductory Manufacturing Concepts).
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 3/01. Cost accounting.md
(Via Afrika Grade 10 Accounting, Term 3 Topic 2).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.sole_trader.names import pick_person_names


def format_rand(amount: float | int) -> str:
    """Formats monetary amounts into authentic South African notation."""
    if isinstance(amount, float) and not amount.is_integer():
        integer_part = int(amount)
        decimal_part = int(round((amount - integer_part) * 100))
        int_str = f"{integer_part:,}".replace(",", " ")
        return f"R{int_str},{decimal_part:02d}"
    int_amount = int(amount)
    int_str = f"{int_amount:,}".replace(",", " ")
    return f"R{int_str}"


def build_cost_scenario_context(rng: random.Random) -> Dict[str, Any]:
    """Generates an authentic South African manufacturing scenario context."""
    enterprises = [
        ("Mzansi Schoolwear Manufacturers", "school blazers", "poly-viscose fabric", "buttons & thread", "tailoring cut & sew"),
        ("Karoo Leather Craft", "leather work boots", "tanned cowhide leather", "waxed thread & eyelets", "leather cutting & stitching"),
        ("Ndlovu Timber Works", "pine study desks", "timber pine planks", "screws & wood glue", "sawing, planing & assembly"),
        ("Ubuntu Canvas & Tent Works", "camping tents", "heavy-duty ripstop canvas", "zips & eyelet grommets", "cutting & industrial stitching"),
        ("Highveld Metal Artisans", "burglar security gates", "square steel tubing", "welding rods & primer paint", "cutting, welding & grinding"),
        ("Thembi Designer Bags", "designer canvas bags", "printed cotton canvas", "handles & buckles", "cutting & bag assembly"),
        ("Beady Bags Manufacturers", "novelty fabric satchels", "denim fabric", "decorative beads & cotton", "cutting, embroidery & sewing"),
        ("Cape Protective Textiles", "industrial denim overalls", "denim twill material", "heavy thread & press studs", "stitching & seam reinforcing")
    ]
    biz, product, direct_mat, indirect_mat, process = rng.choice(enterprises)

    people = pick_person_names(r=rng, k=3)
    owner = people[0]
    supervisor = people[1]
    artisan = people[2]

    industrial_areas = [
        "Epping Industrial (Cape Town)", "Prospecton (Durban)", "Rosslyn (Pretoria)",
        "Chamdor (Krugersdorp)", "Deal Party (Gqeberha)", "Isithebe (Mandeni)",
        "Spartan (Kempton Park)", "Pietermaritzburg Industrial", "Polokwane Industrial",
        "Bloemfontein Industrial", "East London Industrial Park"
    ]
    location = rng.choice(industrial_areas)

    return {
        "business": biz,
        "product": product,
        "direct_material": direct_mat,
        "indirect_material": indirect_mat,
        "production_process": process,
        "owner": owner,
        "supervisor": supervisor,
        "artisan": artisan,
        "location": location,
    }


# ============================================================================
# Vector SVG Diagram Builders (inline_svg, diagram_role: context)
# ============================================================================

def build_manufacturing_cost_structure_svg(seed: int, active_tier: str = "Prime Cost") -> Dict[str, Any]:
    """Renders the statutory South African manufacturing cost hierarchy pyramid."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    tiers = [
        ("Prime Cost (Primary Cost)", "Direct Material + Direct Labour", "#2563EB", "Basic direct conversion costs"),
        ("Total Manufacturing Cost", "Prime Cost + Factory Overheads", "#0D9488", "Full cost to manufacture on factory floor"),
        ("Cost of Finished Goods", "Total Manufacturing Cost ± Work-in-Process (WIP)", "#D97706", "Inventory value ready for sale"),
        ("Total Enterprise Cost", "Production Cost + Admin + Selling & Distribution", "#DC2626", "Comprehensive period commercial cost"),
    ]

    tier_h = 42
    cards = []
    for i, (title, formula, base_col, note) in enumerate(tiers):
        y = 48 + i * (tier_h + 8)
        w = 600 - i * 40
        x = 30 + i * 20
        is_active = (active_tier.lower() in title.lower() or active_tier.lower() in formula.lower())
        border_col = accent if is_active else "#94A3B8"
        bg_col = "#EFF6FF" if is_active else "#F8FAFC"
        stroke_w = 3 if is_active else 1.5

        cards.append(f"""
        <g id="tier_{seed}_{i+1}">
            <rect x="{x}" y="{y}" width="{w}" height="{tier_h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
            <circle cx="{x+20}" cy="{y+tier_h/2}" r="10" fill="{base_col}"/>
            <text x="{x+20}" y="{y+tier_h/2+4}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i+1}</text>
            <text x="{x+42}" y="{y+19}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#0F172A">{title}</text>
            <text x="{x+42}" y="{y+34}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{base_col}">{formula}</text>
            <text x="{x+w-12}" y="{y+26}" font-family="Arial, sans-serif" font-size="9" fill="#64748B" text-anchor="end">{note}</text>
        </g>
        """)

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 260" width="100%" height="260">
        <defs>
            <linearGradient id="bg_cost_struct_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_cost_struct_{seed})" rx="8"/>
        <text x="24" y="28" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">Manufacturing Cost Hierarchy & Composition Architecture</text>
        <text x="510" y="28" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Framework Ref: MC-{seed}</text>
        {''.join(cards)}
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Manufacturing cost structure hierarchy showing Prime Cost, Manufacturing Cost, Finished Goods Cost, and Total Commercial Cost.",
        "active_tier": active_tier,
        "seed_variant": seed,
    }


def build_fixed_vs_variable_behavior_svg(seed: int, highlight_quadrant: str = "All") -> Dict[str, Any]:
    """Renders a 2x2 pedagogical graph matrix illustrating fixed vs variable cost behaviors."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 300" width="100%" height="300">
        <defs>
            <marker id="axis_arrow_{seed}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
                <polygon points="0 0, 6 3, 0 6" fill="#64748B"/>
            </marker>
            <linearGradient id="bg_cost_behav_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_cost_behav_{seed})" rx="8"/>
        <text x="20" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">Cost Behaviour Patterns: Total vs Per-Unit Analysis</text>
        <text x="520" y="24" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Behavior Batch: {seed}</text>

        <!-- Quadrant 1 (Top Left): Total Fixed Cost -->
        <g id="quad_tfc_{seed}" transform="translate(20, 35)">
            <rect width="295" height="115" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
            <text x="12" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0369A1">1. Total Fixed Cost (TFC)</text>
            <!-- Axes -->
            <line x1="35" y1="95" x2="275" y2="95" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <line x1="35" y1="95" x2="35" y2="28" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <!-- Flat Line -->
            <line x1="35" y1="58" x2="260" y2="58" stroke="#DC2626" stroke-width="2.5"/>
            <text x="200" y="52" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#DC2626">Constant Total</text>
            <text x="270" y="108" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="end">Volume</text>
            <text x="15" y="45" font-family="Arial, sans-serif" font-size="8" fill="#64748B">Cost</text>
        </g>

        <!-- Quadrant 2 (Top Right): Total Variable Cost -->
        <g id="quad_tvc_{seed}" transform="translate(345, 35)">
            <rect width="295" height="115" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
            <text x="12" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0D9488">2. Total Variable Cost (TVC)</text>
            <!-- Axes -->
            <line x1="35" y1="95" x2="275" y2="95" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <line x1="35" y1="95" x2="35" y2="28" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <!-- Sloped Line -->
            <line x1="35" y1="95" x2="255" y2="38" stroke="#059669" stroke-width="2.5"/>
            <text x="180" y="52" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#059669">Direct Linear Slope</text>
            <text x="270" y="108" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="end">Volume</text>
            <text x="15" y="45" font-family="Arial, sans-serif" font-size="8" fill="#64748B">Cost</text>
        </g>

        <!-- Quadrant 3 (Bottom Left): Fixed Cost Per Unit -->
        <g id="quad_fcpu_{seed}" transform="translate(20, 165)">
            <rect width="295" height="115" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
            <text x="12" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#7C3AED">3. Fixed Cost Per Unit (FC/unit)</text>
            <!-- Axes -->
            <line x1="35" y1="95" x2="275" y2="95" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <line x1="35" y1="95" x2="35" y2="28" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <!-- Hyperbolic Curve (Dilution) -->
            <path d="M 45 35 Q 75 80 255 88" stroke="#7C3AED" stroke-width="2.5" fill="none"/>
            <text x="130" y="60" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#7C3AED">Decreases per Unit (Dilution)</text>
            <text x="270" y="108" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="end">Volume</text>
            <text x="15" y="45" font-family="Arial, sans-serif" font-size="8" fill="#64748B">Cost</text>
        </g>

        <!-- Quadrant 4 (Bottom Right): Variable Cost Per Unit -->
        <g id="quad_vcpu_{seed}" transform="translate(345, 165)">
            <rect width="295" height="115" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
            <text x="12" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#D97706">4. Variable Cost Per Unit (VC/unit)</text>
            <!-- Axes -->
            <line x1="35" y1="95" x2="275" y2="95" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <line x1="35" y1="95" x2="35" y2="28" stroke="#64748B" stroke-width="1.5" marker-end="url(#axis_arrow_{seed})"/>
            <!-- Constant Horizontal Line -->
            <line x1="35" y1="62" x2="260" y2="62" stroke="#D97706" stroke-width="2.5"/>
            <text x="170" y="55" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#D97706">Constant per Unit</text>
            <text x="270" y="108" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="end">Volume</text>
            <text x="15" y="45" font-family="Arial, sans-serif" font-size="8" fill="#64748B">Cost</text>
        </g>
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "2 by 2 graph matrix showing behavior of Total Fixed Cost, Total Variable Cost, Fixed Cost Per Unit, and Variable Cost Per Unit as output changes.",
        "highlight_quadrant": highlight_quadrant,
        "seed_variant": seed,
    }


def build_cost_break_even_chart_svg(
    seed: int,
    bep_units: int = 500,
    bep_rand: int = 50000
) -> Dict[str, Any]:
    """Renders an authentic 2D Cost-Volume-Profit break-even graph."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 660 280" width="100%" height="280">
        <defs>
            <marker id="bep_arrow_{seed}" markerWidth="6" markerHeight="6" refX="5" refY="3" orient="auto">
                <polygon points="0 0, 6 3, 0 6" fill="#64748B"/>
            </marker>
            <linearGradient id="bg_bep_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_bep_{seed})" rx="8"/>
        <text x="24" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A">Cost-Volume-Profit (Break-Even) Model Chart</text>
        <text x="490" y="24" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Target BEP: {bep_units:,} units</text>

        <!-- Plot Area -->
        <g id="plot_{seed}" transform="translate(60, 40)">
            <!-- Axes -->
            <line x1="0" y1="200" x2="540" y2="200" stroke="#0F172A" stroke-width="2" marker-end="url(#bep_arrow_{seed})"/>
            <line x1="0" y1="200" x2="0" y2="10" stroke="#0F172A" stroke-width="2" marker-end="url(#bep_arrow_{seed})"/>
            <text x="535" y="218" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0F172A" text-anchor="end">Production Output (Units)</text>
            <text x="-10" y="10" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#0F172A" text-anchor="end">Rands (R)</text>

            <!-- Fixed Cost Baseline -->
            <line x1="0" y1="140" x2="500" y2="140" stroke="#DC2626" stroke-width="2" stroke-dasharray="4,4"/>
            <text x="505" y="144" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#DC2626">Fixed Costs</text>

            <!-- Loss Shaded Polygon -->
            <polygon points="0,140 250,90 0,200" fill="#FEE2E2" opacity="0.6"/>
            <text x="80" y="170" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#B91C1C">LOSS ZONE</text>

            <!-- Profit Shaded Polygon -->
            <polygon points="250,90 500,40 500,0" fill="#DCFCE7" opacity="0.6"/>
            <text x="360" y="55" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#15803D">PROFIT ZONE</text>

            <!-- Total Cost Line -->
            <line x1="0" y1="140" x2="500" y2="40" stroke="#2563EB" stroke-width="2.5"/>
            <text x="505" y="44" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#2563EB">Total Costs</text>

            <!-- Total Revenue Line -->
            <line x1="0" y1="200" x2="500" y2="0" stroke="#059669" stroke-width="2.5"/>
            <text x="505" y="8" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#059669">Total Revenue</text>

            <!-- Break Even Point Intersection (250, 90) -->
            <circle cx="250" cy="90" r="6" fill="#F59E0B" stroke="#0F172A" stroke-width="2"/>
            <line x1="250" y1="90" x2="250" y2="200" stroke="#64748B" stroke-dasharray="3,3"/>
            <line x1="250" y1="90" x2="0" y2="90" stroke="#64748B" stroke-dasharray="3,3"/>

            <text x="250" y="80" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="middle">Break-Even Point (BEP)</text>
            <text x="250" y="215" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A" text-anchor="middle">{bep_units:,} units</text>
            <text x="-5" y="93" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A" text-anchor="end">R{bep_rand:,}</text>
        </g>
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Cost-Volume-Profit break-even chart showing Fixed Cost baseline, Total Cost line, Total Revenue line, and Break-Even Point intersection.",
        "bep_units": bep_units,
        "bep_rand": bep_rand,
        "seed_variant": seed,
    }


def build_production_flow_stages_svg(seed: int, active_stage: str = "Factory Floor WIP") -> Dict[str, Any]:
    """Renders the 4-stage manufacturing physical and accounting inventory flow."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    stages = [
        ("Raw Materials", "Storeroom Inventory", "#2563EB", "Purchases & Bin Cards"),
        ("Factory Floor (WIP)", "Conversion Process", "#0D9488", "Direct Labour & Overheads"),
        ("Finished Goods", "Completed Stock Warehouse", "#D97706", "Valued at Unit Cost of Production"),
        ("Cost of Sales", "Customer Dispatch & Sale", "#059669", "Sold Units Matching Revenue"),
    ]

    card_w = 145
    card_h = 105
    gap = 18
    cards = []

    for i, (title, sub, base_col, desc) in enumerate(stages):
        x = 20 + i * (card_w + gap)
        y = 52
        is_active = (active_stage.lower() in title.lower() or active_stage.lower() in sub.lower())
        border_col = accent if is_active else "#CBD5E1"
        bg_col = "#EFF6FF" if is_active else "#F8FAFC"
        stroke_w = 3 if is_active else 1.5

        cards.append(f"""
        <g id="flow_card_{seed}_{i+1}">
            <rect x="{x}" y="{y}" width="{card_w}" height="{card_h}" rx="8" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
            <rect x="{x+10}" y="{y+10}" width="28" height="20" rx="4" fill="{base_col}"/>
            <text x="{x+24}" y="{y+24}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i+1}</text>
            <text x="{x+44}" y="{y+24}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0F172A">{title}</text>
            <text x="{x+10}" y="{y+52}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{base_col}">{sub}</text>
            <text x="{x+10}" y="{y+75}" font-family="Arial, sans-serif" font-size="9" fill="#475569">{desc}</text>
        </g>
        """)

        if i < len(stages) - 1:
            arrow_x = x + card_w + 2
            arrow_y = y + card_h / 2
            cards.append(f"""
            <line x1="{arrow_x}" y1="{arrow_y}" x2="{arrow_x + gap - 4}" y2="{arrow_y}" stroke="{accent}" stroke-width="2" marker-end="url(#flow_arrow_{seed})"/>
            """)

    svg_content = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 680 185" width="100%" height="185">
        <defs>
            <marker id="flow_arrow_{seed}" markerWidth="8" markerHeight="6" refX="7" refY="3" orient="auto">
                <polygon points="0 0, 8 3, 0 6" fill="{accent}"/>
            </marker>
            <linearGradient id="bg_flow_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
                <stop offset="0%" stop-color="#FFFFFF"/>
                <stop offset="100%" stop-color="#F8FAFC"/>
            </linearGradient>
        </defs>
        <rect width="100%" height="100%" fill="url(#bg_flow_{seed})" rx="8"/>
        <text x="20" y="30" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">Manufacturing Inventory & Process Flow Cycle</text>
        <text x="510" y="30" font-family="Arial, sans-serif" font-size="11" fill="{accent}">Production Batch: {seed}</text>
        {''.join(cards)}
    </svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg_content,
        "accessible_label": "Manufacturing process flow diagram showing transition from raw materials to WIP on factory floor to finished goods and cost of sales.",
        "active_stage": active_stage,
        "seed_variant": seed,
    }

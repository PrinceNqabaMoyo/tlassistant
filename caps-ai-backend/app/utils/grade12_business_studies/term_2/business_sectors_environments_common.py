"""Grade 12 Business Studies Term 2 Topic 5: Business sectors & their environments.
Common Scenarios Bank, 6-Pillar Contract Formatter, and Vector 2D SVG Visual Builders.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for Business Sectors & Environments
# ---------------------------------------------------------------------------

ENTERPRISE_SECTORS_BANK: List[Dict[str, Any]] = [
    {
        "company": "Marula Gold Mining & Beneficiation Ltd",
        "primary_division": "Underground gold ore extraction in Welkom, Free State",
        "secondary_division": "Gold smelting, assaying, and bullion refining refinery in Germiston",
        "tertiary_division": "Global bullion sales, export logistics, and treasury hedging desk",
        "director": "Themba Mthembu",
        "micro_challenge": "High employee turnover among underground rock-drill operators and aging hoist machinery",
        "market_challenge": "Intense competition from low-cost Australian gold producers and volatile supplier cyanide prices",
        "macro_challenge": "National power utility loadshedding and volatile rand-dollar exchange rates",
    },
    {
        "company": "Kowie Sugar Agro-Industrial Enterprise",
        "primary_division": "Sugarcane plantation farming in Nkwalini Valley, KwaZulu-Natal",
        "secondary_division": "Cane crushing, raw sugar milling, and ethanol distillation factory",
        "tertiary_division": "National wholesale distribution, industrial logistics, and retail brand packaging",
        "director": "Devan Govender",
        "micro_challenge": "Liquidity shortfalls during off-crop winter maintenance and outdated steam boiler systems",
        "market_challenge": "Import penetration by cheap subsidised Brazilian sugar and bargaining council wage disputes",
        "macro_challenge": "Severe provincial drought cycles and the implementation of the Health Promotion Levy (sugar tax)",
    },
    {
        "company": "Outeniqua Timber & Modular Housing Group",
        "primary_division": "Pine and eucalyptus commercial forestry harvesting in Knysna, Western Cape",
        "secondary_division": "Sawmilling, kiln timber drying, and prefabricated modular home manufacturing",
        "tertiary_division": "Architectural design advisory, retail building supply depots, and delivery fleet",
        "director": "Annemarie van Zyl",
        "micro_challenge": "Inadequate digital inventory systems causing production bottlenecks and timber warping",
        "market_challenge": "Aggressive retail price wars from hardware chain giants and intermediary commission demands",
        "macro_challenge": "High fuel price inflation increasing national haulage costs and strict NEMA environmental laws",
    },
    {
        "company": "Kalahari Cattle Ranching & Meat Packers Ltd",
        "primary_division": "Commercial beef cattle farming in Vryburg, North West",
        "secondary_division": "Abattoir processing, deboning, meat packaging, and cold-cut sausage production",
        "tertiary_division": "Refrigerated road transport, supermarket wholesale supply, and retail butcheries",
        "director": "Kabelo Molefe",
        "micro_challenge": "Lack of clear corporate communication between abattoir supervisors and farm managers",
        "market_challenge": "Supermarket chains demanding 90-day deferred payment terms and shifting consumer vegan trends",
        "macro_challenge": "Outbreaks of foot-and-mouth disease triggering regional movement bans and high interest rates",
    },
    {
        "company": "Saldanha Marine Harvest & Canning Corp",
        "primary_division": "Deep-sea pelagic pilchard and anchovy commercial fishing along the West Coast",
        "secondary_division": "Fish canning, fishmeal processing, and Omega-3 oil extraction plants",
        "tertiary_division": "Domestic supermarket distribution, international export shipping, and marketing campaigns",
        "director": "Francois le Roux",
        "micro_challenge": "High absenteeism during stormy winter seasons and mechanical canning line breakdown",
        "market_challenge": "Foreign canned sardine dumping from Southeast Asian fisheries and retail listing fee hikes",
        "macro_challenge": "Strict Department of Forestry, Fisheries and the Environment (DFFE) annual total catch quotas",
    },
    {
        "company": "Baobab Organics & Essential Oils Ltd",
        "primary_division": "Wild harvesting of baobab seed pods and marula fruit by rural Limpopo cooperatives",
        "secondary_division": "Cold-press oil extraction, filtration, cosmetic formulation, and bottling facility",
        "tertiary_division": "High-end skincare boutiques, international e-commerce export portal, and spa distribution",
        "director": "Thandiwe Ndlovu",
        "micro_challenge": "Cash flow constraints when buying seasonal raw crops upfront from rural harvesters",
        "market_challenge": "Counterfeit cosmetics appearing in informal markets and high e-commerce courier rates",
        "macro_challenge": "Stringent Nagoya Protocol biodiversity bioprospecting regulations and currency volatility",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_three_sectors_three_environments_matrix_svg(
    active_cell: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG 3x3 matrix showing Primary, Secondary, Tertiary
    sectors mapped against Micro, Market, and Macro environments with extent of control badges.
    """
    seed_val = seed if seed is not None else 101
    rng = random.Random(seed_val)
    matrix_token = f"SEC-{seed_val % 10000:04d}"

    sectors = ["Primary (Extraction)", "Secondary (Manufacturing)", "Tertiary (Services)"]
    envs = [
        {"name": "Micro Environment", "ctrl": "Full Control", "badge_bg": "#15803D", "badge_col": "#DCFCE7"},
        {"name": "Market Environment", "ctrl": "Limited Control", "badge_bg": "#D97706", "badge_col": "#FEF3C7"},
        {"name": "Macro Environment", "ctrl": "Zero Control", "badge_bg": "#B91C1C", "badge_col": "#FEE2E2"},
    ]

    cells_svg = []
    x_start = 150
    col_w = 135
    y_start = 120
    row_h = 90

    # Draw Column Headers (Environments)
    col_headers_svg = []
    for j, env in enumerate(envs):
        x = x_start + j * (col_w + 8)
        col_headers_svg.append(f"""
        <rect x="{x}" y="70" width="{col_w}" height="42" rx="6" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1"/>
        <text x="{x + col_w//2}" y="88" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="middle">{env['name']}</text>
        <rect x="{x + 18}" y="95" width="{col_w - 36}" height="14" rx="4" fill="{env['badge_bg']}"/>
        <text x="{x + col_w//2}" y="105" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="{env['badge_col']}" text-anchor="middle">{env['ctrl']}</text>
        """)

    # Draw Matrix Rows and Cells
    for i, sec in enumerate(sectors):
        y = y_start + i * (row_h + 8)
        # Row Header
        col_headers_svg.append(f"""
        <rect x="20" y="{y}" width="120" height="{row_h}" rx="6" fill="#1E293B"/>
        <text x="80" y="{y + row_h//2 - 6}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{sec.split()[0]}</text>
        <text x="80" y="{y + row_h//2 + 10}" font-family="Arial, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">{sec.split()[1]}</text>
        """)

        for j, env in enumerate(envs):
            x = x_start + j * (col_w + 8)
            cell_id = f"s{i+1}_e{j+1}"
            is_active = bool(active_cell and cell_id in active_cell.lower())
            bg = "#EFF6FF" if is_active else "#FFFFFF"
            border = "#2563EB" if is_active else "#E2E8F0"
            b_width = "2.5" if is_active else "1"

            # Sample dynamic text
            sample_texts = [
                ["Mine safety rules", "Union wage talks", "Mining charter laws"],
                ["Plant machinery", "Steel supplier costs", "Electricity loadshedding"],
                ["Staff customer care", "Competitor price wars", "Consumer interest rates"],
            ]
            t = sample_texts[i][j]

            cells_svg.append(f"""
            <rect x="{x}" y="{y}" width="{col_w}" height="{row_h}" rx="6" fill="{bg}" stroke="{border}" stroke-width="{b_width}"/>
            <circle cx="{x + 14}" cy="{y + 16}" r="7" fill="{env['badge_bg']}"/>
            <text x="{x + 28}" y="{y + 20}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#1E293B">S{i+1} x E{j+1}</text>
            <text x="{x + 12}" y="{y + 45}" font-family="Arial, sans-serif" font-size="9.5" fill="#475569">{t.split()[0]} {t.split()[1] if len(t.split())>1 else ''}</text>
            <text x="{x + 12}" y="{y + 60}" font-family="Arial, sans-serif" font-size="9.5" fill="#475569">{' '.join(t.split()[2:]) if len(t.split())>2 else 'Dynamics'}</text>
            <text x="{x + 12}" y="{y + 78}" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="{env['badge_bg']}">{env['ctrl']}</text>
            """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <linearGradient id="headerGradMatrix" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0F172A"/>
            <stop offset="100%" stop-color="#1E3A8A"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradMatrix)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">BUSINESS SECTORS &amp; ENVIRONMENTS 3x3 MATRIX</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#93C5FD">Sectoral Operations Mapped Against Environmental Control Regimes ({matrix_token})</text>
    
    <!-- Column Headers -->
    {''.join(col_headers_svg)}
    
    <!-- Matrix Grid Cells -->
    {''.join(cells_svg)}
</svg>"""
    return svg.strip()


def build_extent_of_control_concentric_rings_svg(
    active_env: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG of 3 concentric circles illustrating the
    Extent of Control: Micro (Full Control) -> Market (Limited Control / Influence) -> Macro (Zero Control).
    """
    seed_val = seed if seed is not None else 102
    rng = random.Random(seed_val)
    ctrl_token = f"CTRL-{seed_val % 10000:04d}"

    cx, cy = 290, 240
    r_macro = 160 + (seed_val % 3)
    r_market = 110 + (seed_val % 3)
    r_micro = 60 + (seed_val % 3)

    act = (active_env or "").lower()
    hl_micro = "micro" in act
    hl_market = "market" in act
    hl_macro = "macro" in act

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <linearGradient id="headerGradControl" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1E1B4B"/>
            <stop offset="100%" stop-color="#3730A3"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradControl)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">THE EXTENT OF CONTROL SPECTRUM ACROSS ENVIRONMENTS</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#C7D2FE">Managerial Agency from Internal Levers to External Macro Forces ({ctrl_token})</text>
    
    <!-- Outer Ring: Macro Environment (Zero Control) -->
    <circle cx="{cx}" cy="{cy}" r="{r_macro}" fill="#FEE2E2" fill-opacity="{ '0.85' if hl_macro else '0.55' }" stroke="#DC2626" stroke-width="{ '3' if hl_macro else '1.5' }"/>
    <text x="{cx}" y="{cy - 135}" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#991B1B" text-anchor="middle">MACRO ENVIRONMENT</text>
    <text x="{cx}" y="{cy - 120}" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#B91C1C" text-anchor="middle">NO / ZERO CONTROL (PESTLE Forces: Adapt &amp; Respond)</text>
    
    <!-- Middle Ring: Market Environment (Limited Control / Influence) -->
    <circle cx="{cx}" cy="{cy}" r="{r_market}" fill="#FEF3C7" fill-opacity="{ '0.85' if hl_market else '0.65' }" stroke="#D97706" stroke-width="{ '3' if hl_market else '1.5' }"/>
    <text x="{cx}" y="{cy - 85}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#92400E" text-anchor="middle">MARKET ENVIRONMENT</text>
    <text x="{cx}" y="{cy - 72}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#B45309" text-anchor="middle">LIMITED CONTROL / INFLUENCE (Negotiate &amp; Compete)</text>
    
    <!-- Inner Core: Micro Environment (Full Control) -->
    <circle cx="{cx}" cy="{cy}" r="{r_micro}" fill="#DCFCE7" fill-opacity="{ '0.95' if hl_micro else '0.80' }" stroke="#16A34A" stroke-width="{ '3.5' if hl_micro else '2' }"/>
    <text x="{cx}" y="{cy - 12}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#14532D" text-anchor="middle">MICRO</text>
    <text x="{cx}" y="{cy + 4}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#14532D" text-anchor="middle">ENVIRONMENT</text>
    <rect x="{cx - 42}" y="{cy + 12}" width="84" height="16" rx="4" fill="#15803D"/>
    <text x="{cx}" y="{cy + 24}" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">FULL CONTROL</text>
</svg>"""
    return svg.strip()


def build_intersectoral_supply_chain_flow_svg(
    active_stage: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG showing an intersectoral supply chain
    from Primary Extraction -> Secondary Processing -> Tertiary Distribution with value multipliers.
    """
    seed_val = seed if seed is not None else 103
    rng = random.Random(seed_val)
    chain_token = f"VAL-{seed_val % 10000:04d}"
    mult = 1.0 + ((seed_val % 5) * 0.1)

    steps = [
        {
            "num": 1,
            "sector": "Primary Sector",
            "title": "Raw Extraction / Harvesting",
            "desc": "Natural sugarcane farming / mineral extraction",
            "val": f"R{int(100 * mult):,}/ton",
            "color": "#15803D",
            "bg": "#DCFCE7",
        },
        {
            "num": 2,
            "sector": "Secondary Sector",
            "title": "Manufacturing & Processing",
            "desc": "Refining, milling, chemical distillation & packaging",
            "val": f"R{int(380 * mult):,}/ton",
            "color": "#D97706",
            "bg": "#FEF3C7",
        },
        {
            "num": 3,
            "sector": "Tertiary Sector",
            "title": "Distribution & Retail Services",
            "desc": "Logistics, wholesale, retail supermarkets & financing",
            "val": f"R{int(950 * mult):,}/ton",
            "color": "#2563EB",
            "bg": "#EFF6FF",
        },
    ]

    cards_svg = []
    y_start = 80
    card_h = 92
    gap = 20

    for i, s in enumerate(steps):
        y = y_start + i * (card_h + gap)
        is_hl = bool(active_stage and str(i+1) in active_stage)
        border_col = s["color"] if is_hl else "#CBD5E1"
        b_width = "2.5" if is_hl else "1"

        card = f"""
        <!-- Step {s['num']}: {s['sector']} -->
        <rect x="30" y="{y}" width="520" height="{card_h}" rx="10" fill="{s['bg'] if is_hl else '#F8FAFC'}" stroke="{border_col}" stroke-width="{b_width}"/>
        <rect x="46" y="{y + 14}" width="34" height="34" rx="6" fill="{s['color']}"/>
        <text x="63" y="{y + 36}" font-family="Arial, sans-serif" font-size="16" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s['num']}</text>
        
        <text x="96" y="{y + 26}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{s['color']}">{s['sector'].upper()}</text>
        <text x="96" y="{y + 44}" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A">{s['title']}</text>
        <text x="96" y="{y + 64}" font-family="Arial, sans-serif" font-size="11" fill="#475569">{s['desc']}</text>
        
        <!-- Value Badge -->
        <rect x="420" y="{y + 28}" width="115" height="36" rx="6" fill="#FFFFFF" stroke="{s['color']}" stroke-width="1.5"/>
        <text x="477" y="{y + 44}" font-family="Arial, sans-serif" font-size="8.5" fill="#64748B" text-anchor="middle">ECONOMIC VALUE</text>
        <text x="477" y="{y + 57}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="{s['color']}" text-anchor="middle">{s['val']}</text>
        """
        cards_svg.append(card)

        # Connector arrow
        if i < len(steps) - 1:
            y_arr = y + card_h
            cards_svg.append(f"""
            <line x1="290" y1="{y_arr}" x2="290" y2="{y_arr + gap}" stroke="#94A3B8" stroke-width="2" marker-end="url(#arrowChain)"/>
            <text x="305" y="{y_arr + gap//2 + 4}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#64748B">Value-Add Conversion</text>
            """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <marker id="arrowChain" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#94A3B8"/>
        </marker>
        <linearGradient id="headerGradChain" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#047857"/>
            <stop offset="100%" stop-color="#0284C7"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradChain)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">INTERSECTORAL VALUE CHAIN &amp; COMMODITY FLOW</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#BAE6FD">Primary Extraction to Tertiary Retail Consumer Delivery ({chain_token})</text>
    
    <!-- Step Cards -->
    {''.join(cards_svg)}
</svg>"""
    return svg.strip()


# ---------------------------------------------------------------------------
# 6-Pillar Contract Universal Question Formatter
# ---------------------------------------------------------------------------

def make_6pillar_question(
    title: str,
    prompt: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    subskill_id: str,
    misconception_tag: str,
    blooms_level: str = "Applying",
    diagram_spec: Optional[Dict[str, Any]] = None,
    hints: Optional[List[str]] = None,
    term: int = 2,
) -> Dict[str, Any]:
    """Helper to assemble a fully-compliant 6-Pillar question dictionary for Grade 12 Business Studies Topic 5."""
    if not hints:
        hints = [
            f"Analyze the enterprise scenario to classify the sector or environment ({title}).",
            "Remember: Micro = Full Control, Market = Limited Control/Influence, Macro = Zero Control.",
            "Eliminate options that misclassify Micro, Market, or Macro environment challenges or confuse primary, secondary, and tertiary sectors.",
        ]

    # Deterministic fallback option shuffling verification
    if correct_answer not in options:
        options = [correct_answer] + options[:3]

    q: Dict[str, Any] = {
        "title": title,
        "prompt": prompt,
        "question": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "subskill_id": subskill_id,
        "misconception_tag": misconception_tag,
        "blooms_level": blooms_level,
        "term": term,
        "caps_weight_percent": 12,
        "suggested_duration_mins": 3,
        "hints": hints,
        "marking_schema": {
            "max_marks": 2,
            "steps": [
                {
                    "step_number": 1,
                    "description": "Accurately classifies business sectors, environments, or extent of control.",
                    "marks": 2,
                }
            ],
        },
    }

    if diagram_spec:
        q["diagram_spec"] = diagram_spec

    return q

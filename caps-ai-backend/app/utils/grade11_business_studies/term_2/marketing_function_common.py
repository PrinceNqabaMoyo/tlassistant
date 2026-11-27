"""Grade 11 Business Studies - Term 2 - Topic 15: The marketing function.
Common utilities, SA consumer brand scenarios bank, vector SVG diagram builders, and 6-pillar factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Consumer Brand Scenarios Bank
# ---------------------------------------------------------------------------

SA_MARKETING_SCENARIOS = [
    {
        "brand": "Siyakhula Rooibos Infusions",
        "founder": "Naledi Sithole",
        "location": "Clanwilliam, Western Cape",
        "product": "Organic Honeybush & Rooibos Herbal Iced Teas",
        "category": "Convenience / Shopping Healthy Beverage",
        "pricing_strategy": "Penetration pricing to capture township supermarket shelf space",
        "distribution": "Indirect via national FMCG wholesalers (Makro, Jumbo) and retail supermarkets (Shoprite, Spar)",
        "promotion": "Instore tasting promotions, social media micro-influencer campaigns, and SABS organic certifications",
    },
    {
        "brand": "Vaal Sparkle Detergents (Pty) Ltd",
        "founder": "Johan Botha",
        "location": "Vanderbijlpark, Gauteng",
        "product": "Heavy-duty Eco Enzyme Laundry Powder in 5kg and 10kg Double-use Tubs",
        "category": "Convenience Goods with Double-use Packaging",
        "pricing_strategy": "Cost-plus mark-up pricing with 25% profit margin",
        "distribution": "Direct to commercial laundries and indirect via regional cash-and-carry wholesalers",
        "promotion": "Kaleidoscopic sports tournament promotional tubs and radio trade promotions on Lesedi FM",
    },
    {
        "brand": "Zululand Honey & Bee Care",
        "founder": "Siphamandla Dlamini",
        "location": "Eshowe, KwaZulu-Natal",
        "product": "Pure Raw Forest Honey and Beeswax Barrier Balm",
        "category": "Speciality Agro-processed Consumer Goods",
        "pricing_strategy": "Premium customer-based value pricing reflecting organic purity",
        "distribution": "Direct farmgate e-commerce and selective distribution via boutique farmstalls",
        "promotion": "Personal selling at national agricultural expos and educational bee conservation PR",
    },
    {
        "brand": "Tshwane Sound & Acoustics",
        "founder": "Kagiso Mokoena",
        "location": "Pretoria Industrial, Gauteng",
        "product": "Wireless ANC Noise-Cancelling Over-ear Studio Headphones",
        "category": "Shopping / Speciality High-Tech Electronics",
        "pricing_strategy": "Price skimming during early launch followed by competitive pricing",
        "distribution": "Exclusive electronics retailers (Incredible Connection) and direct brand website",
        "promotion": "AIDA digital video advertisements, tech influencer unboxings, and 2-year warranty branding",
    },
    {
        "brand": "Limpopo Sun Agro-Canners",
        "founder": "Mulatedzi Ramaphosa",
        "location": "Tzaneen, Limpopo",
        "product": "Canned Guava Halves and Mango Slices in Natural Juice",
        "category": "Standardised & Graded Consumer Food Staples",
        "pricing_strategy": "Competition-oriented pricing aligned with leading national canned fruit brands",
        "distribution": "Indirect multi-tier channel via food brokers, wholesalers, and national retail chains",
        "promotion": "Bait pricing specials in monthly supermarket newspaper circulars and recipe competitions",
    },
    {
        "brand": "Karoo Wool & Mohair Craft",
        "founder": "Elsa van Rensburg",
        "location": "Graaff-Reinet, Eastern Cape",
        "product": "Hand-spun Designer Mohair Blankets and Winter Shawls",
        "category": "Luxury Speciality Consumer Goods",
        "pricing_strategy": "Prestige target-based pricing reflecting artisanal scarcity",
        "distribution": "Direct international export courier and exclusive tourist boutique art galleries",
        "promotion": "High-end lifestyle magazine publicity, international design fair exhibitions, and trademark heritage stories",
    },
]


# ---------------------------------------------------------------------------
# SVG Diagram Builders (VECTOR_2D_OR_GRAPH) with Seed-Varied Execution
# ---------------------------------------------------------------------------

def build_marketing_mix_4ps_wheel_svg(
    seed: int = 101,
    highlight: Optional[str] = None,
) -> Dict[str, Any]:
    """Builds a seed-varied 4Ps marketing mix wheel diagram SVG

    displaying Product, Price, Place (Distribution), and Promotion.
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    if highlight is None:
        highlight = rng.choice(["product", "price", "place", "promotion"])

    quadrants = [
        {
            "id": "product",
            "name": "PRODUCT POLICY",
            "p1": "• Design & Innovation",
            "p2": "• Quality & SABS Standards",
            "p3": "• Packaging & Brand Trademark",
            "x": 30, "y": 60, "w": 320, "h": 125,
            "fill": "#eff6ff", "stroke": "#0284c7", "badge": "1st Pillar: Value Creation",
        },
        {
            "id": "price",
            "name": "PRICING POLICY",
            "p1": "• Cost-based / Mark-up",
            "p2": "• Skimming vs Penetration",
            "p3": "• Competitor & Value Pricing",
            "x": 370, "y": 60, "w": 320, "h": 125,
            "fill": "#f0fdf4", "stroke": "#16a34a", "badge": "2nd Pillar: Value Capture",
        },
        {
            "id": "place",
            "name": "PLACE / DISTRIBUTION",
            "p1": "• Direct vs Indirect Channels",
            "p2": "• Wholesalers & Retailers",
            "p3": "• Transport, Warehousing & Logistics",
            "x": 30, "y": 200, "w": 320, "h": 125,
            "fill": "#fefce8", "stroke": "#ca8a04", "badge": "3rd Pillar: Market Delivery",
        },
        {
            "id": "promotion",
            "name": "PROMOTION / COMMUNICATION",
            "p1": "• Advertising & AIDA Model",
            "p2": "• Sales Promotions & Discounts",
            "p3": "• Public Relations & Personal Selling",
            "x": 370, "y": 200, "w": 320, "h": 125,
            "fill": "#faf5ff", "stroke": "#9333ea", "badge": "4th Pillar: Customer Demand",
        },
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">THE MARKETING MIX — 4PS INTEGRATED WHEEL</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    for q in quadrants:
        is_hl = (q["id"] == highlight)
        sw = "3" if is_hl else "1.5"
        fill_col = q["fill"]
        border_col = "#dc2626" if is_hl else q["stroke"]

        svg_parts.extend([
            f'<rect x="{q["x"]}" y="{q["y"]}" width="{q["w"]}" height="{q["h"]}" fill="{fill_col}" stroke="{border_col}" stroke-width="{sw}" rx="6"/>',
            f'<rect x="{q["x"]}" y="{q["y"]}" width="{q["w"]}" height="26" fill="{q["stroke"]}" rx="5"/>',
            f'<text x="{q["x"] + q["w"] / 2}" y="{q["y"] + 17}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">{q["name"]}</text>',
            f'<text x="{q["x"] + 14}" y="{q["y"] + 47}" font-size="10" font-weight="600" fill="#1e293b">{q["p1"]}</text>',
            f'<text x="{q["x"] + 14}" y="{q["y"] + 67}" font-size="10" font-weight="600" fill="#1e293b">{q["p2"]}</text>',
            f'<text x="{q["x"] + 14}" y="{q["y"] + 87}" font-size="10" font-weight="600" fill="#1e293b">{q["p3"]}</text>',
            f'<rect x="{q["x"] + 10}" y="{q["y"] + 97}" width="{q["w"] - 20}" height="18" fill="#ffffff" stroke="{q["stroke"]}" stroke-width="1" rx="3"/>',
            f'<text x="{q["x"] + q["w"] / 2}" y="{q["y"] + 110}" text-anchor="middle" font-size="8.5" font-weight="700" fill="{q["stroke"]}">{q["badge"]}</text>',
        ])

    # Central Hub
    svg_parts.extend([
        f'<circle cx="{width / 2}" cy="190" r="32" fill="#0f172a" stroke="#ffffff" stroke-width="3"/>',
        f'<text x="{width / 2}" y="186" text-anchor="middle" font-size="8.5" font-weight="700" fill="#38bdf8">TARGET</text>',
        f'<text x="{width / 2}" y="198" text-anchor="middle" font-size="8.5" font-weight="700" fill="#ffffff">MARKET</text>',
        f'<text x="{width / 2}" y="{height - 12}" text-anchor="middle" font-size="10" fill="#64748b">Marketing Law: All 4Ps must align synchronously around the needs and purchasing power of the target customer.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_distribution_channels_flow_svg(
    seed: int = 101,
    highlight: Optional[str] = None,
) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram comparing Direct vs Indirect distribution channels."""
    rng = random.Random(seed)
    width = 720
    height = 360

    if highlight is None:
        highlight = rng.choice(["direct", "single_tier", "two_tier"])

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">DISTRIBUTION POLICY — DIRECT VS INDIRECT CHANNELS</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    channels = [
        {
            "id": "direct",
            "title": "CHANNEL 1: DIRECT CHANNEL (Zero Intermediaries)",
            "nodes": [("PRODUCER / FACTORY", 50, "#0284c7"), ("FINAL CONSUMER", 520, "#16a34a")],
            "arrows": [(200, 100, 520, 100)],
            "note": "Higher profit margins, full customer relationship control; high transport & marketing logistics burden.",
            "y": 60,
        },
        {
            "id": "single_tier",
            "title": "CHANNEL 2: INDIRECT SINGLE-TIER (Producer → Retailer → Consumer)",
            "nodes": [("PRODUCER", 50, "#0284c7"), ("RETAILER (e.g. Shoprite)", 285, "#ca8a04"), ("CONSUMER", 520, "#16a34a")],
            "arrows": [(200, 185, 285, 185), (435, 185, 520, 185)],
            "note": "Retailers handle shelf displays & consumer foot traffic; producer sacrifices retail margin.",
            "y": 145,
        },
        {
            "id": "two_tier",
            "title": "CHANNEL 3: INDIRECT TWO-TIER (Producer → Wholesaler → Retailer → Consumer)",
            "nodes": [("PRODUCER", 40, "#0284c7"), ("WHOLESALER (Makro)", 210, "#9333ea"), ("RETAILER (Spaza)", 380, "#ca8a04"), ("CONSUMER", 550, "#16a34a")],
            "arrows": [(170, 270, 210, 270), (340, 270, 380, 270), (510, 270, 550, 270)],
            "note": "Wholesalers break bulk and store massive inventory; longest channel with multiple mark-up layers.",
            "y": 230,
        },
    ]

    for ch in channels:
        is_hl = (ch["id"] == highlight)
        card_stroke = "#dc2626" if is_hl else "#cbd5e1"
        card_sw = "2.5" if is_hl else "1"
        card_bg = "#ffffff" if not is_hl else "#fef2f2"

        svg_parts.extend([
            f'<rect x="25" y="{ch["y"]}" width="{width - 50}" height="76" fill="{card_bg}" stroke="{card_stroke}" stroke-width="{card_sw}" rx="6"/>',
            f'<text x="35" y="{ch["y"] + 17}" font-size="10" font-weight="700" fill="#0f172a">{ch["title"]}</text>',
            f'<text x="35" y="{ch["y"] + 68}" font-size="9" fill="#64748b">{ch["note"]}</text>',
        ])

        # Nodes
        for name, nx, col in ch["nodes"]:
            nw = 140 if len(ch["nodes"]) <= 3 else 125
            ny = ch["y"] + 25
            svg_parts.extend([
                f'<rect x="{nx}" y="{ny}" width="{nw}" height="26" fill="{col}" rx="4"/>',
                f'<text x="{nx + nw / 2}" y="{ny + 17}" text-anchor="middle" font-size="9" font-weight="700" fill="#ffffff">{name}</text>',
            ])

        # Flow arrows
        for x1, y1, x2, y2 in ch["arrows"]:
            svg_parts.extend([
                f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#64748b" stroke-width="2"/>',
                f'<polygon points="{x2},{y2} {x2 - 6},{y2 - 4} {x2 - 6},{y2 + 4}" fill="#64748b"/>',
            ])

    # Footer note
    svg_parts.extend([
        f'<text x="{width / 2}" y="{height - 12}" text-anchor="middle" font-size="10" fill="#64748b">Curriculum Rule: Perishable goods favour direct channels; non-perishable mass FMCG favours multi-tier indirect channels.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_product_lifecycle_bell_curve_svg(
    seed: int = 101,
    active_stage: Optional[str] = None,
) -> Dict[str, Any]:
    """Builds a seed-varied product life cycle (PLC) bell curve diagram SVG

    illustrating Introduction -> Growth -> Maturity -> Decline with sales and profit trajectories.
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    if active_stage is None:
        active_stage = rng.choice(["Intro", "Growth", "Maturity", "Decline"])

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">PRODUCT LIFE CYCLE (PLC) — 4-STAGE REVENUE & PROFIT CURVE</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    stages = [
        {"name": "1. INTRODUCTION", "x": 50, "w": 140, "code": "Intro", "strategy": "Heavy R&D costs, price skimming/penetration, negative initial profits."},
        {"name": "2. GROWTH", "x": 190, "w": 160, "code": "Growth", "strategy": "Rapid sales acceleration, economies of scale, peak profit margins."},
        {"name": "3. MATURITY", "x": 350, "w": 180, "code": "Maturity", "strategy": "Peak sales volume, intense competition, price cuts & product line extensions."},
        {"name": "4. DECLINE", "x": 530, "w": 140, "code": "Decline", "strategy": "Falling consumer demand, substitute products emerge, harvesting or discontinuation."},
    ]

    # Stage background columns
    for s in stages:
        is_cur = (s["code"] == active_stage)
        col_bg = "#e0f2fe" if is_cur else "#ffffff"
        col_border = "#0284c7" if is_cur else "#e2e8f0"
        svg_parts.extend([
            f'<rect x="{s["x"]}" y="50" width="{s["w"]}" height="255" fill="{col_bg}" stroke="{col_border}" stroke-width="1.2"/>',
            f'<rect x="{s["x"]}" y="50" width="{s["w"]}" height="24" fill="{"#0284c7" if is_cur else "#475569"}"/>',
            f'<text x="{s["x"] + s["w"] / 2}" y="66" text-anchor="middle" font-size="9" font-weight="700" fill="#ffffff">{s["name"]}</text>',
        ])

    # Axes
    ox = 50
    oy = 260
    svg_parts.extend([
        f'<line x1="{ox}" y1="{oy}" x2="670" y2="{oy}" stroke="#0f172a" stroke-width="2"/>',
        f'<line x1="{ox}" y1="{oy + 30}" x2="{ox}" y2="80" stroke="#0f172a" stroke-width="2"/>',
        f'<text x="660" y="{oy + 18}" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a">TIME →</text>',
        f'<text x="45" y="85" text-anchor="end" font-size="10" font-weight="700" fill="#0f172a" transform="rotate(-90 45,85)">SALES & PROFIT (R)</text>',
    ])

    # Sales Curve (Smooth S-curve and bell)
    sales_path = "M 50,250 C 130,240 180,210 240,160 C 310,110 400,95 480,105 C 550,115 620,180 670,230"
    svg_parts.append(f'<path d="{sales_path}" fill="none" stroke="#2563eb" stroke-width="3.5"/>')

    # Profit Curve (Starts below zero in red, peaks in growth/early maturity, declines)
    profit_path = "M 50,280 C 110,290 160,265 240,195 C 320,130 380,135 440,160 C 520,195 590,245 670,270"
    svg_parts.append(f'<path d="{profit_path}" fill="none" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="5,3"/>')

    # Legend
    svg_parts.extend([
        f'<line x1="70" y1="95" x2="105" y2="95" stroke="#2563eb" stroke-width="3"/>',
        f'<text x="112" y="99" font-size="9.5" font-weight="700" fill="#1e40af">Total Sales Volume</text>',
        f'<line x1="70" y1="112" x2="105" y2="112" stroke="#16a34a" stroke-width="2.5" stroke-dasharray="4,3"/>',
        f'<text x="112" y="116" font-size="9.5" font-weight="700" fill="#15803d">Net Profit Margin</text>',
    ])

    # Strategy text per stage
    for s in stages:
        svg_parts.append(f'<text x="{s["x"] + s["w"] / 2}" y="295" text-anchor="middle" font-size="8" fill="#475569">{s["strategy"][:35]}...</text>')

    # Footer note
    svg_parts.extend([
        f'<text x="{width / 2}" y="{height - 10}" text-anchor="middle" font-size="10" fill="#64748b">Key Insight: Profits peak in the Growth stage before sales peak in the Maturity stage, as competition forces price discounting.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    title: str,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    subskill_id: str,
    hints: List[str],
    misconception_tags: List[str],
    svg_diagram: Optional[Any] = None,
    term: int = 2,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    cognitive_level: str = "Application",
) -> Dict[str, Any]:
    """Constructs a fully-formed question conforming to the 6-pillar contract."""
    diagram_spec = None
    if svg_diagram:
        if isinstance(svg_diagram, dict):
            diagram_spec = svg_diagram
        else:
            diagram_spec = {
                "kind": "inline_svg",
                "svg": svg_diagram,
            }

    marking_schema = [
        {
            "criterion": "Correct Concept & Scenario Application",
            "marks": 2,
            "description": f"Identifies correct option: '{options[correct_index]}'.",
        },
        {
            "criterion": "Curriculum Justification & Marketing Logic",
            "marks": 2,
            "description": explanation,
        },
    ]

    return {
        "title": title,
        "prompt": prompt,
        "question_text": prompt,
        "options": options,
        "correct_index": correct_index,
        "correct_answer": options[correct_index],
        "explanation": explanation,
        "subskill_id": subskill_id,
        "subskill": subskill_id,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "cognitive_level": cognitive_level,
        "marking_schema": marking_schema,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "diagram_spec": diagram_spec,
    }

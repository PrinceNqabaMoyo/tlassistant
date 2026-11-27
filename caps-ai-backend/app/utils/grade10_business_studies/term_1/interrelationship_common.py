"""Grade 10 Business Studies - Term 1 - Topic 4: The interrelationship of the micro market & macro environments.
Common utilities, SVG diagram builders, and question construction factories.

Strictly adhering to:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH diagram engine policy
- 100% Deterministic Python execution (random.Random(seed))
- Zero LLM runtime calls
- Zero diagram description leaks in question prompts
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

TERM = 1
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "The interrelationship of the micro market & macro environments"

# ---------------------------------------------------------------------------
# South African Enterprise Profiles Bank
# ---------------------------------------------------------------------------
SA_ENTERPRISE_PROFILES = [
    {
        "name": "TEBO Manufacturing Ltd",
        "leader": "Tebogo Moloi",
        "sector": "Domestic Appliance & Electronics Assembly",
        "city": "Rosslyn, Pretoria, Gauteng",
        "supplier": "Birchwood Metals Ltd",
        "intermediary": "Malo Distributors CC",
        "competitor": "Zane Home Appliances Ltd",
    },
    {
        "name": "Phambili Footwear & Leatherwear Ltd",
        "leader": "Zanele Buthelezi",
        "sector": "Protective Footwear & Workwear",
        "city": "Pinetown, KwaZulu-Natal",
        "supplier": "Natal Leather Tanners CC",
        "intermediary": "Shandu National Wholesalers",
        "competitor": "Vulindlela Safety Gear Ltd",
    },
    {
        "name": "Bokamoso Agro-Millers (Pty) Ltd",
        "leader": "Kabelo Motaung",
        "sector": "Grain Milling & Animal Feed",
        "city": "Kroonstad, Free State",
        "supplier": "Vrystaat Grain Co-operative",
        "intermediary": "Central Logistics Hub Ltd",
        "competitor": "Senwes Millers CC",
    },
    {
        "name": "Karoo Eco-Beverages Ltd",
        "leader": "Annelize de Klerk",
        "sector": "Fruit Juice & Bottled Spring Water",
        "city": "Graaff-Reinet, Eastern Cape",
        "supplier": "Sundays River Citrus Growers",
        "intermediary": "Coastal Freight Express",
        "competitor": "Kouga Pure Waters CC",
    },
    {
        "name": "Soweto Craft Bakers & Confectioners Ltd",
        "leader": "Nokuthula Radebe",
        "sector": "Commercial Bakery & Food Retail",
        "city": "Orlando West, Soweto, Gauteng",
        "supplier": "Premier Milling Flour Depot",
        "intermediary": "Mofokeng Retail Outlets",
        "competitor": "Golden Crust Bakery CC",
    },
]


def pick_enterprise(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_ENTERPRISE_PROFILES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_concentric_environments_svg(seed: int, highlight_env: str = "MICRO") -> Dict[str, Any]:
    """Builds a publication-grade 3 concentric circles diagram of the business environments."""
    rng = random.Random(seed)
    hl = highlight_env.upper().strip()

    is_micro = "MICRO" in hl
    is_market = "MARKET" in hl
    is_macro = "MACRO" in hl

    micro_fill = "#FEF3C7" if is_micro else "#F8FAFC"
    micro_border = "#D97706" if is_micro else "#64748B"
    market_fill = "#EFF6FF" if is_market else "#F8FAFC"
    market_border = "#2563EB" if is_market else "#94A3B8"
    macro_fill = "#F1F5F9" if is_macro else "#FFFFFF"
    macro_border = "#475569" if is_macro else "#CBD5E1"

    title = f"Three Business Environments: Extent of Control (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="600" height="320"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        
        <!-- Outer Circle: Macro Environment -->
        <circle cx="300" cy="170" r="130" fill="{macro_fill}" stroke="{macro_border}" stroke-width="2.5"/>
        <text x="300" y="58" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#334155" text-anchor="middle">MACRO ENVIRONMENT (0% Control \u2014 Uncontrollable)</text>
        <text x="300" y="74" font-family="Arial, sans-serif" font-size="8.5" fill="#64748B" text-anchor="middle">PESTLE factors: Political, Economic, Social, Tech, Legal, Environmental</text>

        <!-- Middle Circle: Market Environment -->
        <circle cx="300" cy="170" r="90" fill="{market_fill}" stroke="{market_border}" stroke-width="2.5"/>
        <text x="300" y="100" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#1E40AF" text-anchor="middle">MARKET ENVIRONMENT (Influence / Limited Control)</text>
        <text x="300" y="114" font-family="Arial, sans-serif" font-size="8" fill="#475569" text-anchor="middle">Consumers, Suppliers, Intermediaries, Competitors</text>

        <!-- Inner Circle: Micro Environment -->
        <circle cx="300" cy="170" r="48" fill="{micro_fill}" stroke="{micro_border}" stroke-width="2.5"/>
        <text x="300" y="162" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#92400E" text-anchor="middle">MICRO</text>
        <text x="300" y="176" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#92400E" text-anchor="middle">(100% Control)</text>
        <text x="300" y="190" font-family="Arial, sans-serif" font-size="7.5" fill="#78350F" text-anchor="middle">8 Functions, Vision</text>

        <!-- Bottom Legend -->
        <text x="300" y="312" font-family="Arial, sans-serif" font-size="9.5" font-style="italic" fill="#64748B" text-anchor="middle">Inward and Outward Interrelationships Connect All Three Environments</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 320,
        "seed_entropy": f"concentric_envs_{seed}_{hl}",
        "caption": title,
    }


def build_three_environments_ripple_chain_svg(seed: int, scenario_type: str = "INTEREST_RATE") -> Dict[str, Any]:
    """Builds the 3-island transmission ripple diagram (Macro -> Micro -> Market) grounded in CAPS Section 5.3."""
    rng = random.Random(seed)
    st = scenario_type.upper().strip()

    if "FUEL" in st or "OIL" in st:
        macro_text = "MACRO: Fuel Levy / Petrol Price Hike"
        micro_text = "MICRO: Delivery & Transport Costs Surge"
        market_text = "MARKET: Higher Retail Delivery Fees & Drop in Demand"
        arrow_color = "#D97706"
    elif "TAX" in st or "VAT" in st:
        macro_text = "MACRO: Statutory VAT / Excise Rate Increase"
        micro_text = "MICRO: Recalibration of Pricing & Admin Systems"
        market_text = "MARKET: Reduced Consumer Disposable Spend"
        arrow_color = "#7C3AED"
    else:
        macro_text = "MACRO: SARB Increases Repo Interest Rate"
        micro_text = "MICRO: Borrowing & Production Costs Increase"
        market_text = "MARKET: Consumer Demand & Sales Volume Contract"
        arrow_color = "#DC2626"

    title = f"Three-Environment Transmission Chain: Macro \u2192 Micro \u2192 Market"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="600" height="240"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Island 1: Macro Environment -->
        <g id="card_macro">
            <rect x="30" y="60" width="150" height="110" rx="8" fill="#F1F5F9" stroke="#475569" stroke-width="2"/>
            <rect x="30" y="60" width="150" height="28" rx="8" fill="#334155"/>
            <text x="105" y="78" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">1. MACRO ENVIRONMENT</text>
            <text x="105" y="105" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#991B1B" text-anchor="middle">EXTERNAL TRIGGER</text>
            <text x="105" y="125" font-family="Arial, sans-serif" font-size="8" fill="#1E293B" text-anchor="middle">{macro_text}</text>
            <text x="105" y="155" font-family="Arial, sans-serif" font-size="7.5" fill="#64748B" text-anchor="middle">(No Control: Must Adapt)</text>
        </g>

        <!-- Arrow 1 to 2 -->
        <line x1="185" y1="115" x2="225" y2="115" stroke="{arrow_color}" stroke-width="3" marker-end="url(#arrowhead)"/>
        <polygon points="225,110 235,115 225,120" fill="{arrow_color}"/>

        <!-- Island 2: Micro Environment -->
        <g id="card_micro">
            <rect x="235" y="60" width="150" height="110" rx="8" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>
            <rect x="235" y="60" width="150" height="28" rx="8" fill="#B45309"/>
            <text x="310" y="78" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">2. MICRO ENVIRONMENT</text>
            <text x="310" y="105" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#92400E" text-anchor="middle">INTERNAL REACTION</text>
            <text x="310" y="125" font-family="Arial, sans-serif" font-size="8" fill="#78350F" text-anchor="middle">{micro_text}</text>
            <text x="310" y="155" font-family="Arial, sans-serif" font-size="7.5" fill="#92400E" text-anchor="middle">(Full Control over Response)</text>
        </g>

        <!-- Arrow 2 to 3 -->
        <line x1="390" y1="115" x2="430" y2="115" stroke="{arrow_color}" stroke-width="3"/>
        <polygon points="430,110 440,115 430,120" fill="{arrow_color}"/>

        <!-- Island 3: Market Environment -->
        <g id="card_market">
            <rect x="440" y="60" width="140" height="110" rx="8" fill="#EFF6FF" stroke="#2563EB" stroke-width="2"/>
            <rect x="440" y="60" width="140" height="28" rx="8" fill="#1D4ED8"/>
            <text x="510" y="78" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">3. MARKET ENVIRONMENT</text>
            <text x="510" y="105" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#1E40AF" text-anchor="middle">MARKET OUTCOME</text>
            <text x="510" y="125" font-family="Arial, sans-serif" font-size="8" fill="#1E3A8A" text-anchor="middle">{market_text}</text>
            <text x="510" y="155" font-family="Arial, sans-serif" font-size="7.5" fill="#3B82F6" text-anchor="middle">(Limited Influence / Interaction)</text>
        </g>

        <text x="300" y="210" font-family="Arial, sans-serif" font-size="9.5" font-style="italic" fill="#64748B" text-anchor="middle">Source: South African National Curriculum Standards Section 5.3 \u2014 Environmental Interrelationship Framework</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 240,
        "seed_entropy": f"ripple_chain_{seed}_{st}",
        "caption": title,
    }


def build_radial_micro_functions_svg(seed: int, focus_func: str = "Purchasing") -> Dict[str, Any]:
    """Builds the 8-function radial micro-environment diagram grounded in CAPS Section 5.1 (line 87)."""
    rng = random.Random(seed)
    functions = [
        "Purchasing", "Production", "Marketing", "Public Relations",
        "Human Resources", "Administration", "Financial", "General Management"
    ]
    focus_clean = focus_func.capitalize().strip()

    title = f"Eight Business Functions Radial Coordination (CAPS Section 5.1)"

    outer_nodes = functions[:-1]
    import math

    cx, cy, r_outer = 300, 150, 105
    nodes_svg = []
    total = len(outer_nodes)

    for i, func in enumerate(outer_nodes):
        angle = (2 * math.pi * i / total) - (math.pi / 2)
        nx = cx + int(r_outer * math.cos(angle))
        ny = cy + int(r_outer * math.sin(angle))
        is_focus = func.lower() in focus_clean.lower()
        fill_col = "#FEF3C7" if is_focus else "#F8FAFC"
        border_col = "#D97706" if is_focus else "#94A3B8"
        text_col = "#92400E" if is_focus else "#334155"
        stroke_w = "2" if is_focus else "1"

        line = f'<line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" stroke="{border_col}" stroke-width="{stroke_w}" stroke-dasharray="2,2"/>'
        circle = f'<circle cx="{nx}" cy="{ny}" r="26" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>'
        lbl = f'<text x="{nx}" y="{ny + 3}" font-family="Arial, sans-serif" font-size="7.5" font-weight="bold" fill="{text_col}" text-anchor="middle">{func}</text>'
        nodes_svg.append(f"{line}\n{circle}\n{lbl}")

    nodes_str = "\n".join(nodes_svg)

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="600" height="300"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        {nodes_str}
        <circle cx="{cx}" cy="{cy}" r="38" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>
        <text x="{cx}" y="{cy - 4}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">GENERAL</text>
        <text x="{cx}" y="{cy + 8}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF" text-anchor="middle">MANAGEMENT</text>
        <text x="300" y="288" font-family="Arial, sans-serif" font-size="9.5" font-style="italic" fill="#64748B" text-anchor="middle">General Management coordinates all seven operational departments</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": f"radial_funcs_{seed}_{focus_clean}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_interrelationship_question(
    subskill_id: str,
    seed: int,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    marking_points: List[str],
    misconception_tag: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
    difficulty: str = "medium",
    bloom_level: str = "Understanding",
) -> Dict[str, Any]:
    """Constructs a fully validated 6-pillar question dictionary for Topic 4 Interrelationship."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify which business environment or organizational interface is in focus.",
        "tier_2": "Consider the extent of control (Micro: full, Market: influence, Macro: none) and the transmission ripple effect.",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_inter_{subskill_id}_{seed}",
        "term": TERM,
        "grade": GRADE,
        "subject": SUBJECT,
        "topic": TOPIC,
        "subskill_id": subskill_id,
        "archetype": subskill_id,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "difficulty": difficulty,
        "bloom_level": bloom_level,
        "mode": f"elementary_{subskill_id}",
        "question_type": "mcq",
        "modality": "business_studies",
        "solution_type": "mcq",
        "prompt": prompt,
        "options": options,
        "correct_index": str(correct_index),
        "expected_answer": exp_ans,
        "explanation": explanation,
        "sample_answer": exp_ans,
        "marking_schema": schema,
        "marking_points": marking_points,
        "marks": max(2, len(marking_points)),
        "hints": hints,
        "misconception_tags": [misconception_tag],
        "diagram_spec": diagram_spec,
    }

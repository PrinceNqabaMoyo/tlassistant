"""Grade 10 Business Studies - Term 4 - Topic 15: Understanding business plans & implications.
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

TERM = 4
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "Understanding business plans & implications"

# ---------------------------------------------------------------------------
# South African Business Ventures Bank for Business Plans
# ---------------------------------------------------------------------------
SA_VENTURE_PROPOSALS = [
    {
        "name": "KasiBrew Artisanal Rooibos Beverages (Pty) Ltd",
        "founder": "Sipho Moloi",
        "city": "Soweto, Gauteng",
        "activity": "organic cold-brewed sparkling rooibos botanicals in glass bottles",
        "capital_needed": 850000,
        "fixed_cost": 120000,
        "variable_cost": 15,
        "selling_price": 35,
    },
    {
        "name": "Bambanani Eco-Bricks Manufacturing CC",
        "founder": "Nandipha Dlamini",
        "city": "Polokwane, Limpopo",
        "activity": "compressed earth and recycled plastic interlocking building blocks",
        "capital_needed": 1200000,
        "fixed_cost": 180000,
        "variable_cost": 8,
        "selling_price": 20,
    },
    {
        "name": "Outeniqua Smart Agri-Drones",
        "founder": "Johan van der Merwe",
        "city": "George, Western Cape",
        "activity": "multispectral crop surveillance and targeted biological spraying",
        "capital_needed": 2500000,
        "fixed_cost": 300000,
        "variable_cost": 450,
        "selling_price": 1200,
    },
    {
        "name": "Durban Bay Cold-Chain Logistics Ltd",
        "founder": "Pravin Pillay",
        "city": "Durban, KwaZulu-Natal",
        "activity": "temperature-controlled vaccine and fresh seafood express freight",
        "capital_needed": 4000000,
        "fixed_cost": 500000,
        "variable_cost": 120,
        "selling_price": 320,
    },
    {
        "name": "Kalahari Solar Powered Desalination",
        "founder": "Anchen Cloete",
        "city": "Upington, Northern Cape",
        "activity": "photovoltaic brackish water purification units for sheep farmers",
        "capital_needed": 1750000,
        "fixed_cost": 240000,
        "variable_cost": 85,
        "selling_price": 225,
    },
]


def pick_venture_proposal(rng: random.Random) -> Dict[str, Any]:
    return rng.choice(SA_VENTURE_PROPOSALS)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_business_plan_roadmap_svg(seed: int, highlight_pillar: str = "EXECUTIVE") -> Dict[str, Any]:
    """Builds a publication-grade 6-pillar business plan architecture diagram."""
    rng = random.Random(seed)
    hp = highlight_pillar.upper().strip()

    is_exec = "EXEC" in hp or "OVERVIEW" in hp
    is_mkt = "MARKET" in hp
    is_ops = "OPERAT" in hp or "PROD" in hp
    is_mgmt = "MANAG" in hp or "STAFF" in hp
    is_fin = "FINAN" in hp
    is_swot = "SWOT" in hp or "RISK" in hp

    title = f"Business Plan 6-Pillar Framework (Seed {seed % 1000:03d})"

    pillars = [
        {"name": "1. Executive Summary", "desc": "Mission, Vision & Capital", "active": is_exec},
        {"name": "2. Marketing Plan", "desc": "7Ps, Target Market & Rivals", "active": is_mkt},
        {"name": "3. Operational Plan", "desc": "Location, Facilities & Tech", "active": is_ops},
        {"name": "4. Management Plan", "desc": "Organogram & Personnel", "active": is_mgmt},
        {"name": "5. Financial Plan", "desc": "3-Yr Budgets, Cash Flow & BEP", "active": is_fin},
        {"name": "6. Risk Assessment", "desc": "SWOT & PESTLE Contingency", "active": is_swot},
    ]

    cards_svg = []
    # 2 rows of 3 columns
    for i, p in enumerate(pillars):
        col = i % 3
        row = i // 3
        x = 35 + col * 182
        y = 48 + row * 98
        bg = "#EFF6FF" if p["active"] else "#F8FAFC"
        border = "#2563EB" if p["active"] else "#CBD5E1"
        num_col = "#2563EB" if p["active"] else "#64748B"
        t_col = "#1E40AF" if p["active"] else "#0F172A"

        cards_svg.append(f'''
        <rect x="{x}" y="{y}" width="166" height="84" rx="6" fill="{bg}" stroke="{border}" stroke-width="{"2" if p["active"] else "1"}"/>
        <rect x="{x + 10}" y="{y + 10}" width="22" height="22" rx="3" fill="{num_col}"/>
        <text x="{x + 21}" y="{y + 25}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>
        <text x="{x + 40}" y="{y + 26}" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{t_col}">{p["name"][3:]}</text>
        <text x="{x + 12}" y="{y + 54}" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">{p["desc"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(cards_svg)}

        <!-- Footer -->
        <rect x="35" y="248" width="530" height="22" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="263" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Essential instrument for securing commercial debt, attracting angel investors, and guiding operations</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"roadmap_{seed}_{highlight_pillar}",
        "caption": title,
    }


def build_break_even_chart_svg(
    seed: int,
    selling_price: float = 35.0,
    fixed_costs: float = 120000.0,
    variable_cost: float = 15.0,
    hide_bep_value: bool = False,
) -> Dict[str, Any]:
    """Builds a publication-grade Break-Even Analysis chart with profit and loss zones."""
    rng = random.Random(seed)

    # Calculate break-even point
    contribution = max(1.0, selling_price - variable_cost)
    bep_units = int(fixed_costs / contribution)
    bep_rands = bep_units * selling_price

    max_units = int(bep_units * 1.8)
    max_rands = int(bep_rands * 1.8)

    title = f"Break-Even Analysis Chart (Seed {seed % 1000:03d})"

    # Chart coordinates: origin at (90, 220), top-right at (520, 50)
    # BEP at x ~ 320, y ~ 130
    x_bep = 320
    y_bep = 135
    y_fc = 180  # horizontal fixed cost line

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 290" width="600" height="290">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Profit Zone Shading -->
        <polygon points="{x_bep},{y_bep} 520,60 520,105 {x_bep},{y_bep}" fill="#DCFCE7" opacity="0.7"/>
        <text x="440" y="85" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#15803D">PROFIT ZONE</text>

        <!-- Loss Zone Shading -->
        <polygon points="90,{y_fc} 90,220 {x_bep},{y_bep} 90,{y_fc}" fill="#FEE2E2" opacity="0.6"/>
        <text x="170" y="195" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#B91C1C">LOSS ZONE</text>

        <!-- Axes -->
        <line x1="90" y1="220" x2="540" y2="220" stroke="#0F172A" stroke-width="1.5"/>
        <line x1="90" y1="220" x2="90" y2="45" stroke="#0F172A" stroke-width="1.5"/>
        <text x="540" y="235" font-family="Arial, sans-serif" font-size="8.5" fill="#0F172A" text-anchor="end">Production Volume (Units)</text>
        <text x="85" y="45" font-family="Arial, sans-serif" font-size="8.5" fill="#0F172A" text-anchor="end">Revenue / Cost (Rands)</text>

        <!-- Fixed Cost Line (Horizontal Blue) -->
        <line x1="90" y1="{y_fc}" x2="520" y2="{y_fc}" stroke="#2563EB" stroke-width="1.5" stroke-dasharray="4,3"/>
        <text x="525" y="{y_fc + 4}" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#2563EB">Fixed Costs (R{int(fixed_costs):,})</text>

        <!-- Total Cost Line (Slanted Red, starts at Fixed Cost) -->
        <line x1="90" y1="{y_fc}" x2="520" y2="105" stroke="#DC2626" stroke-width="2"/>
        <text x="525" y="108" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#DC2626">Total Costs</text>

        <!-- Total Revenue Line (Slanted Green, starts at Origin) -->
        <line x1="90" y1="220" x2="520" y2="60" stroke="#059669" stroke-width="2"/>
        <text x="525" y="64" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#059669">Total Revenue</text>

        <!-- BEP Intersection Point & Dashed Projection Lines -->
        <circle cx="{x_bep}" cy="{y_bep}" r="5" fill="#F59E0B" stroke="#0F172A" stroke-width="1.5"/>
        <line x1="{x_bep}" y1="{y_bep}" x2="{x_bep}" y2="220" stroke="#64748B" stroke-width="1" stroke-dasharray="3,3"/>
        <line x1="{x_bep}" y1="{y_bep}" x2="90" y2="{y_bep}" stroke="#64748B" stroke-width="1" stroke-dasharray="3,3"/>

        <!-- BEP Labels -->
        <rect x="{x_bep - 60}" y="{y_bep - 28}" width="120" height="20" rx="3" fill="#1E293B"/>
        <text x="{x_bep}" y="{y_bep - 14}" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{"BEP: ? Units" if hide_bep_value else f"BEP: {bep_units:,} Units"}</text>

        <text x="{x_bep}" y="235" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#D97706" text-anchor="middle">{"? Units" if hide_bep_value else f"{bep_units:,} Units"}</text>
        <text x="85" y="{y_bep + 4}" font-family="Arial, sans-serif" font-size="8" font-weight="bold" fill="#D97706" text-anchor="end">{"BEP Revenue" if hide_bep_value else f"R{int(bep_rands):,}"}</text>

        <!-- Footer -->
        <text x="300" y="278" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#64748B" text-anchor="middle">Break-Even Formula: BEP = Fixed Costs / (Selling Price per Unit \u2212 Variable Cost per Unit)</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 290,
        "seed_entropy": f"bep_{seed}_{bep_units}_{bep_rands}",
        "caption": title,
    }


def build_financial_plan_structure_svg(seed: int, highlight_component: str = "CASH FLOW") -> Dict[str, Any]:
    """Builds a vector diagram depicting the 5 mandatory elements of a business financial plan."""
    rng = random.Random(seed)
    hc = highlight_component.upper().strip()

    title = f"Financial Plan 5-Component Structure (Seed {seed % 1000:03d})"

    items = [
        {"name": "1. Startup Budget", "desc": "Projected revenue & setup expenditures", "hl": "BUDGET" in hc},
        {"name": "2. Cash Flow Projection", "desc": "3-Year monthly cash inflow vs outflow", "hl": "CASH" in hc},
        {"name": "3. Projected Income Statement", "desc": "Trading sales, expenses & net profit/loss", "hl": "INCOME" in hc or "P&L" in hc},
        {"name": "4. Break-Even Analysis", "desc": "Sales threshold where total revenue equals total cost", "hl": "BREAK" in hc or "BEP" in hc},
        {"name": "5. Projected Balance Sheet", "desc": "Assets = Liabilities + Owner's Equity position", "hl": "BALANCE" in hc},
    ]

    nodes_svg = []
    for i, it in enumerate(items):
        y = 46 + i * 42
        bg = "#EFF6FF" if it["hl"] else "#F8FAFC"
        border = "#2563EB" if it["hl"] else "#CBD5E1"
        num_bg = "#2563EB" if it["hl"] else "#64748B"
        t_col = "#1E40AF" if it["hl"] else "#0F172A"

        nodes_svg.append(f'''
        <rect x="40" y="{y}" width="520" height="36" rx="4" fill="{bg}" stroke="{border}" stroke-width="{"1.5" if it["hl"] else "1"}"/>
        <rect x="50" y="{y + 5}" width="26" height="26" rx="3" fill="{num_bg}"/>
        <text x="63" y="{y + 22}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>
        <text x="86" y="{y + 17}" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{t_col}">{it["name"][3:]}</text>
        <text x="86" y="{y + 30}" font-family="Arial, sans-serif" font-size="8" fill="#475569">{it["desc"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(nodes_svg)}

        <!-- Footer -->
        <rect x="40" y="234" width="520" height="24" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="250" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Objective: Demonstrates commercial viability, repayment capability, and return on investment to lenders</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"fin_plan_{seed}_{highlight_component}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_plan_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Topic 15 Business Plans."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify which component of the business plan is under examination (e.g. Executive Summary, 7Ps Marketing, Operational, or Financial Plan).",
        "tier_2": "Examine the specific statutory requirements, strategic purpose (e.g. securing bank finance), or calculation formula (e.g. Break-Even Point).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_plan_{subskill_id}_{seed}",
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

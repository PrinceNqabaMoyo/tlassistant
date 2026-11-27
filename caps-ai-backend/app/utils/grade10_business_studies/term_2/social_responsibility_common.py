"""Grade 10 Business Studies - Term 2 - Topic 7: Social responsibility.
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

TERM = 2
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "Social responsibility"

# ---------------------------------------------------------------------------
# South African Enterprise Contexts Bank
# ---------------------------------------------------------------------------
SA_CSR_ENTERPRISES = [
    {
        "name": "Minke Supermarket Group (Pty) Ltd",
        "owner": "Minke van Zyl",
        "sector": "Retail Grocery & Supermarkets",
        "city": "Paarl, Western Cape",
        "initiative": "surplus food donation to local soup kitchens & waste recycling",
    },
    {
        "name": "Bambanani Mining Supplies Ltd",
        "owner": "Sipho Khuzwayo",
        "sector": "Engineering & Industrial Equipment",
        "city": "eMalahleni, Mpumalanga",
        "initiative": "mining engineering bursaries, ARV clinic funding & youth sports leagues",
    },
    {
        "name": "Ubuntu Agro-Processors CC",
        "owner": "Kagiso Molefe",
        "sector": "Agricultural Processing & Canning",
        "city": "Tzaneen, Limpopo",
        "initiative": "smallholder farmer development, borehole drilling & solar irrigation",
    },
    {
        "name": "Kgoshi Footwear Manufacturers Ltd",
        "owner": "Tumelo Malatji",
        "sector": "Textiles & Safety Footwear",
        "city": "Durban, KwaZulu-Natal",
        "initiative": "workplace disability access, EAP counseling & domestic violence support",
    },
    {
        "name": "Ikwezi Clean Energy & Logistics (Pty) Ltd",
        "owner": "Nomvula Dube",
        "sector": "Renewable Solar & Commercial Transport",
        "city": "Gqeberha, Eastern Cape",
        "initiative": "zero-emission electric delivery fleet, learnerships & CPF sponsorship",
    },
]


def pick_csr_enterprise(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_CSR_ENTERPRISES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_csr_stakeholder_pyramid_svg(seed: int, highlight_tier: str = "PHILANTHROPIC") -> Dict[str, Any]:
    """Builds a publication-grade 4-tier Corporate Social Responsibility Pyramid."""
    rng = random.Random(seed)
    hl = highlight_tier.upper().strip()

    is_phil = "PHIL" in hl or "DISCRETIONARY" in hl
    is_ethic = "ETHIC" in hl
    is_legal = "LEGAL" in hl
    is_econ = "ECON" in hl

    c_phil = "#D97706" if is_phil else "#64748B"
    bg_phil = "#FEF3C7" if is_phil else "#F1F5F9"
    c_eth = "#2563EB" if is_ethic else "#64748B"
    bg_eth = "#DBEAFE" if is_ethic else "#F8FAFC"
    c_leg = "#059669" if is_legal else "#64748B"
    bg_leg = "#D1FAE5" if is_legal else "#F8FAFC"
    c_ec = "#DC2626" if is_econ else "#64748B"
    bg_ec = "#FEE2E2" if is_econ else "#F8FAFC"

    title = f"Corporate Social Responsibility Pyramid (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="600" height="300"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Tier 1: Philanthropic (Top) -->
        <polygon points="300,50 360,100 240,100" fill="{bg_phil}" stroke="{c_phil}" stroke-width="2"/>
        <text x="300" y="85" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="{c_phil}" text-anchor="middle">PHILANTHROPIC (CSI)</text>

        <!-- Tier 2: Ethical -->
        <polygon points="240,104 360,104 410,160 190,160" fill="{bg_eth}" stroke="{c_eth}" stroke-width="2"/>
        <text x="300" y="132" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{c_eth}" text-anchor="middle">ETHICAL RESPONSIBILITIES</text>
        <text x="300" y="148" font-family="Arial, sans-serif" font-size="8" fill="#334155" text-anchor="middle">Fairness, Moral Duties, Human Rights</text>

        <!-- Tier 3: Legal -->
        <polygon points="190,164 410,164 460,220 140,220" fill="{bg_leg}" stroke="{c_leg}" stroke-width="2"/>
        <text x="300" y="192" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{c_leg}" text-anchor="middle">LEGAL RESPONSIBILITIES</text>
        <text x="300" y="208" font-family="Arial, sans-serif" font-size="8" fill="#334155" text-anchor="middle">BCEA, LRA, COIDA, CPA, Environmental Acts</text>

        <!-- Tier 4: Economic (Base) -->
        <polygon points="140,224 460,224 510,275 90,275" fill="{bg_ec}" stroke="{c_ec}" stroke-width="2"/>
        <text x="300" y="248" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{c_ec}" text-anchor="middle">ECONOMIC RESPONSIBILITIES (Foundation)</text>
        <text x="300" y="264" font-family="Arial, sans-serif" font-size="8" fill="#334155" text-anchor="middle">Profitability, Commercial Viability, Job Creation</text>

        <text x="300" y="294" font-family="Arial, sans-serif" font-size="9" font-style="italic" fill="#64748B" text-anchor="middle">CSR Framework \u2014 Balancing Profit, People, and Planet</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": f"csr_pyramid_{seed}_{hl}",
        "caption": title,
    }


def build_community_development_matrix_svg(seed: int, focus_pillar: str = "EDUCATION") -> Dict[str, Any]:
    """Builds a 4-quadrant community development CSR initiatives matrix."""
    rng = random.Random(seed)
    pillars = [
        {"name": "POVERTY & FOOD RELIEF", "desc": "Soup kitchens, food parcels, NGO grants", "x": 40, "y": 45, "col": "#D97706"},
        {"name": "EDUCATION & UPSKILLING", "desc": "Bursaries, learnerships, STEM schools", "x": 310, "y": 45, "col": "#2563EB"},
        {"name": "HEALTHCARE & WELLNESS", "desc": "HIV/AIDS clinics, ARV access, EAP counseling", "x": 40, "y": 165, "col": "#DC2626"},
        {"name": "ENVIRONMENT & SUSTAINABILITY", "desc": "Solar energy, tree planting, recycling", "x": 310, "y": 165, "col": "#059669"},
    ]

    focus_clean = focus_pillar.upper().strip()
    boxes = []

    for p in pillars:
        is_foc = p["name"] in focus_clean or focus_clean in p["name"]
        bg = "#EFF6FF" if is_foc else "#F8FAFC"
        border = p["col"] if is_foc else "#CBD5E1"
        sw = "2.5" if is_foc else "1.2"
        indicator = f'<circle cx="{p["x"] + 15}" cy="{p["y"] + 20}" r="5" fill="{p["col"]}"/>' if is_foc else ""

        box = f'''
        <g id="pillar_{p["name"][:5].lower()}">
            <rect x="{p["x"]}" y="{p["y"]}" width="250" height="100" rx="8" fill="{bg}" stroke="{border}" stroke-width="{sw}"/>
            {indicator}
            <text x="{p["x"] + 125}" y="{p["y"] + 30}" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="{p["col"]}" text-anchor="middle">{p["name"]}</text>
            <text x="{p["x"] + 125}" y="{p["y"] + 65}" font-family="Arial, sans-serif" font-size="8.5" fill="#475569" text-anchor="middle">{p["desc"]}</text>
        </g>
        '''
        boxes.append(box)

    boxes_str = "\n".join(boxes)
    title = f"Corporate Social Investment (CSI) Focus Matrix (Focus: {focus_clean})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 290" width="600" height="290"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        {boxes_str}
        <text x="300" y="280" font-family="Arial, sans-serif" font-size="9.5" font-style="italic" fill="#64748B" text-anchor="middle">South African National Curriculum \u2014 Targeted Socio-Economic Interventions</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 290,
        "seed_entropy": f"csr_matrix_{seed}_{focus_clean}",
        "caption": title,
    }


def build_sustainable_initiatives_flow_svg(seed: int, initiative_type: str = "CIRCULAR") -> Dict[str, Any]:
    """Builds a circular sustainable corporate citizenship flow diagram."""
    rng = random.Random(seed)
    title = f"Sustainable Business Model: Shared Value Cycle (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="600" height="240"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Node 1: Ethical Operations -->
        <rect x="30" y="70" width="120" height="80" rx="8" fill="#F1F5F9" stroke="#475569" stroke-width="1.8"/>
        <text x="90" y="100" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#1E293B" text-anchor="middle">1. ETHICAL</text>
        <text x="90" y="115" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#1E293B" text-anchor="middle">OPERATIONS</text>
        <text x="90" y="135" font-family="Arial, sans-serif" font-size="7.5" fill="#64748B" text-anchor="middle">Fair labor & clean inputs</text>

        <line x1="150" y1="110" x2="175" y2="110" stroke="#2563EB" stroke-width="2.5"/>
        <polygon points="175,106 182,110 175,114" fill="#2563EB"/>

        <!-- Node 2: Environmental Care -->
        <rect x="182" y="70" width="120" height="80" rx="8" fill="#D1FAE5" stroke="#059669" stroke-width="1.8"/>
        <text x="242" y="100" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46" text-anchor="middle">2. PLANET CARE</text>
        <text x="242" y="115" font-family="Arial, sans-serif" font-size="8" fill="#047857" text-anchor="middle">Carbon reduction</text>
        <text x="242" y="135" font-family="Arial, sans-serif" font-size="7.5" fill="#065F46" text-anchor="middle">Zero plastic waste</text>

        <line x1="302" y1="110" x2="327" y2="110" stroke="#2563EB" stroke-width="2.5"/>
        <polygon points="327,106 334,110 327,114" fill="#2563EB"/>

        <!-- Node 3: Community Upliftment -->
        <rect x="334" y="70" width="120" height="80" rx="8" fill="#FEF3C7" stroke="#D97706" stroke-width="1.8"/>
        <text x="394" y="100" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#92400E" text-anchor="middle">3. COMMUNITY</text>
        <text x="394" y="115" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#92400E" text-anchor="middle">UPLIFTMENT</text>
        <text x="394" y="135" font-family="Arial, sans-serif" font-size="7.5" fill="#78350F" text-anchor="middle">Education & bursaries</text>

        <line x1="454" y1="110" x2="479" y2="110" stroke="#2563EB" stroke-width="2.5"/>
        <polygon points="479,106 486,110 479,114" fill="#2563EB"/>

        <!-- Node 4: Brand Goodwill & Loyalty -->
        <rect x="486" y="70" width="95" height="80" rx="8" fill="#DBEAFE" stroke="#1D4ED8" stroke-width="1.8"/>
        <text x="533" y="100" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#1E40AF" text-anchor="middle">4. SHARED</text>
        <text x="533" y="115" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#1E40AF" text-anchor="middle">VALUE</text>
        <text x="533" y="135" font-family="Arial, sans-serif" font-size="7.5" fill="#1E3A8A" text-anchor="middle">Sustained profits</text>

        <!-- Return Loop Curve -->
        <path d="M 533,150 C 533,210 90,210 90,150" fill="none" stroke="#2563EB" stroke-width="2" stroke-dasharray="4,4"/>
        <polygon points="86,155 90,147 94,155" fill="#2563EB"/>
        <text x="300" y="215" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#2563EB" text-anchor="middle">Reinvestment into sustainable operations & community empowerment</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 240,
        "seed_entropy": f"csr_shared_value_{seed}_{initiative_type}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_csr_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Topic 7 Social Responsibility."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify the social responsibility principle, CSR pillar, or specific community initiative in focus.",
        "tier_2": "Consider how ethical business practices, stakeholder well-being, and sustainable development create shared social and economic value.",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_csr_{subskill_id}_{seed}",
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

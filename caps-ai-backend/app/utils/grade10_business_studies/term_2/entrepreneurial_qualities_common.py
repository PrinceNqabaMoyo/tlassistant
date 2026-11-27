"""Grade 10 Business Studies - Term 2 - Topic 19: Entrepreneurial qualities.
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
TOPIC = "Entrepreneurial qualities"

# ---------------------------------------------------------------------------
# South African Entrepreneur Case Bank
# ---------------------------------------------------------------------------
SA_ENTREPRENEUR_PROFILES = [
    {
        "name": "Basetsana Kumalo",
        "venture": "Connect TV & Tswelopele Productions",
        "industry": "television broadcasting and media production",
        "city": "Johannesburg, Gauteng",
        "trait_highlight": "Perseverance & Long-term Commitment",
    },
    {
        "name": "Herman Mashaba",
        "venture": "Black Like Me Hair & Cosmetics",
        "industry": "ethnic hair care and chemical cosmetics manufacturing",
        "city": "Garankuwa / Hammanskraal, Gauteng",
        "trait_highlight": "Calculated Risk-Taking & Resilience",
    },
    {
        "name": "Dr. Judy Dlamini",
        "venture": "Mbekani Group",
        "industry": "occupational healthcare, surgical equipment & luxury retail",
        "city": "Durban & Johannesburg",
        "trait_highlight": "Management & Academic Continuous Learning",
    },
    {
        "name": "Luvuyo Rani",
        "venture": "Silulo Ulutho Technologies",
        "industry": "township IT education, internet cafes & digital repairs",
        "city": "Khayelitsha, Western Cape",
        "trait_highlight": "Willpower & Community Opportunity Seeking",
    },
    {
        "name": "Ludwick Marishane",
        "venture": "DryBath (Headboy Industries)",
        "industry": "waterless germicidal bathing gel formulation",
        "city": "Limpopo / Pretoria",
        "trait_highlight": "Innovation & Commercial Flexibility",
    },
]


def pick_entrepreneur_profile(rng: random.Random) -> Dict[str, Any]:
    return rng.choice(SA_ENTREPRENEUR_PROFILES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_entrepreneurial_traits_radar_svg(seed: int, highlight_trait: str = "RISK") -> Dict[str, Any]:
    """Builds a publication-grade circular radar diagram of the 8 core entrepreneurial qualities."""
    rng = random.Random(seed)
    ht = highlight_trait.upper().strip()

    title = f"Entrepreneurial Core Qualities Radar (Seed {seed % 1000:03d})"

    traits = [
        {"name": "1. Flexibility", "sub": "Adaptability & Openness", "hl": "FLEX" in ht or "ADAPT" in ht},
        {"name": "2. Responsibility", "sub": "Autonomy & Decision-making", "hl": "RESP" in ht or "AUTO" in ht},
        {"name": "3. Willpower", "sub": "Overcoming Obstacles", "hl": "WILL" in ht or "OBSTA" in ht},
        {"name": "4. Ambition", "sub": "Self-confidence & Goals", "hl": "AMBIT" in ht or "CONF" in ht},
        {"name": "5. Calculated Risk", "sub": "Capital & Bold Ventures", "hl": "RISK" in ht},
        {"name": "6. Perseverance", "sub": "Persistence Despite Defeat", "hl": "PERSEV" in ht or "RESIL" in ht},
        {"name": "7. Leadership", "sub": "POLC & Inspiring Others", "hl": "LEAD" in ht or "MANAG" in ht},
        {"name": "8. Commitment", "sub": "Dedication & High Standards", "hl": "COMMIT" in ht or "ENERGY" in ht},
    ]

    cards_svg = []
    for i, t in enumerate(traits):
        col = i % 4
        row = i // 4
        x = 25 + col * 138
        y = 52 + row * 94
        bg = "#EFF6FF" if t["hl"] else "#F8FAFC"
        border = "#2563EB" if t["hl"] else "#CBD5E1"
        num_bg = "#2563EB" if t["hl"] else "#64748B"
        t_col = "#1E40AF" if t["hl"] else "#0F172A"

        cards_svg.append(f'''
        <rect x="{x}" y="{y}" width="128" height="80" rx="5" fill="{bg}" stroke="{border}" stroke-width="{"2" if t["hl"] else "1"}"/>
        <rect x="{x + 8}" y="{y + 8}" width="20" height="20" rx="3" fill="{num_bg}"/>
        <text x="{x + 18}" y="{y + 22}" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>
        <text x="{x + 34}" y="{y + 22}" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="{t_col}">{t["name"][3:]}</text>
        <text x="{x + 10}" y="{y + 50}" font-family="Arial, sans-serif" font-size="8" fill="#475569">{t["sub"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(cards_svg)}

        <!-- Footer -->
        <rect x="25" y="240" width="542" height="22" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="296" y="255" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">CAPS Doctrine: Essential behavioural traits transforming commercial vision into sustainable enterprise</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"traits_{seed}_{highlight_trait}",
        "caption": title,
    }


def build_entrepreneur_vs_intrapreneur_matrix_svg(seed: int, highlight_entity: str = "ENTREPRENEUR") -> Dict[str, Any]:
    """Builds a comparative vector matrix analyzing Entrepreneur vs Intrapreneur dimensions."""
    rng = random.Random(seed)
    he = highlight_entity.upper().strip()

    title = f"Entrepreneur vs Intrapreneur Comparison Matrix (Seed {seed % 1000:03d})"

    is_entre = "ENTREPRENEUR" in he
    is_intra = "INTRAPRENEUR" in he or "CORPORATE" in he

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Column Headers -->
        <rect x="40" y="44" width="160" height="30" rx="3" fill="#F1F5F9" stroke="#CBD5E1"/>
        <text x="120" y="63" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">Dimension</text>

        <rect x="206" y="44" width="174" height="30" rx="3" fill="{'#EFF6FF' if is_entre else '#F1F5F9'}" stroke="{'#2563EB' if is_entre else '#CBD5E1'}" stroke-width="{'2' if is_entre else '1'}"/>
        <text x="293" y="63" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{'#1E40AF' if is_entre else '#0F172A'}" text-anchor="middle">ENTREPRENEUR</text>

        <rect x="386" y="44" width="174" height="30" rx="3" fill="{'#EFF6FF' if is_intra else '#F1F5F9'}" stroke="{'#2563EB' if is_intra else '#CBD5E1'}" stroke-width="{'2' if is_intra else '1'}"/>
        <text x="473" y="63" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{'#1E40AF' if is_intra else '#0F172A'}" text-anchor="middle">INTRAPRENEUR</text>

        <!-- Row 1: Setting -->
        <rect x="40" y="78" width="160" height="34" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="48" y="99" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A">Operating Environment</text>
        <rect x="206" y="78" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="214" y="99" font-family="Arial, sans-serif" font-size="8" fill="#334155">Starts own independent business</text>
        <rect x="386" y="78" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="394" y="99" font-family="Arial, sans-serif" font-size="8" fill="#334155">Acts innovatively inside existing firm</text>

        <!-- Row 2: Risk -->
        <rect x="40" y="114" width="160" height="34" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="48" y="135" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A">Financial Risk Exposure</text>
        <rect x="206" y="114" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="214" y="135" font-family="Arial, sans-serif" font-size="8" fill="#B91C1C">Bears 100% personal financial risk</text>
        <rect x="386" y="114" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="394" y="135" font-family="Arial, sans-serif" font-size="8" fill="#15803D">Company absorbs financial losses</text>

        <!-- Row 3: Capital & Resources -->
        <rect x="40" y="150" width="160" height="34" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="48" y="171" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A">Capital &amp; Resources</text>
        <rect x="206" y="150" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="214" y="171" font-family="Arial, sans-serif" font-size="8" fill="#334155">Must raise personal &amp; debt equity</text>
        <rect x="386" y="150" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="394" y="171" font-family="Arial, sans-serif" font-size="8" fill="#334155">Uses corporate budgets &amp; equipment</text>

        <!-- Row 4: Rewards -->
        <rect x="40" y="186" width="160" height="34" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="48" y="207" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A">Financial Reward</text>
        <rect x="206" y="186" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="214" y="207" font-family="Arial, sans-serif" font-size="8" fill="#1E40AF">Reaps all net profits &amp; equity value</text>
        <rect x="386" y="186" width="174" height="34" fill="#FFFFFF" stroke="#E2E8F0"/>
        <text x="394" y="207" font-family="Arial, sans-serif" font-size="8" fill="#1E40AF">Receives salary, bonus &amp; promotion</text>

        <!-- Footer -->
        <rect x="40" y="234" width="520" height="24" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="250" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Both roles are vital: Entrepreneurs create new ventures; Intrapreneurs drive corporate renewal and innovation</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"matrix_{seed}_{highlight_entity}",
        "caption": title,
    }


def build_economic_multiplier_ripple_svg(seed: int, highlight_ring: str = "JOBS") -> Dict[str, Any]:
    """Builds a vector diagram depicting the multiplier effect of entrepreneurship on the South African economy."""
    rng = random.Random(seed)
    hr = highlight_ring.upper().strip()

    title = f"Entrepreneurship Economic Multiplier Ripple (Seed {seed % 1000:03d})"

    nodes = [
        {"num": "1", "name": "Venture Creation", "desc": "Opportunity identified, capital pooled & business started", "hl": "VENTURE" in hr},
        {"num": "2", "name": "Direct Job Creation", "desc": "Employees hired, earning wages and learning workplace skills", "hl": "JOB" in hr},
        {"num": "3", "name": "Consumer Spending", "desc": "Salaries spent on retail, food, and local community services", "hl": "SPEND" in hr},
        {"num": "4", "name": "GDP Growth & Tax", "desc": "VAT, corporate tax, and personal income tax fund public services", "hl": "GDP" in hr or "TAX" in hr},
    ]

    nodes_svg = []
    for i, n in enumerate(nodes):
        y = 48 + i * 44
        bg = "#EFF6FF" if n["hl"] else "#F8FAFC"
        border = "#2563EB" if n["hl"] else "#CBD5E1"
        num_bg = "#2563EB" if n["hl"] else "#64748B"
        t_col = "#1E40AF" if n["hl"] else "#0F172A"

        nodes_svg.append(f'''
        <rect x="40" y="{y}" width="520" height="38" rx="4" fill="{bg}" stroke="{border}" stroke-width="{"1.5" if n["hl"] else "1"}"/>
        <rect x="50" y="{y + 6}" width="26" height="26" rx="3" fill="{num_bg}"/>
        <text x="63" y="{y + 23}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{n["num"]}</text>
        <text x="86" y="{y + 18}" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{t_col}">{n["name"]}</text>
        <text x="86" y="{y + 31}" font-family="Arial, sans-serif" font-size="8" fill="#475569">{n["desc"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(nodes_svg)}

        <!-- Footer -->
        <rect x="40" y="234" width="520" height="24" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="250" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Macro Impact: Entrepreneurs drive economic growth, combat poverty, and generate sovereign fiscal revenue</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"multiplier_{seed}_{highlight_ring}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_entrepreneur_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Topic 19 Entrepreneurial qualities."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify the specific entrepreneurial quality (e.g. calculated risk-taking, perseverance, flexibility) or economic role in question.",
        "tier_2": "Consider how the entrepreneur combines factors of production, handles failure, or differs from an intrapreneur.",
        "tier_3": "Evaluate entrepreneurial qualities, risk-return trade-offs, and venture viability criteria to eliminate invalid conclusions.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_ent_{subskill_id}_{seed}",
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

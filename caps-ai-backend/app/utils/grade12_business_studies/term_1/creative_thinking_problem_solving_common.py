"""Grade 12 Business Studies Term 1 Topic 6: Creative thinking & problem solving.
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
# South African Business Scenarios Bank for Creative Thinking & Problem Solving
# ---------------------------------------------------------------------------

ENTERPRISE_INNOVATION_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kudus Aerospace & Avionics Systems (Pty) Ltd",
        "sector": "Defense & Aviation Engineering",
        "city": "Centurion, Gauteng",
        "director": "Dr. Kgomotso Ramaphosa (Chief Innovation Officer)",
        "dilemma": "Developing lightweight, heat-resistant carbon-composite drone casings to compete with foreign aerospace contractors while facing budget constraints.",
        "technique_focus": "Delphi Technique & SCAMPER",
    },
    {
        "company": "Nandi Beverages & Botanical Infusions Ltd",
        "sector": "Fast-Moving Consumer Goods",
        "city": "Stellenbosch, Western Cape",
        "director": "Lindiwe van Niekerk (Head of Product Development)",
        "dilemma": "Arresting a 20% decline in conventional carbonated soda sales by innovating indigenous rooibos and honeybush functional sparkling wellness teas.",
        "technique_focus": "Brainstorming & Mind Mapping",
    },
    {
        "company": "Protea Micro-Fintech Solutions Corp",
        "sector": "Financial Technology & Digital Banking",
        "city": "Sandton, Gauteng",
        "director": "Sipho Khumalo (Director of Agile Strategy)",
        "dilemma": "Transitioning retail banking operations to an artificial intelligence fraud-detection architecture while overcoming resistance from senior underwriters.",
        "technique_focus": "Force Field Analysis & Nominal Group Technique",
    },
    {
        "company": "Mapungubwe Eco-Textiles & Apparel",
        "sector": "Sustainable Textile Manufacturing",
        "city": "Durban, KwaZulu-Natal",
        "director": "Fatima Moolla (Managing Director)",
        "dilemma": "Converting agricultural pineapple leaf waste into organic bio-textiles to replace imported cotton, requiring multi-disciplinary research collaboration.",
        "technique_focus": "Indigenous Knowledge Systems & Design Thinking",
    },
    {
        "company": "Highveld Cold-Chain Haulage & Logistics Ltd",
        "sector": "Freight Transport & Supply Chain",
        "city": "eMalahleni, Mpumalanga",
        "director": "Cobus Bester (Logistics Operations Lead)",
        "dilemma": "Eliminating temperature spikes during cross-border transit of fresh vaccines across remote border posts with intermittent electricity.",
        "technique_focus": "Delphi Technique & Six Thinking Hats",
    },
    {
        "company": "Venda Agro-Solar Microgrids Enterprise",
        "sector": "Renewable Energy & Agricultural Irrigation",
        "city": "Thohoyandou, Limpopo",
        "director": "Dr. Rendani Singo (Chief Technology Officer)",
        "dilemma": "Designing low-cost, theft-resistant communal solar water pumping stations for emerging macadamia and avocado farming cooperatives.",
        "technique_focus": "Force Field Analysis & SCAMPER",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_delphi_technique_seven_steps_flow_svg(
    active_step: Optional[int] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG flowchart illustrating the 7 sequential stages
    of the Delphi Technique:
    1. Define Problem -> 2. Select Experts -> 3. Questionnaire 1 -> 4. Collate & Summarize ->
    5. Questionnaire 2 (Feedback) -> 6. Iterative Consensus -> 7. Final Strategic Decision.
    """
    seed_val = seed if seed is not None else 101
    rng = random.Random(seed_val)
    delphi_token = f"DELPHI-{seed_val % 10000:04d}"
    hl_step = active_step if active_step is not None else (rng.randint(1, 7))

    steps = [
        {"num": 1, "title": "Define Strategic Problem", "sub": "Formulate core research question & scope"},
        {"num": 2, "title": "Select Expert Panel", "sub": "Recruit independent, anonymous subject experts"},
        {"num": 3, "title": "Design & Distribute Questionnaire 1", "sub": "Experts submit initial forecasts anonymously"},
        {"num": 4, "title": "Collate & Summarize Responses", "sub": "Central facilitator extracts trends & arguments"},
        {"num": 5, "title": "Distribute Questionnaire 2 with Feedback", "sub": "Experts review peer arguments & revise views"},
        {"num": 6, "title": "Iterative Convergence Rounds", "sub": "Repeat rounds until statistical consensus emerges"},
        {"num": 7, "title": "Formulate Final Strategic Decision", "sub": "Produce comprehensive consensus recommendations"},
    ]

    cards_svg = []
    y_start = 72
    box_h = 42
    gap = 8

    for i, s in enumerate(steps):
        y = y_start + i * (box_h + gap)
        is_hl = (s["num"] == hl_step)
        bg = "#EFF6FF" if is_hl else "#F8FAFC"
        border = "#2563EB" if is_hl else "#CBD5E1"
        badge_bg = "#1D4ED8" if is_hl else "#64748B"
        title_col = "#1E40AF" if is_hl else "#0F172A"

        card = f"""
        <!-- Step {s['num']} -->
        <rect x="40" y="{y}" width="500" height="{box_h}" rx="6" fill="{bg}" stroke="{border}" stroke-width="{'2.5' if is_hl else '1'}"/>
        <circle cx="68" cy="{y + box_h//2}" r="13" fill="{badge_bg}"/>
        <text x="68" y="{y + box_h//2 + 4}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s['num']}</text>
        <text x="96" y="{y + 18}" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="{title_col}">{s['title']}</text>
        <text x="96" y="{y + 32}" font-family="Arial, sans-serif" font-size="9.5" fill="#64748B">{s['sub']}</text>
        """
        cards_svg.append(card)

        # Connector arrow
        if i < len(steps) - 1:
            y_arr = y + box_h
            cards_svg.append(f"""
            <line x1="290" y1="{y_arr}" x2="290" y2="{y_arr + gap}" stroke="#94A3B8" stroke-width="1.5" marker-end="url(#arrowDelphi)"/>
            """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 440" width="100%">
    <defs>
        <marker id="arrowDelphi" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#94A3B8"/>
        </marker>
        <linearGradient id="headerGradDelphi" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1E3A8A"/>
            <stop offset="100%" stop-color="#3B82F6"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="440" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradDelphi)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">THE DELPHI TECHNIQUE: 7-STEP CONSENSUS CYCLE</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#BFDBFE">Anonymous Expert Convergence Architecture ({delphi_token})</text>
    
    <!-- Steps -->
    {''.join(cards_svg)}
</svg>"""
    return svg.strip()


def build_force_field_analysis_balance_svg(
    active_force: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG of Kurt Lewin's Force Field Analysis balance:
    Driving Forces (Pushing for Change) vs Restraining Forces (Resisting Change) with numerical weights.
    """
    seed_val = seed if seed is not None else 102
    rng = random.Random(seed_val)
    ffa_token = f"FFA-{seed_val % 10000:04d}"

    # Deterministic seed-varied weights
    w1 = 4 + (seed_val % 2)
    w2 = 3 + ((seed_val + 1) % 2)
    w3 = 4
    w4 = 3 + (seed_val % 2)
    w5 = 2 + ((seed_val + 2) % 3)
    w6 = 3

    sum_driving = w1 + w2 + w3
    sum_restraining = w4 + w5 + w6

    cx = 290
    y_start = 120

    driving = [
        {"name": "Cost Reduction Need", "weight": w1},
        {"name": "Competitor Digital Push", "weight": w2},
        {"name": "Executive Sponsorship", "weight": w3},
    ]

    restraining = [
        {"name": "Employee Fear of Unknown", "weight": w4},
        {"name": "High Initial Capex", "weight": w5},
        {"name": "Legacy Software Inertia", "weight": w6},
    ]

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <marker id="arrowDrive" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#15803D"/>
        </marker>
        <marker id="arrowRestrain" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 5 L 10 0 L 10 10 z" fill="#B91C1C"/>
        </marker>
        <linearGradient id="headerGradFFA" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0F172A"/>
            <stop offset="100%" stop-color="#334155"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradFFA)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">KURT LEWIN'S FORCE FIELD ANALYSIS (FFA)</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#94A3B8">Driving Forces vs Restraining Forces Equilibrium Model ({ffa_token})</text>
    
    <!-- Central Proposed Change Pillar -->
    <rect x="{cx - 45}" y="75" width="90" height="320" rx="8" fill="#F1F5F9" stroke="#64748B" stroke-width="2"/>
    <text x="{cx}" y="105" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="middle">PROPOSED</text>
    <text x="{cx}" y="122" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="middle">CHANGE</text>
    <text x="{cx}" y="140" font-family="Arial, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">(Current State)</text>
    
    <!-- Net Force Summary Badge -->
    <rect x="{cx - 40}" y="335" width="80" height="44" rx="6" fill="#1E293B"/>
    <text x="{cx}" y="352" font-family="Arial, sans-serif" font-size="8.5" fill="#94A3B8" text-anchor="middle">NET FORCE</text>
    <text x="{cx}" y="370" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="{'#4ADE80' if sum_driving >= sum_restraining else '#F87171'}" text-anchor="middle">+{sum_driving - sum_restraining}</text>
    
    <!-- Left Column: Driving Forces (Green -> Pushing Right) -->
    <rect x="30" y="75" width="190" height="40" rx="6" fill="#DCFCE7" stroke="#16A34A" stroke-width="1.5"/>
    <text x="125" y="94" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#15803D" text-anchor="middle">DRIVING FORCES (+)</text>
    <text x="125" y="107" font-family="Arial, sans-serif" font-size="8.5" fill="#166534" text-anchor="middle">Total Weight: {sum_driving}/15</text>
    
    <!-- Driving Force 1 -->
    <rect x="30" y="130" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="40" y="148" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{driving[0]['name']}</text>
    <text x="40" y="162" font-family="Arial, sans-serif" font-size="9" fill="#15803D">Weight: {w1}/5</text>
    <line x1="170" y1="151" x2="{cx - 50}" y2="151" stroke="#15803D" stroke-width="{w1 + 1}" marker-end="url(#arrowDrive)"/>
    
    <!-- Driving Force 2 -->
    <rect x="30" y="195" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="40" y="213" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{driving[1]['name']}</text>
    <text x="40" y="227" font-family="Arial, sans-serif" font-size="9" fill="#15803D">Weight: {w2}/5</text>
    <line x1="170" y1="216" x2="{cx - 50}" y2="216" stroke="#15803D" stroke-width="{w2 + 1}" marker-end="url(#arrowDrive)"/>
    
    <!-- Driving Force 3 -->
    <rect x="30" y="260" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="40" y="278" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{driving[2]['name']}</text>
    <text x="40" y="292" font-family="Arial, sans-serif" font-size="9" fill="#15803D">Weight: {w3}/5</text>
    <line x1="170" y1="281" x2="{cx - 50}" y2="281" stroke="#15803D" stroke-width="{w3 + 1}" marker-end="url(#arrowDrive)"/>
    
    <!-- Right Column: Restraining Forces (Red <- Pushing Left) -->
    <rect x="360" y="75" width="190" height="40" rx="6" fill="#FEE2E2" stroke="#DC2626" stroke-width="1.5"/>
    <text x="455" y="94" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#B91C1C" text-anchor="middle">RESTRAINING FORCES (-)</text>
    <text x="455" y="107" font-family="Arial, sans-serif" font-size="8.5" fill="#991B1B" text-anchor="middle">Total Weight: {sum_restraining}/15</text>
    
    <!-- Restraining Force 1 -->
    <rect x="410" y="130" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="420" y="148" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{restraining[0]['name']}</text>
    <text x="420" y="162" font-family="Arial, sans-serif" font-size="9" fill="#B91C1C">Weight: {w4}/5</text>
    <line x1="410" y1="151" x2="{cx + 50}" y2="151" stroke="#B91C1C" stroke-width="{w4 + 1}" marker-start="url(#arrowRestrain)"/>
    
    <!-- Restraining Force 2 -->
    <rect x="410" y="195" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="420" y="213" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{restraining[1]['name']}</text>
    <text x="420" y="227" font-family="Arial, sans-serif" font-size="9" fill="#B91C1C">Weight: {w5}/5</text>
    <line x1="410" y1="216" x2="{cx + 50}" y2="216" stroke="#B91C1C" stroke-width="{w5 + 1}" marker-start="url(#arrowRestrain)"/>
    
    <!-- Restraining Force 3 -->
    <rect x="410" y="260" width="140" height="42" rx="6" fill="#F8FAFC" stroke="#CBD5E1"/>
    <text x="420" y="278" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E293B">{restraining[2]['name']}</text>
    <text x="420" y="292" font-family="Arial, sans-serif" font-size="9" fill="#B91C1C">Weight: {w6}/5</text>
    <line x1="410" y1="281" x2="{cx + 50}" y2="281" stroke="#B91C1C" stroke-width="{w6 + 1}" marker-start="url(#arrowRestrain)"/>
</svg>"""
    return svg.strip()


def build_creative_problem_solving_funnel_svg(
    active_phase: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG showing the 4-phase Creative Problem Solving Funnel:
    1. Problem Identification -> 2. Divergent Ideation (Brainstorming/SCAMPER) ->
    3. Convergent Evaluation (Delphi/NGT) -> 4. Action Plan Implementation.
    """
    seed_val = seed if seed is not None else 103
    rng = random.Random(seed_val)
    funnel_token = f"CPS-{seed_val % 10000:04d}"

    phases = [
        {"num": 1, "title": "Problem Definition & Root-Cause Analysis", "sub": "Identify root causes (5 Whys / Fishbone)", "color": "#1E3A8A", "w": 480},
        {"num": 2, "title": "Divergent Ideation & Creative Expansion", "sub": "Unrestricted idea generation (Brainstorming, SCAMPER, Mind Mapping)", "color": "#0284C7", "w": 380},
        {"num": 3, "title": "Convergent Filtering & Prioritization", "sub": "Objective screening & consensus (Delphi, NGT, Force Field)", "color": "#0D9488", "w": 280},
        {"num": 4, "title": "Action Plan Implementation & Monitoring", "sub": "Execute selected strategy, assign milestones & review KPIs", "color": "#15803D", "w": 180},
    ]

    cards_svg = []
    y_start = 75
    h_box = 64
    gap = 14

    for i, p in enumerate(phases):
        y = y_start + i * (h_box + gap)
        is_hl = bool(active_phase and str(i+1) in active_phase)
        x = (580 - p["w"]) // 2

        card = f"""
        <!-- Phase {p['num']}: {p['title']} -->
        <rect x="{x}" y="{y}" width="{p['w']}" height="{h_box}" rx="8" fill="{ '#EFF6FF' if is_hl else '#F8FAFC' }" stroke="{p['color']}" stroke-width="{ '2.5' if is_hl else '1.5' }"/>
        <rect x="{x + 12}" y="{y + 14}" width="26" height="26" rx="6" fill="{p['color']}"/>
        <text x="{x + 25}" y="{y + 32}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{p['num']}</text>
        <text x="{x + 48}" y="{y + 24}" font-family="Arial, sans-serif" font-size="11.5" font-weight="bold" fill="{p['color']}">{p['title']}</text>
        <text x="{x + 48}" y="{y + 44}" font-family="Arial, sans-serif" font-size="9.5" fill="#475569">{p['sub']}</text>
        """
        cards_svg.append(card)

        # Connector arrow
        if i < len(phases) - 1:
            y_arr = y + h_box
            cards_svg.append(f"""
            <line x1="290" y1="{y_arr}" x2="290" y2="{y_arr + gap}" stroke="#94A3B8" stroke-width="2" marker-end="url(#arrowFunnel)"/>
            """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <marker id="arrowFunnel" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#94A3B8"/>
        </marker>
        <linearGradient id="headerGradFunnel" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#0284C7"/>
            <stop offset="100%" stop-color="#0D9488"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradFunnel)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">THE CREATIVE PROBLEM-SOLVING FUNNEL</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#CCFBF1">Divergent Ideation to Convergent Strategic Execution ({funnel_token})</text>
    
    <!-- Funnel Phases -->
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
    term: int = 1,
) -> Dict[str, Any]:
    """Helper to assemble a fully-compliant 6-Pillar question dictionary for Grade 12 Business Studies Topic 6."""
    if not hints:
        hints = [
            f"Analyze the scenario using creative problem-solving and innovation theory ({title}).",
            "Consider techniques like the Delphi method (anonymous consensus), Force Field Analysis (driving vs restraining), or SCAMPER.",
            "Eliminate options that confuse group brainstorming techniques, anonymous Delphi consensus, or Force Field driving/restraining forces.",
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
                    "description": "Correctly applies creative problem-solving techniques or evaluates innovation strategy.",
                    "marks": 2,
                }
            ],
        },
    }

    if diagram_spec:
        q["diagram_spec"] = diagram_spec

    return q

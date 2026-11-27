"""Grade 10 Business Studies Term 2/3 Topic 9: Business Opportunities & Related Factors.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 2/04. Business opportunities & related factors.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional

TERM = 2  # Mapped in CAPS Term 2/3 curriculum rotation
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Business opportunities & related factors"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_swot_opportunity_matrix_svg(
    focus_quadrant: str = "Opportunities",
    enterprise_name: str = "Phakama Ventures",
    seed: int = 101,
) -> str:
    """Builds a publication-grade 4-Quadrant SWOT Strategic Opportunity Matrix SVG.

    Quadrants:
    - Top-Left: Strengths (Internal, Helpful) - Emerald
    - Top-Right: Weaknesses (Internal, Harmful) - Amber
    - Bottom-Left: Opportunities (External, Helpful) - Blue
    - Bottom-Right: Threats (External, Harmful) - Rose
    """
    rng = random.Random(seed)
    fq = focus_quadrant.lower()

    # Determine highlights
    is_s = "strength" in fq
    is_w = "weakness" in fq
    is_o = "opportunit" in fq
    is_t = "threat" in fq

    s_border = "#059669" if is_s else "#CBD5E1"
    s_bg = "#ECFDF5" if is_s else "#FFFFFF"
    w_border = "#D97706" if is_w else "#CBD5E1"
    w_bg = "#FFFBEB" if is_w else "#FFFFFF"
    o_border = "#2563EB" if is_o else "#CBD5E1"
    o_bg = "#EFF6FF" if is_o else "#FFFFFF"
    t_border = "#DC2626" if is_t else "#CBD5E1"
    t_bg = "#FEF2F2" if is_t else "#FFFFFF"

    # Seed-varied items
    strength_items = rng.choice([
        ["Experienced baking artisans", "Proprietary secret recipe", "Zero corporate debt"],
        ["Prime high-footfall location", "Strong community reputation", "Exclusive supplier discounts"],
        ["Modern automated machinery", "High worker morale", "Loyal registered customer base"],
    ])
    weakness_items = rng.choice([
        ["Limited initial startup capital", "No established digital website", "Single delivery vehicle"],
        ["Small storage warehousing space", "High staff turnover in sales", "Lack of formal marketing plan"],
        ["Outdated accounting software", "Reliance on one key manager", "No backup electricity generator"],
    ])
    opportunity_items = rng.choice([
        ["Surging demand for organic snacks", "Competitor supermarket closure", "New municipal taxi rank nearby"],
        ["Government small business grant", "Untapped catering market niche", "Partnership with local schools"],
        ["Rising home delivery trends", "Growing tourist eco-lodges", "Export subsidy for processed fruit"],
    ])
    threat_items = rng.choice([
        ["Frequent municipal load-shedding", "Aggressive supermarket price war", "Rising petrol transport costs"],
        ["Local crime and burglary risks", "Stringent new health bylaws", "Inflation dampening buying power"],
        ["Unreliable municipal water supply", "Counterfeit knock-offs in stalls", "High road freight tolls"],
    ])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <defs>
    <filter id="swotShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="290" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">SWOT OPPORTUNITY ANALYSIS</text>

  <rect x="328" y="24" width="244" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="340" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">VENTURE: {html.escape(enterprise_name[:24])}</text>

  <!-- Locus Axis Labels -->
  <!-- Internal / External Vertical Bar -->
  <g transform="translate(24, 75)">
    <rect width="20" height="155" rx="4" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1"/>
    <text x="10" y="85" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#475569" text-anchor="middle" transform="rotate(-90 10 85)">INTERNAL</text>

    <rect y="165" width="20" height="155" rx="4" fill="#F1F5F9" stroke="#E2E8F0" stroke-width="1"/>
    <text x="10" y="250" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#475569" text-anchor="middle" transform="rotate(-90 10 250)">EXTERNAL</text>
  </g>

  <!-- 4 Quadrants -->
  <!-- 1. STRENGTHS (Top Left) -->
  <g transform="translate(52, 75)" filter="url(#swotShadow)">
    <rect width="255" height="155" rx="8" fill="{s_bg}" stroke="{s_border}" stroke-width="{2.5 if is_s else 1.5}"/>
    <rect width="255" height="28" rx="8" fill="{'#D1FAE5' if is_s else '#F0FDF4'}"/>
    <text x="12" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#047857">STRENGTHS (Internal Advantage)</text>
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#065F46">• {html.escape(strength_items[0])}</text>
    <text x="14" y="78" font-family="system-ui, sans-serif" font-size="10" fill="#065F46">• {html.escape(strength_items[1])}</text>
    <text x="14" y="104" font-family="system-ui, sans-serif" font-size="10" fill="#065F46">• {html.escape(strength_items[2])}</text>
    <rect x="12" y="125" width="231" height="20" rx="4" fill="#ECFDF5"/>
    <text x="127" y="139" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#047857" text-anchor="middle">Leverage to exploit market opportunities</text>
  </g>

  <!-- 2. WEAKNESSES (Top Right) -->
  <g transform="translate(317, 75)" filter="url(#swotShadow)">
    <rect width="255" height="155" rx="8" fill="{w_bg}" stroke="{w_border}" stroke-width="{2.5 if is_w else 1.5}"/>
    <rect width="255" height="28" rx="8" fill="{'#FEF3C7' if is_w else '#FFFBEB'}"/>
    <text x="12" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#B45309">WEAKNESSES (Internal Limitation)</text>
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#92400E">• {html.escape(weakness_items[0])}</text>
    <text x="14" y="78" font-family="system-ui, sans-serif" font-size="10" fill="#92400E">• {html.escape(weakness_items[1])}</text>
    <text x="14" y="104" font-family="system-ui, sans-serif" font-size="10" fill="#92400E">• {html.escape(weakness_items[2])}</text>
    <rect x="12" y="125" width="231" height="20" rx="4" fill="#FFFBEB"/>
    <text x="127" y="139" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#B45309" text-anchor="middle">Remediate before aggressive scaling</text>
  </g>

  <!-- 3. OPPORTUNITIES (Bottom Left) -->
  <g transform="translate(52, 240)" filter="url(#swotShadow)">
    <rect width="255" height="155" rx="8" fill="{o_bg}" stroke="{o_border}" stroke-width="{2.5 if is_o else 1.5}"/>
    <rect width="255" height="28" rx="8" fill="{'#DBEAFE' if is_o else '#EFF6FF'}"/>
    <text x="12" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">OPPORTUNITIES (External Potential)</text>
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#1E40AF">• {html.escape(opportunity_items[0])}</text>
    <text x="14" y="78" font-family="system-ui, sans-serif" font-size="10" fill="#1E40AF">• {html.escape(opportunity_items[1])}</text>
    <text x="14" y="104" font-family="system-ui, sans-serif" font-size="10" fill="#1E40AF">• {html.escape(opportunity_items[2])}</text>
    <rect x="12" y="125" width="231" height="20" rx="4" fill="#EFF6FF"/>
    <text x="127" y="139" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#1D4ED8" text-anchor="middle">Market gaps to capture for revenue growth</text>
  </g>

  <!-- 4. THREATS (Bottom Right) -->
  <g transform="translate(317, 240)" filter="url(#swotShadow)">
    <rect width="255" height="155" rx="8" fill="{t_bg}" stroke="{t_border}" stroke-width="{2.5 if is_t else 1.5}"/>
    <rect width="255" height="28" rx="8" fill="{'#FEE2E2' if is_t else '#FEF2F2'}"/>
    <text x="12" y="19" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#B91C1C">THREATS (External Risk)</text>
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#991B1B">• {html.escape(threat_items[0])}</text>
    <text x="14" y="78" font-family="system-ui, sans-serif" font-size="10" fill="#991B1B">• {html.escape(threat_items[1])}</text>
    <text x="14" y="104" font-family="system-ui, sans-serif" font-size="10" fill="#991B1B">• {html.escape(threat_items[2])}</text>
    <rect x="12" y="125" width="231" height="20" rx="4" fill="#FEF2F2"/>
    <text x="127" y="139" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#B91C1C" text-anchor="middle">Develop defensive contingency buffers</text>
  </g>

  <!-- Footer / Seed Badge -->
  <g transform="translate(40, 424)">
    <rect width="520" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#475569">Decision Focus: {html.escape(focus_quadrant.upper())}</text>
    <rect x="430" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="469" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_feasibility_viability_balance_svg(
    feasible_score: int = 85,
    viable_score: int = 75,
    venture_name: str = "Mzansi Solar Tech",
    seed: int = 101,
) -> str:
    """Builds a dual-pan Decision Balance Scale SVG weighing Feasibility vs Viability."""
    rng = random.Random(seed)
    # Balance arm tilt angle (-8 to +8 degrees)
    diff = feasible_score - viable_score
    tilt = max(-8, min(8, diff * 0.4))

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <defs>
    <filter id="scaleShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">FEASIBILITY vs VIABILITY ASSESSMENT</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#047857">VENTURE: {html.escape(venture_name[:22])}</text>

  <!-- Central Pivot Stand -->
  <g transform="translate(300, 110)">
    <!-- Base -->
    <path d="M -40 220 L 40 220 L 20 160 L -20 160 Z" fill="#334155"/>
    <rect x="-6" y="20" width="12" height="150" fill="#475569" rx="2"/>
    <circle cx="0" cy="20" r="10" fill="#1E293B" stroke="#94A3B8" stroke-width="2"/>
  </g>

  <!-- Tilting Balance Beam -->
  <g transform="translate(300, 130) rotate({tilt})">
    <rect x="-190" y="-5" width="380" height="10" rx="3" fill="#1E293B"/>

    <!-- Left Fulcrum Hook (Feasibility) -->
    <line x1="-170" y1="5" x2="-170" y2="45" stroke="#64748B" stroke-width="2"/>
    <!-- Right Fulcrum Hook (Viability) -->
    <line x1="170" y1="5" x2="170" y2="45" stroke="#64748B" stroke-width="2"/>
  </g>

  <!-- Left Pan: FEASIBILITY (Can we do it technically/operationally?) -->
  <g transform="translate(40, {175 - int(tilt * 3.5)})" filter="url(#scaleShadow)">
    <rect width="215" height="155" rx="8" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2"/>
    <rect width="215" height="30" rx="8" fill="#EFF6FF"/>
    <text x="107" y="20" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8" text-anchor="middle">FEASIBILITY (Technical/Practical)</text>
    
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Technical know-how &amp; skills</text>
    <text x="14" y="74" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Machinery &amp; production capacity</text>
    <text x="14" y="96" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Raw material supply chain access</text>
    <text x="14" y="118" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Legal compliance &amp; zoning permits</text>

    <rect x="12" y="128" width="191" height="20" rx="4" fill="#DBEAFE"/>
    <text x="107" y="142" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1E40AF" text-anchor="middle">FEASIBILITY SCORE: {feasible_score}%</text>
  </g>

  <!-- Right Pan: VIABILITY (Will it generate sustained profits & cash?) -->
  <g transform="translate(345, {175 + int(tilt * 3.5)})" filter="url(#scaleShadow)">
    <rect width="215" height="155" rx="8" fill="#FFFFFF" stroke="#10B981" stroke-width="2"/>
    <rect width="215" height="30" rx="8" fill="#ECFDF5"/>
    <text x="107" y="20" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#047857" text-anchor="middle">VIABILITY (Commercial/Financial)</text>
    
    <text x="14" y="52" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Sufficient paying customer demand</text>
    <text x="14" y="74" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Profitable pricing &gt; unit cost</text>
    <text x="14" y="96" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Sustainable positive cash flow</text>
    <text x="14" y="118" font-family="system-ui, sans-serif" font-size="10" fill="#334155">• Attractive return on investment (ROI)</text>

    <rect x="12" y="128" width="191" height="20" rx="4" fill="#D1FAE5"/>
    <text x="107" y="142" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#065F46" text-anchor="middle">VIABILITY SCORE: {viable_score}%</text>
  </g>

  <!-- Bottom Synthesis Banner -->
  <g transform="translate(40, 424)">
    <rect width="520" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Golden Rule: An idea must be BOTH Feasible AND Viable to greenlight</text>
    <rect x="430" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="469" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_market_research_funnel_svg(
    active_stage: str = "Research Instruments",
    tool_type: str = "Questionnaires",
    seed: int = 101,
) -> str:
    """Builds a 5-Stage Market Opportunity Research Funnel SVG."""
    rng = random.Random(seed)
    stages = [
        ("1. Unmet Needs", "Market Gap Identification", "#3B82F6"),
        ("2. Research Tools", "Questionnaire / Interview", "#8B5CF6"),
        ("3. Data & Ethics", "POPIA & Consent Protocol", "#EC4899"),
        ("4. SWOT & Market", "Feasibility & Viability", "#F59E0B"),
        ("5. Greenlight", "Venture Commercial Launch", "#10B981"),
    ]

    cards = []
    y_start = 75
    card_h = 58
    gap = 10

    for i, (title, sub, col) in enumerate(stages):
        y = y_start + i * (card_h + gap)
        is_cur = (title.split(".")[1].strip().lower() in active_stage.lower() or active_stage.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        border_col = col if is_cur else "#E2E8F0"
        bg_col = "#FFFFFF" if not is_cur else "#F8FAFC"

        # Width decreases slightly down the funnel
        w = 540 - i * 36
        x = 30 + (i * 18)

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{card_h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="8" height="{card_h}" rx="3" fill="{col}"/>
      <circle cx="34" cy="{card_h/2}" r="14" fill="{col}"/>
      <text x="34" y="{card_h/2 + 4}" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{i+1}</text>

      <text x="60" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#0F172A">{html.escape(title)}</text>
      <text x="60" y="44" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">{html.escape(sub)}</text>

      <rect x="{w - 140}" y="16" width="125" height="26" rx="4" fill="#F1F5F9" stroke="#CBD5E1" stroke-width="1"/>
      <text x="{w - 77}" y="33" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#334155" text-anchor="middle">{'ACTIVE FOCUS' if is_cur else 'Funnel Stage'}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="300" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">MARKET OPPORTUNITY RESEARCH FUNNEL</text>

  <rect x="338" y="24" width="234" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="350" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">TOOL: {html.escape(tool_type.upper()[:24])}</text>

  <!-- Funnel Cards -->
  {''.join(cards)}

  <!-- Footer -->
  <g transform="translate(40, 424)">
    <rect width="520" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#475569">Research Protocol Standard: Informed Consent &amp; POPIA Compliance</text>
    <rect x="430" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="469" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Scenarios Bank
# ---------------------------------------------------------------------------

OPPORTUNITY_VENTURES = [
    {"name": "Soweto Solar Bicycles", "location": "Soweto, Gauteng", "product": "Solar-powered cargo e-bikes for township food couriers", "entrepreneur": "Kagiso Molefe"},
    {"name": "Boland Eco-Packaging", "location": "Paarl, Western Cape", "product": "Biodegradable grape-pulp shipping trays for wine exporters", "entrepreneur": "Anika Du Plessis"},
    {"name": "Durban Cold-Chain Express", "location": "Durban, KwaZulu-Natal", "product": "Mobile battery-cooled fish storage containers for harbour traders", "entrepreneur": "Sipho Khuzwayo"},
    {"name": "Polokwane Agro-Dryers", "location": "Polokwane, Limpopo", "product": "Solar dehydrators for rural tomato and mango smallholders", "entrepreneur": "Mpho Ramabulana"},
    {"name": "Gqeberha EV Micro-Parts", "location": "Gqeberha, Eastern Cape", "product": "Custom recycled plastic clips for electric vehicle wiring", "entrepreneur": "Brandon Botha"},
    {"name": "Nelspruit Macadamia Fuel", "location": "Nelspruit, Mpumalanga", "product": "Pressed biofuel briquettes from discarded nut shells", "entrepreneur": "Lindiwe Nkosi"},
    {"name": "Kimberley Drone Logistics", "location": "Kimberley, Northern Cape", "product": "Automated drone delivery of emergency medical supplies to remote clinics", "entrepreneur": "Tariq Adams"},
    {"name": "Mahikeng Grain Storage", "location": "Mahikeng, North West", "product": "Modular pest-proof hermetic grain silos for communal maize farmers", "entrepreneur": "Lesedi Kgosi"},
]


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    question_text: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    diagram_svg: str,
    hints: List[str],
    misconception_tags: List[str],
    difficulty: str = "medium",
    duration_mins: int = 4,
    marks: int = 4,
) -> Dict[str, Any]:
    """Assembles a strictly-compliant 6-pillar question payload."""
    clean_options = [opt.strip() for opt in options]
    clean_correct = correct_answer.strip()
    if clean_correct not in clean_options:
        raise ValueError(f"Correct answer '{clean_correct}' not found in options: {clean_options}")

    return {
        "term": TERM,
        "caps_weight_percent": CAPS_WEIGHT_PERCENT,
        "suggested_duration_mins": duration_mins,
        "mode": f"elementary_{subskill_id}",
        "subskill": subskill_id,
        "subskill_id": subskill_id,
        "difficulty": difficulty,
        "marks": marks,
        "question_text": question_text.strip(),
        "options": clean_options,
        "correct_answer": clean_correct,
        "explanation": explanation.strip(),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": diagram_svg,
            "diagram_role": "context",
        },
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": {
            "type": "multiple_choice",
            "total_marks": marks,
            "criteria": [
                f"Identify the correct concept or solution for '{subskill_id}' [2 marks]",
                "Distinguish accurate business opportunity or research principle from common distractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

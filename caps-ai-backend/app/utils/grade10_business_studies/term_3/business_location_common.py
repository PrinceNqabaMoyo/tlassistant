"""Grade 10 Business Studies Term 2/3 Topic 10: Business Location Decisions.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 2/05. Business location decisions.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional

TERM = 2  # South African National Curriculum Standards rotation
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Business location decisions"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_location_weighting_matrix_svg(
    site_a_score: int = 84,
    site_b_score: int = 71,
    active_factor: str = "Transport & Logistics",
    seed: int = 101,
) -> str:
    """Builds a Multi-Criteria Location Evaluation Matrix SVG comparing two candidate sites."""
    rng = random.Random(seed)

    criteria = [
        ("Raw Materials Proximity", 20, rng.randint(70, 95), rng.randint(50, 75)),
        ("Transport & Logistics", 20, rng.randint(65, 90), rng.randint(60, 85)),
        ("Infrastructure & Power", 15, rng.randint(75, 95), rng.randint(60, 80)),
        ("Labour Availability", 15, rng.randint(60, 85), rng.randint(70, 95)),
        ("Customer Market Access", 15, rng.randint(55, 80), rng.randint(75, 95)),
        ("Security & Rates", 15, rng.randint(70, 90), rng.randint(50, 70)),
    ]

    rows = []
    y_start = 85
    row_h = 42

    for i, (name, wt, s_a, s_b) in enumerate(criteria):
        y = y_start + i * (row_h + 8)
        is_active = (name.lower() in active_factor.lower() or active_factor.lower() in name.lower())
        bg_col = "#FEF2F2" if is_active else ("#F8FAFC" if i % 2 == 0 else "#FFFFFF")
        stroke_col = "#DC2626" if is_active else "#E2E8F0"
        stroke_w = "2" if is_active else "1"

        # Bar widths for Site A (Blue) and Site B (Amber)
        bar_a_w = int(s_a * 0.9)
        bar_b_w = int(s_b * 0.9)

        rows.append(f"""
    <g transform="translate(30, {y})">
      <rect width="540" height="{row_h}" rx="6" fill="{bg_col}" stroke="{stroke_col}" stroke-width="{stroke_w}"/>
      <text x="14" y="25" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="{'#B91C1C' if is_active else '#0F172A'}">{html.escape(name)} ({wt}%)</text>
      
      <!-- Site A Bar -->
      <rect x="230" y="8" width="{bar_a_w}" height="11" rx="3" fill="#2563EB"/>
      <text x="{235 + bar_a_w}" y="18" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#1D4ED8">{s_a}%</text>

      <!-- Site B Bar -->
      <rect x="230" y="23" width="{bar_b_w}" height="11" rx="3" fill="#D97706"/>
      <text x="{235 + bar_b_w}" y="33" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#B45309">{s_b}%</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">LOCATION MULTI-CRITERIA DECISION MATRIX</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_factor.upper()[:22])}</text>

  <!-- Legend -->
  <g transform="translate(30, 64)">
    <circle cx="10" cy="8" r="5" fill="#2563EB"/>
    <text x="20" y="12" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Site A: Industrial Zone (Total Weighted: {site_a_score}%)</text>

    <circle cx="280" cy="8" r="5" fill="#D97706"/>
    <text x="290" y="12" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Site B: Commercial Centre (Total: {site_b_score}%)</text>
  </g>

  <!-- Matrix Rows -->
  {''.join(rows)}

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#475569">Decision Rule: Highest weighted score determines optimal location</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_spatial_location_catchment_svg(
    business_type: str = "Manufacturing",
    active_node: str = "Highway Node",
    seed: int = 101,
) -> str:
    """Builds a Spatial Geographic Catchment & Transport Node Map SVG."""
    rng = random.Random(seed)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <defs>
    <filter id="mapShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="290" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">SPATIAL LOCATION CATCHMENT MAP</text>

  <rect x="328" y="24" width="244" height="32" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="340" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#047857">SECTOR: {html.escape(business_type.upper())}</text>

  <!-- Concentric Catchment Radii (Center 290, 240) -->
  <circle cx="290" cy="240" r="145" fill="none" stroke="#E2E8F0" stroke-width="1.5" stroke-dasharray="4 4"/>
  <circle cx="290" cy="240" r="100" fill="none" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"/>
  <circle cx="290" cy="240" r="55" fill="none" stroke="#94A3B8" stroke-width="1.5"/>

  <text x="290" y="85" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">20 km Outer Catchment</text>
  <text x="290" y="130" font-family="system-ui, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">10 km Regional Catchment</text>
  <text x="290" y="175" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">5 km Immediate Catchment</text>

  <!-- National Highway Arterial (Yellow/Orange diagonal) -->
  <path d="M 50 390 L 530 90" stroke="#F59E0B" stroke-width="14" stroke-linecap="round" opacity="0.4"/>
  <path d="M 50 390 L 530 90" stroke="#B45309" stroke-width="2" stroke-linecap="round"/>
  <text x="490" y="115" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#B45309">N-Highway</text>

  <!-- Railway Freight Line (Dotted black line) -->
  <path d="M 60 120 Q 280 200 520 380" fill="none" stroke="#334155" stroke-width="3" stroke-dasharray="6 4"/>
  <text x="80" y="110" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#334155">Freight Rail Siding</text>

  <!-- Nodes / Hubs -->
  <!-- 1. Central Business District (CBD) -->
  <g transform="translate(250, 210)" filter="url(#mapShadow)">
    <rect width="80" height="60" rx="6" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2"/>
    <text x="40" y="24" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#1D4ED8" text-anchor="middle">CBD CORE</text>
    <text x="40" y="44" font-family="system-ui, sans-serif" font-size="8" fill="#475569" text-anchor="middle">High Footfall</text>
  </g>

  <!-- 2. Industrial SEZ Park (North East) -->
  <g transform="translate(410, 140)" filter="url(#mapShadow)">
    <rect width="110" height="65" rx="6" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
    <text x="55" y="24" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#047857" text-anchor="middle">INDUSTRIAL SEZ</text>
    <text x="55" y="42" font-family="system-ui, sans-serif" font-size="8" fill="#475569" text-anchor="middle">3-Phase Power</text>
    <text x="55" y="56" font-family="system-ui, sans-serif" font-size="8" fill="#047857" text-anchor="middle">Tax Rebates</text>
  </g>

  <!-- 3. Commuter Taxi Rank / Transit Hub (South West) -->
  <g transform="translate(90, 260)" filter="url(#mapShadow)">
    <rect width="115" height="60" rx="6" fill="#FFFFFF" stroke="#D97706" stroke-width="2"/>
    <text x="57" y="24" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#B45309" text-anchor="middle">TRANSIT HUB</text>
    <text x="57" y="44" font-family="system-ui, sans-serif" font-size="8" fill="#475569" text-anchor="middle">Taxi &amp; Rail Terminus</text>
  </g>

  <!-- 4. Residential Catchment (South East) -->
  <g transform="translate(360, 310)" filter="url(#mapShadow)">
    <rect width="120" height="55" rx="6" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="2"/>
    <text x="60" y="24" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#6D28D9" text-anchor="middle">TOWNSHIP SUBURB</text>
    <text x="60" y="44" font-family="system-ui, sans-serif" font-size="8" fill="#475569" text-anchor="middle">Labour Pool &amp; Retail</text>
  </g>

  <!-- Active Focus Pin -->
  <g transform="translate(290, 240)">
    <circle cx="0" cy="0" r="8" fill="#DC2626"/>
    <circle cx="0" cy="0" r="16" fill="none" stroke="#DC2626" stroke-width="2" opacity="0.6"/>
  </g>

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Active Spatial Anchor: {html.escape(active_node)}</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_retail_vs_manufacturing_tree_svg(
    business_sector: str = "Manufacturing",
    primary_factor: str = "Raw Materials",
    seed: int = 101,
) -> str:
    """Builds a Sector Location Decision Tree SVG comparing requirements across sectors."""
    rng = random.Random(seed)

    sectors = [
        ("Manufacturing", "Raw materials, heavy power, transport access, zoning", "#059669"),
        ("Retail Store", "Customer footfall, visibility, parking, safety", "#2563EB"),
        ("Service Office", "Prestige address, client parking, digital fibre", "#7C3AED"),
        ("E-Commerce / Dark Hub", "Cheap outer warehouse rent, highway arterial access", "#D97706"),
    ]

    cards = []
    y_start = 85
    card_h = 68
    gap = 12

    for i, (sec, desc, col) in enumerate(sectors):
        y = y_start + i * (card_h + gap)
        is_cur = (sec.lower() in business_sector.lower() or business_sector.lower() in sec.lower())
        b_w = "2.5" if is_cur else "1"
        b_col = col if is_cur else "#CBD5E1"
        bg_col = "#FFFFFF" if not is_cur else "#F8FAFC"

        cards.append(f"""
    <g transform="translate(30, {y})">
      <rect width="540" height="{card_h}" rx="6" fill="{bg_col}" stroke="{b_col}" stroke-width="{b_w}"/>
      <rect width="8" height="{card_h}" rx="3" fill="{col}"/>
      
      <circle cx="34" cy="{card_h/2}" r="15" fill="{col}"/>
      <text x="34" y="{card_h/2 + 5}" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{i+1}</text>

      <text x="60" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0F172A">{html.escape(sec)}</text>
      <text x="60" y="50" font-family="system-ui, sans-serif" font-size="10" fill="#475569">{html.escape(desc)}</text>

      <rect x="420" y="20" width="105" height="28" rx="4" fill="{'#EFF6FF' if is_cur else '#F1F5F9'}" stroke="{col if is_cur else '#CBD5E1'}" stroke-width="1"/>
      <text x="472" y="38" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{'ACTIVE TARGET' if is_cur else 'Sector Archetype'}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">SECTOR LOCATION DECISION TREE</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">PRIMARY: {html.escape(primary_factor.upper()[:22])}</text>

  <!-- Sector Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Principle: Location requirements differ drastically depending on business activity</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Scenarios Bank
# ---------------------------------------------------------------------------

LOCATION_VENTURES = [
    {"name": "Elandsfontein Steel Works", "location": "Germiston, Gauteng", "sector": "Heavy Manufacturing", "activity": "Structural steel beam fabrication", "owner": "Mr Van Zyl"},
    {"name": "Tshwane Organic Juicery", "location": "Pretoria East, Gauteng", "sector": "Food & Beverage Retail", "activity": "Fresh cold-pressed fruit juices", "owner": "Ms Mokoena"},
    {"name": "Saldanha Marine Feeds", "location": "Saldanha Bay, Western Cape", "sector": "Agro-Processing", "activity": "Fish meal and aquaculture pellets", "owner": "Mr Louw"},
    {"name": "Durban Central Boutique", "location": "Florida Road, Durban", "sector": "Fashion Retail", "activity": "Designer South African apparel", "owner": "Mrs Naidoo"},
    {"name": "Coega EV Battery Assembly", "location": "Coega SEZ, Eastern Cape", "sector": "High-Tech Manufacturing", "activity": "Lithium-ion battery packs", "owner": "Mr Ndebele"},
    {"name": "Nelspruit Macadamia Processing", "location": "Nelspruit, Mpumalanga", "sector": "Agricultural Processing", "activity": "Nut cracking, sorting, and vacuum packing", "owner": "Mr Sibiya"},
    {"name": "Polokwane Fresh Distribution", "location": "Polokwane, Limpopo", "sector": "Warehousing & Logistics", "activity": "Refrigerated vegetable cross-docking", "owner": "Mrs Baloyi"},
    {"name": "Sandton Corporate Legal Advisors", "location": "Sandton CBD, Johannesburg", "sector": "Professional Services", "activity": "Corporate merger and commercial law", "owner": "Ms Pillay"},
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
                "Distinguish accurate location determinants and economic trade-offs from common distractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

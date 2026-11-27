"""Grade 10 Business Studies Term 4 Topic 18: Relationships & Team Performance.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/04. Relationships & team performance.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional

TERM = 4  # Standard CAPS Term 4 curriculum placement
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Relationships & team performance"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_tuckman_progression_flowchart_svg(
    active_stage: str = "Performing",
    seed: int = 101,
) -> str:
    """Builds a 5-stage sequential Tuckman Team Development Flowchart SVG."""
    rng = random.Random(seed)

    stages = [
        ("1. Forming", "Polite orientation, exploring roles, setting ground rules", "#2563EB", 40, 100, 240),
        ("2. Storming", "Conflict, competing ideas, testing authority & boundaries", "#DC2626", 320, 100, 240),
        ("3. Norming", "Consensus, mutual respect, agreed standards & cohesion", "#059669", 40, 195, 240),
        ("4. Performing", "Synergy, autonomous problem solving, peak productivity", "#7C3AED", 320, 195, 240),
        ("5. Adjourning", "Task completion, evaluation, reflection & celebration", "#D97706", 40, 290, 520),
    ]

    cards = []
    h = 75
    for title, desc, col, x, y, w in stages:
        is_cur = (title.lower() in active_stage.lower() or active_stage.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <circle cx="20" cy="22" r="5" fill="{col}"/>
      <text x="32" y="26" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="32" y="44" font-family="system-ui, sans-serif" font-size="8.5" fill="#475569">{html.escape(desc[:50])}</text>
      <rect x="32" y="52" width="95" height="18" rx="4" fill="{'#FEF2F2' if is_cur and 'storm' in title.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="79" y="64" font-family="system-ui, sans-serif" font-size="8" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{"ACTIVE STAGE" if is_cur else "Development Stage"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">TUCKMAN'S TEAM STAGES</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">STAGE: {html.escape(active_stage.upper()[:22])}</text>

  <!-- Section Label -->
  <text x="40" y="82" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#334155">5-STAGE PROGRESSION OF TEAM PERFORMANCE DYNAMICS</text>

  <!-- Stage Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 395)">
    <rect width="520" height="45" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#1E293B">Navigating storming productively through consensus and ground rules enables the performing stage</text>
    <text x="14" y="34" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">Healthy interpersonal relationships build mutual trust, empathy, and collaborative resilience</text>
    <rect x="430" y="12" width="76" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="468" y="26" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_team_effectiveness_radar_svg(
    active_criterion: str = "Mutual Trust",
    seed: int = 101,
) -> str:
    """Builds a 5-pillar team effectiveness framework SVG."""
    rng = random.Random(seed)

    criteria = [
        ("Clear Agreed Goals", "SMART targets aligned to corporate objectives", "#2563EB", 40, 95),
        ("Mutual Trust & Safety", "Psychological safety, honesty, and openness", "#059669", 305, 95),
        ("Open Communication", "Frequent feedback, active listening, transparency", "#D97706", 40, 195),
        ("Collaboration & Skills", "Complementary skills, shared ownership, synergy", "#7C3AED", 305, 195),
        ("Process Review & Ethics", "Continuous self-evaluation, equity, no prejudice", "#DC2626", 40, 295),
    ]

    cards = []
    w, h = 255, 82
    for title, desc, col, x, y in criteria:
        is_cur = (title.lower() in active_criterion.lower() or active_criterion.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <text x="20" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="20" y="44" font-family="system-ui, sans-serif" font-size="8.5" fill="#475569">{html.escape(desc)}</text>
      <rect x="20" y="54" width="100" height="18" rx="4" fill="{'#FEF2F2' if is_cur and 'review' in title.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="70" y="66" font-family="system-ui, sans-serif" font-size="8" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{"CORE CRITERION" if is_cur else "Standard Pillar"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">TEAM EFFECTIVENESS PILLARS</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">CRITERION: {html.escape(active_criterion.upper()[:22])}</text>

  <!-- Section Label -->
  <text x="40" y="80" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#334155">CRITERIA FOR SUCCESSFUL COLLABORATIVE TEAM PERFORMANCE</text>

  <!-- Criteria Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 400)">
    <rect width="520" height="40" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="24" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#334155">Teams achieve more than isolated individuals when united by shared values and mutual respect</text>
    <rect x="440" y="10" width="66" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="473" y="24" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_workplace_relationships_matrix_svg(
    active_relationship: str = "Peer",
    seed: int = 101,
) -> str:
    """Builds a 4-part workplace working relationships matrix SVG."""
    rng = random.Random(seed)

    types = [
        ("Peer Relationships", "Co-workers on the same operational level; based on equality and mutual respect", "#2563EB", 40, 100),
        ("Authority Relationships", "Vertical manager-subordinate dynamic; based on leadership, delegation & guidance", "#059669", 305, 100),
        ("Group / Team Relationships", "Dynamic collaboration within functional or cross-functional working teams", "#7C3AED", 40, 235),
        ("External Relationships", "Connections with suppliers, clients, labour unions, and outsourced partners", "#D97706", 305, 235),
    ]

    cards = []
    w, h = 255, 115
    for title, desc, col, x, y in types:
        is_cur = (title.lower() in active_relationship.lower() or active_relationship.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <text x="20" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="20" y="46" font-family="system-ui, sans-serif" font-size="8.5" fill="#475569">{html.escape(desc)}</text>
      <rect x="20" y="75" width="100" height="22" rx="4" fill="{'#FEF2F2' if is_cur and 'authority' in title.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="70" y="90" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{"FOCUS TYPE" if is_cur else "Relationship Type"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">WORKPLACE RELATIONSHIPS</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_relationship.upper()[:22])}</text>

  <!-- Section Label -->
  <text x="40" y="82" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#334155">FOUR TYPES OF INTERPERSONAL WORKING RELATIONSHIPS</text>

  <!-- Relationship Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 395)">
    <rect width="520" height="45" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#1E293B">Eliminating prejudice and valuing diversity strengthens interpersonal trust across all levels</text>
    <text x="14" y="34" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">Equity and mutual dignity ensure every employee contributes enthusiastically to business objectives</text>
    <rect x="430" y="12" width="76" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="468" y="26" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Team Scenarios Bank
# ---------------------------------------------------------------------------

ENTERPRISE_TEAMS_BANK = [
    {"name": "Soweto Solar Assemblies", "team": "Renewable Installation Squad", "location": "Soweto, Gauteng", "leader": "Mr Thulani Khumalo"},
    {"name": "Table Bay Cold-Chain Logistics", "team": "Perishable Export Team", "location": "Cape Town Harbour, Western Cape", "leader": "Ms Carmen De Villiers"},
    {"name": "Durban Harbour Engineering", "team": "Vessel Dry-Dock Project Unit", "location": "Durban Port, KZN", "leader": "Mr Rajiv Pillay"},
    {"name": "Limpopo Agro-Packers", "team": "Avocado Sorting & Quality Cell", "location": "Tzaneen, Limpopo", "leader": "Mrs Mavis Ramaphosa"},
    {"name": "Algoa Automotive Assemblies", "team": "Robotic Welding Line Unit", "location": "Gqeberha, Eastern Cape", "leader": "Mr Jacques Du Plessis"},
    {"name": "Highveld Pulp & Timber", "team": "Forestry Firefighting & Logistics Squad", "location": "Sabie, Mpumalanga", "leader": "Mr Vusi Ndlovu"},
    {"name": "Kimberley Tech Innovators", "team": "ERP Cloud Implementation Team", "location": "Kimberley, Northern Cape", "leader": "Ms Candice Abrahams"},
    {"name": "Bojanala Platinum Refineries", "team": "Smelter Safety & Operations Council", "location": "Rustenburg, North West", "leader": "Mr Tshepo Mogale"},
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
                f"Identify the accurate team dynamics concept or principle for '{subskill_id}' [2 marks]",
                "Distinguish constructive collaborative workplace behaviors from common detractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

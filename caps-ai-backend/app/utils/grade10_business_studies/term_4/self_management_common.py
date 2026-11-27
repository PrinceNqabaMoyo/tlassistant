"""Grade 10 Business Studies Term 4 Topic 17: Self Management.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_source_files/Textbook_BusinessStudies_Gr10_Self-management.pdf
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
TOPIC_NAME = "Self management"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_eisenhower_matrix_svg(
    active_quadrant: str = "Quadrant 2",
    seed: int = 101,
) -> str:
    """Builds a 4-quadrant Eisenhower Priority Matrix SVG (Urgent vs Important)."""
    rng = random.Random(seed)

    quads = [
        ("Q1: DO FIRST", "Urgent & Important", "Crises, pressing deadlines, critical emergencies", "#DC2626", 40, 95),
        ("Q2: SCHEDULE", "Not Urgent & Important", "Strategic planning, relationships, skills, health", "#059669", 305, 95),
        ("Q3: DELEGATE", "Urgent & Not Important", "Interruptions, some calls, others' urgent minor demands", "#D97706", 40, 235),
        ("Q4: ELIMINATE", "Not Urgent & Not Important", "Time wasters, trivia, mindless scrolling, escape tasks", "#64748B", 305, 235),
    ]

    cards = []
    w, h = 255, 125
    for title, subtitle, desc, col, x, y in quads:
        is_cur = (title.lower() in active_quadrant.lower() or active_quadrant.lower() in title.lower() or subtitle.lower() in active_quadrant.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <text x="20" y="24" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="20" y="42" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#334155">{html.escape(subtitle)}</text>
      <text x="20" y="66" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">{html.escape(desc[:42])}</text>
      
      <rect x="20" y="88" width="105" height="22" rx="4" fill="{'#FEF2F2' if is_cur and 'q1' in title.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="72" y="103" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{"ACTIVE FOCUS" if is_cur else "Priority Zone"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">EISENHOWER TIME PRIORITY MATRIX</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_quadrant.upper()[:22])}</text>

  <!-- Axis Labels -->
  <text x="165" y="80" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#2563EB" text-anchor="middle">URGENT</text>
  <text x="430" y="80" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#059669" text-anchor="middle">NOT URGENT</text>

  <!-- Quadrant Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 395)">
    <rect width="520" height="45" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#1E293B">Effective self-management prioritizes Quadrant 2 to prevent preventable emergencies</text>
    <text x="14" y="34" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">Investing time in proactive planning directly reduces stressful Q1 crises over time</text>
    <rect x="430" y="12" width="76" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="468" y="26" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_yerkes_dodson_stress_curve_svg(
    active_zone: str = "Optimum Stress",
    seed: int = 101,
) -> str:
    """Builds a Yerkes-Dodson Stress-Performance Inverted-U Curve SVG."""
    rng = random.Random(seed)

    zones = [
        ("Underload (Boredom)", "Low arousal, sluggishness, inactivity", "#2563EB", 40, 310, 160),
        ("Optimum Stress (Eustress)", "Peak performance, energised focus, flow", "#059669", 220, 310, 160),
        ("Overload (Distress/Burnout)", "Exhaustion, panic, fatigue, breakdown", "#DC2626", 400, 310, 160),
    ]

    pills = []
    for title, desc, col, x, y, w in zones:
        is_cur = (title.lower() in active_zone.lower() or active_zone.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        pills.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="70" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="{w}" height="20" rx="6" fill="{col}"/>
      <text x="{w/2}" y="14" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{html.escape(title[:24])}</text>
      <text x="10" y="42" font-family="system-ui, sans-serif" font-size="8" fill="#475569">{html.escape(desc[:36])}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">YERKES-DODSON STRESS CURVE</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">ZONE: {html.escape(active_zone.upper()[:22])}</text>

  <!-- Curve Graph Area -->
  <g transform="translate(60, 90)">
    <!-- Axes -->
    <line x1="30" y1="180" x2="450" y2="180" stroke="#94A3B8" stroke-width="2"/>
    <line x1="30" y1="20" x2="30" y2="180" stroke="#94A3B8" stroke-width="2"/>
    <text x="440" y="196" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="#475569">AROUSAL / STRESS LEVEL &rarr;</text>
    <text x="25" y="16" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="#475569" text-anchor="end">PERFORMANCE &uarr;</text>

    <!-- Inverted-U Bell Curve -->
    <path d="M 40,170 Q 240,10 440,170" fill="none" stroke="#2563EB" stroke-width="3.5"/>
    <circle cx="240" cy="90" r="7" fill="#059669" stroke="#FFFFFF" stroke-width="2"/>
    <text x="240" y="75" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#059669" text-anchor="middle">OPTIMAL PERFORMANCE</text>

    <!-- Zone divider dashed lines -->
    <line x1="170" y1="30" x2="170" y2="180" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"/>
    <line x1="310" y1="30" x2="310" y2="180" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"/>
  </g>

  <!-- Zone Cards -->
  {''.join(pills)}

  <!-- Footer Banner -->
  <g transform="translate(40, 400)">
    <rect width="520" height="40" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="24" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#334155">Moderate pressure (eustress) stimulates peak productivity; unmanaged distress triggers burnout</text>
    <rect x="440" y="10" width="66" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="473" y="24" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_personal_swot_radar_svg(
    active_dimension: str = "Strengths",
    seed: int = 101,
) -> str:
    """Builds a 4-quadrant Personal SWOT Analysis SVG (Internal vs External)."""
    rng = random.Random(seed)

    dims = [
        ("STRENGTHS (Internal)", "Skills, talents, qualifications, discipline", "#059669", 40, 100),
        ("WEAKNESSES (Internal)", "Procrastination, poor timekeeping, fear of speaking", "#DC2626", 305, 100),
        ("OPPORTUNITIES (External)", "Workplace promotions, bursaries, mentorship", "#2563EB", 40, 235),
        ("THREATS (External)", "Economic restructuring, automation, job competition", "#D97706", 305, 235),
    ]

    cards = []
    w, h = 255, 115
    for title, desc, col, x, y in dims:
        is_cur = (title.lower() in active_dimension.lower() or active_dimension.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <text x="20" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="20" y="46" font-family="system-ui, sans-serif" font-size="9" fill="#475569">{html.escape(desc)}</text>
      <rect x="20" y="75" width="100" height="22" rx="4" fill="{'#FEF2F2' if is_cur and 'weakness' in title.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="70" y="90" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{"ACTIVE FOCUS" if is_cur else "SWOT Quadrant"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">PERSONAL SWOT SELF-AUDIT</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_dimension.upper()[:22])}</text>

  <!-- Locus of Control Guide Labels -->
  <text x="165" y="85" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#0F172A" text-anchor="middle">INTERNAL (Under Personal Control)</text>
  <text x="430" y="85" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#0F172A" text-anchor="middle">EXTERNAL (Environmental Factors)</text>

  <!-- Quadrant Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 395)">
    <rect width="520" height="45" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#1E293B">Personal self-awareness allows professionals to leverage strengths and address weaknesses</text>
    <text x="14" y="34" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">Continuous self-development turns emerging external opportunities into career milestones</text>
    <rect x="430" y="12" width="76" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="468" y="26" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Professional Scenarios Bank
# ---------------------------------------------------------------------------

PROFESSIONALS_BANK = [
    {"name": "Thandiwe Mthembu", "role": "Junior Marketing Officer", "company": "Vukani Media", "location": "Rosebank, Gauteng"},
    {"name": "Liam Van Zyl", "role": "Assistant Operations Supervisor", "company": "Boland Agrotech", "location": "Stellenbosch, Western Cape"},
    {"name": "Priya Naidoo", "role": "Trainee Financial Accountant", "company": "KZN Logistics Hub", "location": "Pinetown, KZN"},
    {"name": "Kagiso Modise", "role": "Client Relations Coordinator", "company": "Rustenburg Platinum Tech", "location": "Rustenburg, North West"},
    {"name": "Anathi Biko", "role": "Procurement Administrator", "company": "Algoa Freight", "location": "Gqeberha, Eastern Cape"},
    {"name": "Farai Moyo", "role": "IT Systems Support Analyst", "company": "Lowveld Digital", "location": "Mbombela, Mpumalanga"},
    {"name": "Zanele Sithole", "role": "Human Resources Intern", "company": "Zebediela Citrus Estates", "location": "Polokwane, Limpopo"},
    {"name": "Dirk Coetzee", "role": "Production Quality Assistant", "company": "Kalahari Solar Park", "location": "Upington, Northern Cape"},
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
                f"Identify the accurate self-management principle or technique for '{subskill_id}' [2 marks]",
                "Distinguish constructive personal productivity behaviors from common detractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

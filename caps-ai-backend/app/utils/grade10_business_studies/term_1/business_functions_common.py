"""Grade 10 Business Studies Term 1/3 Topic 13: Business Functions & the Activities of Business.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 3/02. Business functions & the activities of business.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional

TERM = 1  # Standard CAPS Term 1 curriculum placement
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Business functions & the activities of business"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_eight_functions_radar_svg(
    active_function: str = "General Management",
    seed: int = 101,
) -> str:
    """Builds an 8-spoke radial wheel SVG representing the 8 Business Functions."""
    rng = random.Random(seed)
    import math

    functions = [
        ("General Management", "#1E293B", "Strategic Vision & POLC"),
        ("Purchasing", "#2563EB", "Procurement & 5 Rights"),
        ("Production", "#059669", "Transformation & Quality"),
        ("Marketing", "#D97706", "4 Ps & Market Research"),
        ("Financial", "#0284C7", "Capital, Budgets & Cash"),
        ("Administration", "#7C3AED", "Records, IT & POPIA"),
        ("Human Resources", "#DC2626", "Recruitment & Training"),
        ("Public Relations", "#DB2777", "Goodwill & Brand Image"),
    ]

    cx, cy, r_outer, r_inner = 300, 240, 150, 48
    angles = [i * 2 * math.pi / 8 - math.pi / 2 for i in range(8)]

    spokes = []
    function_nodes = []

    for i, (fname, col, sub) in enumerate(functions):
        a = angles[i]
        x_out = cx + r_outer * math.cos(a)
        y_out = cy + r_outer * math.sin(a)
        is_cur = (fname.lower() in active_function.lower() or active_function.lower() in fname.lower())

        # Connector line from central hub
        spokes.append(f'<line x1="{cx}" y1="{cy}" x2="{x_out:.1f}" y2="{y_out:.1f}" stroke="{col if is_cur else "#CBD5E1"}" stroke-width="{3 if is_cur else 1.5}" stroke-dasharray="{"none" if is_cur else "3 3"}"/>')

        # Node Box
        box_w = 115
        box_h = 36
        x_box = x_out - box_w / 2
        y_box = y_out - box_h / 2

        border_w = "2.5" if is_cur else "1"
        border_col = col if is_cur else "#CBD5E1"
        bg_col = "#FFFFFF" if not is_cur else ("#EFF6FF" if "financial" in fname.lower() or "purchasing" in fname.lower() else "#FEF2F2")

        function_nodes.append(f"""
    <g transform="translate({x_box:.1f}, {y_box:.1f})">
      <rect width="{box_w}" height="{box_h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <circle cx="12" cy="{box_h/2}" r="5" fill="{col}"/>
      <text x="24" y="16" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="{col}">{html.escape(fname[:16])}</text>
      <text x="24" y="28" font-family="system-ui, sans-serif" font-size="7.5" fill="#64748B">{html.escape(sub[:20])}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="290" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">THE EIGHT BUSINESS FUNCTIONS</text>

  <rect x="328" y="24" width="244" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="340" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_function.upper()[:22])}</text>

  <!-- Concentric Alignment Guide Rings -->
  <circle cx="{cx}" cy="{cy}" r="{r_outer}" fill="none" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="4 4"/>
  <circle cx="{cx}" cy="{cy}" r="{r_outer * 0.6}" fill="none" stroke="#F1F5F9" stroke-width="1"/>

  <!-- Radial Spoke Lines -->
  {''.join(spokes)}

  <!-- Central General Management Core Hub -->
  <g transform="translate({cx}, {cy})">
    <circle cx="0" cy="0" r="{r_inner}" fill="#1E293B" stroke="#38BDF8" stroke-width="3"/>
    <text x="0" y="-8" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#38BDF8" text-anchor="middle">GENERAL</text>
    <text x="0" y="5" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#F8FAFC" text-anchor="middle">MANAGEMENT</text>
    <text x="0" y="18" font-family="system-ui, sans-serif" font-size="7.5" fill="#94A3B8" text-anchor="middle">Coordination Hub</text>
  </g>

  <!-- 8 Function Nodes -->
  {''.join(function_nodes)}

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">General Management orchestrates and coordinates the other 7 business functions</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_purchasing_production_marketing_loop_svg(
    active_stage: str = "Production Function",
    seed: int = 101,
) -> str:
    """Builds a Core Value-Chain Operational Loop SVG (Purchasing -> Production -> Marketing -> Finance)."""
    rng = random.Random(seed)

    stages = [
        ("1. Purchasing", "Raw material procurement, 5 Rights, stock control", "#2563EB"),
        ("2. Production", "Input transformation, assembly, SABS quality control", "#059669"),
        ("3. Marketing", "4 Ps, distribution channels, promotion & selling", "#D97706"),
        ("4. Financial & Admin", "Cash flow, accounting records, payroll & billing", "#7C3AED"),
    ]

    cards = []
    y_start = 85
    card_h = 68
    gap = 12

    for i, (name, desc, col) in enumerate(stages):
        y = y_start + i * (card_h + gap)
        is_cur = (name.split(".")[1].strip().lower() in active_stage.lower() or active_stage.lower() in name.lower())
        b_w = "2.5" if is_cur else "1"
        b_col = col if is_cur else "#CBD5E1"
        bg_col = "#FFFFFF" if not is_cur else "#F8FAFC"

        cards.append(f"""
    <g transform="translate(30, {y})">
      <rect width="540" height="{card_h}" rx="6" fill="{bg_col}" stroke="{b_col}" stroke-width="{b_w}"/>
      <rect width="8" height="{card_h}" rx="3" fill="{col}"/>
      <circle cx="34" cy="{card_h/2}" r="15" fill="{col}"/>
      <text x="34" y="{card_h/2 + 5}" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{i+1}</text>

      <text x="60" y="26" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#0F172A">{html.escape(name)}</text>
      <text x="60" y="50" font-family="system-ui, sans-serif" font-size="10" fill="#475569">{html.escape(desc)}</text>

      <rect x="420" y="20" width="105" height="28" rx="4" fill="{'#EFF6FF' if is_cur else '#F1F5F9'}" stroke="{col if is_cur else '#CBD5E1'}" stroke-width="1"/>
      <text x="472" y="38" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="{col if is_cur else '#64748B'}" text-anchor="middle">{'ACTIVE STAGE' if is_cur else 'Value Loop Step'}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">CORE VALUE-CHAIN OPERATIONAL LOOP</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_stage.upper()[:22])}</text>

  <!-- Flow Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Interdependence: Failure in one function disrupts the entire operational chain</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_management_polc_levels_svg(
    management_level: str = "Top Management",
    active_polc_task: str = "Planning",
    seed: int = 101,
) -> str:
    """Builds a Management Levels & POLC Framework SVG."""
    rng = random.Random(seed)

    levels = [
        ("Top Management", "Board of Directors, CEO, Managing Director", "Strategic Long-Term Goals (5+ years)", "#1E293B", 240),
        ("Middle Management", "Department Heads, Branch Managers", "Tactical Medium-Term Plans (1-3 years)", "#3B82F6", 360),
        ("Lower / First-Line", "Supervisors, Team Leaders, Foremen", "Operational Daily/Weekly Tasks", "#10B981", 480),
    ]

    pyramid_bars = []
    y_start = 85
    bar_h = 56

    for i, (lname, roles, scope, col, w) in enumerate(levels):
        y = y_start + i * (bar_h + 10)
        is_cur = (lname.lower() in management_level.lower() or management_level.lower() in lname.lower())
        x = 300 - w / 2

        pyramid_bars.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{bar_h}" rx="6" fill="{'#F8FAFC' if not is_cur else '#EFF6FF'}" stroke="{col if is_cur else '#CBD5E1'}" stroke-width="{2.5 if is_cur else 1.5}"/>
      <rect width="8" height="{bar_h}" rx="3" fill="{col}"/>
      
      <text x="24" y="22" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(lname)}</text>
      <text x="24" y="38" font-family="system-ui, sans-serif" font-size="9" fill="#475569">{html.escape(roles)}</text>
      <text x="24" y="50" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">Scope: {html.escape(scope)}</text>
    </g>""")

    # 4 POLC Task Pills (Bottom)
    polc = [
        ("Planning", "Setting goals & strategies", "#2563EB"),
        ("Organising", "Allocating tasks & resources", "#059669"),
        ("Leading", "Guiding & motivating people", "#D97706"),
        ("Controlling", "Monitoring & benchmarking standards", "#DC2626"),
    ]

    polc_pills = []
    x_start = 30
    pill_w = 127
    pill_gap = 10

    for i, (pname, pdesc, pcol) in enumerate(polc):
        xp = x_start + i * (pill_w + pill_gap)
        is_p_cur = (pname.lower() in active_polc_task.lower() or active_polc_task.lower() in pname.lower())

        polc_pills.append(f"""
    <g transform="translate({xp}, 335)">
      <rect width="{pill_w}" height="70" rx="6" fill="{'#FEF2F2' if is_p_cur and 'control' in pname.lower() else ('#EFF6FF' if is_p_cur else '#FFFFFF')}" stroke="{pcol if is_p_cur else '#E2E8F0'}" stroke-width="{2 if is_p_cur else 1}"/>
      <rect width="{pill_w}" height="22" rx="6" fill="{pcol}"/>
      <text x="{pill_w/2}" y="15" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{html.escape(pname.upper())}</text>
      <text x="{pill_w/2}" y="42" font-family="system-ui, sans-serif" font-size="8.5" fill="#334155" text-anchor="middle">{html.escape(pdesc[:24])}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">MANAGEMENT LEVELS &amp; POLC TASKS</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">LEVEL: {html.escape(management_level.upper()[:22])}</text>

  <!-- Hierarchy Pyramid Bars -->
  {''.join(pyramid_bars)}

  <!-- POLC Divider Label -->
  <text x="30" y="320" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1E293B">THE FOUR POLC MANAGEMENT TASKS</text>

  <!-- POLC Pills -->
  {''.join(polc_pills)}

  <!-- Footer Banner -->
  <g transform="translate(30, 424)">
    <rect width="540" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="21" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">All 3 levels of management execute POLC tasks with varying strategic scope</text>
    <rect x="450" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="489" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Scenarios Bank
# ---------------------------------------------------------------------------

ENTERPRISE_FUNCTIONS_BANK = [
    {"name": "Soweto Commercial Bakery", "location": "Soweto, Gauteng", "product": "Artisanal sliced bread and breakfast rolls", "director": "Mr Nkabinde"},
    {"name": "Cape Agulhas Fisheries", "location": "Hout Bay, Western Cape", "product": "Frozen hake fillets and seafood catering packs", "director": "Ms Van der Merwe"},
    {"name": "Durban Marine Engineering", "location": "Durban Harbour, KZN", "product": "Ship propeller shafts and hydraulic pump overhauls", "director": "Mr Govender"},
    {"name": "Polokwane Citrus Packers", "location": "Zebediela, Limpopo", "product": "Export-grade oranges and fresh citrus juices", "director": "Mrs Malatji"},
    {"name": "Gqeberha Component Assembly", "location": "Struandale, Eastern Cape", "product": "Automotive wire harnesses and instrument clusters", "director": "Mr Botha"},
    {"name": "Highveld Timber Mill", "location": "Sabie, Mpumalanga", "product": "Kiln-dried structural pine timber and pallets", "director": "Mr Khumalo"},
    {"name": "Diamond City Tech Solutions", "location": "Kimberley, Northern Cape", "product": "Enterprise ERP cloud software and IT network security", "director": "Ms Jacobs"},
    {"name": "Bojanala Solar Assemblies", "location": "Rustenburg, North West", "product": "Commercial solar inverters and lithium battery racks", "director": "Mr Moloi"},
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
                f"Identify the correct concept or functional responsibility for '{subskill_id}' [2 marks]",
                "Distinguish accurate operational procedures and statutory compliance from common distractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

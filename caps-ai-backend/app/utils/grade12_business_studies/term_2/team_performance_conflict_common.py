"""Grade 12 Business Studies - Term 2 - Topic 15: Team perfomance assessment and conflict management.
Common Scenario Bank, SVG Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy with kind: inline_svg
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Team and Conflict Scenario Bank
# ---------------------------------------------------------------------------

TEAM_SCENARIOS = [
    {
        "company_name": "Sanki Engineering & Fabrication Ltd",
        "industry": "Mining equipment manufacturing",
        "city": "Rustenburg",
        "team_name": "Project Alpha Smelter Team",
        "leader": "Bongani Cele",
        "members": ["Nandi", "Johan", "Farouk", "Zanele"],
        "project": "Designing and commissioning an automated platinum ore smelter line",
    },
    {
        "company_name": "Kagiso Logistics & Cold Chain Ltd",
        "industry": "National freight logistics",
        "city": "Durban",
        "team_name": "Supply Chain Dispatch Team",
        "leader": "Pravin Naidoo",
        "members": ["Thabo", "Rene", "Ayanda", "Devan"],
        "project": "Optimizing refrigerated transit routes between Durban Harbour and Gauteng",
    },
    {
        "company_name": "Mzansi Financial Services Inc",
        "industry": "Banking and commercial insurance",
        "city": "Johannesburg",
        "team_name": "Digital Wealth Innovation Team",
        "leader": "Lerato Moloi",
        "members": ["Francois", "Keketso", "Simone", "Tshepo"],
        "project": "Rolling out an automated mobile micro-investment platform for retail savers",
    },
    {
        "company_name": "Cape Agri-Export Cooperative Ltd",
        "industry": "Agricultural food processing and export",
        "city": "Stellenbosch",
        "team_name": "Global Export Compliance Team",
        "leader": "Annelize van Zyl",
        "members": ["Willem", "Sizwe", "Fatima", "Pieter"],
        "project": "Securing international organic compliance certification for export table grapes",
    },
    {
        "company_name": "Ekurhuleni Medical Instruments Ltd",
        "industry": "Biomedical manufacturing",
        "city": "Germiston",
        "team_name": "Quality Assurance Agile Team",
        "leader": "Dr. Sibongile Dlamini",
        "members": ["Tariq", "Hlengiwe", "Dries", "Mandla"],
        "project": "Achieving ISO 13485 sterile cleanroom standard for hospital surgical kits",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Builders (Dynamic Seed Variance, Zero Leaks)
# ---------------------------------------------------------------------------

def build_team_performance_four_criteria_radar_svg(
    seed: int,
    highlight_criterion: Optional[str] = None,
) -> str:
    """Builds a vector 2D radar diagram of the 4 Criteria for Successful Team Performance:
    1. Interpersonal Attitudes & Behaviour
    2. Shared Values & Mutual Trust
    3. Communication
    4. Collaboration & Co-operation
    """
    rng = random.Random(seed)
    ref_num = (seed * 11 + 54321) % 90000 + 10000
    
    # Dynamic metric offsets (70-95%)
    score_att = 75 + rng.randint(0, 18)
    score_val = 72 + rng.randint(0, 20)
    score_com = 70 + rng.randint(0, 22)
    score_col = 74 + rng.randint(0, 18)

    # Radar coordinates centered at (270, 190), max radius = 120
    cx, cy, r_max = 270, 190, 120
    
    # Axis endpoints: Top, Right, Bottom, Left
    p_top = (cx, cy - int(r_max * score_att / 100))
    p_right = (cx + int(r_max * score_val / 100), cy)
    p_bottom = (cx, cy + int(r_max * score_col / 100))
    p_left = (cx - int(r_max * score_com / 100), cy)

    crit_highlight = highlight_criterion.lower() if highlight_criterion else ""
    c_att = "#D97706" if "attitude" in crit_highlight or "interpersonal" in crit_highlight else "#1E3A8A"
    c_val = "#D97706" if "value" in crit_highlight or "trust" in crit_highlight else "#1E3A8A"
    c_com = "#D97706" if "comm" in crit_highlight else "#1E3A8A"
    c_col = "#D97706" if "collab" in crit_highlight or "co-op" in crit_highlight else "#1E3A8A"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 380" width="100%" height="100%" style="background:#F8FAFC;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <linearGradient id="polyGrad_{ref_num}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#3B82F6" stop-opacity="0.45"/>
      <stop offset="100%" stop-color="#10B981" stop-opacity="0.30"/>
    </linearGradient>
  </defs>

  <!-- Title & Ref -->
  <text x="270" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#0F172A">CRITERIA FOR SUCCESSFUL TEAM PERFORMANCE</text>
  <text x="520" y="24" text-anchor="end" font-size="9" fill="#94A3B8">REF #{ref_num}</text>

  <!-- Radar Grid concentric rings -->
  <circle cx="{cx}" cy="{cy}" r="30" fill="none" stroke="#E2E8F0" stroke-width="1"/>
  <circle cx="{cx}" cy="{cy}" r="60" fill="none" stroke="#CBD5E1" stroke-width="1"/>
  <circle cx="{cx}" cy="{cy}" r="90" fill="none" stroke="#E2E8F0" stroke-width="1"/>
  <circle cx="{cx}" cy="{cy}" r="{r_max}" fill="none" stroke="#94A3B8" stroke-width="1.5"/>

  <!-- Cross Axes -->
  <line x1="{cx}" y1="{cy - r_max - 10}" x2="{cx}" y2="{cy + r_max + 10}" stroke="#64748B" stroke-width="1.5" stroke-dasharray="3,3"/>
  <line x1="{cx - r_max - 10}" y1="{cy}" x2="{cx + r_max + 10}" y2="{cy}" stroke="#64748B" stroke-width="1.5" stroke-dasharray="3,3"/>

  <!-- Data Polygon -->
  <polygon points="{p_top[0]},{p_top[1]} {p_right[0]},{p_right[1]} {p_bottom[0]},{p_bottom[1]} {p_left[0]},{p_left[1]}" 
           fill="url(#polyGrad_{ref_num})" stroke="#2563EB" stroke-width="2.5"/>

  <!-- Data Vertices -->
  <circle cx="{p_top[0]}" cy="{p_top[1]}" r="5" fill="#2563EB" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{p_right[0]}" cy="{p_right[1]}" r="5" fill="#2563EB" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{p_bottom[0]}" cy="{p_bottom[1]}" r="5" fill="#2563EB" stroke="#FFFFFF" stroke-width="2"/>
  <circle cx="{p_left[0]}" cy="{p_left[1]}" r="5" fill="#2563EB" stroke="#FFFFFF" stroke-width="2"/>

  <!-- Labels: 4 Criteria -->
  <!-- Top: Interpersonal Attitudes -->
  <rect x="170" y="38" width="200" height="26" rx="4" fill="{c_att}" opacity="0.95"/>
  <text x="270" y="55" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">1. Interpersonal Attitudes ({score_att}%)</text>

  <!-- Right: Shared Values & Trust -->
  <rect x="375" y="177" width="155" height="26" rx="4" fill="{c_val}" opacity="0.95"/>
  <text x="452" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">2. Shared Values ({score_val}%)</text>

  <!-- Bottom: Collaboration & Co-operation -->
  <rect x="170" y="318" width="200" height="26" rx="4" fill="{c_col}" opacity="0.95"/>
  <text x="270" y="335" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">4. Collaboration &amp; Co-op ({score_col}%)</text>

  <!-- Left: Communication -->
  <rect x="10" y="177" width="145" height="26" rx="4" fill="{c_com}" opacity="0.95"/>
  <text x="82" y="194" text-anchor="middle" font-size="10" font-weight="700" fill="#FFFFFF">3. Communication ({score_com}%)</text>

  <!-- Bottom Legend / Footnote -->
  <text x="270" y="365" text-anchor="middle" font-size="10" fill="#64748B">Balanced high performance across all 4 quadrants creates sustainable team synergy</text>
</svg>"""
    return svg


def build_tuckmans_stages_development_ladder_svg(
    seed: int,
    active_stage: Optional[str] = None,
) -> str:
    """Builds a 5-step ascending ladder showing Bruce Tuckman's Model of Team Development:
    1. Forming
    2. Storming
    3. Norming
    4. Performing
    5. Adjourning / Mourning
    """
    rng = random.Random(seed)
    ref_num = (seed * 13 + 67890) % 90000 + 10000

    stages = [
        {"num": 1, "name": "Forming", "focus": "Orientation, politeness, high leader reliance", "y": 270, "color": "#3B82F6"},
        {"num": 2, "name": "Storming", "focus": "Conflict, power struggles, role friction", "y": 215, "color": "#EF4444"},
        {"num": 3, "name": "Norming", "focus": "Consensus, role clarity, team cohesion", "y": 160, "color": "#F59E0B"},
        {"num": 4, "name": "Performing", "focus": "Synergy, autonomous goal execution", "y": 105, "color": "#10B981"},
        {"num": 5, "name": "Adjourning", "focus": "Task completion, reflection, closure/mourning", "y": 50, "color": "#8B5CF6"},
    ]

    act_lower = active_stage.lower() if active_stage else ""

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 370" width="100%" height="100%" style="background:#F8FAFC;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title & Ref -->
  <text x="270" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#0F172A">TUCKMAN'S 5 STAGES OF TEAM DEVELOPMENT</text>
  <text x="520" y="24" text-anchor="end" font-size="9" fill="#94A3B8">REF #{ref_num}</text>

  <!-- Ascending Stairs Guide / Maturity Arrow -->
  <line x1="45" y1="330" x2="495" y2="40" stroke="#CBD5E1" stroke-width="3" stroke-dasharray="4,4"/>
  <polygon points="495,35 505,45 490,48" fill="#64748B"/>
  <text x="490" y="32" text-anchor="end" font-size="9" font-weight="700" fill="#64748B">TEAM MATURITY &amp; AUTONOMY →</text>
"""

    for st in stages:
        is_active = (act_lower in st["name"].lower()) if act_lower else False
        stroke_width = "3" if is_active else "1"
        stroke_color = "#0F172A" if is_active else "#CBD5E1"
        box_x = 35 + (st["num"] - 1) * 20
        box_w = 460 - (st["num"] - 1) * 20

        svg += f"""
  <!-- Stage {st['num']}: {st['name']} -->
  <rect x="{box_x}" y="{st['y']}" width="{box_w}" height="42" rx="6" 
        fill="#FFFFFF" stroke="{stroke_color}" stroke-width="{stroke_width}"/>
  <rect x="{box_x}" y="{st['y']}" width="38" height="42" rx="6" fill="{st['color']}"/>
  <text x="{box_x + 19}" y="{st['y'] + 25}" text-anchor="middle" font-size="14" font-weight="800" fill="#FFFFFF">{st['num']}</text>
  <text x="{box_x + 50}" y="{st['y'] + 19}" font-size="12" font-weight="700" fill="#0F172A">{st['name']}</text>
  <text x="{box_x + 50}" y="{st['y'] + 34}" font-size="10" fill="#64748B">{st['focus']}</text>
"""
        if is_active:
            svg += f"""  <circle cx="{box_x + box_w - 20}" cy="{st['y'] + 21}" r="7" fill="#EF4444"/>
  <text x="{box_x + box_w - 35}" y="{st['y'] + 25}" text-anchor="end" font-size="10" font-weight="700" fill="#EF4444">ACTIVE</text>
"""

    svg += """
  <!-- Footer Note -->
  <text x="270" y="352" text-anchor="middle" font-size="10" fill="#64748B">
    Navigating storming productively is vital to reach norming and sustainable high performing
  </text>
</svg>"""
    return svg


def build_conflict_resolution_workflow_flowchart_svg(
    seed: int,
    active_step: Optional[int] = None,
) -> str:
    """Builds a step-by-step 6-stage flowchart of Workplace Conflict Resolution:
    1. Acknowledge Conflict & Identify Problem
    2. Gather Facts & Listen to Viewpoints
    3. Arrange Joint Discussion / Dialogue
    4. Brainstorm Win-Win Solutions
    5. Agree on Mutually Acceptable Plan of Action
    6. Implement, Monitor & Follow-up
    """
    rng = random.Random(seed)
    ref_num = (seed * 17 + 89012) % 90000 + 10000

    steps = [
        {"num": 1, "title": "Acknowledge Conflict", "detail": "Identify the underlying problem promptly", "x": 15, "y": 50, "col": "#2563EB"},
        {"num": 2, "title": "Gather Facts", "detail": "Listen objectively to all viewpoints", "x": 190, "y": 50, "col": "#2563EB"},
        {"num": 3, "title": "Arrange Dialogue", "detail": "Neutral face-to-face joint meeting", "x": 365, "y": 50, "col": "#2563EB"},
        {"num": 4, "title": "Brainstorm Solutions", "detail": "Explore collaborative win-win options", "x": 365, "y": 180, "col": "#D97706"},
        {"num": 5, "title": "Agree Action Plan", "detail": "Mutual consensus & assigned roles", "x": 190, "y": 180, "col": "#D97706"},
        {"num": 6, "title": "Monitor & Follow-up", "detail": "Review milestones and evaluate harmony", "x": 15, "y": 180, "col": "#10B981"},
    ]

    target_step = active_step if (active_step and 1 <= active_step <= 6) else 0

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 330" width="100%" height="100%" style="background:#F8FAFC;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title & Ref -->
  <text x="270" y="24" text-anchor="middle" font-size="14" font-weight="700" fill="#0F172A">WORKPLACE CONFLICT RESOLUTION FRAMEWORK</text>
  <text x="520" y="24" text-anchor="end" font-size="9" fill="#94A3B8">REF #{ref_num}</text>

  <!-- Connective arrows between steps -->
  <!-- Top row: 1 -> 2 -> 3 -->
  <line x1="175" y1="85" x2="190" y2="85" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="190,85 183,81 183,89" fill="#94A3B8"/>

  <line x1="350" y1="85" x2="365" y2="85" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="365,85 358,81 358,89" fill="#94A3B8"/>

  <!-- Vertical 3 -> 4 -->
  <line x1="445" y1="120" x2="445" y2="180" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="445,180 441,173 449,173" fill="#94A3B8"/>

  <!-- Bottom row: 4 -> 5 -> 6 -->
  <line x1="365" y1="215" x2="350" y2="215" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="350,215 357,211 357,219" fill="#94A3B8"/>

  <line x1="190" y1="215" x2="175" y2="215" stroke="#94A3B8" stroke-width="2"/>
  <polygon points="175,215 182,211 182,219" fill="#94A3B8"/>
"""

    for s in steps:
        is_hi = (s["num"] == target_step)
        stroke = "#0F172A" if is_hi else "#CBD5E1"
        sw = "3" if is_hi else "1"
        bg = "#FEF3C7" if is_hi else "#FFFFFF"

        svg += f"""
  <!-- Step {s['num']} -->
  <rect x="{s['x']}" y="{s['y']}" width="160" height="70" rx="6" 
        fill="{bg}" stroke="{stroke}" stroke-width="{sw}"/>
  <rect x="{s['x']}" y="{s['y']}" width="28" height="28" rx="6" fill="{s['col']}"/>
  <text x="{s['x'] + 14}" y="{s['y'] + 18}" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">{s['num']}</text>
  <text x="{s['x'] + 36}" y="{s['y'] + 19}" font-size="11" font-weight="700" fill="#0F172A">{s['title']}</text>
  <text x="{s['x'] + 10}" y="{s['y'] + 42}" font-size="9.5" fill="#475569">{s['detail']}</text>
"""

    svg += """
  <!-- Footer Note -->
  <text x="270" y="295" text-anchor="middle" font-size="10" font-weight="600" fill="#334155">
    Objective fact-finding and mutual win-win consensus prevent escalation to external CCMA disputes
  </text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    title: str,
    prompt: str,
    options: List[str],
    correct_idx: int,
    explanation: str,
    hints: List[str],
    diagram_svg: str,
    misconception_tags: List[str],
    difficulty: str = "medium",
    duration_mins: int = 5,
    caps_weight: int = 15,
) -> Dict[str, Any]:
    """Generates a complete 6-pillar question dictionary."""
    letters = ["A", "B", "C", "D"]
    correct_letter = letters[correct_idx]
    correct_answer = options[correct_idx]

    return {
        "title": title,
        "topic": "Team perfomance assessment and conflict management",
        "subskill": subskill_id,
        "mode": f"elementary_{subskill_id}",
        "term": 2,
        "grade": 12,
        "subject": "Business Studies",
        "caps_weight_percent": caps_weight,
        "suggested_duration_mins": duration_mins,
        "difficulty": difficulty,
        "question_text": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "correct_index": correct_idx,
        "correct_letter": correct_letter,
        "explanation": explanation,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {
                "criterion": "Conceptual accuracy & CAPS alignment",
                "points": 2,
                "description": f"Correctly identifies {title} in accordance with South African curriculum standards.",
            },
            {
                "criterion": "Workplace scenario evaluation & reasoning",
                "points": 2,
                "description": explanation,
            },
        ],
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": diagram_svg,
            "diagram_role": "context",
        },
        "learning_aid": {
            "topic": "Team perfomance assessment and conflict management",
            "summary": (
                "Successful teams operate across 4 key criteria: Interpersonal Attitudes, Shared Values, Communication, "
                "and Collaboration. Understanding Tuckman's 5 stages (Forming, Storming, Norming, Performing, Adjourning) "
                "and executing structured conflict resolution and grievance procedures ensures harmonious productivity."
            ),
            "key_takeaways": [
                "Interpersonal attitudes foster trust and positive motivation.",
                "Storming is natural; constructive management transitions teams into high performing.",
                "Conflict resolution follows 6 steps from acknowledgment to follow-up.",
                "Grievances are formal individual complaints dealt with via structured internal procedures.",
            ],
        },
    }

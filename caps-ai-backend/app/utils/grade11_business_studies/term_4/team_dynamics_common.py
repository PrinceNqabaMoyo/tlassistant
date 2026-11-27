"""Grade 11 Business Studies Term 4 Topic 17: Team dynamics & conflict management.
Common Scenarios Bank, 6-Pillar Contract Formatter, and Vector 2D SVG Visual Builders.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for Team Dynamics & Conflict
# ---------------------------------------------------------------------------

ENTERPRISE_TEAM_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kagiso Aerospace & Drone Technologies Ltd",
        "city": "Centurion, Gauteng",
        "team_name": "Autonomous Drone Navigation Project Team",
        "leader": "Dr. Thabo Sithole (Systems Engineering Lead)",
        "team_size": 8,
        "conflict_context": "Software developers and mechanical engineers arguing aggressively over hardware weight limits versus artificial intelligence processing capacity.",
        "stage": "Storming",
    },
    {
        "company": "Mpumalanga Paper & Sustainable Packaging",
        "city": "Mbombela, Mpumalanga",
        "team_name": "Eco-Packaging Launch Committee",
        "leader": "Zanele Maseko (Plant Operations Manager)",
        "team_size": 10,
        "conflict_context": "Dispute over night shift allocations and overtime distribution among warehouse supervisors and machine operators.",
        "stage": "Norming",
    },
    {
        "company": "Cape Agribusiness & Vineyards Cooperative",
        "city": "Stellenbosch, Western Cape",
        "team_name": "Export Cold-Chain Modernization Taskforce",
        "leader": "Christo van der Walt (Logistics Director)",
        "team_size": 6,
        "conflict_context": "Personality clash between an assertive marketing promoter and a meticulous quality inspector regarding fruit shipping deadlines.",
        "stage": "Forming",
    },
    {
        "company": "Ekurhuleni Rail & Heavy Foundry Works",
        "city": "Boksburg, Gauteng",
        "team_name": "Locomotive Brake Assembly Cell",
        "leader": "Siphiwe Dladla (Production Foreman)",
        "team_size": 12,
        "conflict_context": "Shop steward lodging a formal grievance regarding disciplinary warnings issued without prior verbal counseling.",
        "stage": "Storming",
    },
    {
        "company": "Durban Marine Engineering & Ship Repair",
        "city": "Durban Harbour, KwaZulu-Natal",
        "team_name": "Drydock Refit Emergency Response Squad",
        "leader": "Farouk Patel (Operations Head)",
        "team_size": 7,
        "conflict_context": "Completing a 6-month container ship overhaul ahead of schedule, with team members experiencing sadness as the project disbands.",
        "stage": "Adjourning",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_tuckmans_stages_ladder_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting Bruce Tuckman's 5 Stages of Team Development."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_stage = rng.randint(0, 4)

    stages = [
        ("1. Forming", "Orientation • Polite Ambiguity • Establishing Ground Rules", "#0284C7"),
        ("2. Storming", "Friction • Competing Agendas • Leadership Challenges", "#DC2626"),
        ("3. Norming", "Cohesion • Reconciliation • Agreed Roles & Consensus", "#D97706"),
        ("4. Performing", "Synergy • Peak Productivity • Autonomous Problem-Solving", "#16A34A"),
        ("5. Adjourning", "Task Completion • Recognition • Project Disbanding", "#9333EA"),
    ]

    rungs = []
    for i, (p_title, p_desc, col) in enumerate(stages):
        y = 60 + i * 44
        is_hl = (i == hl_stage)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"
        badge_fill = col if is_hl else "#64748B"

        rung = f"""  <g transform="translate(30, {y})">
    <rect width="540" height="38" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="130" height="38" rx="6" fill="{badge_fill}"/>
    <text x="65" y="24" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">{p_title}</text>
    <text x="145" y="23" fill="#334155" font-size="8.5">{p_desc}</text>
  </g>"""
        rungs.append(rung)

    rungs_str = "\n".join(rungs)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">TUCKMAN'S FIVE STAGES OF TEAM DEVELOPMENT</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 5 Ladder Steps -->
{rungs_str}

  <!-- Footer Legend -->
  <rect x="20" y="296" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="311" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Development Dynamic: Teams must work through Storming conflict before achieving Norming cohesion and Performing synergy.</text>
</svg>"""
    return svg


def build_thomas_kilmann_conflict_grid_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the Thomas-Kilmann Conflict Mode Grid."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_quadrant = rng.choice(["competing", "collaborating", "compromising", "avoiding", "accommodating"])

    def get_style(mode: str, col: str) -> tuple[str, str, str]:
        if mode == hl_quadrant:
            return col, "#EFF6FF", "2.5"
        return "#CBD5E1", "#FFFFFF", "1"

    b_comp, bg_comp, w_comp = get_style("competing", "#DC2626")
    b_collab, bg_collab, w_collab = get_style("collaborating", "#16A34A")
    b_comp_m, bg_comp_m, w_comp_m = get_style("compromising", "#D97706")
    b_avoid, bg_avoid, w_avoid = get_style("avoiding", "#64748B")
    b_accom, bg_accom, w_accom = get_style("accommodating", "#2563EB")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">THOMAS-KILMANN CONFLICT MANAGEMENT MODES GRID</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Axis Lines -->
  <!-- Y Axis: Assertiveness -->
  <line x1="80" y1="270" x2="80" y2="60" stroke="#475569" stroke-width="2"/>
  <polygon points="80,55 76,65 84,65" fill="#475569"/>
  <text x="75" y="165" text-anchor="middle" fill="#1E293B" font-size="9" font-weight="700" transform="rotate(-90 75 165)">ASSERTIVENESS (Focus on own goals)</text>

  <!-- X Axis: Cooperativeness -->
  <line x1="80" y1="270" x2="560" y2="270" stroke="#475569" stroke-width="2"/>
  <polygon points="565,270 555,266 555,274" fill="#475569"/>
  <text x="320" y="286" text-anchor="middle" fill="#1E293B" font-size="9" font-weight="700">COOPERATIVENESS (Focus on others' goals) →</text>

  <!-- Mode 1: Competing (Top-Left) -->
  <g transform="translate(100, 65)">
    <rect width="190" height="65" rx="6" fill="{bg_comp}" stroke="{b_comp}" stroke-width="{w_comp}"/>
    <text x="95" y="22" text-anchor="middle" fill="#DC2626" font-size="10" font-weight="700">COMPETING (Forcing)</text>
    <text x="95" y="40" text-anchor="middle" fill="#475569" font-size="8">High Assertiveness • Low Cooperation</text>
    <text x="95" y="54" text-anchor="middle" fill="#64748B" font-size="7.5" font-style="italic">"My way or the highway" (Emergency)</text>
  </g>

  <!-- Mode 2: Collaborating (Top-Right) -->
  <g transform="translate(350, 65)">
    <rect width="190" height="65" rx="6" fill="{bg_collab}" stroke="{b_collab}" stroke-width="{w_collab}"/>
    <text x="95" y="22" text-anchor="middle" fill="#16A34A" font-size="10" font-weight="700">COLLABORATING (Win-Win)</text>
    <text x="95" y="40" text-anchor="middle" fill="#475569" font-size="8">High Assertiveness • High Cooperation</text>
    <text x="95" y="54" text-anchor="middle" fill="#64748B" font-size="7.5" font-style="italic">"Two heads are better than one"</text>
  </g>

  <!-- Mode 3: Compromising (Center) -->
  <g transform="translate(225, 140)">
    <rect width="190" height="55" rx="6" fill="{bg_comp_m}" stroke="{b_comp_m}" stroke-width="{w_comp_m}"/>
    <text x="95" y="20" text-anchor="middle" fill="#D97706" font-size="9.5" font-weight="700">COMPROMISING (Sharing)</text>
    <text x="95" y="36" text-anchor="middle" fill="#475569" font-size="7.5">Moderate Assertiveness &amp; Cooperation</text>
    <text x="95" y="48" text-anchor="middle" fill="#64748B" font-size="7" font-style="italic">"Let's split the difference"</text>
  </g>

  <!-- Mode 4: Avoiding (Bottom-Left) -->
  <g transform="translate(100, 202)">
    <rect width="190" height="60" rx="6" fill="{bg_avoid}" stroke="{b_avoid}" stroke-width="{w_avoid}"/>
    <text x="95" y="20" text-anchor="middle" fill="#64748B" font-size="9.5" font-weight="700">AVOIDING (Withdrawing)</text>
    <text x="95" y="36" text-anchor="middle" fill="#475569" font-size="7.5">Low Assertiveness • Low Cooperation</text>
    <text x="95" y="49" text-anchor="middle" fill="#64748B" font-size="7" font-style="italic">"Leave well enough alone"</text>
  </g>

  <!-- Mode 5: Accommodating (Bottom-Right) -->
  <g transform="translate(350, 202)">
    <rect width="190" height="60" rx="6" fill="{bg_accom}" stroke="{b_accom}" stroke-width="{w_accom}"/>
    <text x="95" y="20" text-anchor="middle" fill="#2563EB" font-size="9.5" font-weight="700">ACCOMMODATING (Smoothing)</text>
    <text x="95" y="36" text-anchor="middle" fill="#475569" font-size="7.5">Low Assertiveness • High Cooperation</text>
    <text x="95" y="49" text-anchor="middle" fill="#64748B" font-size="7" font-style="italic">"It matters more to you than me"</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="300" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="314" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Model Insight: Each mode is appropriate in specific situations; Collaborating achieves sustainable long-term integration.</text>
</svg>"""
    return svg


def build_grievance_procedure_flowchart_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 5-Stage Statutory Workplace Grievance Escalation Flow."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_step = rng.randint(0, 4)

    steps = [
        ("Step 1", "Informal Discussion", "Verbal discussion with immediate supervisor", "#0284C7"),
        ("Step 2", "Formal Grievance", "Written submission to departmental manager", "#EA580C"),
        ("Step 3", "Grievance Hearing", "Formal hearing with HR & representative", "#D97706"),
        ("Step 4", "Executive Appeal", "Escalation to senior management/CEO", "#2563EB"),
        ("Step 5", "External Dispute", "CCMA conciliation / Labour Court referral", "#DC2626"),
    ]

    cards = []
    for i, (s_num, s_title, s_desc, col) in enumerate(steps):
        x = 24 + i * 110
        is_hl = (i == hl_step)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 95)">
    <rect width="104" height="150" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="104" height="24" rx="6" fill="{col}"/>
    <text x="52" y="16" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">{s_num}</text>
    <text x="52" y="44" text-anchor="middle" fill="{col}" font-size="9" font-weight="700">{s_title}</text>
    <foreignObject x="6" y="54" width="92" height="88">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px;color:#334155;line-height:1.25;text-align:center;padding-top:4px;">
        {s_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="36" rx="6" fill="#1E293B"/>
  <text x="240" y="38" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">WORKPLACE GRIEVANCE RESOLUTION PROCEDURE (LRA)</text>
  <rect x="470" y="21" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="37" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Flow Line -->
  <line x1="60" y1="78" x2="540" y2="78" stroke="#0284C7" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- 5 Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="295" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="310" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Statutory Right: Employees have the right to be assisted by a trade union representative at every formal grievance stage.</text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# Canonical 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    question_text: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    hints: List[str],
    misconception_tags: List[str],
    diagram_spec: Optional[Any] = None,
    svg_diagram: Optional[Any] = None,
    title: Optional[str] = None,
    difficulty: str = "medium",
    marks: int = 2,
    mode: str = "compound",
    term: int = 4,
    caps_weight_percent: int = 25,
    suggested_duration_mins: int = 4,
) -> Dict[str, Any]:
    """Produces a canonical dictionary strictly fulfilling the 6-pillar contract."""
    final_diagram_spec = None
    diag_input = diagram_spec or svg_diagram
    if diag_input:
        if isinstance(diag_input, dict):
            final_diagram_spec = diag_input
        else:
            final_diagram_spec = {
                "kind": "inline_svg",
                "svg": diag_input,
                "diagram_role": "context",
            }

    correct_index = options.index(correct_answer) if correct_answer in options else 0
    clean_title = title or subskill_id.replace("_", " ").title()

    return {
        "title": clean_title,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "mode": mode,
        "subskill": subskill_id,
        "subskill_id": subskill_id,
        "difficulty": difficulty,
        "marks": marks,
        "prompt": question_text,
        "question_text": question_text,
        "options": options,
        "correct_index": correct_index,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "diagram_spec": final_diagram_spec,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {
                "subskill": subskill_id,
                "criteria": f"Correctly analyzes or classifies {subskill_id.replace('_', ' ')}",
                "marks": marks,
            }
        ],
        "modality": "multiple_choice",
        "solution_type": "conceptual",
    }

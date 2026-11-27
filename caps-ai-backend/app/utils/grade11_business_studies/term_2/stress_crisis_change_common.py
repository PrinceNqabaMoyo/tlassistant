"""Grade 11 Business Studies Term 2 Topic 9: Stress, crisis and change management.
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
# South African Enterprise Scenarios Bank for Stress, Crisis & Change
# ---------------------------------------------------------------------------

ENTERPRISE_CRISIS_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kopanong Manufacturing Ltd",
        "industry": "Automotive Component Fabrication",
        "city": "Rosslyn, Pretoria",
        "executive": "Kagiso Molefe",
        "stressor": "Assembly line operators working double 12-hour shifts to meet international export deadlines",
        "crisis_event": "Substation transformer explosion cutting factory electrical power during peak production",
        "change_context": "Transitioning from manual mechanical stamping to 4IR automated robotic welding systems",
        "workforce_size": 350,
    },
    {
        "company": "Siyathuthuka Logistics (Pty) Ltd",
        "industry": "Long-Haul Cold Chain Freight",
        "city": "Durban Harbour, KwaZulu-Natal",
        "executive": "Naledi Buthelezi",
        "stressor": "Dispatch coordinators facing round-the-clock driver tracking and harbor container congestion",
        "crisis_event": "Severe flash flooding submerging depot freight bays and stranding refrigerated cargo",
        "change_context": "Implementing Employment Equity Act (EEA) numerical targets and fast-tracking senior fleet managers",
        "workforce_size": 220,
    },
    {
        "company": "Bokamoso Retail Supermarkets",
        "industry": "Fresh Produce & FMCG Distribution",
        "city": "Polokwane, Limpopo",
        "executive": "Farouk Cassim",
        "stressor": "Store supervisors managing erratic supply deliveries, tight shelf-life deadlines, and high staff turnover",
        "crisis_event": "Ransomware cyberattack locking point-of-sale checkout scanners across 18 regional branch stores",
        "change_context": "Restructuring regional procurement into centralized e-commerce automated distribution hubs",
        "workforce_size": 480,
    },
    {
        "company": "Ubuntu Mining Equipment Inc.",
        "industry": "Deep-Level Drilling Machinery",
        "city": "Rustenburg, North West",
        "executive": "Zanele Sithole",
        "stressor": "Mechanical engineers experiencing role ambiguity, heavy overtime, and aggressive production bonuses",
        "crisis_event": "Unprotected wildcat strike halting heavy machinery maintenance bays for five consecutive days",
        "change_context": "Globalisation pressures requiring ISO 9001 quality standardization to compete with German imports",
        "workforce_size": 600,
    },
    {
        "company": "Cape Flora Agritech (Pty) Ltd",
        "industry": "Horticultural Hydroponics & Floriculture",
        "city": "Paarl, Western Cape",
        "executive": "Pieter van der Merwe",
        "stressor": "Greenhouse technicians enduring high summer temperatures and stringent pesticide phytosanitary audits",
        "crisis_event": "Severe water canal contamination contaminating hydroponic nutrient tanks 48 hours before export shipment",
        "change_context": "Downsizing administrative payroll and retrenching redundant manual packaging staff due to mechanization",
        "workforce_size": 180,
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_kotters_8_steps_change_ladder_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting John P. Kotter's 8-Step Change Model."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_step = rng.randint(1, 8)

    steps = [
        (1, "Establish Urgency", "Motivate workforce with compelling market realities", "#DC2626", "Climate"),
        (2, "Guiding Coalition", "Assemble influential leaders to guide change", "#EA580C", "Climate"),
        (3, "Vision & Strategy", "Formulate clear values and transformation goals", "#D97706", "Climate"),
        (4, "Communicate Vision", "Broadly share strategy through open dialogue", "#2563EB", "Enable"),
        (5, "Empower Action", "Remove organizational barriers and reward initiative", "#0284C7", "Enable"),
        (6, "Short-Term Wins", "Celebrate early tangible milestone victories", "#0D9488", "Enable"),
        (7, "Consolidate Gains", "Deepen reform momentum and expand changes", "#16A34A", "Sustain"),
        (8, "Anchor in Culture", "Embed new behaviours into permanent corporate DNA", "#15803D", "Sustain"),
    ]

    rungs = []
    for s_num, s_title, s_desc, col, phase in steps:
        y = 55 + (8 - s_num) * 32
        is_hl = (s_num == hl_step)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"
        badge_fill = col if is_hl else "#64748B"

        rung = f"""  <g transform="translate(30, {y})">
    <rect width="540" height="28" rx="5" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="32" height="28" rx="5" fill="{badge_fill}"/>
    <text x="16" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">#{s_num}</text>
    <text x="44" y="18" fill="{col}" font-size="10" font-weight="700">{s_title}</text>
    <text x="210" y="18" fill="#475569" font-size="8.5">{s_desc}</text>
    <rect x="460" y="5" width="70" height="18" rx="3" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="495" y="17" text-anchor="middle" fill="#334155" font-size="8" font-weight="600">{phase}</text>
  </g>"""
        rungs.append(rung)

    rungs_str = "\n".join(rungs)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 350" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">JOHN P. KOTTER'S 8-STEP CHANGE MANAGEMENT LADDER</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 8 Steps Ladder -->
{rungs_str}

  <!-- Footer Legend -->
  <rect x="20" y="318" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="333" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Phases: Steps 1-3 Climate for Change • Steps 4-6 Enable Organisation • Steps 7-8 Sustain Change</text>
</svg>"""
    return svg


def build_stress_performance_yerkes_dodson_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the Yerkes-Dodson Stress-Performance Inverted-U Curve."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"

    curve_zones = [
        ("Underload Zone", "Low stress, boredom, apathy, and lethargy", "#0284C7", 120, 210),
        ("Optimal Performance Zone", "Eustress, energized, peak productivity, and focused flow", "#16A34A", 300, 95),
        ("Overload & Burnout Zone", "Distress, fatigue, anxiety, absenteeism, and exhaustion", "#DC2626", 480, 210),
    ]
    focal_zone, focal_desc, focal_col, marker_x, marker_y = rng.choice(curve_zones)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 350" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <linearGradient id="curveGrad_{seed}" x1="0%" y1="0%" x2="100%" y2="0%">
      <stop offset="0%" stop-color="#0284C7"/>
      <stop offset="50%" stop-color="#16A34A"/>
      <stop offset="100%" stop-color="#DC2626"/>
    </linearGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">YERKES-DODSON WORKPLACE STRESS &amp; PERFORMANCE CURVE</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Focus Banner -->
  <rect x="20" y="52" width="560" height="24" rx="4" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="300" y="68" text-anchor="middle" fill="#1E40AF" font-size="9.5" font-weight="700">FOCUS: {focal_zone} — {focal_desc}</text>

  <!-- Graph Axes -->
  <line x1="70" y1="270" x2="550" y2="270" stroke="#64748B" stroke-width="2"/>
  <line x1="70" y1="270" x2="70" y2="85" stroke="#64748B" stroke-width="2"/>
  <text x="310" y="292" text-anchor="middle" fill="#475569" font-size="9" font-weight="700">WORKPLACE STRESS LEVEL (STIMULATION / DEMANDS) →</text>
  <text x="35" y="175" text-anchor="middle" fill="#475569" font-size="9" font-weight="700" transform="rotate(-90 35 175)">PERFORMANCE →</text>

  <!-- Inverted U Curve -->
  <path d="M 80 260 Q 300 80 540 260" fill="none" stroke="url(#curveGrad_{seed})" stroke-width="4"/>

  <!-- Zone Boundary Dashes -->
  <line x1="210" y1="90" x2="210" y2="270" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4,4"/>
  <line x1="390" y1="90" x2="390" y2="270" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4,4"/>

  <!-- Zone Badges -->
  <rect x="90" y="235" width="100" height="24" rx="4" fill="#E0F2FE" stroke="#0284C7"/>
  <text x="140" y="250" text-anchor="middle" fill="#0369A1" font-size="8" font-weight="700">Underload (Boredom)</text>

  <rect x="245" y="95" width="110" height="24" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
  <text x="300" y="110" text-anchor="middle" fill="#15803D" font-size="8" font-weight="700">Optimal Performance</text>

  <rect x="420" y="235" width="110" height="24" rx="4" fill="#FEE2E2" stroke="#DC2626"/>
  <text x="475" y="250" text-anchor="middle" fill="#991B1B" font-size="8" font-weight="700">Overload (Burnout)</text>

  <!-- Dynamic Marker Point -->
  <circle cx="{marker_x}" cy="{marker_y}" r="8" fill="{focal_col}" stroke="#FFFFFF" stroke-width="2"/>

  <!-- Footer Legend -->
  <rect x="20" y="318" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="333" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Workplace Balance: Stress management aims to maintain staff in the green zone of peak productivity.</text>
</svg>"""
    return svg


def build_crisis_management_lifecycle_funnel_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 5-Stage Crisis Management Response Lifecycle."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_stage = rng.randint(0, 4)

    stages = [
        ("Phase 1", "Risk Audit & Plan", "Identify hazards, draft contingency plans & emergency SOPs", "#0284C7"),
        ("Phase 2", "Immediate Containment", "Respond calmly, assess danger, activate team & limit damage", "#DC2626"),
        ("Phase 3", "Emergency Comms", "Appoint single media spokesperson & brief stakeholders", "#D97706"),
        ("Phase 4", "Business Continuity", "Reroute operations, deploy backup power & safeguard staff", "#2563EB"),
        ("Phase 5", "Debrief & Review", "Counsel affected staff, evaluate plan & amend safety protocols", "#16A34A"),
    ]

    cards = []
    for i, (p_num, p_title, p_desc, col) in enumerate(stages):
        x = 24 + i * 110
        is_hl = (i == hl_stage)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 95)">
    <rect width="104" height="150" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="104" height="24" rx="6" fill="{col}"/>
    <text x="52" y="16" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">{p_num}</text>
    <text x="52" y="44" text-anchor="middle" fill="{col}" font-size="9" font-weight="700">{p_title}</text>
    <foreignObject x="6" y="54" width="92" height="88">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px;color:#334155;line-height:1.25;text-align:center;padding-top:4px;">
        {p_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="36" rx="6" fill="#1E293B"/>
  <text x="240" y="38" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">FIVE-STAGE WORKPLACE CRISIS MANAGEMENT LIFECYCLE</text>
  <rect x="470" y="21" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="37" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Flow Line -->
  <line x1="60" y1="78" x2="540" y2="78" stroke="#0284C7" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- 5 Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="295" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="310" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Emergency Protocol: Rapid calm assessment, clear stakeholder messaging, and structured post-crisis debriefing.</text>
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
    diagram_spec: Optional[Dict[str, Any]] = None,
    difficulty: str = "medium",
    marks: int = 2,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Produces a canonical dictionary strictly fulfilling the 6-pillar contract."""
    return {
        "term": 2,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 45,
        "mode": mode,
        "subskill": subskill_id,
        "subskill_id": subskill_id,
        "difficulty": difficulty,
        "marks": marks,
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "diagram_spec": diagram_spec,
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

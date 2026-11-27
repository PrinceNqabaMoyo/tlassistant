"""Grade 11 Business Studies Term 3 Topic 13: Presentation of business information.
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
# South African Business Scenarios Bank for Presentations & Reporting
# ---------------------------------------------------------------------------

ENTERPRISE_PRESENTATION_BANK: List[Dict[str, Any]] = [
    {
        "company": "Khumalo Logistics & Cold Chain Ltd",
        "city": "Sandton, Johannesburg",
        "presenter": "Sipho Khumalo (Chief Financial Officer)",
        "audience": "JSE Institutional Investors & Bank Lenders",
        "topic": "Annual Financial Results & Fleet Electrification Capital Expenditure",
        "visual_aid": "Data projector presentation with line graphs and audited financial handouts",
        "challenge": "Hostile questioning from analysts regarding rising fuel debt and delayed vessel offloading in Durban Harbour",
    },
    {
        "company": "Bokamoso Health & Pharmaceuticals (Pty) Ltd",
        "city": "Durban, KwaZulu-Natal",
        "presenter": "Dr. Ayanda Mkhize (R&D Director)",
        "audience": "Provincial Health Department Procurement Officials",
        "topic": "Analytical Research Report on Vaccine Cold-Chain Integrity in Rural Clinics",
        "visual_aid": "Executive summary report, pie charts of provincial coverage, and interactive digital slides",
        "challenge": "Translating complex pharmaceutical temperature data into simple actionable procurement recommendations",
    },
    {
        "company": "Limpopo Agri-Fresh Export Cooperatives",
        "city": "Tzaneen, Limpopo",
        "presenter": "Nomvula Dlamini (Marketing General Manager)",
        "audience": "Citrus Farmers & Packaging Depot Supervisors",
        "topic": "Export Quality Packaging Standards and European Phytosanitary Compliance",
        "visual_aid": "High-contrast visual posters in packaging bays, bilingual handouts, and process flowcharts",
        "challenge": "Presenting technical chemical pesticide threshold tables to non-technical seasonal farm labourers",
    },
    {
        "company": "Ubuntu Mining Machinery Group",
        "city": "Rustenburg, North West",
        "presenter": "Kagiso Phiri (Head of Safety & Operations)",
        "audience": "Mine Health and Safety Committee & Trade Union Representatives",
        "topic": "Quarterly Occupational Accident Investigation & Corrective Machinery Action Plan",
        "visual_aid": "Bar graphs comparing injury frequency rates, root-cause diagrams, and formal written reports",
        "challenge": "Responding calmly to aggressive union shop steward queries regarding hydraulic brake failure audits",
    },
    {
        "company": "Cape Craft Beverage Enterprises",
        "city": "Paarl, Western Cape",
        "presenter": "Pieter van der Byl (Brand Strategy Lead)",
        "audience": "Retail Chain Category Buyers & Wholesalers",
        "topic": "Commercial Sales Pitch and AIDA Promotional Flyer Launch for Organic Rooibos Iced Tea",
        "visual_aid": "Full-colour marketing flyers, sample product displays, and projected ROI comparison tables",
        "challenge": "Convincing sceptical retail buyers that higher organic packaging costs will deliver higher shelf margin turnover",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_presentation_planning_funnel_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 5-Stage Presentation Lifecycle."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_stage = rng.randint(0, 4)

    stages = [
        ("Stage 1", "Audience Profiling", "Analyze demographics, knowledge level & expectations", "#0284C7"),
        ("Stage 2", "Content Structuring", "Draft outline: clear intro, body facts & summary conclusion", "#EA580C"),
        ("Stage 3", "Visual Aid Design", "Prepare readable slides, contrasting posters & summary handouts", "#D97706"),
        ("Stage 4", "Rehearsal & Logistics", "Test data projector, check venue acoustics & time delivery", "#2563EB"),
        ("Stage 5", "Delivery & Q&A", "Maintain eye contact, voice pace & non-aggressive answers", "#16A34A"),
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
  <text x="240" y="38" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">FIVE-STAGE PRESENTATION PLANNING &amp; DELIVERY LIFECYCLE</text>
  <rect x="470" y="21" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="37" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Flow Line -->
  <line x1="60" y1="78" x2="540" y2="78" stroke="#0284C7" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- 5 Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="295" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="310" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Best Practice: 80% preparation, 20% delivery. Thorough rehearsal ensures confidence during Q&amp;A.</text>
</svg>"""
    return svg


def build_visual_aids_effectiveness_matrix_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting 4 Primary Visual Aids across Audience Size & Interactivity."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_quadrant = rng.randint(0, 3)

    quadrants = [
        ("PowerPoint Slides", "Large Audiences • Structured visual impact • Requires power & projector", "#0284C7", 30, 70),
        ("Printed Handouts", "All Audience Sizes • Deep reference & note-taking • Risk of distraction", "#16A34A", 305, 70),
        ("Display Posters", "Passing Foot Traffic • Quick high-impact branding • Limited detail", "#D97706", 30, 185),
        ("Flipcharts & Whiteboard", "Small Interactive Groups • Brainstorming & real-time notes • Low visibility", "#9333EA", 305, 185),
    ]

    cards = []
    for i, (q_title, q_desc, col, x, y) in enumerate(quadrants):
        is_hl = (i == hl_quadrant)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, {y})">
    <rect width="265" height="100" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="265" height="24" rx="6" fill="{col}"/>
    <text x="132" y="16" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">{q_title}</text>
    <foreignObject x="10" y="30" width="245" height="65">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8.5px;color:#334155;line-height:1.35;padding-top:4px;">
        {q_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">VISUAL AIDS EFFECTIVENESS &amp; APPLICATION MATRIX</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 4 Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="294" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="308" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Rule: Match visual aid to audience size, venue lighting, and required depth of technical retention.</text>
</svg>"""
    return svg


def build_report_writing_architecture_tree_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 7-Step Business Report Writing Architecture."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_step = rng.randint(1, 7)

    steps = [
        (1, "Terms of Reference", "Define purpose, scope, objectives & target audience", "#0284C7"),
        (2, "Conduct Research", "Gather verified primary data & secondary industry stats", "#EA580C"),
        (3, "Write Outline", "Structure sections logically and eliminate irrelevant data", "#D97706"),
        (4, "Write First Draft", "Compile rough draft organizing analysis and body facts", "#2563EB"),
        (5, "Analyze Findings", "Present objective interpretation of facts and metrics", "#0D9488"),
        (6, "Recommendations", "Formulate realistic actionable course of operational action", "#16A34A"),
        (7, "Edit & Distribute", "Proofread typos, check layout & distribute to stakeholders", "#15803D"),
    ]

    rungs = []
    for s_num, s_title, s_desc, col in steps:
        y = 52 + (s_num - 1) * 34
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
    <text x="220" y="18" fill="#475569" font-size="8.5">{s_desc}</text>
  </g>"""
        rungs.append(rung)

    rungs_str = "\n".join(rungs)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="32" rx="6" fill="#1E293B"/>
  <text x="240" y="33" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">SEVEN-STEP FORMAL BUSINESS REPORT WRITING FRAMEWORK</text>
  <rect x="470" y="16" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="32" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 7 Steps Ladder -->
{rungs_str}

  <!-- Footer Legend -->
  <rect x="20" y="296" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="311" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Report Integrity: Setting clear Terms of Reference early keeps findings and recommendations on track.</text>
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
    term: int = 3,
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

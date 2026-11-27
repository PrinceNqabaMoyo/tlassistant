"""Grade 12 Business Studies Term 3 Topic 13: Presentations & data responses.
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
# South African Business Scenarios Bank for Presentations & Data Responses
# ---------------------------------------------------------------------------

ENTERPRISE_PRESENTATION_BANK: List[Dict[str, Any]] = [
    {
        "company": "Sizwe Mining & Renewable Energy Corp",
        "presenter": "Bongani Sithole (Head of Investor Relations)",
        "audience": "Institutional asset managers and investment analysts at the JSE",
        "city": "Sandton, Johannesburg, Gauteng",
        "topic": "Annual financial results and capital allocation toward green hydrogen infrastructure",
        "visual_aid": "PowerPoint & Interactive Data Projector",
    },
    {
        "company": "Kanyisa Community Healthcare Foundation",
        "presenter": "Dr. Naledi Mokoena (Executive Director)",
        "audience": "Rural health workers and community clinic volunteers",
        "city": "Mbombela, Mpumalanga",
        "topic": "Implementation of pediatric immunization outreach and mobile health clinics",
        "visual_aid": "Flipcharts & Color Infographic Handouts",
    },
    {
        "company": "Inyathi Commercial Vehicle Manufacturers Ltd",
        "presenter": "Johan van Zyl (Chief Engineering Director)",
        "audience": "Dealership franchise owners and fleet procurement executives",
        "city": "Gqeberha, Eastern Cape",
        "topic": "Launch of electric medium-duty commercial transport trucks",
        "visual_aid": "Smartboard & Technical Specification Brochures",
    },
    {
        "company": "Durban Bay Maritime Cold-Chain Logistics",
        "presenter": "Devashni Govender (Operations Director)",
        "audience": "Port authority officials, customs regulators, and trade union delegates",
        "city": "Durban Central, KwaZulu-Natal",
        "topic": "Automated reefer container terminal throughput and cold-chain integrity protocols",
        "visual_aid": "Overhead Transparencies & Roll-up Banners",
    },
    {
        "company": "Cape Botanicals & Essential Oils (Pty) Ltd",
        "presenter": "Annelise Venter (Chief Marketing Officer)",
        "audience": "European export buyers at an international natural cosmetics trade expo",
        "city": "Stellenbosch, Western Cape",
        "topic": "Organic rooibos and marula oil cosmetic formulations with verified fair-trade sourcing",
        "visual_aid": "Multimedia Video Slides & Laminated Product Sample Cards",
    },
    {
        "company": "Mohlakeng Spaza Wholesale Cooperative",
        "presenter": "Tshepo Moloi (Operations Coordinator)",
        "audience": "150 township informal retail grocery owners",
        "city": "Soweto, Gauteng",
        "topic": "Bulk grocery buying discounts, mobile ordering app, and digital inventory management",
        "visual_aid": "Interactive Posters & Printed Price Catalogues",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_presentation_mastery_lifecycle_funnel_svg(
    active_stage: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG diagram illustrating
    the 3-phase presentation cycle: Before (Prep) -> During (Delivery) -> After (Feedback & Q&A).
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"PRES-{seed % 10000:04d}"
    drift = rng.randint(-3, 3)

    phases = [
        {
            "name": "1. BEFORE (PREPARATION)",
            "color": "#3B82F6",
            "items": "Audience profiling, clear purpose, rehearsal & timing, venue/AV tech check, handouts prep",
        },
        {
            "name": "2. DURING (DELIVERY)",
            "color": "#10B981",
            "items": "Eye contact, upright posture, voice modulation, pacing, audience engagement, avoid hiding",
        },
        {
            "name": "3. AFTER (DATA RESPONSES)",
            "color": "#8B5CF6",
            "items": "Polite non-aggressive Q&A, active listening, clarify questions, admit unknowns, reflect for next time",
        },
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <!-- Header Banner -->',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">3-PHASE PRESENTATION MASTERY LIFECYCLE</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">STAGE: {seed_token}</text>',
    ]

    box_w = 172
    box_h = 145
    gap = 20
    start_x = 24 + drift

    for i, p in enumerate(phases):
        bx = start_x + i * (box_w + gap)
        by = 50
        is_sel = (active_stage and p["name"].split()[1].lower() in active_stage.lower())

        fill_b = "#1E3A8A" if is_sel else "#1E293B"
        stroke_b = "#60A5FA" if is_sel else p["color"]

        svg_parts.extend([
            f'  <!-- Stage Box {i+1}: {p["name"]} -->',
            f'  <rect x="{bx}" y="{by}" width="{box_w}" height="{box_h}" rx="6" fill="{fill_b}" stroke="{stroke_b}" stroke-width="1.5"/>',
            f'  <rect x="{bx}" y="{by}" width="{box_w}" height="28" rx="6" fill="#0F172A" stroke="{stroke_b}" stroke-width="1"/>',
            f'  <text x="{bx + box_w/2}" y="{by + 18}" text-anchor="middle" fill="{p["color"]}" font-size="9" font-weight="700">{p["name"]}</text>',
            f'  <foreignObject x="{bx + 10}" y="{by + 36}" width="{box_w - 20}" height="{box_h - 44}">',
            f'    <p xmlns="http://www.w3.org/1999/xhtml" style="color:#CBD5E1; font-size:8px; line-height:1.35; margin:0;">{p["items"]}</p>',
            f'  </foreignObject>',
        ])

        # Arrow to next stage
        if i < 2:
            ax = bx + box_w + 3
            ay = by + 72
            svg_parts.extend([
                f'  <!-- Arrow {i+1}->{i+2} -->',
                f'  <line x1="{ax}" y1="{ay}" x2="{ax + 13}" y2="{ay}" stroke="#64748B" stroke-width="2"/>',
                f'  <polygon points="{ax + 13},{ay - 3} {ax + 17},{ay} {ax + 13},{ay + 3}" fill="#64748B"/>',
            ])

    # Feedback reflection loop from After to Before
    svg_parts.extend([
        f'  <!-- Continuous reflection loop -->',
        f'  <path d="M 500 205 Q 300 236 100 205" fill="none" stroke="#A855F7" stroke-width="1.5" stroke-dasharray="3,3"/>',
        f'  <polygon points="100,205 107,202 105,208" fill="#A855F7"/>',
        f'  <text x="300" y="226" text-anchor="middle" fill="#C084FC" font-size="7.5">Continuous Reflection & Areas of Improvement for Future Presentations</text>',
    ])

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_six_visual_aids_evaluation_matrix_svg(
    active_aid: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG matrix evaluating
    the 6 CAPS Visual Aids across Interactivity, Tech Reliability, Audience Scale, and Cost.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"AIDS-{seed % 10000:04d}"
    jitter = rng.randint(0, 4)

    aids = [
        {"name": "PowerPoint / Projector", "pos": "Dynamic multimedia & graphics", "neg": "Load shedding / tech failure risk", "col": "#3B82F6"},
        {"name": "Overhead Transparencies", "pos": "Manual annotations; backup aid", "neg": "Outdated; dimmed room stops notes", "col": "#0D9488"},
        {"name": "Handouts / Flyers", "pos": "Permanent tangible take-away", "neg": "Distracts audience if given early", "col": "#10B981"},
        {"name": "Flipcharts", "pos": "Captures live brainstorm ideas", "neg": "Messy handwriting; small groups only", "col": "#F59E0B"},
        {"name": "Interactive Smartboards", "pos": "Touch edits; saves digital notes", "neg": "High tech cost; requires electricity", "col": "#8B5CF6"},
        {"name": "Posters / Banners", "pos": "Continuous branding; durable", "neg": "Static; cannot answer live queries", "col": "#EC4899"},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <rect x="16" y="8" width="568" height="26" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="25" fill="#F8FAFC" font-size="11" font-weight="700">6 CAPS VISUAL AIDS: IMPACT EVALUATION MATRIX</text>',
        f'  <text x="560" y="25" text-anchor="end" fill="#64748B" font-size="9" font-family="monospace">REF: {seed_token}</text>',
        f'  <!-- Header Row -->',
        f'  <rect x="24" y="38" width="160" height="18" rx="2" fill="#334155"/>',
        f'  <text x="32" y="50" fill="#F8FAFC" font-size="8" font-weight="700">VISUAL AID TYPE</text>',
        f'  <rect x="188" y="38" width="195" height="18" rx="2" fill="#065F46"/>',
        f'  <text x="196" y="50" fill="#A7F3D0" font-size="8" font-weight="700">ADVANTAGES (+)</text>',
        f'  <rect x="387" y="38" width="189" height="18" rx="2" fill="#991B1B"/>',
        f'  <text x="395" y="50" fill="#FECACA" font-size="8" font-weight="700">DISADVANTAGES (-)</text>',
    ]

    row_y = 60
    row_h = 28
    for i, a in enumerate(aids):
        is_sel = (active_aid and a["name"].lower().split()[0] in active_aid.lower())
        bg_fill = "#1E3A8A" if is_sel else ("#1E293B" if i % 2 == 0 else "#0F172A")
        border_col = "#60A5FA" if is_sel else "#334155"

        svg_parts.extend([
            f'  <!-- Row {i+1}: {a["name"]} -->',
            f'  <rect x="24" y="{row_y}" width="552" height="{row_h - 2}" rx="3" fill="{bg_fill}" stroke="{border_col}" stroke-width="1"/>',
            f'  <circle cx="32" cy="{row_y + 13}" r="3" fill="{a["col"]}"/>',
            f'  <text x="40" y="{row_y + 16}" fill="#F8FAFC" font-size="8" font-weight="600">{a["name"]}</text>',
            f'  <text x="196" y="{row_y + 16}" fill="#E2E8F0" font-size="7.5">{a["pos"]}</text>',
            f'  <text x="395" y="{row_y + 16}" fill="#CBD5E1" font-size="7.5">{a["neg"]}</text>',
        ])
        row_y += row_h

    svg_parts.append(
        f'  <text x="24" y="232" fill="#64748B" font-size="7.5">CAPS Business Studies Gr12 Assessment Matrix | Calibration Index: {100 + jitter * 2}%</text>'
    )
    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_data_response_analytical_dashboard_svg(
    chart_type: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG multi-chart analytics dashboard
    illustrating non-verbal data presentations (Bar Chart, Pie Chart, and Line Graph).
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"DASH-{seed % 10000:04d}"
    v1 = 40 + rng.randint(-5, 10)
    v2 = 65 + rng.randint(-5, 10)
    v3 = 85 + rng.randint(-5, 10)
    v4 = 110 + rng.randint(-5, 10)

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <rect x="16" y="8" width="568" height="26" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="25" fill="#F8FAFC" font-size="11" font-weight="700">NON-VERBAL DATA RESPONSE ANALYTICAL DASHBOARD</text>',
        f'  <text x="560" y="25" text-anchor="end" fill="#64748B" font-size="9" font-family="monospace">DATA: {seed_token}</text>',
        f'  <!-- Panel 1: Bar Chart (Quarterly Revenue in Rm) -->',
        f'  <rect x="24" y="40" width="170" height="170" rx="5" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="34" y="56" fill="#38BDF8" font-size="8.5" font-weight="700">Quarterly Sales (R\'000s)</text>',
        f'  <line x1="40" y1="180" x2="180" y2="180" stroke="#475569" stroke-width="1"/>',
        f'  <line x1="40" y1="70" x2="40" y2="180" stroke="#475569" stroke-width="1"/>',
        f'  <rect x="52" y="{180 - v1 * 0.9}" width="20" height="{v1 * 0.9}" fill="#3B82F6" rx="2"/>',
        f'  <text x="62" y="192" text-anchor="middle" fill="#94A3B8" font-size="7">Q1</text>',
        f'  <rect x="82" y="{180 - v2 * 0.9}" width="20" height="{v2 * 0.9}" fill="#60A5FA" rx="2"/>',
        f'  <text x="92" y="192" text-anchor="middle" fill="#94A3B8" font-size="7">Q2</text>',
        f'  <rect x="112" y="{180 - v3 * 0.9}" width="20" height="{v3 * 0.9}" fill="#10B981" rx="2"/>',
        f'  <text x="122" y="192" text-anchor="middle" fill="#94A3B8" font-size="7">Q3</text>',
        f'  <rect x="142" y="{180 - v4 * 0.9}" width="20" height="{v4 * 0.9}" fill="#34D399" rx="2"/>',
        f'  <text x="152" y="192" text-anchor="middle" fill="#94A3B8" font-size="7">Q4</text>',
        f'  <!-- Panel 2: Pie Chart (Market Share Proportions) -->',
        f'  <rect x="206" y="40" width="180" height="170" rx="5" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="216" y="56" fill="#FCD34D" font-size="8.5" font-weight="700">Market Share Distribution</text>',
        f'  <circle cx="296" cy="125" r="45" fill="#0F172A" stroke="#334155" stroke-width="1"/>',
        f'  <!-- Pie wedges simulated with SVG sectors -->',
        f'  <path d="M 296 125 L 296 80 A 45 45 0 0 1 341 125 Z" fill="#3B82F6"/>',
        f'  <path d="M 296 125 L 341 125 A 45 45 0 0 1 296 170 Z" fill="#10B981"/>',
        f'  <path d="M 296 125 L 296 170 A 45 45 0 0 1 251 125 Z" fill="#F59E0B"/>',
        f'  <path d="M 296 125 L 251 125 A 45 45 0 0 1 296 80 Z" fill="#8B5CF6"/>',
        f'  <text x="296" y="185" text-anchor="middle" fill="#94A3B8" font-size="7">Product Segments A, B, C, D</text>',
        f'  <!-- Panel 3: Line Trend (Customer Retention Rate %) -->',
        f'  <rect x="398" y="40" width="178" height="170" rx="5" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="408" y="56" fill="#C084FC" font-size="8.5" font-weight="700">Client Retention Trend (%)</text>',
        f'  <line x1="416" y1="180" x2="560" y2="180" stroke="#475569" stroke-width="1"/>',
        f'  <line x1="416" y1="70" x2="416" y2="180" stroke="#475569" stroke-width="1"/>',
        f'  <polyline points="426,160 460,140 495,115 530,85 550,75" fill="none" stroke="#A855F7" stroke-width="2.5"/>',
        f'  <circle cx="426" cy="160" r="3" fill="#A855F7"/>',
        f'  <circle cx="460" cy="140" r="3" fill="#A855F7"/>',
        f'  <circle cx="495" cy="115" r="3" fill="#A855F7"/>',
        f'  <circle cx="530" cy="85" r="3" fill="#A855F7"/>',
        f'  <circle cx="550" cy="75" r="3" fill="#C084FC"/>',
        f'  <text x="488" y="195" text-anchor="middle" fill="#94A3B8" font-size="7">Annual Growth Trajectory</text>',
        f'  <text x="24" y="226" fill="#64748B" font-size="7.5">Data Response Analytics | Inter-Departmental Performance Dashboard</text>',
        f'</svg>',
    ]
    return "\n".join(svg_parts)


# ---------------------------------------------------------------------------
# 6-Pillar Contract Formatter Helper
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
    term: int = 3,
) -> Dict[str, Any]:
    """Formats a deterministic question according to the strict 6-pillar contract."""
    correct_index = options.index(correct_answer)

    if hints is None:
        hints = [
            f"Identify whether this scenario relates to factors BEFORE (prep), DURING (delivery), or AFTER (feedback & Q&A) the presentation.",
            f"Evaluate the specific advantages and limitations of the visual aid (PowerPoint, OHP, Handouts, Flipcharts, Smartboards, Posters).",
            f"Remember the golden rule of handling feedback: respond in a calm, non-aggressive, courteous manner, addressing the question and not the person.",
        ]

    marking_schema = [
        {"criterion": "Identification of Presentation Phase / Visual Aid / Non-verbal Data Concept", "marks": 2},
        {"criterion": "Evaluation of Impact / Application to Business Scenario", "marks": 2},
        {"criterion": "Professional Recommendation / Data Interpretation", "marks": 1},
    ]

    return {
        "title": title,
        "prompt": prompt,
        "question_text": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "correct_index": correct_index,
        "explanation": explanation,
        "subskill_id": subskill_id,
        "misconception_tags": [misconception_tag],
        "misconception_tag": misconception_tag,
        "blooms_level": blooms_level,
        "cognitive_level": blooms_level,
        "diagram_spec": diagram_spec,
        "hints": hints,
        "term": term,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": f"elementary_{subskill_id}",
        "marking_schema": marking_schema,
    }

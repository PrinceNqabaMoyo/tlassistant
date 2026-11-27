"""Grade 12 Business Studies Term 2 Topic 10: Quality of performance.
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
# South African Business Scenarios Bank for Quality of Performance & TQM
# ---------------------------------------------------------------------------

ENTERPRISE_QUALITY_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kuhle Automated Automotive Assembly Ltd",
        "sector": "Automotive Manufacturing & Component Export",
        "city": "Gqeberha (Port Elizabeth), Eastern Cape",
        "executive": "Siphamandla Dlamini (Chief Operations Officer)",
        "dilemma": "Robotic welding tolerances slipped by 0.4mm, resulting in door alignment defects and customer return claims on export commercial bakkies.",
        "focus_tqm": "Monitoring and Evaluation of Quality Processes & Kaizen",
    },
    {
        "company": "Golden Sun Citrus Canners & Juices (Pty) Ltd",
        "sector": "Agro-Processing & Fast-Moving Consumer Goods",
        "city": "Tzaneen, Limpopo",
        "executive": "Marilize Pretorius (Quality Assurance Director)",
        "dilemma": "Inconsistent pasteurization temperatures in Canning Unit 3 caused microbial fermentation in 5,000 export juice cartons, requiring root-cause triage.",
        "focus_tqm": "Continuous Improvement to Processes and Systems & SABS Standards",
    },
    {
        "company": "Ingonyama Express Logistics & Freight Corp",
        "sector": "Cold-Chain Freight & E-Commerce Courier",
        "city": "Durban Harbour Precinct, KwaZulu-Natal",
        "executive": "Nkosinathi Cele (Managing Director)",
        "dilemma": "Late delivery grievances spiked by 28% following regional depot congestion, necessitating the implementation of the PDCA continuous improvement cycle.",
        "focus_tqm": "PDCA Cycle & Total Client/Customer Satisfaction",
    },
    {
        "company": "Protea Health Diagnostics & Pathology Laboratories",
        "sector": "Medical Diagnostic Testing & Clinical Services",
        "city": "Parktown, Johannesburg, Gauteng",
        "executive": "Dr. Farhana Patel (Head of Clinical Governance)",
        "dilemma": "Phlebotomists and data capturing clerks working in departmental silos led to specimen mislabeling and delayed critical blood test turnaround times.",
        "focus_tqm": "Continuous Skills Development & Quality Circles",
    },
    {
        "company": "Highveld Structural Steel & Heavy Fabrications Ltd",
        "sector": "Civil Engineering & Structural Metalworks",
        "city": "Vanderbijlpark, Gauteng",
        "executive": "Willem van der Merwe (Plant General Manager)",
        "dilemma": "A surge in high-value mining construction contracts overwhelmed factory floor capacity, threatening working capital reserves and delivery deadlines.",
        "focus_tqm": "Adequate Financing and Capacity & ISO 9001 Alignment",
    },
    {
        "company": "Naledi Retail Banking & FinTech Solutions Corp",
        "sector": "Commercial Banking & Mobile Payments",
        "city": "Cape Town Foreshore, Western Cape",
        "executive": "Busisiwe Maseko (Head of Customer Experience)",
        "dilemma": "Mobile app crashes during month-end payroll debit runs frustrated 120,000 retail banking clients, triggering severe social media reputational backlash.",
        "focus_tqm": "Total Client Satisfaction & Quality Circles",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_tqm_five_pillars_wheel_svg(
    active_pillar: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG hub-and-spoke diagram
    illustrating the 5 Core TQM Elements surrounding Customer Satisfaction.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"TQM-{seed % 10000:04d}"
    rot_offset = rng.randint(0, 15)

    elements = [
        {"id": "skills", "title": "1. Skills Development", "desc": "Continuous education, training, and skills audits"},
        {"id": "improvement", "title": "2. Continuous Improvement", "desc": "Kaizen enhancements to processes and systems"},
        {"id": "finance", "title": "3. Adequate Financing", "desc": "Capital capacity and budget for quality tools"},
        {"id": "monitoring", "title": "4. Monitoring & Evaluation", "desc": "Data analysis, audits, and performance checks"},
        {"id": "satisfaction", "title": "5. Client Satisfaction", "desc": "Meeting and exceeding customer expectations"},
    ]

    cx, cy = 300, 130
    radius = 82

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <!-- Header Banner -->',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">5 CORE TQM ELEMENTS ARCHITECTURE</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">SYSTEM: {seed_token}</text>',
        f'  <!-- Central Hub: Customer Satisfaction -->',
        f'  <circle cx="{cx}" cy="{cy}" r="38" fill="#1E3A8A" stroke="#60A5FA" stroke-width="2"/>',
        f'  <text x="{cx}" y="{cy - 8}" text-anchor="middle" fill="#FFFFFF" font-size="8" font-weight="700">TOTAL</text>',
        f'  <text x="{cx}" y="{cy + 4}" text-anchor="middle" fill="#38BDF8" font-size="9" font-weight="700">CUSTOMER</text>',
        f'  <text x="{cx}" y="{cy + 16}" text-anchor="middle" fill="#FFFFFF" font-size="8" font-weight="700">SATISFACTION</text>',
    ]

    for i, el in enumerate(elements):
        angle_deg = i * 72 - 90 + rot_offset
        rad = math.radians(angle_deg)
        ex = cx + radius * math.cos(rad)
        ey = cy + radius * math.sin(rad)

        is_act = (active_pillar and active_pillar.lower() in el["id"].lower())
        node_fill = "#2563EB" if is_act else "#1E293B"
        border_col = "#93C5FD" if is_act else "#475569"

        # Connector spoke
        svg_parts.append(
            f'  <line x1="{cx}" y1="{cy}" x2="{ex}" y2="{ey}" stroke="#334155" stroke-width="2" stroke-dasharray="2,2"/>'
        )

        # Spoke node box
        box_w = 98
        box_h = 32
        bx = ex - box_w / 2
        by = ey - box_h / 2

        # Clamp inside SVG
        bx = max(24, min(bx, 600 - box_w - 24))
        by = max(46, min(by, 230 - box_h))

        svg_parts.extend([
            f'  <!-- Node {i+1}: {el["title"]} -->',
            f'  <rect x="{bx}" y="{by}" width="{box_w}" height="{box_h}" rx="5" fill="{node_fill}" stroke="{border_col}" stroke-width="1.5"/>',
            f'  <text x="{bx + box_w/2}" y="{by + 13}" text-anchor="middle" fill="#F8FAFC" font-size="8" font-weight="700">{el["title"]}</text>',
            f'  <text x="{bx + box_w/2}" y="{by + 25}" text-anchor="middle" fill="#94A3B8" font-size="6.8">{el["id"].capitalize()}</text>',
        ])

    svg_parts.append(
        f'  <text x="24" y="232" fill="#64748B" font-size="8">CAPS Business Studies Gr12 Quality Architecture | ISO 9001 Integrated Standard</text>'
    )
    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_pdca_cycle_continuous_improvement_svg(
    active_step: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG cyclical diagram
    illustrating the 4-phase Deming PDCA Cycle (Plan -> Do -> Check/Analyse -> Act).
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"PDCA-{seed % 10000:04d}"
    shift = rng.randint(-3, 3)

    steps = [
        {"name": "PLAN", "color": "#3B82F6", "desc": "Identify problem, analyse cause, and design improvement plan"},
        {"name": "DO", "color": "#10B981", "desc": "Implement proposed change on a small scale or pilot trial"},
        {"name": "CHECK", "color": "#F59E0B", "desc": "Evaluate data and assess if trial achieved intended targets"},
        {"name": "ACT", "color": "#8B5CF6", "desc": "Institutionalize successful solution enterprise-wide; repeat"},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">THE PDCA CONTINUOUS IMPROVEMENT CYCLE (DEMING MODEL)</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">CYCLE: {seed_token}</text>',
    ]

    box_w = 125
    box_h = 135
    gap = 18
    start_x = 24 + shift

    for i, s in enumerate(steps):
        bx = start_x + i * (box_w + gap)
        by = 54
        is_sel = (active_step and s["name"].lower() in active_step.lower())

        fill_b = "#1E3A8A" if is_sel else "#1E293B"
        stroke_b = "#60A5FA" if is_sel else s["color"]

        svg_parts.extend([
            f'  <!-- Step {i+1}: {s["name"]} -->',
            f'  <rect x="{bx}" y="{by}" width="{box_w}" height="{box_h}" rx="6" fill="{fill_b}" stroke="{stroke_b}" stroke-width="1.5"/>',
            f'  <circle cx="{bx + 20}" cy="{by + 20}" r="12" fill="{s["color"]}"/>',
            f'  <text x="{bx + 20}" y="{by + 24}" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">{i+1}</text>',
            f'  <text x="{bx + 38}" y="{by + 24}" fill="#F8FAFC" font-size="10" font-weight="700">{s["name"]}</text>',
            f'  <rect x="{bx + 8}" y="{by + 40}" width="{box_w - 16}" height="2" fill="{s["color"]}"/>',
            f'  <foreignObject x="{bx + 8}" y="{by + 48}" width="{box_w - 16}" height="76">',
            f'    <p xmlns="http://www.w3.org/1999/xhtml" style="color:#CBD5E1; font-size:8px; line-height:1.3; margin:0;">{s["desc"]}</p>',
            f'  </foreignObject>',
        ])

        # Directional Flow Arrow
        if i < 3:
            ax = bx + box_w + 2
            ay = by + 65
            svg_parts.extend([
                f'  <!-- Arrow {i+1}->{i+2} -->',
                f'  <line x1="{ax}" y1="{ay}" x2="{ax + 12}" y2="{ay}" stroke="#64748B" stroke-width="2"/>',
                f'  <polygon points="{ax + 12},{ay - 3} {ax + 16},{ay} {ax + 12},{ay + 3}" fill="#64748B"/>',
            ])

    # Loop back arrow from Act to Plan
    svg_parts.extend([
        f'  <!-- Feedback loop Act -> Plan -->',
        f'  <path d="M 520 195 Q 300 230 75 195" fill="none" stroke="#8B5CF6" stroke-width="1.5" stroke-dasharray="3,3"/>',
        f'  <polygon points="75,195 82,192 80,198" fill="#8B5CF6"/>',
        f'  <text x="300" y="222" text-anchor="middle" fill="#C084FC" font-size="7.5">Continuous Iteration Loop (Kaizen)</text>',
    ])

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_cost_of_quality_pyramid_svg(
    active_tier: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG pyramid illustrating
    the 4 Tiers of the Cost of Quality (CoQ) framework:
    Prevention Costs, Appraisal Costs, Internal Failure Costs, External Failure Costs.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"COQ-{seed % 10000:04d}"
    jitter = rng.randint(0, 4)

    tiers = [
        {"name": "Prevention Costs (Lowest Total Cost)", "items": "Skills training, quality circles, supplier audits, equipment maintenance", "col": "#059669"},
        {"name": "Appraisal Costs", "items": "In-process quality assurance inspections, lab testing, calibration checks", "col": "#0D9488"},
        {"name": "Internal Failure Costs", "items": "Factory rework, scrap materials, machine downtime, discarded batches", "col": "#D97706"},
        {"name": "External Failure Costs (Highest Total Cost)", "items": "Customer returns, warranty liabilities, recalls, severe reputational brand damage", "col": "#DC2626"},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">COST OF QUALITY (CoQ) FRAMEWORK</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">AUDIT: {seed_token}</text>',
    ]

    row_y = 48
    row_h = 42
    for i, t in enumerate(tiers):
        is_sel = (active_tier and active_tier.lower() in t["name"].lower())
        bg_fill = "#1E3A8A" if is_sel else "#1E293B"
        border_col = "#60A5FA" if is_sel else "#334155"

        svg_parts.extend([
            f'  <!-- Tier {i+1}: {t["name"]} -->',
            f'  <rect x="24" y="{row_y}" width="552" height="{row_h - 4}" rx="4" fill="{bg_fill}" stroke="{border_col}" stroke-width="1.2"/>',
            f'  <rect x="24" y="{row_y}" width="6" height="{row_h - 4}" rx="2" fill="{t["col"]}"/>',
            f'  <text x="40" y="{row_y + 16}" fill="{t["col"]}" font-size="9" font-weight="700">{t["name"]}</text>',
            f'  <text x="40" y="{row_y + 29}" fill="#CBD5E1" font-size="8">{t["items"]}</text>',
        ])
        row_y += row_h

    svg_parts.append(
        f'  <text x="24" y="228" fill="#94A3B8" font-size="8">TQM Rule: Investing R1 in Prevention saves R10 in Appraisal and R100 in Failure Costs (1-10-100 Rule)</text>'
    )
    svg_parts.append('</svg>')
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
    term: int = 2,
) -> Dict[str, Any]:
    """Formats a deterministic question according to the strict 6-pillar contract."""
    correct_index = options.index(correct_answer)

    if hints is None:
        hints = [
            f"Review the distinction between Quality Control (inspecting final outputs) and Quality Assurance (process management).",
            f"Recall the 5 core TQM elements: Skills development, Customer satisfaction, Continuous improvement (Kaizen), Adequate financing, Monitoring & evaluation.",
            f"Evaluate how high-quality performance across the 8 business functions prevents internal and external failure costs.",
        ]

    marking_schema = [
        {"criterion": "Identification of Quality Concept / TQM Element / Business Function", "marks": 2},
        {"criterion": "Analysis of Operational Impact on Enterprise Performance", "marks": 2},
        {"criterion": "Evaluation of Quality Remediation / Cost of Quality Reduction", "marks": 1},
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

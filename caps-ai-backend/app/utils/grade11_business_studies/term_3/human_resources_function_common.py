"""Grade 11 Business Studies Term 3 Topic 14: Introduction to the human resources function.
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
# South African Business Scenarios Bank for Human Resources
# ---------------------------------------------------------------------------

ENTERPRISE_HR_BANK: List[Dict[str, Any]] = [
    {
        "company": "Soweto Precision Engineering (Pty) Ltd",
        "city": "Johannesburg, Gauteng",
        "hr_manager": "Nolwazi Sithole (Human Resources Director)",
        "vacancy": "Senior CNC Milling Technician",
        "sector": "Industrial Automotive Manufacturing",
        "recruitment_context": "Transitioning from manual lathes to robotic multi-axis CNC machinery, requiring scarce technical skills and merSETA trade certification.",
        "compliance_focus": "Employment Equity Act compliance and merSETA artisan training quotas.",
    },
    {
        "company": "Kalk Bay Seafoods & Cold Storage Ltd",
        "city": "Cape Town, Western Cape",
        "hr_manager": "Jacques de Villiers (Head of People & Culture)",
        "vacancy": "Commercial Cold-Chain Logistics Supervisor",
        "sector": "Export Fisheries & Cold Logistics",
        "recruitment_context": "Seasonal influx of deep-sea catch requiring rapid scaling of temperature-controlled warehousing shifts across 24-hour cycles.",
        "compliance_focus": "Basic Conditions of Employment Act regulation of maximum working hours and overtime pay.",
    },
    {
        "company": "Ekurhuleni Metal Fabricators Cooperative",
        "city": "Germiston, Gauteng",
        "hr_manager": "Themba Zwane (Labour Relations Specialist)",
        "vacancy": "Boilermaker & Welder Safety Foreman",
        "sector": "Heavy Structural Steel Fabrication",
        "recruitment_context": "Resolving workplace grievances and appointing experienced site safety supervisors following factory expansion.",
        "compliance_focus": "Labour Relations Act collective bargaining agreements and COIDA health standards.",
    },
    {
        "company": "Zululand Agro-Forestry Enterprises",
        "city": "Richards Bay, KwaZulu-Natal",
        "hr_manager": "Bongiwe Cele (Talent Acquisition Specialist)",
        "vacancy": "Silviculture Plantation Operations Manager",
        "sector": "Commercial Timber & Pulp Production",
        "recruitment_context": "Managing 400 contract foresters across rural plantations, requiring strong community stakeholder engagement and bilingual leadership.",
        "compliance_focus": "BCEA agricultural sectoral determinations and piecemeal timber harvesting remuneration.",
    },
    {
        "company": "Nelson Mandela Bay Retail Logistics Hub",
        "city": "Gqeberha, Eastern Cape",
        "hr_manager": "Anele Matshoba (Human Resources Business Partner)",
        "vacancy": "E-Commerce Dispatch & Inventory Controller",
        "sector": "Omnichannel Retail Warehousing",
        "recruitment_context": "Implementing automated barcoding and automated dispatch conveyor systems ahead of Black Friday peak volumes.",
        "compliance_focus": "Skills Development Act workplace skills planning and structured 6-month probationary appraisals.",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_recruitment_and_selection_funnel_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 6-Stage Recruitment and Selection Funnel."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_stage = rng.randint(0, 5)

    stages = [
        ("Stage 1", "Job Analysis", "Job description & specification", "#0284C7"),
        ("Stage 2", "Recruitment", "Internal & external advertising", "#EA580C"),
        ("Stage 3", "CV Screening", "Shortlist matching candidates", "#D97706"),
        ("Stage 4", "Selection", "Interview panels & skills testing", "#2563EB"),
        ("Stage 5", "Reference Checks", "Verify qualifications & history", "#0D9488"),
        ("Stage 6", "Placement & Offer", "Employment contract & induction", "#16A34A"),
    ]

    cards = []
    for i, (p_num, p_title, p_desc, col) in enumerate(stages):
        x = 20 + i * 93
        is_hl = (i == hl_stage)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 95)">
    <rect width="88" height="150" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="88" height="24" rx="6" fill="{col}"/>
    <text x="44" y="16" text-anchor="middle" fill="#FFFFFF" font-size="8.5" font-weight="700">{p_num}</text>
    <text x="44" y="44" text-anchor="middle" fill="{col}" font-size="8.5" font-weight="700">{p_title}</text>
    <foreignObject x="4" y="52" width="80" height="90">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:7.5px;color:#334155;line-height:1.25;text-align:center;padding-top:4px;">
        {p_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="36" rx="6" fill="#1E293B"/>
  <text x="240" y="38" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">HUMAN RESOURCES: RECRUITMENT &amp; SELECTION PIPELINE</text>
  <rect x="470" y="21" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="37" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Flow Line -->
  <line x1="50" y1="78" x2="550" y2="78" stroke="#0284C7" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- 6 Funnel Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="295" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="310" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Statutory Guardrail: All selection criteria must remain objective, job-related, and free from unfair discrimination (EEA).</text>
</svg>"""
    return svg


def build_job_analysis_split_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting Job Description vs Job Specification."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_side = rng.choice(["left", "right"])

    desc_border = "#0284C7" if hl_side == "left" else "#CBD5E1"
    desc_bg = "#EFF6FF" if hl_side == "left" else "#FFFFFF"
    desc_w = "2" if hl_side == "left" else "1"

    spec_border = "#EA580C" if hl_side == "right" else "#CBD5E1"
    spec_bg = "#FFF7ED" if hl_side == "right" else "#FFFFFF"
    spec_w = "2" if hl_side == "right" else "1"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">JOB ANALYSIS: JOB DESCRIPTION VS JOB SPECIFICATION</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Left Card: Job Description -->
  <g transform="translate(25, 65)">
    <rect width="265" height="215" rx="6" fill="{desc_bg}" stroke="{desc_border}" stroke-width="{desc_w}"/>
    <rect width="265" height="28" rx="6" fill="#0284C7"/>
    <text x="132" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">JOB DESCRIPTION (The Role)</text>
    
    <text x="15" y="48" fill="#0369A1" font-size="9" font-weight="700">Defines the duties, tasks &amp; responsibilities:</text>
    <text x="20" y="72" fill="#334155" font-size="8.5">• Job Title &amp; Departmental Placement</text>
    <text x="20" y="94" fill="#334155" font-size="8.5">• Detailed Core Duties &amp; Daily Operational Tasks</text>
    <text x="20" y="116" fill="#334155" font-size="8.5">• Working Conditions &amp; Physical Work Environment</text>
    <text x="20" y="138" fill="#334155" font-size="8.5">• Reporting Hierarchy (Supervisor &amp; Subordinates)</text>
    <text x="20" y="160" fill="#334155" font-size="8.5">• Tools, Machinery &amp; Equipment Utilised</text>
    <text x="20" y="182" fill="#334155" font-size="8.5">• Remuneration Grade &amp; Performance Metrics</text>
    <text x="132" y="204" text-anchor="middle" fill="#64748B" font-size="8" font-style="italic">Focus: What the job entails</text>
  </g>

  <!-- Right Card: Job Specification -->
  <g transform="translate(310, 65)">
    <rect width="265" height="215" rx="6" fill="{spec_bg}" stroke="{spec_border}" stroke-width="{spec_w}"/>
    <rect width="265" height="28" rx="6" fill="#EA580C"/>
    <text x="132" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">JOB SPECIFICATION (The Person)</text>
    
    <text x="15" y="48" fill="#C2410C" font-size="9" font-weight="700">Defines the qualifications &amp; human traits:</text>
    <text x="20" y="72" fill="#334155" font-size="8.5">• Formal Educational Qualifications &amp; Degrees</text>
    <text x="20" y="94" fill="#334155" font-size="8.5">• Minimum Years of Relevant Industry Experience</text>
    <text x="20" y="116" fill="#334155" font-size="8.5">• Specialized Technical Skills &amp; Certifications</text>
    <text x="20" y="138" fill="#334155" font-size="8.5">• Key Personality Attributes &amp; Communication Skills</text>
    <text x="20" y="160" fill="#334155" font-size="8.5">• Physical Fitness &amp; Dexterity Requirements</text>
    <text x="20" y="182" fill="#334155" font-size="8.5">• Professional Registrations &amp; Valid Drivers Licence</text>
    <text x="132" y="204" text-anchor="middle" fill="#64748B" font-size="8" font-style="italic">Focus: Who can perform the job</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="292" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="306" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Core Rule: Job Analysis is the parent procedure; it yields both Job Description (tasks) and Job Specification (qualifications).</text>
</svg>"""
    return svg


def build_salary_deductions_waterfall_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG showing Gross Remuneration to Net Take-Home Pay Waterfall."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_row = rng.randint(0, 3)

    rows = [
        ("1. Gross Salary", "Basic wage + allowances + overtime + travel subsidies", "#0284C7", "Starting Total", 60),
        ("2. Statutory Deductions", "PAYE (income tax) + UIF (1% employee) + SDL (employer)", "#DC2626", "Mandatory Law", 115),
        ("3. Non-Statutory Deductions", "Medical aid contribution + Pension/provident fund + Union dues", "#D97706", "Voluntary / Contract", 170),
        ("4. Net Take-Home Pay", "Actual disposable income deposited into employee bank account", "#16A34A", "Final Payout", 225),
    ]

    rungs = []
    for i, (title, desc, col, tag, y) in enumerate(rows):
        is_hl = (i == hl_row)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        rung = f"""  <g transform="translate(30, {y})">
    <rect width="540" height="46" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="180" height="46" rx="6" fill="{col}"/>
    <text x="90" y="28" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">{title}</text>
    <text x="195" y="27" fill="#334155" font-size="8.5">{desc}</text>
    <rect x="450" y="12" width="110" height="22" rx="4" fill="#F1F5F9" stroke="{col}" stroke-width="1"/>
    <text x="505" y="26" text-anchor="middle" fill="{col}" font-size="8" font-weight="700">{tag}</text>
  </g>"""
        rungs.append(rung)

    rungs_str = "\n".join(rungs)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">REMUNERATION BREAKDOWN: GROSS TO NET SALARY WATERFALL</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 4 Rungs -->
{rungs_str}

  <!-- Footer Legend -->
  <rect x="20" y="296" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="311" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Formula: Net Salary = Gross Salary - (Statutory Deductions + Non-Statutory Voluntary Deductions).</text>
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

"""Grade 12 Business Studies Term 3 Topic 14: The human resources function.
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
# South African Enterprise Scenarios Bank for Human Resources Function
# ---------------------------------------------------------------------------

ENTERPRISE_HR_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kagiso Platinum & Energy Group",
        "industry": "Mining & Industrial Energy",
        "city": "Rustenburg, North West",
        "hr_director": "Nomvula Khumalo (Human Capital Executive)",
        "job_title": "Senior Ventilation & Safety Compliance Engineer",
        "department": "Occupational Health & Mine Engineering",
        "internal_candidate": "Sipho Sithole (Assistant Ventilation Technologist)",
        "salary_range": "R850,000 - R980,000 per annum",
        "fringe_benefits": "Medical Aid subsidy (60%), Pension fund (10% employer contribution), Housing allowance, and Hazard allowance",
        "compliance_focus": "Mine Health & Safety Act and Employment Equity Act targets",
    },
    {
        "company": "Protea Retail & E-Commerce Superstores Ltd",
        "industry": "Fast-Moving Consumer Goods (FMCG) & Retail",
        "city": "Cape Town, Western Cape",
        "hr_director": "Devan Pillay (Chief Talent Officer)",
        "job_title": "Regional Cold-Chain Logistics Hub Manager",
        "department": "National Supply Chain & Freight Distribution",
        "internal_candidate": "Fatima Davids (Superstore Dispatch Supervisor)",
        "salary_range": "R620,000 - R740,000 per annum",
        "fringe_benefits": "Staff discount (15%), Provident fund, Performance incentive bonus, and Company car allowance",
        "compliance_focus": "BCEA regulations on maximum overtime hours and Sunday work premiums",
    },
    {
        "company": "Ubuntu Digital Financial Solutions Bank",
        "industry": "Fintech & Commercial Retail Banking",
        "city": "Sandton, Johannesburg, Gauteng",
        "hr_director": "Kagiso Maseko (Executive Head of People & Culture)",
        "job_title": "Enterprise Cloud Cybersecurity Architect",
        "department": "Information Security & Digital Infrastructure",
        "internal_candidate": "Thabo Cele (Lead Network Security Analyst)",
        "salary_range": "R1,100,000 - R1,350,000 per annum",
        "fringe_benefits": "Comprehensive medical aid (100% executive coverage), Group life insurance, Flexible hybrid remote allowance, and Employee wellness programme",
        "compliance_focus": "Skills Development Act (Workplace Skills Plan submitted to BANKSETA)",
    },
    {
        "company": "Inyathi Commercial Vehicle Assembly Ltd",
        "industry": "Automotive & Heavy Equipment Manufacturing",
        "city": "Gqeberha, Eastern Cape",
        "hr_director": "Johan van der Merwe (Senior HR Operations Manager)",
        "job_title": "Robotics Production Line Team Leader",
        "department": "Advanced Manufacturing Assembly Operations",
        "internal_candidate": "Lindiwe Dlamini (Senior Quality Inspection Artisan)",
        "salary_range": "R480,000 - R560,000 per annum",
        "fringe_benefits": "Industry bargaining council retirement fund, Medical insurance, Uniform and tool allowance, and Shift transport subsidy",
        "compliance_focus": "Labour Relations Act (LRA) collective bargaining agreement with NUMSA",
    },
    {
        "company": "Sakhisizwe Agro-Processing & Packaging Co-op",
        "industry": "Agricultural Export & Citrus Processing",
        "city": "Mbombela, Mpumalanga",
        "hr_director": "Zanele Buthelezi (Workforce Planning Director)",
        "job_title": "Quality Assurance Food Safety Technologist",
        "department": "Laboratory Testing & ISO 22000 Compliance",
        "internal_candidate": "Moses Phiri (Assistant Microbiological Technician)",
        "salary_range": "R390,000 - R460,000 per annum",
        "fringe_benefits": "Provident fund contribution, Seasonal production bonus, Funeral scheme cover, and Subsidised on-site canteen meals",
        "compliance_focus": "Basic Conditions of Employment Act (BCEA) seasonal employment contracts and COIDA workplace hazard cover",
    },
    {
        "company": "AfriHealth Pharmaceuticals & Biologics",
        "industry": "Pharmaceuticals & Biotechnology",
        "city": "Midrand, Gauteng",
        "hr_director": "Dr. Rashida Patel (Vice President: Human Capital)",
        "job_title": "Clinical Trials Regulatory Affairs Specialist",
        "department": "Medical Compliance & Drug Registration",
        "internal_candidate": "Bongani Ndlovu (Compliance Documentation Coordinator)",
        "salary_range": "R750,000 - R880,000 per annum",
        "fringe_benefits": "Top-tier medical aid with gap cover, Defined contribution pension, Continuous professional development (CPD) study bursaries, and Wellness days",
        "compliance_focus": "Employment Equity Act (EEA) affirmative action numerical goals in specialized scientific staff",
    },
    {
        "company": "Zululand Hospitality & Eco-Tourism Lodges",
        "industry": "Tourism, Eco-Lodging & Hospitality",
        "city": "Hluhluwe, KwaZulu-Natal",
        "hr_director": "Siphamandla Ngcobo (Operations & People Manager)",
        "job_title": "Executive Head Chef & Kitchen Operations Manager",
        "department": "Culinary Arts & Food Beverage Management",
        "internal_candidate": "Dudu Mthembu (Sous Chef)",
        "salary_range": "R360,000 - R440,000 per annum",
        "fringe_benefits": "On-reserve staff housing accommodation, Full meal provision, Gratuity sharing pool, and Uniform laundry service",
        "compliance_focus": "BCEA public holiday remuneration and Hospitality Sectoral Determination",
    },
    {
        "company": "Mapungubwe Telecommunications Infrastructure",
        "industry": "Fiber Optics & Cellular Tower Systems",
        "city": "Polokwane, Limpopo",
        "hr_director": "Tshifhiwa Mudau (Head of Human Resources)",
        "job_title": "High-Voltage Telecommunications Tower Rigger",
        "department": "Field Network Engineering & Maintenance",
        "internal_candidate": "Kabelo Ramaphosa (Junior Fiber Technician)",
        "salary_range": "R320,000 - R380,000 per annum",
        "fringe_benefits": "COIDA high-risk occupational cover, Risk allowance, Pension fund, and Cellphone data stipend",
        "compliance_focus": "Compensation for Occupational Injuries and Diseases Act (COIDA) risk assessments",
    },
    {
        "company": "Durban Marine Cargo Handling Corporation",
        "industry": "Harbour Freight & Port Logistics",
        "city": "Durban Harbour, KwaZulu-Natal",
        "hr_director": "Naven Chetty (Head of Employee Relations)",
        "job_title": "Automated Gantry Crane Operations Specialist",
        "department": "Container Terminal Operations",
        "internal_candidate": "Siyabonga Zulu (Reach-Stacker Driver)",
        "salary_range": "R420,000 - R510,000 per annum",
        "fringe_benefits": "Transnet Bargaining Council Pension, Harbour medical fund, Night-shift allowance, and Productivity incentive bonuses",
        "compliance_focus": "LRA dispute resolution procedures and CCMA conciliation codes of good practice",
    },
    {
        "company": "Karoo Renewable Wind Energy Consortium",
        "industry": "Green Energy & Wind Turbine Power Generation",
        "city": "Sutherland, Northern Cape",
        "hr_director": "Annelize Botha (People & Transformation Director)",
        "job_title": "Mechatronics Wind Turbine Field Specialist",
        "department": "Renewable Power Grid Maintenance",
        "internal_candidate": "Willem Cloete (Apprentice Electrical Technician)",
        "salary_range": "R520,000 - R640,000 per annum",
        "fringe_benefits": "Remote living allowance, Company 4x4 vehicle, Comprehensive pension, and Skills development study bursary via EWSETA",
        "compliance_focus": "Skills Development Act (SDA) mandatory grant allocations and apprenticeship learnerships",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders (Policy: VECTOR_2D_OR_GRAPH)
# ---------------------------------------------------------------------------

def build_hr_recruitment_selection_pipeline_svg(seed: int, active_stage_idx: int = -1) -> Dict[str, Any]:
    """Build a 7-stage horizontal recruitment and selection workflow pipeline SVG."""
    rng = random.Random(seed)
    seed_token = f"HR-PIPE-{seed % 10000:04d}"
    jitter_y = (seed % 5) - 2

    stages = [
        {"num": "1", "name": "Job Analysis", "sub": "Desc & Spec", "col": "#1e3a8a"},
        {"num": "2", "name": "Recruitment", "sub": "Internal/External", "col": "#0369a1"},
        {"num": "3", "name": "Screening", "sub": "CVs & Shortlist", "col": "#0d9488"},
        {"num": "4", "name": "Interviews", "sub": "Panel Assessment", "col": "#059669"},
        {"num": "5", "name": "Vetting", "sub": "Refs & Checks", "col": "#d97706"},
        {"num": "6", "name": "Offer & Contract", "sub": "BCEA Compliant", "col": "#ea580c"},
        {"num": "7", "name": "Induction", "sub": "Placement & Learn", "col": "#7c3aed"},
    ]

    svg_parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 250" width="100%" height="100%" style="background:#f8fafc; border:1px solid #cbd5e1; border-radius:8px; font-family:Segoe UI, Arial, sans-serif;">',
        '  <defs>',
        '    <linearGradient id="headerGrad" x1="0" y1="0" x2="1" y2="0">',
        '      <stop offset="0%" stop-color="#0f172a"/>',
        '      <stop offset="100%" stop-color="#1e293b"/>',
        '    </linearGradient>',
        '    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="115%">',
        '      <feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000000" flood-opacity="0.08"/>',
        '    </filter>',
        '  </defs>',
        '  <!-- Header Banner -->',
        '  <rect x="0" y="0" width="940" height="42" fill="url(#headerGrad)"/>',
        '  <text x="24" y="27" font-size="14" font-weight="700" fill="#f8fafc">SA ENTERPRISE HUMAN RESOURCES RECRUITMENT &amp; SELECTION PIPELINE</text>',
        f'  <text x="916" y="27" font-size="11" font-weight="600" fill="#94a3b8" text-anchor="end">TOKEN: {seed_token}</text>',
        '  <!-- Flow Pipeline Track -->',
        f'  <line x1="60" y1="{125 + jitter_y}" x2="880" y2="{125 + jitter_y}" stroke="#cbd5e1" stroke-width="6" stroke-linecap="round"/>',
    ]

    card_width = 110
    card_height = 115
    spacing = 118
    start_x = 42

    for i, stg in enumerate(stages):
        x = start_x + (i * spacing)
        y = 70 + jitter_y
        is_active = (i == active_stage_idx)
        card_fill = "#ffffff"
        stroke_color = stg["col"]
        stroke_width = 3 if is_active else 1.5
        badge_bg = stg["col"]

        svg_parts.extend([
            f'  <!-- Stage {stg["num"]} Card -->',
            f'  <rect x="{x}" y="{y}" width="{card_width}" height="{card_height}" rx="6" fill="{card_fill}" stroke="{stroke_color}" stroke-width="{stroke_width}" filter="url(#cardShadow)"/>',
            f'  <circle cx="{x + card_width/2}" cy="{y + 24}" r="14" fill="{badge_bg}"/>',
            f'  <text x="{x + card_width/2}" y="{y + 29}" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">{stg["num"]}</text>',
            f'  <text x="{x + card_width/2}" y="{y + 58}" font-size="11" font-weight="700" fill="#0f172a" text-anchor="middle">{stg["name"]}</text>',
            f'  <rect x="{x + 10}" y="{y + 68}" width="{card_width - 20}" height="1" fill="#e2e8f0"/>',
            f'  <text x="{x + card_width/2}" y="{y + 88}" font-size="9.5" font-weight="600" fill="#475569" text-anchor="middle">{stg["sub"]}</text>',
        ])

        if i < len(stages) - 1:
            cx = x + card_width + 4
            cy = y + card_height / 2
            svg_parts.append(f'  <polygon points="{cx},{cy-5} {cx+6},{cy} {cx},{cy+5}" fill="#64748b"/>')

    svg_parts.extend([
        '  <!-- Footer Legend -->',
        f'  <text x="24" y="{215 + jitter_y}" font-size="10.5" font-weight="600" fill="#334155">Procedural Sequencing: Accurate job analysis ensures targeted recruitment; valid selection ensures merit-based appointment.</text>',
        f'  <text x="24" y="{233 + jitter_y}" font-size="10" fill="#64748b">Compliant with: Basic Conditions of Employment Act (No. 75 of 1997) &amp; Labour Relations Act (No. 66 of 1995)</text>',
        '</svg>',
    ])

    return {
        "kind": "inline_svg",
        "svg": "\n".join(svg_parts),
        "diagram_role": "context",
    }


def build_job_description_vs_specification_matrix_svg(seed: int, highlight_col: str = "both") -> Dict[str, Any]:
    """Build a two-column comparative matrix SVG contrasting Job Description vs Job Specification."""
    rng = random.Random(seed)
    seed_token = f"HR-JDJS-{seed % 10000:04d}"
    accent_shift = (seed % 8) - 4

    jd_highlight = highlight_col in ("both", "description", "jd")
    js_highlight = highlight_col in ("both", "specification", "js")

    jd_stroke = "#0284c7" if jd_highlight else "#94a3b8"
    js_stroke = "#059669" if js_highlight else "#94a3b8"

    svg_parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 920 310" width="100%" height="100%" style="background:#ffffff; border:1px solid #cbd5e1; border-radius:8px; font-family:Segoe UI, Arial, sans-serif;">',
        '  <defs>',
        '    <filter id="matrixShadow" x="-2%" y="-2%" width="104%" height="108%">',
        '      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-color="#000000" flood-opacity="0.06"/>',
        '    </filter>',
        '  </defs>',
        '  <!-- Top Banner -->',
        '  <rect x="0" y="0" width="920" height="42" fill="#0f172a"/>',
        '  <text x="24" y="27" font-size="14" font-weight="700" fill="#ffffff">JOB ANALYSIS TAXONOMY: JOB DESCRIPTION VS JOB SPECIFICATION</text>',
        f'  <text x="896" y="27" font-size="11" font-weight="600" fill="#94a3b8" text-anchor="end">REF: {seed_token}</text>',
        '  <!-- Column 1: Job Description -->',
        f'  <rect x="30" y="60" width="415" height="215" rx="6" fill="#f0f9ff" stroke="{jd_stroke}" stroke-width="2" filter="url(#matrixShadow)"/>',
        '  <rect x="30" y="60" width="415" height="38" rx="6" fill="#0284c7"/>',
        '  <text x="45" y="84" font-size="13" font-weight="700" fill="#ffffff">JOB DESCRIPTION  (THE JOB / WORK REQUIREMENTS)</text>',
        '  <text x="50" y="122" font-size="12" font-weight="700" fill="#0369a1">• Key Focus:</text>',
        '  <text x="135" y="122" font-size="11.5" fill="#334155">Describes the tasks, responsibilities, and duties of the position</text>',
        '  <text x="50" y="146" font-size="12" font-weight="700" fill="#0369a1">• Essential Elements:</text>',
        '  <text x="50" y="170" font-size="11.5" fill="#1e293b">  - Job Title, Department, and Direct Reporting Line</text>',
        '  <text x="50" y="192" font-size="11.5" fill="#1e293b">  - Key Performance Areas (KPAs) and Core Daily Tasks</text>',
        '  <text x="50" y="214" font-size="11.5" fill="#1e293b">  - Working Conditions, Location, and Work Schedule</text>',
        '  <text x="50" y="236" font-size="11.5" fill="#1e293b">  - Performance Standards and Operational Responsibilities</text>',
        f'  <rect x="45" y="252" width="{380 + accent_shift}" height="14" rx="3" fill="#e0f2fe"/>',
        '  <text x="50" y="263" font-size="10" font-weight="600" fill="#0369a1">Defines: WHAT the employee must do in the organization</text>',
        '  <!-- Column 2: Job Specification -->',
        f'  <rect x="475" y="60" width="415" height="215" rx="6" fill="#f0fdf4" stroke="{js_stroke}" stroke-width="2" filter="url(#matrixShadow)"/>',
        '  <rect x="475" y="60" width="415" height="38" rx="6" fill="#059669"/>',
        '  <text x="490" y="84" font-size="13" font-weight="700" fill="#ffffff">JOB SPECIFICATION  (THE PERSON / HUMAN CAPABILITY)</text>',
        '  <text x="495" y="122" font-size="12" font-weight="700" fill="#047857">• Key Focus:</text>',
        '  <text x="580" y="122" font-size="11.5" fill="#334155">Outlines minimum human qualifications, skills, and qualities</text>',
        '  <text x="495" y="146" font-size="12" font-weight="700" fill="#047857">• Essential Elements:</text>',
        '  <text x="495" y="170" font-size="11.5" fill="#1e293b">  - Formal Qualifications (Degrees, Diplomas, Trade Certificates)</text>',
        '  <text x="495" y="192" font-size="11.5" fill="#1e293b">  - Relevant Industry Work Experience (Years, Roles)</text>',
        '  <text x="495" y="214" font-size="11.5" fill="#1e293b">  - Technical Competencies, Professional Licenses, and IT Skills</text>',
        '  <text x="495" y="236" font-size="11.5" fill="#1e293b">  - Personal Traits: Emotional Intelligence, Leadership, Integrity</text>',
        f'  <rect x="490" y="252" width="{380 - accent_shift}" height="14" rx="3" fill="#dcfce7"/>',
        '  <text x="495" y="263" font-size="10" font-weight="600" fill="#047857">Defines: WHO the ideal employee should be (minimum bar)</text>',
        '  <!-- Bottom Tag -->',
        '  <text x="460" y="295" font-size="10.5" font-weight="600" fill="#475569" text-anchor="middle">Together, Job Description + Job Specification form the comprehensive Job Analysis used for advertising and vetting.</text>',
        '</svg>',
    ]

    return {
        "kind": "inline_svg",
        "svg": "\n".join(svg_parts),
        "diagram_role": "context",
    }


def build_sa_labour_legislation_compliance_shield_svg(seed: int, focus_law: str = "ALL") -> Dict[str, Any]:
    """Build a 5-pillar vector SVG illustrating the impact of SA Labour Legislation on HR."""
    rng = random.Random(seed)
    seed_token = f"HR-LEGIS-{seed % 10000:04d}"
    jitter_w = (seed % 6) - 3

    pillars = [
        {
            "code": "BCEA",
            "name": "Basic Conditions (75/1997)",
            "color": "#1e40af",
            "bg": "#eff6ff",
            "items": ["45 hrs/wk max", "Overtime 1.5x / 2.0x", "21 consecutive days leave", "Written contracts"],
        },
        {
            "code": "LRA",
            "name": "Labour Relations (66/1995)",
            "color": "#b45309",
            "bg": "#fefce8",
            "items": ["Collective bargaining", "Unfair dismissal remedies", "CCMA conciliation/arbitr.", "Right to legal strike"],
        },
        {
            "code": "EEA",
            "name": "Employment Equity (55/1998)",
            "color": "#047857",
            "bg": "#ecfdf5",
            "items": ["Eliminate unfair bias", "Affirmative action plans", "Designated groups focus", "Equal pay for equal work"],
        },
        {
            "code": "SDA",
            "name": "Skills Development (97/1998)",
            "color": "#6d28d9",
            "bg": "#f5f3ff",
            "items": ["1% Skills Levy (SDL)", "SETA workplace plans (WSP)", "Learnerships / apprentices", "Address national skills gap"],
        },
        {
            "code": "COIDA",
            "name": "Compensation Act (130/1993)",
            "color": "#be123c",
            "bg": "#fff1f2",
            "items": ["Workplace injury fund", "Occupational disease cover", "Employer annual assessment", "No direct employee claims"],
        },
    ]

    svg_parts = [
        '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 940 300" width="100%" height="100%" style="background:#ffffff; border:1px solid #cbd5e1; border-radius:8px; font-family:Segoe UI, Arial, sans-serif;">',
        '  <defs>',
        '    <filter id="pillarShadow" x="-3%" y="-2%" width="106%" height="106%">',
        '      <feDropShadow dx="0" dy="2" stdDeviation="2" flood-color="#000000" flood-opacity="0.06"/>',
        '    </filter>',
        '  </defs>',
        '  <!-- Top Header -->',
        '  <rect x="0" y="0" width="940" height="42" fill="#0f172a"/>',
        '  <text x="24" y="27" font-size="14" font-weight="700" fill="#ffffff">SOUTH AFRICAN LABOUR LEGISLATION HR COMPLIANCE FRAMEWORK</text>',
        f'  <text x="916" y="27" font-size="11" font-weight="600" fill="#94a3b8" text-anchor="end">GOV-REF: {seed_token}</text>',
    ]

    col_w = 168
    spacing = 175
    start_x = 28

    for i, p in enumerate(pillars):
        x = start_x + (i * spacing)
        y = 58
        h = 205
        is_focus = (focus_law == "ALL" or focus_law.upper() == p["code"])
        border_w = 2.5 if is_focus else 1.2
        border_col = p["color"] if is_focus else "#cbd5e1"

        svg_parts.extend([
            f'  <!-- Pillar {p["code"]} -->',
            f'  <rect x="{x}" y="{y}" width="{col_w}" height="{h}" rx="6" fill="{p["bg"]}" stroke="{border_col}" stroke-width="{border_w}" filter="url(#pillarShadow)"/>',
            f'  <rect x="{x}" y="{y}" width="{col_w}" height="32" rx="6" fill="{p["color"]}"/>',
            f'  <text x="{x + col_w/2}" y="{y + 21}" font-size="13" font-weight="700" fill="#ffffff" text-anchor="middle">{p["code"]}</text>',
            f'  <text x="{x + col_w/2}" y="{y + 48}" font-size="9.5" font-weight="700" fill="#0f172a" text-anchor="middle">{p["name"]}</text>',
            f'  <line x1="{x + 12}" y1="{y + 56}" x2="{x + col_w - 12}" y2="{y + 56}" stroke="{p["color"]}" stroke-opacity="0.3" stroke-width="1"/>',
        ])

        for line_idx, itm in enumerate(p["items"]):
            item_y = y + 78 + (line_idx * 28)
            svg_parts.append(
                f'  <circle cx="{x + 18}" cy="{item_y - 4}" r="3" fill="{p["color"]}"/>'
                f'  <text x="{x + 28}" y="{item_y}" font-size="9.5" font-weight="500" fill="#1e293b">{itm}</text>'
            )

    svg_parts.extend([
        f'  <!-- Footer Note -->',
        f'  <text x="28" y="285" font-size="10.5" font-weight="600" fill="#334155">Non-compliance exposes the enterprise to CCMA arbitrations, Department of Employment and Labour fines, and Labour Court penalties.</text>',
        f'  <text x="912" y="285" font-size="9.5" fill="#64748b" text-anchor="end">Republic of South Africa Statutory Standards</text>',
        '</svg>',
    ])

    return {
        "kind": "inline_svg",
        "svg": "\n".join(svg_parts),
        "diagram_role": "context",
    }


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    prompt: str,
    answer: str,
    options: List[str],
    explanation: str,
    marking_guide: List[str],
    hints: List[str],
    misconceptions: List[str],
    diagram_spec: Optional[Dict[str, Any]] = None,
    term: int = 3,
    difficulty: str = "medium",
) -> Dict[str, Any]:
    """Emit a compliant 6-pillar South African CAPS Business Studies question."""
    if len(hints) < 3:
        raise ValueError(f"Contract violation: hints requires >= 3 tiers, got {len(hints)}")
    if len(options) < 4:
        raise ValueError(f"Contract violation: options requires >= 4 choices, got {len(options)}")
    if not marking_guide:
        raise ValueError("Contract violation: marking_guide cannot be empty")

    return {
        "prompt": prompt,
        "answer": answer,
        "options": options,
        "explanation": explanation,
        "diagram_spec": diagram_spec,
        "marking_schema": {
            "guide": marking_guide,
            "max_marks": 2,
        },
        "hints": hints,
        "misconception_tags": misconceptions,
        "term": term,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 2,
        "difficulty": difficulty,
    }

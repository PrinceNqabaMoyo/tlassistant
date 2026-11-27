"""Grade 10 Business Studies - Term 2 - Topic 12: The concept of quality.
Common utilities, SVG diagram builders, and question construction factories.

Strictly adhering to:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH diagram engine policy
- 100% Deterministic Python execution (random.Random(seed))
- Zero LLM runtime calls
- Zero diagram description leaks in question prompts
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

TERM = 2
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "The concept of quality"

# ---------------------------------------------------------------------------
# South African Enterprise Quality Bank
# ---------------------------------------------------------------------------
SA_QUALITY_ENTERPRISES = [
    {
        "name": "Khanyisa Medical Implements (Pty) Ltd",
        "manager": "Dr. Ayanda Khumalo",
        "city": "Centurion, Gauteng",
        "product": "surgical instruments and orthopedic implants",
        "standard": "SABS & ISO 13485 medical device certification",
    },
    {
        "name": "Outeniqua Dairy Products CC",
        "manager": "Francois Marais",
        "city": "George, Western Cape",
        "product": "pasteurised artisanal yoghurts and aged cheddar cheeses",
        "standard": "HACCP food safety & SABS Grade A dairy accreditation",
    },
    {
        "name": "Inkwazi Automotive Assemblies Ltd",
        "manager": "Noluthando Sithole",
        "city": "Gqeberha, Eastern Cape",
        "product": "commercial vehicle wiring harnesses and brake assemblies",
        "standard": "IATF 16949 international automotive quality standard",
    },
    {
        "name": "Highveld Steel Castings (Pty) Ltd",
        "manager": "Kagiso Tau",
        "city": "Middelburg, Mpumalanga",
        "product": "reinforcing rebar and industrial mining structural beams",
        "standard": "SABS 920 civil structural steel certification",
    },
    {
        "name": "Karoo Wool & Mohair Spinners Ltd",
        "manager": "Bessie Louw",
        "city": "Graaff-Reinet, Eastern Cape",
        "product": "premium exported combed merino yarns",
        "standard": "Responsible Wool Standard (RWS) & Woolmark Gold Tier",
    },
]


def pick_quality_enterprise(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_QUALITY_ENTERPRISES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_deming_pdca_cycle_svg(seed: int, active_quadrant: str = "PLAN") -> Dict[str, Any]:
    """Builds a publication-grade Deming PDCA (Plan-Do-Check-Act) quality cycle diagram."""
    rng = random.Random(seed)
    aq = active_quadrant.upper().strip()

    is_plan = "PLAN" in aq
    is_do = "DO" in aq
    is_check = "CHECK" in aq or "STUDY" in aq
    is_act = "ACT" in aq or "ADAPT" in aq

    title = f"Deming PDCA Continuous Quality Cycle (Seed {seed % 1000:03d})"

    c_plan = "#2563EB" if is_plan else "#475569"
    bg_plan = "#EFF6FF" if is_plan else "#F8FAFC"
    c_do = "#059669" if is_do else "#475569"
    bg_do = "#ECFDF5" if is_do else "#F8FAFC"
    c_check = "#D97706" if is_check else "#475569"
    bg_check = "#FFFBEB" if is_check else "#F8FAFC"
    c_act = "#DC2626" if is_act else "#475569"
    bg_act = "#FEF2F2" if is_act else "#F8FAFC"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 290" width="600" height="290">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Quadrant 1: PLAN (Top Left) -->
        <rect x="50" y="44" width="235" height="95" rx="6" fill="{bg_plan}" stroke="{c_plan}" stroke-width="{"2" if is_plan else "1"}"/>
        <text x="65" y="68" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{c_plan}">1. PLAN (Define Standards)</text>
        <text x="65" y="86" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Set clear quality benchmarks &amp; targets</text>
        <text x="65" y="101" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Identify customer requirements &amp; specs</text>
        <text x="65" y="116" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Design defect-prevention protocols</text>

        <!-- Quadrant 2: DO (Top Right) -->
        <rect x="315" y="44" width="235" height="95" rx="6" fill="{bg_do}" stroke="{c_do}" stroke-width="{"2" if is_do else "1"}"/>
        <text x="330" y="68" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{c_do}">2. DO (Execute &amp; Implement)</text>
        <text x="330" y="86" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Implement quality assurance in production</text>
        <text x="330" y="101" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Empower staff with required tools</text>
        <text x="330" y="116" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Execute small-scale pilot trials</text>

        <!-- Quadrant 4: ACT (Bottom Left) -->
        <rect x="50" y="152" width="235" height="95" rx="6" fill="{bg_act}" stroke="{c_act}" stroke-width="{"2" if is_act else "1"}"/>
        <text x="65" y="176" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{c_act}">4. ACT (Standardize &amp; Embed)</text>
        <text x="65" y="194" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Standardize validated successful methods</text>
        <text x="65" y="209" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Institutionalize best practice across units</text>
        <text x="65" y="224" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Prepare for next cycle iteration</text>

        <!-- Quadrant 3: CHECK (Bottom Right) -->
        <rect x="315" y="152" width="235" height="95" rx="6" fill="{bg_check}" stroke="{c_check}" stroke-width="{"2" if is_check else "1"}"/>
        <text x="330" y="176" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="{c_check}">3. CHECK (Audit &amp; Measure)</text>
        <text x="330" y="194" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Inspect sample units against SABS standards</text>
        <text x="330" y="209" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Measure defect rates and scrap percentages</text>
        <text x="330" y="224" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">• Compare actual metrics with targets</text>

        <!-- Central Wheel Icon -->
        <circle cx="300" cy="145" r="18" fill="#1E293B" stroke="#FFFFFF" stroke-width="2"/>
        <text x="300" y="149" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">TQM</text>

        <!-- Directional Flow Arrows -->
        <polygon points="288,91 312,91 306,86 312,91 306,96" fill="#64748B" stroke="#64748B" stroke-width="1.5"/>
        <polygon points="432,142 432,150 427,145 432,150 437,145" fill="#64748B" stroke="#64748B" stroke-width="1.5"/>
        <polygon points="312,199 288,199 294,194 288,199 294,204" fill="#64748B" stroke="#64748B" stroke-width="1.5"/>
        <polygon points="167,150 167,142 162,147 167,142 172,147" fill="#64748B" stroke="#64748B" stroke-width="1.5"/>

        <!-- Footer -->
        <text x="300" y="272" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#64748B" text-anchor="middle">Kaizen Philosophy: Total Quality Management through endless iterative improvement</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 290,
        "seed_entropy": f"pdca_{seed}_{active_quadrant}",
        "caption": title,
    }


def build_qc_vs_qa_continuum_svg(seed: int, focus: str = "COMPARISON") -> Dict[str, Any]:
    """Builds a vector comparison diagram contrasting Quality Control (QC) vs Quality Assurance (QA)."""
    rng = random.Random(seed)

    title = f"Quality Control (QC) vs Quality Assurance (QA) (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Left Box: Quality Control -->
        <rect x="30" y="44" width="255" height="190" rx="6" fill="#FEF2F2" stroke="#DC2626" stroke-width="1.5"/>
        <rect x="30" y="44" width="255" height="28" rx="6" fill="#DC2626"/>
        <text x="157" y="63" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">QUALITY CONTROL (QC)</text>

        <text x="45" y="92" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Focus:</text>
        <text x="95" y="92" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Final product inspection</text>
        <text x="45" y="112" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Timing:</text>
        <text x="95" y="112" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">AFTER production is complete</text>
        <text x="45" y="132" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Nature:</text>
        <text x="95" y="132" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Reactive / Defect detection</text>
        <text x="45" y="152" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Action:</text>
        <text x="95" y="152" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Scrap or rework defective items</text>
        <text x="45" y="172" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Responsibility:</text>
        <text x="140" y="172" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Dedicated inspection officers</text>
        <text x="45" y="192" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#991B1B">• Outcome:</text>
        <text x="105" y="192" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Catches defects before dispatch</text>

        <!-- Right Box: Quality Assurance -->
        <rect x="315" y="44" width="255" height="190" rx="6" fill="#ECFDF5" stroke="#059669" stroke-width="1.5"/>
        <rect x="315" y="44" width="255" height="28" rx="6" fill="#059669"/>
        <text x="442" y="63" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">QUALITY ASSURANCE (QA)</text>

        <text x="330" y="92" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Focus:</text>
        <text x="380" y="92" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Complete production process</text>
        <text x="330" y="112" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Timing:</text>
        <text x="380" y="112" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">DURING every operational stage</text>
        <text x="330" y="132" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Nature:</text>
        <text x="380" y="132" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Proactive / Defect prevention</text>
        <text x="330" y="152" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Action:</text>
        <text x="380" y="152" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Get it right the first time</text>
        <text x="330" y="172" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Responsibility:</text>
        <text x="425" y="172" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Every employee &amp; manager</text>
        <text x="330" y="192" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#065F46">• Outcome:</text>
        <text x="390" y="192" font-family="Arial, sans-serif" font-size="9" fill="#1E293B">Prevents mistakes before occurring</text>

        <!-- Footer -->
        <text x="300" y="254" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#64748B" text-anchor="middle">South African CAPS Business Studies Standard: QC tests outputs; QA builds quality into inputs and procedures</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"qc_qa_{seed}_{focus}",
        "caption": title,
    }


def build_quality_indicators_matrix_svg(seed: int, highlight_function: str = "PRODUCTION") -> Dict[str, Any]:
    """Builds a matrix depicting quality indicators across the eight fundamental business functions."""
    rng = random.Random(seed)
    hf = highlight_function.upper().strip()

    is_hr = "HR" in hf or "HUMAN" in hf
    is_adm = "ADMIN" in hf
    is_fin = "FIN" in hf
    is_gm = "GENERAL" in hf or "MANAGEMENT" in hf
    is_prod = "PROD" in hf
    is_mkt = "MARKET" in hf
    is_pr = "PR" in hf or "PUBLIC" in hf
    is_pur = "PURCHAS" in hf or "PROCURE" in hf

    title = f"Quality Indicators: 8 Business Functions (Seed {seed % 1000:03d})"

    funcs = [
        {"name": "Human Resources", "indicator": "Fair recruitment, market salaries, low turnover & incentives", "active": is_hr},
        {"name": "Administration", "indicator": "Accurate records, secure data, documented SOPs, fast retrieval", "active": is_adm},
        {"name": "Financial Function", "indicator": "Lowest cost capital, realistic cash budgets, SARS compliance", "active": is_fin},
        {"name": "General Management", "indicator": "Clear strategic vision, ethical leadership, effective resource deployment", "active": is_gm},
        {"name": "Production Function", "indicator": "Optimal machine use, SABS standards, low scrap, mass/batch control", "active": is_prod},
        {"name": "Marketing Function", "indicator": "Product differentiation, market share, customer feedback loop", "active": is_mkt},
        {"name": "Public Relations", "indicator": "Prompt crisis defense, positive media, corporate CSI alignment", "active": is_pr},
        {"name": "Purchasing Function", "indicator": "Bulk supplier discounts, reliable vendors, strict inventory stock control", "active": is_pur},
    ]

    rows_svg = []
    y_start = 48
    row_h = 25

    for i, f in enumerate(funcs):
        y = y_start + i * row_h
        bg = "#EFF6FF" if f["active"] else ("#F8FAFC" if i % 2 == 0 else "#FFFFFF")
        stroke = "#2563EB" if f["active"] else "#E2E8F0"
        txt_col = "#1D4ED8" if f["active"] else "#0F172A"
        fw = "bold" if f["active"] else "normal"

        rows_svg.append(f'''
        <rect x="25" y="{y}" width="550" height="22" rx="3" fill="{bg}" stroke="{stroke}" stroke-width="{"1.5" if f["active"] else "1"}"/>
        <text x="35" y="{y + 15}" font-family="Arial, sans-serif" font-size="9" font-weight="{fw}" fill="{txt_col}">{f["name"]}</text>
        <text x="170" y="{y + 15}" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">{f["indicator"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Header -->
        <rect x="25" y="32" width="550" height="15" rx="2" fill="#1E293B"/>
        <text x="35" y="42" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#FFFFFF">Business Function</text>
        <text x="170" y="42" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#FFFFFF">Key Operational Quality Indicator Benchmark</text>

        {''.join(rows_svg)}

        <!-- Footer -->
        <text x="300" y="260" font-family="Arial, sans-serif" font-size="8" font-style="italic" fill="#64748B" text-anchor="middle">Integration: Every functional department must achieve quality indicators to sustain overall enterprise excellence</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"matrix_{seed}_{highlight_function}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_quality_question(
    subskill_id: str,
    seed: int,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    marking_points: List[str],
    misconception_tag: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
    difficulty: str = "medium",
    bloom_level: str = "Understanding",
) -> Dict[str, Any]:
    """Constructs a fully validated 6-pillar question dictionary for Topic 12 The concept of quality."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Determine whether the question addresses quality definitions (QC vs QA), product quality methods (SABS, trademarks, grades), or specific functional indicators.",
        "tier_2": "Contrast inspection at the end (QC) with prevention throughout (QA), or examine the specific quality benchmarks of the relevant business function.",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_quality_{subskill_id}_{seed}",
        "term": TERM,
        "grade": GRADE,
        "subject": SUBJECT,
        "topic": TOPIC,
        "subskill_id": subskill_id,
        "archetype": subskill_id,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "difficulty": difficulty,
        "bloom_level": bloom_level,
        "mode": f"elementary_{subskill_id}",
        "question_type": "mcq",
        "modality": "business_studies",
        "solution_type": "mcq",
        "prompt": prompt,
        "options": options,
        "correct_index": str(correct_index),
        "expected_answer": exp_ans,
        "explanation": explanation,
        "sample_answer": exp_ans,
        "marking_schema": schema,
        "marking_points": marking_points,
        "marks": max(2, len(marking_points)),
        "hints": hints,
        "misconception_tags": [misconception_tag],
        "diagram_spec": diagram_spec,
    }

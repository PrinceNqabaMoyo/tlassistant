"""Grade 10 Business Studies - Term 1 - Topic 3: The macro environment.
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
from typing import Any, Dict, List, Optional, Tuple

TERM = 1
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "The macro environment"

# ---------------------------------------------------------------------------
# South African Business Scenarios Bank
# ---------------------------------------------------------------------------
SA_BUSINESS_PROFILES = [
    {
        "name": "Khumalo Fresh Produce CC",
        "owner": "Lindiwe Khumalo",
        "sector": "Agro-processing & Food Retail",
        "city": "Mbombela, Mpumalanga",
        "product": "organic subtropical fruits & preserves",
    },
    {
        "name": "Mokoena Renewable Energy Solutions (Pty) Ltd",
        "owner": "Kagiso Mokoena",
        "sector": "Clean Technology & Solar",
        "city": "Polokwane, Limpopo",
        "product": "commercial solar panels & battery backup systems",
    },
    {
        "name": "Van der Merwe Logistics & Haulage",
        "owner": "Pieter van der Merwe",
        "sector": "Road Freight & Cold-Chain",
        "city": "Bloemfontein, Free State",
        "product": "nationwide refrigerated road transport",
    },
    {
        "name": "Naidoo & Chetty Industrial Distributors",
        "owner": "Priya Naidoo",
        "sector": "Wholesale Engineering Supplies",
        "city": "Durban, KwaZulu-Natal",
        "product": "marine hardware, safety valves & hydraulic seals",
    },
    {
        "name": "Baloyi Cold-Chain Freight (Pty) Ltd",
        "owner": "Tinyiko Baloyi",
        "sector": "Specialised Transport & Distribution",
        "city": "Giyani, Limpopo",
        "product": "perishable pharmaceutical & dairy distribution",
    },
    {
        "name": "Hendricks Marine Fabrication CC",
        "owner": "Denver Hendricks",
        "sector": "Light Engineering & Boatbuilding",
        "city": "Saldanha Bay, Western Cape",
        "product": "aluminium commercial fishing vessels & boat repairs",
    },
    {
        "name": "Dlamini Modern Furniture Manufacturers",
        "owner": "Sipho Dlamini",
        "sector": "Timber Manufacturing & Home Decor",
        "city": "Soweto, Gauteng",
        "product": "locally sourced solid pine & oak living room suites",
    },
    {
        "name": "Mahomed Textiles & Apparel (Pty) Ltd",
        "owner": "Amina Mahomed",
        "sector": "Clothing Manufacturing & CMT",
        "city": "Phoenix, Durban, KwaZulu-Natal",
        "product": "school uniforms, corporate protective clothing & knitwear",
    },
]


def pick_business(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_BUSINESS_PROFILES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_pestle_radar_matrix_svg(seed: int, highlight: str = "ECONOMIC") -> Dict[str, Any]:
    """Builds a crisp, publication-grade PESTLE matrix diagram with seed entropy."""
    rng = random.Random(seed)
    palette = [
        {"name": "POLITICAL", "color": "#1E3A8A", "desc": "Govt policy, stability, tax laws", "x": 40, "y": 40},
        {"name": "ECONOMIC", "color": "#065F46", "desc": "Inflation, interest rates, exchange rates", "x": 220, "y": 40},
        {"name": "SOCIAL", "color": "#92400E", "desc": "Demographics, literacy, cultural norms", "x": 400, "y": 40},
        {"name": "TECHNOLOGICAL", "color": "#4C1D95", "desc": "4IR, automation, cybersecurity, ICT", "x": 40, "y": 160},
        {"name": "LEGAL", "color": "#831843", "desc": "BCEA, LRA, COIDA, CPA, NCA, by-laws", "x": 220, "y": 160},
        {"name": "ENVIRONMENTAL", "color": "#14532D", "desc": "Climate, sustainability, pollution, resources", "x": 400, "y": 160},
    ]

    highlight_clean = highlight.upper().strip()
    svg_boxes = []

    for b in palette:
        is_hl = b["name"] in highlight_clean
        bg_col = "#EFF6FF" if is_hl else "#F8FAFC"
        border_col = b["color"] if is_hl else "#CBD5E1"
        stroke_w = "3" if is_hl else "1.5"
        text_w = "bold" if is_hl else "600"
        tag = f'<text x="{b["x"] + 80}" y="{b["y"] + 25}" font-family="Arial, sans-serif" font-size="12" font-weight="{text_w}" fill="{b["color"]}" text-anchor="middle">{b["name"]}</text>'
        sub = f'<text x="{b["x"] + 80}" y="{b["y"] + 55}" font-family="Arial, sans-serif" font-size="9" fill="#475569" text-anchor="middle">{b["desc"]}</text>'
        hl_indicator = f'<circle cx="{b["x"] + 15}" cy="{b["y"] + 22}" r="5" fill="{b["color"]}" />' if is_hl else ""
        box = f'''
        <g id="factor_{b["name"].lower()}">
            <rect x="{b["x"]}" y="{b["y"]}" width="160" height="90" rx="8" ry="8" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
            {hl_indicator}
            {tag}
            {sub}
        </g>
        '''
        svg_boxes.append(box)

    boxes_str = "\n".join(svg_boxes)
    title = f"PESTLE Strategic Scanning Framework (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        {boxes_str}
        <text x="300" y="270" font-family="Arial, sans-serif" font-size="10" font-style="italic" fill="#64748B" text-anchor="middle">Macro Environment Scan \u2014 Uncontrollable External Variables</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"pestle_matrix_{seed}_{highlight_clean}",
        "caption": title,
    }


def build_macro_factors_wheel_svg(seed: int, focus_factor: str = "LEGAL") -> Dict[str, Any]:
    """Builds a circular macro factors wheel showing CAPS 10 macro features surrounding the enterprise."""
    rng = random.Random(seed)
    factors = [
        "Political", "Institutional", "Economic", "Social",
        "Cultural", "Demographic", "Technological", "Legal",
        "Physical", "Global"
    ]
    focus_clean = focus_factor.capitalize().strip()

    nodes_svg = []
    import math

    cx, cy, r_outer = 300, 150, 110
    total = len(factors)

    for i, fac in enumerate(factors):
        angle = (2 * math.pi * i / total) - (math.pi / 2)
        nx = cx + int(r_outer * math.cos(angle))
        ny = cy + int(r_outer * math.sin(angle))
        is_focus = fac.lower() in focus_clean.lower()
        fill_col = "#DBEAFE" if is_focus else "#F1F5F9"
        border_col = "#1D4ED8" if is_focus else "#94A3B8"
        text_col = "#1E3A8A" if is_focus else "#334155"
        stroke_w = "2.5" if is_focus else "1"

        line_svg = f'<line x1="{cx}" y1="{cy}" x2="{nx}" y2="{ny}" stroke="{border_col}" stroke-width="{stroke_w}" stroke-dasharray="3,3" />'
        circle_svg = f'<circle cx="{nx}" cy="{ny}" r="26" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}" />'
        label_svg = f'<text x="{nx}" y="{ny + 3}" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="{text_col}" text-anchor="middle">{fac}</text>'
        nodes_svg.append(f"{line_svg}\n{circle_svg}\n{label_svg}")

    nodes_str = "\n".join(nodes_svg)
    title = f"The Macro Environment: 10 CAPS External Factors (Focus: {focus_clean})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="600" height="300"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        {nodes_str}
        <circle cx="{cx}" cy="{cy}" r="38" fill="#1E293B" stroke="#0F172A" stroke-width="2"/>
        <text x="{cx}" y="{cy - 5}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">THE BUSINESS</text>
        <text x="{cx}" y="{cy + 10}" font-family="Arial, sans-serif" font-size="8" fill="#94A3B8" text-anchor="middle">(0% Control)</text>
        <text x="300" y="290" font-family="Arial, sans-serif" font-size="9.5" font-style="italic" fill="#64748B" text-anchor="middle">All 10 factors operate outside the enterprise boundary</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": f"macro_wheel_{seed}_{focus_clean}",
        "caption": title,
    }


def build_economic_indicators_trend_svg(seed: int, indicator_type: str = "INFLATION") -> Dict[str, Any]:
    """Builds a multi-period economic indicator trend graph (e.g. CPI Inflation, Repo Rate, Fuel price)."""
    rng = random.Random(seed)
    ind = indicator_type.upper().strip()

    if "REPO" in ind or "INTEREST" in ind:
        title = f"South African Reserve Bank Repo Rate Trend (Seed {seed % 1000:03d})"
        y_unit = "%"
        base_val = rng.choice([7.0, 7.5, 8.25])
        vals = [base_val, round(base_val + 0.5, 2), round(base_val + 0.75, 2), round(base_val + 1.25, 2)]
        val_color = "#DC2626"
        trend_label = "Rising borrowing cost pressure"
    elif "EXCHANGE" in ind or "RAND" in ind or "ZAR" in ind:
        title = f"ZAR / USD Exchange Rate Volatility (Seed {seed % 1000:03d})"
        y_unit = "R"
        base_val = rng.choice([17.20, 18.10, 18.50])
        vals = [base_val, round(base_val + 0.60, 2), round(base_val + 1.10, 2), round(base_val + 1.45, 2)]
        val_color = "#D97706"
        trend_label = "Rand depreciation raising import costs"
    else:
        title = f"Headline CPI Inflation Rate YoY (Seed {seed % 1000:03d})"
        y_unit = "%"
        base_val = rng.choice([4.8, 5.2, 5.9])
        vals = [base_val, round(base_val + 0.7, 1), round(base_val + 1.2, 1), round(base_val + 1.6, 1)]
        val_color = "#2563EB"
        trend_label = "CPI above SARB 3%-6% target band"

    periods = ["Q1", "Q2", "Q3", "Q4"]
    coords = []
    x_start = 120
    x_step = 120

    min_v = min(vals) * 0.85
    max_v = max(vals) * 1.15
    span = max_v - min_v if max_v != min_v else 1.0

    for i, v in enumerate(vals):
        cx = x_start + i * x_step
        norm = (v - min_v) / span
        cy = int(220 - norm * 140)
        coords.append((cx, cy, v, periods[i]))

    path_pts = " ".join(f"{pt[0]},{pt[1]}" for pt in coords)

    points_svg = []
    for cx, cy, val, prd in coords:
        circle = f'<circle cx="{cx}" cy="{cy}" r="6" fill="{val_color}" stroke="#FFFFFF" stroke-width="2"/>'
        lbl = f'<text x="{cx}" y="{cy - 12}" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{val_color}" text-anchor="middle">{val}{y_unit}</text>'
        x_axis_lbl = f'<text x="{cx}" y="245" font-family="Arial, sans-serif" font-size="11" fill="#475569" text-anchor="middle">{prd}</text>'
        guide = f'<line x1="{cx}" y1="60" x2="{cx}" y2="230" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3,3" />'
        points_svg.append(f"{guide}\n{circle}\n{lbl}\n{x_axis_lbl}")

    pts_str = "\n".join(points_svg)

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>
        <line x1="80" y1="230" x2="520" y2="230" stroke="#64748B" stroke-width="1.5" />
        <line x1="80" y1="50" x2="80" y2="230" stroke="#64748B" stroke-width="1.5" />
        <polyline fill="none" stroke="{val_color}" stroke-width="3" stroke-linecap="round" stroke-linejoin="round" points="{path_pts}" />
        {pts_str}
        <text x="300" y="270" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#334155" text-anchor="middle">Economic Environment: {trend_label}</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": title,
        "format": "svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"econ_trend_{seed}_{ind}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_macro_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Grade 10 Macro Environment."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify the external macro factor or business constraint described in the question.",
        "tier_2": f"Consider how businesses have 0% control over this external variable and must adapt strategically.",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_macro_{subskill_id}_{seed}",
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

"""Grade 11 Business Studies Term 3 Topic 18: Citizenship & responsibilities.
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
# South African Business Scenarios Bank for Corporate Citizenship & CSI
# ---------------------------------------------------------------------------

ENTERPRISE_CITIZENSHIP_BANK: List[Dict[str, Any]] = [
    {
        "company": "Kopanong Mining & Minerals Consortium",
        "city": "Rustenburg, North West",
        "csi_director": "Mpho Moloi (Head of Social & Sustainable Development)",
        "initiative": "Platinum Belt Youth Artisanship Academy & Water Purification Plants",
        "community": "Bafokeng Rural Villages",
        "csi_spend": "R12.5 million annual CSI budget",
        "focus_area": "Technical skills development, potable water supply, and local enterprise supplier incubation.",
    },
    {
        "company": "Bokamoso Agribusiness & Solar Mills Ltd",
        "city": "Polokwane, Limpopo",
        "csi_director": "Khutso Madiba (Corporate Affairs Manager)",
        "initiative": "Smallholder Farmer Solar Microgrids & Mobile Health Clinics",
        "community": "Mankweng Agricultural Cooperatives",
        "csi_spend": "R8.2 million annual CSI budget",
        "focus_area": "Renewable irrigation infrastructure, maternal healthcare, and nutrition support.",
    },
    {
        "company": "Algoa Bay Automotive Components (Pty) Ltd",
        "city": "Gqeberha, Eastern Cape",
        "csi_director": "Siphokazi Gxagxisa (Transformation & Sustainability Lead)",
        "initiative": "Township STEM Education Labs & Early Childhood Development Centres",
        "community": "Motherwell & New Brighton Townships",
        "csi_spend": "R6.8 million annual CSI budget",
        "focus_area": "Mathematics and robotics computer laboratories in non-fee schools, and teacher bursaries.",
    },
    {
        "company": "Table Mountain Financial Services Group",
        "city": "Cape Town, Western Cape",
        "csi_director": "Liesl van Wyk (Chief Sustainability Officer)",
        "initiative": "Financial Literacy for Micro-Entrepreneurs & Wetlands Conservation",
        "community": "Khayelitsha & Mitchells Plain Informal Traders",
        "csi_spend": "R15.4 million annual CSI budget",
        "focus_area": "Free pro bono budgeting advisory, micro-grant seed capital, and coastal dune protection.",
    },
    {
        "company": "Durban Marine Logistics & Port Services",
        "city": "Durban Harbour, KwaZulu-Natal",
        "csi_director": "Thulani Mthembu (Stakeholder Relations Director)",
        "initiative": "Harbour Youth Maritime Apprenticeships & Waste Plastic Retrieval",
        "community": "Umlazi & Wentworth Coastal Communities",
        "csi_spend": "R9.5 million annual CSI budget",
        "focus_area": "Maritime engineering bursaries, port logistics internships, and ocean beach cleanup drives.",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_corporate_citizenship_pyramid_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting Carroll's Corporate Social Responsibility Pyramid."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_tier = rng.randint(0, 3)

    tiers = [
        ("Philanthropic / CSI", "Be a good corporate citizen • Uplift community, donate to education & healthcare", "#9333EA", 55, 60, 480, 48),
        ("Ethical Responsibility", "Be ethical • Do what is right, fair & just; avoid environmental harm", "#16A34A", 85, 115, 420, 48),
        ("Legal Responsibility", "Obey the law • Comply with B-BBEE, BCEA, LRA, COIDA & tax regulations", "#0284C7", 115, 170, 360, 48),
        ("Economic Responsibility", "Be profitable • Foundation of all business; produce goods & create jobs", "#EA580C", 145, 225, 300, 48),
    ]

    rungs = []
    for i, (title, desc, col, x, y, w, h) in enumerate(tiers):
        is_hl = (i == hl_tier)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2.5" if is_hl else "1"

        rung = f"""  <g transform="translate({x}, {y})">
    <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="170" height="{h}" rx="6" fill="{col}"/>
    <text x="85" y="29" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">{title}</text>
    <text x="180" y="28" fill="#334155" font-size="8.5">{desc}</text>
  </g>"""
        rungs.append(rung)

    rungs_str = "\n".join(rungs)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">CORPORATE SOCIAL RESPONSIBILITY (CSR) HIERARCHY PYRAMID</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Pyramid Tiers -->
{rungs_str}

  <!-- Footer Legend -->
  <rect x="20" y="296" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="311" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Core Principle: Economic profitability forms the base, but true corporate citizenship requires ethical and philanthropic action.</text>
</svg>"""
    return svg


def build_community_stakeholder_ecosystem_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 4-Pillar Social and Economic Community Stakeholder Web."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_quadrant = rng.randint(0, 3)

    pillars = [
        ("Business Practitioners", "Creates jobs, pays taxes, drives B-BBEE transformation, and invests in community CSI", "#0284C7", 30, 65),
        ("Civil Society & NGOs", "Delivers essential welfare services, monitors policy, and protects vulnerable citizens", "#16A34A", 305, 65),
        ("Community-Based Orgs (CBOs)", "Provides grassroots volunteer aid, local soup kitchens, and community sports clubs", "#D97706", 30, 180),
        ("Individual Citizens", "Votes, respects rule of law, participates in recycling, and provides pro bono service", "#9333EA", 305, 180),
    ]

    cards = []
    for i, (q_title, q_desc, col, x, y) in enumerate(pillars):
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
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">COMMUNITY DEVELOPMENT STAKEHOLDER ECOSYSTEM</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 4 Pillars -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="294" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="308" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Partnership Dynamic: Sustainable development requires active tripartite collaboration between Business, Government &amp; Civil Society.</text>
</svg>"""
    return svg


def build_csi_impact_matrix_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting 4 Types of CSI Initiatives across Social Impact vs Business Return."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_quadrant = rng.choice(["transformational", "strategic", "philanthropic", "defensive"])

    def get_style(q_name: str, col: str) -> tuple[str, str, str]:
        if q_name == hl_quadrant:
            return col, "#EFF6FF", "2.5"
        return "#CBD5E1", "#FFFFFF", "1"

    b_trans, bg_trans, w_trans = get_style("transformational", "#16A34A")
    b_strat, bg_strat, w_strat = get_style("strategic", "#0284C7")
    b_phil, bg_phil, w_phil = get_style("philanthropic", "#D97706")
    b_def, bg_def, w_def = get_style("defensive", "#64748B")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12" font-weight="700">CORPORATE SOCIAL INVESTMENT (CSI) IMPACT MATRIX</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Axis Lines -->
  <!-- Y Axis: Social Impact -->
  <line x1="80" y1="270" x2="80" y2="60" stroke="#475569" stroke-width="2"/>
  <polygon points="80,55 76,65 84,65" fill="#475569"/>
  <text x="75" y="165" text-anchor="middle" fill="#1E293B" font-size="9" font-weight="700" transform="rotate(-90 75 165)">COMMUNITY SOCIAL IMPACT →</text>

  <!-- X Axis: Business Alignment -->
  <line x1="80" y1="270" x2="560" y2="270" stroke="#475569" stroke-width="2"/>
  <polygon points="565,270 555,266 555,274" fill="#475569"/>
  <text x="320" y="286" text-anchor="middle" fill="#1E293B" font-size="9" font-weight="700">BUSINESS &amp; STRATEGIC VALUE ALIGNMENT →</text>

  <!-- Quadrant 1: Transformational (Top-Right) -->
  <g transform="translate(330, 65)">
    <rect width="210" height="90" rx="6" fill="{bg_trans}" stroke="{b_trans}" stroke-width="{w_trans}"/>
    <rect width="210" height="22" rx="6" fill="#16A34A"/>
    <text x="105" y="15" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">TRANSFORMATIONAL CSI</text>
    <text x="15" y="38" fill="#334155" font-size="8">• High Social Impact + High Business Value</text>
    <text x="15" y="54" fill="#334155" font-size="8">• Technical artisan academies &amp; microgrids</text>
    <text x="15" y="70" fill="#334155" font-size="8">• Deep long-term community empowerment</text>
  </g>

  <!-- Quadrant 2: Strategic CSI (Bottom-Right) -->
  <g transform="translate(330, 165)">
    <rect width="210" height="95" rx="6" fill="{bg_strat}" stroke="{b_strat}" stroke-width="{w_strat}"/>
    <rect width="210" height="22" rx="6" fill="#0284C7"/>
    <text x="105" y="15" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">STRATEGIC CSI</text>
    <text x="15" y="38" fill="#334155" font-size="8">• High Business Value + Moderate Impact</text>
    <text x="15" y="54" fill="#334155" font-size="8">• University bursaries for future staff</text>
    <text x="15" y="70" fill="#334155" font-size="8">• Supplier incubation &amp; B-BBEE points</text>
  </g>

  <!-- Quadrant 3: Philanthropic (Top-Left) -->
  <g transform="translate(100, 65)">
    <rect width="210" height="90" rx="6" fill="{bg_phil}" stroke="{b_phil}" stroke-width="{w_phil}"/>
    <rect width="210" height="22" rx="6" fill="#D97706"/>
    <text x="105" y="15" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">PHILANTHROPIC DONATIONS</text>
    <text x="15" y="38" fill="#334155" font-size="8">• High Social Impact + Low Business Link</text>
    <text x="15" y="54" fill="#334155" font-size="8">• Flood relief, food hampers &amp; shelters</text>
    <text x="15" y="70" fill="#334155" font-size="8">• Generous emergency charity aid</text>
  </g>

  <!-- Quadrant 4: Defensive / Ad-Hoc (Bottom-Left) -->
  <g transform="translate(100, 165)">
    <rect width="210" height="95" rx="6" fill="{bg_def}" stroke="{b_def}" stroke-width="{w_def}"/>
    <rect width="210" height="22" rx="6" fill="#64748B"/>
    <text x="105" y="15" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">DEFENSIVE / CHEQUEBOOK CSI</text>
    <text x="15" y="38" fill="#334155" font-size="8">• Low Social Impact + Low Strategic Link</text>
    <text x="15" y="54" fill="#334155" font-size="8">• One-off token donations for publicity</text>
    <text x="15" y="70" fill="#334155" font-size="8">• Risk of greenwashing &amp; zero change</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="300" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="314" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Best Practice: Move beyond one-off chequebook philanthropy toward transformational, sustainable community partnerships.</text>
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

"""Grade 11 Business Studies Term 1 Topic 1: Influences on business environments.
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
# South African Business Scenarios Bank for Environmental Influences
# ---------------------------------------------------------------------------

ENTERPRISE_ENVIRONMENTS_BANK: List[Dict[str, Any]] = [
    {
        "name": "Zululand Agri-Tech Solutions",
        "city": "Empangeni, KwaZulu-Natal",
        "sector": "Agricultural Technology & Solar Irrigation",
        "micro_challenge": "Inadequate technical training among assembly floor technicians leading to production bottlenecks.",
        "market_challenge": "A major distributor of solar pumps formed an exclusive dealership with a competing foreign importer.",
        "macro_challenge": "Steep currency depreciation of the Rand increasing the landed cost of imported silicon solar cells.",
        "micro_control": "Full control (internal human resource upskilling and workflow restructuring)",
        "market_control": "Limited control (can negotiate new distributor contracts or sell directly to cooperatives)",
        "macro_control": "No control (must hedge currency exposure or switch to locally manufactured components)",
    },
    {
        "name": "Cape Peninsula Precision Textiles",
        "city": "Atlantis, Western Cape",
        "sector": "Industrial Garment & PPE Manufacturing",
        "micro_challenge": "Outdated weaving looms causing high fabric wastage and frequent machine downtime.",
        "market_challenge": "Cheap untaxed textile imports flooding local discount retail clothing chains.",
        "macro_challenge": "National load shedding Stage 4 causing factory shutdowns and reliance on costly diesel generators.",
        "micro_control": "Full control (capital budget allocation to overhaul machinery and enforce preventative maintenance)",
        "market_control": "Limited control (lobbying through the National Textile Bargaining Council for tariff enforcement)",
        "macro_control": "No control (installing commercial solar photovoltaic micro-grids and battery storage)",
    },
    {
        "name": "Highveld Logistics & Freight Systems",
        "city": "Germiston, Gauteng",
        "sector": "Cross-Border Road Logistics & Cold Storage",
        "micro_challenge": "High driver turnover due to uncompetitive long-distance remuneration packages.",
        "market_challenge": "Major supermarket clients demanding 90-day payment credit terms instead of standard 30 days.",
        "macro_control": "No control (hedging diesel contracts and optimizing route dispatch through telematics)",
        "macro_challenge": "Escalating fuel price surcharges driven by global crude oil geopolitical tensions.",
        "micro_control": "Full control (restructuring employee benefits and introducing driver safety bonuses)",
        "market_control": "Limited control (engaging in customer account negotiations and offering early-settlement discounts)",
    },
    {
        "name": "Limpopo Fruit Packers & Exporters",
        "city": "Tzaneen, Limpopo",
        "sector": "Subtropical Avocado & Citrus Packaging",
        "micro_challenge": "Inconsistent quality grading during peak harvesting night shifts.",
        "market_challenge": "Local cardboard carton manufacturers failing to deliver export packaging boxes on time.",
        "macro_challenge": "Severe regional drought and stringent municipal water restriction quotas.",
        "micro_control": "Full control (implementing total quality management and optical sorting sensors)",
        "market_control": "Limited control (signing multi-supplier procurement agreements across multiple packaging vendors)",
        "macro_control": "No control (investing in borehole recycling and drip-fed wastewater purification systems)",
    },
    {
        "name": "Nelson Mandela Bay Marine Components",
        "city": "Gqeberha, Eastern Cape",
        "sector": "Automotive & Marine Metal Fabrication",
        "micro_challenge": "Poor communication between marketing and production departments resulting in unfulfilled rush orders.",
        "market_challenge": "Emergence of two low-cost CNC machining workshops within the same industrial park.",
        "macro_challenge": "Introduction of stringent carbon emissions taxation under the Carbon Tax Act.",
        "micro_control": "Full control (implementing enterprise resource planning software and weekly inter-functional alignment meetings)",
        "market_control": "Limited control (forming a local marine export cluster and differentiating on ISO 9001 precision quality)",
        "macro_control": "No control (retrofitting energy-efficient induction furnaces to qualify for clean energy tax deductions)",
    },
    {
        "name": "Mangaung Pharmaceutical Wholesale",
        "city": "Bloemfontein, Free State",
        "sector": "Medical Supplies & Cold-Chain Distribution",
        "micro_challenge": "Inadequate digital inventory tracking leading to expired stock in regional depots.",
        "market_challenge": "Independent pharmacy retail groups forming buying consortiums to aggressively squeeze wholesale margins.",
        "macro_challenge": "Extensive regulatory backlog at the South African Health Products Regulatory Authority (SAHPRA) delaying new product releases.",
        "micro_control": "Full control (deploying automated batch tracking and first-in-first-out warehouse algorithms)",
        "market_control": "Limited control (offering specialized value-added delivery and inventory consignment services)",
        "macro_control": "No control (collaborating with industry associations to engage in statutory regulatory liaison)",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_concentric_environments_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 3 Concentric Business Environments.

    Inner: Micro (Full Control)
    Middle: Market (Limited Control / Influence)
    Outer: Macro (No Control / Must Adapt)
    """
    rng = random.Random(seed)
    focal_envs = [
        ("Micro (Internal)", "Full Control", "#0284C7", "#E0F2FE"),
        ("Market (Industry)", "Limited Control", "#0D9488", "#CCFBF1"),
        ("Macro (Societal)", "No Control", "#64748B", "#F1F5F9"),
    ]
    focal_name, focal_ctrl, focal_col, focal_bg = rng.choice(focal_envs)
    seed_token = f"S-{seed % 10000:04d}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 380" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <radialGradient id="macroGrad_{seed}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#E2E8F0"/>
      <stop offset="100%" stop-color="#CBD5E1"/>
    </radialGradient>
    <radialGradient id="marketGrad_{seed}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#BAE6FD"/>
      <stop offset="100%" stop-color="#7DD3FC"/>
    </radialGradient>
    <radialGradient id="microGrad_{seed}" cx="50%" cy="50%" r="50%">
      <stop offset="0%" stop-color="#38BDF8"/>
      <stop offset="100%" stop-color="#0284C7"/>
    </radialGradient>
    <filter id="cardShadow_{seed}" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700" letter-spacing="0.5">THE THREE INTERRELATED BUSINESS ENVIRONMENTS</text>
  <rect x="440" y="22" width="130" height="24" rx="4" fill="{focal_bg}" stroke="{focal_col}"/>
  <text x="505" y="38" text-anchor="middle" fill="{focal_col}" font-size="10" font-weight="700">FOCUS: {focal_name[:12]}</text>

  <!-- Concentric Rings Group -->
  <g transform="translate(200, 205)">
    <!-- Outer Ring: Macro Environment -->
    <ellipse cx="0" cy="0" rx="180" ry="135" fill="url(#macroGrad_{seed})" stroke="#64748B" stroke-width="2.5" stroke-dasharray="6,4"/>
    <text x="0" y="-115" text-anchor="middle" fill="#0F172A" font-size="12" font-weight="800">MACRO ENVIRONMENT</text>
    <text x="0" y="-100" text-anchor="middle" fill="#475569" font-size="10" font-weight="600">Broad External • Extent of Control: ZERO / NO CONTROL</text>

    <!-- Middle Ring: Market Environment -->
    <ellipse cx="0" cy="0" rx="120" ry="90" fill="url(#marketGrad_{seed})" stroke="#0284C7" stroke-width="2.5"/>
    <text x="0" y="-68" text-anchor="middle" fill="#0369A1" font-size="11" font-weight="800">MARKET ENVIRONMENT</text>
    <text x="0" y="-54" text-anchor="middle" fill="#075985" font-size="9" font-weight="600">Immediate External • LIMITED CONTROL / INFLUENCE</text>

    <!-- Inner Core: Micro Environment -->
    <ellipse cx="0" cy="0" rx="65" ry="48" fill="url(#microGrad_{seed})" stroke="#0369A1" stroke-width="3" filter="url(#cardShadow_{seed})"/>
    <text x="0" y="-8" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="800">MICRO</text>
    <text x="0" y="8" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">Internal System</text>
    <text x="0" y="22" text-anchor="middle" fill="#E0F2FE" font-size="8" font-weight="600">FULL CONTROL</text>
  </g>

  <!-- Side Callout Cards -->
  <!-- Micro Details -->
  <g transform="translate(405, 75)" filter="url(#cardShadow_{seed})">
    <rect width="180" height="75" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="6" height="75" rx="3" fill="#0284C7"/>
    <text x="14" y="20" fill="#0369A1" font-size="11" font-weight="700">1. Micro Components</text>
    <text x="14" y="36" fill="#334155" font-size="9">• Vision, Mission, Goals</text>
    <text x="14" y="50" fill="#334155" font-size="9">• 8 Business Functions</text>
    <text x="14" y="64" fill="#334155" font-size="9">• Resources, Culture &amp; Leadership</text>
  </g>

  <!-- Market Details -->
  <g transform="translate(405, 160)" filter="url(#cardShadow_{seed})">
    <rect width="180" height="75" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="6" height="75" rx="3" fill="#0284C7"/>
    <text x="14" y="20" fill="#0369A1" font-size="11" font-weight="700">2. Market Components</text>
    <text x="14" y="36" fill="#334155" font-size="9">• Consumers &amp; Competitors</text>
    <text x="14" y="50" fill="#334155" font-size="9">• Suppliers &amp; Intermediaries</text>
    <text x="14" y="64" fill="#334155" font-size="9">• Regulators, Unions &amp; NGOs</text>
  </g>

  <!-- Macro Details -->
  <g transform="translate(405, 245)" filter="url(#cardShadow_{seed})">
    <rect width="180" height="85" rx="6" fill="#FFFFFF" stroke="#64748B" stroke-width="1.5"/>
    <rect width="6" height="85" rx="3" fill="#64748B"/>
    <text x="14" y="20" fill="#1E293B" font-size="11" font-weight="700">3. Macro Factors (PESTLE)</text>
    <text x="14" y="36" fill="#334155" font-size="9">• Political &amp; Economic (Rates/GDP)</text>
    <text x="14" y="50" fill="#334155" font-size="9">• Social &amp; Technological (Disruption)</text>
    <text x="14" y="64" fill="#334155" font-size="9">• Legal (Acts) &amp; Environmental</text>
    <text x="14" y="78" fill="#334155" font-size="9">• Global / International Trade</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="348" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="250" y="363" text-anchor="middle" fill="#475569" font-size="10" font-weight="600">Influence: Micro (100% Direct) → Market (Partial / Influence) → Macro (Adaptation)</text>
  <rect x="490" y="350" width="80" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="530" y="363" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>
</svg>"""
    return svg


def build_eight_functions_matrix_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the Eight Internal Business Functions in the Micro Environment."""
    rng = random.Random(seed)
    functions = [
        ("General Management", "Strategic vision, POLC governance & policies", "#0284C7"),
        ("Purchasing", "Procurement of raw materials & stock control", "#0D9488"),
        ("Production", "Transformation of inputs to goods/services", "#16A34A"),
        ("Marketing", "Market research, 4Ps & customer satisfaction", "#D97706"),
        ("Public Relations", "Corporate image, brand reputation & media", "#9333EA"),
        ("Human Resources", "Recruitment, training, labour law & wellness", "#DC2626"),
        ("Finance", "Capital acquisition, budgeting, audits & cash flow", "#2563EB"),
        ("Administration", "Information systems, document storage & data", "#475569"),
    ]

    highlight_idx = rng.randint(0, 7)

    cards_svg = []
    for i, (fn_name, fn_desc, col) in enumerate(functions):
        row = i // 4
        col_idx = i % 4
        x = 24 + col_idx * 138
        y = 70 + row * 125
        is_hl = (i == highlight_idx)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#FFFFFF" if not is_hl else "#F0F9FF"
        stroke_w = "2.5" if is_hl else "1"

        card = f"""  <g transform="translate({x}, {y})">
    <rect width="130" height="110" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="130" height="24" rx="6" fill="{col}"/>
    <text x="65" y="16" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">{fn_name}</text>
    <foreignObject x="6" y="28" width="118" height="76">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:9px;color:#334155;line-height:1.2;padding-top:4px;">
        {fn_desc}
      </div>
    </foreignObject>
  </g>"""
        cards_svg.append(card)

    cards_str = "\n".join(cards_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 360" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Header Banner -->
  <rect x="20" y="15" width="560" height="40" rx="6" fill="#1E293B"/>
  <text x="300" y="38" text-anchor="middle" fill="#FFFFFF" font-size="14" font-weight="700">THE 8 BUSINESS FUNCTIONS OF THE MICRO ENVIRONMENT</text>

  <!-- 8 Function Cards Grid -->
{cards_str}

  <!-- Footer Insight -->
  <rect x="20" y="325" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="340" text-anchor="middle" fill="#475569" font-size="10" font-weight="600">Enterprise Synergy: All 8 departments operate under the direct, full control of management.</text>
</svg>"""
    return svg


def build_pestle_macro_radar_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting PESTLE Macro-Environmental Analysis."""
    rng = random.Random(seed)
    p_score = rng.randint(45, 90)
    e_score = rng.randint(50, 95)
    s_score = rng.randint(40, 85)
    t_score = rng.randint(55, 90)
    l_score = rng.randint(50, 88)
    env_score = rng.randint(45, 82)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 360" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="300" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">PESTLE MACRO-ENVIRONMENTAL IMPACT SCANNING SPECTRUM</text>

  <!-- PESTLE 6 Pillar Bars -->
  <!-- 1. Political -->
  <g transform="translate(40, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (p_score * 1.8)}" width="45" height="{p_score * 1.8}" rx="4" fill="#EF4444"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Political</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">Policy/Gov</text>
    <text x="37" y="{205 - (p_score * 1.8)}" text-anchor="middle" fill="#EF4444" font-size="10" font-weight="800">{p_score}%</text>
  </g>

  <!-- 2. Economic -->
  <g transform="translate(130, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (e_score * 1.8)}" width="45" height="{e_score * 1.8}" rx="4" fill="#F97316"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Economic</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">Inflation/Forex</text>
    <text x="37" y="{205 - (e_score * 1.8)}" text-anchor="middle" fill="#F97316" font-size="10" font-weight="800">{e_score}%</text>
  </g>

  <!-- 3. Social -->
  <g transform="translate(220, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (s_score * 1.8)}" width="45" height="{s_score * 1.8}" rx="4" fill="#EAB308"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Social</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">Skills/Poverty</text>
    <text x="37" y="{205 - (s_score * 1.8)}" text-anchor="middle" fill="#CA8A04" font-size="10" font-weight="800">{s_score}%</text>
  </g>

  <!-- 4. Technological -->
  <g transform="translate(310, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (t_score * 1.8)}" width="45" height="{t_score * 1.8}" rx="4" fill="#3B82F6"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Technological</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">AI/Automation</text>
    <text x="37" y="{205 - (t_score * 1.8)}" text-anchor="middle" fill="#3B82F6" font-size="10" font-weight="800">{t_score}%</text>
  </g>

  <!-- 5. Legal -->
  <g transform="translate(400, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (l_score * 1.8)}" width="45" height="{l_score * 1.8}" rx="4" fill="#8B5CF6"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Legal</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">Labour Acts/CPA</text>
    <text x="37" y="{205 - (l_score * 1.8)}" text-anchor="middle" fill="#8B5CF6" font-size="10" font-weight="800">{l_score}%</text>
  </g>

  <!-- 6. Environmental -->
  <g transform="translate(490, 75)">
    <rect width="75" height="210" rx="6" fill="#FFFFFF" stroke="#E2E8F0"/>
    <rect x="15" y="{210 - (env_score * 1.8)}" width="45" height="{env_score * 1.8}" rx="4" fill="#10B981"/>
    <text x="37" y="230" text-anchor="middle" fill="#1E293B" font-size="10" font-weight="700">Environmental</text>
    <text x="37" y="245" text-anchor="middle" fill="#64748B" font-size="8">Climate/Carbon</text>
    <text x="37" y="{205 - (env_score * 1.8)}" text-anchor="middle" fill="#10B981" font-size="10" font-weight="800">{env_score}%</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="328" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="342" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Macro Forces Impact Index: Business has NO direct control and must adapt strategically.</text>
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
        "term": 1,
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

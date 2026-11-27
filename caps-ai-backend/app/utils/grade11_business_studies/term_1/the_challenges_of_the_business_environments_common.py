"""Grade 11 Business Studies Term 1 Topic 2: The challenges of the business environments.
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
# South African Business Scenarios Bank for Environmental Challenges
# ---------------------------------------------------------------------------

ENTERPRISE_CHALLENGES_BANK: List[Dict[str, Any]] = [
    {
        "name": "Ekurhuleni Precision Foundry",
        "city": "Germiston, Gauteng",
        "sector": "Industrial Metal Casting & Rail Components",
        "micro_issue": "High employee absenteeism and shop-floor go-slows over disputed overtime allowances.",
        "market_issue": "Three overseas manufacturers dumping low-grade imported steel castings at 30% below local production cost.",
        "macro_issue": "Stage 4 load shedding and unexpected industrial water pressure drops halting blast furnaces.",
        "legislation_issue": "COIDA compliance fines following an uninspected crane sling failure in the foundry yard.",
    },
    {
        "name": "Bambanani Retail Supermarket",
        "city": "Mdantsane, Eastern Cape",
        "sector": "Fast-Moving Consumer Goods (FMCG) Retail",
        "micro_issue": "A newly appointed floor supervisor lacks management skills, causing friction and difficult employee conduct.",
        "market_issue": "A national hypermarket chain opening a modern branch two kilometers away, initiating aggressive price wars.",
        "macro_issue": "Surging national inflation and prime interest rates leaving local household shoppers with severely diminished net income.",
        "legislation_issue": "Investigation under the Consumer Protection Act (CPA) regarding unclear dual price labeling on shelf displays.",
    },
    {
        "name": "Mpumalanga Timber & Pallet Mills",
        "city": "Sabie, Mpumalanga",
        "sector": "Forestry & Commercial Packaging",
        "micro_issue": "Severe shortage of skilled chainsaw and CNC millwright technicians leading to frequent equipment breakdowns.",
        "market_issue": "Key independent timber growers suffering harvest fires, creating an acute regional shortage of raw timber logs.",
        "macro_issue": "Steep currency depreciation of the Rand increasing the replacement price of imported milling blades by 45%.",
        "legislation_issue": "Trade union dispute under the Labour Relations Act (LRA) regarding collective bargaining recognition rights.",
    },
    {
        "name": "Soweto Digital Creative Hub",
        "city": "Orlando West, Gauteng",
        "sector": "Software Design & E-Commerce Web Hosting",
        "micro_issue": "Founders operating without a documented vision and mission statement, causing conflicting software release roadmaps.",
        "market_issue": "Rapid psychographic changes as local consumers shift from desktop portals to mobile social-commerce apps.",
        "macro_issue": "Unregulated micro-lenders trapping freelance software developers in high-interest debt cycles.",
        "legislation_issue": "Mandatory compliance reporting under the Employment Equity Act (EEA) regarding demographic representation targets.",
    },
    {
        "name": "Polokwane Fresh Agro-Processors",
        "city": "Polokwane, Limpopo",
        "sector": "Fruit Canning & Vegetable Juice Processing",
        "micro_issue": "High employee turnover among seasonal canning operators, requiring repeated and costly safety training.",
        "market_issue": "Shifting consumer dietary preferences demanding zero-sugar organic juices rather than traditional canned syrups.",
        "macro_issue": "Rising regional crime rates and commercial truck hijackings along the N1 corridor inflating freight insurance premiums.",
        "legislation_issue": "Audit findings under the Basic Conditions of Employment Act (BCEA) concerning maximum weekly overtime caps.",
    },
    {
        "name": "Table Bay Nautical Outfitters",
        "city": "Woodstock, Western Cape",
        "sector": "Marine Apparel & Technical Sailing Gear",
        "micro_issue": "Shop assistants displaying apathy and poor customer service, prompting dissatisfied patrons to leave negative reviews.",
        "market_issue": "Primary fabric weaving suppliers failing to deliver waterproof technical textiles within agreed delivery lead times.",
        "macro_issue": "Brain drain as senior master sailmakers emigrate to European yacht manufacturing hubs.",
        "legislation_issue": "Penalties for reckless credit extension under the National Credit Act (NCA) regarding in-house installment plans.",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_environmental_challenges_hierarchy_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 3-Tier Environmental Challenges Hierarchy."""
    rng = random.Random(seed)
    focal_tier = rng.choice(["Micro Challenges", "Market Challenges", "Macro Challenges"])
    seed_token = f"S-{seed % 10000:04d}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 370" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <filter id="chShadow_{seed}" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">THE THREE TIERS OF BUSINESS ENVIRONMENTAL CHALLENGES</text>
  <rect x="440" y="22" width="130" height="24" rx="4" fill="#FEF3C7" stroke="#D97706"/>
  <text x="505" y="38" text-anchor="middle" fill="#B45309" font-size="9" font-weight="700">FOCUS: {focal_tier[:14]}</text>

  <!-- 1. Micro Tier Card -->
  <g transform="translate(20, 70)" filter="url(#chShadow_{seed})">
    <rect width="560" height="75" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="8" height="75" rx="4" fill="#0284C7"/>
    <text x="20" y="22" fill="#0369A1" font-size="11" font-weight="700">1. MICRO CHALLENGES (Internal • High Direct Control)</text>
    <text x="20" y="40" fill="#334155" font-size="9.5">• Difficult employees, workplace conflict &amp; low morale</text>
    <text x="20" y="55" fill="#334155" font-size="9.5">• Skills shortages, lack of vision/mission &amp; poor management</text>
    <text x="290" y="40" fill="#334155" font-size="9.5">• Employee absenteeism &amp; high staff turnover</text>
    <text x="290" y="55" fill="#334155" font-size="9.5">• Union friction, strikes &amp; go-slow industrial actions</text>
  </g>

  <!-- 2. Market Tier Card -->
  <g transform="translate(20, 155)" filter="url(#chShadow_{seed})">
    <rect width="560" height="75" rx="6" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5"/>
    <rect width="8" height="75" rx="4" fill="#D97706"/>
    <text x="20" y="22" fill="#B45309" font-size="11" font-weight="700">2. MARKET CHALLENGES (Immediate External • Limited Control / Influence)</text>
    <text x="20" y="40" fill="#334155" font-size="9.5">• Aggressive competitor rivalry, price wars &amp; margin compression</text>
    <text x="20" y="55" fill="#334155" font-size="9.5">• Supplier shortages, raw material bottlenecks &amp; delivery delays</text>
    <text x="290" y="40" fill="#334155" font-size="9.5">• Shifts in consumer behaviour, tastes &amp; fashion trends</text>
    <text x="290" y="55" fill="#334155" font-size="9.5">• Demographic changes, psychographics &amp; cultural sensitivities</text>
  </g>

  <!-- 3. Macro Tier Card -->
  <g transform="translate(20, 240)" filter="url(#chShadow_{seed})">
    <rect width="560" height="85" rx="6" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.5"/>
    <rect width="8" height="85" rx="4" fill="#DC2626"/>
    <text x="20" y="22" fill="#B91C1C" font-size="11" font-weight="700">3. MACRO CHALLENGES (Broad External • Zero Direct Control / Must Adapt)</text>
    <text x="20" y="40" fill="#334155" font-size="9.5">• Inflation, repo interest rate hikes &amp; shrinking disposable income</text>
    <text x="20" y="55" fill="#334155" font-size="9.5">• Political instability, policy shifts &amp; international trade dumping</text>
    <text x="20" y="70" fill="#334155" font-size="9.5">• Stringent contemporary labour legislation &amp; statutory compliance</text>
    <text x="290" y="40" fill="#334155" font-size="9.5">• Unregulated micro-lending trapping workers in debt</text>
    <text x="290" y="55" fill="#334155" font-size="9.5">• Socio-economic issues: crime, corruption &amp; HIV/AIDS burden</text>
    <text x="290" y="70" fill="#334155" font-size="9.5">• Load shedding, water rationing &amp; infrastructure decay</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="335" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="250" y="350" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Strategic Response: Resolve Micro Internally | Influence Market | Adapt to Macro</text>
  <rect x="490" y="337" width="80" height="18" rx="3" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="530" y="350" text-anchor="middle" fill="#0284C7" font-size="9" font-weight="700">{seed_token}</text>
</svg>"""
    return svg


def build_demographic_radial_chart_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 5 Core Demographic Environment Factors."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_idx = rng.randint(0, 4)

    factors = [
        ("1. Increasing Diversity", "Multi-cultural workforce & consumer base", "#0284C7"),
        ("2. Changing Age Structure", "Aging demographics & youth bulge", "#0D9488"),
        ("3. Changing Households", "Single-parent & urbanized nuclear units", "#D97706"),
        ("4. Geographic Shifts", "Rural-to-urban migration & regional relocation", "#9333EA"),
        ("5. Educated / White Collar", "Demand for higher quality, digital services", "#DC2626"),
    ]

    pills_svg = []
    for i, (fname, fdesc, col) in enumerate(factors):
        x = 30 + (i % 2) * 280
        y = 120 + (i // 2) * 70
        is_hl = (i == hl_idx)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2.5" if is_hl else "1"

        pills_svg.append(f"""  <g transform="translate({x}, {y})">
    <rect width="260" height="58" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="6" height="58" rx="3" fill="{col}"/>
    <text x="16" y="20" fill="{col}" font-size="10.5" font-weight="700">{fname}</text>
    <text x="16" y="38" fill="#475569" font-size="9">{fdesc}</text>
  </g>""")

    pills_str = "\n".join(pills_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="250" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">FIVE DYNAMIC FACTORS OF THE DEMOGRAPHIC ENVIRONMENT</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Central Context Banner -->
  <rect x="20" y="65" width="560" height="36" rx="6" fill="#E0F2FE" stroke="#BAE6FD"/>
  <text x="300" y="88" text-anchor="middle" fill="#0369A1" font-size="10" font-weight="700">Demographic analysis monitors population shifts to forecast consumer demand and labour availability.</text>

  <!-- 5 Factor Cards Grid -->
{pills_str}

  <!-- Footer -->
  <rect x="20" y="300" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="315" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Businesses must adjust marketing and product design to align with demographic shifts.</text>
</svg>"""
    return svg


def build_contemporary_legislation_spectrum_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting South African Contemporary Business Legislation."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    acts = [
        ("LRA (No. 66/1995)", "Labour Relations Act: Collective bargaining, dispute resolution & CCMA", "#2563EB"),
        ("BCEA (No. 75/1997)", "Basic Conditions of Employment Act: Minimum leave, working hours & pay", "#0D9488"),
        ("EEA (No. 55/1998)", "Employment Equity Act: Redressing disadvantage & eliminating bias", "#9333EA"),
        ("CPA (No. 68/2008)", "Consumer Protection Act: Fair trading, disclosure & consumer rights", "#D97706"),
        ("NCA (No. 34/2005)", "National Credit Act: Preventing reckless lending & debt spirals", "#DC2626"),
        ("COIDA (No. 61/1997)", "Compensation for Occupational Injuries: Workplace medical cover", "#16A34A"),
    ]
    hl_idx = rng.randint(0, 5)

    cards_svg = []
    for i, (act_title, act_desc, col) in enumerate(acts):
        row = i // 2
        col_idx = i % 2
        x = 24 + col_idx * 280
        y = 70 + row * 76
        is_hl = (i == hl_idx)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, {y})">
    <rect width="268" height="64" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="6" height="64" rx="3" fill="{col}"/>
    <text x="16" y="20" fill="{col}" font-size="10" font-weight="700">{act_title}</text>
    <foreignObject x="16" y="24" width="244" height="38">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8.5px;color:#334155;line-height:1.2;padding-top:2px;">
        {act_desc}
      </div>
    </foreignObject>
  </g>"""
        cards_svg.append(card)

    cards_str = "\n".join(cards_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">CONTEMPORARY SOUTH AFRICAN BUSINESS LEGISLATION</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 6 Act Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="306" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="320" text-anchor="middle" fill="#475569" font-size="9" font-weight="600">Legal Compliance Invariant: Non-compliance risks severe statutory fines and business deregistration.</text>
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

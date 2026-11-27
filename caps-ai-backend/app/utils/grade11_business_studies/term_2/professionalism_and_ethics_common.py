"""Grade 11 Business Studies Term 2 Topic 10: Ethics and professionalism.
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
# South African Business Scenarios Bank for Ethics & Professionalism
# ---------------------------------------------------------------------------

ENTERPRISE_ETHICS_BANK: List[Dict[str, Any]] = [
    {
        "firm_name": "Sakhile Auditing & Financial Advisors Inc.",
        "industry": "Chartered Accounting & Forensic Auditing",
        "city": "Sandton, Johannesburg",
        "practitioner": "Sipho Sithole CA(SA)",
        "ethical_dilemma": "A major corporate client requests that R15 000 000 in unrecorded offshore loans be omitted from the annual audit report",
        "professional_code": "SAICA Code of Professional Conduct requiring uncompromising objectivity and integrity",
        "unethical_risk": "Issuing a fraudulent clean audit opinion in exchange for guaranteed audit fee renewals",
    },
    {
        "firm_name": "Umzamo Pharmaceuticals (Pty) Ltd",
        "industry": "Generic Medicines & Vaccine Distribution",
        "city": "Durban Harbour, KwaZulu-Natal",
        "practitioner": "Dr. Ayanda Mkhize",
        "ethical_dilemma": "Competitor shortages allow the firm to raise prices of essential chronic asthma medication by 400% in rural clinic networks",
        "professional_code": "Pharmacy Council ethical rules prohibiting exploitative rural price gouging on life-saving treatments",
        "unethical_risk": "Maximizing short-term profit margins at the direct expense of impoverished community healthcare",
    },
    {
        "firm_name": "Naledi Construction & Infrastructure Ltd",
        "industry": "Civil Engineering & Public Roadworks",
        "city": "Polokwane, Limpopo",
        "practitioner": "Kagiso Phiri PrEng",
        "ethical_dilemma": "A municipal procurement official hints that awarding a R50 000 000 bridge tender requires a 10% kickback to an offshore account",
        "professional_code": "Engineering Council of South Africa (ECSA) Code mandating strict anti-bribery and public safety standards",
        "unethical_risk": "Paying unlawful bribes and compromising bridge structural steel specifications to recover kickback costs",
    },
    {
        "firm_name": "Khula Retail Supermarkets Group",
        "industry": "National FMCG Grocery Distribution",
        "city": "Bloemfontein, Free State",
        "practitioner": "Nomvula Dlamini",
        "ethical_dilemma": "Marketing team proposes advertising non-organic canned meat with misleading labels claiming '100% Free-Range Grass-Fed Beef'",
        "professional_code": "Advertising Regulatory Board (ARB) Code and Consumer Protection Act (CPA) truth-in-advertising mandates",
        "unethical_risk": "Deceiving vulnerable shoppers and undermining fair consumer transparency",
    },
    {
        "firm_name": "Cape Eco-Tech Solutions (Pty) Ltd",
        "industry": "Industrial Waste Recycling & Water Remediation",
        "city": "Paarl, Western Cape",
        "practitioner": "Pieter van der Byl",
        "ethical_dilemma": "Factory chemical neutralization equipment malfunctions, tempting the plant manager to dump toxic effluent into the local river at night",
        "professional_code": "National Environmental Management Act (NEMA) environmental duty of care and sustainability compliance",
        "unethical_risk": "Poisoning downstream municipal agricultural water supplies to evade R250 000 emergency repair costs",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_ethics_vs_professionalism_quadrant_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting Professionalism and Ethics."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_side = rng.choice(["prof", "ethics"])

    prof_border = "#0284C7" if hl_side == "prof" else "#CBD5E1"
    prof_bg = "#EFF6FF" if hl_side == "prof" else "#FFFFFF"
    prof_sw = "2.5" if hl_side == "prof" else "1"

    eth_border = "#16A34A" if hl_side == "ethics" else "#CBD5E1"
    eth_bg = "#F0FDF4" if hl_side == "ethics" else "#FFFFFF"
    eth_sw = "2.5" if hl_side == "ethics" else "1"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">PROFESSIONALISM VS ETHICS: CORE DIMENSIONS IN BUSINESS</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Left Card: Professionalism -->
  <g transform="translate(25, 60)">
    <rect width="265" height="235" rx="6" fill="{prof_bg}" stroke="{prof_border}" stroke-width="{prof_sw}"/>
    <rect width="265" height="28" rx="6" fill="#0284C7"/>
    <text x="132" y="19" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">PROFESSIONALISM</text>
    
    <text x="14" y="48" fill="#0369A1" font-size="9" font-weight="700">• Definition &amp; Acquisition:</text>
    <text x="14" y="62" fill="#334155" font-size="8.5">Acquiring specialized knowledge, skills &amp; competence</text>
    
    <text x="14" y="86" fill="#0369A1" font-size="9" font-weight="700">• Core Focus:</text>
    <text x="14" y="100" fill="#334155" font-size="8.5">Upholding reputation, technical standards &amp; image</text>
    
    <text x="14" y="124" fill="#0369A1" font-size="9" font-weight="700">• Code Applied:</text>
    <text x="14" y="138" fill="#334155" font-size="8.5">Professional code of conduct of profession / body</text>
    
    <text x="14" y="162" fill="#0369A1" font-size="9" font-weight="700">• Visible Guidelines:</text>
    <text x="14" y="176" fill="#334155" font-size="8.5">Appearance, punctual conduct, etiquette &amp; roles</text>
    
    <text x="14" y="200" fill="#0369A1" font-size="9" font-weight="700">• Primary Benchmark:</text>
    <text x="14" y="214" fill="#334155" font-size="8.5">Competence and adherence to industry benchmarks</text>
  </g>

  <!-- Right Card: Ethics -->
  <g transform="translate(310, 60)">
    <rect width="265" height="235" rx="6" fill="{eth_bg}" stroke="{eth_border}" stroke-width="{eth_sw}"/>
    <rect width="265" height="28" rx="6" fill="#16A34A"/>
    <text x="132" y="19" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">ETHICS</text>
    
    <text x="14" y="48" fill="#15803D" font-size="9" font-weight="700">• Definition &amp; Foundation:</text>
    <text x="14" y="62" fill="#334155" font-size="8.5">Moral principles of right, wrong &amp; societal acceptability</text>
    
    <text x="14" y="86" fill="#15803D" font-size="9" font-weight="700">• Core Focus:</text>
    <text x="14" y="100" fill="#334155" font-size="8.5">Developing internal moral compass for decisions</text>
    
    <text x="14" y="124" fill="#15803D" font-size="9" font-weight="700">• Code Applied:</text>
    <text x="14" y="138" fill="#334155" font-size="8.5">Corporate Code of Ethics guiding values &amp; integrity</text>
    
    <text x="14" y="162" fill="#15803D" font-size="9" font-weight="700">• Moral Guidelines:</text>
    <text x="14" y="176" fill="#334155" font-size="8.5">Fairness, honesty, transparency &amp; human dignity</text>
    
    <text x="14" y="200" fill="#15803D" font-size="9" font-weight="700">• Primary Benchmark:</text>
    <text x="14" y="214" fill="#334155" font-size="8.5">Doing what is right, even when unmonitored</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="306" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="321" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Synthesis: Professionalism delivers technical competence; ethics ensures that competence is exercised with moral integrity.</text>
</svg>"""
    return svg


def build_three_ethical_theories_triangle_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the Three Ethical Theories in the Workplace."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_idx = rng.randint(0, 2)

    theories = [
        ("Consequentialist Theory", "Outcome / Results Based", "An action is right or wrong based entirely on its consequences: good results = morally right; bad results = wrong.", "#0284C7"),
        ("Common Good Approach", "Societal Harmony & Community Welfare", "Aligns business actions with community welfare, recognizing that ethical values reflect the society within which it operates.", "#16A34A"),
        ("Rights Approach", "Human Dignity & Moral Rights", "Upholds individual human rights, dignity, and free choice; strictly prohibits exploiting or ill-treating any human being.", "#9333EA"),
    ]

    cards = []
    for i, (t_title, t_sub, t_desc, col) in enumerate(theories):
        x = 24 + i * 185
        is_hl = (i == hl_idx)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 75)">
    <rect width="176" height="215" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="176" height="28" rx="6" fill="{col}"/>
    <text x="88" y="18" text-anchor="middle" fill="#FFFFFF" font-size="9.5" font-weight="700">{t_title}</text>
    <rect x="10" y="38" width="156" height="22" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
    <text x="88" y="52" text-anchor="middle" fill="{col}" font-size="8" font-weight="700">{t_sub}</text>
    <foreignObject x="10" y="68" width="156" height="135">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8.5px;color:#334155;line-height:1.35;padding-top:4px;">
        {t_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">THREE WORKPLACE ETHICAL THEORIES (FRAMEWORKS FOR DECISIONS)</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 3 Theory Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="298" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="313" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Decision Framework: Combining outcomes (consequences), societal welfare (common good), and respect for rights.</text>
</svg>"""
    return svg


def build_king_iv_governance_pillars_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 4 Pillars of King Code IV (TARF)."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_pillar = rng.randint(0, 3)

    pillars = [
        ("T", "Transparency", "Full, accessible disclosure of financial performance & risks without concealment", "#0284C7"),
        ("A", "Accountability", "Holding directors & officials answerable to stakeholders for decisions made", "#16A34A"),
        ("R", "Responsibility", "Legal & moral duty towards economic, social & natural environmental viability", "#D97706"),
        ("F", "Fairness", "Equitable treatment of all stakeholders without bias, nepotism, or discrimination", "#9333EA"),
    ]

    cards = []
    for i, (letter, p_title, p_desc, col) in enumerate(pillars):
        x = 24 + i * 138
        is_hl = (i == hl_pillar)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 75)">
    <rect width="130" height="195" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="130" height="28" rx="6" fill="{col}"/>
    <text x="65" y="19" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">{letter}: {p_title}</text>
    <foreignObject x="8" y="38" width="114" height="145">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px;color:#334155;line-height:1.3;padding-top:6px;text-align:center;">
        {p_desc}
      </div>
    </foreignObject>
  </g>"""
        cards.append(card)

    cards_str = "\n".join(cards)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="12" width="560" height="34" rx="6" fill="#1E293B"/>
  <text x="240" y="34" text-anchor="middle" fill="#FFFFFF" font-size="12.5" font-weight="700">KING CODE IV GOVERNANCE PILLARS: TARF PRINCIPLES</text>
  <rect x="470" y="17" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="33" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 4 Pillars -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="280" width="560" height="24" rx="4" fill="#E2E8F0"/>
  <text x="300" y="296" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">King IV Governance Outcome: Ethical culture • Good performance • Effective control • Legitimacy &amp; Trust.</text>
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
        "term": 2,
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

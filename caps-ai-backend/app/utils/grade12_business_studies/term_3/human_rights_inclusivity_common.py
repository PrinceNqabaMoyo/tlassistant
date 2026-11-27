"""Grade 12 Business Studies - Term 3 - Topic 3: Human rights inclusivity & environmental issues.
Common Scenario Bank, SVG Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Enterprise Workplace & Environmental Scenario Bank
# ---------------------------------------------------------------------------

WORKPLACE_SCENARIOS = [
    {
        "name": "Maphumulo Logistics & Freight (Pty) Ltd",
        "location": "Pinetown, KwaZulu-Natal",
        "hr_director": "Nokuthula Maphumulo",
        "workforce": "fleet of 140 long-distance truck drivers and warehouse crew",
        "diversity_context": "drivers from 5 different language groups and varied age brackets",
        "environmental_issue": "diesel exhaust emissions, used motor oil disposal, and tire recycling",
        "human_rights_issue": "confidentiality of driver medical check-ups and fair overtime remuneration",
    },
    {
        "name": "Kalahari Agro-Chemicals & Fertilizers",
        "location": "Upington, Northern Cape",
        "hr_director": "Danie Nel",
        "workforce": "220 chemical batch processors, laboratory chemists, and packaging operators",
        "diversity_context": "incorporating seasonal farm workers into permanent safety training and ABET programs",
        "environmental_issue": "run-off water filtration, hazardous chemical storage, and air quality scrubbing",
        "human_rights_issue": "providing specialized PPE and preventing forced work in toxic enclosed bays",
    },
    {
        "name": "Limpopo Platinum Smelters & Refinery",
        "location": "Burgersfort, Limpopo",
        "hr_director": "Matome Ledwaba",
        "workforce": "450 furnace technicians, gantry operators, and metallurgical engineers",
        "diversity_context": "promoting female engineers into underground shift boss roles and wheelchair access in administrative blocks",
        "environmental_issue": "heavy metal slag containment, sulfur dioxide emissions, and water table monitoring",
        "human_rights_issue": "protecting workers' right to a safe environment and electing certified health and safety representatives",
    },
    {
        "name": "Soweto Heritage Garment & Textile Works",
        "location": "Orlando West, Soweto",
        "hr_director": "Thandiwe Sithole",
        "workforce": "85 master tailors, apprentice seamstresses, and pattern cutters",
        "diversity_context": "mentorship programs where older master seamstresses train youth apprentices",
        "environmental_issue": "fabric scrap recycling, eco-friendly dye disposal, and solar power integration",
        "human_rights_issue": "equal pay for work of equal value and religious accommodation for cultural holidays",
    },
    {
        "name": "Nelson Mandela Bay Marine Canning Co.",
        "location": "Gqeberha, Eastern Cape",
        "hr_director": "Althea van Wyk",
        "workforce": "310 fish processors, quality technicians, and cold-storage handlers",
        "diversity_context": "accommodating employees living with physical disabilities in automated packaging sections",
        "environmental_issue": "organic fish waste composting, effluent treatment, and minimizing plastic packaging",
        "human_rights_issue": "access to clean drinking water, on-site health clinics, and freedom of trade union association",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders
# ---------------------------------------------------------------------------

def build_human_rights_framework_pillars_svg(
    seed: int,
    highlight_category: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the three pillars of workplace human rights:
    1. Civil & Constitutional Workplace Rights (Privacy, Dignity, Equity, Free Speech, Information, Safety)
    2. Economic & Social Rights (Fair Pay, Hours, Collective Bargaining, Clean Water, Health, ABET)
    3. Cultural & Environmental Rights (Freedom of Culture, Religious Observance, Clean Safe Environment)
    
    Dynamic seed variance modifies highlighted pillar, subtle colors, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    cats = ["civil", "economic", "cultural"]
    if not highlight_category or highlight_category.lower() not in cats:
        highlight_category = rng.choice(cats)
    highlight_category = highlight_category.lower()

    civil_active = (highlight_category == "civil")
    econ_active = (highlight_category == "economic")
    cult_active = (highlight_category == "cultural")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="hrHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="boxShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#hrHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">CONSTITUTIONAL HUMAN RIGHTS IN THE SOUTH AFRICAN WORKPLACE</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Column 1: Civil & Workplace Rights -->
  <g transform="translate(30, 80)" filter="url(#boxShadow)">
    <rect width="220" height="375" rx="8" fill="{'#EDE9FE' if civil_active else '#F8FAFC'}" stroke="{'#7C3AED' if civil_active else '#CBD5E1'}" stroke-width="{'3' if civil_active else '1.5'}"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#7C3AED"/>
    <rect x="0" y="32" width="220" height="10" fill="#7C3AED"/>
    <text x="110" y="26" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">CIVIL &amp; DIGNITY RIGHTS</text>
    <rect x="45" y="48" width="130" height="20" rx="10" fill="{'#DDD6FE' if civil_active else '#F1F5F9'}"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="{'#5B21B6' if civil_active else '#64748B'}" text-anchor="middle">{'★ ACTIVE FOCUS' if civil_active else 'BILL OF RIGHTS'}</text>

    <text x="16" y="95" font-size="11" font-weight="700" fill="#0F172A">1. Privacy:</text>
    <text x="16" y="110" font-size="10" fill="#475569">HIV/AIDS &amp; personal data secret</text>
    
    <text x="16" y="135" font-size="11" font-weight="700" fill="#0F172A">2. Respect &amp; Dignity:</text>
    <text x="16" y="150" font-size="10" fill="#475569">No degrading work; recognition</text>

    <text x="16" y="175" font-size="11" font-weight="700" fill="#0F172A">3. Equity &amp; Non-Discrimination:</text>
    <text x="16" y="190" font-size="10" fill="#475569">Equal pay for equal work; EEA</text>

    <text x="16" y="215" font-size="11" font-weight="700" fill="#0F172A">4. Freedom of Expression:</text>
    <text x="16" y="230" font-size="10" fill="#475569">Grievance box, no victimisation</text>

    <text x="16" y="255" font-size="11" font-weight="700" fill="#0F172A">5. Information Access:</text>
    <text x="16" y="270" font-size="10" fill="#475569">Labour laws, contracts, CSI details</text>

    <text x="16" y="295" font-size="11" font-weight="700" fill="#0F172A">6. Safety &amp; Protection of Life:</text>
    <text x="16" y="310" font-size="10" fill="#475569">Certified PPE, safe machinery</text>

    <line x1="15" y1="335" x2="205" y2="335" stroke="#CBD5E1" stroke-width="1"/>
    <text x="110" y="358" font-size="10" font-weight="600" fill="#6B21A8" text-anchor="middle">Enshrined in Constitution Ch. 2</text>
  </g>

  <!-- Column 2: Economic & Social Rights -->
  <g transform="translate(270, 80)" filter="url(#boxShadow)">
    <rect width="220" height="375" rx="8" fill="{'#E0F2FE' if econ_active else '#F8FAFC'}" stroke="{'#0284C7' if econ_active else '#CBD5E1'}" stroke-width="{'3' if econ_active else '1.5'}"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#0284C7"/>
    <rect x="0" y="32" width="220" height="10" fill="#0284C7"/>
    <text x="110" y="26" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">ECONOMIC &amp; SOCIAL RIGHTS</text>
    <rect x="45" y="48" width="130" height="20" rx="10" fill="{'#BAE6FD' if econ_active else '#F1F5F9'}"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="{'#0369A1' if econ_active else '#64748B'}" text-anchor="middle">{'★ ACTIVE FOCUS' if econ_active else 'LABOUR &amp; WELFARE'}</text>

    <text x="16" y="95" font-size="11" font-weight="700" fill="#0F172A">1. Freedom from Forced Labour:</text>
    <text x="16" y="110" font-size="10" fill="#475569">Right to choose work freely</text>

    <text x="16" y="135" font-size="11" font-weight="700" fill="#0F172A">2. Fair Remuneration:</text>
    <text x="16" y="150" font-size="10" fill="#475569">Living wage, overtime regulation</text>

    <text x="16" y="175" font-size="11" font-weight="700" fill="#0F172A">3. Trade Union Rights:</text>
    <text x="16" y="190" font-size="10" fill="#475569">Join union, collective strike action</text>

    <text x="16" y="215" font-size="11" font-weight="700" fill="#0F172A">4. Clean Water &amp; Sanitation:</text>
    <text x="16" y="230" font-size="10" fill="#475569">Drinkable tested water on site</text>

    <text x="16" y="255" font-size="11" font-weight="700" fill="#0F172A">5. Social Security &amp; UIF:</text>
    <text x="16" y="270" font-size="10" fill="#475569">Protection against illness/layoffs</text>

    <text x="16" y="295" font-size="11" font-weight="700" fill="#0F172A">6. Healthcare &amp; Education:</text>
    <text x="16" y="310" font-size="10" fill="#475569">On-site clinics, ABET literacy</text>

    <line x1="15" y1="335" x2="205" y2="335" stroke="#CBD5E1" stroke-width="1"/>
    <text x="110" y="358" font-size="10" font-weight="600" fill="#0369A1" text-anchor="middle">Regulated by BCEA &amp; LRA</text>
  </g>

  <!-- Column 3: Cultural & Environmental Rights -->
  <g transform="translate(510, 80)" filter="url(#boxShadow)">
    <rect width="220" height="375" rx="8" fill="{'#DCFCE7' if cult_active else '#F8FAFC'}" stroke="{'#16A34A' if cult_active else '#CBD5E1'}" stroke-width="{'3' if cult_active else '1.5'}"/>
    <rect x="0" y="0" width="220" height="42" rx="8" fill="#16A34A"/>
    <rect x="0" y="32" width="220" height="10" fill="#16A34A"/>
    <text x="110" y="26" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">CULTURE &amp; ENVIRONMENT</text>
    <rect x="45" y="48" width="130" height="20" rx="10" fill="{'#BBF7D0' if cult_active else '#F1F5F9'}"/>
    <text x="110" y="62" font-size="10" font-weight="700" fill="{'#15803D' if cult_active else '#64748B'}" text-anchor="middle">{'★ ACTIVE FOCUS' if cult_active else 'SUSTAINABILITY'}</text>

    <text x="16" y="95" font-size="11" font-weight="700" fill="#0F172A">1. Cultural Freedom:</text>
    <text x="16" y="110" font-size="10" fill="#475569">Participate in chosen cultural life</text>

    <text x="16" y="135" font-size="11" font-weight="700" fill="#0F172A">2. Religious Observance:</text>
    <text x="16" y="150" font-size="10" fill="#475569">Religious holidays &amp; prayer time</text>

    <text x="16" y="175" font-size="11" font-weight="700" fill="#0F172A">3. Canteen Accommodation:</text>
    <text x="16" y="190" font-size="10" fill="#475569">Halaal, Kosher, vegetarian meals</text>

    <text x="16" y="215" font-size="11" font-weight="700" fill="#0F172A">4. Clean Environment:</text>
    <text x="16" y="230" font-size="10" fill="#475569">Pollution minimization, 3Rs policy</text>

    <text x="16" y="255" font-size="11" font-weight="700" fill="#0F172A">5. Hazardous Waste Control:</text>
    <text x="16" y="270" font-size="10" fill="#475569">Safe chemical disposal, no dumping</text>

    <text x="16" y="295" font-size="11" font-weight="700" fill="#0F172A">6. Health &amp; Safety Reps:</text>
    <text x="16" y="310" font-size="10" fill="#475569">Inspecting hazards, COIDA logging</text>

    <line x1="15" y1="335" x2="205" y2="335" stroke="#CBD5E1" stroke-width="1"/>
    <text x="110" y="358" font-size="10" font-weight="600" fill="#15803D" text-anchor="middle">National Environmental &amp; OHSA</text>
  </g>
</svg>"""
    return svg


def build_diversity_management_wheel_svg(
    seed: int,
    highlight_spoke: Optional[str] = None,
) -> str:
    """Generates an authoritative 6-spoke circular diversity management wheel SVG:
    Spokes:
    1. Race & Cultural Inclusivity
    2. Gender Equity & Equal Pay
    3. Disability & Physical Accommodation
    4. Age Balance & Mentorship
    5. Language Diversity & Interpreters
    6. Poverty Alleviation & ABET
    
    Dynamic seed variance modifies the highlighted spoke and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    spokes = ["race", "gender", "disability", "age", "language", "poverty"]
    if not highlight_spoke or highlight_spoke.lower() not in spokes:
        highlight_spoke = rng.choice(spokes)
    highlight_spoke = highlight_spoke.lower()

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="divHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
    <filter id="hubShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#divHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">WORKPLACE DIVERSITY &amp; INCLUSIVITY MANAGEMENT ARCHITECTURE</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- 6 Diversity Sector Panels -->
  <!-- 1. Top: Gender Equity -->
  <g transform="translate(260, 75)">
    <rect width="240" height="65" rx="8" fill="{'#FCE7F3' if highlight_spoke == 'gender' else '#F8FAFC'}" stroke="{'#DB2777' if highlight_spoke == 'gender' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'gender' else '1.5'}"/>
    <text x="120" y="24" font-size="12" font-weight="700" fill="#831843" text-anchor="middle">1. GENDER EQUITY</text>
    <text x="120" y="42" font-size="10" fill="#475569" text-anchor="middle">Equal pay, female executive representation</text>
  </g>

  <!-- 2. Top-Right: Race & Culture -->
  <g transform="translate(515, 140)">
    <rect width="225" height="65" rx="8" fill="{'#EDE9FE' if highlight_spoke == 'race' else '#F8FAFC'}" stroke="{'#7C3AED' if highlight_spoke == 'race' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'race' else '1.5'}"/>
    <text x="112" y="24" font-size="12" font-weight="700" fill="#5B21B6" text-anchor="middle">2. RACE &amp; CULTURE</text>
    <text x="112" y="42" font-size="10" fill="#475569" text-anchor="middle">EEA affirmative action, cultural food</text>
  </g>

  <!-- 3. Bottom-Right: Disability -->
  <g transform="translate(515, 275)">
    <rect width="225" height="65" rx="8" fill="{'#E0F2FE' if highlight_spoke == 'disability' else '#F8FAFC'}" stroke="{'#0284C7' if highlight_spoke == 'disability' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'disability' else '1.5'}"/>
    <text x="112" y="24" font-size="12" font-weight="700" fill="#0369A1" text-anchor="middle">3. DISABILITY ACCESS</text>
    <text x="112" y="42" font-size="10" fill="#475569" text-anchor="middle">Wheelchair ramps, adapted tools</text>
  </g>

  <!-- 4. Bottom: Poverty & ABET -->
  <g transform="translate(260, 365)">
    <rect width="240" height="65" rx="8" fill="{'#FEF3C7' if highlight_spoke == 'poverty' else '#F8FAFC'}" stroke="{'#D97706' if highlight_spoke == 'poverty' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'poverty' else '1.5'}"/>
    <text x="120" y="24" font-size="12" font-weight="700" fill="#92400E" text-anchor="middle">4. POVERTY ALLEVIATION</text>
    <text x="120" y="42" font-size="10" fill="#475569" text-anchor="middle">Subsidized meals, free uniforms, ABET</text>
  </g>

  <!-- 5. Bottom-Left: Language -->
  <g transform="translate(20, 275)">
    <rect width="225" height="65" rx="8" fill="{'#CCFBF1' if highlight_spoke == 'language' else '#F8FAFC'}" stroke="{'#0D9488' if highlight_spoke == 'language' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'language' else '1.5'}"/>
    <text x="112" y="24" font-size="12" font-weight="700" fill="#115E59" text-anchor="middle">5. LANGUAGE INCLUSION</text>
    <text x="112" y="42" font-size="10" fill="#475569" text-anchor="middle">Interpreters, multi-lingual contracts</text>
  </g>

  <!-- 6. Top-Left: Age Balance -->
  <g transform="translate(20, 140)">
    <rect width="225" height="65" rx="8" fill="{'#DCFCE7' if highlight_spoke == 'age' else '#F8FAFC'}" stroke="{'#16A34A' if highlight_spoke == 'age' else '#CBD5E1'}" stroke-width="{'2.5' if highlight_spoke == 'age' else '1.5'}"/>
    <text x="112" y="24" font-size="12" font-weight="700" fill="#166534" text-anchor="middle">6. AGE &amp; MENTORSHIP</text>
    <text x="112" y="42" font-size="10" fill="#475569" text-anchor="middle">Senior mentors, BCEA youth bounds</text>
  </g>

  <!-- Central Hub Circle -->
  <circle cx="380" cy="250" r="72" fill="#1E293B" stroke="#0284C7" stroke-width="3" filter="url(#hubShadow)"/>
  <text x="380" y="240" font-size="13" font-weight="700" fill="#FFFFFF" text-anchor="middle">BUSINESS</text>
  <text x="380" y="258" font-size="13" font-weight="700" fill="#38BDF8" text-anchor="middle">BENEFITS</text>
  <text x="380" y="275" font-size="9" fill="#94A3B8" text-anchor="middle">Innovation &amp; Morale</text>

  <!-- Connecting Spoke Lines -->
  <line x1="380" y1="178" x2="380" y2="140" stroke="#0284C7" stroke-width="2"/>
  <line x1="440" y1="210" x2="515" y2="175" stroke="#0284C7" stroke-width="2"/>
  <line x1="440" y1="290" x2="515" y2="305" stroke="#0284C7" stroke-width="2"/>
  <line x1="380" y1="322" x2="380" y2="365" stroke="#0284C7" stroke-width="2"/>
  <line x1="320" y1="290" x2="245" y2="305" stroke="#0284C7" stroke-width="2"/>
  <line x1="320" y1="210" x2="245" y2="175" stroke="#0284C7" stroke-width="2"/>

  <!-- Footer Banner -->
  <rect x="180" y="445" width="400" height="24" rx="4" fill="#F1F5F9"/>
  <text x="380" y="461" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Inclusivity drives diverse market cultivation and employee loyalty</text>
</svg>"""
    return svg


def build_environmental_sustainability_hierarchy_svg(
    seed: int,
    highlight_tier: Optional[int] = None,
) -> str:
    """Generates an inverted pyramid SVG illustrating the 5-tier Waste & Environmental Management Hierarchy:
    1. Prevention & Source Reduction (Top Priority / Green)
    2. Reuse & Repurposing
    3. Recycling & Composting
    4. Energy Recovery & Incineration
    5. Safe Disposal & Controlled Landfill (Last Resort / Red)
    
    Dynamic seed variance modifies highlighted tier and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    if highlight_tier is None or highlight_tier not in [1, 2, 3, 4, 5]:
        highlight_tier = rng.choice([1, 2, 3, 4, 5])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <linearGradient id="envHeader" x1="0" y1="0" x2="1" y2="0">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="720" height="48" rx="8" fill="url(#envHeader)"/>
  <text x="35" y="44" font-size="16" font-weight="700" fill="#FFFFFF">ENVIRONMENTAL SUSTAINABILITY: WASTE MANAGEMENT HIERARCHY</text>
  <rect x="580" y="24" width="145" height="26" rx="13" fill="#334155"/>
  <text x="652" y="41" font-size="11" font-weight="600" fill="#38BDF8" text-anchor="middle">Ref: #{ref_num:04d}</text>

  <!-- Tier 1: Prevention / Reduction (Widest, Top, Most Desirable) -->
  <polygon points="120,80 640,80 590,140 170,140" fill="{'#86EFAC' if highlight_tier == 1 else '#DCFCE7'}" stroke="#16A34A" stroke-width="{'3' if highlight_tier == 1 else '1.5'}"/>
  <text x="380" y="105" font-size="13" font-weight="700" fill="#14532D" text-anchor="middle">1. REDUCE &amp; PREVENT (TOP PRIORITY)</text>
  <text x="380" y="125" font-size="11" fill="#166534" text-anchor="middle">Cleaner production tech, eliminate single-use plastics, green inputs</text>

  <!-- Tier 2: Reuse -->
  <polygon points="170,145 590,145 540,205 220,205" fill="{'#BAE6FD' if highlight_tier == 2 else '#E0F2FE'}" stroke="#0284C7" stroke-width="{'3' if highlight_tier == 2 else '1.5'}"/>
  <text x="380" y="170" font-size="13" font-weight="700" fill="#0C4A6E" text-anchor="middle">2. REUSE</text>
  <text x="380" y="190" font-size="11" fill="#0369A1" text-anchor="middle">Repurpose containers, pallet exchanges, closed-loop water systems</text>

  <!-- Tier 3: Recycle -->
  <polygon points="220,210 540,210 490,270 270,270" fill="{'#FDE68A' if highlight_tier == 3 else '#FEF3C7'}" stroke="#D97706" stroke-width="{'3' if highlight_tier == 3 else '1.5'}"/>
  <text x="380" y="235" font-size="13" font-weight="700" fill="#78350F" text-anchor="middle">3. RECYCLE &amp; COMPOST</text>
  <text x="380" y="255" font-size="11" fill="#92400E" text-anchor="middle">Paper/metal separation, organic scrap composting, circular economy</text>

  <!-- Tier 4: Energy Recovery -->
  <polygon points="270,275 490,275 440,335 320,335" fill="{'#FED7AA' if highlight_tier == 4 else '#FFEDD5'}" stroke="#EA580C" stroke-width="{'3' if highlight_tier == 4 else '1.5'}"/>
  <text x="380" y="300" font-size="13" font-weight="700" fill="#7C2D12" text-anchor="middle">4. ENERGY RECOVERY</text>
  <text x="380" y="320" font-size="11" fill="#9A3412" text-anchor="middle">Biomass conversion, heat capture, co-generation</text>

  <!-- Tier 5: Safe Disposal (Narrowest, Bottom, Least Desirable) -->
  <polygon points="320,340 440,340 380,410" fill="{'#FECACA' if highlight_tier == 5 else '#FEE2E2'}" stroke="#DC2626" stroke-width="{'3' if highlight_tier == 5 else '1.5'}"/>
  <text x="380" y="365" font-size="11" font-weight="700" fill="#7F1D1D" text-anchor="middle">5. SAFE DISPOSAL</text>
  <text x="380" y="385" font-size="9" fill="#991B1B" text-anchor="middle">No toxic dumping</text>

  <!-- Left Arrow Guide -->
  <line x1="80" y1="80" x2="80" y2="400" stroke="#475569" stroke-width="2"/>
  <polygon points="80,75 75,90 85,90" fill="#475569"/>
  <text x="65" y="240" font-size="11" font-weight="700" fill="#0F172A" transform="rotate(-90 65 240)" text-anchor="middle">MOST DESIRABLE → LEAST DESIRABLE</text>

  <!-- Legend / Law Marker -->
  <rect x="150" y="435" width="460" height="28" rx="6" fill="#F1F5F9"/>
  <text x="380" y="453" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">National Environmental Management Act (NEMA) &amp; Waste Act Compliance</text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory Helper
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    title: str,
    question_text: str,
    options: List[str],
    correct_idx: int,
    explanation: str,
    hints: List[str],
    marking_schema: List[Dict[str, Any]],
    misconception_tags: List[str],
    diagram_spec: Optional[Dict[str, Any]] = None,
    term: int = 3,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    blooms_taxonomy: str = "Applying",
) -> Dict[str, Any]:
    """Helper factory for 6-pillar compliant question payloads."""
    correct_answer = options[correct_idx]

    if not hints or len(hints) < 3:
        hints = [
            f"Recall the statutory principles governing {title}.",
            "Assess whether the issue relates to constitutional rights, diversity accommodation, or environmental protection.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ]

    return {
        "subskill_id": subskill_id,
        "title": title,
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_answer,
        "correct_idx": correct_idx,
        "explanation": explanation,
        "hints": hints,
        "marking_schema": marking_schema,
        "misconception_tags": misconception_tags,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "blooms_taxonomy": blooms_taxonomy,
        "mode": f"elementary_{subskill_id}",
        "diagram_spec": diagram_spec,
    }

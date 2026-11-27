"""Grade 12 Business Studies - Term 1 - Topic 4: Macro environment Business strategies.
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
# South African Strategic Enterprise Scenario Bank
# ---------------------------------------------------------------------------

STRATEGIC_SCENARIOS = [
    {
        "name": "Khanyisa Solar Tech (Pty) Ltd",
        "location": "Polokwane, Limpopo",
        "ceo": "Kagiso Matlala",
        "industry": "Commercial Solar Power & Battery Storage Solutions",
        "core_product": "Hybrid inverters and lithium iron phosphate energy packs",
        "market_position": "Growing regional player facing competition from cheap imports",
        "supplier_issue": "Exclusive lithium battery cell suppliers in East Asia raising prices by 25%",
        "buyer_issue": "Mining consortiums demanding 20% volume rebates",
        "macro_driver": "National grid load shedding and green energy tax incentives",
    },
    {
        "name": "Bambanani Milling & Agro-Processors",
        "location": "Bethlehem, Free State",
        "ceo": "Johan van der Merwe",
        "industry": "Maize, Wheat & Grain Value-Added Processing",
        "core_product": "Fortified maize meal, baking flour, and animal feed pellets",
        "market_position": "Dominant provincial food processor seeking national supermarket shelf space",
        "supplier_issue": "Commercial grain farmers forming agricultural cooperatives to fix grain spot prices",
        "buyer_issue": "Large national supermarket chains enforcing strict 60-day payment terms",
        "macro_driver": "Severe drought cycles, diesel transport inflation, and wheat import tariffs",
    },
    {
        "name": "Mzansi Express Courier & Logistics",
        "location": "Germiston, Gauteng",
        "ceo": "Sipho Sithole",
        "industry": "Last-Mile E-Commerce Parcel Delivery",
        "core_product": "On-demand courier services and automated locker collection hubs",
        "market_position": "Rapidly expanding urban logistics network contending with global courier rivals",
        "supplier_issue": "Commercial van manufacturers facing vehicle assembly backlogs",
        "buyer_issue": "Online shoppers sensitive to delivery fee surcharges",
        "macro_driver": "Surging domestic e-commerce adoption and high fuel price volatility",
    },
    {
        "name": "Ubuhle Natural Skincare & Cosmetics",
        "location": "Durban, KwaZulu-Natal",
        "ceo": "Nomvula Zungu",
        "industry": "Organic Cosmetics & Botanical Toiletries",
        "core_product": "Cold-pressed marula oil, rooibos body lotions, and mineral sunscreens",
        "market_position": "Boutique brand transitioning into nationwide pharmaceutical retail chains",
        "supplier_issue": "Indigenous wild-harvest harvesters facing seasonal climate variations",
        "buyer_issue": "Retail pharmacy chains demanding consignment stock arrangements",
        "macro_driver": "Consumer preference shift towards vegan, cruelty-free, and chemical-free products",
    },
    {
        "name": "Table Bay Craft Breweries & Beverages",
        "location": "Woodstock, Cape Town",
        "ceo": "Graeme de Villiers",
        "industry": "Artisanal Beverages & Non-Alcoholic Botanicals",
        "core_product": "Craft beers, botanical ciders, and zero-sugar sparkling tonic waters",
        "market_position": "Independent premium beverage producer competing against multinational conglomerates",
        "supplier_issue": "Limited local malting barley crop yields and scarce imported specialty hops",
        "buyer_issue": "Hospitality restaurant venues demanding exclusivity discounts",
        "macro_driver": "Liquor licensing red tape, excise tax increases, and wellness-conscious lifestyle trends",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders
# ---------------------------------------------------------------------------

def build_porters_five_forces_model_svg(
    seed: int,
    highlight_force: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating Michael Porter's Five Forces Model:
    1. Bargaining Power of Suppliers (Top)
    2. Bargaining Power of Buyers (Bottom)
    3. Threat of New Entrants / Barriers to Entry (Left)
    4. Threat of Substitute Products (Right)
    5. Competitive Rivalry Among Existing Competitors (Center)
    
    Dynamic seed variance modifies the highlighted force, subtle accents, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    forces = ["suppliers", "buyers", "entrants", "substitutes", "rivalry"]
    if not highlight_force or highlight_force.lower() not in forces:
        highlight_force = rng.choice(forces)
    highlight_force = highlight_force.lower()

    sup_active = (highlight_force == "suppliers")
    buy_active = (highlight_force == "buyers")
    ent_active = (highlight_force == "entrants")
    sub_active = (highlight_force == "substitutes")
    riv_active = (highlight_force == "rivalry")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-p5f" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
    <marker id="arrow-down" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/>
    </marker>
    <marker id="arrow-up" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/>
    </marker>
    <marker id="arrow-right" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/>
    </marker>
    <marker id="arrow-left" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 z" fill="#475569"/>
    </marker>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">PORTER'S FIVE FORCES INDUSTRIAL ANALYSIS MODEL</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | MARKET ENVIRONMENT SCAN</text>

  <!-- 1. Top: Bargaining Power of Suppliers -->
  <rect x="250" y="65" width="260" height="70" rx="8" fill="{'#FEF3C7' if sup_active else '#FFFFFF'}" stroke="{'#D97706' if sup_active else '#CBD5E1'}" stroke-width="{'3' if sup_active else '1.5'}" filter="url(#shadow-p5f)"/>
  <text x="380" y="90" font-size="13" font-weight="700" fill="{'#92400E' if sup_active else '#1E293B'}" text-anchor="middle">POWER OF SUPPLIERS</text>
  <text x="380" y="108" font-size="11" fill="#475569" text-anchor="middle">Input scarcity, supplier concentration,</text>
  <text x="380" y="123" font-size="11" fill="#475569" text-anchor="middle">uniqueness &amp; switching costs</text>

  <!-- Arrow Top to Center -->
  <line x1="380" y1="135" x2="380" y2="175" stroke="#475569" stroke-width="2" marker-end="url(#arrow-down)"/>

  <!-- 2. Left: Threat of New Entrants -->
  <rect x="30" y="185" width="210" height="90" rx="8" fill="{'#DCFCE7' if ent_active else '#FFFFFF'}" stroke="{'#16A34A' if ent_active else '#CBD5E1'}" stroke-width="{'3' if ent_active else '1.5'}" filter="url(#shadow-p5f)"/>
  <text x="135" y="210" font-size="13" font-weight="700" fill="{'#14532D' if ent_active else '#1E293B'}" text-anchor="middle">THREAT OF NEW ENTRANTS</text>
  <text x="135" y="230" font-size="11" fill="#475569" text-anchor="middle">Barriers to entry, start-up capital,</text>
  <text x="135" y="247" font-size="11" fill="#475569" text-anchor="middle">licensing, patents &amp; economies of scale</text>

  <!-- Arrow Left to Center -->
  <line x1="240" y1="230" x2="270" y2="230" stroke="#475569" stroke-width="2" marker-end="url(#arrow-right)"/>

  <!-- 3. Center: Competitive Rivalry Among Existing Competitors -->
  <rect x="280" y="175" width="200" height="110" rx="10" fill="{'#FEE2E2' if riv_active else '#F8FAFC'}" stroke="{'#DC2626' if riv_active else '#64748B'}" stroke-width="{'3.5' if riv_active else '2'}" filter="url(#shadow-p5f)"/>
  <text x="380" y="205" font-size="13" font-weight="700" fill="{'#991B1B' if riv_active else '#0F172A'}" text-anchor="middle">COMPETITIVE RIVALRY</text>
  <text x="380" y="224" font-size="12" font-weight="600" fill="{'#DC2626' if riv_active else '#334155'}" text-anchor="middle">AMONG EXISTING FIRMS</text>
  <text x="380" y="245" font-size="10" fill="#64748B" text-anchor="middle">Number of rivals, price wars,</text>
  <text x="380" y="260" font-size="10" fill="#64748B" text-anchor="middle">differentiation &amp; market growth</text>

  <!-- 4. Right: Threat of Substitutes -->
  <rect x="520" y="185" width="210" height="90" rx="8" fill="{'#E0F2FE' if sub_active else '#FFFFFF'}" stroke="{'#0284C7' if sub_active else '#CBD5E1'}" stroke-width="{'3' if sub_active else '1.5'}" filter="url(#shadow-p5f)"/>
  <text x="625" y="210" font-size="13" font-weight="700" fill="{'#0C4A6E' if sub_active else '#1E293B'}" text-anchor="middle">THREAT OF SUBSTITUTES</text>
  <text x="625" y="230" font-size="11" fill="#475569" text-anchor="middle">Availability of cheaper alternatives,</text>
  <text x="625" y="247" font-size="11" fill="#475569" text-anchor="middle">relative price &amp; performance trade-off</text>

  <!-- Arrow Right to Center -->
  <line x1="520" y1="230" x2="490" y2="230" stroke="#475569" stroke-width="2" marker-end="url(#arrow-left)"/>

  <!-- Arrow Bottom to Center -->
  <line x1="380" y1="325" x2="380" y2="295" stroke="#475569" stroke-width="2" marker-end="url(#arrow-up)"/>

  <!-- 5. Bottom: Bargaining Power of Buyers -->
  <rect x="250" y="325" width="260" height="70" rx="8" fill="{'#F3E8FF' if buy_active else '#FFFFFF'}" stroke="{'#9333EA' if buy_active else '#CBD5E1'}" stroke-width="{'3' if buy_active else '1.5'}" filter="url(#shadow-p5f)"/>
  <text x="380" y="350" font-size="13" font-weight="700" fill="{'#6B21A8' if buy_active else '#1E293B'}" text-anchor="middle">POWER OF BUYERS</text>
  <text x="380" y="368" font-size="11" fill="#475569" text-anchor="middle">Buyer volume, price sensitivity,</text>
  <text x="380" y="383" font-size="11" fill="#475569" text-anchor="middle">ability to switch &amp; information access</text>

  <!-- Footer / Analytical Note -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Strategic Objective: Shape industry forces in the enterprise's favour through integration, intensive, or diversification strategies</text>
</svg>"""
    return svg


def build_pestle_macro_hexagonal_matrix_svg(
    seed: int,
    highlight_factor: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the six PESTLE Macro-Environmental Factors:
    P - Political
    E - Economic
    S - Social
    T - Technological
    L - Legal
    E - Environmental
    
    Dynamic seed variance modifies highlighted factor, subtitle accents, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    factors = ["political", "economic", "social", "technological", "legal", "environmental"]
    if not highlight_factor or highlight_factor.lower() not in factors:
        highlight_factor = rng.choice(factors)
    highlight_factor = highlight_factor.lower()

    pol_active = (highlight_factor == "political")
    eco_active = (highlight_factor == "economic")
    soc_active = (highlight_factor == "social")
    tec_active = (highlight_factor == "technological")
    leg_active = (highlight_factor == "legal")
    env_active = (highlight_factor == "environmental")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-pestle" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">PESTLE MACRO-ENVIRONMENTAL ANALYSIS MATRIX</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | EXTERNAL CHALLENGE AUDIT</text>

  <!-- Row 1: P, E, S -->
  <!-- 1. Political -->
  <rect x="30" y="70" width="220" height="155" rx="8" fill="{'#FEF3C7' if pol_active else '#FFFFFF'}" stroke="{'#D97706' if pol_active else '#CBD5E1'}" stroke-width="{'3' if pol_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="45" y="85" width="30" height="30" rx="6" fill="#F59E0B"/>
  <text x="60" y="106" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">P</text>
  <text x="85" y="105" font-size="14" font-weight="700" fill="#92400E">POLITICAL</text>
  <text x="45" y="135" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="45" y="152" font-size="10" fill="#475569">• Trade agreements &amp; tariffs</text>
  <text x="45" y="167" font-size="10" fill="#475569">• Competition Commission rules</text>
  <text x="45" y="187" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="45" y="204" font-size="10" fill="#166534">• Favourable treaties &amp; lobbying</text>

  <!-- 2. Economic -->
  <rect x="270" y="70" width="220" height="155" rx="8" fill="{'#E0F2FE' if eco_active else '#FFFFFF'}" stroke="{'#0284C7' if eco_active else '#CBD5E1'}" stroke-width="{'3' if eco_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="285" y="85" width="30" height="30" rx="6" fill="#0284C7"/>
  <text x="300" y="106" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">E</text>
  <text x="325" y="105" font-size="14" font-weight="700" fill="#0C4A6E">ECONOMIC</text>
  <text x="285" y="135" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="285" y="152" font-size="10" fill="#475569">• High inflation &amp; prime repo rates</text>
  <text x="285" y="167" font-size="10" fill="#475569">• Rand foreign exchange volatility</text>
  <text x="285" y="187" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="285" y="204" font-size="10" fill="#166534">• Truncate margins &amp; hedge forex</text>

  <!-- 3. Social -->
  <rect x="510" y="70" width="220" height="155" rx="8" fill="{'#FCE7F3' if soc_active else '#FFFFFF'}" stroke="{'#DB2777' if soc_active else '#CBD5E1'}" stroke-width="{'3' if soc_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="525" y="85" width="30" height="30" rx="6" fill="#DB2777"/>
  <text x="540" y="106" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">S</text>
  <text x="565" y="105" font-size="14" font-weight="700" fill="#9D174D">SOCIAL</text>
  <text x="525" y="135" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="525" y="152" font-size="10" fill="#475569">• High poverty &amp; unemployment</text>
  <text x="525" y="167" font-size="10" fill="#475569">• Crime impacting trading hours</text>
  <text x="525" y="187" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="525" y="204" font-size="10" fill="#166534">• Affordable substitutes &amp; CPF link</text>

  <!-- Row 2: T, L, E -->
  <!-- 4. Technological -->
  <rect x="30" y="245" width="220" height="155" rx="8" fill="{'#EDE9FE' if tec_active else '#FFFFFF'}" stroke="{'#7C3AED' if tec_active else '#CBD5E1'}" stroke-width="{'3' if tec_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="45" y="260" width="30" height="30" rx="6" fill="#7C3AED"/>
  <text x="60" y="281" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">T</text>
  <text x="85" y="280" font-size="14" font-weight="700" fill="#5B21B6">TECHNOLOGICAL</text>
  <text x="45" y="310" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="45" y="327" font-size="10" fill="#475569">• Rapid obsolescence &amp; automation</text>
  <text x="45" y="342" font-size="10" fill="#475569">• Staff skills gap in e-commerce</text>
  <text x="45" y="362" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="45" y="379" font-size="10" fill="#166534">• Staff training &amp; e-commerce setup</text>

  <!-- 5. Legal -->
  <rect x="270" y="245" width="220" height="155" rx="8" fill="{'#FEF2F2' if leg_active else '#FFFFFF'}" stroke="{'#EF4444' if leg_active else '#CBD5E1'}" stroke-width="{'3' if leg_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="285" y="260" width="30" height="30" rx="6" fill="#EF4444"/>
  <text x="300" y="281" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">L</text>
  <text x="325" y="280" font-size="14" font-weight="700" fill="#991B1B">LEGAL</text>
  <text x="285" y="310" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="285" y="327" font-size="10" fill="#475569">• CPA, BCEA, OHSA &amp; COIDA laws</text>
  <text x="285" y="342" font-size="10" fill="#475569">• Lengthy, costly patent licensing</text>
  <text x="285" y="362" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="285" y="379" font-size="10" fill="#166534">• Legal audits &amp; full compliance</text>

  <!-- 6. Environmental -->
  <rect x="510" y="245" width="220" height="155" rx="8" fill="{'#DCFCE7' if env_active else '#FFFFFF'}" stroke="{'#16A34A' if env_active else '#CBD5E1'}" stroke-width="{'3' if env_active else '1.5'}" filter="url(#shadow-pestle)"/>
  <rect x="525" y="260" width="30" height="30" rx="6" fill="#16A34A"/>
  <text x="540" y="281" font-size="16" font-weight="800" fill="#FFFFFF" text-anchor="middle">E</text>
  <text x="565" y="280" font-size="14" font-weight="700" fill="#14532D">ENVIRONMENTAL</text>
  <text x="525" y="310" font-size="11" font-weight="600" fill="#1E293B">Challenges:</text>
  <text x="525" y="327" font-size="10" fill="#475569">• Climate change &amp; clean air laws</text>
  <text x="525" y="342" font-size="10" fill="#475569">• Costly toxic waste disposal</text>
  <text x="525" y="362" font-size="11" font-weight="600" fill="#166534">Recommendation:</text>
  <text x="525" y="379" font-size="10" fill="#166534">• Green tech, recycling &amp; solar</text>

  <!-- Footer -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Strategic Response: Turn external macro challenges into competitive opportunities via targeted business strategies</text>
</svg>"""
    return svg


def build_strategic_management_grand_matrix_svg(
    seed: int,
    highlight_family: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the Four Core Business Strategy Types:
    1. Integration Strategies (Forward, Backward, Horizontal)
    2. Intensive Strategies (Market Penetration, Market Development, Product Development)
    3. Diversification Strategies (Concentric, Horizontal, Conglomerate)
    4. Defensive Strategies (Divestiture, Retrenchment, Liquidation)
    
    Dynamic seed variance modifies the highlighted family, layout accents, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    fams = ["integration", "intensive", "diversification", "defensive"]
    if not highlight_family or highlight_family.lower() not in fams:
        highlight_family = rng.choice(fams)
    highlight_family = highlight_family.lower()

    int_active = (highlight_family == "integration")
    its_active = (highlight_family == "intensive")
    div_active = (highlight_family == "diversification")
    def_active = (highlight_family == "defensive")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-strat" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">GRAND BUSINESS STRATEGY FORMULATION TAXONOMY</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | STRATEGIC MANAGEMENT</text>

  <!-- Pillar 1: Integration Strategies -->
  <rect x="30" y="70" width="165" height="330" rx="8" fill="{'#FEF3C7' if int_active else '#FFFFFF'}" stroke="{'#D97706' if int_active else '#CBD5E1'}" stroke-width="{'3' if int_active else '1.5'}" filter="url(#shadow-strat)"/>
  <rect x="40" y="80" width="145" height="36" rx="6" fill="#F59E0B"/>
  <text x="112" y="103" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">1. INTEGRATION</text>
  <text x="112" y="130" font-size="11" font-weight="600" fill="#92400E" text-anchor="middle">Supply Chain Control</text>
  
  <rect x="42" y="145" width="141" height="65" rx="5" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="112" y="163" font-size="11" font-weight="700" fill="#B45309" text-anchor="middle">Forward Vertical</text>
  <text x="112" y="180" font-size="9" fill="#78350F" text-anchor="middle">Takes over distributors</text>
  <text x="112" y="195" font-size="9" fill="#78350F" text-anchor="middle">down supply chain</text>

  <rect x="42" y="220" width="141" height="65" rx="5" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="112" y="238" font-size="11" font-weight="700" fill="#B45309" text-anchor="middle">Backward Vertical</text>
  <text x="112" y="255" font-size="9" fill="#78350F" text-anchor="middle">Takes over suppliers</text>
  <text x="112" y="270" font-size="9" fill="#78350F" text-anchor="middle">up supply chain</text>

  <rect x="42" y="295" width="141" height="65" rx="5" fill="#FFFBEB" stroke="#FDE68A"/>
  <text x="112" y="313" font-size="11" font-weight="700" fill="#B45309" text-anchor="middle">Horizontal</text>
  <text x="112" y="330" font-size="9" fill="#78350F" text-anchor="middle">Merges with competitors</text>
  <text x="112" y="345" font-size="9" fill="#78350F" text-anchor="middle">at same industry stage</text>

  <!-- Pillar 2: Intensive Strategies -->
  <rect x="210" y="70" width="165" height="330" rx="8" fill="{'#E0F2FE' if its_active else '#FFFFFF'}" stroke="{'#0284C7' if its_active else '#CBD5E1'}" stroke-width="{'3' if its_active else '1.5'}" filter="url(#shadow-strat)"/>
  <rect x="220" y="80" width="145" height="36" rx="6" fill="#0284C7"/>
  <text x="292" y="103" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">2. INTENSIVE</text>
  <text x="292" y="130" font-size="11" font-weight="600" fill="#0C4A6E" text-anchor="middle">Rigorous Market Growth</text>

  <rect x="222" y="145" width="141" height="65" rx="5" fill="#F0F9FF" stroke="#BAE6FD"/>
  <text x="292" y="163" font-size="11" font-weight="700" fill="#0369A1" text-anchor="middle">Market Penetration</text>
  <text x="292" y="180" font-size="9" fill="#075985" text-anchor="middle">Existing products in</text>
  <text x="292" y="195" font-size="9" fill="#075985" text-anchor="middle">existing markets</text>

  <rect x="222" y="220" width="141" height="65" rx="5" fill="#F0F9FF" stroke="#BAE6FD"/>
  <text x="292" y="238" font-size="11" font-weight="700" fill="#0369A1" text-anchor="middle">Market Development</text>
  <text x="292" y="255" font-size="9" fill="#075985" text-anchor="middle">Existing products into</text>
  <text x="292" y="270" font-size="9" fill="#075985" text-anchor="middle">new geographical areas</text>

  <rect x="222" y="295" width="141" height="65" rx="5" fill="#F0F9FF" stroke="#BAE6FD"/>
  <text x="292" y="313" font-size="11" font-weight="700" fill="#0369A1" text-anchor="middle">Product Development</text>
  <text x="292" y="330" font-size="9" fill="#075985" text-anchor="middle">New products into</text>
  <text x="292" y="345" font-size="9" fill="#075985" text-anchor="middle">existing markets</text>

  <!-- Pillar 3: Diversification Strategies -->
  <rect x="390" y="70" width="165" height="330" rx="8" fill="{'#DCFCE7' if div_active else '#FFFFFF'}" stroke="{'#16A34A' if div_active else '#CBD5E1'}" stroke-width="{'3' if div_active else '1.5'}" filter="url(#shadow-strat)"/>
  <rect x="400" y="80" width="145" height="36" rx="6" fill="#16A34A"/>
  <text x="472" y="103" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">3. DIVERSIFICATION</text>
  <text x="472" y="130" font-size="11" font-weight="600" fill="#14532D" text-anchor="middle">Product Range Expansion</text>

  <rect x="402" y="145" width="141" height="65" rx="5" fill="#F0FDF4" stroke="#BBF7D0"/>
  <text x="472" y="163" font-size="11" font-weight="700" fill="#15803D" text-anchor="middle">Concentric</text>
  <text x="472" y="180" font-size="9" fill="#166534" text-anchor="middle">Related products</text>
  <text x="472" y="195" font-size="9" fill="#166534" text-anchor="middle">for new customers</text>

  <rect x="402" y="220" width="141" height="65" rx="5" fill="#F0FDF4" stroke="#BBF7D0"/>
  <text x="472" y="238" font-size="11" font-weight="700" fill="#15803D" text-anchor="middle">Horizontal</text>
  <text x="472" y="255" font-size="9" fill="#166534" text-anchor="middle">Unrelated products</text>
  <text x="472" y="270" font-size="9" fill="#166534" text-anchor="middle">for existing customers</text>

  <rect x="402" y="295" width="141" height="65" rx="5" fill="#F0FDF4" stroke="#BBF7D0"/>
  <text x="472" y="313" font-size="11" font-weight="700" fill="#15803D" text-anchor="middle">Conglomerate</text>
  <text x="472" y="330" font-size="9" fill="#166534" text-anchor="middle">Unrelated products</text>
  <text x="472" y="345" font-size="9" fill="#166534" text-anchor="middle">for new customers</text>

  <!-- Pillar 4: Defensive Strategies -->
  <rect x="570" y="70" width="160" height="330" rx="8" fill="{'#FEE2E2' if def_active else '#FFFFFF'}" stroke="{'#DC2626' if def_active else '#CBD5E1'}" stroke-width="{'3' if def_active else '1.5'}" filter="url(#shadow-strat)"/>
  <rect x="580" y="80" width="140" height="36" rx="6" fill="#DC2626"/>
  <text x="650" y="103" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">4. DEFENSIVE</text>
  <text x="650" y="130" font-size="11" font-weight="600" fill="#7F1D1D" text-anchor="middle">Financial Survival</text>

  <rect x="582" y="145" width="136" height="65" rx="5" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="650" y="163" font-size="11" font-weight="700" fill="#B91C1C" text-anchor="middle">Divestiture</text>
  <text x="650" y="180" font-size="9" fill="#991B1B" text-anchor="middle">Selling unprofitable</text>
  <text x="650" y="195" font-size="9" fill="#991B1B" text-anchor="middle">assets / divisions</text>

  <rect x="582" y="220" width="136" height="65" rx="5" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="650" y="238" font-size="11" font-weight="700" fill="#B91C1C" text-anchor="middle">Retrenchment</text>
  <text x="650" y="255" font-size="9" fill="#991B1B" text-anchor="middle">Terminating contracts for</text>
  <text x="650" y="270" font-size="9" fill="#991B1B" text-anchor="middle">operational cost cut</text>

  <rect x="582" y="295" width="136" height="65" rx="5" fill="#FEF2F2" stroke="#FECACA"/>
  <text x="650" y="313" font-size="11" font-weight="700" fill="#B91C1C" text-anchor="middle">Liquidation</text>
  <text x="650" y="330" font-size="9" fill="#991B1B" text-anchor="middle">Selling ALL assets to</text>
  <text x="650" y="345" font-size="9" fill="#991B1B" text-anchor="middle">settle creditor debt</text>

  <!-- Footer -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Strategy Evaluation: Examine bases → Measure actual performance vs benchmarks → Take corrective action</text>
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
    term: int = 1,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    blooms_taxonomy: str = "Applying",
) -> Dict[str, Any]:
    """Helper factory for 6-pillar compliant question payloads."""
    correct_answer = options[correct_idx]

    if not hints or len(hints) < 3:
        hints = [
            f"Recall the strategic management principles governing {title}.",
            "Assess whether the scenario requires environmental scanning, strategy formulation, or strategy evaluation.",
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

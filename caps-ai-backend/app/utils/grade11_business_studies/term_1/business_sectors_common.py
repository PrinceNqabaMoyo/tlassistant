"""Grade 11 Business Studies Term 1 Topic 5: Business sectors.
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
# South African Business Scenarios Bank for Business Sectors
# ---------------------------------------------------------------------------

ENTERPRISE_SECTORS_BANK: List[Dict[str, Any]] = [
    {
        "primary_name": "Mpumalanga Timber Plantations",
        "primary_city": "Sabie, Mpumalanga",
        "primary_act": "Growing, cultivating, and harvesting pine and eucalyptus timber logs.",
        "secondary_name": "Highveld Board & Furniture Manufacturers",
        "secondary_city": "Witbank, Mpumalanga",
        "secondary_act": "Processing raw timber logs into engineered chipboard and school desks.",
        "tertiary_name": "National School & Office Supplies Retailers",
        "tertiary_city": "Midrand, Gauteng",
        "tertiary_act": "Marketing, warehousing, financing, and transporting finished desks to schools.",
    },
    {
        "primary_name": "Richards Bay Bauxite & Mineral Sands",
        "primary_city": "Richards Bay, KwaZulu-Natal",
        "primary_act": "Extracting heavy mineral titanium and bauxite ore from coastal dunes.",
        "secondary_name": "Natal Metal Smelters & Rolling Mills",
        "secondary_city": "Pietermaritzburg, KwaZulu-Natal",
        "secondary_act": "Smelting alumina into structural metal sheeting and industrial extrusion rods.",
        "tertiary_name": "African Building Supplies & Freight Logistics",
        "tertiary_city": "Durban, KwaZulu-Natal",
        "tertiary_act": "Insuring, shipping, and retailing building materials to construction firms.",
    },
    {
        "primary_name": "Karoo Wool & Mohair Co-op",
        "primary_city": "Graaff-Reinet, Eastern Cape",
        "primary_act": "Breeding Merino sheep, shearing fleeces, and grading raw wool bales.",
        "secondary_name": "Gqeberha Textile & Worsted Mills",
        "secondary_city": "Gqeberha, Eastern Cape",
        "secondary_act": "Scouring, carding, spinning, and weaving wool into formal suit fabrics.",
        "tertiary_name": "Cape Executive Tailors & Boutiques",
        "tertiary_city": "Cape Town, Western Cape",
        "tertiary_act": "Retailing custom apparel, providing customer credit, and advertising fashion.",
    },
    {
        "primary_name": "Tzaneen Citrus & Avocado Estates",
        "primary_city": "Tzaneen, Limpopo",
        "primary_act": "Planting, irrigating, picking, and grading export-grade Valencia oranges.",
        "secondary_name": "Lowveld Fruit Processors & Juices",
        "secondary_city": "Mbombela, Mpumalanga",
        "secondary_act": "Extracting juice, pasteurizing, and bottling concentrate in hygienic cartons.",
        "tertiary_name": "Freshway Cold-Storage Distribution & Supermarkets",
        "tertiary_city": "Pretoria, Gauteng",
        "tertiary_act": "Refrigerated transport, wholesale distribution, and supermarket retail display.",
    },
    {
        "primary_name": "West Coast Pelagic Fisheries",
        "primary_city": "Saldanha Bay, Western Cape",
        "primary_act": "Harvesting pilchards and anchovies from Atlantic coastal ocean trawlers.",
        "secondary_name": "St Helena Bay Seafood Canners",
        "secondary_city": "St Helena Bay, Western Cape",
        "secondary_act": "Cleaning, steaming, tomato-sauce packaging, and hermetic can-sealing.",
        "tertiary_name": "Metro Food Wholesalers & Spaza Distributors",
        "tertiary_city": "Johannesburg, Gauteng",
        "tertiary_act": "Wholesale bulk-breaking, trade credit financing, and delivery to township spazas.",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_three_sectors_economic_chain_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 3-Sector Economic Chain of Production with Forward/Backward Linkages."""
    rng = random.Random(seed)
    focal_sectors = [
        ("Primary (Extraction)", "#0284C7", "#E0F2FE", "Natural Raw Materials"),
        ("Secondary (Manufacturing)", "#D97706", "#FEF3C7", "Value-Added Processing"),
        ("Tertiary (Services & Retail)", "#16A34A", "#DCFCE7", "Distribution & Commerce"),
    ]
    focal_name, focal_col, focal_bg, focal_sub = rng.choice(focal_sectors)
    seed_token = f"S-{seed % 10000:04d}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 370" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <filter id="chainShadow_{seed}" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
    <marker id="arrowFwd_{seed}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#0284C7"/>
    </marker>
    <marker id="arrowBwd_{seed}" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 8 1 L 0 5 L 8 9 z" fill="#D97706"/>
    </marker>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="230" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">THE THREE INTERRELATED BUSINESS SECTORS IN THE ECONOMY</text>
  <rect x="450" y="22" width="120" height="24" rx="4" fill="{focal_bg}" stroke="{focal_col}"/>
  <text x="510" y="38" text-anchor="middle" fill="{focal_col}" font-size="9" font-weight="700">FOCUS: {focal_name[:12]}</text>

  <!-- Forward Linkage Banner (Top Flow) -->
  <rect x="110" y="65" width="380" height="24" rx="4" fill="#E0F2FE" stroke="#BAE6FD"/>
  <text x="300" y="81" text-anchor="middle" fill="#0369A1" font-size="9.5" font-weight="700">&rarr; FORWARD LINKAGE: Raw inputs sold forward for manufacturing &amp; retail &rarr;</text>

  <!-- 3 Sector Cards Grid -->
  <!-- 1. Primary Sector Card -->
  <g transform="translate(24, 100)" filter="url(#chainShadow_{seed})">
    <rect width="168" height="150" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="168" height="28" rx="6" fill="#0284C7"/>
    <text x="84" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">1. PRIMARY SECTOR</text>
    <text x="12" y="44" fill="#0369A1" font-size="9" font-weight="700">• Extraction / Harvest</text>
    <text x="12" y="60" fill="#334155" font-size="8.5">• Mining (Coal, Gold, Iron)</text>
    <text x="12" y="74" fill="#334155" font-size="8.5">• Agriculture (Crop/Livestock)</text>
    <text x="12" y="88" fill="#334155" font-size="8.5">• Forestry &amp; Fishing</text>
    <rect x="10" y="104" width="148" height="36" rx="4" fill="#F0F9FF" stroke="#E0F2FE"/>
    <text x="84" y="118" text-anchor="middle" fill="#0369A1" font-size="8" font-weight="600">Extracts raw materials</text>
    <text x="84" y="132" text-anchor="middle" fill="#0369A1" font-size="8" font-weight="600">from the earth &amp; nature</text>
  </g>

  <!-- Connector 1 -> 2 -->
  <line x1="195" y1="165" x2="214" y2="165" stroke="#0284C7" stroke-width="2.5" marker-end="url(#arrowFwd_{seed})"/>

  <!-- 2. Secondary Sector Card -->
  <g transform="translate(216, 100)" filter="url(#chainShadow_{seed})">
    <rect width="168" height="150" rx="6" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5"/>
    <rect width="168" height="28" rx="6" fill="#D97706"/>
    <text x="84" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">2. SECONDARY SECTOR</text>
    <text x="12" y="44" fill="#B45309" font-size="9" font-weight="700">• Transformation Process</text>
    <text x="12" y="60" fill="#334155" font-size="8.5">• Manufacturing &amp; Factories</text>
    <text x="12" y="74" fill="#334155" font-size="8.5">• Construction &amp; Civil Works</text>
    <text x="12" y="88" fill="#334155" font-size="8.5">• Electricity Generation</text>
    <rect x="10" y="104" width="148" height="36" rx="4" fill="#FFFBEB" stroke="#FEF3C7"/>
    <text x="84" y="118" text-anchor="middle" fill="#B45309" font-size="8" font-weight="600">Converts raw materials</text>
    <text x="84" y="132" text-anchor="middle" fill="#B45309" font-size="8" font-weight="600">into finished/semi-goods</text>
  </g>

  <!-- Connector 2 -> 3 -->
  <line x1="387" y1="165" x2="406" y2="165" stroke="#0284C7" stroke-width="2.5" marker-end="url(#arrowFwd_{seed})"/>

  <!-- 3. Tertiary Sector Card -->
  <g transform="translate(408, 100)" filter="url(#chainShadow_{seed})">
    <rect width="168" height="150" rx="6" fill="#FFFFFF" stroke="#16A34A" stroke-width="1.5"/>
    <rect width="168" height="28" rx="6" fill="#16A34A"/>
    <text x="84" y="18" text-anchor="middle" fill="#FFFFFF" font-size="10.5" font-weight="700">3. TERTIARY SECTOR</text>
    <text x="12" y="44" fill="#15803D" font-size="9" font-weight="700">• Services &amp; Distribution</text>
    <text x="12" y="60" fill="#334155" font-size="8.5">• Banking &amp; Financial Services</text>
    <text x="12" y="74" fill="#334155" font-size="8.5">• Retailers &amp; Wholesalers</text>
    <text x="12" y="88" fill="#334155" font-size="8.5">• Transport, Logistics &amp; Hotel</text>
    <rect x="10" y="104" width="148" height="36" rx="4" fill="#F0FDF4" stroke="#DCFCE7"/>
    <text x="84" y="118" text-anchor="middle" fill="#15803D" font-size="8" font-weight="600">Distributes goods &amp; offers</text>
    <text x="84" y="132" text-anchor="middle" fill="#15803D" font-size="8" font-weight="600">services to end-consumers</text>
  </g>

  <!-- Backward Linkage Banner (Bottom Flow) -->
  <rect x="110" y="265" width="380" height="24" rx="4" fill="#FEF3C7" stroke="#FDE68A"/>
  <text x="300" y="281" text-anchor="middle" fill="#B45309" font-size="9.5" font-weight="700">&larr; BACKWARD LINKAGE: Buying machinery, inputs &amp; services from other sectors &larr;</text>

  <!-- Interdependence callout note -->
  <g transform="translate(24, 300)">
    <rect width="450" height="55" rx="4" fill="#FFFFFF" stroke="#E2E8F0"/>
    <text x="12" y="18" fill="#1E293B" font-size="9" font-weight="700">Intra-Sector &amp; Inter-Sector Interdependence:</text>
    <text x="12" y="32" fill="#475569" font-size="8.5">• Farms buy machinery (Sec) and bank loans (Tert) | Factories buy raw ore (Prim) and logistics (Tert)</text>
    <text x="12" y="46" fill="#475569" font-size="8.5">• Intra-sector: Cattle farm buys grain feed (Prim) | Car maker buys tyres &amp; batteries (Sec)</text>
  </g>

  <!-- Seed Token Badge -->
  <rect x="484" y="312" width="92" height="32" rx="4" fill="#FFFFFF" stroke="#CBD5E1"/>
  <text x="530" y="332" text-anchor="middle" fill="#0284C7" font-size="10" font-weight="700">{seed_token}</text>
</svg>"""
    return svg


def build_public_vs_private_quadrant_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting Public Sector vs Private Sector operations."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_public = rng.choice([True, False])

    pub_border = "#0284C7" if hl_public else "#CBD5E1"
    pub_bg = "#F0F9FF" if hl_public else "#FFFFFF"
    priv_border = "#D97706" if not hl_public else "#CBD5E1"
    priv_bg = "#FFFBEB" if not hl_public else "#FFFFFF"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">PUBLIC SECTOR VS PRIVATE SECTOR ECONOMIC DIVISIONS</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 1. Public Sector Box -->
  <g transform="translate(24, 70)">
    <rect width="268" height="225" rx="6" fill="{pub_bg}" stroke="{pub_border}" stroke-width="2"/>
    <rect width="268" height="30" rx="6" fill="#0284C7"/>
    <text x="134" y="20" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">PUBLIC SECTOR (State-Owned)</text>
    <text x="14" y="52" fill="#0369A1" font-size="10" font-weight="700">Ownership &amp; Control:</text>
    <text x="14" y="68" fill="#334155" font-size="9">• Owned &amp; funded by national/provincial state</text>
    <text x="14" y="82" fill="#334155" font-size="9">• Managed by government appointed boards</text>
    <text x="14" y="106" fill="#0369A1" font-size="10" font-weight="700">Primary Objective:</text>
    <text x="14" y="122" fill="#334155" font-size="9">• Deliver essential public services &amp; infrastructure</text>
    <text x="14" y="136" fill="#334155" font-size="9">• Uplift general public welfare (Non-profit motive)</text>
    <text x="14" y="160" fill="#0369A1" font-size="10" font-weight="700">Key South African Examples:</text>
    <text x="14" y="176" fill="#334155" font-size="9">• Eskom (Electricity) | Transnet (Rail/Ports)</text>
    <text x="14" y="190" fill="#334155" font-size="9">• Public hospitals, police services &amp; schools</text>
    <text x="14" y="210" fill="#64748B" font-size="8.5">Funded via tax revenues, state levies &amp; treasury loans</text>
  </g>

  <!-- 2. Private Sector Box -->
  <g transform="translate(308, 70)">
    <rect width="268" height="225" rx="6" fill="{priv_bg}" stroke="{priv_border}" stroke-width="2"/>
    <rect width="268" height="30" rx="6" fill="#D97706"/>
    <text x="134" y="20" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">PRIVATE SECTOR (Privately Owned)</text>
    <text x="14" y="52" fill="#B45309" font-size="10" font-weight="700">Ownership &amp; Control:</text>
    <text x="14" y="68" fill="#334155" font-size="9">• Owned by private entrepreneurs &amp; shareholders</text>
    <text x="14" y="82" fill="#334155" font-size="9">• Controlled by elected company directors/owners</text>
    <text x="14" y="106" fill="#B45309" font-size="10" font-weight="700">Primary Objective:</text>
    <text x="14" y="122" fill="#334155" font-size="9">• Earn maximum commercial profit for investors</text>
    <text x="14" y="136" fill="#334155" font-size="9">• Commercial innovation, market share &amp; survival</text>
    <text x="14" y="160" fill="#B45309" font-size="10" font-weight="700">Key South African Examples:</text>
    <text x="14" y="176" fill="#334155" font-size="9">• Shoprite, Sasol, Discovery, Vodacom, Anglo</text>
    <text x="14" y="190" fill="#334155" font-size="9">• Sole traders, private companies, partnerships</text>
    <text x="14" y="210" fill="#64748B" font-size="8.5">Funded via equity capital, bank loans &amp; retained profits</text>
  </g>

  <!-- Footer -->
  <rect x="20" y="308" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="322" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Economic Synergy: Public infrastructure enables private commerce; private corporate taxes fund public infrastructure.</text>
</svg>"""
    return svg


def build_formal_vs_informal_comparison_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting Formal Sector vs Informal Sector characteristics."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_informal = rng.choice([True, False])

    form_border = "#0D9488" if not hl_informal else "#CBD5E1"
    form_bg = "#F0FDFA" if not hl_informal else "#FFFFFF"
    inf_border = "#9333EA" if hl_informal else "#CBD5E1"
    inf_bg = "#FAF5FF" if hl_informal else "#FFFFFF"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 340" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">FORMAL SECTOR VS INFORMAL SECTOR CHARACTERISTICS</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- 1. Formal Sector Box -->
  <g transform="translate(24, 70)">
    <rect width="268" height="225" rx="6" fill="{form_bg}" stroke="{form_border}" stroke-width="2"/>
    <rect width="268" height="30" rx="6" fill="#0D9488"/>
    <text x="134" y="20" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">FORMAL SECTOR (Regulated)</text>
    <text x="14" y="52" fill="#0F766E" font-size="10" font-weight="700">Legal Status &amp; Registration:</text>
    <text x="14" y="68" fill="#334155" font-size="9">• Formally registered with CIPC</text>
    <text x="14" y="82" fill="#334155" font-size="9">• Registered for SARS taxes (VAT, Income Tax)</text>
    <text x="14" y="106" fill="#0F766E" font-size="10" font-weight="700">Labour &amp; Financial Characteristics:</text>
    <text x="14" y="122" fill="#334155" font-size="9">• Complies with BCEA, LRA, OHSA &amp; COIDA</text>
    <text x="14" y="136" fill="#334155" font-size="9">• Audited financial records; access to bank credit</text>
    <text x="14" y="160" fill="#0F766E" font-size="10" font-weight="700">Examples:</text>
    <text x="14" y="176" fill="#334155" font-size="9">• Registered commercial factories, banks, supermarkets</text>
    <text x="14" y="200" fill="#64748B" font-size="8.5">High fixed overheads, legal protections &amp; corporate compliance</text>
  </g>

  <!-- 2. Informal Sector Box -->
  <g transform="translate(308, 70)">
    <rect width="268" height="225" rx="6" fill="{inf_bg}" stroke="{inf_border}" stroke-width="2"/>
    <rect width="268" height="30" rx="6" fill="#9333EA"/>
    <text x="134" y="20" text-anchor="middle" fill="#FFFFFF" font-size="11" font-weight="700">INFORMAL SECTOR (Unregulated)</text>
    <text x="14" y="52" fill="#7E22CE" font-size="10" font-weight="700">Legal Status &amp; Registration:</text>
    <text x="14" y="68" fill="#334155" font-size="9">• Not registered with CIPC; operates without licenses</text>
    <text x="14" y="82" fill="#334155" font-size="9">• Cash-based; unrecorded in official GDP records</text>
    <text x="14" y="106" fill="#7E22CE" font-size="10" font-weight="700">Labour &amp; Financial Characteristics:</text>
    <text x="14" y="122" fill="#334155" font-size="9">• No statutory employment contracts or benefits</text>
    <text x="14" y="136" fill="#334155" font-size="9">• Zero commercial bank credit; high flexibility</text>
    <text x="14" y="160" fill="#7E22CE" font-size="10" font-weight="700">Examples:</text>
    <text x="14" y="176" fill="#334155" font-size="9">• Street hawkers, spaza shops, roadside car washers</text>
    <text x="14" y="200" fill="#64748B" font-size="8.5">Poverty buffer, self-employment cushion &amp; survivalist enterprise</text>
  </g>

  <!-- Footer -->
  <rect x="20" y="308" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="322" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Developmental Transition: Formalization grants micro-enterprises commercial credit and legal tender bidding rights.</text>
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

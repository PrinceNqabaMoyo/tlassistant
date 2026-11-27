"""Grade 11 Business Studies - Term 1 - Topic 7: Avenues of acquiring businesses.
Common utilities, seed-varied vector SVG diagram builders, and question factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH diagram engine policy
- 100% Deterministic Python execution (random.Random(seed))
- Zero LLM runtime calls
- Zero diagram description leaks in question prompts
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

TERM = 1
GRADE = 11
SUBJECT = "Business Studies"
TOPIC = "Avenues of acquiring businesses"

# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for Avenues of Acquiring Businesses
# ---------------------------------------------------------------------------
SA_AVENUES_SCENARIOS = [
    {
        "venture": "Kasi Flame Grill & Chips",
        "founder": "Sipho Khumalo",
        "city": "Soweto, Gauteng",
        "avenue": "Franchising",
        "partner": "Flame Feast Franchises Ltd",
        "context": "Purchasing an established fast-food franchise outlet with brand recognition and recipes",
        "asset": "Fully equipped commercial kitchen with branding and point-of-sale software",
    },
    {
        "venture": "Drakensberg Eco-Tours (Pty) Ltd",
        "founder": "Kobus van Wyk",
        "city": "Underberg, KwaZulu-Natal",
        "avenue": "Leasing",
        "partner": "Alpine Fleet Lessors CC",
        "context": "Leasing four 4x4 safari passenger minibuses with full maintenance and technician support",
        "asset": "Off-road passenger fleet under a 36-month operating lease agreement",
    },
    {
        "venture": "Bambanani Financial Consultants",
        "founder": "Nandipha Sithole",
        "city": "Polokwane, Limpopo",
        "avenue": "Outsourcing",
        "partner": "SecureShield Cyber & Guarding Services",
        "context": "Outsourcing non-core IT infrastructure, data backups, and security guarding to specialist providers",
        "asset": "Enterprise cybersecurity monitoring and premises physical surveillance",
    },
    {
        "venture": "Atlantic Marine Engineering CC",
        "founder": "Craig Petersen",
        "city": "Cape Town Harbour, Western Cape",
        "avenue": "Buying an Existing Business",
        "partner": "Former Owner: Johan Marais",
        "context": "Acquiring an existing propeller repair workshop with 15 years of goodwill and 3 years profitable records",
        "asset": "Specialized dry-dock lathes, trained maritime mechanics, and established fishing vessel client base",
    },
    {
        "venture": "Highveld Fresh Bakery",
        "founder": "Amina Patel",
        "city": "Ermelo, Mpumalanga",
        "avenue": "Franchising",
        "partner": "Golden Crust Bakers Group",
        "context": "Operating a franchise bakery with centralized bulk flour procurement and nationwide marketing",
        "asset": "Industrial bread baking ovens and standardized recipe formulas",
    },
]

# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_avenues_decision_tree_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram illustrating the 3 main avenues of acquiring business operations."""
    rng = random.Random(seed)
    
    avenues = [
        {
            "id": "franchise",
            "title": "FRANCHISING",
            "desc": "Licensing a proven business model, brand & trademarks from a franchisor",
            "x": 25,
            "col": "#0284c7",
        },
        {
            "id": "outsource",
            "title": "OUTSOURCING",
            "desc": "Contracting non-core business activities (IT, security, cleaning) to experts",
            "x": 230,
            "col": "#16a34a",
        },
        {
            "id": "lease",
            "title": "LEASING",
            "desc": "Renting equipment or property from a lessor without large upfront capital",
            "x": 435,
            "col": "#9333ea",
        },
    ]
    
    if highlight is None:
        highlight = rng.choice([a["id"] for a in avenues])
        
    cards_svg = []
    for a in avenues:
        is_hl = (a["id"] == highlight)
        fill = "#ffffff" if not is_hl else "#f8fafc"
        border_w = "3" if is_hl else "1.5"
        
        cards_svg.append(f'''
        <g transform="translate({a["x"]}, 65)">
            <rect width="180" height="200" rx="8" fill="{fill}" stroke="{a["col"]}" stroke-width="{border_w}"/>
            <rect x="0" y="0" width="180" height="34" rx="8" fill="{a["col"]}"/>
            <text x="90" y="22" text-anchor="middle" font-size="11.5" font-weight="bold" fill="#ffffff">{a["title"]}</text>
            
            <text x="12" y="55" font-size="9" font-weight="bold" fill="#0f172a">Core Mechanism:</text>
            <text x="12" y="72" font-size="8" fill="#334155">{a["desc"][:42]}</text>
            <text x="12" y="86" font-size="8" fill="#334155">{a["desc"][42:]}</text>
            
            <line x1="10" y1="105" x2="170" y2="105" stroke="#e2e8f0"/>
            
            <text x="12" y="125" font-size="9" font-weight="bold" fill="#0f172a">Key Contractual Role:</text>
            <text x="12" y="142" font-size="8.5" font-weight="bold" fill="{a["col"]}">{"Franchisor & Franchisee" if a["id"] == "franchise" else ("Principal & Service Provider" if a["id"] == "outsource" else "Lessor & Lessee")}</text>
            
            <line x1="10" y1="158" x2="170" y2="158" stroke="#e2e8f0"/>
            
            <text x="12" y="178" font-size="8.5" font-weight="bold" fill="#0f172a">Primary Benefit:</text>
            <text x="12" y="193" font-size="8" fill="#047857">{"Proven idea, lower risk" if a["id"] == "franchise" else ("Focus on core goals" if a["id"] == "outsource" else "No large capital outlay")}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 285" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="285" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">CAPS Grade 11: Avenues of Acquiring Businesses</text>
    {"".join(cards_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 285,
        "seed_entropy": f"avenues_tree_{seed}_{highlight}",
        "caption": "Three Primary Avenues of Business Acquisition: Franchising, Outsourcing, and Leasing",
    }


def build_franchisor_franchisee_ecosystem_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram illustrating the Franchisor-Franchisee relationship and contractual flows."""
    rng = random.Random(seed)
    
    if highlight is None:
        highlight = rng.choice(["franchisor", "franchisee", "flow"])
        
    hl_franchisor = (highlight == "franchisor")
    hl_franchisee = (highlight == "franchisee")
    
    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#1e293b" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Franchising Agreement: Franchisor vs Franchisee Flows</text>
    
    <!-- Franchisor Box -->
    <g transform="translate(30, 65)">
        <rect width="180" height="190" rx="8" fill="{"#0284c7" if hl_franchisor else "#ffffff"}" stroke="#0284c7" stroke-width="{"3" if hl_franchisor else "1.5"}"/>
        <rect x="0" y="0" width="180" height="32" rx="8" fill="#0284c7"/>
        <text x="90" y="21" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">FRANCHISOR (Owner)</text>
        <text x="12" y="55" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisor else "#0f172a"}">• Owns business model</text>
        <text x="12" y="75" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisor else "#0f172a"}">• Holds registered trademarks</text>
        <text x="12" y="95" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisor else "#0f172a"}">• Conducts national marketing</text>
        <text x="12" y="115" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisor else "#0f172a"}">• Negotiates bulk purchasing</text>
        <text x="12" y="135" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisor else "#0f172a"}">• Delivers staff training</text>
        <text x="12" y="165" font-size="8" font-style="italic" fill="{"#e0f2fe" if hl_franchisor else "#64748b"}">e.g. Steers, Wimpy, KFC, Debonairs</text>
    </g>
    
    <!-- Middle Flow Arrows -->
    <g transform="translate(225, 75)">
        <!-- Top Arrow: From Franchisor to Franchisee -->
        <rect x="0" y="20" width="190" height="40" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
        <text x="95" y="38" text-anchor="middle" font-size="8.5" font-weight="bold" fill="#0369a1">Trademarks, Know-How &amp; Training &gt;&gt;</text>
        
        <!-- Bottom Arrow: From Franchisee to Franchisor -->
        <rect x="0" y="90" width="190" height="40" rx="6" fill="#f1f5f9" stroke="#cbd5e1"/>
        <text x="95" y="108" text-anchor="middle" font-size="8.5" font-weight="bold" fill="#b91c1c">&lt;&lt; Upfront Fee &amp; Monthly Royalties</text>
    </g>
    
    <!-- Franchisee Box -->
    <g transform="translate(430, 65)">
        <rect width="180" height="190" rx="8" fill="{"#16a34a" if hl_franchisee else "#ffffff"}" stroke="#16a34a" stroke-width="{"3" if hl_franchisee else "1.5"}"/>
        <rect x="0" y="0" width="180" height="32" rx="8" fill="#16a34a"/>
        <text x="90" y="21" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">FRANCHISEE (Operator)</text>
        <text x="12" y="55" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisee else "#0f172a"}">• Buys right to operate outlet</text>
        <text x="12" y="75" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisee else "#0f172a"}">• Pays ongoing royalties</text>
        <text x="12" y="95" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisee else "#0f172a"}">• Must follow strict brand rules</text>
        <text x="12" y="115" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisee else "#0f172a"}">• Bound by pricing &amp; menu specs</text>
        <text x="12" y="135" font-size="8.5" font-weight="bold" fill="{"#ffffff" if hl_franchisee else "#0f172a"}">• Receives ongoing network support</text>
        <text x="12" y="165" font-size="8" font-style="italic" fill="{"#dcfce7" if hl_franchisee else "#64748b"}">Higher success rate than start-ups</text>
    </g>
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"franchise_eco_{seed}_{highlight}",
        "caption": "Contractual and Operational Exchange Between Franchisor and Franchisee",
    }


def build_leasing_vs_buying_cashflow_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG comparing Leasing vs Buying on Capital, Maintenance, Tax, and Ownership."""
    rng = random.Random(seed)
    
    comparisons = [
        {"aspect": "Capital Outlay", "buy": "Large upfront cash or bank loan required", "lease": "No large outlay; costs spread monthly", "col": "#0284c7"},
        {"aspect": "Maintenance", "buy": "Full owner responsibility & repair costs", "lease": "Lessor normally covers maintenance & parts", "col": "#16a34a"},
        {"aspect": "Tax Advantage", "buy": "Depreciation tax write-offs over years", "lease": "Rental payments are 100% tax-deductible", "col": "#d97706"},
        {"aspect": "Ownership", "buy": "Asset belongs to firm; captures appreciation", "lease": "Lessee never gains ownership or equity", "col": "#dc2626"},
    ]
    
    rows_svg = []
    y = 65
    for c in comparisons:
        rows_svg.append(f'''
        <g transform="translate(20, {y})">
            <rect width="600" height="42" rx="6" fill="#f8fafc" stroke="#e2e8f0"/>
            <rect x="0" y="0" width="130" height="42" rx="6" fill="{c["col"]}"/>
            <text x="65" y="25" text-anchor="middle" font-size="9" font-weight="bold" fill="#ffffff">{c["aspect"]}</text>
            <text x="145" y="25" font-size="8.5" fill="#1e293b">BUY: {c["buy"]}</text>
            <line x1="375" y1="5" x2="375" y2="37" stroke="#cbd5e1"/>
            <text x="390" y="25" font-size="8.5" font-weight="bold" fill="{c["col"]}">LEASE: {c["lease"]}</text>
        </g>
        ''')
        y += 48

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="12" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="33" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Comparison Matrix: Buying vs. Leasing Business Assets</text>
    {"".join(rows_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"lease_matrix_{seed}_{highlight}",
        "caption": "Comparative Analysis: Financial and Operational Distinctions Between Buying and Leasing",
    }


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_avenue_question(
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
    """Constructs a fully-formed 6-pillar question for Topic 7: Avenues of Acquiring Businesses."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""
    
    hints = {
        "tier_1": "Determine which business acquisition avenue is under review: purchasing an existing business, franchising, outsourcing, or leasing.",
        "tier_2": "Consider the legal and contractual implications under CAPS guidelines (e.g. franchisor royalties, lessor maintenance duties, or outsourcing non-core functions).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }
    
    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]
    
    return {
        "id": f"g11_bs_avenues_{subskill_id}_{seed}",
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

"""Grade 10 Business Studies - Term 4 - Topic 16: Contracts.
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

TERM = 4
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "Contracts"

# ---------------------------------------------------------------------------
# South African Commercial Scenarios Bank for Contracts
# ---------------------------------------------------------------------------
SA_CONTRACT_SCENARIOS = [
    {
        "business": "Maponya Logistics (Pty) Ltd",
        "owner": "Kagiso Maponya",
        "city": "Johannesburg, Gauteng",
        "activity": "cross-border freight haulage",
        "asset": "fleet of refrigerated trucks",
        "employee": "Thabo Sithole",
        "role": "heavy vehicle freight driver",
    },
    {
        "business": "Ubuntu Crafts & Ceramics CC",
        "owner": "Nomvula Khumalo",
        "city": "Durban, KwaZulu-Natal",
        "activity": "handcrafted ceramic tableware export",
        "asset": "industrial ceramic kiln oven",
        "employee": "Zanele Mthembu",
        "role": "ceramic glaze artisan",
    },
    {
        "business": "Boland Agri-Processing Ltd",
        "owner": "Pieter du Plessis",
        "city": "Stellenbosch, Western Cape",
        "activity": "organic grape pressing and bottling",
        "asset": "automated bottling and corking line",
        "employee": "Willem Booysen",
        "role": "cellar master technician",
    },
    {
        "business": "Baobab Solar Energy Solutions",
        "owner": "Tendai Moyo",
        "city": "Polokwane, Limpopo",
        "activity": "commercial solar PV installation",
        "asset": "cherry-picker hydraulic crane truck",
        "employee": "Grace Chauke",
        "role": "certified electrical installer",
    },
    {
        "business": "Karoo Eco-Wool Textiles (Pty) Ltd",
        "owner": "Helena Venter",
        "city": "Graaff-Reinet, Eastern Cape",
        "activity": "merino wool spinning and weaving",
        "asset": "computerized textile weaving looms",
        "employee": "Siphiwe Ngcobo",
        "role": "textile quality inspector",
    },
]


def pick_contract_scenario(rng: random.Random) -> Dict[str, Any]:
    return rng.choice(SA_CONTRACT_SCENARIOS)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_contract_validity_framework_svg(seed: int, highlight_pillar: str = "OFFER") -> Dict[str, Any]:
    """Builds a publication-grade 6-pillar contract validity framework diagram."""
    rng = random.Random(seed)
    hp = highlight_pillar.upper().strip()

    is_offer = "OFFER" in hp or "CONSENSUS" in hp
    is_cap = "CAPACITY" in hp
    is_legal = "LEGAL" in hp
    is_poss = "POSSIBIL" in hp or "CERTAIN" in hp
    is_form = "FORMAL" in hp or "WRIT" in hp
    is_term = "TERMINAT" in hp or "BREACH" in hp

    title = f"Contract Validity 6-Pillar Framework (Seed {seed % 1000:03d})"

    pillars = [
        {"name": "1. Offer & Acceptance", "desc": "Voluntary mutual consensus", "active": is_offer},
        {"name": "2. Contractual Capacity", "desc": "Legal age & solvent status", "active": is_cap},
        {"name": "3. Legality & Public Policy", "desc": "Lawful content & purpose", "active": is_legal},
        {"name": "4. Possibility & Certainty", "desc": "Achievable & clear terms", "active": is_poss},
        {"name": "5. Legal Formalities", "desc": "Written, signed & statutory", "active": is_form},
        {"name": "6. Performance & Remedies", "desc": "Discharge or breach claims", "active": is_term},
    ]

    cards_svg = []
    for i, p in enumerate(pillars):
        col = i % 3
        row = i // 3
        x = 35 + col * 182
        y = 48 + row * 98
        bg = "#EFF6FF" if p["active"] else "#F8FAFC"
        border = "#2563EB" if p["active"] else "#CBD5E1"
        num_col = "#2563EB" if p["active"] else "#64748B"
        t_col = "#1E40AF" if p["active"] else "#0F172A"

        cards_svg.append(f'''
        <rect x="{x}" y="{y}" width="166" height="84" rx="6" fill="{bg}" stroke="{border}" stroke-width="{"2" if p["active"] else "1"}"/>
        <rect x="{x + 10}" y="{y + 10}" width="22" height="22" rx="3" fill="{num_col}"/>
        <text x="{x + 21}" y="{y + 25}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>
        <text x="{x + 38}" y="{y + 26}" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="{t_col}">{p["name"][3:]}</text>
        <text x="{x + 12}" y="{y + 54}" font-family="Arial, sans-serif" font-size="8.5" fill="#334155">{p["desc"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(cards_svg)}

        <!-- Footer -->
        <rect x="35" y="248" width="530" height="22" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="263" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Legal Standard: An agreement enforceable by law creating legally binding rights and obligations</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"validity_{seed}_{highlight_pillar}",
        "caption": title,
    }


def build_commercial_contracts_matrix_svg(seed: int, highlight_type: str = "EMPLOYMENT") -> Dict[str, Any]:
    """Builds a vector diagram depicting the 5 primary business contracts in the South African National Curriculum Standards."""
    rng = random.Random(seed)
    ht = highlight_type.upper().strip()

    title = f"5 Core Commercial Contracts Matrix (Seed {seed % 1000:03d})"

    contracts = [
        {"name": "1. Employment Contract", "parties": "Employer & Employee", "statute": "BCEA & LRA Compliance", "hl": "EMPLOY" in ht},
        {"name": "2. Insurance Contract", "parties": "Insurer & Insured Policyholder", "statute": "Premiums for Risk Transfer", "hl": "INSUR" in ht},
        {"name": "3. Hire Purchase Contract", "parties": "Seller & Credit Buyer", "statute": "National Credit Act (NCA)", "hl": "HIRE" in ht or "PURCHASE" in ht},
        {"name": "4. Lease Contract", "parties": "Lessor (Owner) & Lessee (User)", "statute": "Movable & Immovable Assets", "hl": "LEASE" in ht},
        {"name": "5. Rental Contract", "parties": "Landlord & Residential Tenant", "statute": "Rental Housing Act 50/1999", "hl": "RENT" in ht},
    ]

    nodes_svg = []
    for i, c in enumerate(contracts):
        y = 46 + i * 42
        bg = "#EFF6FF" if c["hl"] else "#F8FAFC"
        border = "#2563EB" if c["hl"] else "#CBD5E1"
        num_bg = "#2563EB" if c["hl"] else "#64748B"
        t_col = "#1E40AF" if c["hl"] else "#0F172A"

        nodes_svg.append(f'''
        <rect x="40" y="{y}" width="520" height="36" rx="4" fill="{bg}" stroke="{border}" stroke-width="{"1.5" if c["hl"] else "1"}"/>
        <rect x="50" y="{y + 5}" width="26" height="26" rx="3" fill="{num_bg}"/>
        <text x="63" y="{y + 22}" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{i + 1}</text>
        <text x="86" y="{y + 17}" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="{t_col}">{c["name"][3:]}</text>
        <text x="86" y="{y + 30}" font-family="Arial, sans-serif" font-size="8" fill="#475569">Parties: {c["parties"]} | Governing Law: {c["statute"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(nodes_svg)}

        <!-- Footer -->
        <rect x="40" y="234" width="520" height="24" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="250" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Legal protection ensures both commercial entities and individual consumers fulfill lawful commitments</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"matrix_{seed}_{highlight_type}",
        "caption": title,
    }


def build_breach_and_remedies_flowchart_svg(seed: int, highlight_remedy: str = "DAMAGES") -> Dict[str, Any]:
    """Builds a vector flowchart mapping Contract Execution, Breach, and Legal Remedies."""
    rng = random.Random(seed)
    hr = highlight_remedy.upper().strip()

    title = f"Contract Breach & Legal Remedies Hierarchy (Seed {seed % 1000:03d})"

    is_spec = "SPECIFIC" in hr
    is_canc = "CANCEL" in hr
    is_dam = "DAMAGE" in hr

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 280" width="600" height="280">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Top Box: Valid Binding Contract -->
        <rect x="180" y="44" width="240" height="36" rx="5" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
        <text x="300" y="66" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#1E40AF" text-anchor="middle">VALID BINDING CONTRACT</text>

        <!-- Connector arrows -->
        <line x1="250" y1="80" x2="140" y2="120" stroke="#059669" stroke-width="2"/>
        <polygon points="140,120 148,114 144,124" fill="#059669"/>

        <line x1="350" y1="80" x2="460" y2="120" stroke="#DC2626" stroke-width="2"/>
        <polygon points="460,120 456,114 452,124" fill="#DC2626"/>

        <!-- Left Outcome: Proper Performance -->
        <rect x="50" y="120" width="180" height="42" rx="4" fill="#DCFCE7" stroke="#16A34A"/>
        <text x="140" y="138" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#15803D" text-anchor="middle">FULL PERFORMANCE</text>
        <text x="140" y="152" font-family="Arial, sans-serif" font-size="8" fill="#166534" text-anchor="middle">Discharge by fulfillment of obligations</text>

        <!-- Right Outcome: Breach of Contract -->
        <rect x="370" y="120" width="180" height="42" rx="4" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="460" y="138" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#B91C1C" text-anchor="middle">BREACH OF CONTRACT</text>
        <text x="460" y="152" font-family="Arial, sans-serif" font-size="8" fill="#991B1B" text-anchor="middle">Failure, default, or refusal to perform</text>

        <!-- Remedies Connector -->
        <line x1="460" y1="162" x2="460" y2="186" stroke="#475569" stroke-width="1.5"/>

        <!-- Three Legal Remedies -->
        <!-- 1. Specific Performance -->
        <rect x="180" y="186" width="120" height="48" rx="4" fill="{'#FEF3C7' if is_spec else '#F8FAFC'}" stroke="{'#D97706' if is_spec else '#CBD5E1'}" stroke-width="{'2' if is_spec else '1'}"/>
        <text x="240" y="204" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Specific Performance</text>
        <text x="240" y="218" font-family="Arial, sans-serif" font-size="7.5" fill="#475569" text-anchor="middle">Court compels fulfillment</text>

        <!-- 2. Claiming Damages -->
        <rect x="310" y="186" width="120" height="48" rx="4" fill="{'#FEF3C7' if is_dam else '#F8FAFC'}" stroke="{'#D97706' if is_dam else '#CBD5E1'}" stroke-width="{'2' if is_dam else '1'}"/>
        <text x="370" y="204" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Financial Damages</text>
        <text x="370" y="218" font-family="Arial, sans-serif" font-size="7.5" fill="#475569" text-anchor="middle">Compensate financial losses</text>

        <!-- 3. Cancellation -->
        <rect x="440" y="186" width="120" height="48" rx="4" fill="{'#FEF3C7' if is_canc else '#F8FAFC'}" stroke="{'#D97706' if is_canc else '#CBD5E1'}" stroke-width="{'2' if is_canc else '1'}"/>
        <text x="500" y="204" font-family="Arial, sans-serif" font-size="8.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Cancellation</text>
        <text x="500" y="218" font-family="Arial, sans-serif" font-size="7.5" fill="#475569" text-anchor="middle">Terminate future duties</text>

        <!-- Footer -->
        <rect x="40" y="248" width="520" height="22" rx="3" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="263" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Judicial Remedies: Innocent party may elect cancellation and claim compensatory financial damages</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 280,
        "seed_entropy": f"remedies_{seed}_{highlight_remedy}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_contract_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Topic 16 Contracts."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify the type of contract or the specific legal validity requirement in the scenario.",
        "tier_2": "Recall the statutory framework (e.g. BCEA, NCA, Rental Housing Act) or common-law contract principle (e.g. breach remedies, contractual capacity).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_con_{subskill_id}_{seed}",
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

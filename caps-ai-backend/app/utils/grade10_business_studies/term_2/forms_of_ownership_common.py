"""Grade 10 Business Studies - Term 2 - Topic 8: Forms of ownership.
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

TERM = 2
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "Forms of ownership"

# ---------------------------------------------------------------------------
# South African Business Enterprises Bank across Forms of Ownership
# ---------------------------------------------------------------------------
SA_OWNERSHIP_ENTERPRISES = [
    {
        "name": "Sipho's Corner Spaza & Hair Salon",
        "owner": "Sipho Khumalo",
        "form": "Sole Trader",
        "city": "Soweto, Gauteng",
        "activity": "neighborhood convenience retailing and barber services",
        "liability": "Unlimited liability",
        "legal_status": "No separate legal personality",
    },
    {
        "name": "Naidoo & Van der Merwe Financial Advisory",
        "owner": "Pravin Naidoo and Johan van der Merwe",
        "form": "Partnership",
        "city": "Durban, KwaZulu-Natal",
        "activity": "specialized tax consultation and estate planning",
        "liability": "Joint and several unlimited liability",
        "legal_status": "No separate legal personality",
    },
    {
        "name": "Phakama Logistics & Fleet Management CC",
        "owner": "Thandiwe Sithole and 2 members",
        "form": "Close Corporation",
        "city": "Polokwane, Limpopo",
        "activity": "refrigerated cargo transit across SADC corridors",
        "liability": "Limited liability",
        "legal_status": "Separate legal personality (pre-2008 grandfathered)",
    },
    {
        "name": "Cape Sun Solar Solutions (Pty) Ltd",
        "owner": "Anchen Roux and 4 shareholders",
        "form": "Private Company",
        "city": "Stellenbosch, Western Cape",
        "activity": "commercial rooftop photovoltaic engineering",
        "liability": "Limited liability",
        "legal_status": "Separate legal entity registered with CIPC",
    },
    {
        "name": "Maluleke, Patel & Associates Inc.",
        "owner": "Advocate Maluleke and 3 director-attorneys",
        "form": "Personal Liability Company",
        "city": "Pretoria, Gauteng",
        "activity": "commercial litigation and conveyancing services",
        "liability": "Joint and several unlimited liability for directors",
        "legal_status": "Separate juristic company under Companies Act",
    },
    {
        "name": "African Horizon Minerals Ltd",
        "owner": "Over 14,000 public shareholders",
        "form": "Public Company",
        "city": "Johannesburg, Gauteng",
        "activity": "deep-level platinum extraction and JSE listed trading",
        "liability": "Limited liability",
        "legal_status": "Separate juristic entity with JSE capital listing",
    },
    {
        "name": "Eskom Holdings SOC Ltd",
        "owner": "Republic of South Africa (Department of Public Enterprises)",
        "form": "State-Owned Company",
        "city": "Sunninghill, Gauteng",
        "activity": "national electricity generation and transmission grid operations",
        "liability": "Limited liability",
        "legal_status": "State-owned juristic company with public mandate",
    },
    {
        "name": "Ubuhle Bakwethu Community Healthcare NPC",
        "owner": "Community Board of 4 non-executive directors",
        "form": "Non-Profit Company",
        "city": "Mthatha, Eastern Cape",
        "activity": "mobile maternal health clinics and rural wellness programs",
        "liability": "Limited liability (no profit distribution)",
        "legal_status": "Public benefit juristic entity under Section 18A",
    },
    {
        "name": "Bojanala Citrus Farmers Co-operative Limited",
        "owner": "48 smallholder commercial citrus farmers",
        "form": "Co-operative",
        "city": "Rustenburg, North West",
        "activity": "bulk cold-chain packing, fertilizer pooling and export shipping",
        "liability": "Limited liability (one member, one vote)",
        "legal_status": "Autonomous juristic association under Co-operatives Act",
    },
]


def pick_ownership_enterprise(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_OWNERSHIP_ENTERPRISES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_forms_comparison_matrix_svg(seed: int, highlight_form: str = "SOLE TRADER") -> Dict[str, Any]:
    """Builds a publication-grade matrix comparing forms of ownership across core criteria."""
    rng = random.Random(seed)
    hl = highlight_form.upper().strip()

    is_sole = "SOLE" in hl or "TRADER" in hl or "PROPRIETOR" in hl
    is_part = "PARTNER" in hl
    is_cc = "CLOSE" in hl or "CC" in hl
    is_pty = "PTY" in hl or "PRIVATE" in hl
    is_ltd = "PUBLIC" in hl or "LTD" in hl
    is_coop = "CO-OP" in hl or "COOPERATIVE" in hl

    rows = [
        {"name": "Sole Trader", "owners": "1 owner", "legal": "No (Personal)", "liab": "Unlimited", "cont": "No continuity", "tax": "Personal 18-45%", "active": is_sole},
        {"name": "Partnership", "owners": "2 - 20", "legal": "No (Joint)", "liab": "Unlimited Joint", "cont": "No continuity", "tax": "Personal 18-45%", "active": is_part},
        {"name": "Close Corp (CC)", "owners": "1 - 10", "legal": "Yes (Juristic)", "liab": "Limited", "cont": "Perpetual", "tax": "Company 27%", "active": is_cc},
        {"name": "Private Co (Pty)", "owners": "1 - No max", "legal": "Yes (Juristic)", "liab": "Limited", "cont": "Perpetual", "tax": "Company 27%", "active": is_pty},
        {"name": "Public Co (Ltd)", "owners": "1 - No max", "legal": "Yes (Juristic)", "liab": "Limited", "cont": "Perpetual", "tax": "Company 27%", "active": is_ltd},
        {"name": "Co-operative", "owners": "Min 5", "legal": "Yes (Juristic)", "liab": "Limited", "cont": "Perpetual", "tax": "Company/Surplus", "active": is_coop},
    ]

    title = f"Comparative Legal Matrix: Forms of Ownership (Seed {seed % 1000:03d})"

    rows_svg = []
    y_start = 58
    row_h = 36

    for i, r in enumerate(rows):
        y = y_start + i * row_h
        bg_fill = "#FEF3C7" if r["active"] else ("#F8FAFC" if i % 2 == 0 else "#FFFFFF")
        border_stroke = "#D97706" if r["active"] else "#E2E8F0"
        font_weight = "bold" if r["active"] else "normal"
        text_fill = "#B45309" if r["active"] else "#1E293B"

        row_chunk = f'''
        <rect x="20" y="{y}" width="560" height="{row_h - 4}" rx="4" fill="{bg_fill}" stroke="{border_stroke}" stroke-width="{"1.5" if r["active"] else "1"}"/>
        <text x="32" y="{y + 21}" font-family="Arial, sans-serif" font-size="10.5" font-weight="{font_weight}" fill="{text_fill}">{r["name"]}</text>
        <text x="135" y="{y + 21}" font-family="Arial, sans-serif" font-size="9.5" fill="#334155">{r["owners"]}</text>
        <text x="215" y="{y + 21}" font-family="Arial, sans-serif" font-size="9.5" fill="#334155">{r["legal"]}</text>
        <text x="315" y="{y + 21}" font-family="Arial, sans-serif" font-size="9.5" font-weight="{font_weight}" fill="{"#DC2626" if "Unlimited" in r["liab"] else "#059669"}">{r["liab"]}</text>
        <text x="420" y="{y + 21}" font-family="Arial, sans-serif" font-size="9.5" fill="#334155">{r["cont"]}</text>
        <text x="510" y="{y + 21}" font-family="Arial, sans-serif" font-size="9" fill="#334155">{r["tax"]}</text>
        '''
        rows_svg.append(row_chunk)

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 290" width="600" height="290">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Table Header -->
        <rect x="20" y="34" width="560" height="22" rx="3" fill="#0F172A"/>
        <text x="32" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Form of Ownership</text>
        <text x="135" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Ownership</text>
        <text x="215" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Legal Personality</text>
        <text x="315" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Liability Risk</text>
        <text x="420" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Continuity</text>
        <text x="510" y="49" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF">Tax Rate</text>

        {''.join(rows_svg)}

        <text x="300" y="280" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#64748B" text-anchor="middle">South African Companies Act 71 of 2008 &amp; CAPS Business Studies Curriculum Standard</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 290,
        "seed_entropy": f"matrix_{seed}_{highlight_form}",
        "caption": title,
    }


def build_liability_continuity_decision_tree_svg(seed: int, focus_criterion: str = "LIABILITY") -> Dict[str, Any]:
    """Builds a decision tree flowchart guiding entrepreneurs to choose an appropriate ownership structure."""
    rng = random.Random(seed)
    fc = focus_criterion.upper().strip()

    title = f"Ownership Structure Decision Pathway (Seed {seed % 1000:03d})"

    c_hi = "#2563EB"
    bg_hi = "#EFF6FF"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Root Node -->
        <rect x="220" y="38" width="160" height="32" rx="6" fill="#1E293B" stroke="#0F172A" stroke-width="1.5"/>
        <text x="300" y="58" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">START: New Business Idea</text>

        <!-- Decision 1 Branch Lines -->
        <line x1="300" y1="70" x2="300" y2="88" stroke="#475569" stroke-width="1.5"/>
        <line x1="160" y1="88" x2="440" y2="88" stroke="#475569" stroke-width="1.5"/>
        <line x1="160" y1="88" x2="160" y2="105" stroke="#475569" stroke-width="1.5"/>
        <line x1="440" y1="88" x2="440" y2="105" stroke="#475569" stroke-width="1.5"/>

        <!-- Left Node: Unincorporated -->
        <rect x="70" y="105" width="180" height="42" rx="5" fill="#FEF2F2" stroke="#EF4444" stroke-width="1.5"/>
        <text x="160" y="122" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#B91C1C" text-anchor="middle">NO Separate Legal Entity</text>
        <text x="160" y="137" font-family="Arial, sans-serif" font-size="8.5" fill="#7F1D1D" text-anchor="middle">Unlimited Liability &amp; No Continuity</text>

        <!-- Right Node: Incorporated -->
        <rect x="350" y="105" width="180" height="42" rx="5" fill="#F0FDF4" stroke="#22C55E" stroke-width="1.5"/>
        <text x="440" y="122" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#15803D" text-anchor="middle">YES: Separate Juristic Entity</text>
        <text x="440" y="137" font-family="Arial, sans-serif" font-size="8.5" fill="#14532D" text-anchor="middle">Limited Liability &amp; Perpetual Succession</text>

        <!-- Sub-branches Left -->
        <line x1="115" y1="147" x2="115" y2="175" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="205" y1="147" x2="205" y2="175" stroke="#94A3B8" stroke-width="1.5"/>

        <rect x="65" y="175" width="100" height="48" rx="4" fill="#FFFFFF" stroke="#DC2626" stroke-width="1"/>
        <text x="115" y="195" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Sole Trader</text>
        <text x="115" y="210" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="middle">1 Owner / Simple</text>

        <rect x="175" y="175" width="100" height="48" rx="4" fill="#FFFFFF" stroke="#DC2626" stroke-width="1"/>
        <text x="225" y="195" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Partnership</text>
        <text x="225" y="210" font-family="Arial, sans-serif" font-size="8" fill="#64748B" text-anchor="middle">2-20 Partners / Shared</text>

        <!-- Sub-branches Right -->
        <line x1="390" y1="147" x2="390" y2="175" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="490" y1="147" x2="490" y2="175" stroke="#94A3B8" stroke-width="1.5"/>

        <rect x="340" y="175" width="100" height="48" rx="4" fill="#FFFFFF" stroke="#2563EB" stroke-width="1"/>
        <text x="390" y="193" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Private Co (Pty) Ltd</text>
        <text x="390" y="206" font-family="Arial, sans-serif" font-size="7.5" fill="#64748B" text-anchor="middle">No Public Shares</text>
        <text x="390" y="217" font-family="Arial, sans-serif" font-size="7.5" fill="#059669" text-anchor="middle">Min 1 Director</text>

        <rect x="450" y="175" width="100" height="48" rx="4" fill="#FFFFFF" stroke="#16A34A" stroke-width="1"/>
        <text x="500" y="193" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#0F172A" text-anchor="middle">Public Co (Ltd)</text>
        <text x="500" y="206" font-family="Arial, sans-serif" font-size="7.5" fill="#64748B" text-anchor="middle">Shares on JSE</text>
        <text x="500" y="217" font-family="Arial, sans-serif" font-size="7.5" fill="#2563EB" text-anchor="middle">Prospectus Required</text>

        <!-- Bottom Legend -->
        <rect x="70" y="238" width="460" height="22" rx="3" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="300" y="253" font-family="Arial, sans-serif" font-size="8.5" fill="#475569" text-anchor="middle">Key Filter: Protection of personal estate vs cost of corporate compliance</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"tree_{seed}_{focus_criterion}",
        "caption": title,
    }


def build_company_capital_structure_svg(seed: int, company_type: str = "COMPARISON") -> Dict[str, Any]:
    """Builds a vector comparison between Private Company ((Pty) Ltd) and Public Company (Ltd)."""
    rng = random.Random(seed)

    title = f"Private vs Public Company Capital & Governance Model (Seed {seed % 1000:03d})"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 260" width="600" height="260">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="22" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Left Box: Private Company -->
        <rect x="30" y="40" width="255" height="185" rx="6" fill="#F0FDF4" stroke="#16A34A" stroke-width="1.5"/>
        <rect x="30" y="40" width="255" height="28" rx="6" fill="#16A34A"/>
        <text x="157" y="59" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">PRIVATE COMPANY: (Pty) Ltd</text>

        <text x="45" y="86" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Shares:</text>
        <text x="95" y="86" font-family="Arial, sans-serif" font-size="9" fill="#334155">Cannot be offered to general public</text>
        <text x="45" y="106" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Prospectus:</text>
        <text x="120" y="106" font-family="Arial, sans-serif" font-size="9" fill="#334155">No prospectus registered</text>
        <text x="45" y="126" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Transfer:</text>
        <text x="100" y="126" font-family="Arial, sans-serif" font-size="9" fill="#334155">Restricted by MOI</text>
        <text x="45" y="146" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Directors:</text>
        <text x="110" y="146" font-family="Arial, sans-serif" font-size="9" fill="#334155">Minimum 1 director</text>
        <text x="45" y="166" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Audit:</text>
        <text x="90" y="166" font-family="Arial, sans-serif" font-size="9" fill="#334155">Exempt unless high PIS / MOI rules</text>
        <text x="45" y="186" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Name Suffix:</text>
        <text x="125" y="186" font-family="Arial, sans-serif" font-size="9" fill="#15803D">(Proprietary) Limited / (Pty) Ltd</text>

        <!-- Right Box: Public Company -->
        <rect x="315" y="40" width="255" height="185" rx="6" fill="#EFF6FF" stroke="#2563EB" stroke-width="1.5"/>
        <rect x="315" y="40" width="255" height="28" rx="6" fill="#2563EB"/>
        <text x="442" y="59" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">PUBLIC COMPANY: Ltd</text>

        <text x="330" y="86" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Shares:</text>
        <text x="380" y="86" font-family="Arial, sans-serif" font-size="9" fill="#334155">Freely traded on JSE / to public</text>
        <text x="330" y="106" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Prospectus:</text>
        <text x="405" y="106" font-family="Arial, sans-serif" font-size="9" fill="#334155">Mandatory formal prospectus</text>
        <text x="330" y="126" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Transfer:</text>
        <text x="385" y="126" font-family="Arial, sans-serif" font-size="9" fill="#334155">Freely transferable without approval</text>
        <text x="330" y="146" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Directors:</text>
        <text x="395" y="146" font-family="Arial, sans-serif" font-size="9" fill="#334155">Minimum 3 directors</text>
        <text x="330" y="166" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Audit:</text>
        <text x="375" y="166" font-family="Arial, sans-serif" font-size="9" fill="#334155">Compulsory annual independent audit</text>
        <text x="330" y="186" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A">• Name Suffix:</text>
        <text x="410" y="186" font-family="Arial, sans-serif" font-size="9" fill="#1D4ED8">Limited / Ltd</text>

        <!-- Footer -->
        <text x="300" y="246" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#64748B" text-anchor="middle">Regulated under Companies Act 71 of 2008 &amp; CIPC Regulations</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 260,
        "seed_entropy": f"capital_{seed}_{company_type}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_ownership_question(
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
    """Constructs a fully validated 6-pillar question dictionary for Topic 8 Forms of Ownership."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify whether the business form possesses a separate legal personality distinct from its owners.",
        "tier_2": "Examine liability (limited vs unlimited), continuity (perpetual succession vs dissolution), and capital formation constraints.",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_ownership_{subskill_id}_{seed}",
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

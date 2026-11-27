"""Grade 11 Business Studies - Term 1 - Topic 4: Contemporary socio economic factors & businesses.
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
TOPIC = "Contemporary socio economic factors & businesses"

# ---------------------------------------------------------------------------
# South African Enterprise Case Studies Bank for Socio-Economic Factors
# ---------------------------------------------------------------------------
SA_SOCIO_ECONOMIC_SCENARIOS = [
    {
        "company": "Coastal Textiles (Pty) Ltd",
        "city": "Durban, KwaZulu-Natal",
        "leader": "Zanele Mkhize",
        "industry": "Cotton Garments & Industrial Fabrics",
        "issue": "Cheap international dumping of excess imported clothing undercutting factory prices by 40%",
        "labour_action": "Protected wage strike following an unresolved CCMA conciliation impasse",
        "ip_asset": "Registered trademark logo featuring twin ocean waves on apparel tags",
    },
    {
        "company": "Maxi's Footwear CC",
        "city": "Port Elizabeth, Eastern Cape",
        "leader": "Maxi Ndlovu",
        "industry": "Orthopedic & Specialized Boots",
        "issue": "Counterfeit imitation boots illegally manufactured and sold in informal street markets",
        "labour_action": "Shop-floor go-slow during annual collective wage negotiations",
        "ip_asset": "Patented modular heel adjustment mechanism (20-year exclusive patent)",
    },
    {
        "company": "Golden Mines Ltd",
        "city": "Carletonville, Gauteng",
        "leader": "Kagiso Phiri",
        "industry": "Deep-Level Gold Extraction",
        "issue": "Exhaustion of high-grade gold seams requiring deeper, energy-intensive extraction",
        "labour_action": "Employer lockout executed after giving 48-hour statutory written notice",
        "ip_asset": "Copyrighted metallurgical simulation software algorithm developed in-house",
    },
    {
        "company": "Sika Cleaning Solutions",
        "city": "Ixopo, KwaZulu-Natal",
        "leader": "Sipho Sithole",
        "industry": "Commercial & Industrial Sanitation",
        "issue": "High local adult illiteracy and skills deficit requiring comprehensive workplace training",
        "labour_action": "Workplace forum establishment to consult on health, safety, and operational shifts",
        "ip_asset": "Patented eco-friendly biodegradable detergent formula",
    },
    {
        "company": "Karoo Sound & Media Hub",
        "city": "Graaff-Reinet, Eastern Cape",
        "leader": "Lindiwe Venter",
        "industry": "Independent Music & Digital Publishing",
        "issue": "Digital piracy and unlicensed streaming reducing royalty revenues by 65%",
        "labour_action": "Tripartite consultation with NEDLAC and creative worker unions",
        "ip_asset": "Copyright protection over master audio recordings and literary sheet music",
    },
]

# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_socio_economic_impact_radar_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram depicting major socio-economic challenges."""
    rng = random.Random(seed)
    
    factors = [
        {"id": "income", "title": "Low Income & Inflation", "desc": "Reduced disposable income & spending", "x": 30, "y": 60, "col": "#0284c7"},
        {"id": "crime", "title": "Crime & Misconduct", "desc": "Fraud, corruption & sexual harassment", "x": 230, "y": 60, "col": "#dc2626"},
        {"id": "skills", "title": "Illiteracy & Skills Shortage", "desc": "Low productivity & training costs", "x": 430, "y": 60, "col": "#d97706"},
        {"id": "resources", "title": "Exhaustion of Resources", "desc": "Water, coal & minerals depletion", "x": 30, "y": 175, "col": "#16a34a"},
        {"id": "dumping", "title": "Dumping & Piracy", "desc": "Unfair import pricing & IP theft", "x": 230, "y": 175, "col": "#9333ea"},
        {"id": "labour", "title": "Strikes & Labour Action", "desc": "Disputes, go-slows & lockouts", "x": 430, "y": 175, "col": "#e11d48"},
    ]
    
    if highlight is None:
        highlight = rng.choice([f["id"] for f in factors])
        
    cards_svg = []
    for f in factors:
        is_hl = (f["id"] == highlight)
        fill = f["col"] if is_hl else "#ffffff"
        text_fill = "#ffffff" if is_hl else "#0f172a"
        sub_fill = "#f8fafc" if is_hl else "#475569"
        border_w = "3" if is_hl else "1.5"
        
        cards_svg.append(f'''
        <g transform="translate({f["x"]}, {f["y"]})">
            <rect width="180" height="95" rx="8" fill="{fill}" stroke="{f["col"]}" stroke-width="{border_w}"/>
            <text x="90" y="28" text-anchor="middle" font-size="10.5" font-weight="bold" fill="{text_fill}">{f["title"]}</text>
            <line x1="12" y1="40" x2="168" y2="40" stroke="{f["col"]}" stroke-opacity="0.4"/>
            <text x="90" y="65" text-anchor="middle" font-size="8.5" fill="{sub_fill}">{f["desc"]}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="290" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">CAPS Grade 11: Contemporary Socio-Economic Challenges</text>
    {"".join(cards_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 290,
        "seed_entropy": f"socio_radar_{seed}_{highlight}",
        "caption": "Primary Contemporary Socio-Economic Factors Impacting Business Operations",
    }


def build_ip_protection_spectrum_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG comparing Copyright, Patents, and Trademarks."""
    rng = random.Random(seed)
    
    pillars = [
        {
            "id": "copyright",
            "title": "COPYRIGHT",
            "protects": "Original creative, artistic & literary works, music, code",
            "duration": "Author lifetime + 50 years",
            "statute": "Copyright Act (Automatic Protection)",
            "x": 25,
            "col": "#0284c7",
        },
        {
            "id": "patent",
            "title": "PATENT",
            "protects": "Inventions, technological processes & scientific apparatus",
            "duration": "Strict 20-year limited period",
            "statute": "Patents Act (Govt Exclusive Grant)",
            "x": 230,
            "col": "#16a34a",
        },
        {
            "id": "trademark",
            "title": "TRADEMARK",
            "protects": "Brand names, logos, unique symbols, slogans & emblems",
            "duration": "Renewable every 10 years (Indefinite)",
            "statute": "Trade Marks Act (CIPC Registration)",
            "x": 435,
            "col": "#9333ea",
        },
    ]
    
    if highlight is None:
        highlight = rng.choice([p["id"] for p in pillars])
        
    cards_svg = []
    for p in pillars:
        is_hl = (p["id"] == highlight)
        fill = "#ffffff" if not is_hl else "#f8fafc"
        border_w = "3" if is_hl else "1.5"
        
        cards_svg.append(f'''
        <g transform="translate({p["x"]}, 60)">
            <rect width="180" height="205" rx="8" fill="{fill}" stroke="{p["col"]}" stroke-width="{border_w}"/>
            <rect x="0" y="0" width="180" height="34" rx="8" fill="{p["col"]}"/>
            <text x="90" y="22" text-anchor="middle" font-size="12" font-weight="bold" fill="#ffffff">{p["title"]}</text>
            
            <text x="12" y="55" font-size="9" font-weight="bold" fill="#0f172a">What It Protects:</text>
            <text x="12" y="72" font-size="8" fill="#334155">{p["protects"][:40]}</text>
            <text x="12" y="86" font-size="8" fill="#334155">{p["protects"][40:]}</text>
            
            <line x1="10" y1="105" x2="170" y2="105" stroke="#e2e8f0"/>
            
            <text x="12" y="125" font-size="9" font-weight="bold" fill="#0f172a">Legal Duration:</text>
            <text x="12" y="142" font-size="8.5" font-weight="bold" fill="{p["col"]}">{p["duration"]}</text>
            
            <line x1="10" y1="158" x2="170" y2="158" stroke="#e2e8f0"/>
            
            <text x="12" y="178" font-size="9" font-weight="bold" fill="#0f172a">Legal Framework:</text>
            <text x="12" y="194" font-size="8" font-style="italic" fill="#64748b">{p["statute"]}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#1e293b" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Solutions to Piracy: Intellectual Property Protection Spectrum</text>
    {"".join(cards_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"ip_spectrum_{seed}_{highlight}",
        "caption": "Comparison of Intellectual Property Protections: Copyright, Patents, and Trademarks",
    }


def build_industrial_relations_escalation_flowchart_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG flowchart illustrating the Labour Relations Act dispute resolution process."""
    rng = random.Random(seed)
    
    stages = [
        {"id": "workplace", "title": "1. Workplace Dispute", "sub": "Negotiation / Forum", "x": 30, "col": "#0284c7"},
        {"id": "ccma", "title": "2. CCMA Referral", "sub": "30-Day Conciliation", "x": 180, "col": "#d97706"},
        {"id": "rights", "title": "3A. Rights Dispute", "sub": "Labour Court / Arb", "x": 330, "y": 70, "col": "#16a34a"},
        {"id": "interest", "title": "3B. Interest Dispute", "sub": "Certificate Issued", "x": 330, "y": 170, "col": "#dc2626"},
        {"id": "action", "title": "4. Protected Action", "sub": "Strike or 48hr Lockout", "x": 480, "y": 170, "col": "#9333ea"},
    ]
    
    if highlight is None:
        highlight = rng.choice(["workplace", "ccma", "rights", "interest", "action"])
        
    elements_svg = []
    
    # Connecting Arrows
    elements_svg.append('<path d="M 150 140 L 180 140" stroke="#94a3b8" stroke-width="2"/>')
    elements_svg.append('<path d="M 300 130 L 330 100" stroke="#94a3b8" stroke-width="2"/>')
    elements_svg.append('<path d="M 300 150 L 330 180" stroke="#94a3b8" stroke-width="2"/>')
    elements_svg.append('<path d="M 450 195 L 480 195" stroke="#94a3b8" stroke-width="2"/>')
    
    # Render Stage 1 (Workplace)
    is_hl = (highlight == "workplace")
    elements_svg.append(f'''
    <g transform="translate(30, 105)">
        <rect width="120" height="70" rx="8" fill="{"#0284c7" if is_hl else "#ffffff"}" stroke="#0284c7" stroke-width="{"3" if is_hl else "1.5"}"/>
        <text x="60" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="{"#ffffff" if is_hl else "#0f172a"}">1. Workplace</text>
        <text x="60" y="50" text-anchor="middle" font-size="8" fill="{"#f8fafc" if is_hl else "#64748b"}">Internal Talks</text>
    </g>
    ''')
    
    # Render Stage 2 (CCMA)
    is_hl = (highlight == "ccma")
    elements_svg.append(f'''
    <g transform="translate(180, 105)">
        <rect width="120" height="70" rx="8" fill="{"#d97706" if is_hl else "#ffffff"}" stroke="#d97706" stroke-width="{"3" if is_hl else "1.5"}"/>
        <text x="60" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="{"#ffffff" if is_hl else "#0f172a"}">2. CCMA</text>
        <text x="60" y="50" text-anchor="middle" font-size="8" fill="{"#f8fafc" if is_hl else "#64748b"}">Conciliation</text>
    </g>
    ''')
    
    # Render Stage 3A (Rights)
    is_hl = (highlight == "rights")
    elements_svg.append(f'''
    <g transform="translate(330, 65)">
        <rect width="120" height="70" rx="8" fill="{"#16a34a" if is_hl else "#ffffff"}" stroke="#16a34a" stroke-width="{"3" if is_hl else "1.5"}"/>
        <text x="60" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="{"#ffffff" if is_hl else "#0f172a"}">3A. Rights Path</text>
        <text x="60" y="50" text-anchor="middle" font-size="8" fill="{"#f8fafc" if is_hl else "#64748b"}">Labour Court</text>
    </g>
    ''')
    
    # Render Stage 3B (Interest)
    is_hl = (highlight == "interest")
    elements_svg.append(f'''
    <g transform="translate(330, 160)">
        <rect width="120" height="70" rx="8" fill="{"#dc2626" if is_hl else "#ffffff"}" stroke="#dc2626" stroke-width="{"3" if is_hl else "1.5"}"/>
        <text x="60" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="{"#ffffff" if is_hl else "#0f172a"}">3B. Interest Path</text>
        <text x="60" y="50" text-anchor="middle" font-size="8" fill="{"#f8fafc" if is_hl else "#64748b"}">Deadlock Cert.</text>
    </g>
    ''')
    
    # Render Stage 4 (Protected Action)
    is_hl = (highlight == "action")
    elements_svg.append(f'''
    <g transform="translate(480, 160)">
        <rect width="130" height="70" rx="8" fill="{"#9333ea" if is_hl else "#ffffff"}" stroke="#9333ea" stroke-width="{"3" if is_hl else "1.5"}"/>
        <text x="65" y="28" text-anchor="middle" font-size="10" font-weight="bold" fill="{"#ffffff" if is_hl else "#0f172a"}">4. Industrial Action</text>
        <text x="65" y="50" text-anchor="middle" font-size="8" fill="{"#f8fafc" if is_hl else "#64748b"}">Protected Strike / Lockout</text>
    </g>
    ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="290" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Labour Relations Act (LRA No. 66 of 1995): Dispute Resolution Sequence</text>
    {"".join(elements_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 290,
        "seed_entropy": f"lra_flow_{seed}_{highlight}",
        "caption": "Statutory Dispute Resolution Escalation Flow Under the Labour Relations Act",
    }


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_socio_question(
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
    """Constructs a fully-formed 6-pillar question for Topic 4: Contemporary Socio-Economic Issues."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""
    
    hints = {
        "tier_1": "Determine which category of socio-economic challenge is addressed (e.g. macro challenges like inflation/poverty, ethical misconduct, piracy solutions, or LRA industrial relations).",
        "tier_2": "Recall statutory definitions under South African law (e.g. Labour Relations Act 66 of 1995, 20-year patent duration, or protected strike procedures).",
        "tier_3": "Match the socio-economic issue (unemployment, inequality, HIV/AIDS, strikes, piracy) to its accurate business impact and CSI response.",
    }
    
    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]
    
    return {
        "id": f"g11_bs_socio_{subskill_id}_{seed}",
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

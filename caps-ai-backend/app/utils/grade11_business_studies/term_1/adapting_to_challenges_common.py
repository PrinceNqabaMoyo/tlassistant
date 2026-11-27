"""Grade 11 Business Studies - Term 1 - Topic 3: Adapting to challenges in the business environment.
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
TOPIC = "Adapting to challenges in the business environment"

# ---------------------------------------------------------------------------
# South African Enterprise Case Studies Bank for Adapting to Challenges
# ---------------------------------------------------------------------------
SA_ADAPTATION_SCENARIOS = [
    {
        "company": "Kallie Solar Systems (Pty) Ltd",
        "leader": "Kallie Botha",
        "industry": "Photovoltaic Inverters & Storage",
        "city": "Centurion, Gauteng",
        "challenge": "Rapid currency depreciation increasing imported lithium battery costs by 28%",
        "adaptation": "Hedging surplus cash into physical commercial property and forward currency contracts",
        "deal_type": "Alliance with Cape Battery Assembly CC",
    },
    {
        "company": "Bontle FMCG Logistics Ltd",
        "leader": "Bontle Molapo",
        "industry": "Cold-Chain Fleet Distribution",
        "city": "Durban Harbour, KwaZulu-Natal",
        "challenge": "Port congestion and fuel price volatility threatening delivery schedules",
        "adaptation": "Investing R4.5m in an integrated IoT fleet tracking and route-optimisation IT management system",
        "deal_type": "Acquisition of Coastal Freight Services (Pty) Ltd",
    },
    {
        "company": "Ubuntu Textiles Manufacturing",
        "leader": "Nomvula Khumalo",
        "industry": "Industrial Protective Workwear",
        "city": "Port Elizabeth, Eastern Cape",
        "challenge": "Cheaper synthetic fabric imports threatening domestic factory sustainability",
        "adaptation": "Signing 3-year fixed-price procurement contracts with domestic Karoo wool farmers",
        "deal_type": "Merger with Amathole Garments to create Southern Apparel Group",
    },
    {
        "company": "Lekoa Agro-Processing CC",
        "leader": "Tshepo Mokoena",
        "industry": "Grain Milling & Animal Feeds",
        "city": "Potchefstroom, North West",
        "challenge": "Frequent drought-induced maize spot price spikes",
        "adaptation": "Active membership and lobbying through the National Agricultural Chamber of Commerce",
        "deal_type": "Strategic alliance with regional silo operators",
    },
    {
        "company": "Maluti Pharma Distributors",
        "leader": "Dr. Sarah van Zyl",
        "industry": "Generic Healthcare & Vaccines",
        "city": "Bloemfontein, Free State",
        "challenge": "Stringent regulatory compliance and licensing delays from supervisory health bodies",
        "adaptation": "Submitting detailed scientific briefs and participating in industry consultative panels",
        "deal_type": "Takeover of Phumelela Medical Supplies by buying 62% controlling shares",
    },
]

# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_environmental_adaptation_tree_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied hierarchical vector SVG showing the 5 Environmental Adaptation Pillars.
    
    Pillars: Information Management, Strategic Responses, Structural Restructuring,
    Flexible Org Design, Direct Influence & CSI.
    """
    rng = random.Random(seed)
    
    pillars = [
        {"id": "info", "title": "Information Mgmt", "sub": "IT, Storage, Retrieval", "x": 30, "color": "#0284c7"},
        {"id": "strat", "title": "Strategic Response", "sub": "Stakeholders, Plans", "x": 150, "color": "#16a34a"},
        {"id": "struct", "title": "Structural Restructure", "sub": "Merger, Acquisition", "x": 270, "color": "#9333ea"},
        {"id": "design", "title": "Flexible Org Design", "sub": "Agile Teams, Culture", "x": 390, "color": "#d97706"},
        {"id": "influence", "title": "Direct Influence & CSI", "sub": "Suppliers, Lobby, CSI", "x": 510, "color": "#dc2626"},
    ]
    
    if highlight is None:
        highlight = rng.choice([p["id"] for p in pillars])
        
    nodes_svg = []
    for p in pillars:
        is_hl = (p["id"] == highlight)
        fill = p["color"] if is_hl else "#f8fafc"
        stroke = p["color"]
        stroke_w = "3" if is_hl else "1.5"
        text_fill = "#ffffff" if is_hl else "#1e293b"
        sub_fill = "#e0f2fe" if is_hl else "#64748b"
        
        # Connection line from central header
        nodes_svg.append(f'<path d="M 320 80 L {p["x"] + 50} 140" stroke="#cbd5e1" stroke-width="2" stroke-dasharray="3,3" fill="none"/>')
        
        # Pillar Card
        nodes_svg.append(f'''
        <g transform="translate({p["x"]}, 140)">
            <rect width="100" height="120" rx="8" fill="{fill}" stroke="{stroke}" stroke-width="{stroke_w}"/>
            <rect x="0" y="0" width="100" height="28" rx="8" fill="{stroke}" opacity="{1.0 if is_hl else 0.15}"/>
            <text x="50" y="18" text-anchor="middle" font-size="10" font-weight="bold" fill="{text_fill}">{p["title"]}</text>
            <text x="50" y="60" text-anchor="middle" font-size="9" fill="{text_fill}">Pillar: {p["id"].upper()}</text>
            <line x1="10" y1="75" x2="90" y2="75" stroke="{stroke}" stroke-opacity="0.4"/>
            <text x="50" y="95" text-anchor="middle" font-size="8" fill="{sub_fill}">{p["sub"]}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="290" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="10" y="10" width="620" height="30" fill="#f1f5f9" rx="6"/>
    <text x="320" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#0f172a">CAPS Grade 11: Business Environmental Adaptation Model</text>
    
    <!-- Central Hub -->
    <rect x="210" y="55" width="220" height="36" rx="8" fill="#1e293b" stroke="#0f172a" stroke-width="2"/>
    <text x="320" y="78" text-anchor="middle" font-size="12" font-weight="bold" fill="#f8fafc">Macro &amp; Market Challenges</text>
    
    {"".join(nodes_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 290,
        "seed_entropy": f"adapt_tree_{seed}_{highlight}",
        "caption": "Hierarchical Model of Environmental Adaptation Strategies",
    }


def build_alliances_mergers_takeovers_continuum_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG comparing Alliances, Acquisitions, Mergers, and Takeovers."""
    rng = random.Random(seed)
    
    categories = [
        {
            "id": "alliance",
            "name": "Strategic Alliance",
            "legal": "Separate Legal Entities",
            "control": "Mutual Agreement & Cooperation",
            "sa_case": "Airline & Telecom Alliances",
            "x": 20,
            "color": "#0284c7",
        },
        {
            "id": "acquisition",
            "name": "Acquisition",
            "legal": "Operates as Subsidiary",
            "control": "Agreed Purchase Price",
            "sa_case": "MTN - Afrihost (50% Stake)",
            "x": 170,
            "color": "#16a34a",
        },
        {
            "id": "merger",
            "name": "Merger",
            "legal": "Single Combined New Business",
            "control": "Share Swapping by Mutual Will",
            "sa_case": "Vodafone - Mannesmann",
            "x": 320,
            "color": "#9333ea",
        },
        {
            "id": "takeover",
            "name": "Takeover",
            "legal": "Controlling Interest Gained",
            "control": "Majority Shares (Can be Hostile)",
            "sa_case": "Vodacom - Neotel (R7bn)",
            "x": 470,
            "color": "#dc2626",
        },
    ]
    
    if highlight is None:
        highlight = rng.choice([c["id"] for c in categories])
        
    cards_svg = []
    for c in categories:
        is_hl = (c["id"] == highlight)
        fill = "#ffffff" if not is_hl else "#f8fafc"
        border_w = "3" if is_hl else "1.5"
        badge_fill = c["color"] if is_hl else "#64748b"
        
        cards_svg.append(f'''
        <g transform="translate({c["x"]}, 75)">
            <rect width="150" height="185" rx="8" fill="{fill}" stroke="{c["color"]}" stroke-width="{border_w}"/>
            <rect x="0" y="0" width="150" height="32" rx="8" fill="{badge_fill}"/>
            <text x="75" y="21" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">{c["name"]}</text>
            
            <text x="12" y="55" font-size="9" font-weight="bold" fill="#0f172a">Legal Structure:</text>
            <text x="12" y="70" font-size="8.5" fill="#334155">{c["legal"]}</text>
            
            <text x="12" y="98" font-size="9" font-weight="bold" fill="#0f172a">Control Basis:</text>
            <text x="12" y="113" font-size="8.5" fill="#334155">{c["control"]}</text>
            
            <line x1="10" y1="130" x2="140" y2="130" stroke="#e2e8f0"/>
            
            <text x="12" y="148" font-size="8" font-weight="bold" fill="{c["color"]}">Curriculum Example:</text>
            <text x="12" y="165" font-size="8.5" font-style="italic" fill="#047857">{c["sa_case"]}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="15" y="12" width="610" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="33" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Comparison: Alliances, Acquisitions, Mergers &amp; Takeovers</text>
    
    <!-- Spectrum Arrow -->
    <path d="M 25 58 L 615 58" stroke="#94a3b8" stroke-width="2"/>
    <text x="35" y="52" font-size="9" font-weight="bold" fill="#64748b">Low Integration (Autonomy Preserved)</text>
    <text x="605" y="52" text-anchor="end" font-size="9" font-weight="bold" fill="#dc2626">High Integration (Complete Control)</text>
    
    {"".join(cards_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"restruct_continuum_{seed}_{highlight}",
        "caption": "Spectrum of Business Restructuring and Collaborative Relationships",
    }


def build_lobbying_and_power_relations_model_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram illustrating Lobbying, Direct Influence, and Power Relations."""
    rng = random.Random(seed)
    
    strategies = [
        {"id": "hedging", "title": "Hedging Against Inflation", "desc": "Surplus into gold, oil, bonds & property", "cx": 120, "cy": 90, "col": "#d97706"},
        {"id": "bargaining", "title": "Management-Union Bargaining", "desc": "Win-win negotiations to avoid strikes", "cx": 520, "cy": 90, "col": "#16a34a"},
        {"id": "supervisory", "title": "Supervisory Body Influence", "desc": "Policy submissions & advocacy debates", "cx": 120, "cy": 220, "col": "#0284c7"},
        {"id": "power", "title": "Strategic Power Relations", "desc": "Large investor board seats & alliances", "cx": 520, "cy": 220, "col": "#9333ea"},
    ]
    
    if highlight is None:
        highlight = rng.choice([s["id"] for s in strategies])
        
    elements_svg = []
    for s in strategies:
        is_hl = (s["id"] == highlight)
        fill = s["col"] if is_hl else "#ffffff"
        text_col = "#ffffff" if is_hl else "#0f172a"
        desc_col = "#f1f5f9" if is_hl else "#475569"
        border_w = "3" if is_hl else "1.5"
        
        # Link line to enterprise center
        elements_svg.append(f'<line x1="320" y1="155" x2="{s["cx"]}" y2="{s["cy"]}" stroke="{s["col"]}" stroke-width="2" stroke-dasharray="4,4"/>')
        
        # Strategy Card
        x = s["cx"] - 95
        y = s["cy"] - 45
        elements_svg.append(f'''
        <g>
            <rect x="{x}" y="{y}" width="190" height="85" rx="8" fill="{fill}" stroke="{s["col"]}" stroke-width="{border_w}"/>
            <text x="{s["cx"]}" y="{y + 24}" text-anchor="middle" font-size="10" font-weight="bold" fill="{text_col}">{s["title"]}</text>
            <line x1="{x + 10}" y1="{y + 34}" x2="{x + 180}" y2="{y + 34}" stroke="{s["col"]}" stroke-opacity="0.4"/>
            <text x="{s["cx"]}" y="{y + 55}" text-anchor="middle" font-size="8.5" fill="{desc_col}">{s["desc"]}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 300" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="300" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="30" fill="#1e293b" rx="6"/>
    <text x="320" y="30" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Direct Environmental Influence, Lobbying &amp; Power Relations</text>
    
    {"".join(elements_svg)}
    
    <!-- Central Enterprise Hub -->
    <circle cx="320" cy="155" r="50" fill="#0f172a" stroke="#38bdf8" stroke-width="3"/>
    <text x="320" y="150" text-anchor="middle" font-size="11" font-weight="bold" fill="#38bdf8">ENTERPRISE</text>
    <text x="320" y="165" text-anchor="middle" font-size="9" fill="#94a3b8">Active Influence</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 300,
        "seed_entropy": f"lobby_model_{seed}_{highlight}",
        "caption": "Mechanisms for Direct Environmental Influence and Strategic Lobbying",
    }


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_adaptation_question(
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
    """Constructs a fully-formed 6-pillar question for Topic 3: Adapting to Challenges."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""
    
    hints = {
        "tier_1": "Determine whether the challenge relates to internal adaptation (e.g. IT, strategic planning, organisational flexibility) or external influence (e.g. lobbying, mergers, CSI).",
        "tier_2": "Examine the specific mechanism under South African CAPS guidelines (e.g. distinction between mergers and takeovers, or hedging against inflation).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }
    
    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]
    
    return {
        "id": f"g11_bs_adapt_{subskill_id}_{seed}",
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

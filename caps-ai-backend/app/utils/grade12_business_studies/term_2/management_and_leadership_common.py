"""Grade 12 Business Studies - Term 2 - Topic 8: Management & leadership.
Common Scenario Bank, SVG Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy with kind: inline_svg
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Management & Leadership Scenario Bank
# ---------------------------------------------------------------------------

LEADERSHIP_SCENARIOS = [
    {
        "name": "Kusile Heavy Engineering (Pty) Ltd",
        "location": "Witbank, Mpumalanga",
        "executive": "Sipho Mthethwa",
        "role": "Operations Managing Director",
        "business_nature": "Heavy fabrication of boiler pressure vessels and mining conveyor structures",
        "workforce": "320 boiler makers, certified welders, and safety technicians",
        "autocratic_trigger": "a catastrophic boiler furnace gas leak requiring immediate total factory evacuation",
        "democratic_trigger": "redesigning the factory floor workflow to reduce component fabrication turnaround by 15%",
        "laissez_faire_trigger": "the metallurgical metallurgy testing laboratory staffed by senior PhD materials engineers",
        "transactional_trigger": "delivering 40 high-pressure steam valves ahead of the tight Eskom maintenance outage deadline",
        "charismatic_trigger": "re-energizing morale following a 3-month regional industrial strike and reassuring staff about plant viability",
    },
    {
        "name": "Mzansi Fintech Innovations Ltd",
        "location": "Rosebank, Johannesburg",
        "executive": "Lerato Khumalo",
        "role": "Chief Executive Officer",
        "business_nature": "Cloud-based digital payment platforms and mobile tap-to-pay apps for township retail merchants",
        "workforce": "110 full-stack software engineers, UX researchers, and cybersecurity analysts",
        "autocratic_trigger": "an active distributed denial-of-service (DDoS) security breach compromising user transaction logs",
        "democratic_trigger": "deciding the product design roadmap for next generation biometrically authenticated payment terminals",
        "laissez_faire_trigger": "an autonomous exploratory artificial intelligence research unit developing algorithmic fraud filters",
        "transactional_trigger": "hitting quarterly merchant sign-up quotas with structured performance bonuses per onboarded store",
        "charismatic_trigger": "pitching the transformative financial inclusion vision to skeptical venture investors and demotivated staff",
    },
    {
        "name": "Sundowns Citrus & Agro-Processing",
        "location": "Patensie, Eastern Cape",
        "executive": "Pieter Bekker",
        "role": "General Packing House Manager",
        "business_nature": "Commercial sorting, chemical waxing, cold-storage, and global export packing of Navel oranges",
        "workforce": "280 seasonal sorting staff, forklift operators, and cold-chain logistics clerks",
        "autocratic_trigger": "an ammonia coolant refrigeration rupture inside Cold Room 3 posing toxic inhalation risks",
        "democratic_trigger": "consulting experienced floor supervisors on ergonomic modifications to fruit conveyor sorting tables",
        "laissez_faire_trigger": "the agricultural soil science and phytosanitary compliance department monitoring export pest thresholds",
        "transactional_trigger": "packing 120,000 export fruit cartons in 72 hours before the refrigerated container ship docks in Port Elizabeth",
        "charismatic_trigger": "inspiring seasonal farmworkers during freezing dawn picking shifts to achieve record export quality grades",
    },
    {
        "name": "Durban Harbour Ship Repairers & Marine",
        "location": "Bayhead, Durban Harbor",
        "executive": "Dev Govender",
        "role": "Marine Engineering Superintendent",
        "business_nature": "Drydock maintenance, marine hull plating repair, and propeller shaft refurbishment",
        "workforce": "190 marine riggers, hydraulic fitters, and certified commercial divers",
        "autocratic_trigger": "an unexpected storm surge snapping drydock docking lines while a 12,000-ton cargo vessel is balanced on keel blocks",
        "democratic_trigger": "evaluating tender specifications for commissioning modern hydraulic plasma-cutting gantry cranes",
        "laissez_faire_trigger": "naval architecture naval architects calculating vessel buoyancy and hydrostatic stability equations",
        "transactional_trigger": "awarding double-time shift incentives to fitters who replace twin diesel crankshafts within a 48-hour turn",
        "charismatic_trigger": "rallying fatigued rigging teams through monsoon winds to complete emergency hull welding before open sea tides",
    },
    {
        "name": "Protea Hospitality & Safari Lodge Group",
        "location": "Hoedspruit, Limpopo",
        "executive": "Sharon van der Merwe",
        "role": "Executive General Manager",
        "business_nature": "Eco-tourism safari lodges, luxury wildlife conservation game drives, and gourmet bush culinary dining",
        "workforce": "140 field rangers, tracker guides, hospitality front-desk hosts, and executive chefs",
        "autocratic_trigger": "a lightning strike igniting a fast-moving savannah bushfire heading towards guest thatched chalets",
        "democratic_trigger": "planning seasonal five-course safari tasting menus combining indigenous marula flavours with European cuisine",
        "laissez_faire_trigger": "the wildlife veterinary anti-poaching aerial surveillance team tracking rhino breeding reserves",
        "transactional_trigger": "granting quarterly guest satisfaction rating bonuses to front-of-house staff achieving 98% TripAdvisor scores",
        "charismatic_trigger": "re-energizing staff dedication and personal warmth after an extended international travel downturn",
    },
    {
        "name": "Bafokeng Platinum Minerals & Beneficiation",
        "location": "Rustenburg, North West",
        "executive": "Tshepo Moloi",
        "role": "General Smelter Operations Manager",
        "business_nature": "Underground platinum group metals extraction, electric arc furnace smelting, and slag refining",
        "workforce": "520 underground miners, electric furnace operators, and environmental geologists",
        "autocratic_trigger": "an underground seismic rockfall event mandating emergency shaft closure and immediate headcount verification",
        "democratic_trigger": "collaborating with safety shop stewards and shift bosses to update zero-harm safety induction modules",
        "laissez_faire_trigger": "an advanced chemical spectrometry assay lab determining precious metal grams per ton in ore samples",
        "transactional_trigger": "distributing quarterly production safety shares for every consecutive 100,000 fatality-free underground shifts",
        "charismatic_trigger": "addressing a mass workforce assembly to instill pride, shared purpose, and communal safety discipline",
    },
    {
        "name": "Soweto Pride Retail & Hypermarket Chain",
        "location": "Jabulani, Soweto",
        "executive": "Busisiwe Nkosi",
        "role": "Retail Operations Director",
        "business_nature": "High-volume supermarket retail, bakery, butchery, and customer money transfer banking kiosks",
        "workforce": "450 cashiers, merchandisers, inventory stock controllers, and security wardens",
        "autocratic_trigger": "an electrical substation transformer fire outside the store triggering emergency roller-door lockdown and customer evacuation",
        "democratic_trigger": "brainstorming with store departmental heads on store promotions to minimize month-end checkout bottlenecks",
        "laissez_faire_trigger": "in-house graphic designers and social media marketing specialists creating viral localized TikTok campaigns",
        "transactional_trigger": "rewarding cashiers with attendance bonuses and scanner velocity vouchers for scanning over 28 items per minute",
        "charismatic_trigger": "inspiring retail team spirit before the chaotic Black Friday super-sale weekend rush",
    },
    {
        "name": "Table Mountain Pharmaceutical Laboratories",
        "location": "Woodstock, Cape Town",
        "executive": "Dr. Ashraf Cassim",
        "role": "Chief Scientific & Production Officer",
        "business_nature": "Manufacturing of sterile intravenous fluids, generic pediatric antibiotics, and chronic cardiovascular tablets",
        "workforce": "160 pharmaceutical chemists, microbiological quality analysts, and sterile packaging operators",
        "autocratic_trigger": "a batch sterility test showing bacterial bioburden contamination in injectable vials requiring an immediate national recall",
        "democratic_trigger": "holding cross-functional forums with validation engineers to select eco-friendly blister packaging polymers",
        "laissez_faire_trigger": "pharmacology formulation scientists researching slow-release tablet binder compounds in advanced sterile labs",
        "transactional_trigger": "granting milestone completion bonuses to registration regulatory officers who fast-track SAHPRA dossier submissions",
        "charismatic_trigger": "inspiring scientists and factory technicians by highlighting how their affordable medicines save South African children's lives",
    },
]


# ---------------------------------------------------------------------------
# Vector SVG Builders (Strict inline_svg policy with dynamic seed variance)
# ---------------------------------------------------------------------------

def build_leadership_styles_spectrum_svg(seed: int, highlight_style: Optional[str] = None) -> str:
    """Builds a clean vector SVG illustrating the leadership continuum from
    Leader Authority (Autocratic) to Employee Freedom (Laissez-Faire).
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    styles = [
        {"name": "Autocratic", "x": 60, "authority": 90, "freedom": 10, "color": "#E53E3E", "desc": "Top-down command"},
        {"name": "Transactional", "x": 200, "authority": 70, "freedom": 30, "color": "#DD6B20", "desc": "KPIs & Rewards"},
        {"name": "Charismatic", "x": 340, "authority": 50, "freedom": 50, "color": "#D69E2E", "desc": "Inspiration & Charm"},
        {"name": "Democratic", "x": 480, "authority": 30, "freedom": 70, "color": "#319795", "desc": "Participative voice"},
        {"name": "Laissez-Faire", "x": 620, "authority": 10, "freedom": 90, "color": "#3182CE", "desc": "Delegated autonomy"},
    ]

    # Dynamic seed variation
    active_idx = rng.randint(0, 4)
    if highlight_style:
        for i, s in enumerate(styles):
            if s["name"].lower() in highlight_style.lower():
                active_idx = i
                break

    nodes_svg = []
    for i, s in enumerate(styles):
        is_active = (i == active_idx)
        stroke_color = s["color"]
        stroke_w = "4" if is_active else "1.5"
        bg_fill = "#FEFCBF" if is_active else "#FFFFFF"
        rx = s["x"]
        badge_text = f"★ FOCUS ({seed % 99 + 1}%)" if is_active else f"{s['authority']}% Auth"

        nodes_svg.append(f"""
        <!-- Style Node: {s['name']} -->
        <g id="node_{s['name'].lower()}">
            <rect x="{rx - 55}" y="110" width="110" height="110" rx="10" fill="{bg_fill}" stroke="{stroke_color}" stroke-width="{stroke_w}"/>
            <circle cx="{rx}" cy="135" r="14" fill="{stroke_color}" fill-opacity="0.15"/>
            <text x="{rx}" cy="139" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="{stroke_color}" text-anchor="middle">{i+1}</text>
            <text x="{rx}" cy="162" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#1A202C" text-anchor="middle">{s['name']}</text>
            <text x="{rx}" cy="180" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#4A5568" text-anchor="middle">{s['desc']}</text>
            <rect x="{rx - 40}" y="194" width="80" height="16" rx="4" fill="{stroke_color}" fill-opacity="0.2"/>
            <text x="{rx}" cy="205" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="{stroke_color}" text-anchor="middle">{badge_text}</text>
        </g>
        """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 320" width="100%" height="100%">
    <defs>
        <linearGradient id="spectrumGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#E53E3E" stop-opacity="0.85"/>
            <stop offset="25%" stop-color="#DD6B20" stop-opacity="0.85"/>
            <stop offset="50%" stop-color="#D69E2E" stop-opacity="0.85"/>
            <stop offset="75%" stop-color="#319795" stop-opacity="0.85"/>
            <stop offset="100%" stop-color="#3182CE" stop-opacity="0.85"/>
        </linearGradient>
        <marker id="arrow" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#4A5568"/>
        </marker>
    </defs>
    
    <!-- Background Canvas -->
    <rect width="760" height="320" rx="14" fill="#F7FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Header Title -->
    <text x="380" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#1A202C" text-anchor="middle">LEADERSHIP BEHAVIOURAL CONTINUUM &amp; STYLES SPECTRUM</text>
    <text x="380" y="52" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" fill="#718096" text-anchor="middle">Relationship between Leader Power / Authority and Subordinate Decision-Making Freedom [REF #{ref_num:05d}]</text>
    
    <!-- Continuum Gradients & Arrows -->
    <rect x="50" y="72" width="660" height="12" rx="6" fill="url(#spectrumGrad)"/>
    
    <!-- Opposing Dimension Labels -->
    <text x="50" y="98" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#C53030">◀ High Managerial Authority</text>
    <text x="710" y="98" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#2B6CB0" text-anchor="end">High Subordinate Freedom ▶</text>
    
    <!-- Connecting Axis Line -->
    <line x1="50" y1="165" x2="710" y2="165" stroke="#CBD5E0" stroke-width="2" stroke-dasharray="4,4"/>
    
    <!-- Style Nodes -->
    {"".join(nodes_svg)}
    
    <!-- Footer Context Bar -->
    <rect x="50" y="246" width="660" height="52" rx="8" fill="#EDF2F7" stroke="#CBD5E0" stroke-width="1"/>
    <text x="65" y="266" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#2D3748">CURRICULUM INVARIANT (CAPS TERM 2):</text>
    <text x="65" y="284" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#4A5568">Effective leadership requires situational agility: matching the style (Autocratic, Transactional, Charismatic, Democratic, Laissez-Faire) to situational urgency, team maturity, and task risk.</text>
</svg>"""
    return svg


def build_management_vs_leadership_balance_svg(seed: int, emphasis: Optional[str] = None) -> str:
    """Builds a vector balance scale comparing Management (Head/Task) vs
    Leadership (Heart/People).
    """
    rng = random.Random(seed)
    ref_num = seed % 100000
    angle = rng.choice([-4, -2, 0, 2, 4])
    if emphasis == "management":
        angle = -3 - (seed % 4)
    elif emphasis == "leadership":
        angle = 3 + (seed % 4)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 340" width="100%" height="100%">
    <defs>
        <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
            <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
        </filter>
    </defs>
    
    <!-- Canvas -->
    <rect width="760" height="340" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title -->
    <text x="380" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">MANAGEMENT VERSUS LEADERSHIP: DUAL ORGANISATIONAL PILLARS</text>
    <text x="380" y="52" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Contrasting Task-Oriented Process Control (Head) with People-Oriented Inspirational Influence (Heart) [REF #{ref_num:05d}]</text>
    
    <!-- Balance Fulcrum Center -->
    <polygon points="380,185 365,260 395,260" fill="#475569"/>
    <circle cx="380" cy="185" r="7" fill="#0F172A"/>
    <rect x="340" y="260" width="80" height="10" rx="3" fill="#334155"/>
    
    <!-- Balance Beam (Rotated slightly by seed) -->
    <g transform="rotate({angle}, 380, 185)">
        <line x1="120" y1="185" x2="640" y2="185" stroke="#334155" stroke-width="6" stroke-linecap="round"/>
        
        <!-- Left Pan Strings & Tray: MANAGEMENT -->
        <line x1="150" y1="185" x2="130" y2="245" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="210" y1="185" x2="230" y2="245" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="120" y1="245" x2="240" y2="245" stroke="#475569" stroke-width="4" stroke-linecap="round"/>
        
        <!-- Right Pan Strings & Tray: LEADERSHIP -->
        <line x1="550" y1="185" x2="530" y2="245" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="610" y1="185" x2="630" y2="245" stroke="#94A3B8" stroke-width="1.5"/>
        <line x1="520" y1="245" x2="640" y2="245" stroke="#475569" stroke-width="4" stroke-linecap="round"/>
    </g>
    
    <!-- Left Pillar Card: MANAGEMENT -->
    <g transform="translate(40, 75)" filter="url(#shadow)">
        <rect width="250" height="195" rx="10" fill="#FFFFFF" stroke="#0284C7" stroke-width="2"/>
        <rect width="250" height="34" rx="10" fill="#0284C7"/>
        <text x="125" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">MANAGEMENT (The Head)</text>
        
        <text x="16" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Core Focus:</text>
        <text x="80" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Order, Targets &amp; Stability</text>
        
        <text x="16" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Approach:</text>
        <text x="80" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Instructional, Positional Authority</text>
        
        <text x="16" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Execution:</text>
        <text x="80" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Follows &amp; Administers Plans</text>
        
        <text x="16" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Actions:</text>
        <text x="80" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Controls Process &amp; Resources</text>
        
        <text x="16" y="144" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Orientation:</text>
        <text x="80" y="144" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Task-Oriented ("How &amp; When")</text>
        
        <rect x="14" y="160" width="222" height="24" rx="5" fill="#E0F2FE"/>
        <text x="125" y="176" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#0284C7" text-anchor="middle">Keywords: Administer, Direct, Control</text>
    </g>
    
    <!-- Right Pillar Card: LEADERSHIP -->
    <g transform="translate(470, 75)" filter="url(#shadow)">
        <rect width="250" height="195" rx="10" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
        <rect width="250" height="34" rx="10" fill="#059669"/>
        <text x="125" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">LEADERSHIP (The Heart)</text>
        
        <text x="16" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Core Focus:</text>
        <text x="80" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Vision, Mission &amp; Change</text>
        
        <text x="16" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Approach:</text>
        <text x="80" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Inspirational, Personal Influence</text>
        
        <text x="16" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Execution:</text>
        <text x="80" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Fosters Creativity &amp; Innovation</text>
        
        <text x="16" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Actions:</text>
        <text x="80" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Empowers &amp; Unlocks Potential</text>
        
        <text x="16" y="144" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Orientation:</text>
        <text x="80" y="144" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">People-Oriented ("What &amp; Why")</text>
        
        <rect x="14" y="160" width="222" height="24" rx="5" fill="#D1FAE5"/>
        <text x="125" y="176" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#059669" text-anchor="middle">Keywords: Inspire, Guide, Transform</text>
    </g>
    
    <!-- Footer Note -->
    <rect x="120" y="285" width="520" height="40" rx="8" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="380" y="303" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#334155" text-anchor="middle">EXAM NOTE: A successful enterprise requires BOTH strong management AND inspirational leadership.</text>
    <text x="380" y="318" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Managers administer processes to hit daily targets; leaders motivate people to transcend challenges.</text>
</svg>"""
    return svg


def build_situational_leadership_grid_svg(seed: int, active_quadrant: Optional[str] = None) -> str:
    """Builds a 2x2 Situational Leadership Model vector SVG mapping Directive
    Behavior (Task) against Supportive Behavior (Relationship).
    """
    rng = random.Random(seed)
    ref_num = seed % 100000
    quads = ["S1", "S2", "S3", "S4"]
    chosen_q = active_quadrant if active_quadrant in quads else rng.choice(quads)

    def q_props(qid: str):
        is_sel = (qid == chosen_q)
        return {
            "stroke": "#D97706" if is_sel else "#94A3B8",
            "stroke_w": "3" if is_sel else "1.5",
            "fill": "#FEF3C7" if is_sel else "#FFFFFF",
            "badge": f"★ ACTIVE FOCUS ({seed % 89 + 10}%)" if is_sel else "",
        }

    p1 = q_props("S1")
    p2 = q_props("S2")
    p3 = q_props("S3")
    p4 = q_props("S4")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="100%" height="100%">
    <!-- Canvas -->
    <rect width="760" height="360" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Header -->
    <text x="380" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">SITUATIONAL LEADERSHIP THEORY (HERSEY &amp; BLANCHARD)</text>
    <text x="380" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Adapting Leadership Behaviour to Follower Competence and Commitment (Maturity Level) [REF #{ref_num:05d}]</text>
    
    <!-- Main 2x2 Grid Area -->
    <g transform="translate(100, 60)">
        <!-- Axes -->
        <line x1="0" y1="210" x2="480" y2="210" stroke="#334155" stroke-width="2.5"/>
        <line x1="0" y1="210" x2="0" y2="0" stroke="#334155" stroke-width="2.5"/>
        <line x1="240" y1="0" x2="240" y2="210" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4,4"/>
        <line x1="0" y1="105" x2="480" y2="105" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="4,4"/>
        
        <!-- Axis Labels -->
        <text x="240" y="235" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#334155" text-anchor="middle">DIRECTIVE BEHAVIOUR (TASK FOCUS) ▶</text>
        <text x="-15" y="105" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#334155" text-anchor="middle" transform="rotate(-90, -15, 105)">▲ SUPPORTIVE BEHAVIOUR (RELATIONSHIP FOCUS)</text>
        
        <!-- Q3: Top Left - Supporting / Participating (Low Task, High Relationship) -->
        <rect x="10" y="10" width="220" height="85" rx="8" fill="{p3['fill']}" stroke="{p3['stroke']}" stroke-width="{p3['stroke_w']}"/>
        <text x="20" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#047857">S3: SUPPORTING / PARTICIPATING</text>
        <text x="20" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Low Task / High Relationship</text>
        <text x="20" y="66" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Facilitating, consulting &amp; shared ideas</text>
        <text x="20" y="82" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#047857">Target: M3 Competent but hesitant followers {p3['badge']}</text>
        
        <!-- Q2: Top Right - Coaching / Selling (High Task, High Relationship) -->
        <rect x="250" y="10" width="220" height="85" rx="8" fill="{p2['fill']}" stroke="{p2['stroke']}" stroke-width="{p2['stroke_w']}"/>
        <text x="260" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#B45309">S2: COACHING / SELLING</text>
        <text x="260" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• High Task / High Relationship</text>
        <text x="260" y="66" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Explaining decisions, encouraging inputs</text>
        <text x="260" y="82" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#B45309">Target: M2 Developing workers {p2['badge']}</text>
        
        <!-- Q4: Bottom Left - Delegating (Low Task, Low Relationship) -->
        <rect x="10" y="115" width="220" height="85" rx="8" fill="{p4['fill']}" stroke="{p4['stroke']}" stroke-width="{p4['stroke_w']}"/>
        <text x="20" y="137" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#1D4ED8">S4: DELEGATING</text>
        <text x="20" y="155" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Low Task / Low Relationship</text>
        <text x="20" y="171" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Hands-off trust, autonomous execution</text>
        <text x="20" y="187" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#1D4ED8">Target: M4 Expert, committed followers {p4['badge']}</text>
        
        <!-- Q1: Bottom Right - Directing / Telling (High Task, Low Relationship) -->
        <rect x="250" y="115" width="220" height="85" rx="8" fill="{p1['fill']}" stroke="{p1['stroke']}" stroke-width="{p1['stroke_w']}"/>
        <text x="260" y="137" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#B91C1C">S1: DIRECTING / TELLING</text>
        <text x="260" y="155" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• High Task / Low Relationship</text>
        <text x="260" y="171" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Specific instructions, close supervision</text>
        <text x="260" y="187" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#B91C1C">Target: M1 Inexperienced / Crisis {p1['badge']}</text>
    </g>
    
    <!-- Follower Maturity Scale Across Bottom -->
    <g transform="translate(100, 305)">
        <rect x="0" y="0" width="480" height="26" rx="6" fill="#E2E8F0"/>
        <text x="60" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#1D4ED8" text-anchor="middle">M4: High Maturity</text>
        <text x="180" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857" text-anchor="middle">M3: Moderate-High</text>
        <text x="300" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#B45309" text-anchor="middle">M2: Low-Moderate</text>
        <text x="420" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#B91C1C" text-anchor="middle">M1: Low Maturity</text>
    </g>
    
    <!-- Legend / Sidebar Info -->
    <g transform="translate(600, 75)">
        <rect width="140" height="240" rx="8" fill="#FFFFFF" stroke="#CBD5E1"/>
        <text x="70" y="24" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="middle">MATURITY AXIS</text>
        
        <text x="12" y="52" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#B91C1C">M1: Incompetent</text>
        <text x="12" y="66" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" fill="#64748B">Unable &amp; unwilling</text>
        
        <text x="12" y="96" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#B45309">M2: Enthusiastic</text>
        <text x="12" y="110" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" fill="#64748B">Unable but willing</text>
        
        <text x="12" y="140" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#047857">M3: Reluctant</text>
        <text x="12" y="154" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" fill="#64748B">Able but insecure</text>
        
        <text x="12" y="184" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#1D4ED8">M4: Autonomous</text>
        <text x="12" y="198" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" fill="#64748B">Able &amp; confident</text>
        
        <rect x="8" y="214" width="124" height="18" rx="4" fill="#FEF3C7"/>
        <text x="70" y="227" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="#D97706" text-anchor="middle">Active: {chosen_q}</text>
    </g>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# 6-Pillar Question Construction Helper
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    title: str,
    prompt: str,
    options: List[str],
    correct_idx: int,
    explanation: str,
    hints: List[str],
    diagram_svg: str,
    misconception_tags: List[str],
    difficulty: str = "medium",
    duration_mins: int = 5,
    caps_weight: int = 15,
) -> Dict[str, Any]:
    """Assembles a valid question payload adhering 100% to the 6-pillar contract."""
    labels = ["A", "B", "C", "D"]
    correct_letter = labels[correct_idx]
    correct_answer = options[correct_idx]

    schema_rows = []
    for i, opt in enumerate(options):
        is_correct = (i == correct_idx)
        schema_rows.append({
            "code": labels[i],
            "description": opt,
            "allocated_marks": 2 if is_correct else 0,
            "condition": "Award 2 marks for correct choice." if is_correct else "Incorrect option.",
        })

    marking_schema = {
        "total_marks": 2,
        "criteria": [
            "Accurate diagnosis of management and leadership concepts, styles, theories, and personal attitudes.",
            "Correct application of South African CAPS Term 2 Business Studies curriculum criteria.",
        ],
        "rubric": schema_rows,
    }

    return {
        "title": title,
        "topic": "Management & leadership",
        "subskill": subskill_id,
        "mode": f"elementary_{subskill_id}",
        "term": 2,
        "grade": 12,
        "subject": "Business Studies",
        "caps_weight_percent": caps_weight,
        "suggested_duration_mins": duration_mins,
        "difficulty": difficulty,
        "question_text": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "correct_index": correct_idx,
        "correct_letter": correct_letter,
        "explanation": explanation,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": marking_schema,
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": diagram_svg,
            "diagram_role": "context",
        },
        "learning_aid": {
            "concept_summary": "Distinguishing between management and leadership, applying the 5 leadership styles, understanding situational and transformational theories, and recognizing the power of personal attitude.",
            "exam_tip": "In Section C essays, always provide introduction and conclusion headings for layout marks (LASO) and support leadership styles with practical workplace applications.",
        },
    }

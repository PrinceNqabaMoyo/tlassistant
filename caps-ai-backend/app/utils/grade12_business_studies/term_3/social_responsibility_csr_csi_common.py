"""Grade 12 Business Studies Term 3 Topic 2: Social responsibility & corporate citizenship CSR & CSI.
Common Scenarios Bank, 6-Pillar Contract Formatter, and Vector 2D SVG Visual Builders.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for CSR & CSI
# ---------------------------------------------------------------------------

ENTERPRISE_CSR_BANK: List[Dict[str, Any]] = [
    {
        "company": "Sizwe Platinum Resources Ltd",
        "sector": "Mining & Natural Resources",
        "province": "North West (Rustenburg)",
        "employees": 3200,
        "director": "Dr. Mandla Zulu (Chief Sustainability Officer)",
        "csi_project": "Community Solar Microgrids & Clean Borehole Water Network",
        "focus_area": "Community Infrastructure & Environmental Sustainability",
        "annual_csi_budget": "R14,500,000",
    },
    {
        "company": "Kopanong Retail Supermarkets Group",
        "sector": "Fast-Moving Consumer Goods",
        "province": "Gauteng (Soweto & Johannesburg)",
        "employees": 1850,
        "director": "Lindiwe Dlamini (Corporate Social Responsibility Head)",
        "csi_project": "Township Spaza Shop Cold-Chain Mentorship & Food Security Hubs",
        "focus_area": "SMME Development & Poverty Alleviation",
        "annual_csi_budget": "R8,200,000",
    },
    {
        "company": "Ubuntu Health & Pharmaceuticals Ltd",
        "sector": "Healthcare & Biotechnology",
        "province": "KwaZulu-Natal (eThekwini)",
        "employees": 940,
        "director": "Dr. Farhad Patel (Medical Affairs & CSI Lead)",
        "csi_project": "Mobile Maternal Wellness & Pediatric TB Screening Clinics",
        "focus_area": "Healthcare & Community Wellness",
        "annual_csi_budget": "R6,800,000",
    },
    {
        "company": "Cape Wind Technologies & Renewable Energy",
        "sector": "Clean Energy & Engineering",
        "province": "Western Cape (Saldanha Bay)",
        "employees": 410,
        "director": "Helena Venter (Head of ESG & Stakeholder Engagement)",
        "csi_project": "Technical High School Robotics & Wind Turbine STEM Labs",
        "focus_area": "Education & Youth Skills Development",
        "annual_csi_budget": "R4,900,000",
    },
    {
        "company": "Matome Citrus & Subtropical Farms",
        "sector": "Commercial Agriculture & Food Processing",
        "province": "Limpopo (Levubu & Tzaneen)",
        "employees": 680,
        "director": "Matome Mabasa (Operations & CSI Coordinator)",
        "csi_project": "Drip Irrigation Technology Transfer to Emerging Smallholder Farmers",
        "focus_area": "Rural Economic Revitalization & Water Conservation",
        "annual_csi_budget": "R3,750,000",
    },
    {
        "company": "Ekurhuleni Heavy Metals & Foundries Corp",
        "sector": "Industrial Manufacturing",
        "province": "Gauteng (Germiston)",
        "employees": 1150,
        "director": "Siphiwe Cele (General Manager: Safety & Community Affairs)",
        "csi_project": "Bursary Scheme for Disadvantaged Technical College Apprentices",
        "focus_area": "Education & Technical Artisanal Training",
        "annual_csi_budget": "R5,600,000",
    },
    {
        "company": "Highveld Pulp & Sustainable Paper Ltd",
        "sector": "Forestry & Paper Production",
        "province": "Mpumalanga (Ngodwana)",
        "employees": 890,
        "director": "Johan Steyn (Director of Environmental & Social Governance)",
        "csi_project": "Indigenous Wetlands Rehabilitation & Community Paper Recycling Cooperatives",
        "focus_area": "Environmental Conservation & Biodiversity Protection",
        "annual_csi_budget": "R4,200,000",
    },
    {
        "company": "Algoa Marine Shipping & Logistics",
        "sector": "Maritime Freight & Harbor Logistics",
        "province": "Eastern Cape (Gqeberha)",
        "employees": 520,
        "director": "Zola Ndlovu (Director: Corporate Affairs)",
        "csi_project": "Youth Maritime Skills Academy & Coastal Fisherfolk Micro-Finance",
        "focus_area": "Skills Development & Marine Ecosystem Stewardship",
        "annual_csi_budget": "R3,900,000",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_triple_bottom_line_venn_svg(
    active_segment: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG for Triple Bottom Line (TBL) Accounting:
    People (Social), Planet (Environmental), and Profit (Economic).
    """
    seed_val = seed if seed is not None else 101
    rng = random.Random(seed_val)
    tbl_token = f"TBL-{seed_val % 10000:04d}"
    shift = (seed_val % 5) - 2

    # 3 Circle Centers in equilateral arrangement
    c1_x, c1_y = 200, 195  # People (Top-Left)
    c2_x, c2_y = 380, 195  # Planet (Top-Right)
    c3_x, c3_y = 290, 315  # Profit (Bottom-Center)
    r = 115 + (seed_val % 3)

    act = (active_segment or "").lower()
    hl_people = "people" in act or "social" in act
    hl_planet = "planet" in act or "environ" in act
    hl_profit = "profit" in act or "econom" in act

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 440" width="100%">
    <defs>
        <linearGradient id="headerGradTBL" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#064E3B"/>
            <stop offset="100%" stop-color="#047857"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="440" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradTBL)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">TRIPLE BOTTOM LINE ACCOUNTING (THE 3Ps)</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#A7F3D0">People, Planet &amp; Profit — Integrated Sustainability Framework ({tbl_token})</text>
    
    <!-- Circle 1: People (Social Equity) -->
    <circle cx="{c1_x}" cy="{c1_y}" r="{r}" fill="#3B82F6" fill-opacity="{ '0.40' if hl_people else '0.22' }" stroke="#1D4ED8" stroke-width="{ '3' if hl_people else '1.8' }"/>
    
    <!-- Circle 2: Planet (Environmental Stewardship) -->
    <circle cx="{c2_x}" cy="{c2_y}" r="{r}" fill="#10B981" fill-opacity="{ '0.40' if hl_planet else '0.22' }" stroke="#047857" stroke-width="{ '3' if hl_planet else '1.8' }"/>
    
    <!-- Circle 3: Profit (Economic Prosperity) -->
    <circle cx="{c3_x}" cy="{c3_y}" r="{r}" fill="#F59E0B" fill-opacity="{ '0.40' if hl_profit else '0.22' }" stroke="#D97706" stroke-width="{ '3' if hl_profit else '1.8' }"/>
    
    <!-- Labels for Primary Pillars -->
    <text x="160" y="150" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#1E3A8A" text-anchor="middle">PEOPLE</text>
    <text x="160" y="167" font-family="Arial, sans-serif" font-size="9.5" fill="#3B82F6" text-anchor="middle">Social Equity &amp; Welfare</text>
    
    <text x="420" y="150" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#065F46" text-anchor="middle">PLANET</text>
    <text x="420" y="167" font-family="Arial, sans-serif" font-size="9.5" fill="#059669" text-anchor="middle">Ecological Balance</text>
    
    <text x="290" y="385" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#92400E" text-anchor="middle">PROFIT</text>
    <text x="290" y="402" font-family="Arial, sans-serif" font-size="9.5" fill="#D97706" text-anchor="middle">Economic Value &amp; Viability</text>
    
    <!-- Intersecting Zones -->
    <!-- Bearable (People + Planet) -->
    <rect x="250" y="145" width="80" height="22" rx="4" fill="#FFFFFF" fill-opacity="0.9" stroke="#94A3B8" stroke-width="1"/>
    <text x="290" y="160" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">BEARABLE</text>
    
    <!-- Equitable (People + Profit) -->
    <rect x="180" y="270" width="80" height="22" rx="4" fill="#FFFFFF" fill-opacity="0.9" stroke="#94A3B8" stroke-width="1"/>
    <text x="220" y="285" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">EQUITABLE</text>
    
    <!-- Viable (Planet + Profit) -->
    <rect x="320" y="270" width="80" height="22" rx="4" fill="#FFFFFF" fill-opacity="0.9" stroke="#94A3B8" stroke-width="1"/>
    <text x="360" y="285" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">VIABLE</text>
    
    <!-- Central Hub: Sustainability -->
    <circle cx="290" cy="235" r="34" fill="#FFFFFF" stroke="#0F172A" stroke-width="2.5"/>
    <text x="290" y="232" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#0F172A" text-anchor="middle">SUSTAINABLE</text>
    <text x="290" y="246" font-family="Arial, sans-serif" font-size="8" fill="#047857" text-anchor="middle">NEXUS</text>
</svg>"""
    return svg.strip()


def build_csr_vs_csi_comparison_matrix_svg(
    active_column: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG comparing Corporate Social Responsibility (CSR)
    against Corporate Social Investment (CSI).
    """
    seed_val = seed if seed is not None else 102
    rng = random.Random(seed_val)
    cmp_token = f"CMP-{seed_val % 10000:04d}"
    hl_csr = bool(active_column and "csr" in active_column.lower())
    hl_csi = bool(active_column and "csi" in active_column.lower())

    col_w = 260
    col_h = 330
    y_col = 75

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <linearGradient id="headerGradCSR" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#1E3A8A"/>
            <stop offset="100%" stop-color="#0284C7"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradCSR)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">CSR vs CSI: OPERATIONAL &amp; STRATEGIC DISTINCTION</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#BAE6FD">Internal Holistic Governance vs External Philanthropic Capital ({cmp_token})</text>
    
    <!-- Left Column: Corporate Social Responsibility (CSR) -->
    <rect x="20" y="{y_col}" width="{col_w}" height="{col_h}" rx="10" fill="{ '#EFF6FF' if hl_csr else '#F8FAFC' }" stroke="{ '#2563EB' if hl_csr else '#CBD5E1' }" stroke-width="{ '2.5' if hl_csr else '1' }"/>
    <rect x="20" y="{y_col}" width="{col_w}" height="42" rx="8" fill="#1E40AF"/>
    <text x="150" y="{y_col + 26}" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">CORPORATE SOCIAL RESPONSIBILITY (CSR)</text>
    
    <g transform="translate(32, {y_col + 56})">
        <text x="0" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">1. Nature &amp; Scope:</text>
        <text x="0" y="34" font-family="Arial, sans-serif" font-size="10" fill="#475569">Broad, ongoing business philosophy</text>
        <text x="0" y="48" font-family="Arial, sans-serif" font-size="10" fill="#475569">embedded into all core operations.</text>
        
        <text x="0" y="78" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">2. Operational Focus:</text>
        <text x="0" y="94" font-family="Arial, sans-serif" font-size="10" fill="#475569">Both internal (workers, health, fair</text>
        <text x="0" y="108" font-family="Arial, sans-serif" font-size="10" fill="#475569">wages) and external (suppliers/market).</text>
        
        <text x="0" y="138" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">3. Core Objective:</text>
        <text x="0" y="154" font-family="Arial, sans-serif" font-size="10" fill="#475569">Conduct commercial trading ethically</text>
        <text x="0" y="168" font-family="Arial, sans-serif" font-size="10" fill="#475569">and minimize environmental harm.</text>
        
        <text x="0" y="198" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#1E293B">4. Integration:</text>
        <text x="0" y="214" font-family="Arial, sans-serif" font-size="10" fill="#475569">Governs business ethics, labor relations,</text>
        <text x="0" y="228" font-family="Arial, sans-serif" font-size="10" fill="#475569">supply chain, and King IV compliance.</text>
    </g>
    
    <!-- Right Column: Corporate Social Investment (CSI) -->
    <rect x="300" y="{y_col}" width="{col_w}" height="{col_h}" rx="10" fill="{ '#ECFDF5' if hl_csi else '#F8FAFC' }" stroke="{ '#059669' if hl_csi else '#CBD5E1' }" stroke-width="{ '2.5' if hl_csi else '1' }"/>
    <rect x="300" y="{y_col}" width="{col_w}" height="42" rx="8" fill="#065F46"/>
    <text x="430" y="{y_col + 26}" font-family="Arial, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">CORPORATE SOCIAL INVESTMENT (CSI)</text>
    
    <g transform="translate(312, {y_col + 56})">
        <text x="0" y="18" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#064E3B">1. Nature &amp; Scope:</text>
        <text x="0" y="34" font-family="Arial, sans-serif" font-size="10" fill="#475569">Specific projects funded by company money,</text>
        <text x="0" y="48" font-family="Arial, sans-serif" font-size="10" fill="#475569">resources, or employee volunteering.</text>
        
        <text x="0" y="78" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#064E3B">2. Operational Focus:</text>
        <text x="0" y="94" font-family="Arial, sans-serif" font-size="10" fill="#475569">Primarily external, targeting local</text>
        <text x="0" y="108" font-family="Arial, sans-serif" font-size="10" fill="#475569">communities and underprivileged groups.</text>
        
        <text x="0" y="138" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#064E3B">3. Core Objective:</text>
        <text x="0" y="154" font-family="Arial, sans-serif" font-size="10" fill="#475569">Uplift community welfare, develop skills,</text>
        <text x="0" y="168" font-family="Arial, sans-serif" font-size="10" fill="#475569">and build social capital without profits.</text>
        
        <text x="0" y="198" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#064E3B">4. Integration:</text>
        <text x="0" y="214" font-family="Arial, sans-serif" font-size="10" fill="#475569">Schools, clinics, bursaries, SMMEs,</text>
        <text x="0" y="228" font-family="Arial, sans-serif" font-size="10" fill="#475569">and B-BBEE SED scorecard compliance.</text>
    </g>
</svg>"""
    return svg.strip()


def build_csi_project_lifecycle_funnel_svg(
    active_stage: Optional[int] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector SVG showing the 6-stage lifecycle of a sustainable CSI project:
    1. Needs Audit -> 2. Project Design -> 3. Resource Allocation -> 4. Execution -> 5. Impact Monitoring -> 6. Community Handover.
    """
    seed_val = seed if seed is not None else 103
    rng = random.Random(seed_val)
    funnel_token = f"CSI-{seed_val % 10000:04d}"
    hl_stage = active_stage if active_stage is not None else (rng.randint(1, 6))

    stages = [
        {"num": 1, "title": "Community Needs Audit", "sub": "Participatory Assessment & Baseline Data"},
        {"num": 2, "title": "Project Design & Budget", "sub": "Clear Goals, KPIs & NGO Partnership"},
        {"num": 3, "title": "Resource Allocation", "sub": "Capital, Volunteer Hours & Equipment Mobilized"},
        {"num": 4, "title": "Operational Execution", "sub": "Transparent Rollout & Steering Committee"},
        {"num": 5, "title": "Impact Monitoring & Audit", "sub": "Social ROI, Output Verification & Review"},
        {"num": 6, "title": "Sustainable Community Handover", "sub": "Local Ownership & Long-Term Independence"},
    ]

    cards_svg = []
    y_start = 72
    box_h = 48
    gap = 10

    for i, s in enumerate(stages):
        y = y_start + i * (box_h + gap)
        is_hl = (s["num"] == hl_stage)
        bg = "#ECFDF5" if is_hl else "#F8FAFC"
        border = "#059669" if is_hl else "#CBD5E1"
        badge_bg = "#047857" if is_hl else "#475569"
        title_col = "#064E3B" if is_hl else "#0F172A"

        card = f"""
        <!-- Stage {s['num']} -->
        <rect x="40" y="{y}" width="500" height="{box_h}" rx="8" fill="{bg}" stroke="{border}" stroke-width="{'2.5' if is_hl else '1'}"/>
        <circle cx="72" cy="{y + box_h//2}" r="15" fill="{badge_bg}"/>
        <text x="72" y="{y + box_h//2 + 4}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s['num']}</text>
        <text x="104" y="{y + 20}" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="{title_col}">{s['title']}</text>
        <text x="104" y="{y + 36}" font-family="Arial, sans-serif" font-size="10" fill="#64748B">{s['sub']}</text>
        """
        cards_svg.append(card)

        # Connector arrow
        if i < len(stages) - 1:
            y_arr = y + box_h
            cards_svg.append(f"""
            <line x1="290" y1="{y_arr}" x2="290" y2="{y_arr + gap}" stroke="#94A3B8" stroke-width="1.8" marker-end="url(#arrowCSI)"/>
            """)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 580 430" width="100%">
    <defs>
        <marker id="arrowCSI" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="5" markerHeight="5" orient="auto-start-reverse">
            <path d="M 0 0 L 10 5 L 0 10 z" fill="#94A3B8"/>
        </marker>
        <linearGradient id="headerGradLifecycle" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#14532D"/>
            <stop offset="100%" stop-color="#16A34A"/>
        </linearGradient>
    </defs>
    <!-- Background Canvas -->
    <rect width="580" height="430" rx="12" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title Banner -->
    <rect x="15" y="14" width="550" height="44" rx="8" fill="url(#headerGradLifecycle)"/>
    <text x="25" y="35" font-family="Arial, sans-serif" font-size="14" font-weight="bold" fill="#FFFFFF">CSI PROJECT LIFECYCLE &amp; SUSTAINABILITY FUNNEL</text>
    <text x="25" y="48" font-family="Arial, sans-serif" font-size="9.5" fill="#BBF7D0">End-to-End Social Investment Architecture ({funnel_token})</text>
    
    <!-- Lifecycle Stages -->
    {''.join(cards_svg)}
</svg>"""
    return svg.strip()


# ---------------------------------------------------------------------------
# 6-Pillar Contract Universal Question Formatter
# ---------------------------------------------------------------------------

def make_6pillar_question(
    title: str,
    prompt: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    subskill_id: str,
    misconception_tag: str,
    blooms_level: str = "Applying",
    diagram_spec: Optional[Dict[str, Any]] = None,
    hints: Optional[List[str]] = None,
    term: int = 3,
) -> Dict[str, Any]:
    """Helper to assemble a fully-compliant 6-Pillar question dictionary for Grade 12 Business Studies Topic 2."""
    if not hints:
        hints = [
            f"Analyze the scenario from the perspective of South African corporate citizenship ({title}).",
            "Distinguish between internal operational responsibility (CSR) and external community investment (CSI) or Triple Bottom Line dimensions.",
            "Eliminate choices that confuse internal CSR governance with external CSI community projects or swap Triple Bottom Line pillars.",
        ]

    # Deterministic fallback option shuffling verification
    if correct_answer not in options:
        options = [correct_answer] + options[:3]

    q: Dict[str, Any] = {
        "title": title,
        "prompt": prompt,
        "question": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "subskill_id": subskill_id,
        "misconception_tag": misconception_tag,
        "blooms_level": blooms_level,
        "term": term,
        "caps_weight_percent": 12,
        "suggested_duration_mins": 3,
        "hints": hints,
        "marking_schema": {
            "max_marks": 2,
            "steps": [
                {
                    "step_number": 1,
                    "description": "Correctly applies corporate citizenship principles or evaluates CSR/CSI strategy.",
                    "marks": 2,
                }
            ],
        },
    }

    if diagram_spec:
        q["diagram_spec"] = diagram_spec

    return q

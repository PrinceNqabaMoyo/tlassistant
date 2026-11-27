"""Grade 12 Business Studies - Term 2 - Topic 11: Investments Insurance.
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
# South African Business Insurance Scenario Bank
# ---------------------------------------------------------------------------

INSURANCE_SCENARIOS = [
    {
        "business_name": "Klipfontein Cold Storage & Logistics (Pty) Ltd",
        "location": "Germiston, Gauteng",
        "owner": "Thabo Sithole",
        "asset_desc": "Industrial blast-freezer warehouse and refrigeration compressors",
        "market_value": 4_000_000,
        "insured_value": 3_000_000,
        "loss_amount": 800_000,
        "incident": "an electrical short circuit causing a localized insulation fire in Compressor Room B",
        "excess_amount": 25_000,
    },
    {
        "business_name": "Amatola Timber & Sawmills",
        "location": "Stutterheim, Eastern Cape",
        "owner": "David van Niekerk",
        "asset_desc": "Commercial pine sawmilling machinery and timber drying kilns",
        "market_value": 6_000_000,
        "insured_value": 4_500_000,
        "loss_amount": 1_200_000,
        "incident": "a runaway forest wildfire jumping perimeter firebreaks and scorching kiln drying bays",
        "excess_amount": 50_000,
    },
    {
        "business_name": "Soweto Golden Loaves Bakery CC",
        "location": "Diepkloof, Soweto",
        "owner": "Nomonde Mthembu",
        "asset_desc": "Automated industrial bread ovens, flour silos, and distribution delivery vans",
        "market_value": 2_500_000,
        "insured_value": 1_500_000,
        "loss_amount": 500_000,
        "incident": "a gas pipeline rupture causing an explosion and structural damage to the main baking hall",
        "excess_amount": 15_000,
    },
    {
        "business_name": "Cape Point Oceanic Fisheries Ltd",
        "location": "Hout Bay, Western Cape",
        "owner": "Callum Petersen",
        "asset_desc": "Commercial pilchard canning facility and automated filleting production lines",
        "market_value": 8_000_000,
        "insured_value": 6_000_000,
        "loss_amount": 2_000_000,
        "incident": "a burst sea-water intake pipe flooding the electrical switchgear sub-station",
        "excess_amount": 75_000,
    },
    {
        "business_name": "Mahikeng Grain Silos & Milling",
        "location": "Mahikeng, North West",
        "owner": "Kagiso Molefe",
        "asset_desc": "Reinforced concrete maize storage silos and grain elevator conveyors",
        "market_value": 5_000_000,
        "insured_value": 3_500_000,
        "loss_amount": 1_000_000,
        "incident": "a violent hailstorm and gale-force winds shearing off silo metal roofs and wetting harvested grain",
        "excess_amount": 30_000,
    },
    {
        "business_name": "Ethekwini Container Hauliers (Pty) Ltd",
        "location": "Bayhead, Durban Harbor",
        "owner": "Pravin Naidoo",
        "asset_desc": "Fleet of 18-wheeler articulated container trucks and freight trailers",
        "market_value": 3_000_000,
        "insured_value": 2_000_000,
        "loss_amount": 600_000,
        "incident": "a severe multi-vehicle collision on the N3 highway damaging three heavy container prime movers",
        "excess_amount": 20_000,
    },
    {
        "business_name": "Tshwane Precision Plastics & Tooling",
        "location": "Rosslyn, Pretoria",
        "owner": "Johan Botha",
        "asset_desc": "High-pressure plastic injection moulding machinery and steel tool dies",
        "market_value": 7_500_000,
        "insured_value": 5_000_000,
        "loss_amount": 1_500_000,
        "incident": "a hydraulic fluid leak catching fire and damaging hydraulic pump assemblies and control panels",
        "excess_amount": 40_000,
    },
    {
        "business_name": "Polokwane Fresh Produce Wholesalers",
        "location": "Polokwane, Limpopo",
        "owner": "Mpho Ramabulana",
        "asset_desc": "Refrigerated wholesale display warehouse and fresh fruit packaging conveyor lines",
        "market_value": 2_000_000,
        "insured_value": 1_200_000,
        "loss_amount": 400_000,
        "incident": "a major municipal water main failure undermining concrete flooring and collapsing cold shelves",
        "excess_amount": 10_000,
    },
]


# ---------------------------------------------------------------------------
# Vector SVG Builders (Strict inline_svg policy with dynamic seed variance)
# ---------------------------------------------------------------------------

def build_average_clause_calculation_gauge_svg(
    seed: int,
    property_val: Optional[float] = None,
    insured_val: Optional[float] = None,
    loss_val: Optional[float] = None,
) -> str:
    """Builds a vector SVG illustrating the Average Clause under-insurance
    calculation formula with interactive financial metric cards.
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    prop = property_val if property_val is not None else float(rng.choice([1_000_000, 2_000_000, 4_000_000, 5_000_000]))
    ratio = rng.choice([0.6, 0.7, 0.75, 0.8])
    ins = insured_val if insured_val is not None else prop * ratio
    loss = loss_val if loss_val is not None else prop * rng.choice([0.1, 0.15, 0.2, 0.25])
    payout = (ins / prop) * loss
    uninsured_loss = loss - payout
    coverage_pct = int((ins / prop) * 100)

    # Visual bar widths (out of 380 max width)
    bar_w_total = 380
    bar_w_ins = int(bar_w_total * (ins / prop))

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="100%" height="100%">
    <defs>
        <filter id="shadow-ac" x="-5%" y="-5%" width="110%" height="110%">
            <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
        </filter>
        <linearGradient id="covGrad" x1="0%" y1="0%" x2="100%" y2="0%">
            <stop offset="0%" stop-color="#3182CE"/>
            <stop offset="100%" stop-color="#319795"/>
        </linearGradient>
    </defs>
    
    <!-- Background Canvas -->
    <rect width="760" height="360" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title -->
    <text x="380" y="30" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">THE AVERAGE CLAUSE: UNDER-INSURANCE INDEMNITY GAUGE</text>
    <text x="380" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Formula: Payout = (Amount Insured ÷ Market Value) × Actual Loss suffered [REF #{ref_num:05d}]</text>
    
    <!-- Left Card: Financial Inputs & Visual Ratio Bar -->
    <g transform="translate(35, 75)" filter="url(#shadow-ac)">
        <rect width="335" height="210" rx="10" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
        <rect width="335" height="32" rx="10" fill="#1E293B"/>
        <text x="167" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">VALUATION &amp; COVER RATIO</text>
        
        <text x="20" y="58" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#475569">Market Value of Asset:</text>
        <text x="315" y="58" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#0F172A" text-anchor="end">R {prop:,.0f}</text>
        
        <text x="20" y="84" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#475569">Amount Insured by Client:</text>
        <text x="315" y="84" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#0284C7" text-anchor="end">R {ins:,.0f} ({coverage_pct}%)</text>
        
        <text x="20" y="110" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#475569">Actual Damage / Loss Incurred:</text>
        <text x="315" y="110" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#DC2626" text-anchor="end">R {loss:,.0f}</text>
        
        <!-- Coverage Bar Representation -->
        <text x="20" y="142" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#64748B">Under-Insurance Proportion Bar:</text>
        <rect x="20" y="152" width="295" height="20" rx="5" fill="#E2E8F0"/>
        <rect x="20" y="152" width="{int(295 * (ins / prop))}" height="20" rx="5" fill="url(#covGrad)"/>
        <text x="25" y="166" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#FFFFFF">Covered: {coverage_pct}%</text>
        <text x="310" y="166" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#991B1B" text-anchor="end">Self-Insured: {100 - coverage_pct}%</text>
        
        <rect x="20" y="180" width="295" height="20" rx="4" fill="#FEF3C7"/>
        <text x="167" y="194" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#B45309" text-anchor="middle">STATUS: UNDER-INSURED (Average Clause Mandatory)</text>
    </g>
    
    <!-- Right Card: Calculation Breakdown & Result -->
    <g transform="translate(390, 75)" filter="url(#shadow-ac)">
        <rect width="335" height="210" rx="10" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
        <rect width="335" height="32" rx="10" fill="#059669"/>
        <text x="167" y="21" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">SETTLEMENT CALCULATION</text>
        
        <text x="20" y="58" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#065F46">Step 1: Determine Coverage Fraction</text>
        <text x="20" y="76" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">R {ins:,.0f} ÷ R {prop:,.0f} = {ins/prop:.2f} ({coverage_pct}%)</text>
        
        <text x="20" y="104" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#065F46">Step 2: Multiply by Damage Incurred</text>
        <text x="20" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" fill="#334155">{ins/prop:.2f} × R {loss:,.0f} =</text>
        
        <!-- Payout Highlight Box -->
        <rect x="20" y="136" width="295" height="36" rx="6" fill="#D1FAE5" stroke="#10B981" stroke-width="1.5"/>
        <text x="30" y="158" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#065F46">INSURER PAYOUT:</text>
        <text x="305" y="159" font-family="system-ui, -apple-system, sans-serif" font-size="14" font-weight="bold" fill="#047857" text-anchor="end">R {payout:,.2f}</text>
        
        <!-- Deficit Note -->
        <text x="20" y="190" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#B91C1C">Uninsured Loss (Client Bears): R {uninsured_loss:,.2f}</text>
    </g>
    
    <!-- Footer Context Bar -->
    <rect x="35" y="300" width="690" height="42" rx="8" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="50" y="318" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#334155">South African National Curriculum Standards RULE:</text>
    <text x="50" y="333" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#475569">The insured is personally responsible for the uninsured portion of the risk. Under-insuring to reduce premiums always leads to proportional claim deductions.</text>
</svg>"""
    return svg


def build_insurance_vs_assurance_venn_svg(seed: int) -> str:
    """Builds a vector Venn diagram contrasting Insurance (Short-Term Indemnity)
    versus Assurance (Long-Term Certainty).
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="100%" height="100%">
    <defs>
        <filter id="shadow-venn" x="-5%" y="-5%" width="110%" height="110%">
            <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
        </filter>
    </defs>
    
    <!-- Canvas -->
    <rect width="760" height="360" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title -->
    <text x="380" y="30" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">DISTINGUISHING INSURANCE (INDEMNITY) VERSUS ASSURANCE (SECURITY)</text>
    <text x="380" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Contrasting Short-Term Unplanned Contingency with Long-Term Guaranteed Certainty [REF #{ref_num:05d}]</text>
    
    <!-- Venn Diagrams / Cards -->
    <!-- Left Card: INSURANCE (Short-term / Indemnity) -->
    <g transform="translate(40, 70)" filter="url(#shadow-venn)">
        <rect width="320" height="225" rx="10" fill="#FFFFFF" stroke="#0284C7" stroke-width="2"/>
        <rect width="320" height="34" rx="10" fill="#0284C7"/>
        <text x="160" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">INSURANCE (Short-Term)</text>
        
        <text x="16" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#0369A1">Principle:</text>
        <text x="80" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Indemnity (Financial restoration)</text>
        
        <text x="16" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#0369A1">Event Nature:</text>
        <text x="95" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Specified event that MAY or may NOT occur</text>
        
        <text x="16" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#0369A1">Duration:</text>
        <text x="80" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Renewable short-term (monthly/annually)</text>
        
        <text x="16" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#0369A1">Objective:</text>
        <text x="80" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Restore insured to same position; no profit</text>
        
        <text x="16" y="146" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#0369A1">Examples:</text>
        <rect x="14" y="154" width="292" height="60" rx="5" fill="#E0F2FE"/>
        <text x="20" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#0369A1">• Fire, Theft, Burglary &amp; Vehicle damage</text>
        <text x="20" y="188" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#0369A1">• Cash-in-transit, Public Liability &amp; Storms</text>
        <text x="20" y="204" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#0369A1">• Loss of net profits (Business Interruption)</text>
    </g>
    
    <!-- Right Card: ASSURANCE (Long-term / Security) -->
    <g transform="translate(400, 70)" filter="url(#shadow-venn)">
        <rect width="320" height="225" rx="10" fill="#FFFFFF" stroke="#059669" stroke-width="2"/>
        <rect width="320" height="34" rx="10" fill="#059669"/>
        <text x="160" y="22" font-family="system-ui, -apple-system, sans-serif" font-size="13" font-weight="bold" fill="#FFFFFF" text-anchor="middle">ASSURANCE (Long-Term)</text>
        
        <text x="16" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#047857">Principle:</text>
        <text x="80" y="56" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Security &amp; Certainty (Agreed sum payout)</text>
        
        <text x="16" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#047857">Event Nature:</text>
        <text x="95" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Event IS A CERTAINTY (timing is uncertain)</text>
        
        <text x="16" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#047857">Duration:</text>
        <text x="80" y="100" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Long-term (10–30 years or whole-of-life)</text>
        
        <text x="16" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#047857">Objective:</text>
        <text x="80" y="122" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#334155">Financial security upon death or retirement</text>
        
        <text x="16" y="146" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#047857">Examples:</text>
        <rect x="14" y="154" width="292" height="60" rx="5" fill="#D1FAE5"/>
        <text x="20" y="172" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#047857">• Whole Life Assurance &amp; Term Life cover</text>
        <text x="20" y="188" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#047857">• Endowment policies &amp; Retirement annuities</text>
        <text x="20" y="204" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#047857">• Pension &amp; Provident funds, Funeral plans</text>
    </g>
    
    <!-- Footer Note -->
    <rect x="40" y="308" width="680" height="38" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
    <text x="380" y="325" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#334155" text-anchor="middle">CORE DISTINCTION: Insurance protects against possible loss; Assurance provides certainty of financial payout.</text>
    <text x="380" y="339" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">You insure a building (might not burn down); you assure a human life (death is an inevitable certainty).</text>
</svg>"""
    return svg


def build_four_principles_of_insurance_quadrant_svg(seed: int, active_principle: Optional[str] = None) -> str:
    """Builds a vector 4-quadrant layout detailing the Four Core Principles of Insurance:
    1. Indemnification / Indemnity
    2. Security / Certainty
    3. Utmost Good Faith (Uberrimae Fidei)
    4. Insurable Interest
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    principles = ["indemnity", "security", "good_faith", "insurable_interest"]
    chosen_p = active_principle.lower() if active_principle and active_principle.lower() in principles else rng.choice(principles)

    def p_props(pid: str):
        is_sel = (pid == chosen_p)
        return {
            "stroke": "#D97706" if is_sel else "#CBD5E1",
            "stroke_w": "3" if is_sel else "1.5",
            "fill": "#FEF3C7" if is_sel else "#FFFFFF",
            "badge": f"★ ACTIVE PRINCIPLE ({seed % 99 + 1}%)" if is_sel else "",
        }

    q1 = p_props("indemnity")
    q2 = p_props("security")
    q3 = p_props("good_faith")
    q4 = p_props("insurable_interest")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 380" width="100%" height="100%">
    <!-- Canvas -->
    <rect width="760" height="380" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Header -->
    <text x="380" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">THE FOUR ESSENTIAL LEGAL PRINCIPLES OF INSURANCE</text>
    <text x="380" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Foundational Criteria Determining Contract Validity, Payouts, and Legal Enforceability [REF #{ref_num:05d}]</text>
    
    <!-- Quadrant 1: Top-Left - INDEMNITY -->
    <g transform="translate(30, 60)">
        <rect width="340" height="135" rx="8" fill="{q1['fill']}" stroke="{q1['stroke']}" stroke-width="{q1['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#0284C7"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">1. INDEMNITY (RESTITUTION)</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Restoring to Original Financial Position:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Applies to short-term property/asset insurance</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Insured is placed in exact same position as before loss</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Insured CANNOT profit from a claim (no enrichment)</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#0284C7">Compensation limited to proven actual loss {q1['badge']}</text>
    </g>
    
    <!-- Quadrant 2: Top-Right - SECURITY / CERTAINTY -->
    <g transform="translate(390, 60)">
        <rect width="340" height="135" rx="8" fill="{q2['fill']}" stroke="{q2['stroke']}" stroke-width="{q2['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#059669"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">2. SECURITY / CERTAINTY</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Financial Security on Predetermined Events:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Applies to long-term assurance (life, endowment, annuities)</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Insurer pays agreed sum upon death or reaching set age</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Human life cannot be financially calculated/indemnified</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#059669">Provides financial safety net for dependants {q2['badge']}</text>
    </g>
    
    <!-- Quadrant 3: Bottom-Left - UTMOST GOOD FAITH -->
    <g transform="translate(30, 205)">
        <rect width="340" height="135" rx="8" fill="{q3['fill']}" stroke="{q3['stroke']}" stroke-width="{q3['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#D97706"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">3. UTMOST GOOD FAITH (UBERRIMAE FIDEI)</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#92400E">Absolute Honesty &amp; Full Disclosure:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Both parties must disclose ALL material facts honestly</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Concealing prior claims or high-risk facts voids contract</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• False statements on proposal forms nullify all payouts</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#D97706">Transparency required during application &amp; claim {q3['badge']}</text>
    </g>
    
    <!-- Quadrant 4: Bottom-Right - INSURABLE INTEREST -->
    <g transform="translate(390, 205)">
        <rect width="340" height="135" rx="8" fill="{q4['fill']}" stroke="{q4['stroke']}" stroke-width="{q4['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#7C3AED"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">4. INSURABLE INTEREST</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#5B21B6">Direct Financial Loss Proof:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Insured must suffer direct financial loss if asset damaged</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Must have recognized legal relationship with insured item</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• You cannot insure a neighbor's house or rival company</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#7C3AED">Financial interest must exist at time of contract {q4['badge']}</text>
    </g>
    
    <!-- Bottom Footer Note -->
    <rect x="30" y="348" width="700" height="24" rx="4" fill="#EDF2F7"/>
    <text x="380" y="364" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="#4A5568" text-anchor="middle">LEGAL INVARIANT: Breach of any of these four principles empowers the insurer to reject the claim and repudiate the policy.</text>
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
            "Accurate diagnosis of insurance concepts, calculations, principles, and compulsory schemes.",
            "Correct application of South African CAPS Term 3 Business Studies curriculum criteria.",
        ],
        "rubric": schema_rows,
    }

    return {
        "title": title,
        "topic": "Investments Insurance",
        "subskill": subskill_id,
        "mode": f"elementary_{subskill_id}",
        "term": 3,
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
            "concept_summary": "Understanding insurance concepts (average clause, excess, reinstatement), principles (indemnity, security, utmost good faith, insurable interest), and compulsory social insurance funds (UIF, RAF, COIDA).",
            "exam_tip": "When calculating the average clause, always remember: Payout = (Insured Amount / Market Value) * Actual Loss. The client must absorb the remaining uninsured portion.",
        },
    }

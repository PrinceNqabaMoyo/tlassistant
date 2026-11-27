"""Grade 12 Business Studies - Term 2 - Topic 12: Investement Securities.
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
# South African Business Investment Securities Scenario Bank
# ---------------------------------------------------------------------------

SECURITIES_SCENARIOS = [
    {
        "investor_name": "Sipho Sithole",
        "investor_profile": "Retiring senior electrical engineer seeking capital preservation and steady biannual income",
        "principal": 100_000,
        "rate": 10.0,
        "years": 3,
        "target_instrument": "RSA Retail Savings Bonds",
        "risk_tolerance": "conservative",
        "company_name": "Sasolburg Petrochemical Refineries Ltd",
        "jse_ticker": "SOL",
    },
    {
        "investor_name": "Lerato Khumalo",
        "investor_profile": "Young fintech executive investing surplus capital for high long-term capital growth over 15 years",
        "principal": 50_000,
        "rate": 12.0,
        "years": 2,
        "target_instrument": "Ordinary Shares on the JSE",
        "risk_tolerance": "aggressive",
        "company_name": "Naspers / Prosus Global Tech Ltd",
        "jse_ticker": "NPN",
    },
    {
        "investor_name": "Dhiren Patel",
        "investor_profile": "Independent pharmacist seeking diversified exposure managed by financial experts without buying individual stocks",
        "principal": 80_000,
        "rate": 9.5,
        "years": 4,
        "target_instrument": "Balanced Unit Trusts",
        "risk_tolerance": "moderate",
        "company_name": "Discovery Health Holdings Ltd",
        "jse_ticker": "DSY",
    },
    {
        "investor_name": "Annelize van der Merwe",
        "investor_profile": "Agricultural exporter seeking a guaranteed fixed interest yield with zero market fluctuation over 24 months",
        "principal": 200_000,
        "rate": 8.0,
        "years": 2,
        "target_instrument": "Bank Fixed Deposit",
        "risk_tolerance": "conservative",
        "company_name": "FirstRand Banking Group Ltd",
        "jse_ticker": "FSR",
    },
    {
        "investor_name": "Bongani Ndlovu",
        "investor_profile": "Commercial property developer seeking priority dividends and security of liquidation capital",
        "principal": 150_000,
        "rate": 11.0,
        "years": 3,
        "target_instrument": "Cumulative Preference Shares",
        "risk_tolerance": "moderate-conservative",
        "company_name": "Growthpoint Commercial Properties Ltd",
        "jse_ticker": "GRT",
    },
    {
        "investor_name": "Farida Cassim",
        "investor_profile": "Textile manufacturing business reinvesting operational reserve funds for emergency liquidity within 32 days",
        "principal": 60_000,
        "rate": 7.5,
        "years": 1,
        "target_instrument": "32-Day Notice Account",
        "risk_tolerance": "low",
        "company_name": "Woolworths Holdings Ltd",
        "jse_ticker": "WHL",
    },
    {
        "investor_name": "Tshepo Maluleke",
        "investor_profile": "Community investment consortium investing pooled capital into secure long-term corporate credit",
        "principal": 120_000,
        "rate": 10.5,
        "years": 5,
        "target_instrument": "Corporate Debentures",
        "risk_tolerance": "moderate",
        "company_name": "Anglo American Platinum Ltd",
        "jse_ticker": "AMS",
    },
    {
        "investor_name": "Zanele Buthelezi",
        "investor_profile": "Entrepreneur seeking high dividends with additional participation in surplus corporate profits",
        "principal": 90_000,
        "rate": 11.5,
        "years": 3,
        "target_instrument": "Participating Preference Shares",
        "risk_tolerance": "moderate-aggressive",
        "company_name": "Shoprite Retail Holdings Ltd",
        "jse_ticker": "SHP",
    },
]


# ---------------------------------------------------------------------------
# Vector SVG Builders (Strict inline_svg policy with dynamic seed variance)
# ---------------------------------------------------------------------------

def build_investment_risk_return_pyramid_svg(seed: int, active_tier: Optional[str] = None) -> str:
    """Builds a vector SVG illustrating the Investment Risk vs Return Pyramid:
    Base: Low Risk / Low Return (Fixed Deposits, RSA Retail Bonds)
    Middle: Moderate Risk / Balanced Return (Unit Trusts, Debentures, Preference Shares)
    Apex: High Risk / High Potential Return (Ordinary Shares, Venture Capital)
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    tiers = ["low", "moderate", "high"]
    chosen_tier = active_tier.lower() if active_tier and active_tier.lower() in tiers else rng.choice(tiers)

    def t_style(tid: str):
        is_sel = (tid == chosen_tier)
        return {
            "stroke": "#D97706" if is_sel else "#64748B",
            "stroke_w": "3" if is_sel else "1.5",
            "badge": f"★ FOCUS ({seed % 89 + 10}%)" if is_sel else "",
        }

    s_high = t_style("high")
    s_mod = t_style("moderate")
    s_low = t_style("low")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="100%" height="100%">
    <defs>
        <filter id="shadow-pyr" x="-5%" y="-5%" width="110%" height="110%">
            <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
        </filter>
        <marker id="arrUp" viewBox="0 0 10 10" refX="5" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
            <path d="M 0 10 L 5 0 L 10 10 z" fill="#DC2626"/>
        </marker>
    </defs>
    
    <!-- Canvas -->
    <rect width="760" height="360" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Header -->
    <text x="380" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">THE INVESTMENT RISK VERSUS RETURN HIERARCHY PYRAMID</text>
    <text x="380" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Balancing Capital Security, Liquidity, and Growth Potential Across Financial Instruments [REF #{ref_num:05d}]</text>
    
    <!-- Dual Ascending Axes -->
    <g transform="translate(60, 65)">
        <line x1="0" y1="230" x2="0" y2="15" stroke="#DC2626" stroke-width="2.5" marker-end="url(#arrUp)"/>
        <text x="-12" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#DC2626" text-anchor="middle" transform="rotate(-90, -12, 125)">▲ POTENTIAL RETURN ON INVESTMENT</text>
    </g>
    <g transform="translate(700, 65)">
        <line x1="0" y1="230" x2="0" y2="15" stroke="#D97706" stroke-width="2.5" marker-end="url(#arrUp)"/>
        <text x="18" y="125" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#D97706" text-anchor="middle" transform="rotate(90, 18, 125)">▲ INVESTMENT CAPITAL RISK EXPOSURE</text>
    </g>
    
    <!-- Pyramid Tier 1: APEX (High Risk / High Return) -->
    <g transform="translate(230, 65)" filter="url(#shadow-pyr)">
        <polygon points="150,0 60,75 240,75" fill="#FEE2E2" stroke="{s_high['stroke']}" stroke-width="{s_high['stroke_w']}"/>
        <text x="150" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="11" font-weight="bold" fill="#B91C1C" text-anchor="middle">TIER 3: HIGH RISK</text>
        <text x="150" y="54" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#7F1D1D" text-anchor="middle">Ordinary Shares (JSE) &amp; Venture Capital</text>
        <text x="150" y="68" font-family="system-ui, -apple-system, sans-serif" font-size="8" font-weight="bold" fill="#B91C1C" text-anchor="middle">{s_high['badge']}</text>
    </g>
    
    <!-- Pyramid Tier 2: MIDDLE (Moderate Risk / Balanced Return) -->
    <g transform="translate(160, 145)" filter="url(#shadow-pyr)">
        <polygon points="130,0 310,0 370,80 70,80" fill="#FEF3C7" stroke="{s_mod['stroke']}" stroke-width="{s_mod['stroke_w']}"/>
        <text x="220" y="32" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#B45309" text-anchor="middle">TIER 2: MODERATE / BALANCED RISK</text>
        <text x="220" y="50" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#78350F" text-anchor="middle">Unit Trusts, Debentures &amp; Preference Shares</text>
        <text x="220" y="68" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="#D97706" text-anchor="middle">{s_mod['badge']}</text>
    </g>
    
    <!-- Pyramid Tier 3: BASE (Low Risk / Capital Preservation) -->
    <g transform="translate(90, 230)" filter="url(#shadow-pyr)">
        <polygon points="140,0 440,0 510,75 70,75" fill="#E0F2FE" stroke="{s_low['stroke']}" stroke-width="{s_low['stroke_w']}"/>
        <text x="290" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="12" font-weight="bold" fill="#0369A1" text-anchor="middle">TIER 1: LOW RISK / CAPITAL PRESERVATION</text>
        <text x="290" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="10" fill="#0C4A6E" text-anchor="middle">Fixed Deposits, 32-Day Notice Accounts &amp; RSA Retail Savings Bonds</text>
        <text x="290" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="#0284C7" text-anchor="middle">{s_low['badge']}</text>
    </g>
    
    <!-- Footer Context Bar -->
    <rect x="90" y="315" width="580" height="32" rx="6" fill="#EDF2F7" stroke="#CBD5E1"/>
    <text x="380" y="331" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#334155" text-anchor="middle">FINANCIAL PRINCIPLE: Higher risk offers higher potential returns; capital-guaranteed bonds offer safety with modest yields.</text>
    <text x="380" y="343" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" fill="#64748B" text-anchor="middle">Investors must align instruments with personal risk tolerance, investment horizon, inflation rates, and liquidity requirements.</text>
</svg>"""
    return svg


def build_simple_vs_compound_interest_curves_svg(
    seed: int,
    principal: Optional[float] = None,
    rate_pct: Optional[float] = None,
) -> str:
    """Builds a vector Cartesian graph contrasting the linear growth of Simple
    Interest against the exponential compounding curve of Compound Interest over 10 years.
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    p = principal if principal is not None else float(rng.choice([10_000, 20_000, 50_000, 100_000]))
    r = rate_pct if rate_pct is not None else float(rng.choice([10.0, 12.0, 15.0]))
    r_dec = r / 100.0

    # Calculate points over 10 years
    # Coordinates: X goes from 80 (Year 0) to 660 (Year 10); dx = 58 per year
    # Coordinates: Y goes from 250 (Base P) to 70 (Max A); dy scale
    simple_10 = p * (1 + r_dec * 10)
    compound_10 = p * ((1 + r_dec) ** 10)
    max_val = compound_10 * 1.1

    def y_coord(val: float) -> int:
        frac = (val - p) / (max_val - p)
        return int(250 - frac * 170)

    # Simple points
    p_s0 = (80, y_coord(p))
    p_s5 = (80 + 5 * 58, y_coord(p * (1 + r_dec * 5)))
    p_s10 = (80 + 10 * 58, y_coord(simple_10))

    # Compound path
    c_pts = []
    for y in range(11):
        x = 80 + y * 58
        cy = y_coord(p * ((1 + r_dec) ** y))
        c_pts.append(f"{x},{cy}")
    c_path = "M " + " L ".join(c_pts)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 360" width="100%" height="100%">
    <!-- Canvas -->
    <rect width="760" height="360" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title -->
    <text x="380" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">SIMPLE VERSUS COMPOUND INTEREST GROWTH TRAJECTORY</text>
    <text x="380" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Principal P = R{p:,.0f} at {r:.1f}% p.a. Over 10-Year Horizon [REF #{ref_num:05d}]</text>
    
    <!-- Cartesian Graph Area -->
    <g transform="translate(20, 10)">
        <!-- Grid lines -->
        <line x1="80" y1="250" x2="660" y2="250" stroke="#334155" stroke-width="2"/>
        <line x1="80" y1="250" x2="80" y2="60" stroke="#334155" stroke-width="2"/>
        
        <!-- Y-Axis Labels -->
        <text x="70" y="254" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="end">R{p:,.0f}</text>
        <text x="70" y="{p_s10[1]}" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#0284C7" text-anchor="end">R{simple_10:,.0f}</text>
        <text x="70" y="{y_coord(compound_10)}" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#059669" text-anchor="end">R{compound_10:,.0f}</text>
        <text x="25" y="150" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#334155" text-anchor="middle" transform="rotate(-90, 25, 150)">ACCUMULATED VALUE (R)</text>
        
        <!-- X-Axis Labels (Years) -->
        <text x="80" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 0</text>
        <text x="196" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 2</text>
        <text x="312" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 4</text>
        <text x="428" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 6</text>
        <text x="544" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 8</text>
        <text x="660" y="268" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Yr 10</text>
        <text x="370" y="285" font-family="system-ui, -apple-system, sans-serif" font-size="10.5" font-weight="bold" fill="#334155" text-anchor="middle">INVESTMENT PERIOD (YEARS) ▶</text>
        
        <!-- Simple Interest Line (Linear Blue) -->
        <line x1="{p_s0[0]}" y1="{p_s0[1]}" x2="{p_s10[0]}" y2="{p_s10[1]}" stroke="#0284C7" stroke-width="3"/>
        <circle cx="{p_s10[0]}" cy="{p_s10[1]}" r="5" fill="#0284C7"/>
        <text x="{p_s10[0] - 10}" y="{p_s10[1] - 8}" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#0284C7" text-anchor="end">Simple Interest: Linear</text>
        
        <!-- Compound Interest Curve (Exponential Green) -->
        <path d="{c_path}" fill="none" stroke="#059669" stroke-width="3.5"/>
        <circle cx="660" cy="{y_coord(compound_10)}" r="5" fill="#059669"/>
        <text x="650" y="{y_coord(compound_10) - 8}" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#059669" text-anchor="end">Compound: Exponential Growth</text>
    </g>
    
    <!-- Legend & Formula Note -->
    <g transform="translate(100, 295)">
        <rect width="560" height="52" rx="6" fill="#F1F5F9" stroke="#CBD5E1"/>
        <text x="20" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#0284C7">• Simple Interest: I = P × r × t</text>
        <text x="20" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#475569">Interest earned ONLY on original principal; constant return each year.</text>
        
        <text x="300" y="20" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" font-weight="bold" fill="#059669">• Compound Interest: A = P(1 + r)^t</text>
        <text x="300" y="38" font-family="system-ui, -apple-system, sans-serif" font-size="9" fill="#475569">Interest added to principal annually; interest earns further interest.</text>
    </g>
</svg>"""
    return svg


def build_types_of_shares_matrix_svg(seed: int, active_share: Optional[str] = None) -> str:
    """Builds a vector 2x2 comparison matrix contrasting Ordinary Shares versus
    Preference Shares (Cumulative, Participating, Convertible, Redeemable).
    """
    rng = random.Random(seed)
    ref_num = seed % 100000

    shares = ["ordinary", "cumulative", "participating", "convertible"]
    chosen_s = active_share.lower() if active_share and active_share.lower() in shares else rng.choice(shares)

    def s_props(sid: str):
        is_sel = (sid == chosen_s)
        return {
            "stroke": "#D97706" if is_sel else "#CBD5E1",
            "stroke_w": "3" if is_sel else "1.5",
            "fill": "#FEF3C7" if is_sel else "#FFFFFF",
            "badge": f"★ SPOTLIGHT ({seed % 99 + 1}%)" if is_sel else "",
        }

    q1 = s_props("ordinary")
    q2 = s_props("cumulative")
    q3 = s_props("participating")
    q4 = s_props("convertible")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 380" width="100%" height="100%">
    <!-- Canvas -->
    <rect width="760" height="380" rx="14" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>
    
    <!-- Title -->
    <text x="380" y="28" font-family="system-ui, -apple-system, sans-serif" font-size="15" font-weight="bold" fill="#0F172A" text-anchor="middle">EQUITY COMPARATIVE MATRIX: ORDINARY VERSUS PREFERENCE SHARES</text>
    <text x="380" y="46" font-family="system-ui, -apple-system, sans-serif" font-size="11" fill="#64748B" text-anchor="middle">Contrasting Dividend Rights, Voting Power, and Capital Liquidation Ranking [REF #{ref_num:05d}]</text>
    
    <!-- Q1: Top-Left - ORDINARY SHARES -->
    <g transform="translate(30, 60)">
        <rect width="340" height="135" rx="8" fill="{q1['fill']}" stroke="{q1['stroke']}" stroke-width="{q1['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#0284C7"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">ORDINARY SHARES (EQUITY CAPITAL)</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#0369A1">Variable Dividend &amp; Full Voting Rights:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Dividends vary according to profits (higher profit = higher dividend)</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Full voting rights at Annual General Meetings (1 vote per share)</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Paid LAST upon company bankruptcy (residual asset claim)</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#0284C7">Hedging against inflation via capital growth {q1['badge']}</text>
    </g>
    
    <!-- Q2: Top-Right - CUMULATIVE PREFERENCE -->
    <g transform="translate(390, 60)">
        <rect width="340" height="135" rx="8" fill="{q2['fill']}" stroke="{q2['stroke']}" stroke-width="{q2['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#059669"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">CUMULATIVE PREFERENCE SHARES</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#047857">Arrears Dividend Protection:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Fixed dividend rate paid regardless of annual profit</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Unpaid past dividends accumulate during lean years</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Must be fully paid out before ordinary shares receive any dividend</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#059669">High income security for conservative investors {q2['badge']}</text>
    </g>
    
    <!-- Q3: Bottom-Left - PARTICIPATING PREFERENCE -->
    <g transform="translate(30, 205)">
        <rect width="340" height="135" rx="8" fill="{q3['fill']}" stroke="{q3['stroke']}" stroke-width="{q3['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#D97706"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">PARTICIPATING PREFERENCE SHARES</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#92400E">Surplus Profit Participation:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Guaranteed fixed base dividend payment</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Shares in additional surplus profit when company outperforms</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Enjoys priority over ordinary shares on liquidation</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#D97706">Best of both: safety floor plus profit upside {q3['badge']}</text>
    </g>
    
    <!-- Q4: Bottom-Right - CONVERTIBLE PREFERENCE -->
    <g transform="translate(390, 205)">
        <rect width="340" height="135" rx="8" fill="{q4['fill']}" stroke="{q4['stroke']}" stroke-width="{q4['stroke_w']}"/>
        <rect width="340" height="26" rx="8" fill="#7C3AED"/>
        <text x="170" y="17" font-family="system-ui, -apple-system, sans-serif" font-size="11.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">CONVERTIBLE PREFERENCE SHARES</text>
        <text x="15" y="44" font-family="system-ui, -apple-system, sans-serif" font-size="10" font-weight="bold" fill="#5B21B6">Conversion Option Into Ordinary Shares:</text>
        <text x="15" y="62" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Investor has the right to convert into ordinary shares at a set date</text>
        <text x="15" y="78" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Allows investor to switch from fixed income to capital growth</text>
        <text x="15" y="94" font-family="system-ui, -apple-system, sans-serif" font-size="9.5" fill="#334155">• Non-convertible shares remain preference shares permanently</text>
        <text x="15" y="112" font-family="system-ui, -apple-system, sans-serif" font-size="9" font-weight="bold" fill="#7C3AED">Strategic flexibility matching investor lifecycle {q4['badge']}</text>
    </g>
    
    <!-- Footer Note -->
    <rect x="30" y="348" width="700" height="24" rx="4" fill="#EDF2F7"/>
    <text x="380" y="364" font-family="system-ui, -apple-system, sans-serif" font-size="8.5" font-weight="bold" fill="#4A5568" text-anchor="middle">CAPS INVARIANT: Preference shareholders have priority in dividends and liquidation, but restricted voting rights compared to ordinary shareholders.</text>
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
            "Accurate diagnosis of investment securities, JSE functions, investment factors, forms of investment, share types, and interest calculations.",
            "Correct application of South African CAPS Term 3 Business Studies curriculum criteria.",
        ],
        "rubric": schema_rows,
    }

    return {
        "title": title,
        "topic": "Investement Securities",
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
            "concept_summary": "Understanding functions of the JSE, investment factors (ROI, risk, inflation, liquidity, tax), forms of investment (RSA bonds, unit trusts, shares, fixed deposits), share types (ordinary vs preference varieties), and simple vs compound interest.",
            "exam_tip": "In calculation questions, explicitly state the formula: Simple Interest I = P * r * t; Compound Interest A = P(1 + r)^t and Interest = A - P.",
        },
    }

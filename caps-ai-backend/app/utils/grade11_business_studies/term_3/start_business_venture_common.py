"""Grade 11 Business Studies - Term 3 - Topic 12: A business venture based on a business plan.
Common utilities, SA startup venture scenarios bank, vector SVG diagram builders, and 6-pillar factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero diagram description leaks
- File length < 1,500 lines
- 100% Deterministic execution via random.Random(seed)
"""

from __future__ import annotations

import html
import math
import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Startup Ventures Scenarios Bank
# ---------------------------------------------------------------------------

SA_VENTURE_SCENARIOS = [
    {
        "company": "KasiFresh Hydroponics (Pty) Ltd",
        "founder": "Bandile Sithole",
        "location": "Tembisa, Gauteng",
        "sector": "Urban Vertical Hydroponic Farming",
        "need": "R850,000 for climate-controlled tunnel kits and solar borehole pumps",
        "funding_type": "NEF Youth Fund grant combined with owner equity",
        "culture": "Clean, eco-conscious, zero-waste work culture with formal hygiene protocol",
        "growth_plan": "Supply 40 township spaza shops and scale to retail supermarket listing in year 2",
    },
    {
        "company": "Bokamoso Health Diagnostics",
        "founder": "Dr. Tebogo Moloi",
        "location": "Bloemfontein, Free State",
        "sector": "Mobile Diagnostic Ultrasound & Pathology",
        "need": "R2,200,000 for two retrofitted 4x4 mobile medical vans",
        "funding_type": "Asset leasing for medical scanners and commercial vehicle loan",
        "culture": "Compassionate patient care, strict clinical confidentiality, and medical punctuality",
        "growth_plan": "Expand clinic routes across 15 rural mining settlements across the Goldfields",
    },
    {
        "company": "Ubuntu Artisan Roasters",
        "founder": "Chwayita Mbanda",
        "location": "Gqeberha Industrial Basin, Eastern Cape",
        "sector": "Specialty Fair-Trade Coffee Roasting",
        "need": "R450,000 for an industrial gas roaster and automated eco-packaging equipment",
        "funding_type": "Angel investor equity partner and commercial bank overdraft",
        "culture": "Artisanal craftsmanship, vibrant barista engagement, and ethical bean sourcing",
        "growth_plan": "Establish 3 kiosk bars and supply hospitality lodges along the Garden Route",
    },
    {
        "company": "VeldGuard Smart AgTech",
        "founder": "Hendrik Venter",
        "location": "Pietermaritzburg, KwaZulu-Natal",
        "sector": "Livestock GPS Telematics & Anti-Poaching Sensors",
        "need": "R3,500,000 for patent licensing, sensor tooling, and national GSM cloud gateway",
        "funding_type": "IDC venture capital investment with equity stake and board seat",
        "culture": "High-tech engineering rigor, continuous field telemetry testing, and rapid client support",
        "growth_plan": "Deploy 25,000 livestock ear-tag units across SADC cross-border ranches",
    },
    {
        "company": "Matsatsi Solar Laundromats",
        "founder": "Ntsako Baloyi",
        "location": "Mankweng, Limpopo",
        "sector": "Off-grid Solar Coin & Digital Wallet Laundromat Chain",
        "need": "R1,100,000 for heavy-duty commercial washers and 15kW rooftop solar PV bank",
        "funding_type": "SEDA small business development loan and supplier hire-purchase credit",
        "culture": "Customer friendliness, pristine cleanliness, and reliable 24/7 power availability",
        "growth_plan": "Open 5 university student precinct branches across Limpopo and Mpumalanga",
    },
    {
        "company": "Cape Botanica Skincare Lab",
        "founder": "Zahra Patel",
        "location": "Paarl Valley, Western Cape",
        "sector": "Indigenous Fynbos & Rooibos Organic Cosmetics",
        "need": "R600,000 for laboratory cleanroom certification and e-commerce packaging stock",
        "funding_type": "Personal owner savings and 60-day trade credit with botanical suppliers",
        "culture": "Sustainable ethical beauty, rigorous dermatological testing, and minimalist packaging",
        "growth_plan": "Secure export channels to boutique retail pharmacies in Germany and France",
    },
]


# ---------------------------------------------------------------------------
# SVG Diagram Builders (VECTOR_2D_OR_GRAPH) with Seed-Varied Execution
# ---------------------------------------------------------------------------

def build_funding_sources_matrix_svg(
    seed: int = 101,
    highlight: Optional[str] = None,
) -> Dict[str, Any]:
    """Builds a seed-varied 2x2 quadrant matrix SVG comparing Debt vs Equity

    across Cost of Finance (Interest/Fees) and Control Dilution (Ownership/Voting).
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    if highlight is None:
        highlight = rng.choice(["equity_high", "debt_low", "hybrid", "grants"])

    quadrants = [
        {
            "id": "equity_high",
            "name": "VENTURE CAPITAL & ANGEL EQUITY",
            "cost": "Cost: High (Dividends & Future Profit Share)",
            "control": "Control: High Dilution (Shares & Board Seats Given)",
            "examples": "Angel investors, Venture Capitalists, Partners",
            "x": 370, "y": 60, "w": 320, "h": 125,
            "fill": "#eff6ff", "stroke": "#2563eb", "badge": "High Dilution / High Return",
        },
        {
            "id": "debt_low",
            "name": "BANK DEBT & COMMERCIAL LOANS",
            "cost": "Cost: Fixed Interest & Repayment Principal",
            "control": "Control: Zero Dilution (Owner Retains 100% Equity)",
            "examples": "Term Bank Loans, Overdrafts, Mortgages",
            "x": 30, "y": 60, "w": 320, "h": 125,
            "fill": "#f0fdf4", "stroke": "#16a34a", "badge": "Zero Dilution / Debt Burden",
        },
        {
            "id": "hybrid",
            "name": "ASSET LEASING & TRADE CREDIT",
            "cost": "Cost: Operating Rental Premium / 30-90 Day Terms",
            "control": "Control: Zero Equity Dilution / Asset Stays With Supplier",
            "examples": "Equipment Leasing, Hire Purchase, Supplier Credit",
            "x": 30, "y": 200, "w": 320, "h": 125,
            "fill": "#fefce8", "stroke": "#ca8a04", "badge": "Short/Medium Operational Finance",
        },
        {
            "id": "grants",
            "name": "GOVERNMENT GRANTS & OWN EQUITY",
            "cost": "Cost: Non-Repayable (Grants) or Retained Earnings",
            "control": "Control: 100% Retained (Compliance & Audit Rules Apply)",
            "examples": "SEDA, NEF, NYDA, Founder Personal Savings",
            "x": 370, "y": 200, "w": 320, "h": 125,
            "fill": "#faf5ff", "stroke": "#9333ea", "badge": "Non-Dilutive / Subsidised",
        },
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">SOURCES OF VENTURE FUNDING — COST VS CONTROL MATRIX</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    for q in quadrants:
        is_hl = (q["id"] == highlight)
        sw = "3" if is_hl else "1.5"
        fill_col = q["fill"]
        border_col = "#dc2626" if is_hl else q["stroke"]

        svg_parts.extend([
            f'<rect x="{q["x"]}" y="{q["y"]}" width="{q["w"]}" height="{q["h"]}" fill="{fill_col}" stroke="{border_col}" stroke-width="{sw}" rx="6"/>',
            f'<rect x="{q["x"]}" y="{q["y"]}" width="{q["w"]}" height="26" fill="{q["stroke"]}" rx="5"/>',
            f'<text x="{q["x"] + q["w"] / 2}" y="{q["y"] + 17}" text-anchor="middle" font-size="10" font-weight="700" fill="#ffffff">{q["name"]}</text>',
            f'<text x="{q["x"] + 12}" y="{q["y"] + 46}" font-size="10" font-weight="600" fill="#1e293b">{q["cost"]}</text>',
            f'<text x="{q["x"] + 12}" y="{q["y"] + 66}" font-size="10" font-weight="600" fill="#1e293b">{q["control"]}</text>',
            f'<text x="{q["x"] + 12}" y="{q["y"] + 86}" font-size="9" fill="#475569">Examples: {q["examples"]}</text>',
            f'<rect x="{q["x"] + 10}" y="{q["y"] + 97}" width="{q["w"] - 20}" height="18" fill="#ffffff" stroke="{q["stroke"]}" stroke-width="1" rx="3"/>',
            f'<text x="{q["x"] + q["w"] / 2}" y="{q["y"] + 110}" text-anchor="middle" font-size="8.5" font-weight="700" fill="{q["stroke"]}">{q["badge"]}</text>',
        ])

    # Footer
    svg_parts.extend([
        f'<text x="{width / 2}" y="{height - 12}" text-anchor="middle" font-size="10" fill="#64748b">Strategic Trade-off: Debt preserves equity but risks insolvency; Equity reduces cash pressure but dilutes ownership.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_startup_operational_readiness_radar_svg(
    seed: int = 101,
) -> Dict[str, Any]:
    """Builds a seed-varied 6-axis readiness radar diagram SVG

    evaluating Strategy, Culture, Funding, Operations, Compliance, and Marketing.
    """
    rng = random.Random(seed)
    width = 720
    height = 360
    cx = width / 2
    cy = 190
    radius = 120

    axes = [
        {"name": "1. Strategy & Vision", "angle": -90},
        {"name": "2. Culture & Values", "angle": -30},
        {"name": "3. Funding & Capital", "angle": 30},
        {"name": "4. Operations & Scaling", "angle": 90},
        {"name": "5. Compliance & Legal", "angle": 150},
        {"name": "6. Customer Service", "angle": 210},
    ]

    # Generate scores between 60% and 95%
    scores = [rng.choice([65, 70, 75, 80, 85, 90, 95]) for _ in range(6)]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">STARTUP READINESS RADAR — 6 PRE-LAUNCH DIMENSIONS</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    # Concentric guide circles (25%, 50%, 75%, 100%)
    for pct in [0.25, 0.50, 0.75, 1.0]:
        r = radius * pct
        svg_parts.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#e2e8f0" stroke-width="1" stroke-dasharray="3,3"/>')
        svg_parts.append(f'<text x="{cx + 4}" y="{cy - r + 10}" font-size="8" fill="#94a3b8">{int(pct * 100)}%</text>')

    # Axis spokes and labels
    polygon_points = []
    for i, a in enumerate(axes):
        rad = math.radians(a["angle"])
        ax_x = cx + radius * math.cos(rad)
        ax_y = cy + radius * math.sin(rad)
        svg_parts.append(f'<line x1="{cx}" y1="{cy}" x2="{ax_x}" y2="{ax_y}" stroke="#cbd5e1" stroke-width="1.5"/>')

        # Score point on this axis
        score_pct = scores[i] / 100.0
        pt_x = cx + (radius * score_pct) * math.cos(rad)
        pt_y = cy + (radius * score_pct) * math.sin(rad)
        polygon_points.append(f"{pt_x:.1f},{pt_y:.1f}")

        # Label position
        lbl_r = radius + 22
        lbl_x = cx + lbl_r * math.cos(rad)
        lbl_y = cy + lbl_r * math.sin(rad)
        align = "middle"
        if math.cos(rad) > 0.3:
            align = "start"
        elif math.cos(rad) < -0.3:
            align = "end"
        svg_parts.append(f'<text x="{lbl_x}" y="{lbl_y + 4}" text-anchor="{align}" font-size="10" font-weight="600" fill="#1e293b">{a["name"]} ({scores[i]}%)</text>')

    # Filled radar polygon
    pts_str = " ".join(polygon_points)
    svg_parts.append(f'<polygon points="{pts_str}" fill="rgba(2, 132, 199, 0.25)" stroke="#0284c7" stroke-width="2.5"/>')
    for pt in polygon_points:
        px, py = pt.split(",")
        svg_parts.append(f'<circle cx="{px}" cy="{py}" r="4" fill="#0284c7" stroke="#ffffff" stroke-width="1.5"/>')

    # Footer note
    avg_score = sum(scores) // len(scores)
    svg_parts.extend([
        f'<rect x="{width / 2 - 140}" y="{height - 30}" width="280" height="22" fill="#e0f2fe" stroke="#0284c7" rx="4"/>',
        f'<text x="{width / 2}" y="{height - 16}" text-anchor="middle" font-size="10" font-weight="700" fill="#0369a1">Composite Venture Readiness Score: {avg_score}% / 100%</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


def build_working_capital_cash_flow_cycle_svg(
    seed: int = 101,
) -> Dict[str, Any]:
    """Builds a seed-varied circular cash flow cycle diagram SVG

    illustrating Cash -> Raw Materials -> Production -> Accounts Receivable -> Cash Inflow.
    """
    rng = random.Random(seed)
    width = 720
    height = 360

    cycle_days = rng.choice([45, 60, 75, 90])
    creditor_days = rng.choice([30, 45])
    debtor_days = rng.choice([30, 45, 60])

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {width} {height}" width="100%" height="100%" style="background:#ffffff; font-family:Inter,Arial,sans-serif;">',
        f'<rect width="{width}" height="{height}" fill="#f8fafc" rx="8" stroke="#cbd5e1" stroke-width="1.5"/>',
        f'<text x="{width / 2}" y="28" text-anchor="middle" font-size="14" font-weight="700" fill="#0f172a">STARTUP WORKING CAPITAL CASH FLOW CYCLE</text>',
        f'<text x="{width - 25}" y="28" text-anchor="end" font-size="10" font-weight="600" fill="#64748b">Ref: #{seed % 10000:04d}</text>',
        f'<line x1="20" y1="38" x2="{width - 20}" y2="38" stroke="#e2e8f0" stroke-width="1.5"/>',
    ]

    steps = [
        {"num": "1", "title": "LIQUID CASH", "sub": "Start-up / Working Capital", "x": 60, "y": 90, "col": "#16a34a"},
        {"num": "2", "title": "INVENTORY & MATERIALS", "sub": f"Trade Credit ({creditor_days} Days)", "x": 270, "y": 60, "col": "#0284c7"},
        {"num": "3", "title": "PRODUCTION & VALUE ADD", "sub": "Wages & Overhead Inputs", "x": 480, "y": 90, "col": "#d97706"},
        {"num": "4", "title": "SALES & RECEIVABLES", "sub": f"Debtors Book ({debtor_days} Days)", "x": 480, "y": 210, "col": "#9333ea"},
        {"num": "5", "title": "CASH INFLOW", "sub": "Customer Settlement + Profit", "x": 160, "y": 210, "col": "#059669"},
    ]

    # Flow arrows
    connections = [
        (60 + 150, 115, 270, 85),
        (270 + 170, 85, 480, 115),
        (560, 140, 560, 210),
        (480, 235, 330, 235),
        (160, 235, 135, 140),
    ]

    for x1, y1, x2, y2 in connections:
        svg_parts.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#0284c7" stroke-width="2.5" stroke-dasharray="5,4"/>')
        svg_parts.append(f'<circle cx="{x2}" cy="{y2}" r="4" fill="#0284c7"/>')

    # Draw step cards
    for s in steps:
        card_w = 170
        card_h = 50
        svg_parts.extend([
            f'<rect x="{s["x"]}" y="{s["y"]}" width="{card_w}" height="{card_h}" fill="#ffffff" stroke="{s["col"]}" stroke-width="2" rx="6"/>',
            f'<circle cx="{s["x"] + 20}" cy="{s["y"] + card_h / 2}" r="14" fill="{s["col"]}"/>',
            f'<text x="{s["x"] + 20}" y="{s["y"] + card_h / 2 + 4}" text-anchor="middle" font-size="11" font-weight="700" fill="#ffffff">{s["num"]}</text>',
            f'<text x="{s["x"] + 42}" y="{s["y"] + 20}" font-size="10" font-weight="700" fill="#0f172a">{s["title"]}</text>',
            f'<text x="{s["x"] + 42}" y="{s["y"] + 36}" font-size="9" fill="#64748b">{s["sub"]}</text>',
        ])

    # Central Summary Card
    svg_parts.extend([
        f'<rect x="250" y="140" width="220" height="48" fill="#eff6ff" stroke="#3b82f6" stroke-width="1.5" rx="6"/>',
        f'<text x="360" y="160" text-anchor="middle" font-size="10" font-weight="700" fill="#1e40af">Net Operating Cycle: ~{cycle_days} Days</text>',
        f'<text x="360" y="176" text-anchor="middle" font-size="9" fill="#1d4ed8">Working Capital Buffer Required</text>',
        f'<text x="{width / 2}" y="{height - 12}" text-anchor="middle" font-size="10" fill="#64748b">Rule: Startups need working capital to bridge the gap between paying suppliers/wages and collecting cash from debtors.</text>',
        '</svg>',
    ])
    raw_svg = "".join(svg_parts)
    return {"kind": "inline_svg", "svg": raw_svg}


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    title: str,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    subskill_id: str,
    hints: List[str],
    misconception_tags: List[str],
    svg_diagram: Optional[Any] = None,
    term: int = 3,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    cognitive_level: str = "Application",
) -> Dict[str, Any]:
    """Constructs a fully-formed question conforming to the 6-pillar contract."""
    diagram_spec = None
    if svg_diagram:
        if isinstance(svg_diagram, dict):
            diagram_spec = svg_diagram
        else:
            diagram_spec = {
                "kind": "inline_svg",
                "svg": svg_diagram,
            }

    marking_schema = [
        {
            "criterion": "Correct Concept & Scenario Application",
            "marks": 2,
            "description": f"Identifies correct option: '{options[correct_index]}'.",
        },
        {
            "criterion": "Curriculum Justification & Venture Logic",
            "marks": 2,
            "description": explanation,
        },
    ]

    return {
        "title": title,
        "prompt": prompt,
        "question_text": prompt,
        "options": options,
        "correct_index": correct_index,
        "correct_answer": options[correct_index],
        "explanation": explanation,
        "subskill_id": subskill_id,
        "subskill": subskill_id,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "cognitive_level": cognitive_level,
        "marking_schema": marking_schema,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "diagram_spec": diagram_spec,
    }

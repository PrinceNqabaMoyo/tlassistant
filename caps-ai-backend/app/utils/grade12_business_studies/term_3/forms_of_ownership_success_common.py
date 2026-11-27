"""Grade 12 Business Studies Term 3 Topic 9: Forms of ownership Success & failure in business.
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
# South African Business Scenarios Bank for Forms of Ownership
# ---------------------------------------------------------------------------

ENTERPRISE_OWNERSHIP_BANK: List[Dict[str, Any]] = [
    {
        "company": "Soweto Organic Fresh Grocers",
        "current_form": "Sole Proprietorship",
        "owner": "Bandile Khumalo",
        "city": "Soweto, Gauteng",
        "sector": "Retail Produce & Spaza Distribution",
        "dilemma": "Bandile wants to expand with three new refrigerated distribution trucks but local commercial banks refuse to grant unsecured loans without encumbering his family home.",
        "growth_stage": "Expanding beyond micro-enterprise",
    },
    {
        "company": "Khumalo & Naidoo Forensic Accounting Consultants",
        "current_form": "Partnership",
        "owner": "Zanele Khumalo and Devashni Naidoo",
        "city": "Durban Central, KwaZulu-Natal",
        "sector": "Financial & Forensic Auditing Services",
        "dilemma": "One partner signed a commercial office lease without consulting the other, exposing both professionals to joint and several unlimited personal liability.",
        "growth_stage": "Mid-tier professional services partnership",
    },
    {
        "company": "Ubuntu Bio-Pharma Therapeutics (Pty) Ltd",
        "current_form": "Private Company",
        "owner": "Dr. Thabo Sithole and 8 private angel investors",
        "city": "Midrand, Gauteng",
        "sector": "Biotechnology & Vaccine Research",
        "dilemma": "The company has patented a novel indigenous botanical fever treatment and requires R80,000,000 for clinical trials, leading to debate over private equity dilution vs public listing.",
        "growth_stage": "High-growth venture seeking large-scale capital",
    },
    {
        "company": "Bafokeng Platinum Ore Logistics Ltd",
        "current_form": "Public Company",
        "owner": "14,500 public retail and institutional shareholders (JSE: BPO)",
        "city": "Rustenburg, North West",
        "sector": "Heavy Mining Freight & Export Rail",
        "dilemma": "Activist institutional asset managers demand higher dividend payouts while executive management recommends retaining profits to replace electric haulage locomotives.",
        "growth_stage": "Large-scale publicly listed corporation on JSE",
    },
    {
        "company": "Ekurhuleni Medical Practitioners Inc.",
        "current_form": "Personal Liability Company",
        "owner": "Dr. Lerato Mokoena and 4 specialist surgeons",
        "city": "Germiston, Gauteng",
        "sector": "Private Healthcare & Surgical Clinics",
        "dilemma": "Navigating statutory healthcare regulatory compliance where the company has a separate legal entity, but the directors remain jointly and severally liable for contractual professional debts.",
        "growth_stage": "Established medical professional incorporation",
    },
    {
        "company": "Trans-Kalahari Logistics SOC Ltd",
        "current_form": "State-Owned Company",
        "owner": "The Government of the Republic of South Africa",
        "city": "Kimberley, Northern Cape",
        "sector": "National Rail and Bulk Port Infrastructure",
        "dilemma": "Balancing public socio-economic developmental mandates (providing subsidized rural freight tariffs) with commercial financial solvency and Treasury audit oversight.",
        "growth_stage": "National strategic public enterprise",
    },
    {
        "company": "Karoo Wool & Mohair Producers Cooperative Ltd",
        "current_form": "Agricultural Cooperative",
        "owner": "120 emerging and commercial Merino sheep farmers",
        "city": "Graaff-Reinet, Eastern Cape",
        "sector": "Agricultural Processing & Bulk Fiber Export",
        "dilemma": "Small-scale farmers and large commercial farmers hold equal one-member-one-vote rights despite vastly different wool volume contributions to the central processing plant.",
        "growth_stage": "Producer cooperative aiming for collective bargaining power",
    },
    {
        "company": "Cape Hope Youth Education Foundation NPC",
        "current_form": "Non-Profit Company",
        "owner": "Board of volunteer trustees and philanthropic donors",
        "city": "Mitchells Plain, Western Cape",
        "sector": "Community Skills Training & Digital Literacy",
        "dilemma": "Ensuring strict Section 18A SARS tax compliance so that all operating donations fund educational laboratories rather than distributing profits to private individuals.",
        "growth_stage": "Public-benefit non-profit organization",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_forms_of_ownership_spectrum_svg(
    active_form: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG spectrum diagram comparing
    the continuum of South African forms of ownership across Capital, Liability,
    Legal Personality, and Regulatory Burden.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"FOO-{seed % 10000:04d}"
    drift_x = rng.randint(-4, 4)

    forms = [
        {"name": "Sole Trader", "liability": "Unlimited", "legal": "No Entity", "capital": "Own Savings", "tax": "Personal up to 45%"},
        {"name": "Partnership", "liability": "Joint & Several", "legal": "No Entity", "capital": "2-20 Partners", "tax": "Partner Income"},
        {"name": "Close Corp (CC)", "liability": "Limited", "legal": "Separate", "capital": "1-10 Members", "tax": "Flat 27% Corp"},
        {"name": "Private Co (Pty Ltd)", "liability": "Limited", "legal": "Separate Entity", "capital": "Private Shares", "tax": "Flat 27% + Div"},
        {"name": "Public Co (Ltd)", "liability": "Limited", "legal": "Separate Entity", "capital": "JSE Public Shares", "tax": "Flat 27% + Div"},
    ]

    card_width = 100
    gap = 14
    start_x = 24 + drift_x

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <defs>',
        f'    <linearGradient id="specGrad_{seed_token}" x1="0%" y1="0%" x2="100%" y2="0%">',
        f'      <stop offset="0%" stop-color="#3B82F6" stop-opacity="0.8"/>',
        f'      <stop offset="50%" stop-color="#8B5CF6" stop-opacity="0.8"/>',
        f'      <stop offset="100%" stop-color="#10B981" stop-opacity="0.8"/>',
        f'    </linearGradient>',
        f'  </defs>',
        f'  <!-- Header Banner -->',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">CONTINUUM OF FORMS OF OWNERSHIP — SOUTH AFRICA</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">REF: {seed_token}</text>',
        f'  <!-- Spectrum Gradient Arrow -->',
        f'  <rect x="24" y="44" width="552" height="6" rx="3" fill="url(#specGrad_{seed_token})"/>',
        f'  <text x="24" y="59" fill="#94A3B8" font-size="8">Low Capital / Unlimited Liability</text>',
        f'  <text x="576" y="59" text-anchor="end" fill="#94A3B8" font-size="8">Massive Capital / Limited Liability</text>',
    ]

    for i, f in enumerate(forms):
        cx = start_x + i * (card_width + gap)
        cy = 68
        is_active = (active_form and active_form.lower() in f["name"].lower())

        fill_color = "#1E293B" if not is_active else "#1E3A8A"
        stroke_color = "#60A5FA" if is_active else "#334155"
        stroke_w = "2" if is_active else "1"

        svg_parts.extend([
            f'  <!-- Form Card {i+1}: {f["name"]} -->',
            f'  <rect x="{cx}" y="{cy}" width="{card_width}" height="152" rx="6" fill="{fill_color}" stroke="{stroke_color}" stroke-width="{stroke_w}"/>',
            f'  <rect x="{cx}" y="{cy}" width="{card_width}" height="24" rx="6" fill="#0F172A" stroke="{stroke_color}" stroke-width="1"/>',
            f'  <text x="{cx + card_width/2}" y="{cy + 16}" text-anchor="middle" fill="#38BDF8" font-size="9" font-weight="700">{f["name"]}</text>',
            f'  <text x="{cx + 6}" y="{cy + 42}" fill="#94A3B8" font-size="8" font-weight="600">Liability:</text>',
            f'  <text x="{cx + 6}" y="{cy + 54}" fill="#F1F5F9" font-size="8">{f["liability"]}</text>',
            f'  <text x="{cx + 6}" y="{cy + 72}" fill="#94A3B8" font-size="8" font-weight="600">Legal Entity:</text>',
            f'  <text x="{cx + 6}" y="{cy + 84}" fill="#F1F5F9" font-size="8">{f["legal"]}</text>',
            f'  <text x="{cx + 6}" y="{cy + 102}" fill="#94A3B8" font-size="8" font-weight="600">Capital Base:</text>',
            f'  <text x="{cx + 6}" y="{cy + 114}" fill="#F1F5F9" font-size="8">{f["capital"]}</text>',
            f'  <text x="{cx + 6}" y="{cy + 132}" fill="#94A3B8" font-size="8" font-weight="600">Taxation:</text>',
            f'  <text x="{cx + 6}" y="{cy + 144}" fill="#FCD34D" font-size="7.5">{f["tax"]}</text>',
        ])

    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_success_vs_failure_criteria_radar_svg(
    active_criteria: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG radar/matrix benchmarking
    the 5 CAPS evaluation criteria contributing to success vs failure:
    1. Capital, 2. Management, 3. Division of Profits, 4. Tax Implications, 5. Legal Requirements.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"RAD-{seed % 10000:04d}"
    jitter = rng.randint(0, 5)

    criteria = [
        {"id": "capital", "name": "1. Capital", "success": "High borrowing leverage & equity shares", "failure": "Under-capitalization & cash-flow insolvency"},
        {"id": "management", "name": "2. Management", "success": "Specialized board & clear succession", "failure": "Single-owner burnout or partner discord"},
        {"id": "profits", "name": "3. Profit Division", "success": "Strong reinvestment & dividend reward", "failure": "Disputes over drawings or unfair splits"},
        {"id": "tax", "name": "4. Tax Impact", "success": "Flat corporate tax 27% + deductible expenses", "failure": "High individual progressive tax brackets up to 45%"},
        {"id": "legislation", "name": "5. Legal Burden", "success": "Separate entity shields personal assets", "failure": "Compliance costs & prospectus audit fees"},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <!-- Header -->',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">5 CAPS CRITERIA: SUCCESS VS FAILURE MATRIX</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">AUDIT: {seed_token}</text>',
        f'  <!-- Column Headers -->',
        f'  <rect x="24" y="44" width="130" height="20" rx="3" fill="#334155"/>',
        f'  <text x="32" y="58" fill="#F8FAFC" font-size="9" font-weight="700">EVALUATION CRITERIA</text>',
        f'  <rect x="160" y="44" width="205" height="20" rx="3" fill="#065F46"/>',
        f'  <text x="168" y="58" fill="#A7F3D0" font-size="9" font-weight="700">CONTRIBUTION TO SUCCESS (+)</text>',
        f'  <rect x="371" y="44" width="205" height="20" rx="3" fill="#991B1B"/>',
        f'  <text x="379" y="58" fill="#FECACA" font-size="9" font-weight="700">CONTRIBUTION TO FAILURE (-)</text>',
    ]

    row_y = 68
    row_h = 32
    for i, c in enumerate(criteria):
        is_active = (active_criteria and active_criteria.lower() in c["id"].lower())
        bg_col = "#1E3A8A" if is_active else ("#1E293B" if i % 2 == 0 else "#0F172A")
        border_col = "#60A5FA" if is_active else "#334155"

        svg_parts.extend([
            f'  <!-- Row {i+1}: {c["name"]} -->',
            f'  <rect x="24" y="{row_y}" width="552" height="{row_h - 2}" rx="3" fill="{bg_col}" stroke="{border_col}" stroke-width="1"/>',
            f'  <text x="32" y="{row_y + 18}" fill="#38BDF8" font-size="9" font-weight="700">{c["name"]}</text>',
            f'  <circle cx="168" cy="{row_y + 15}" r="3" fill="#10B981"/>',
            f'  <text x="176" y="{row_y + 18}" fill="#E2E8F0" font-size="8">{c["success"]}</text>',
            f'  <circle cx="379" cy="{row_y + 15}" r="3" fill="#EF4444"/>',
            f'  <text x="387" y="{row_y + 18}" fill="#E2E8F0" font-size="8">{c["failure"]}</text>',
        ])
        row_y += row_h

    # Add dynamic seed-varied footer metric
    svg_parts.append(
        f'  <text x="24" y="232" fill="#64748B" font-size="8">CAPS Business Studies Gr12 Assessment Matrix | Calibration Index: {100 + jitter * 2}%</text>'
    )
    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


def build_company_conversion_pathway_svg(
    stage: Optional[str] = None,
    seed: Optional[int] = None,
) -> str:
    """Generates a publication-grade vector 2D SVG illustrating the corporate
    conversion and capital scaling pathway from Sole Trader to Public JSE Listed Ltd.
    """
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)

    seed_token = f"CONV-{seed % 10000:04d}"
    delta_w = rng.randint(-2, 2)

    stages = [
        {"title": "1. Sole Trader", "sub": "Unlimited Liability", "action": "Reinvest profits & build balance sheet"},
        {"title": "2. Partnership", "sub": "Joint Capital Pool", "action": "Pool expertise; draft partnership deed"},
        {"title": "3. Private Co (Pty Ltd)", "sub": "Shield Personal Assets", "action": "Incorporate MOI; issue private shares"},
        {"title": "4. Public Co (Ltd)", "sub": "JSE Public Listing", "action": "Issue prospectus; raise public equity"},
    ]

    svg_parts = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 240" width="100%" height="100%" style="background:#0F172A; border-radius:8px; font-family:system-ui,-apple-system,sans-serif;">',
        f'  <rect x="16" y="10" width="568" height="28" rx="4" fill="#1E293B" stroke="#334155" stroke-width="1"/>',
        f'  <text x="30" y="29" fill="#F8FAFC" font-size="12" font-weight="700">STRATEGIC CONVERSION & CAPITAL SCALING PATHWAY</text>',
        f'  <text x="560" y="29" text-anchor="end" fill="#64748B" font-size="10" font-family="monospace">SEED: {seed_token}</text>',
    ]

    box_w = 120 + delta_w
    box_h = 135
    gap = 20
    start_x = 24

    for i, s in enumerate(stages):
        bx = start_x + i * (box_w + gap)
        by = 54
        is_sel = (stage and stage.lower() in s["title"].lower())

        fill_b = "#1E3A8A" if is_sel else "#1E293B"
        stroke_b = "#38BDF8" if is_sel else "#334155"

        svg_parts.extend([
            f'  <!-- Stage Box {i+1} -->',
            f'  <rect x="{bx}" y="{by}" width="{box_w}" height="{box_h}" rx="6" fill="{fill_b}" stroke="{stroke_b}" stroke-width="1.5"/>',
            f'  <circle cx="{bx + 18}" cy="{by + 20}" r="12" fill="#3B82F6"/>',
            f'  <text x="{bx + 18}" y="{by + 24}" text-anchor="middle" fill="#FFFFFF" font-size="10" font-weight="700">{i+1}</text>',
            f'  <text x="{bx + 36}" y="{by + 23}" fill="#F8FAFC" font-size="9" font-weight="700">{s["title"].split(". ")[1]}</text>',
            f'  <rect x="{bx + 8}" y="{by + 40}" width="{box_w - 16}" height="22" rx="3" fill="#0F172A"/>',
            f'  <text x="{bx + box_w/2}" y="{by + 55}" text-anchor="middle" fill="#FCD34D" font-size="8" font-weight="600">{s["sub"]}</text>',
            f'  <text x="{bx + 8}" y="{by + 80}" fill="#94A3B8" font-size="7.5" font-weight="600">Growth Driver:</text>',
            f'  <foreignObject x="{bx + 8}" y="{by + 86}" width="{box_w - 16}" height="42">',
            f'    <p xmlns="http://www.w3.org/1999/xhtml" style="color:#E2E8F0; font-size:7.5px; line-height:1.2; margin:0;">{s["action"]}</p>',
            f'  </foreignObject>',
        ])

        # Arrow to next stage
        if i < 3:
            ax = bx + box_w + 3
            ay = by + 65
            svg_parts.extend([
                f'  <!-- Arrow {i+1}->{i+2} -->',
                f'  <line x1="{ax}" y1="{ay}" x2="{ax + 14}" y2="{ay}" stroke="#60A5FA" stroke-width="2" stroke-dasharray="2,2"/>',
                f'  <polygon points="{ax + 14},{ay - 4} {ax + 18},{ay} {ax + 14},{ay + 4}" fill="#60A5FA"/>',
            ])

    svg_parts.append(
        f'  <text x="24" y="215" fill="#94A3B8" font-size="8">Companies Act 71 of 2008 & JSE Listings Requirements Alignment</text>'
    )
    svg_parts.append('</svg>')
    return "\n".join(svg_parts)


# ---------------------------------------------------------------------------
# 6-Pillar Contract Formatter Helper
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
    """Formats a deterministic question according to the strict 6-pillar contract."""
    correct_index = options.index(correct_answer)

    if hints is None:
        hints = [
            f"Carefully evaluate how the criteria (Capital, Management, Profits, Tax, or Legislation) influence this form of ownership.",
            f"Distinguish clearly between limited liability (personal assets protected) and unlimited liability (personal assets at risk).",
            f"Review the South African legal framework (Companies Act 71 of 2008) and tax implications (SARS personal vs flat corporate tax).",
        ]

    marking_schema = [
        {"criterion": "Identification of Form of Ownership & Core Characteristics", "marks": 2},
        {"criterion": "Application of Specific Criteria (Capital / Management / Tax / Legislation)", "marks": 2},
        {"criterion": "Evaluation of Contribution to Business Success or Failure", "marks": 1},
    ]

    return {
        "title": title,
        "prompt": prompt,
        "question_text": prompt,
        "options": options,
        "correct_answer": correct_answer,
        "correct_index": correct_index,
        "explanation": explanation,
        "subskill_id": subskill_id,
        "misconception_tags": [misconception_tag],
        "misconception_tag": misconception_tag,
        "blooms_level": blooms_level,
        "cognitive_level": blooms_level,
        "diagram_spec": diagram_spec,
        "hints": hints,
        "term": term,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "mode": f"elementary_{subskill_id}",
        "marking_schema": marking_schema,
    }

"""Grade 11 Business Studies Term 1 Topic 6: Benefits of a company over other forms of ownership.
Common Scenarios Bank, 6-Pillar Contract Formatter, and Vector 2D SVG Visual Builders.

Complies strictly with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy (Inline seed-varied SVGs)
- Zero meta-curriculum words
- Pure deterministic Python (no LLM, no external dependencies)
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for Forms of Ownership & Companies
# ---------------------------------------------------------------------------

ENTERPRISE_COMPANIES_BANK: List[Dict[str, Any]] = [
    {
        "founder": "Sipho Khumalo",
        "current_name": "Khumalo Auto Mechanics",
        "current_type": "Sole Proprietorship",
        "target_name": "Khumalo Fleet Services (Pty) Ltd",
        "target_type": "Private Company",
        "industry": "Commercial Fleet Maintenance & Telematics",
        "city": "Germiston, Gauteng",
        "capital_need": "R4 500 000 to construct five heavy commercial inspection bays",
        "liability_risk": "High exposure to customer lawsuits if truck braking systems fail on the highway",
        "benefit_sought": "Limited liability protecting personal family assets and legal juristic personality to sign fleet contracts",
    },
    {
        "founder": "Adv. Zanele Sithole & Partners",
        "current_name": "Sithole & Associates",
        "current_type": "Partnership",
        "target_name": "Sithole & Ndlovu Legal Practitioners Inc.",
        "target_type": "Personal Liability Company",
        "industry": "Corporate Law & Commercial Litigation",
        "city": "Durban, KwaZulu-Natal",
        "capital_need": "R2 000 000 to digitalize legal library archives and open a regional branch",
        "liability_risk": "Professional conduct rules requiring joint and several liability for professional negligence",
        "benefit_sought": "Perpetual corporate continuity so the practice survives the retirement of senior founding partners",
    },
    {
        "founder": "Lerato Dladla & Thabo Mokoena",
        "current_name": "BioHealth Botanicals (Pty) Ltd",
        "current_type": "Private Company",
        "target_name": "BioHealth Africa Ltd",
        "target_type": "Public Company",
        "industry": "Pharmaceutical Extraction & Organic Skincare",
        "city": "Tzaneen, Limpopo",
        "capital_need": "R85 000 000 to construct an export laboratory and list shares on the JSE",
        "liability_risk": "Private company restricted from inviting the general public to purchase shares",
        "benefit_sought": "Issuing a formal Prospectus and Initial Public Offering (IPO) to raise massive equity capital",
    },
    {
        "founder": "Nomvula Mbatha",
        "current_name": "Mbatha Fresh Produce Close Corporation",
        "current_type": "Close Corporation (CC)",
        "target_name": "Mbatha Cold-Chain Logistics (Pty) Ltd",
        "target_type": "Private Company",
        "industry": "Refrigerated Transport & Wholesale Produce Distribution",
        "city": "Polokwane, Limpopo",
        "capital_need": "R12 000 000 to acquire eight new refrigerated freight trailers",
        "liability_risk": "Statutory limit of 10 members preventing equity capital expansion from institutional investors",
        "benefit_sought": "Removing the 10-member ceiling and appointing professional non-executive directors to board committees",
    },
    {
        "founder": "Dr. Farouk Patel",
        "current_name": "Community Health Relief Fund",
        "current_type": "Unregistered Association",
        "target_name": "Ubuntu Healthcare Foundation NPC",
        "target_type": "Non-Profit Company",
        "industry": "Mobile Rural Health Clinics & Eyecare Screening",
        "city": "QwaQwa, Free State",
        "capital_need": "R6 000 000 in donor grants and Section 18A tax-deductible public contributions",
        "liability_risk": "Founders personally liable for clinic lease obligations and lack of formal corporate governance",
        "benefit_sought": "Independent juristic personality, public donor credibility, and locking accumulated assets for community benefit",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Visual Builders
# ---------------------------------------------------------------------------

def build_forms_of_ownership_comparison_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG contrasting Forms of Ownership and Company Structures."""
    rng = random.Random(seed)
    focal_types = [
        ("Private Company (Pty Ltd)", "#0284C7", "Limited Liability • Restricted Shares • 1+ Directors"),
        ("Public Company (Ltd)", "#16A34A", "JSE Listed • Freely Transferable • 3+ Directors • Prospectus"),
        ("Personal Liability (Inc)", "#9333EA", "Professional Firms • Joint & Several Director Liability"),
        ("Sole Trader / Partnership", "#DC2626", "Unlimited Personal Liability • No Separate Legal Entity"),
    ]
    focal_name, focal_col, focal_desc = rng.choice(focal_types)
    seed_token = f"S-{seed % 10000:04d}"

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 370" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <defs>
    <filter id="compShadow_{seed}" x="-10%" y="-10%" width="120%" height="120%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">FORMS OF OWNERSHIP &amp; COMPANY CHARACTERISTICS COMPARISON</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Focus Callout -->
  <rect x="20" y="62" width="560" height="26" rx="4" fill="#EFF6FF" stroke="#BFDBFE"/>
  <text x="300" y="79" text-anchor="middle" fill="#1E40AF" font-size="10" font-weight="700">FOCUS: {focal_name} — {focal_desc}</text>

  <!-- Comparison Grid Cards -->
  <!-- 1. Sole Trader / Partnership -->
  <g transform="translate(24, 98)" filter="url(#compShadow_{seed})">
    <rect width="130" height="210" rx="6" fill="#FFFFFF" stroke="#DC2626" stroke-width="1.5"/>
    <rect width="130" height="26" rx="6" fill="#DC2626"/>
    <text x="65" y="17" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">SOLE / PARTNER</text>
    <text x="8" y="40" fill="#991B1B" font-size="8.5" font-weight="700">• Legal Personality:</text>
    <text x="8" y="52" fill="#334155" font-size="8">None (Unincorporated)</text>
    <text x="8" y="70" fill="#991B1B" font-size="8.5" font-weight="700">• Liability:</text>
    <text x="8" y="82" fill="#334155" font-size="8">UNLIMITED (Personal risk)</text>
    <text x="8" y="100" fill="#991B1B" font-size="8.5" font-weight="700">• Continuity:</text>
    <text x="8" y="112" fill="#334155" font-size="8">Limited (Dies on exit)</text>
    <text x="8" y="130" fill="#991B1B" font-size="8.5" font-weight="700">• Capital Source:</text>
    <text x="8" y="142" fill="#334155" font-size="8">Personal savings/loans</text>
    <text x="8" y="160" fill="#991B1B" font-size="8.5" font-weight="700">• Management:</text>
    <text x="8" y="172" fill="#334155" font-size="8">Owner / Partners direct</text>
    <text x="8" y="190" fill="#991B1B" font-size="8.5" font-weight="700">• Tax:</text>
    <text x="8" y="202" fill="#334155" font-size="8">Personal sliding scale</text>
  </g>

  <!-- 2. Close Corporation (CC) -->
  <g transform="translate(166, 98)" filter="url(#compShadow_{seed})">
    <rect width="130" height="210" rx="6" fill="#FFFFFF" stroke="#D97706" stroke-width="1.5"/>
    <rect width="130" height="26" rx="6" fill="#D97706"/>
    <text x="65" y="17" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">CLOSE CORP (CC)</text>
    <text x="8" y="40" fill="#B45309" font-size="8.5" font-weight="700">• Legal Personality:</text>
    <text x="8" y="52" fill="#334155" font-size="8">Yes (Juristic person)</text>
    <text x="8" y="70" fill="#B45309" font-size="8.5" font-weight="700">• Liability:</text>
    <text x="8" y="82" fill="#334155" font-size="8">Limited to members</text>
    <text x="8" y="100" fill="#B45309" font-size="8.5" font-weight="700">• Continuity:</text>
    <text x="8" y="112" fill="#334155" font-size="8">Perpetual succession</text>
    <text x="8" y="130" fill="#B45309" font-size="8.5" font-weight="700">• Capital Source:</text>
    <text x="8" y="142" fill="#334155" font-size="8">Max 10 members capital</text>
    <text x="8" y="160" fill="#B45309" font-size="8.5" font-weight="700">• Management:</text>
    <text x="8" y="172" fill="#334155" font-size="8">All members manage</text>
    <text x="8" y="190" fill="#B45309" font-size="8.5" font-weight="700">• Status:</text>
    <text x="8" y="202" fill="#334155" font-size="8">Legacy (No new CCs)</text>
  </g>

  <!-- 3. Private Company (Pty Ltd) -->
  <g transform="translate(308, 98)" filter="url(#compShadow_{seed})">
    <rect width="130" height="210" rx="6" fill="#FFFFFF" stroke="#0284C7" stroke-width="1.5"/>
    <rect width="130" height="26" rx="6" fill="#0284C7"/>
    <text x="65" y="17" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">PRIVATE (Pty Ltd)</text>
    <text x="8" y="40" fill="#0369A1" font-size="8.5" font-weight="700">• Legal Personality:</text>
    <text x="8" y="52" fill="#334155" font-size="8">Separate juristic body</text>
    <text x="8" y="70" fill="#0369A1" font-size="8.5" font-weight="700">• Liability:</text>
    <text x="8" y="82" fill="#334155" font-size="8">LIMITED to shares</text>
    <text x="8" y="100" fill="#0369A1" font-size="8.5" font-weight="700">• Continuity:</text>
    <text x="8" y="112" fill="#334155" font-size="8">Perpetual succession</text>
    <text x="8" y="130" fill="#0369A1" font-size="8.5" font-weight="700">• Capital Source:</text>
    <text x="8" y="142" fill="#334155" font-size="8">Private shares (No public)</text>
    <text x="8" y="160" fill="#0369A1" font-size="8.5" font-weight="700">• Management:</text>
    <text x="8" y="172" fill="#334155" font-size="8">1+ elected Directors</text>
    <text x="8" y="190" fill="#0369A1" font-size="8.5" font-weight="700">• Audit:</text>
    <text x="8" y="202" fill="#334155" font-size="8">Independent review</text>
  </g>

  <!-- 4. Public Company (Ltd) -->
  <g transform="translate(450, 98)" filter="url(#compShadow_{seed})">
    <rect width="130" height="210" rx="6" fill="#FFFFFF" stroke="#16A34A" stroke-width="1.5"/>
    <rect width="130" height="26" rx="6" fill="#16A34A"/>
    <text x="65" y="17" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">PUBLIC (Ltd)</text>
    <text x="8" y="40" fill="#15803D" font-size="8.5" font-weight="700">• Legal Personality:</text>
    <text x="8" y="52" fill="#334155" font-size="8">Full juristic entity</text>
    <text x="8" y="70" fill="#15803D" font-size="8.5" font-weight="700">• Liability:</text>
    <text x="8" y="82" fill="#334155" font-size="8">LIMITED to investment</text>
    <text x="8" y="100" fill="#15803D" font-size="8.5" font-weight="700">• Continuity:</text>
    <text x="8" y="112" fill="#334155" font-size="8">Perpetual succession</text>
    <text x="8" y="130" fill="#15803D" font-size="8.5" font-weight="700">• Capital Source:</text>
    <text x="8" y="142" fill="#334155" font-size="8">Unlimited JSE / Debentures</text>
    <text x="8" y="160" fill="#15803D" font-size="8.5" font-weight="700">• Management:</text>
    <text x="8" y="172" fill="#334155" font-size="8">3+ Directors &amp; Audit Com</text>
    <text x="8" y="190" fill="#15803D" font-size="8.5" font-weight="700">• Audit:</text>
    <text x="8" y="202" fill="#334155" font-size="8">COMPULSORY Public Audit</text>
  </g>

  <!-- Footer Legend -->
  <rect x="20" y="325" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="340" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Company Superiority: Limited liability shields personal wealth; perpetual continuity outlives founder mortality.</text>
</svg>"""
    return svg


def build_capital_raising_hierarchy_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the Capital Raising Capacity Hierarchy across Forms of Ownership."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_idx = rng.randint(0, 3)

    tiers = [
        ("Level 4: Public Company (Ltd)", "Unlimited JSE equity shares, commercial debentures & global institutional funds", "#16A34A", 480),
        ("Level 3: Private Company (Pty Ltd)", "Substantial private investor equity, venture capital, and corporate bank financing", "#0284C7", 380),
        ("Level 2: Partnership / Close Corp", "Pooled capital from partners or maximum 10 CC members with joint borrowing", "#D97706", 260),
        ("Level 1: Sole Proprietorship", "Strictly limited to single owner's personal savings, home equity, and personal bank loans", "#DC2626", 160),
    ]

    bars_svg = []
    for i, (t_title, t_desc, col, w) in enumerate(tiers):
        y = 75 + i * 54
        is_hl = (i == hl_idx)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        bar = f"""  <g transform="translate(30, {y})">
    <rect width="{w}" height="44" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="6" height="44" rx="3" fill="{col}"/>
    <text x="14" y="18" fill="{col}" font-size="10" font-weight="700">{t_title}</text>
    <text x="14" y="34" fill="#334155" font-size="8.5">{t_desc}</text>
  </g>"""
        bars_svg.append(bar)

    bars_str = "\n".join(bars_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 330" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">CAPITAL RAISING CAPACITY HIERARCHY BY OWNERSHIP FORM</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Tier Bars Grid -->
{bars_str}

  <!-- Footer -->
  <rect x="20" y="296" width="560" height="20" rx="4" fill="#E2E8F0"/>
  <text x="300" y="310" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Company Advantage: Companies unlock equity capital without requiring owners to pledge personal residential mortgages.</text>
</svg>"""
    return svg


def build_company_formation_workflow_svg(seed: int) -> str:
    """Emits a publication-grade vector SVG depicting the 5-Step Company Formation & CIPC Registration Procedure."""
    rng = random.Random(seed)
    seed_token = f"S-{seed % 10000:04d}"
    hl_step = rng.randint(0, 4)

    steps = [
        ("Step 1", "Name Reservation", "CIPC name approval (valid 6 months)", "#0284C7"),
        ("Step 2", "Draft MOI", "Company constitution & board powers", "#D97706"),
        ("Step 3", "Notice of Incorporation", "Lodge with CIPC & pay prescribed fees", "#9333EA"),
        ("Step 4", "Registration Cert", "Unique reg number & juristic personality", "#16A34A"),
        ("Step 5", "Issue Prospectus", "Public company IPO & min subscription", "#DC2626"),
    ]

    cards_svg = []
    for i, (s_num, s_title, s_desc, col) in enumerate(steps):
        x = 24 + i * 110
        is_hl = (i == hl_step)
        border_col = col if is_hl else "#CBD5E1"
        bg_col = "#EFF6FF" if is_hl else "#FFFFFF"
        stroke_w = "2" if is_hl else "1"

        card = f"""  <g transform="translate({x}, 90)">
    <rect width="104" height="130" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>
    <rect width="104" height="24" rx="6" fill="{col}"/>
    <text x="52" y="16" text-anchor="middle" fill="#FFFFFF" font-size="9" font-weight="700">{s_num}</text>
    <text x="52" y="44" text-anchor="middle" fill="{col}" font-size="9.5" font-weight="700">{s_title}</text>
    <foreignObject x="6" y="54" width="92" height="70">
      <div xmlns="http://www.w3.org/1999/xhtml" style="font-size:8px;color:#334155;line-height:1.2;text-align:center;padding-top:4px;">
        {s_desc}
      </div>
    </foreignObject>
  </g>"""
        cards_svg.append(card)

    cards_str = "\n".join(cards_svg)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 320" width="100%" height="100%" style="background:#F8FAFC;border-radius:8px;font-family:system-ui,-apple-system,sans-serif;">
  <!-- Title Banner -->
  <rect x="20" y="15" width="560" height="38" rx="6" fill="#1E293B"/>
  <text x="240" y="39" text-anchor="middle" fill="#FFFFFF" font-size="13" font-weight="700">FIVE-STEP COMPANY FORMATION &amp; CIPC REGISTRATION WORKFLOW</text>
  <rect x="470" y="22" width="100" height="24" rx="4" fill="#EFF6FF" stroke="#38BDF8"/>
  <text x="520" y="38" text-anchor="middle" fill="#0369A1" font-size="9" font-weight="700">{seed_token}</text>

  <!-- Flow Arrow Line -->
  <line x1="60" y1="74" x2="540" y2="74" stroke="#0284C7" stroke-width="2" stroke-dasharray="4,4"/>

  <!-- 5 Step Cards -->
{cards_str}

  <!-- Footer Legend -->
  <rect x="20" y="270" width="560" height="22" rx="4" fill="#E2E8F0"/>
  <text x="300" y="285" text-anchor="middle" fill="#475569" font-size="9.5" font-weight="600">Companies Act No. 71 of 2008: Legal personality commences upon CIPC Registration Certificate issuance.</text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# Canonical 6-Pillar Question Factory
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    question_text: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    hints: List[str],
    misconception_tags: List[str],
    diagram_spec: Optional[Dict[str, Any]] = None,
    difficulty: str = "medium",
    marks: int = 2,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Produces a canonical dictionary strictly fulfilling the 6-pillar contract."""
    return {
        "term": 1,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 45,
        "mode": mode,
        "subskill": subskill_id,
        "subskill_id": subskill_id,
        "difficulty": difficulty,
        "marks": marks,
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_answer,
        "explanation": explanation,
        "diagram_spec": diagram_spec,
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {
                "subskill": subskill_id,
                "criteria": f"Correctly analyzes or classifies {subskill_id.replace('_', ' ')}",
                "marks": marks,
            }
        ],
        "modality": "multiple_choice",
        "solution_type": "conceptual",
    }

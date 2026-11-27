"""Common utilities, context builders, and vector SVG diagram generators
for Grade 10 Accounting: Ethics.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 2/01. Ethics.md
(Via Afrika Grade 10 Accounting, Term 2 Topic 1).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.sole_trader.names import pick_business_name, pick_person_names


def clean_sole_trader_name(biz_name: str) -> str:
    """Removes corporate suffixes for Grade 10 syllabus compliance."""
    for suffix in [" (Pty) Ltd", " Pty Ltd", " (Pty)", " Ltd", " CC", " (CC)"]:
        if biz_name.endswith(suffix):
            biz_name = biz_name[:-len(suffix)].strip()
    return biz_name


def format_rand(amount: float | int) -> str:
    """Formats monetary amounts into authentic South African notation."""
    if isinstance(amount, float) and not amount.is_integer():
        integer_part = int(amount)
        decimal_part = int(round((amount - integer_part) * 100))
        int_str = f"{integer_part:,}".replace(",", " ")
        return f"R{int_str},{decimal_part:02d}"
    int_amount = int(amount)
    int_str = f"{int_amount:,}".replace(",", " ")
    return f"R{int_str}"


def build_ethics_scenario_context(rng: random.Random) -> Dict[str, Any]:
    """Generates an authentic South African commercial scenario context."""
    raw_biz = pick_business_name(r=rng)
    biz = clean_sole_trader_name(raw_biz)
    people = pick_person_names(r=rng, k=3)
    owner = people[0]
    manager = people[1]
    employee = people[2]
    towns = [
        "Polokwane", "Nelspruit", "Rustenburg", "Kimberley", "Bloemfontein",
        "Pietermaritzburg", "Soweto", "Umlazi", "George", "Mthatha", "Mahikeng",
        "Klerksdorp", "Vereeniging", "East London", "Paarl", "Potchefstroom"
    ]
    town = rng.choice(towns)
    suppliers = ["Apex Logistics", "Crown Wholesalers", "Vanguard Suppliers", "Summit Commercial"]
    supplier = rng.choice(suppliers)
    return {
        "business": biz,
        "owner": owner,
        "manager": manager,
        "employee": employee,
        "town": town,
        "supplier": supplier,
    }


# ============================================================================
# Vector SVG Diagram Builders (inline_svg, diagram_role: context)
# ============================================================================

def build_ethics_framework_svg(seed: int, highlight_pillar: str = "Integrity") -> Dict[str, Any]:
    """Renders the 5 core professional accounting ethical principles."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#D97706", "#059669"]
    accent = accents[seed % len(accents)]

    pillars = [
        ("Integrity", "Straightforward, honest, sincere in all dealings"),
        ("Objectivity", "No bias, conflict of interest, or undue influence"),
        ("Competence", "Due care, professional diligence, ongoing skill"),
        ("Confidentiality", "Respecting privacy; no unauthorized leaks"),
        ("Professionalism", "Comply with laws; uphold reputation"),
    ]

    card_w = 115
    gap = 14
    cards = []
    for i, (name, desc) in enumerate(pillars):
        is_active = (name.lower() in highlight_pillar.lower())
        border_col = accent if is_active else "#334155"
        fill_col = "#0F172A" if is_active else "#1E293B"
        stroke_w = "2.5" if is_active else "1.2"
        badge_fill = accent if is_active else "#475569"
        x = 30 + i * (card_w + gap)
        y = 70
        cards.append(
            f'  <g transform="translate({x}, {y})">\n'
            f'    <rect width="{card_w}" height="140" rx="8" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <rect x="8" y="10" width="{card_w - 16}" height="22" rx="4" fill="{badge_fill}"/>\n'
            f'    <text x="{card_w / 2}" y="25" font-family="system-ui, sans-serif" font-size="9.5" font-weight="700" fill="#FFFFFF" text-anchor="middle">{name}</text>\n'
            f'    <foreignObject x="8" y="38" width="{card_w - 16}" height="95">\n'
            f'      <p xmlns="http://www.w3.org/1999/xhtml" style="font-family:system-ui, sans-serif; font-size:8.5px; color:#CBD5E1; line-height:1.25; margin:6px 0 0 0;">{desc}</p>\n'
            f'    </foreignObject>\n'
            f'  </g>'
        )

    cards_str = "\n".join(cards)

    svg = f"""<svg viewBox="0 0 680 250" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_ethics_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="250" rx="10" fill="url(#bg_ethics_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    PROFESSIONAL CODE OF ETHICS: FIVE FUNDAMENTAL PILLARS
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Pillar: {highlight_pillar}
  </text>

{cards_str}

  <text x="340" y="235" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Ethical obligations bind both employers and employees to maintain stakeholder trust and legal compliance.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Code of Ethics Framework",
        "highlight_pillar": highlight_pillar,
        "seed_variant": seed,
    }


def build_triple_bottom_line_svg(seed: int, highlight_p: str = "People") -> Dict[str, Any]:
    """Renders the 3 P's of Responsible Management (People, Planet, Profit)."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#10B981", "#F59E0B", "#8B5CF6", "#EC4899"]
    accent = accents[seed % len(accents)]

    items = [
        ("PEOPLE", "Fair wages, health & safety, employee rights, community upliftment", "#0284C7"),
        ("PLANET", "Environmental care, waste reduction, pollution control, clean energy", "#10B981"),
        ("PROFIT", "Ethical sustainable return without price gouging or tax evasion", "#F59E0B"),
    ]

    cols = []
    for i, (name, desc, color) in enumerate(items):
        is_active = (name.lower() in highlight_p.lower())
        border_col = color if is_active else "#334155"
        fill_col = "#0F172A" if is_active else "#1E293B"
        stroke_w = "2.5" if is_active else "1.2"
        x = 35 + i * 205
        y = 70
        cols.append(
            f'  <g transform="translate({x}, {y})">\n'
            f'    <rect width="195" height="135" rx="8" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <rect x="15" y="12" width="165" height="24" rx="4" fill="{color}"/>\n'
            f'    <text x="97" y="28" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">{name}</text>\n'
            f'    <foreignObject x="15" y="44" width="165" height="85">\n'
            f'      <p xmlns="http://www.w3.org/1999/xhtml" style="font-family:system-ui, sans-serif; font-size:9.5px; color:#E2E8F0; line-height:1.35; margin:6px 0 0 0;">{desc}</p>\n'
            f'    </foreignObject>\n'
            f'  </g>'
        )

    cols_str = "\n".join(cols)

    svg = f"""<svg viewBox="0 0 680 240" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_3p_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="240" rx="10" fill="url(#bg_3p_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    RESPONSIBLE MANAGEMENT: THE 3 P's (TRIPLE BOTTOM LINE)
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Focus Area: {highlight_p}
  </text>

{cols_str}

  <text x="340" y="224" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Sustainable business success requires balancing social responsibility, environmental stewardship, and ethical profit.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "The 3 P's (Triple Bottom Line)",
        "highlight_p": highlight_p,
        "seed_variant": seed,
    }


def build_ethical_dilemma_resolution_svg(seed: int, active_stage: int = 1) -> Dict[str, Any]:
    """Renders the 4-step framework for resolving workplace ethical dilemmas."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#0D9488", "#2563EB", "#7C3AED", "#059669"]
    accent = accents[seed % len(accents)]

    stages = [
        (1, "1. Identify Facts", "Gather objective data, dates, and amounts without emotional speculation"),
        (2, "2. Ethical Principles", "Determine affected values: integrity, objectivity, laws, stakeholder impact"),
        (3, "3. Evaluate Options", "Assess potential actions, consulting ethics policies and trusted advisors"),
        (4, "4. Take Action", "Execute lawful, transparent decision and document justification"),
    ]

    box_w = 145
    gap = 16
    boxes = []
    for i, (num, title, desc) in enumerate(stages):
        is_active = (num == active_stage)
        border_col = accent if is_active else "#334155"
        fill_col = "#0F172A" if is_active else "#1E293B"
        stroke_w = "2.5" if is_active else "1.2"
        badge_fill = accent if is_active else "#475569"
        x = 25 + i * (box_w + gap)
        y = 70
        boxes.append(
            f'  <g transform="translate({x}, {y})">\n'
            f'    <rect width="{box_w}" height="120" rx="8" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <circle cx="16" cy="18" r="8" fill="{badge_fill}"/>\n'
            f'    <text x="16" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#FFFFFF" text-anchor="middle">{num}</text>\n'
            f'    <text x="30" y="22" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F8FAFC">{title.split(". ")[1]}</text>\n'
            f'    <foreignObject x="10" y="36" width="{box_w - 20}" height="75">\n'
            f'      <p xmlns="http://www.w3.org/1999/xhtml" style="font-family:system-ui, sans-serif; font-size:8.5px; color:#94A3B8; line-height:1.3; margin:4px 0 0 0;">{desc}</p>\n'
            f'    </foreignObject>\n'
            f'  </g>'
        )

    boxes_str = "\n".join(boxes)

    svg = f"""<svg viewBox="0 0 680 230" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_dilemma_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="230" rx="10" fill="url(#bg_dilemma_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    ETHICAL DILEMMA RESOLUTION FRAMEWORK
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Active Phase: Step {active_stage}
  </text>

{boxes_str}

  <text x="340" y="212" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    A structured decision model ensures emotional pressure does not compromise professional integrity.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Ethical Dilemma Resolution Flowchart",
        "active_stage": active_stage,
        "seed_variant": seed,
    }


def build_whistleblowing_escalation_svg(seed: int, active_tier: int = 1) -> Dict[str, Any]:
    """Renders the 3-tier reporting and whistleblowing escalation path."""
    rng = random.Random(seed)
    accents = ["#0284C7", "#10B981", "#6366F1", "#EC4899", "#F59E0B"]
    accent = accents[seed % len(accents)]

    tiers = [
        ("Tier 1: Internal Reporting", "Direct line manager, internal auditor, or dedicated anonymous ethics hotline"),
        ("Tier 2: Governance Oversight", "Audit Committee, external non-executive directors, or company ombudsman"),
        ("Tier 3: Statutory Disclosure", "Protected external reporting under the Protected Disclosures Act (SARS, SAPS, SIU)"),
    ]

    tier_h = 38
    gap = 14
    tier_rects = []
    for i, (title, desc) in enumerate(tiers):
        t_num = i + 1
        is_active = (t_num == active_tier)
        border_col = accent if is_active else "#334155"
        fill_col = "#0F172A" if is_active else "#1E293B"
        stroke_w = "2.5" if is_active else "1.2"
        badge_fill = accent if is_active else "#475569"
        y = 70 + i * (tier_h + gap)
        tier_rects.append(
            f'  <g transform="translate(40, {y})">\n'
            f'    <rect width="600" height="{tier_h}" rx="6" fill="{fill_col}" stroke="{border_col}" stroke-width="{stroke_w}"/>\n'
            f'    <circle cx="20" cy="19" r="9" fill="{badge_fill}"/>\n'
            f'    <text x="20" y="23" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{t_num}</text>\n'
            f'    <text x="40" y="18" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#F8FAFC">{title}</text>\n'
            f'    <text x="40" y="31" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">{desc}</text>\n'
            f'  </g>'
        )

    tiers_str = "\n".join(tier_rects)

    svg = f"""<svg viewBox="0 0 680 250" width="100%" height="100%" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <linearGradient id="bg_whistle_{seed}" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="#0F172A"/>
      <stop offset="100%" stop-color="#1E293B"/>
    </linearGradient>
  </defs>

  <rect width="680" height="250" rx="10" fill="url(#bg_whistle_{seed})"/>

  <text x="340" y="28" font-family="system-ui, sans-serif" font-size="14" font-weight="700" fill="#F8FAFC" text-anchor="middle">
    ETHICAL ESCALATION &amp; WHISTLEBLOWING PROTOCOL
  </text>
  <rect x="220" y="38" width="240" height="18" rx="4" fill="#334155" opacity="0.8"/>
  <text x="340" y="51" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="{accent}" text-anchor="middle">
    Escalation Level: Tier {active_tier}
  </text>

{tiers_str}

  <text x="340" y="236" font-family="system-ui, sans-serif" font-size="9" fill="#94A3B8" text-anchor="middle">
    Protected Disclosures Act 26 of 2000 shields bona fide whistleblowers from occupational detriment.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Whistleblowing Escalation Protocol",
        "active_tier": active_tier,
        "seed_variant": seed,
    }

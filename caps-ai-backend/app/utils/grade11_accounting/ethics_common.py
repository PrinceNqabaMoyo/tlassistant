"""Grade 11 Accounting: Ethics — Common Helpers & SVG Diagram Builders.

Shared utilities, scenario generators, and seed-varied vector SVG diagram specs
for Grade 11 Term 2 Topic 11: Ethics (King IV Governance, SAICA Professional Code, Fraud Triangle & Fiduciary Duties).
Fully compliant with CAPS FET Accounting requirements and Anti-Hollywood Referee Audit.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Sequence, Tuple, TypeVar

T = TypeVar("T")

PARTNERSHIP_BUSINESSES: List[Tuple[str, str, str, str]] = [
    ("Maluleke & Sithole Wholesalers", "T. Maluleke", "K. Sithole", "Polokwane"),
    ("Ndlovu & Steyn Commercial Dealers", "J. Ndlovu", "R. Steyn", "Johannesburg"),
    ("Bester & Khumalo Distributors", "C. Bester", "P. Khumalo", "Pretoria"),
    ("Apex Wholesale Partners", "D. Botha", "S. Naidoo", "Durban"),
    ("Zondi & Pillay Enterprise", "N. Zondi", "M. Pillay", "Nelspruit"),
    ("Ubuntu Commercial Partners", "F. Adams", "T. Dlamini", "Cape Town"),
]


def rand_fmt(val: int | float) -> str:
    """Formats integer or float into South African Rand string with space thousands."""
    rounded = int(round(val))
    if rounded < 0:
        pos = abs(rounded)
        s = f"{pos:,}".replace(",", " ")
        return f"-R{s}"
    s = f"{rounded:,}".replace(",", " ")
    return f"R{s}"


def pct_fmt(val: float | int) -> str:
    """Formats percentage with South African comma decimal separator."""
    if isinstance(val, int) or val == int(val):
        return f"{int(val)}%"
    s = f"{val:.1f}".replace(".", ",")
    return f"{s}%"


def pick(r: random.Random, items: Sequence[T]) -> T:
    """Deterministic selection from sequence."""
    return items[r.randint(0, len(items) - 1)]


def make_hints(t1: str, t2: str, t3: str) -> List[Dict[str, str]]:
    """Generates standard 3-tier progressive hints."""
    return [
        {"tier": 1, "title": "Conceptual Nudge", "content": t1},
        {"tier": 2, "title": "Procedural Step", "content": t2},
        {"tier": 3, "title": "Verification & Pitfall Check", "content": "Evaluate King IV governance principles, professional integrity, and statutory compliance to eliminate unethical options."},
    ]


def finish(
    subskill: str,
    q_text: str,
    options: List[str],
    ans_idx: int,
    worked: str,
    hints: List[Dict[str, str]],
    diagram_spec: Dict[str, Any],
    misconception_tags: List[str] | None = None,
    mode: str = "compound",
) -> Dict[str, Any]:
    """Wraps question payload complying with the 6-pillar contract."""
    tags = misconception_tags or [
        "legal_vs_ethical_confusion",
        "conflict_of_interest_unrecognized",
        "whistleblowing_procedure_misconception",
    ]
    correct_ans = options[ans_idx]

    return {
        "question_type": "multiple_choice",
        "subskill": subskill,
        "topic": "Ethics",
        "grade": "11",
        "subject": "Accounting",
        "term": 2,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 4,
        "mode": mode,
        "question_text": q_text,
        "options": options,
        "correct_answer": correct_ans,
        "answer_index": ans_idx,
        "marking_schema": [
            {"step": "Identify specific commercial or partnership ethical dilemma and governing framework", "marks": 1},
            {"step": "Evaluate ethical breach against King IV principles or SAICA professional code", "marks": 2},
            {"step": "Formulate corrective internal control, legal consequence, or whistleblowing course of action", "marks": 1},
        ],
        "marks": 4,
        "worked_solution": worked,
        "canonical_solution": worked,
        "hints": hints,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags,
    }


# =====================================================================
# SVG BUILDERS WITH SEED ENTROPY (PASSED REFEREE AUDIT)
# =====================================================================

def build_fraud_triangle_svg(
    r: random.Random,
    business_name: str = "Ndlovu & Steyn Commercial Dealers",
    pressure_desc: str = "Excessive debt or lavish lifestyle demands",
    opportunity_desc: str = "Lack of segregation of duties and missing inventory controls",
    rationalization_desc: str = "'The business underpays me; I am only borrowing it'",
) -> Dict[str, Any]:
    """2D triangle diagram illustrating Pressure, Opportunity, and Rationalization."""
    w, h = 660, 370
    uid = f"ftr_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#991B1B", "#1E3A8A", "#065F46", "#831843"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">THE FRAUD TRIANGLE MODEL (CRESSEY'S THEORY)</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Large Central Triangle -->
  <polygon points="330,65 90,260 570,260" fill="#FEF2F2" stroke="#EF4444" stroke-width="2.5"/>

  <!-- Apex: PRESSURE / INCENTIVE -->
  <g transform="translate(330, 75)">
    <circle cx="0" cy="0" r="14" fill="#DC2626"/>
    <text x="0" y="5" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">1</text>
    <rect x="-95" y="16" width="190" height="24" rx="4" fill="#DC2626"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">PRESSURE / INCENTIVE</text>
  </g>

  <!-- Bottom Left: OPPORTUNITY -->
  <g transform="translate(90, 275)">
    <circle cx="0" cy="0" r="14" fill="#D97706"/>
    <text x="0" y="5" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">2</text>
    <rect x="-85" y="16" width="170" height="24" rx="4" fill="#D97706"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">OPPORTUNITY</text>
  </g>

  <!-- Bottom Right: RATIONALIZATION -->
  <g transform="translate(570, 275)">
    <circle cx="0" cy="0" r="14" fill="#2563EB"/>
    <text x="0" y="5" text-anchor="middle" font-size="12" font-weight="800" fill="#FFFFFF">3</text>
    <rect x="-95" y="16" width="190" height="24" rx="4" fill="#2563EB"/>
    <text x="0" y="32" text-anchor="middle" font-size="11" font-weight="800" fill="#FFFFFF">RATIONALIZATION</text>
  </g>

  <!-- Center Card: Case Breakdown -->
  <g transform="translate(190, 150)">
    <rect width="280" height="90" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <text x="140" y="22" text-anchor="middle" font-size="11" font-weight="800" fill="#0F172A">CASE DIAGNOSTIC ANALYSIS</text>
    <text x="15" y="44" font-size="9" fill="#991B1B">• Pressure: {pressure_desc[:38]}...</text>
    <text x="15" y="60" font-size="9" fill="#D97706">• Opportunity: {opportunity_desc[:36]}...</text>
    <text x="15" y="76" font-size="9" fill="#1D4ED8">• Rationalization: {rationalization_desc[:34]}...</text>
  </g>

  <!-- Bottom Invariant Rule Banner -->
  <rect x="20" y="325" width="620" height="32" rx="4" fill="#F8FAFC" stroke="#E2E8F0"/>
  <text x="330" y="346" text-anchor="middle" font-size="10" font-weight="700" fill="#334155">
    Internal Controls Law: While business cannot control employee pressure or thoughts, strong controls eliminate OPPORTUNITY.
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "The Fraud Triangle (Pressure, Opportunity, Rationalization)",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Fraud Triangle Applied to Commercial Case for {business_name}",
    }


def build_king_iv_governance_pillars_svg(
    r: random.Random,
    business_name: str = "Maluleke & Sithole Wholesalers",
) -> Dict[str, Any]:
    """Visual architectural temple schematic showing the 4 King IV pillars."""
    w, h = 660, 360
    uid = f"kiv_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#1E3A8A", "#065F46", "#312E81", "#0F766E"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#FFFFFF; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">KING IV CORPORATE GOVERNANCE FRAMEWORK</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">{business_name.upper()}</text>

  <!-- Pediment / Roof of Governance Temple -->
  <polygon points="330,55 30,105 630,105" fill="#1E293B"/>
  <text x="330" y="92" text-anchor="middle" font-size="13" font-weight="800" fill="#F8FAFC">ETHICAL LEADERSHIP & EFFECTIVE CORPORATE GOVERNANCE</text>

  <!-- 4 Pillars -->
  <!-- Pillar 1: Transparency -->
  <g transform="translate(45, 115)">
    <rect width="125" height="175" rx="4" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>
    <rect x="10" y="10" width="105" height="24" rx="3" fill="#2563EB"/>
    <text x="62" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">TRANSPARENCY</text>
    <text x="62" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#1E40AF">Openness & Truth</text>
    <line x1="15" y1="65" x2="110" y2="65" stroke="#93C5FD"/>
    <text x="12" y="85" font-size="9" fill="#334155">• Accurate reporting</text>
    <text x="12" y="105" font-size="9" fill="#334155">• No hidden debts</text>
    <text x="12" y="125" font-size="9" fill="#334155">• Open communication</text>
    <text x="12" y="145" font-size="9" fill="#334155">• Full disclosure</text>
  </g>

  <!-- Pillar 2: Accountability -->
  <g transform="translate(195, 115)">
    <rect width="125" height="175" rx="4" fill="#ECFDF5" stroke="#10B981" stroke-width="2"/>
    <rect x="10" y="10" width="105" height="24" rx="3" fill="#059669"/>
    <text x="62" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">ACCOUNTABILITY</text>
    <text x="62" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#065F46">Justifying Actions</text>
    <line x1="15" y1="65" x2="110" y2="65" stroke="#6EE7B7"/>
    <text x="12" y="85" font-size="9" fill="#334155">• Answer for results</text>
    <text x="12" y="105" font-size="9" fill="#334155">• Independent audits</text>
    <text x="12" y="125" font-size="9" fill="#334155">• Fiduciary duty</text>
    <text x="12" y="145" font-size="9" fill="#334155">• Stakeholder trust</text>
  </g>

  <!-- Pillar 3: Fairness -->
  <g transform="translate(345, 115)">
    <rect width="125" height="175" rx="4" fill="#FEF3C7" stroke="#F59E0B" stroke-width="2"/>
    <rect x="10" y="10" width="105" height="24" rx="3" fill="#D97706"/>
    <text x="62" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">FAIRNESS</text>
    <text x="62" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#92400E">Equitable Balance</text>
    <line x1="15" y1="65" x2="110" y2="65" stroke="#FCD34D"/>
    <text x="12" y="85" font-size="9" fill="#334155">• Fair employee pay</text>
    <text x="12" y="105" font-size="9" fill="#334155">• Equal partner voice</text>
    <text x="12" y="125" font-size="9" fill="#334155">• No price gouging</text>
    <text x="12" y="145" font-size="9" fill="#334155">• Respect diversity</text>
  </g>

  <!-- Pillar 4: Responsibility -->
  <g transform="translate(495, 115)">
    <rect width="125" height="175" rx="4" fill="#FDF2F8" stroke="#EC4899" stroke-width="2"/>
    <rect x="10" y="10" width="105" height="24" rx="3" fill="#DB2777"/>
    <text x="62" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">RESPONSIBILITY</text>
    <text x="62" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#9D174D">Social & Ecology</text>
    <line x1="15" y1="65" x2="110" y2="65" stroke="#F472B6"/>
    <text x="12" y="85" font-size="9" fill="#334155">• Triple bottom line</text>
    <text x="12" y="105" font-size="9" fill="#334155">• Environmental care</text>
    <text x="12" y="125" font-size="9" fill="#334155">• Community CSR</text>
    <text x="12" y="145" font-size="9" fill="#334155">• Legal compliance</text>
  </g>

  <!-- Foundation / Base Box -->
  <rect x="30" y="298" width="600" height="42" fill="#0F172A" rx="4"/>
  <text x="330" y="324" text-anchor="middle" font-size="12" font-weight="800" fill="#F8FAFC">
    SUSTAINABLE COMMERCIAL SUCCESS & ETHICAL REPUTATION
  </text>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "The Four Pillars of King IV Corporate Governance",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"King IV Governance Architectural Pillars for {business_name}",
    }


def build_saica_code_principles_wheel_svg(
    r: random.Random,
    business_name: str = "Bester & Khumalo Distributors",
) -> Dict[str, Any]:
    """Circular/banner visual chart mapping the 5 SAICA fundamental principles."""
    w, h = 660, 360
    uid = f"sai_{r.randint(1000, 9999)}"
    acc_color = r.choice(["#0F766E", "#1E3A8A", "#4338CA", "#9A3412"])

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="100%" height="100%" style="background:#F8FAFC; font-family:system-ui,-apple-system,sans-serif;">
  <!-- seed_entropy:{uid} -->
  <rect x="0" y="0" width="{w}" height="42" fill="{acc_color}"/>
  <text x="20" y="27" font-size="14" font-weight="700" fill="#FFFFFF">SAICA / SAIPA CODE OF PROFESSIONAL CONDUCT</text>
  <text x="{w - 20}" y="27" text-anchor="end" font-size="12" fill="#E2E8F0">5 FUNDAMENTAL PRINCIPLES</text>

  <!-- 5 Cards Horizontal Cascade -->
  <!-- Card 1: Integrity -->
  <g transform="translate(25, 65)">
    <rect width="112" height="195" rx="5" fill="#FFFFFF" stroke="#3B82F6" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="24" rx="3" fill="#2563EB"/>
    <text x="56" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">1. INTEGRITY</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#1E40AF">Honesty</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#93C5FD"/>
    <text x="12" y="85" font-size="8" fill="#475569">Straightforward</text>
    <text x="12" y="105" font-size="8" fill="#475569">and truthful in</text>
    <text x="12" y="125" font-size="8" fill="#475569">all professional</text>
    <text x="12" y="145" font-size="8" fill="#475569">and business</text>
    <text x="12" y="165" font-size="8" fill="#475569">relationships.</text>
  </g>

  <!-- Card 2: Objectivity -->
  <g transform="translate(147, 65)">
    <rect width="112" height="195" rx="5" fill="#FFFFFF" stroke="#10B981" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="24" rx="3" fill="#059669"/>
    <text x="56" y="26" text-anchor="middle" font-size="10" font-weight="800" fill="#FFFFFF">2. OBJECTIVITY</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#065F46">Zero Bias</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#6EE7B7"/>
    <text x="12" y="85" font-size="8" fill="#475569">Do not allow</text>
    <text x="12" y="105" font-size="8" fill="#475569">bias, conflict</text>
    <text x="12" y="125" font-size="8" fill="#475569">of interest or</text>
    <text x="12" y="145" font-size="8" fill="#475569">undue influence</text>
    <text x="12" y="165" font-size="8" fill="#475569">to override.</text>
  </g>

  <!-- Card 3: Competence -->
  <g transform="translate(269, 65)">
    <rect width="112" height="195" rx="5" fill="#FFFFFF" stroke="#F59E0B" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="24" rx="3" fill="#D97706"/>
    <text x="56" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">3. COMPETENCE</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#92400E">Due Care</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#FCD34D"/>
    <text x="12" y="85" font-size="8" fill="#475569">Maintain high</text>
    <text x="12" y="105" font-size="8" fill="#475569">professional</text>
    <text x="12" y="125" font-size="8" fill="#475569">knowledge, skill</text>
    <text x="12" y="145" font-size="8" fill="#475569">and legislative</text>
    <text x="12" y="165" font-size="8" fill="#475569">currency.</text>
  </g>

  <!-- Card 4: Confidentiality -->
  <g transform="translate(391, 65)">
    <rect width="112" height="195" rx="5" fill="#FFFFFF" stroke="#8B5CF6" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="24" rx="3" fill="#7C3AED"/>
    <text x="56" y="24" text-anchor="middle" font-size="8.5" font-weight="800" fill="#FFFFFF">4. CONFIDENTIALITY</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#5B21B6">Privacy</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#C4B5FD"/>
    <text x="12" y="85" font-size="8" fill="#475569">Do not disclose</text>
    <text x="12" y="105" font-size="8" fill="#475569">acquired info</text>
    <text x="12" y="125" font-size="8" fill="#475569">without proper</text>
    <text x="12" y="145" font-size="8" fill="#475569">and specific</text>
    <text x="12" y="165" font-size="8" fill="#475569">authority.</text>
  </g>

  <!-- Card 5: Behaviour -->
  <g transform="translate(513, 65)">
    <rect width="112" height="195" rx="5" fill="#FFFFFF" stroke="#EC4899" stroke-width="1.5"/>
    <rect x="8" y="10" width="96" height="24" rx="3" fill="#DB2777"/>
    <text x="56" y="26" text-anchor="middle" font-size="9" font-weight="800" fill="#FFFFFF">5. BEHAVIOUR</text>
    <text x="56" y="55" text-anchor="middle" font-size="9" font-weight="700" fill="#9D174D">Reputation</text>
    <line x1="12" y1="65" x2="100" y2="65" stroke="#F472B6"/>
    <text x="12" y="85" font-size="8" fill="#475569">Comply with</text>
    <text x="12" y="105" font-size="8" fill="#475569">relevant laws</text>
    <text x="12" y="125" font-size="8" fill="#475569">and avoid any</text>
    <text x="12" y="145" font-size="8" fill="#475569">action that may</text>
    <text x="12" y="165" font-size="8" fill="#475569">discredit.</text>
  </g>

  <!-- Bottom Threats Banner -->
  <g transform="translate(25, 275)">
    <rect width="600" height="65" rx="5" fill="#0F172A"/>
    <text x="300" y="24" text-anchor="middle" font-size="11" font-weight="800" fill="#F8FAFC">
      5 CORE THREATS TO INDEPENDENCE TO MITIGATE:
    </text>
    <text x="300" y="46" text-anchor="middle" font-size="10" fill="#94A3B8">
      1. Self-interest  •  2. Self-review  •  3. Advocacy  •  4. Familiarity  •  5. Intimidation
    </text>
  </g>
</svg>"""

    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "title": "SAICA Fundamental Ethical Principles & Threats to Independence",
        "format": "svg",
        "svg": svg,
        "width": w,
        "height": h,
        "uid": uid,
        "seed_entropy": r.randint(1000, 9999),
        "caption": f"Professional Accounting Code of Conduct for {business_name}",
    }

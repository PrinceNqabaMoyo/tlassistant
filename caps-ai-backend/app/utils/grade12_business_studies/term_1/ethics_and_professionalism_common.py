"""Grade 12 Business Studies - Term 1 - Topic 7: Ethics and professionalism.
Common Scenario Bank, SVG Builders, and 6-Pillar Question Factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- Dynamic seed variance in diagram specs
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ---------------------------------------------------------------------------
# South African Business Ethics Enterprise Scenario Bank
# ---------------------------------------------------------------------------

ETHICS_SCENARIOS = [
    {
        "name": "Vhembe Rural Wholesalers (Pty) Ltd",
        "location": "Thohoyandou, Limpopo",
        "managing_director": "Takalani Nemukula",
        "business_nature": "Wholesale distribution of staple foodstuffs, building supplies, and hardware to village spaza shops",
        "ethical_dilemma": "charging 45% markup on maize meal in isolated rural villages lacking alternative shops",
        "professional_dilemma": "sales managers arriving late for client meetings and submitting personal fuel slips for reimbursement",
        "governance_focus": "implementing transparent pricing formulas and shared logistics with regional suppliers",
    },
    {
        "name": "Cape Peninsula Marine & Cold Storage",
        "location": "Epping Industria, Cape Town",
        "managing_director": "Helena van Zyl",
        "business_nature": "Commercial blast freezing, marine seafood processing, and international export packing",
        "ethical_dilemma": "under-declaring export consignments on SARS customs declarations to evade value-added tax",
        "professional_dilemma": "a senior cold-room supervisor offering preferential overtime shifts in exchange for personal favours",
        "governance_focus": "conducting independent external forensic audits and submitting full tax disclosures to SARS",
    },
    {
        "name": "Bojanala Automotive Components",
        "location": "Brits, North West",
        "managing_director": "Kagiso Modise",
        "business_nature": "Precision fabrication of stamped exhaust manifolds and catalytic converters",
        "ethical_dilemma": "advertising vehicle brake pads with lifetime replacement guarantees while knowing they degrade within 12 months",
        "professional_dilemma": "assembly technicians using factory laser cutting machinery for unauthorized private weekend metal craft jobs",
        "governance_focus": "adhering to Advertising Standards Authority (ASA) codes and implementing strict biometric tool-room access",
    },
    {
        "name": "Durban Starline Logistics & Haulage",
        "location": "Bayhead, Durban Harbor",
        "managing_director": "Farhad Moola",
        "business_nature": "Container terminal freight forwarding, customs clearance, and long-haul intermodal trucking",
        "ethical_dilemma": "paying unofficial speed-up gratuities to port terminal gatekeepers to bypass standard cargo queues",
        "professional_dilemma": "truck drivers logging falsified electronic rest hours while continuing to drive fatigued",
        "governance_focus": "adopting King IV transparency principles, whistle-blower hotlines, and digital telematics oversight",
    },
    {
        "name": "Highveld Agro-Chemicals & Seeds",
        "location": "Secunda, Mpumalanga",
        "managing_director": "Dumisani Sithole",
        "business_nature": "Blending agricultural fertilizers, crop protection sprays, and hybrid maize seed packaging",
        "ethical_dilemma": "discharging chemical wash effluent into local agricultural irrigation canals during nocturnal rainstorms",
        "professional_dilemma": "administrative payroll staff leaking confidential executive remuneration data onto social media platforms",
        "governance_focus": "establishing an independent board social and ethics committee and investing in eco-friendly water treatment",
    },
]


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders
# ---------------------------------------------------------------------------

def build_king_iv_governance_quadrant_svg(
    seed: int,
    highlight_pillar: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the Four Core Pillars of King IV Corporate Governance:
    1. Transparency (Open reporting, audits, disclosure)
    2. Accountability (Board oversight, independent audits, AGMs)
    3. Responsibility (Community welfare, environmental remediation)
    4. Fairness (Equitable treatment of all stakeholders, EEA compliance)
    
    Dynamic seed variance modifies the highlighted pillar, subtle colors, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    pillars = ["transparency", "accountability", "responsibility", "fairness"]
    if not highlight_pillar or highlight_pillar.lower() not in pillars:
        highlight_pillar = rng.choice(pillars)
    highlight_pillar = highlight_pillar.lower()

    tra_active = (highlight_pillar == "transparency")
    acc_active = (highlight_pillar == "accountability")
    res_active = (highlight_pillar == "responsibility")
    fai_active = (highlight_pillar == "fairness")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-k4" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">KING IV CODE: CORPORATE GOVERNANCE &amp; ETHICAL LEADERSHIP</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | SOUTH AFRICAN GOVERNANCE</text>

  <!-- Quadrant 1: Top-Left - Transparency -->
  <rect x="30" y="65" width="340" height="165" rx="8" fill="{'#FEF3C7' if tra_active else '#FFFFFF'}" stroke="{'#D97706' if tra_active else '#CBD5E1'}" stroke-width="{'3' if tra_active else '1.5'}" filter="url(#shadow-k4)"/>
  <rect x="45" y="80" width="140" height="26" rx="5" fill="#F59E0B"/>
  <text x="115" y="98" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">TRANSPARENCY</text>
  <text x="45" y="125" font-size="12" font-weight="700" fill="#92400E">Open &amp; Clear Communication:</text>
  <text x="45" y="145" font-size="11" fill="#475569">• Decisions and actions clear to all stakeholders</text>
  <text x="45" y="163" font-size="11" fill="#475569">• Audited financial statements accessible to shareholders</text>
  <text x="45" y="181" font-size="11" fill="#475569">• Full disclosure of shareholder voting rights before AGMs</text>
  <text x="45" y="199" font-size="11" fill="#475569">• Zero hidden corruption or secret off-book transactions</text>

  <!-- Quadrant 2: Top-Right - Accountability -->
  <rect x="390" y="65" width="340" height="165" rx="8" fill="{'#E0F2FE' if acc_active else '#FFFFFF'}" stroke="{'#0284C7' if acc_active else '#CBD5E1'}" stroke-width="{'3' if acc_active else '1.5'}" filter="url(#shadow-k4)"/>
  <rect x="405" y="80" width="140" height="26" rx="5" fill="#0284C7"/>
  <text x="475" y="98" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">ACCOUNTABILITY</text>
  <text x="405" y="125" font-size="12" font-weight="700" fill="#0C4A6E">Answerability for Actions:</text>
  <text x="405" y="145" font-size="11" fill="#475569">• Management answerable for all operational decisions</text>
  <text x="405" y="163" font-size="11" fill="#475569">• Independent internal &amp; external financial auditors</text>
  <text x="405" y="181" font-size="11" fill="#475569">• Regular presentations of accurate annual reports at AGMs</text>
  <text x="405" y="199" font-size="11" fill="#475569">• Clear governance roles, responsibilities &amp; delegations</text>

  <!-- Quadrant 3: Bottom-Left - Responsibility -->
  <rect x="30" y="245" width="340" height="165" rx="8" fill="{'#DCFCE7' if res_active else '#FFFFFF'}" stroke="{'#16A34A' if res_active else '#CBD5E1'}" stroke-width="{'3' if res_active else '1.5'}" filter="url(#shadow-k4)"/>
  <rect x="45" y="260" width="140" height="26" rx="5" fill="#16A34A"/>
  <text x="115" y="278" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">RESPONSIBILITY</text>
  <text x="45" y="305" font-size="12" font-weight="700" fill="#14532D">Community &amp; Ecological Duty:</text>
  <text x="45" y="325" font-size="11" fill="#475569">• Protecting the communities where business operates</text>
  <text x="45" y="343" font-size="11" fill="#475569">• Remedial environmental actions (clean air, water, waste)</text>
  <text x="45" y="361" font-size="11" fill="#475569">• Respect for human rights and occupational safety standards</text>
  <text x="45" y="379" font-size="11" fill="#475569">• Active corporate social investment (CSI) programs</text>

  <!-- Quadrant 4: Bottom-Right - Fairness -->
  <rect x="390" y="245" width="340" height="165" rx="8" fill="{'#FCE7F3' if fai_active else '#FFFFFF'}" stroke="{'#DB2777' if fai_active else '#CBD5E1'}" stroke-width="{'3' if fai_active else '1.5'}" filter="url(#shadow-k4)"/>
  <rect x="405" y="260" width="140" height="26" rx="5" fill="#DB2777"/>
  <text x="475" y="278" font-size="12" font-weight="700" fill="#FFFFFF" text-anchor="middle">FAIRNESS</text>
  <text x="405" y="305" font-size="12" font-weight="700" fill="#9D174D">Justice &amp; Non-Discrimination:</text>
  <text x="405" y="325" font-size="11" fill="#475569">• Equitable treatment of minority &amp; majority shareholders</text>
  <text x="405" y="343" font-size="11" fill="#475569">• Compliance with Employment Equity Act (EEA) standards</text>
  <text x="405" y="361" font-size="11" fill="#475569">• Non-discriminatory workplace policies and fair pay scales</text>
  <text x="405" y="379" font-size="11" fill="#475569">• Respecting intellectual property and competitor rights</text>

  <!-- Center Hub Emblem -->
  <circle cx="380" cy="240" r="32" fill="#0F172A" stroke="#FFFFFF" stroke-width="3"/>
  <text x="380" y="235" font-size="10" font-weight="800" fill="#38BDF8" text-anchor="middle">KING IV</text>
  <text x="380" y="248" font-size="8" font-weight="600" fill="#F8FAFC" text-anchor="middle">ETHICS</text>

  <!-- Footer -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">King IV Mandate: Ethical &amp; Effective Leadership to achieve Good Performance, Effective Control &amp; Sustainability</text>
</svg>"""
    return svg


def build_ethics_vs_professionalism_venn_svg(
    seed: int,
    highlight_zone: Optional[str] = None,
) -> str:
    """Generates an authoritative vector SVG contrasting Ethics vs Professionalism in the South African enterprise:
    - Left Circle: Ethics (Moral compass, right vs wrong, societal values, business ethics, honesty)
    - Right Circle: Professionalism (Standards, competence, conduct, appearance, etiquette, work time)
    - Center Intersection: Sustainable Business Excellence & Ethical Leadership
    
    Dynamic seed variance modifies the highlighted zone, accents, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    zones = ["ethics", "professionalism", "intersection"]
    if not highlight_zone or highlight_zone.lower() not in zones:
        highlight_zone = rng.choice(zones)
    highlight_zone = highlight_zone.lower()

    eth_active = (highlight_zone == "ethics")
    pro_active = (highlight_zone == "professionalism")
    int_active = (highlight_zone == "intersection")

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-venn" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.12"/>
    </filter>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">ETHICAL BEHAVIOUR VS PROFESSIONAL BEHAVIOUR</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | CONCEPTUAL COMPARISON</text>

  <!-- Left Circle: Ethics -->
  <circle cx="280" cy="240" r="160" fill="{'#FEF3C7' if eth_active else '#FEF9C3'}" fill-opacity="0.7" stroke="{'#D97706' if eth_active else '#CA8A04'}" stroke-width="{'3' if eth_active else '2'}" filter="url(#shadow-venn)"/>
  
  <!-- Right Circle: Professionalism -->
  <circle cx="480" cy="240" r="160" fill="{'#BAE6FD' if pro_active else '#E0F2FE'}" fill-opacity="0.7" stroke="{'#0284C7' if pro_active else '#0284C7'}" stroke-width="{'3' if pro_active else '2'}" filter="url(#shadow-venn)"/>

  <!-- Left Content: Ethics -->
  <text x="180" y="150" font-size="14" font-weight="800" fill="#92400E" text-anchor="middle">ETHICAL BEHAVIOUR</text>
  <text x="180" y="170" font-size="11" font-weight="600" fill="#B45309" text-anchor="middle">(Actions of the Business)</text>
  <text x="180" y="195" font-size="11" fill="#78350F" text-anchor="middle">• Principles of right vs wrong</text>
  <text x="180" y="215" font-size="11" fill="#78350F" text-anchor="middle">• Moral compass for choices</text>
  <text x="180" y="235" font-size="11" fill="#78350F" text-anchor="middle">• Values acceptable to society</text>
  <text x="180" y="255" font-size="11" fill="#78350F" text-anchor="middle">• Truthful in crisis &amp; marketing</text>
  <text x="180" y="275" font-size="11" fill="#78350F" text-anchor="middle">• No price fixing or tax evasion</text>
  <text x="180" y="295" font-size="11" fill="#78350F" text-anchor="middle">• Protecting the environment</text>

  <!-- Right Content: Professionalism -->
  <text x="580" y="150" font-size="14" font-weight="800" fill="#0C4A6E" text-anchor="middle">PROFESSIONAL BEHAVIOUR</text>
  <text x="580" y="170" font-size="11" font-weight="600" fill="#0369A1" text-anchor="middle">(Actions &amp; Conduct of Employees)</text>
  <text x="580" y="195" font-size="11" fill="#075985" text-anchor="middle">• Standards of expected conduct</text>
  <text x="580" y="215" font-size="11" fill="#075985" text-anchor="middle">• Appropriate appearance &amp; dress</text>
  <text x="580" y="235" font-size="11" fill="#075985" text-anchor="middle">• Polite communication &amp; respect</text>
  <text x="580" y="255" font-size="11" fill="#075985" text-anchor="middle">• Effective use of work time</text>
  <text x="580" y="275" font-size="11" fill="#075985" text-anchor="middle">• Confidentiality of client data</text>
  <text x="580" y="295" font-size="11" fill="#075985" text-anchor="middle">• Taking responsibility for errors</text>

  <!-- Intersection Content: Sustainable Leadership -->
  <text x="380" y="190" font-size="12" font-weight="800" fill="#14532D" text-anchor="middle">SHARED HUB</text>
  <text x="380" y="210" font-size="10" font-weight="700" fill="#166534" text-anchor="middle">• Code of Conduct</text>
  <text x="380" y="230" font-size="10" font-weight="700" fill="#166534" text-anchor="middle">• Integrity &amp; Trust</text>
  <text x="380" y="250" font-size="10" font-weight="700" fill="#166534" text-anchor="middle">• King IV Compliance</text>
  <text x="380" y="270" font-size="10" font-weight="700" fill="#166534" text-anchor="middle">• Long-term Sustainability</text>
  <text x="380" y="290" font-size="10" font-weight="700" fill="#166534" text-anchor="middle">• High Public Reputation</text>

  <!-- Footer -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Key Distinction: Ethics is the moral compass of the business; Professionalism is the standard of conduct demonstrated by employees</text>
</svg>"""
    return svg


def build_unethical_practices_remediation_matrix_svg(
    seed: int,
    highlight_row: Optional[int] = None,
) -> str:
    """Generates an authoritative vector SVG illustrating the Remediation Matrix for Unethical & Unprofessional Practices:
    Row 1: Unfair Advertising -> Misleading claims -> ASA compliance & truthful disclosure
    Row 2: Rural Pricing -> Price gouging isolated consumers -> Fair pricing & shared transport logistics
    Row 3: Taxation / Tax Evasion -> Hiding revenue from SARS -> Accurate invoicing, VAT & voluntary disclosure
    Row 4: Sexual Harassment -> Unwelcome attention / quid pro quo -> Clear policy, reporting channels & SAPS
    Row 5: Unauthorized Funds & Time Abuse -> Resource theft & slacking -> Internal audits, biometric logging & signed codes
    
    Dynamic seed variance modifies highlighted row, accent colors, and seed reference badge.
    """
    rng = random.Random(seed)
    ref_num = seed % 10000

    if highlight_row is None or highlight_row not in range(1, 6):
        highlight_row = rng.randint(1, 5)

    svg = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 760 480" width="100%" height="100%" style="font-family:'Segoe UI',sans-serif; background:#FFFFFF;">
  <defs>
    <filter id="shadow-rem" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="1" stdDeviation="2" flood-opacity="0.10"/>
    </filter>
  </defs>

  <!-- Header -->
  <rect x="20" y="15" width="720" height="36" rx="6" fill="#0F172A"/>
  <text x="35" y="39" font-size="15" font-weight="700" fill="#F8FAFC">UNETHICAL &amp; UNPROFESSIONAL PRACTICES: REMEDIATION MATRIX</text>
  <text x="725" y="39" font-size="11" font-weight="600" fill="#94A3B8" text-anchor="end">REF #{ref_num:04d} | STATUTORY MITIGATION</text>

  <!-- Table Column Headers -->
  <rect x="30" y="60" width="180" height="28" fill="#334155"/>
  <text x="120" y="78" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">PRACTICE (TYPE)</text>

  <rect x="215" y="60" width="245" height="28" fill="#334155"/>
  <text x="337" y="78" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">CHALLENGE &amp; IMPACT</text>

  <rect x="465" y="60" width="265" height="28" fill="#334155"/>
  <text x="597" y="78" font-size="11" font-weight="700" fill="#FFFFFF" text-anchor="middle">CORPORATE REMEDIATION STRATEGY</text>

  <!-- Row 1: Unfair Advertising -->
  <rect x="30" y="92" width="700" height="60" rx="4" fill="{'#FEF3C7' if highlight_row == 1 else '#F8FAFC'}" stroke="{'#D97706' if highlight_row == 1 else '#E2E8F0'}" stroke-width="{'2' if highlight_row == 1 else '1'}"/>
  <text x="40" y="116" font-size="11" font-weight="700" fill="#B45309">1. Unfair Advertising</text>
  <text x="40" y="134" font-size="9" fill="#78350F">[Unethical Business Action]</text>
  <text x="225" y="116" font-size="10" fill="#1E293B">Deceptive claims, bait-and-switch,</text>
  <text x="225" y="132" font-size="10" fill="#1E293B">eroding consumer trust &amp; ASA sanctions</text>
  <text x="475" y="116" font-size="10" fill="#166534">• Adhere strictly to ASA code of conduct</text>
  <text x="475" y="132" font-size="10" fill="#166534">• Ensure truthful claims &amp; accurate pricing</text>

  <!-- Row 2: Pricing of Goods in Rural Areas -->
  <rect x="30" y="156" width="700" height="60" rx="4" fill="{'#FEF3C7' if highlight_row == 2 else '#FFFFFF'}" stroke="{'#D97706' if highlight_row == 2 else '#E2E8F0'}" stroke-width="{'2' if highlight_row == 2 else '1'}"/>
  <text x="40" y="180" font-size="11" font-weight="700" fill="#B45309">2. Rural Price Gouging</text>
  <text x="40" y="198" font-size="9" fill="#78350F">[Unethical Business Action]</text>
  <text x="225" y="180" font-size="10" fill="#1E293B">Inflating prices on captive villagers,</text>
  <text x="225" y="196" font-size="10" fill="#1E293B">sales decline &amp; customer disloyalty</text>
  <text x="475" y="180" font-size="10" fill="#166534">• Charge fair market-related prices</text>
  <text x="475" y="196" font-size="10" fill="#166534">• Share bulk transport logistics to cut costs</text>

  <!-- Row 3: Taxation / Tax Evasion -->
  <rect x="30" y="220" width="700" height="60" rx="4" fill="{'#FEF3C7' if highlight_row == 3 else '#F8FAFC'}" stroke="{'#D97706' if highlight_row == 3 else '#E2E8F0'}" stroke-width="{'2' if highlight_row == 3 else '1'}"/>
  <text x="40" y="244" font-size="11" font-weight="700" fill="#B45309">3. Tax Evasion</text>
  <text x="40" y="262" font-size="9" fill="#78350F">[Unethical Business Action]</text>
  <text x="225" y="244" font-size="10" fill="#1E293B">Deliberately falsifying revenue to SARS,</text>
  <text x="225" y="260" font-size="10" fill="#1E293B">heavy penalties &amp; criminal prosecution</text>
  <text x="475" y="244" font-size="10" fill="#166534">• Submit accurate returns on time</text>
  <text x="475" y="260" font-size="10" fill="#166534">• Disclose all income &amp; apply for SARS amnesty</text>

  <!-- Row 4: Sexual Harassment -->
  <rect x="30" y="284" width="700" height="60" rx="4" fill="{'#E0F2FE' if highlight_row == 4 else '#FFFFFF'}" stroke="{'#0284C7' if highlight_row == 4 else '#E2E8F0'}" stroke-width="{'2' if highlight_row == 4 else '1'}"/>
  <text x="40" y="308" font-size="11" font-weight="700" fill="#0369A1">4. Sexual Harassment</text>
  <text x="40" y="326" font-size="9" fill="#075985">[Unprofessional Conduct]</text>
  <text x="225" y="308" font-size="10" fill="#1E293B">Unwelcome attention, quid pro quo,</text>
  <text x="225" y="324" font-size="10" fill="#1E293B">victim trauma, absenteeism &amp; lawsuits</text>
  <text x="475" y="308" font-size="10" fill="#166534">• Clear anti-harassment disciplinary policy</text>
  <text x="475" y="324" font-size="10" fill="#166534">• Create safe reporting &amp; refer crimes to SAPS</text>

  <!-- Row 5: Unauthorized Funds & Work Time Abuse -->
  <rect x="30" y="348" width="700" height="60" rx="4" fill="{'#E0F2FE' if highlight_row == 5 else '#F8FAFC'}" stroke="{'#0284C7' if highlight_row == 5 else '#E2E8F0'}" stroke-width="{'2' if highlight_row == 5 else '1'}"/>
  <text x="40" y="372" font-size="11" font-weight="700" fill="#0369A1">5. Funds &amp; Time Abuse</text>
  <text x="40" y="390" font-size="9" fill="#075985">[Unprofessional Conduct]</text>
  <text x="225" y="372" font-size="10" fill="#1E293B">Private use of assets, personal calls,</text>
  <text x="225" y="388" font-size="10" fill="#1E293B">slacking, lost output &amp; missed deadlines</text>
  <text x="475" y="372" font-size="10" fill="#166534">• Internal audit checks &amp; signed conduct code</text>
  <text x="475" y="388" font-size="10" fill="#166534">• Monitor tasks &amp; offer flexible personal time</text>

  <!-- Footer -->
  <rect x="30" y="420" width="700" height="36" rx="6" fill="#F1F5F9"/>
  <text x="380" y="442" font-size="11" font-weight="600" fill="#334155" text-anchor="middle">Remediation Doctrine: Proactive internal policies, transparent audits, and King IV compliance eliminate unethical &amp; unprofessional practices</text>
</svg>"""
    return svg


# ---------------------------------------------------------------------------
# 6-Pillar Question Factory Helper
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    title: str,
    question_text: str,
    options: List[str],
    correct_idx: int,
    explanation: str,
    hints: List[str],
    marking_schema: List[Dict[str, Any]],
    misconception_tags: List[str],
    diagram_spec: Optional[Dict[str, Any]] = None,
    term: int = 1,
    caps_weight_percent: int = 15,
    suggested_duration_mins: int = 4,
    blooms_taxonomy: str = "Applying",
) -> Dict[str, Any]:
    """Helper factory for 6-pillar compliant question payloads."""
    correct_answer = options[correct_idx]

    if not hints or len(hints) < 3:
        hints = [
            f"Recall the principles governing {title}.",
            "Assess whether the issue involves King Code governance, ethical business actions, or professional employee conduct.",
            "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
        ]

    return {
        "subskill_id": subskill_id,
        "title": title,
        "question_text": question_text,
        "options": options,
        "correct_answer": correct_answer,
        "correct_idx": correct_idx,
        "explanation": explanation,
        "hints": hints,
        "marking_schema": marking_schema,
        "misconception_tags": misconception_tags,
        "term": term,
        "caps_weight_percent": caps_weight_percent,
        "suggested_duration_mins": suggested_duration_mins,
        "blooms_taxonomy": blooms_taxonomy,
        "mode": f"elementary_{subskill_id}",
        "diagram_spec": diagram_spec,
    }

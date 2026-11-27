"""Grade 10 Business Studies Term 2 Topic 6: Contemporary Socio-Economic Issues.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 2/01. Contemporary socio economic issues.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional, Tuple

TERM = 2
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Contemporary socio economic issues"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_socio_economic_radar_svg(
    active_issue: str,
    levels: Optional[Dict[str, int]] = None,
    seed: int = 101,
) -> str:
    """Builds a 5-dimension Socio-Economic Risk Radar diagram.

    Dimensions:
    1. Poverty & Inequality
    2. Health & HIV/AIDS
    3. Gambling & Fraud
    4. Piracy & Counterfeit
    5. Labour Unrest & Crime
    """
    rng = random.Random(seed)
    dims = [
        "Poverty & Inequality",
        "Health & HIV/AIDS",
        "Gambling & Fraud",
        "Piracy & Counterfeit",
        "Labour Unrest & Crime",
    ]
    if levels is None:
        levels = {d: rng.randint(45, 95) for d in dims}

    # Center at (300, 240), radius R=150
    import math

    cx, cy, r_max = 300, 240, 140
    angles = [i * 2 * math.pi / 5 - math.pi / 2 for i in range(5)]

    # Grid rings at 25%, 50%, 75%, 100%
    ring_paths = []
    for frac in [0.25, 0.5, 0.75, 1.0]:
        pts = []
        for a in angles:
            x = cx + r_max * frac * math.cos(a)
            y = cy + r_max * frac * math.sin(a)
            pts.append(f"{x:.1f},{y:.1f}")
        ring_paths.append(" ".join(pts))

    # Axis spokes and text labels
    spokes = []
    labels = []
    for i, a in enumerate(angles):
        x_end = cx + r_max * math.cos(a)
        y_end = cy + r_max * math.sin(a)
        spokes.append(f'<line x1="{cx}" y1="{cy}" x2="{x_end:.1f}" y2="{y_end:.1f}" stroke="#CBD5E1" stroke-width="1.5" stroke-dasharray="3 3"/>')

        # Label position slightly further out
        x_lbl = cx + (r_max + 38) * math.cos(a)
        y_lbl = cy + (r_max + 28) * math.sin(a)
        is_active = (dims[i].lower() in active_issue.lower() or active_issue.lower() in dims[i].lower())
        lbl_col = "#0F172A" if not is_active else "#B91C1C"
        lbl_weight = "bold" if is_active else "600"
        labels.append(
            f'<text x="{x_lbl:.1f}" y="{y_lbl:.1f}" font-family="system-ui, sans-serif" '
            f'font-size="11" font-weight="{lbl_weight}" fill="{lbl_col}" text-anchor="middle" '
            f'alignment-baseline="middle">{html.escape(dims[i])}</text>'
        )

    # Data polygon
    data_pts = []
    circle_markers = []
    for i, d in enumerate(dims):
        val = levels.get(d, 60)
        frac = max(0.1, min(1.0, val / 100.0))
        x = cx + r_max * frac * math.cos(angles[i])
        y = cy + r_max * frac * math.sin(angles[i])
        data_pts.append(f"{x:.1f},{y:.1f}")
        is_active = (d.lower() in active_issue.lower() or active_issue.lower() in d.lower())
        dot_col = "#DC2626" if is_active else "#2563EB"
        circle_markers.append(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5" fill="{dot_col}" stroke="#FFFFFF" stroke-width="1.5"/>'
        )

    data_poly_str = " ".join(data_pts)
    accent_seed = rng.choice(["#2563EB", "#7C3AED", "#059669"])

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <defs>
    <linearGradient id="polyGrad" x1="0%" y1="0%" x2="100%" y2="100%">
      <stop offset="0%" stop-color="{accent_seed}" stop-opacity="0.35"/>
      <stop offset="100%" stop-color="#DC2626" stop-opacity="0.45"/>
    </linearGradient>
    <filter id="shadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
  </defs>

  <!-- Background Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Title Badge -->
  <rect x="28" y="24" width="270" height="32" rx="6" fill="#1E293B"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">SOCIO-ECONOMIC RISK RADAR</text>

  <rect x="306" y="24" width="266" height="32" rx="6" fill="#FEF2F2" stroke="#FCA5A5" stroke-width="1"/>
  <text x="318" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#B91C1C">FOCUS: {html.escape(active_issue.upper())[:32]}</text>

  <!-- Radar Rings -->
  {''.join(f'<polygon points="{pts}" fill="none" stroke="#E2E8F0" stroke-width="1"/>' for pts in ring_paths)}
  <circle cx="{cx}" cy="{cy}" r="2" fill="#94A3B8"/>

  <!-- Spokes -->
  {''.join(spokes)}

  <!-- Data Polygon -->
  <polygon points="{data_poly_str}" fill="url(#polyGrad)" stroke="#DC2626" stroke-width="2.5" filter="url(#shadow)"/>

  <!-- Data Points -->
  {''.join(circle_markers)}

  <!-- Axis Labels -->
  {''.join(labels)}

  <!-- Legend & Risk Thresholds -->
  <g transform="translate(40, 424)">
    <rect width="520" height="34" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <circle cx="20" cy="17" r="4" fill="#10B981"/>
    <text x="30" y="21" font-family="system-ui, sans-serif" font-size="10" fill="#475569">Low Risk (0-30%)</text>

    <circle cx="150" cy="17" r="4" fill="#F59E0B"/>
    <text x="160" y="21" font-family="system-ui, sans-serif" font-size="10" fill="#475569">Moderate Risk (31-60%)</text>

    <circle cx="310" cy="17" r="4" fill="#DC2626"/>
    <text x="320" y="21" font-family="system-ui, sans-serif" font-size="10" fill="#475569">Severe Threat (&gt;60%)</text>

    <rect x="430" y="7" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="469" y="21" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_piracy_counterfeiting_flow_svg(
    remedy_type: str,
    creative_work: str,
    threat_name: str,
    seed: int = 101,
) -> str:
    """Builds an Intellectual Property vs Illicit Market comparative vector flow diagram.

    Contrasts:
    - Upper Branch: Legitimate Innovation & IP Defense (Copyright / Patent / Trademark)
    - Lower Branch: Illicit Exploitation (Piracy / Counterfeiting / Bootlegging)
    """
    rng = random.Random(seed)
    loss_pct = rng.randint(25, 65)

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <defs>
    <filter id="cardShadow" x="-5%" y="-5%" width="110%" height="110%">
      <feDropShadow dx="0" dy="2" stdDeviation="3" flood-opacity="0.08"/>
    </filter>
    <marker id="arrowGreen" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#15803D"/>
    </marker>
    <marker id="arrowRed" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="6" markerHeight="6" orient="auto-start-reverse">
      <path d="M 0 1 L 8 5 L 0 9 z" fill="#B91C1C"/>
    </marker>
  </defs>

  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">INTELLECTUAL PROPERTY vs ILLICIT TRADE</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#ECFDF5" stroke="#A7F3D0" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#065F46">LEGAL REMEDY: {html.escape(remedy_type.upper())}</text>

  <!-- Original Innovation Hub (Left) -->
  <g transform="translate(30, 160)" filter="url(#cardShadow)">
    <rect width="130" height="150" rx="8" fill="#FFFFFF" stroke="#3B82F6" stroke-width="2"/>
    <rect width="130" height="34" rx="8" fill="#EFF6FF"/>
    <text x="65" y="22" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8" text-anchor="middle">CREATOR / FIRM</text>
    
    <text x="65" y="60" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#0F172A" text-anchor="middle">R&amp;D &amp; Design</text>
    <rect x="12" y="72" width="106" height="30" rx="4" fill="#F1F5F9"/>
    <text x="65" y="91" font-family="system-ui, sans-serif" font-size="9" fill="#334155" text-anchor="middle">{html.escape(creative_work[:16])}</text>

    <text x="65" y="125" font-family="system-ui, sans-serif" font-size="9" fill="#64748B" text-anchor="middle">Capital Investment</text>
    <text x="65" y="138" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#0F172A" text-anchor="middle">High Fixed Costs</text>
  </g>

  <!-- Connecting Arrows from Hub -->
  <path d="M 160 210 Q 195 140 230 140" fill="none" stroke="#15803D" stroke-width="2.5" marker-end="url(#arrowGreen)"/>
  <path d="M 160 260 Q 195 330 230 330" fill="none" stroke="#B91C1C" stroke-width="2.5" stroke-dasharray="4 4" marker-end="url(#arrowRed)"/>

  <!-- Upper Channel: Legitimate Protected Pipeline (Green) -->
  <g transform="translate(235, 75)" filter="url(#cardShadow)">
    <rect width="325" height="130" rx="8" fill="#FFFFFF" stroke="#10B981" stroke-width="1.5"/>
    <rect width="325" height="30" rx="8" fill="#ECFDF5"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#047857">PROTECTED COMMERCIAL PIPELINE</text>

    <rect x="14" y="42" width="90" height="72" rx="6" fill="#F0FDF4" stroke="#86EFAC" stroke-width="1"/>
    <text x="59" y="62" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#15803D" text-anchor="middle">STATUTORY</text>
    <text x="59" y="78" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#15803D" text-anchor="middle">RIGHTS</text>
    <text x="59" y="98" font-family="system-ui, sans-serif" font-size="9" fill="#166534" text-anchor="middle">{html.escape(remedy_type)}</text>

    <text x="114" y="78" font-family="system-ui, sans-serif" font-size="18" fill="#10B981">→</text>

    <rect x="135" y="42" width="176" height="72" rx="6" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="223" y="62" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#0F172A" text-anchor="middle">Authorized Sales &amp; Royalties</text>
    <text x="223" y="80" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">• Genuine quality guaranteed</text>
    <text x="223" y="96" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">• Sustains reinvestment in R&amp;D</text>
  </g>

  <!-- Lower Channel: Illicit Exploitation Leakage (Red) -->
  <g transform="translate(235, 265)" filter="url(#cardShadow)">
    <rect width="325" height="140" rx="8" fill="#FFFFFF" stroke="#EF4444" stroke-width="1.5"/>
    <rect width="325" height="30" rx="8" fill="#FEF2F2"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#B91C1C">ILLICIT EXPLOITATION: {html.escape(threat_name.upper())}</text>

    <rect x="14" y="42" width="90" height="82" rx="6" fill="#FFF1F2" stroke="#FDA4AF" stroke-width="1"/>
    <text x="59" y="64" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#BE123C" text-anchor="middle">PIRACY /</text>
    <text x="59" y="80" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#BE123C" text-anchor="middle">BOOTLEG</text>
    <text x="59" y="102" font-family="system-ui, sans-serif" font-size="9" fill="#9F1239" text-anchor="middle">Zero Royalties</text>

    <text x="114" y="84" font-family="system-ui, sans-serif" font-size="18" fill="#EF4444">→</text>

    <rect x="135" y="42" width="176" height="82" rx="6" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="223" y="60" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#991B1B" text-anchor="middle">Economic Damage to Business</text>
    <text x="223" y="78" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">• Sales eroded by ~{loss_pct}%</text>
    <text x="223" y="94" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">• Brand reputation compromised</text>
    <text x="223" y="110" font-family="system-ui, sans-serif" font-size="9" fill="#475569" text-anchor="middle">• Substandard consumer hazard</text>
  </g>

  <!-- Seed Stamp -->
  <g transform="translate(40, 428)">
    <rect width="520" height="28" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="16" y="18" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#475569">Remedy Authority: CIPC / Copyright Act / Trade Marks Act</text>
    <rect x="430" y="4" width="78" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="469" y="18" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_strike_dispute_timeline_svg(
    active_phase: str,
    status_type: str,
    resolution_mechanism: str,
    seed: int = 101,
) -> str:
    """Builds a Labour Dispute & Strike Escalation Process Timeline SVG.

    Stages:
    1. Workplace Grievance & Internal Talks
    2. Deadlock & Referral to CCMA
    3. Conciliation (30-Day Certificate)
    4. 48-Hour Strike Notice
    5. Protected Industrial Action
    6. Collective Settlement Agreement
    """
    rng = random.Random(seed)
    is_protected = ("unprotected" not in status_type.lower() and "wildcat" not in status_type.lower())

    stages = [
        ("1. Grievance", "Internal Talks"),
        ("2. Dispute", "CCMA Referral"),
        ("3. Conciliate", "30-Day Period"),
        ("4. Notice", "48h Written"),
        ("5. Strike", "Industrial Action"),
        ("6. Resolution", "New Agreement"),
    ]

    cards = []
    x_start = 28
    width_box = 84
    gap = 9

    for i, (title, sub) in enumerate(stages):
        x = x_start + i * (width_box + gap)
        is_current = (title.split(".")[1].strip().lower() in active_phase.lower() or active_phase.lower() in title.lower())
        
        box_stroke = "#DC2626" if is_current else "#CBD5E1"
        header_fill = "#FEF2F2" if is_current else "#F1F5F9"
        header_text_col = "#B91C1C" if is_current else "#475569"
        border_width = "2" if is_current else "1"

        cards.append(f"""
    <g transform="translate({x}, 130)">
      <rect width="{width_box}" height="140" rx="6" fill="#FFFFFF" stroke="{box_stroke}" stroke-width="{border_width}"/>
      <rect width="{width_box}" height="28" rx="6" fill="{header_fill}"/>
      <text x="{width_box/2}" y="18" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="{header_text_col}" text-anchor="middle">{html.escape(title)}</text>
      <text x="{width_box/2}" y="52" font-family="system-ui, sans-serif" font-size="9" font-weight="600" fill="#0F172A" text-anchor="middle">{html.escape(sub)}</text>
      
      <line x1="8" y1="65" x2="{width_box-8}" y2="65" stroke="#F1F5F9" stroke-width="1"/>
      
      <circle cx="{width_box/2}" cy="95" r="14" fill="{'#DC2626' if is_current else '#E2E8F0'}"/>
      <text x="{width_box/2}" y="99" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="{'#FFFFFF' if is_current else '#64748B'}" text-anchor="middle">{i+1}</text>
    </g>""")

    status_badge_col = "#15803D" if is_protected else "#B91C1C"
    status_badge_bg = "#ECFDF5" if is_protected else "#FEF2F2"
    status_badge_border = "#A7F3D0" if is_protected else "#FCA5A5"

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="280" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">LABOUR DISPUTE &amp; STRIKE TIMELINE</text>

  <rect x="318" y="24" width="254" height="32" rx="6" fill="{status_badge_bg}" stroke="{status_badge_border}" stroke-width="1"/>
  <text x="330" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{status_badge_col}">STATUS: {html.escape(status_type.upper()[:28])}</text>

  <!-- Subtitle -->
  <text x="28" y="85" font-family="system-ui, sans-serif" font-size="11" fill="#475569">Statutory framework under the Labour Relations Act (LRA 66 of 1995)</text>

  <!-- Step Progression Bar -->
  <line x1="50" y1="110" x2="550" y2="110" stroke="#CBD5E1" stroke-width="3" stroke-linecap="round"/>

  <!-- Stage Cards -->
  {''.join(cards)}

  <!-- Detailed Diagnostic Box (Bottom) -->
  <g transform="translate(28, 290)">
    <rect width="544" height="120" rx="8" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1.5"/>
    <rect width="544" height="30" rx="8" fill="#F1F5F9"/>
    <text x="16" y="20" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1E293B">DISPUTE RESOLUTION PARAMETERS</text>

    <text x="16" y="55" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Active Phase Focus:</text>
    <text x="145" y="55" font-family="system-ui, sans-serif" font-size="10" fill="#0F172A">{html.escape(active_phase)}</text>

    <text x="16" y="75" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Statutory Mechanism:</text>
    <text x="145" y="75" font-family="system-ui, sans-serif" font-size="10" fill="#0F172A">{html.escape(resolution_mechanism)}</text>

    <text x="16" y="95" font-family="system-ui, sans-serif" font-size="10" font-weight="600" fill="#334155">Legal Compliance:</text>
    <text x="145" y="95" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="{status_badge_col}">{html.escape(status_type)}</text>
  </g>

  <!-- Seed Stamp -->
  <g transform="translate(28, 428)">
    <rect width="544" height="28" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="18" font-family="system-ui, sans-serif" font-size="10" fill="#64748B">Statutory Authority: CCMA / Labour Court of South Africa</text>
    <rect x="450" y="4" width="80" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="490" y="18" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Scenarios & Namelists
# ---------------------------------------------------------------------------

SA_BUSINESS_ENTITIES = [
    {"name": "Soweto Craft Bakers", "location": "Soweto, Gauteng", "sector": "Food & Beverage", "owner": "Mr Nkabinde"},
    {"name": "Cape Winelands Logistics", "location": "Stellenbosch, Western Cape", "sector": "Transport & Freight", "owner": "Ms Van der Merwe"},
    {"name": "Durban Marine Engineering", "location": "Durban Harbour, KZN", "sector": "Heavy Manufacturing", "owner": "Mr Govender"},
    {"name": "Polokwane Fresh Produce", "location": "Polokwane, Limpopo", "sector": "Agro-processing", "owner": "Mrs Malatji"},
    {"name": "Gqeberha Component Assembly", "location": "Gqeberha, Eastern Cape", "sector": "Automotive Parts", "owner": "Mr Botha"},
    {"name": "Ekurhuleni Textile Mills", "location": "Germiston, Gauteng", "sector": "Textiles & Garments", "owner": "Mrs Sithole"},
    {"name": "Highveld Timber Supplies", "location": "Nelspruit, Mpumalanga", "sector": "Forestry & Wood", "owner": "Mr Khumalo"},
    {"name": "Kimberley Tech Innovations", "location": "Kimberley, Northern Cape", "sector": "Software & Digital", "owner": "Ms Jacobs"},
]


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Formatter
# ---------------------------------------------------------------------------

def make_6pillar_question(
    subskill_id: str,
    question_text: str,
    options: List[str],
    correct_answer: str,
    explanation: str,
    diagram_svg: str,
    hints: List[str],
    misconception_tags: List[str],
    difficulty: str = "medium",
    duration_mins: int = 4,
    marks: int = 4,
) -> Dict[str, Any]:
    """Assembles a strictly-compliant 6-pillar question payload."""
    clean_options = [opt.strip() for opt in options]
    clean_correct = correct_answer.strip()
    if clean_correct not in clean_options:
        raise ValueError(f"Correct answer '{clean_correct}' not found in options: {clean_options}")

    return {
        "term": TERM,
        "caps_weight_percent": CAPS_WEIGHT_PERCENT,
        "suggested_duration_mins": duration_mins,
        "mode": f"elementary_{subskill_id}",
        "subskill": subskill_id,
        "subskill_id": subskill_id,
        "difficulty": difficulty,
        "marks": marks,
        "question_text": question_text.strip(),
        "options": clean_options,
        "correct_answer": clean_correct,
        "explanation": explanation.strip(),
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": diagram_svg,
            "diagram_role": "context",
        },
        "hints": hints,
        "misconception_tags": misconception_tags,
        "marking_schema": {
            "type": "multiple_choice",
            "total_marks": marks,
            "criteria": [
                f"Identify the correct concept or solution for '{subskill_id}' [2 marks]",
                "Distinguish accurate business impact or statutory remedy from common distractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

"""Grade 10 Business Studies Term 3 Topic 14: Presentation of Business Information.
Common utilities, SVG visual builders, helpers, and 6-pillar question contracts.

Grounding:
- curriculum_docs_auto/BusinessStudies_Gr10/Term 4/01. Presentation of business information.md
- Strict 6-pillar schema
- VECTOR_2D_OR_GRAPH policy (publication-grade seed-varied vector SVGs)
- Strictly < 1,500 lines
"""

from __future__ import annotations

import html
import random
from typing import Any, Dict, List, Optional

TERM = 3  # Standard CAPS Term 3 curriculum placement
CAPS_WEIGHT_PERCENT = 15
SUGGESTED_DURATION_MINS = 25
TOPIC_NAME = "Presentation of business information"
GRADE = 10
SUBJECT = "Business Studies"


# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_visual_aid_selection_matrix_svg(
    active_aid: str = "Bar Graph",
    seed: int = 101,
) -> str:
    """Builds a 4-quadrant visual aid selection matrix SVG comparing data vs conceptual aids."""
    rng = random.Random(seed)

    aids = [
        ("Tables & Spreadsheets", "Detailed numerical row/column comparisons", "#2563EB", 40, 95, 240, 75),
        ("Bar & Line Graphs", "Categorical comparisons & temporal trends", "#059669", 320, 95, 240, 75),
        ("Pie Charts & Infographics", "Proportional parts of a whole & summaries", "#D97706", 40, 195, 240, 75),
        ("Flow Charts & Diagrams", "Process stages, decisions & organizational flows", "#7C3AED", 320, 195, 240, 75),
        ("Audio-Visual / Slides", "Projectors, Smartboards & video media", "#DC2626", 40, 295, 520, 70),
    ]

    cards = []
    for title, desc, col, x, y, w, h in aids:
        is_cur = (title.lower() in active_aid.lower() or active_aid.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        cards.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="{w}" height="{h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="6" height="{h}" rx="3" fill="{col}"/>
      <circle cx="20" cy="22" r="5" fill="{col}"/>
      <text x="32" y="26" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="{col}">{html.escape(title)}</text>
      <text x="32" y="44" font-family="system-ui, sans-serif" font-size="9" fill="#475569">{html.escape(desc)}</text>
      <text x="32" y="58" font-family="system-ui, sans-serif" font-size="8.5" font-weight="600" fill="#64748B">{"[SELECTED AID]" if is_cur else "Standard Business Modality"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="290" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">BUSINESS VISUAL AID SELECTION</text>

  <rect x="328" y="24" width="244" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="340" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">FOCUS: {html.escape(active_aid.upper()[:22])}</text>

  <!-- Section Label -->
  <text x="40" y="80" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#334155">CLASSIFICATION OF VISUAL &amp; AUDIO-VISUAL SUPPORT AIDS</text>

  <!-- Aid Cards -->
  {''.join(cards)}

  <!-- Footer Banner -->
  <g transform="translate(40, 395)">
    <rect width="520" height="45" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="20" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#1E293B">Effective business presentations pair clear oral communication with targeted visual aids</text>
    <text x="14" y="34" font-family="system-ui, sans-serif" font-size="8.5" fill="#64748B">Visual aids clarify complex findings, engage audience interest, and improve long-term recall</text>
    <rect x="430" y="12" width="76" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="468" y="26" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_presentation_stages_timeline_svg(
    active_stage: str = "Delivery",
    seed: int = 101,
) -> str:
    """Builds a 4-phase sequential timeline SVG of the presentation lifecycle."""
    rng = random.Random(seed)

    stages = [
        ("Phase 1: Planning", "Audience analysis, clear objectives, venue check", "#2563EB"),
        ("Phase 2: Design", "Slide structure, 6x6 rule, clear typography, visuals", "#059669"),
        ("Phase 3: Rehearsal", "Timing practice, voice modulation, peer critique", "#D97706"),
        ("Phase 4: Delivery", "Eye contact, posture, pacing, handling feedback", "#DC2626"),
    ]

    pills = []
    y_start = 85
    pill_h = 62

    for i, (sname, sdesc, scol) in enumerate(stages):
        y = y_start + i * (pill_h + 14)
        is_cur = (sname.lower() in active_stage.lower() or active_stage.lower() in sname.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = scol if is_cur else "#CBD5E1"

        pills.append(f"""
    <g transform="translate(40, {y})">
      <rect width="520" height="{pill_h}" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="8" height="{pill_h}" rx="3" fill="{scol}"/>
      <circle cx="28" cy="{pill_h/2}" r="12" fill="{scol}"/>
      <text x="28" y="{pill_h/2 + 4}" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{i+1}</text>
      
      <text x="52" y="24" font-family="system-ui, sans-serif" font-size="11.5" font-weight="700" fill="{scol}">{html.escape(sname)}</text>
      <text x="52" y="44" font-family="system-ui, sans-serif" font-size="9" fill="#475569">{html.escape(sdesc)}</text>
      
      <rect x="420" y="18" width="85" height="24" rx="4" fill="{'#FEF2F2' if is_cur and 'delivery' in sname.lower() else ('#EFF6FF' if is_cur else '#F1F5F9')}" stroke="{scol if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="462" y="34" font-family="system-ui, sans-serif" font-size="8.5" font-weight="700" fill="{scol if is_cur else '#64748B'}" text-anchor="middle">{"ACTIVE FOCUS" if is_cur else "Standard Phase"}</text>
    </g>""")

    # Connectors between phases
    connectors = []
    for i in range(3):
        yc = y_start + (i + 1) * (pill_h + 14) - 10
        connectors.append(f'<line x1="68" y1="{yc-4}" x2="68" y2="{yc+4}" stroke="#94A3B8" stroke-width="2" stroke-dasharray="2 2"/>')

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">PRESENTATION LIFECYCLE TIMELINE</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">STAGE: {html.escape(active_stage.upper()[:22])}</text>

  <!-- Connectors -->
  {''.join(connectors)}

  <!-- Phase Pills -->
  {''.join(pills)}

  <!-- Footer Banner -->
  <g transform="translate(40, 405)">
    <rect width="520" height="40" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="24" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#334155">Thorough preparation and rehearsal directly reduce nervousness and enhance delivery confidence</text>
    <rect x="440" y="10" width="66" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="473" y="24" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


def build_audience_feedback_model_svg(
    feedback_channel: str = "Constructive Q&A",
    seed: int = 101,
) -> str:
    """Builds a bilateral communication loop SVG between presenter and business audience."""
    rng = random.Random(seed)

    channels = [
        ("Verbal Dimension", "Spoken words, vocabulary, structured arguments", "#2563EB", 40, 160),
        ("Vocal Dimension", "Tone of voice, volume, pitch variation, deliberate pauses", "#059669", 220, 160),
        ("Visual Dimension", "Eye contact, body posture, slide visuals, handouts", "#D97706", 400, 160),
    ]

    channel_boxes = []
    for title, desc, col, x, y in channels:
        is_cur = (title.lower() in feedback_channel.lower() or feedback_channel.lower() in title.lower())
        border_w = "2.5" if is_cur else "1"
        bg_col = "#EFF6FF" if is_cur else "#FFFFFF"
        border_col = col if is_cur else "#CBD5E1"

        channel_boxes.append(f"""
    <g transform="translate({x}, {y})">
      <rect width="160" height="110" rx="6" fill="{bg_col}" stroke="{border_col}" stroke-width="{border_w}"/>
      <rect width="160" height="24" rx="6" fill="{col}"/>
      <text x="80" y="16" font-family="system-ui, sans-serif" font-size="10" font-weight="700" fill="#FFFFFF" text-anchor="middle">{html.escape(title.upper())}</text>
      <text x="12" y="44" font-family="system-ui, sans-serif" font-size="8.5" fill="#334155">{html.escape(desc[:45])}</text>
      <rect x="12" y="78" width="136" height="20" rx="4" fill="{'#FEF2F2' if is_cur else '#F8FAFC'}" stroke="{col if is_cur else '#E2E8F0'}" stroke-width="1"/>
      <text x="80" y="92" font-family="system-ui, sans-serif" font-size="8" font-weight="700" fill="{col}" text-anchor="middle">{"FOCUS CHANNEL" if is_cur else "Active Mode"}</text>
    </g>""")

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 480" width="100%" height="100%">
  <!-- Canvas -->
  <rect width="600" height="480" fill="#FFFFFF"/>
  <rect x="12" y="12" width="576" height="456" rx="8" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1.5"/>

  <!-- Header -->
  <rect x="28" y="24" width="310" height="32" rx="6" fill="#0F172A"/>
  <text x="40" y="45" font-family="system-ui, sans-serif" font-size="12" font-weight="700" fill="#F8FAFC">BILATERAL PRESENTATION LOOP</text>

  <rect x="348" y="24" width="224" height="32" rx="6" fill="#EFF6FF" stroke="#BFDBFE" stroke-width="1"/>
  <text x="360" y="45" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#1D4ED8">CHANNEL: {html.escape(feedback_channel.upper()[:20])}</text>

  <!-- Presenter Node (Top Left) -->
  <g transform="translate(40, 75)">
    <rect width="230" height="55" rx="6" fill="#0F172A"/>
    <text x="16" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">PRESENTER / COMMUNICATOR</text>
    <text x="16" y="42" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">Encodes business message via words, voice &amp; visuals</text>
  </g>

  <!-- Audience Node (Top Right) -->
  <g transform="translate(330, 75)">
    <rect width="230" height="55" rx="6" fill="#1E293B"/>
    <text x="16" y="24" font-family="system-ui, sans-serif" font-size="11" font-weight="700" fill="#FFFFFF">TARGET AUDIENCE / STAKEHOLDERS</text>
    <text x="16" y="42" font-family="system-ui, sans-serif" font-size="8.5" fill="#94A3B8">Decodes message, evaluates data &amp; provides feedback</text>
  </g>

  <!-- Forward Message Arrow -->
  <line x1="270" y1="95" x2="320" y2="95" stroke="#2563EB" stroke-width="2.5" marker-end="url(#arrow)"/>
  <text x="295" y="88" font-family="system-ui, sans-serif" font-size="8" font-weight="700" fill="#2563EB" text-anchor="middle">TRANSMIT</text>

  <!-- Channel Boxes -->
  {''.join(channel_boxes)}

  <!-- Feedback Loop Banner (Bottom) -->
  <g transform="translate(40, 300)">
    <rect width="520" height="60" rx="6" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5"/>
    <rect width="8" height="60" rx="3" fill="#7C3AED"/>
    <text x="24" y="22" font-family="system-ui, sans-serif" font-size="10.5" font-weight="700" fill="#7C3AED">FEEDBACK &amp; QUESTION HANDLING SESSION</text>
    <text x="24" y="38" font-family="system-ui, sans-serif" font-size="8.5" fill="#475569">Active listening, acknowledging concerns, maintaining professional composure, and verifying satisfaction</text>
    <text x="24" y="50" font-family="system-ui, sans-serif" font-size="8" font-style="italic" fill="#64748B">Constructive engagement solidifies trust and reinforces executive decision-making credibility</text>
  </g>

  <!-- Footer Banner -->
  <g transform="translate(40, 390)">
    <rect width="520" height="40" rx="6" fill="#F8FAFC" stroke="#E2E8F0" stroke-width="1"/>
    <text x="14" y="24" font-family="system-ui, sans-serif" font-size="9.5" font-weight="600" fill="#334155">Non-verbal presentations transfer information through reports, charts, and handouts with visual support</text>
    <rect x="440" y="10" width="66" height="20" rx="4" fill="#EFF6FF" stroke="#93C5FD" stroke-width="1"/>
    <text x="473" y="24" font-family="system-ui, sans-serif" font-size="9" font-weight="700" fill="#1D4ED8" text-anchor="middle">SEED: {seed}</text>
  </g>
</svg>"""


# ---------------------------------------------------------------------------
# Business Presentation Scenarios Bank
# ---------------------------------------------------------------------------

ENTERPRISE_PRESENTATION_BANK = [
    {"name": "Naledi Logistics Solutions", "location": "Kempton Park, Gauteng", "topic": "Quarterly fleet telematics and fuel efficiency trends", "presenter": "Mr Sipho Radebe"},
    {"name": "Table Mountain Organics", "location": "Paarl, Western Cape", "topic": "Annual farm-to-shelf organic revenue growth and export figures", "presenter": "Ms Annelize Bosman"},
    {"name": "Durban Marine Renewables", "location": "Durban North, KZN", "topic": "Feasibility report on offshore tidal energy generators", "presenter": "Mr Deven Chetty"},
    {"name": "Baobab Agro-Processors", "location": "Tzaneen, Limpopo", "topic": "Expansion proposal for macadamia nut roasting and packaging plant", "presenter": "Mrs Lerato Mokoena"},
    {"name": "Algoa Bay Automotive Components", "location": "Uitenhage, Eastern Cape", "topic": "Six-month quality audit on catalytic converter manufacturing defects", "presenter": "Mr Johan Fourie"},
    {"name": "Kalahari Solar Grid", "location": "Upington, Northern Cape", "topic": "Commercial solar output metrics and grid transmission reliability", "presenter": "Ms Fatima Abrahams"},
    {"name": "Lowveld Macadamia Co-operative", "location": "Nelspruit, Mpumalanga", "topic": "Smallholder farmer co-operative dividend distribution report", "presenter": "Mr Thabo Sithole"},
    {"name": "Bafokeng Digital Solutions", "location": "Phokeng, North West", "topic": "Cybersecurity compliance audit for local community healthcare clinics", "presenter": "Mr Kabelo Tau"},
]


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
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
                f"Identify the accurate presentation concept or guideline for '{subskill_id}' [2 marks]",
                "Distinguish effective business communication practices from common distractors [2 marks]",
            ],
        },
        "modality": "business_studies_theory",
        "solution_type": "conceptual_choice",
    }

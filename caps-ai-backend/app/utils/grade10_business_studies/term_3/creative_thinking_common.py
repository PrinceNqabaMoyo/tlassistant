"""Grade 10 Business Studies - Term 3 - Topic 11: Creative thinking and problem solving.
Common utilities, SVG diagram builders, and question construction factories.

Strictly adhering to:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH diagram engine policy
- 100% Deterministic Python execution (random.Random(seed))
- Zero LLM runtime calls
- Zero diagram description leaks in question prompts
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

TERM = 3
GRADE = 10
SUBJECT = "Business Studies"
TOPIC = "Creative thinking and problem solving"

# ---------------------------------------------------------------------------
# South African Business Innovation Scenarios Bank
# ---------------------------------------------------------------------------
SA_INNOVATION_ENTERPRISES = [
    {
        "name": "Bokamoso Solar Cleaners (Pty) Ltd",
        "manager": "Lesedi Radebe",
        "city": "Kimberley, Northern Cape",
        "challenge": "dust accumulation on rural solar arrays reducing energy output by 35%",
        "proposal": "autonomous waterless drone cleaning system with microfibre rollers",
    },
    {
        "name": "Ezulwini Organic Beverages CC",
        "manager": "Sipho Dlamini",
        "city": "Mbombela, Mpumalanga",
        "challenge": "rising cost of imported plastic bottles and retail demand for eco-packaging",
        "proposal": "biodegradable sugarcane bagasse containers with QR traceability",
    },
    {
        "name": "Durban Marine Cold-Chain Logistics",
        "manager": "Pravin Chetty",
        "city": "Durban, KwaZulu-Natal",
        "challenge": "perishable seafood spoilage during long-haul harbour transport delays",
        "proposal": "IoT smart-sensor refrigeration pods with automated alert triggers",
    },
    {
        "name": "KasiFresh Express Grocers",
        "manager": "Nthabiseng Mokoena",
        "city": "Soweto, Gauteng",
        "challenge": "declining foot traffic due to neighborhood shopping mall construction",
        "proposal": "WhatsApp conversational grocery ordering with e-bicycle delivery",
    },
    {
        "name": "Table Mountain Woolen Crafts",
        "manager": "Annelize van Niekerk",
        "city": "Cape Town, Western Cape",
        "challenge": "seasonal revenue fluctuations and surplus winter inventory in summer",
        "proposal": "lightweight merino summer apparel line and export e-commerce portal",
    },
]


def pick_innovation_enterprise(rng: random.Random) -> Dict[str, str]:
    return rng.choice(SA_INNOVATION_ENTERPRISES)


# ---------------------------------------------------------------------------
# Vector 2D SVG Diagram Builders (inline_svg)
# ---------------------------------------------------------------------------

def build_force_field_analysis_svg(seed: int, proposal_name: str = "DELIVERY SERVICE") -> Dict[str, Any]:
    """Builds a publication-grade Force Field Analysis diagram comparing driving vs restraining forces."""
    rng = random.Random(seed)

    # Deterministic scores based on seed
    s1 = 3 + (seed % 3)
    s2 = 3 + ((seed + 1) % 3)
    s3 = 2 + ((seed + 2) % 4)
    total_drivers = s1 + s2 + s3

    r1 = 2 + ((seed + 3) % 4)
    r2 = 2 + ((seed + 4) % 3)
    r3 = 2 + ((seed + 5) % 3)
    total_restraining = r1 + r2 + r3

    title = f"Force Field Analysis: Proposed Initiative (Seed {seed % 1000:03d})"
    viable = total_drivers > total_restraining
    status_text = "PROJECT VIABLE (Driving Forces Exceed Restraining Forces)" if viable else "PROJECT INFEASIBLE (Restraining Forces Dominate)"
    status_color = "#059669" if viable else "#DC2626"
    status_bg = "#ECFDF5" if viable else "#FEF2F2"

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 300" width="600" height="300">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        <!-- Column Headers -->
        <rect x="25" y="38" width="220" height="26" rx="4" fill="#059669"/>
        <text x="135" y="55" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">DRIVING FORCES (FOR CHANGE)</text>

        <rect x="255" y="38" width="90" height="26" rx="4" fill="#1E293B"/>
        <text x="300" y="55" font-family="Arial, sans-serif" font-size="9.5" font-weight="bold" fill="#FFFFFF" text-anchor="middle">PROPOSAL</text>

        <rect x="355" y="38" width="220" height="26" rx="4" fill="#DC2626"/>
        <text x="465" y="55" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">RESTRAINING FORCES (AGAINST)</text>

        <!-- Center Proposal Column -->
        <rect x="255" y="72" width="90" height="150" rx="4" fill="#F1F5F9" stroke="#94A3B8" stroke-width="1.5"/>
        <text x="300" y="140" font-family="Arial, sans-serif" font-size="9" font-weight="bold" fill="#0F172A" text-anchor="middle">{proposal_name[:12]}</text>
        <text x="300" y="156" font-family="Arial, sans-serif" font-size="8" fill="#475569" text-anchor="middle">PLAN OF ACTION</text>

        <!-- Driving Forces Rows (Left) -->
        <!-- Row 1 -->
        <rect x="25" y="74" width="180" height="36" rx="4" fill="#F0FDF4" stroke="#86EFAC"/>
        <text x="35" y="96" font-family="Arial, sans-serif" font-size="9" fill="#14532D">Market sales expansion</text>
        <rect x="210" y="74" width="35" height="36" rx="4" fill="#059669"/>
        <text x="227" y="97" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s1}</text>

        <!-- Row 2 -->
        <rect x="25" y="118" width="180" height="36" rx="4" fill="#F0FDF4" stroke="#86EFAC"/>
        <text x="35" y="140" font-family="Arial, sans-serif" font-size="9" fill="#14532D">Competitive advantage</text>
        <rect x="210" y="118" width="35" height="36" rx="4" fill="#059669"/>
        <text x="227" y="141" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s2}</text>

        <!-- Row 3 -->
        <rect x="25" y="162" width="180" height="36" rx="4" fill="#F0FDF4" stroke="#86EFAC"/>
        <text x="35" y="184" font-family="Arial, sans-serif" font-size="9" fill="#14532D">Customer satisfaction</text>
        <rect x="210" y="162" width="35" height="36" rx="4" fill="#059669"/>
        <text x="227" y="185" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{s3}</text>

        <!-- Restraining Forces Rows (Right) -->
        <!-- Row 1 -->
        <rect x="355" y="74" width="35" height="36" rx="4" fill="#DC2626"/>
        <text x="372" y="97" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{r1}</text>
        <rect x="395" y="74" width="180" height="36" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
        <text x="405" y="96" font-family="Arial, sans-serif" font-size="9" fill="#7F1D1D">Capital expenditure cost</text>

        <!-- Row 2 -->
        <rect x="355" y="118" width="35" height="36" rx="4" fill="#DC2626"/>
        <text x="372" y="141" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{r2}</text>
        <rect x="395" y="118" width="180" height="36" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
        <text x="405" y="140" font-family="Arial, sans-serif" font-size="9" fill="#7F1D1D">Staff resistance to change</text>

        <!-- Row 3 -->
        <rect x="355" y="162" width="35" height="36" rx="4" fill="#DC2626"/>
        <text x="372" y="185" font-family="Arial, sans-serif" font-size="11" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{r3}</text>
        <rect x="395" y="162" width="180" height="36" rx="4" fill="#FEF2F2" stroke="#FCA5A5"/>
        <text x="405" y="184" font-family="Arial, sans-serif" font-size="9" fill="#7F1D1D">Training time &amp; disruption</text>

        <!-- Totals Row -->
        <rect x="25" y="208" width="220" height="32" rx="4" fill="#D1FAE5" stroke="#059669"/>
        <text x="135" y="229" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#065F46" text-anchor="middle">TOTAL DRIVERS = {total_drivers}</text>

        <rect x="355" y="208" width="220" height="32" rx="4" fill="#FEE2E2" stroke="#DC2626"/>
        <text x="465" y="229" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="#991B1B" text-anchor="middle">TOTAL RESTRAINTS = {total_restraining}</text>

        <!-- Conclusion Banner -->
        <rect x="25" y="248" width="550" height="36" rx="5" fill="{status_bg}" stroke="{status_color}" stroke-width="1.5"/>
        <text x="300" y="271" font-family="Arial, sans-serif" font-size="10" font-weight="bold" fill="{status_color}" text-anchor="middle">{status_text}</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 300,
        "seed_entropy": f"force_field_{seed}_{total_drivers}_{total_restraining}",
        "caption": title,
    }


def build_problem_solving_cycle_svg(seed: int, highlight_step: int = 1) -> Dict[str, Any]:
    """Builds a 7-step cyclic flowchart depicting the South African CAPS problem-solving cycle."""
    rng = random.Random(seed)
    hl = max(1, min(7, highlight_step))

    title = f"The Problem-Solving Cycle (Seed {seed % 1000:03d})"

    steps = [
        {"num": 1, "name": "1. Identify", "desc": "Problem statement & impact"},
        {"num": 2, "name": "2. Define", "desc": "Determine root causes"},
        {"num": 3, "name": "3. Formulate", "desc": "Brainstorm alternative strategies"},
        {"num": 4, "name": "4. Implement", "desc": "Execute dynamic action plan"},
        {"num": 5, "name": "5. Allocate", "desc": "Deploy capital, staff & tools"},
        {"num": 6, "name": "6. Monitor", "desc": "Observe execution & collect feedback"},
        {"num": 7, "name": "7. Evaluate", "desc": "Assess outcome & continuous review"},
    ]

    boxes_svg = []
    # Display in a clean two-row loop
    # Row 1 (Steps 1 to 4, left to right)
    for i in range(4):
        st = steps[i]
        is_hl = st["num"] == hl
        x = 25 + i * 142
        y = 52
        bg = "#DBEAFE" if is_hl else "#F8FAFC"
        border = "#2563EB" if is_hl else "#CBD5E1"
        txt_col = "#1D4ED8" if is_hl else "#0F172A"

        boxes_svg.append(f'''
        <rect x="{x}" y="{y}" width="124" height="64" rx="5" fill="{bg}" stroke="{border}" stroke-width="{"2" if is_hl else "1"}"/>
        <text x="{x + 62}" y="{y + 24}" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="{txt_col}" text-anchor="middle">{st["name"]}</text>
        <text x="{x + 62}" y="{y + 44}" font-family="Arial, sans-serif" font-size="8" fill="#475569" text-anchor="middle">{st["desc"]}</text>
        ''')
        if i < 3:
            boxes_svg.append(f'''<polygon points="{x + 128},{y + 32} {x + 138},{y + 32} {x + 138},{y + 27} {x + 144},{y + 32} {x + 138},{y + 37} {x + 138},{y + 32}" fill="#64748B"/>''')

    # Row 2 (Steps 7 to 5, right to left to show cycle)
    row2_steps = [steps[6], steps[5], steps[4]]  # 7, 6, 5
    for j in range(3):
        st = row2_steps[j]
        is_hl = st["num"] == hl
        x = 25 + j * 188
        y = 152
        bg = "#DBEAFE" if is_hl else "#F8FAFC"
        border = "#2563EB" if is_hl else "#CBD5E1"
        txt_col = "#1D4ED8" if is_hl else "#0F172A"

        boxes_svg.append(f'''
        <rect x="{x}" y="{y}" width="168" height="64" rx="5" fill="{bg}" stroke="{border}" stroke-width="{"2" if is_hl else "1"}"/>
        <text x="{x + 84}" y="{y + 24}" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="{txt_col}" text-anchor="middle">{st["name"]}</text>
        <text x="{x + 84}" y="{y + 44}" font-family="Arial, sans-serif" font-size="8.5" fill="#475569" text-anchor="middle">{st["desc"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(boxes_svg)}

        <!-- Loop Connection lines -->
        <path d="M 515 116 L 515 134 L 500 134 L 500 152" fill="none" stroke="#64748B" stroke-width="1.5"/>
        <path d="M 109 152 L 109 134 L 87 134 L 87 116" fill="none" stroke="#64748B" stroke-width="1.5"/>

        <!-- Bottom Guidance -->
        <rect x="25" y="232" width="550" height="26" rx="4" fill="#F1F5F9" stroke="#E2E8F0"/>
        <text x="300" y="249" font-family="Arial, sans-serif" font-size="9" font-style="italic" fill="#475569" text-anchor="middle">Continuous Loop: Evaluation informs new problem identification and root cause refinement</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"cycle_{seed}_{highlight_step}",
        "caption": title,
    }


def build_delphi_process_sequence_svg(seed: int, active_stage: int = 2) -> Dict[str, Any]:
    """Builds a sequence diagram illustrating the Delphi Technique expert panel process."""
    rng = random.Random(seed)
    st = max(1, min(4, active_stage))

    title = f"Delphi Technique Iterative Consensus Flow (Seed {seed % 1000:03d})"

    phases = [
        {"num": 1, "title": "1. Expert Panel Selection", "detail": "Identify & invite independent experts; maintain anonymity", "active": st == 1},
        {"num": 2, "title": "2. Questionnaire Round 1", "detail": "Distribute open questionnaires; collect initial proposals", "active": st == 2},
        {"num": 3, "title": "3. Facilitator Synthesis", "detail": "Summarize feedback report & dispatch Round 2 questions", "active": st == 3},
        {"num": 4, "title": "4. Consensus & Action", "detail": "Converge opinions into final actionable corporate strategy", "active": st == 4},
    ]

    nodes_svg = []
    for i, p in enumerate(phases):
        y = 48 + i * 52
        bg = "#EFF6FF" if p["active"] else "#F8FAFC"
        border = "#2563EB" if p["active"] else "#CBD5E1"
        num_bg = "#2563EB" if p["active"] else "#64748B"
        t_col = "#1E40AF" if p["active"] else "#0F172A"

        nodes_svg.append(f'''
        <rect x="35" y="{y}" width="530" height="42" rx="5" fill="{bg}" stroke="{border}" stroke-width="{"1.5" if p["active"] else "1"}"/>
        <rect x="45" y="{y + 6}" width="30" height="30" rx="4" fill="{num_bg}"/>
        <text x="60" y="{y + 25}" font-family="Arial, sans-serif" font-size="12" font-weight="bold" fill="#FFFFFF" text-anchor="middle">{p["num"]}</text>
        <text x="88" y="{y + 20}" font-family="Arial, sans-serif" font-size="10.5" font-weight="bold" fill="{t_col}">{p["title"]}</text>
        <text x="88" y="{y + 34}" font-family="Arial, sans-serif" font-size="8.5" fill="#475569">{p["detail"]}</text>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 600 270" width="600" height="270">
        <rect width="100%" height="100%" fill="#FFFFFF"/>
        <text x="300" y="24" font-family="Arial, sans-serif" font-size="12.5" font-weight="bold" fill="#0F172A" text-anchor="middle">{title}</text>

        {''.join(nodes_svg)}

        <!-- Bottom Principle Note -->
        <rect x="35" y="232" width="530" height="24" rx="3" fill="#F8FAFC" stroke="#E2E8F0"/>
        <text x="300" y="248" font-family="Arial, sans-serif" font-size="8.5" font-style="italic" fill="#475569" text-anchor="middle">Key Rule: Panelists do not meet face-to-face; prevents dominant personalities and groupthink bias</text>
    </svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 600,
        "height": 270,
        "seed_entropy": f"delphi_{seed}_{active_stage}",
        "caption": title,
    }


# ---------------------------------------------------------------------------
# Standard Question Factory (6-Pillar Contract)
# ---------------------------------------------------------------------------

def make_creative_question(
    subskill_id: str,
    seed: int,
    prompt: str,
    options: List[str],
    correct_index: int,
    explanation: str,
    marking_points: List[str],
    misconception_tag: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
    difficulty: str = "medium",
    bloom_level: str = "Understanding",
) -> Dict[str, Any]:
    """Constructs a fully validated 6-pillar question dictionary for Topic 11 Creative Thinking."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""

    hints = {
        "tier_1": "Identify whether the task focuses on idea generation (creative thinking), systematic steps (problem-solving cycle), or a specific technique.",
        "tier_2": "Examine the distinguishing procedural features of the technique (e.g. Delphi anonymity, Force Field drivers/restraints, SCAMPER lateral triggers).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }

    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]

    return {
        "id": f"g10_bs_creative_{subskill_id}_{seed}",
        "term": TERM,
        "grade": GRADE,
        "subject": SUBJECT,
        "topic": TOPIC,
        "subskill_id": subskill_id,
        "archetype": subskill_id,
        "caps_weight_percent": 25,
        "suggested_duration_mins": 5,
        "difficulty": difficulty,
        "bloom_level": bloom_level,
        "mode": f"elementary_{subskill_id}",
        "question_type": "mcq",
        "modality": "business_studies",
        "solution_type": "mcq",
        "prompt": prompt,
        "options": options,
        "correct_index": str(correct_index),
        "expected_answer": exp_ans,
        "explanation": explanation,
        "sample_answer": exp_ans,
        "marking_schema": schema,
        "marking_points": marking_points,
        "marks": max(2, len(marking_points)),
        "hints": hints,
        "misconception_tags": [misconception_tag],
        "diagram_spec": diagram_spec,
    }

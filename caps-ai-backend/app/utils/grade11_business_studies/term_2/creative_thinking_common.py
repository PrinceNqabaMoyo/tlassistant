"""Grade 11 Business Studies - Term 2 - Topic 8: Creative thinking & problem solving.
Common utilities, seed-varied vector SVG diagram builders, and question factory.

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH diagram engine policy
- 100% Deterministic Python execution (random.Random(seed))
- Zero LLM runtime calls
- Zero diagram description leaks in question prompts
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

TERM = 2
GRADE = 11
SUBJECT = "Business Studies"
TOPIC = "Creative thinking & problem solving"

# ---------------------------------------------------------------------------
# South African Business Scenarios Bank for Creative Thinking & Problem Solving
# ---------------------------------------------------------------------------
SA_CREATIVE_SCENARIOS = [
    {
        "company": "Lewis Designs (Pty) Ltd",
        "city": "Cape Town, Western Cape",
        "leader": "Trevor Lewis",
        "industry": "Modern Modular Ergonomic Furniture",
        "challenge": "Declining customer engagement due to conventional, repetitive wooden chair designs",
        "technique": "Force Field Analysis",
        "solution": "Transitioning to recycled ocean plastic polymers with driving force score of 18 vs 12",
    },
    {
        "company": "Mpho Carpets & Rugs",
        "city": "Johannesburg, Gauteng",
        "leader": "Mpho Radebe",
        "industry": "Commercial Tufted Carpeting",
        "challenge": "Customer complaints regarding rapid fiber wear in high-traffic hotel lobbies",
        "technique": "Delphi Technique",
        "solution": "Appointing a remote panel of textile chemical experts to anonymously formulate high-durability weaving",
    },
    {
        "company": "Kagiso Agri-Innovations CC",
        "leader": "Kagiso Molefe",
        "city": "Nelspruit, Mpumalanga",
        "industry": "Hydroponic Citrus & Subtropical Farming",
        "challenge": "Severe hail damage and drought-related irrigation water scarcity",
        "technique": "Brainstorming & Mind Mapping",
        "solution": "Non-conventional solar-powered sensor nets capturing morning mist for closed-loop drip systems",
    },
    {
        "company": "Bafokeng Digital Logistics",
        "leader": "Kgomotso Moloi",
        "city": "Rustenburg, North West",
        "industry": "Mining Spares & Explosives Freight",
        "challenge": "Frequent fleet delivery bottlenecks and driver resistance to digital route-tracking software",
        "technique": "Force Field Analysis",
        "solution": "Incentivizing driver safety bonuses and running interactive workshops to mitigate restraining forces",
    },
    {
        "company": "Ethekwini Artisanal Cosmetics",
        "leader": "Ayanda Dlamini",
        "city": "Durban, KwaZulu-Natal",
        "industry": "Organic Skincare & Sunscreens",
        "challenge": "Packaging cracking under high summer temperatures along coastal retail shelves",
        "technique": "Delphi Technique",
        "solution": "Three-round anonymous expert questionnaires identifying biodegradable sugarcane polymer tubes",
    },
]

# ---------------------------------------------------------------------------
# Seed-Varied Vector SVG Builders (VECTOR_2D_OR_GRAPH Policy)
# ---------------------------------------------------------------------------

def build_force_field_analysis_balance_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram illustrating Kurt Lewin's Force Field Analysis.
    
    Shows Driving Forces (promoting change) pushing right vs. Restraining Forces (resisting change) pushing left.
    """
    rng = random.Random(seed)
    
    # Randomize driving and restraining force scores (scale 1 to 5)
    d1 = rng.randint(3, 5)
    d2 = rng.randint(3, 5)
    d3 = rng.randint(3, 4)
    total_d = d1 + d2 + d3
    
    r1 = rng.randint(2, 4)
    r2 = rng.randint(1, 3)
    r3 = rng.randint(2, 4)
    total_r = r1 + r2 + r3
    
    hl_driving = (highlight == "driving")
    hl_restraining = (highlight == "restraining")
    
    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 290" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="290" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Problem-Solving: Force Field Analysis Model</text>
    
    <!-- Central Divider: Proposed Change -->
    <line x1="320" y1="52" x2="320" y2="240" stroke="#0f172a" stroke-width="4"/>
    <rect x="260" y="55" width="120" height="26" rx="4" fill="#0f172a"/>
    <text x="320" y="72" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#38bdf8">CHANGE PROPOSAL</text>
    
    <!-- Left Side: Driving Forces (Green) -->
    <g transform="translate(30, 85)">
        <rect width="260" height="150" rx="8" fill="{"#f0fdf4" if hl_driving else "#ffffff"}" stroke="#16a34a" stroke-width="{"3" if hl_driving else "1.5"}"/>
        <rect x="0" y="0" width="260" height="28" rx="8" fill="#16a34a"/>
        <text x="130" y="19" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#ffffff">DRIVING FORCES (For Change)</text>
        
        <text x="12" y="50" font-size="8.5" fill="#14532d">• Customer demand for eco-products</text>
        <rect x="210" y="38" width="38" height="18" rx="4" fill="#dcfce7" stroke="#16a34a"/>
        <text x="229" y="51" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803d">+{d1}</text>
        
        <text x="12" y="80" font-size="8.5" fill="#14532d">• Long-term operating cost savings</text>
        <rect x="210" y="68" width="38" height="18" rx="4" fill="#dcfce7" stroke="#16a34a"/>
        <text x="229" y="81" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803d">+{d2}</text>
        
        <text x="12" y="110" font-size="8.5" fill="#14532d">• Staff motivation for innovation</text>
        <rect x="210" y="98" width="38" height="18" rx="4" fill="#dcfce7" stroke="#16a34a"/>
        <text x="229" y="111" text-anchor="middle" font-size="9" font-weight="bold" fill="#15803d">+{d3}</text>
        
        <line x1="10" y1="125" x2="250" y2="125" stroke="#bbf7d0"/>
        <text x="12" y="142" font-size="9" font-weight="bold" fill="#166534">Total Driving Score: {total_d} / 15</text>
    </g>
    
    <!-- Right Side: Restraining Forces (Red) -->
    <g transform="translate(350, 85)">
        <rect width="260" height="150" rx="8" fill="{"#fef2f2" if hl_restraining else "#ffffff"}" stroke="#dc2626" stroke-width="{"3" if hl_restraining else "1.5"}"/>
        <rect x="0" y="0" width="260" height="28" rx="8" fill="#dc2626"/>
        <text x="130" y="19" text-anchor="middle" font-size="10.5" font-weight="bold" fill="#ffffff">RESTRAINING FORCES (Resisting Change)</text>
        
        <text x="12" y="50" font-size="8.5" fill="#7f1d1d">• Fear of unknown / staff resistance</text>
        <rect x="210" y="38" width="38" height="18" rx="4" fill="#fee2e2" stroke="#dc2626"/>
        <text x="229" y="51" text-anchor="middle" font-size="9" font-weight="bold" fill="#b91c1c">-{r1}</text>
        
        <text x="12" y="80" font-size="8.5" fill="#7f1d1d">• Upfront new technology costs</text>
        <rect x="210" y="68" width="38" height="18" rx="4" fill="#fee2e2" stroke="#dc2626"/>
        <text x="229" y="81" text-anchor="middle" font-size="9" font-weight="bold" fill="#b91c1c">-{r2}</text>
        
        <text x="12" y="110" font-size="8.5" fill="#7f1d1d">• Training downtime &amp; schedule delay</text>
        <rect x="210" y="98" width="38" height="18" rx="4" fill="#fee2e2" stroke="#dc2626"/>
        <text x="229" y="111" text-anchor="middle" font-size="9" font-weight="bold" fill="#b91c1c">-{r3}</text>
        
        <line x1="10" y1="125" x2="250" y2="125" stroke="#fecaca"/>
        <text x="12" y="142" font-size="9" font-weight="bold" fill="#991b1b">Total Restraining Score: {total_r} / 15</text>
    </g>
    
    <!-- Footer Result Banner -->
    <rect x="180" y="250" width="280" height="28" rx="6" fill="#1e293b"/>
    <text x="320" y="268" text-anchor="middle" font-size="9.5" font-weight="bold" fill="#f8fafc">Net Force Balance: {"VIABLE (+ Change Promoted)" if total_d > total_r else "RESISTANCE DOMINANT"}</text>
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 290,
        "seed_entropy": f"ffa_balance_{seed}_{highlight}_{total_d}_{total_r}",
        "caption": "Kurt Lewin Force Field Analysis: Scoring Driving and Restraining Forces",
    }


def build_delphi_technique_consensus_funnel_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG diagram illustrating the multi-round iterative Delphi consensus process."""
    rng = random.Random(seed)
    
    stages = [
        {"round": "ROUND 1", "task": "Invite Remote Experts & Distribute 1st Questionnaire", "x": 30, "col": "#0284c7"},
        {"round": "ROUND 2", "task": "Summarise Feedback & Send 2nd Questionnaire", "x": 230, "col": "#d97706"},
        {"round": "ROUND 3", "task": "Reiterate Inputs, Formulate 3rd Report & Reach Consensus", "x": 430, "col": "#16a34a"},
    ]
    
    if highlight is None:
        highlight = rng.choice(["ROUND 1", "ROUND 2", "ROUND 3"])
        
    cards_svg = []
    for s in stages:
        is_hl = (s["round"] == highlight)
        fill = "#ffffff" if not is_hl else "#f8fafc"
        border_w = "3" if is_hl else "1.5"
        
        cards_svg.append(f'''
        <g transform="translate({s["x"]}, 65)">
            <rect width="180" height="195" rx="8" fill="{fill}" stroke="{s["col"]}" stroke-width="{border_w}"/>
            <rect x="0" y="0" width="180" height="32" rx="8" fill="{s["col"]}"/>
            <text x="90" y="21" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">{s["round"]}</text>
            
            <text x="12" y="55" font-size="8.5" font-weight="bold" fill="#0f172a">Action Step:</text>
            <text x="12" y="72" font-size="8" fill="#334155">{s["task"][:40]}</text>
            <text x="12" y="86" font-size="8" fill="#334155">{s["task"][40:]}</text>
            
            <line x1="10" y1="105" x2="170" y2="105" stroke="#e2e8f0"/>
            
            <text x="12" y="125" font-size="8.5" font-weight="bold" fill="#0f172a">Key Characteristic:</text>
            <text x="12" y="142" font-size="8" fill="{s["col"]}">{"Panel never meets face-to-face" if s["round"] == "ROUND 1" else ("Feedback studied individually" if s["round"] == "ROUND 2" else "Final consensus achieved")}</text>
            
            <line x1="10" y1="158" x2="170" y2="158" stroke="#e2e8f0"/>
            
            <text x="12" y="178" font-size="8" font-weight="bold" fill="#0f172a">Benefit:</text>
            <text x="12" y="191" font-size="7.5" fill="#64748b">{"No dominance by loud personalities" if s["round"] == "ROUND 1" else "Refined solutions without conflict" if s["round"] == "ROUND 2" else "Objective collective decision"}</text>
        </g>
        ''')

    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#1e293b" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Delphi Technique: Multi-Round Anonymous Expert Consensus</text>
    {"".join(cards_svg)}
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"delphi_funnel_{seed}_{highlight}",
        "caption": "Three-Stage Iterative Feedback Sequence of the Delphi Technique",
    }


def build_routine_vs_creative_thinking_brain_matrix_svg(seed: int, highlight: Optional[str] = None) -> Dict[str, Any]:
    """Builds a seed-varied vector SVG comparing Routine Thinking (Left Brain) vs. Creative Thinking (Right Brain)."""
    rng = random.Random(seed)
    
    if highlight is None:
        highlight = rng.choice(["routine", "creative"])
        
    hl_routine = (highlight == "routine")
    hl_creative = (highlight == "creative")
    
    raw_svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 640 280" width="100%" height="100%"><rect width="100%" height="100%" fill="{('#FFFFFF', '#F8FAFC', '#F9FAFB', '#F1F5F9')[seed % 4]}" opacity="0.98"/>
    <rect width="640" height="280" fill="#ffffff" rx="12" stroke="#e2e8f0" stroke-width="2"/>
    <rect x="20" y="10" width="600" height="32" fill="#0f172a" rx="6"/>
    <text x="320" y="31" text-anchor="middle" font-size="13" font-weight="bold" fill="#f8fafc">Cognitive Modalities: Routine Thinking vs. Creative Thinking</text>
    
    <!-- Left Column: Routine Thinking (Left Brain) -->
    <g transform="translate(30, 60)">
        <rect width="270" height="200" rx="8" fill="{"#f1f5f9" if hl_routine else "#ffffff"}" stroke="#0284c7" stroke-width="{"3" if hl_routine else "1.5"}"/>
        <rect x="0" y="0" width="270" height="34" rx="8" fill="#0284c7"/>
        <text x="135" y="22" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">ROUTINE THINKING (Left Brain)</text>
        
        <text x="12" y="55" font-size="8.5" font-weight="bold" fill="#0f172a">• Focus on logical, methodical steps</text>
        <text x="12" y="75" font-size="8.5" fill="#334155">• Consistent, standard thinking applied</text>
        <text x="12" y="95" font-size="8.5" fill="#334155">• Past decisions used to solve current problems</text>
        <text x="12" y="115" font-size="8.5" fill="#334155">• Doing things the same way produces same results</text>
        <text x="12" y="135" font-size="8.5" fill="#b91c1c">• Zero new ideas or thought patterns generated</text>
        
        <line x1="10" y1="150" x2="260" y2="150" stroke="#cbd5e1"/>
        <text x="12" y="170" font-size="8" font-weight="bold" fill="#0284c7">Result: Conventional Solutions</text>
        <text x="12" y="185" font-size="7.5" font-style="italic" fill="#64748b">Expected, traditional, and normal responses</text>
    </g>
    
    <!-- Right Column: Creative Thinking (Right Brain) -->
    <g transform="translate(340, 60)">
        <rect width="270" height="200" rx="8" fill="{"#fdf4ff" if hl_creative else "#ffffff"}" stroke="#9333ea" stroke-width="{"3" if hl_creative else "1.5"}"/>
        <rect x="0" y="0" width="270" height="34" rx="8" fill="#9333ea"/>
        <text x="135" y="22" text-anchor="middle" font-size="11" font-weight="bold" fill="#ffffff">CREATIVE THINKING (Right Brain)</text>
        
        <text x="12" y="55" font-size="8.5" font-weight="bold" fill="#0f172a">• Uses imagination, insight, art &amp; music awareness</text>
        <text x="12" y="75" font-size="8.5" fill="#334155">• Generates new, unusual, and original ideas</text>
        <text x="12" y="95" font-size="8.5" fill="#334155">• Explores innovative ways to obtain better results</text>
        <text x="12" y="115" font-size="8.5" fill="#334155">• Encourages lateral thinking and mind mapping</text>
        <text x="12" y="135" font-size="8.5" fill="#15803d">• Creates competitive advantage and solves complexity</text>
        
        <line x1="10" y1="150" x2="260" y2="150" stroke="#f0abfc"/>
        <text x="12" y="170" font-size="8" font-weight="bold" fill="#9333ea">Result: Non-Conventional Solutions</text>
        <text x="12" y="185" font-size="7.5" font-style="italic" fill="#64748b">Creative, unique, and breakthrough outcomes</text>
    </g>
</svg>'''

    return {
        "kind": "inline_svg",
        "svg": raw_svg,
        "width": 640,
        "height": 280,
        "seed_entropy": f"brain_matrix_{seed}_{highlight}",
        "caption": "Comparison Matrix: Routine (Left Brain) versus Creative (Right Brain) Thinking",
    }


# ---------------------------------------------------------------------------
# Standard 6-Pillar Question Factory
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
    """Constructs a fully-formed 6-pillar question for Topic 8: Creative Thinking & Problem Solving."""
    exp_ans = options[correct_index] if 0 <= correct_index < len(options) else ""
    
    hints = {
        "tier_1": "Identify whether the problem involves routine vs creative thinking, conventional vs non-conventional solutions, Delphi Technique, or Force Field Analysis.",
        "tier_2": "Recall specific procedural steps under CAPS (e.g. Delphi anonymous multi-round questionnaires or Force Field 1-to-5 scoring of driving vs restraining forces).",
        "tier_3": "Apply South African business principles, legislation, and functional roles to eliminate distractors that swap concepts.",
    }
    
    schema = [
        {"point": p, "marks": 1}
        for p in marking_points
    ]
    
    return {
        "id": f"g11_bs_creative_{subskill_id}_{seed}",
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

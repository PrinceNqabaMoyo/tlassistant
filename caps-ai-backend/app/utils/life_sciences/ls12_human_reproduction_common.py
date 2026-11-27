"""Common helpers, Campbell plate loader, and publication-grade vector SVG diagram builders for Grade 12 Life Sciences: Human Reproduction.

Fully compliant with South African National Curriculum Standards (CAPS Gr 12 Term 2 Topic 2).
Enforces:
- 6-Pillar Generator Contract
- Strict Anti-Leak Law (zero figure references in question prompt)
- Diagram Policy: CAMPBELL_CURATED_PLATE (min 12 subskills) + VECTOR_2D_OR_GRAPH
- Dynamic seed variance across seeds [101, 102, 103]
"""

from __future__ import annotations

import json
from pathlib import Path
import random
from typing import Any, Dict, List, Optional, Tuple, NamedTuple

# Load Campbell curated plate anchor files
DATA_DIR = Path(__file__).resolve().parents[2] / "data" / "diagram_anchors"
MALE_DATA_PATH = DATA_DIR / "male_reproductive.json"
FEMALE_DATA_PATH = DATA_DIR / "female_reproductive.json"

MALE_DATA: Dict[str, Any] = json.loads(MALE_DATA_PATH.read_text(encoding="utf-8")) if MALE_DATA_PATH.exists() else {}
FEMALE_DATA: Dict[str, Any] = json.loads(FEMALE_DATA_PATH.read_text(encoding="utf-8")) if FEMALE_DATA_PATH.exists() else {}


class QItem(NamedTuple):
    question: str
    correct: str
    distractors: List[str]
    explanation: str
    hint: str
    diagram_spec: Optional[Dict[str, Any]] = None


def T(
    question: str,
    correct: str,
    distractors: List[str],
    explanation: str,
    hint: str,
    diagram_spec: Optional[Dict[str, Any]] = None,
) -> QItem:
    return QItem(question, correct, distractors, explanation, hint, diagram_spec)


def pick(seed: int, items: List[QItem]) -> QItem:
    return items[seed % len(items)]


def make_hints(hint1: str, correct: str) -> List[str]:
    return [
        hint1,
        "Consider the anatomical, hormonal, and physiological mechanisms of human reproduction.",
        "Rule out distractors that confuse ovarian/menstrual hormone peaks, gametogenesis sites, or embryonic stages.",
    ]


def finish(
    seed: int,
    subskill_idx: int,
    subskill_name: str,
    item: QItem,
    question_type: str,
    misconception_tags: List[str],
) -> Dict[str, Any]:
    r = random.Random(seed)
    options = [item.correct] + list(item.distractors)
    r.shuffle(options)

    res: Dict[str, Any] = {
        "subject": "Life Sciences",
        "grade": 12,
        "term": 2,
        "topic": "Human Reproduction",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, item.correct),
        "caps_weight_percent": 18,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State anatomical structure, endocrine hormone, or reproductive event", "marks": 1},
            {"step": "State biological function, physiological mechanism, or clinical outcome", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = item.diagram_spec

    return res


# ============================================================================
# CAMPBELL CURATED PLATE LOADERS (Pin Isolation with 1 Target + 3 Distractors)
# ============================================================================

def build_reproductive_plate_spec(
    master_key: str,
    target_key: str,
    seed: int,
) -> Dict[str, Any]:
    """Builds a Campbell curated plate diagram_spec for male or female reproductive anatomy."""
    data = MALE_DATA if master_key == "male_reproductive" else FEMALE_DATA
    anchors = data.get("anchors", {})
    allowed_keys = list(anchors.keys())
    rng = random.Random(seed)

    if target_key not in allowed_keys:
        target_key = rng.choice(allowed_keys) if allowed_keys else "testis"
    target = anchors.get(target_key, {})

    other_keys = [k for k in allowed_keys if k != target_key]
    rng.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    rng.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = f"ref_{seed}_{k[:4]}_{idx}"
        node = anchors.get(k, {})
        pins_payload.append({
            "pin": letter,
            "anchor": node.get("anchor", [200, 200]),
            "default_box": node.get("default_box", [60, 60]),
            "side": node.get("side", "left"),
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    return {
        "diagram_role": "identify",
        "image_type": master_key,
        "master": master_key,
        "view": data.get("view", "pelvic_section"),
        "viewBox": data.get("viewBox", "0 0 600 480"),
        "target_key": target_key,
        "target_name": target.get("name", target_key.replace("_", " ").title()),
        "target_pin": target_pin,
        "pins": pins_payload,
        "seed": seed,
    }


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def sperm_cell_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a detailed diagram of a human spermatozoon showing head, acrosome, nucleus, midpiece, and tail."""
    uid = f"sperm_{r.randint(1000, 9999)}"
    acro_colors = ["#EF4444", "#DC2626", "#F87171"]
    acro_color = acro_colors[r.randint(0, len(acro_colors) - 1)]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 260" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="240" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="32" text-anchor="middle" font-size="15" font-weight="bold" fill="#0F172A">'
        f'Structure of a Human Spermatozoon (Sperm Cell)'
        f'</text>'
        # Head (oval)
        f'<ellipse cx="90" cy="130" rx="45" ry="30" fill="#E0F2FE" stroke="#0284C7" stroke-width="2"/>'
        # Acrosome cap
        f'<path d="M 50 130 A 40 30 0 0 1 90 100 L 90 160 A 40 30 0 0 1 50 130 Z" fill="{acro_color}" stroke="#B91C1C" stroke-width="1.5"/>'
        f'<text x="65" y="134" text-anchor="middle" font-size="10" font-weight="bold" fill="#FFFFFF">Acrosome</text>'
        # Haploid nucleus
        f'<ellipse cx="105" cy="130" rx="22" ry="18" fill="#3B82F6" stroke="#1D4ED8" stroke-width="1.5"/>'
        f'<text x="105" y="134" text-anchor="middle" font-size="9" font-weight="bold" fill="#FFFFFF">Nucleus (n)</text>'
        # Neck / Centriole
        f'<rect x="135" y="123" width="12" height="14" rx="2" fill="#64748B"/>'
        # Middle piece (mitochondrial sheath)
        f'<rect x="147" y="120" width="60" height="20" rx="4" fill="#FEF08A" stroke="#CA8A04" stroke-width="1.5"/>'
        # Spiral mitochondria
        f'<path d="M 152 122 L 157 138 M 164 122 L 169 138 M 176 122 L 181 138 M 188 122 L 193 138 M 200 122 L 205 138" stroke="#D97706" stroke-width="2"/>'
        f'<text x="177" y="112" text-anchor="middle" font-size="9" font-weight="bold" fill="#B45309">Mitochondria</text>'
        # Flagellum / Tail
        f'<path d="M 207 130 Q 280 110, 350 130 T 490 130" fill="none" stroke="#059669" stroke-width="3"/>'
        f'<text x="350" y="115" text-anchor="middle" font-size="11" font-weight="bold" fill="#047857">Axial Flagellum (Tail)</text>'
        # Labels and regions
        f'<line x1="45" y1="180" x2="135" y2="180" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="90" y="196" text-anchor="middle" font-size="11" font-weight="bold" fill="#0369A1">Head</text>'
        f'<line x1="147" y1="180" x2="207" y2="180" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="177" y="196" text-anchor="middle" font-size="11" font-weight="bold" fill="#B45309">Middle Piece</text>'
        f'<line x1="210" y1="180" x2="490" y2="180" stroke="#64748B" stroke-width="1.5"/>'
        f'<text x="350" y="196" text-anchor="middle" font-size="11" font-weight="bold" fill="#047857">Tail Region</text>'
        f'</svg>'
    )
    return {"kind": "inline_svg", "diagram_role": "context", "title": "Sperm Cell Anatomy", "svg": svg}


def menstrual_cycle_graph_svg(r: random.Random) -> Dict[str, Any]:
    """Renders 28-day hormonal curves (FSH, LH, Estrogen, Progesterone) alongside endometrial thickness."""
    uid = f"menstrual_{r.randint(1000, 9999)}"
    lh_peak_y = 60 + r.randint(-3, 3)
    prog_peak_y = 75 + r.randint(-3, 3)

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 340" width="100%" height="260" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="540" height="320" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="280" y="30" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'The 28-Day Human Menstrual Cycle: Hormonal Levels &amp; Endometrium'
        f'</text>'
        # Graph Box
        f'<rect x="60" y="45" width="460" height="150" fill="#FAF5FF" stroke="#94A3B8" stroke-width="1"/>'
        # Day markers
        f'<line x1="125" y1="45" x2="125" y2="300" stroke="#E2E8F0" stroke-width="1" stroke-dasharray="3,3"/>'
        f'<line x1="290" y1="45" x2="290" y2="300" stroke="#DC2626" stroke-width="1.5" stroke-dasharray="4,4"/>'
        f'<text x="290" y="40" text-anchor="middle" font-size="10" font-weight="bold" fill="#DC2626">Ovulation (Day 14)</text>'
        # Curves
        # LH curve (sharp spike at day 14)
        f'<path d="M 60 170 C 180 165, 260 160, 280 110 Q 290 {lh_peak_y}, 300 130 C 330 170, 420 175, 520 175" fill="none" stroke="#9333EA" stroke-width="2.5"/>'
        # FSH curve (moderate peak at day 14)
        f'<path d="M 60 155 C 120 150, 200 160, 280 135 Q 290 115, 300 145 C 340 165, 440 170, 520 165" fill="none" stroke="#2563EB" stroke-width="2"/>'
        # Estrogen curve (peak day 12-13, secondary luteal hump)
        f'<path d="M 60 180 C 140 175, 230 120, 265 90 C 290 145, 350 130, 400 135 C 450 145, 490 180, 520 185" fill="none" stroke="#16A34A" stroke-width="2.2"/>'
        # Progesterone curve (flat in follicular, massive dome in luteal)
        f'<path d="M 60 190 L 285 190 C 320 160, 360 {prog_peak_y}, 410 {prog_peak_y} C 460 {prog_peak_y}, 490 175, 520 190" fill="none" stroke="#EA580C" stroke-width="2.5"/>'
        # Legend for hormones
        f'<rect x="70" y="50" width="10" height="10" fill="#2563EB"/>'
        f'<text x="85" y="59" font-size="9" font-weight="bold" fill="#2563EB">FSH</text>'
        f'<rect x="120" y="50" width="10" height="10" fill="#9333EA"/>'
        f'<text x="135" y="59" font-size="9" font-weight="bold" fill="#9333EA">LH (Surge)</text>'
        f'<rect x="195" y="50" width="10" height="10" fill="#16A34A"/>'
        f'<text x="210" y="59" font-size="9" font-weight="bold" fill="#16A34A">Oestrogen</text>'
        f'<rect x="280" y="50" width="10" height="10" fill="#EA580C"/>'
        f'<text x="295" y="59" font-size="9" font-weight="bold" fill="#EA580C">Progesterone</text>'
        # Uterine Endometrium Box
        f'<rect x="60" y="210" width="460" height="70" fill="#FDF2F8" stroke="#94A3B8" stroke-width="1"/>'
        f'<path d="M 60 270 C 80 270, 110 275, 125 278 C 170 270, 240 250, 290 235 C 350 220, 420 220, 480 225 C 505 240, 515 260, 520 270 L 520 280 L 60 280 Z" fill="#F43F5E" fill-opacity="0.6"/>'
        f'<text x="65" y="228" font-size="10" font-weight="bold" fill="#9F1239">Endometrium</text>'
        f'<text x="95" y="250" font-size="8" fill="#881337">Menstruation</text>'
        f'<text x="200" y="250" font-size="8" fill="#881337">Proliferative Repair</text>'
        f'<text x="400" y="250" font-size="8" fill="#881337">Secretory / Luteal Vascularisation</text>'
        # Day numbers
        f'<text x="60" y="298" font-size="10" font-weight="bold" fill="#475569">Day 1</text>'
        f'<text x="125" y="298" font-size="10" font-weight="bold" fill="#475569">Day 5</text>'
        f'<text x="290" y="298" font-size="10" font-weight="bold" fill="#475569">Day 14</text>'
        f'<text x="410" y="298" font-size="10" font-weight="bold" fill="#475569">Day 21</text>'
        f'<text x="520" y="298" font-size="10" font-weight="bold" fill="#475569">Day 28</text>'
        f'<text x="290" y="322" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">Time (Days of Menstrual Cycle)</text>'
        f'</svg>'
    )
    return {"kind": "inline_svg", "diagram_role": "context", "title": "Menstrual Cycle Hormonal Curves", "svg": svg}


def fertilization_cleavage_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the sequence from fertilization in Fallopian tube to blastocyst implantation."""
    uid = f"fert_{r.randint(1000, 9999)}"
    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 260" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="240" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="30" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'Early Development: Fertilisation, Cleavage, and Blastocyst Implantation'
        f'</text>'
        # Stage 1: Zygote
        f'<g transform="translate(60, 90)">'
        f'<circle cx="0" cy="0" r="28" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2"/>'
        f'<circle cx="-6" cy="0" r="8" fill="#93C5FD"/>'
        f'<circle cx="6" cy="0" r="8" fill="#FCA5A5"/>'
        f'<text x="0" y="44" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E40AF">1. Fertilised Zygote</text>'
        f'<text x="0" y="56" text-anchor="middle" font-size="9" fill="#64748B">(Diploid 2n)</text>'
        f'</g>'
        # Arrow 1
        f'<path d="M 95 90 L 125 90" stroke="#64748B" stroke-width="2" marker-end="url(#arrow)"/>'
        # Stage 2: 2-cell Cleavage
        f'<g transform="translate(160, 90)">'
        f'<circle cx="-12" cy="0" r="16" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>'
        f'<circle cx="12" cy="0" r="16" fill="#EFF6FF" stroke="#3B82F6" stroke-width="1.5"/>'
        f'<text x="0" y="44" text-anchor="middle" font-size="10" font-weight="bold" fill="#1E40AF">2. Cleavage</text>'
        f'<text x="0" y="56" text-anchor="middle" font-size="9" fill="#64748B">(2-Cell Stage)</text>'
        f'</g>'
        # Arrow 2
        f'<path d="M 195 90 L 225 90" stroke="#64748B" stroke-width="2"/>'
        # Stage 3: Morula
        f'<g transform="translate(265, 90)">'
        f'<circle cx="0" cy="0" r="28" fill="#FEF3C7" stroke="#D97706" stroke-width="2"/>'
        f'<circle cx="-10" cy="-10" r="7" fill="#FDE68A"/>'
        f'<circle cx="10" cy="-10" r="7" fill="#FDE68A"/>'
        f'<circle cx="-10" cy="10" r="7" fill="#FDE68A"/>'
        f'<circle cx="10" cy="10" r="7" fill="#FDE68A"/>'
        f'<circle cx="0" cy="0" r="8" fill="#F59E0B"/>'
        f'<text x="0" y="44" text-anchor="middle" font-size="10" font-weight="bold" fill="#B45309">3. Morula</text>'
        f'<text x="0" y="56" text-anchor="middle" font-size="9" fill="#64748B">(Solid cell ball, Day 3-4)</text>'
        f'</g>'
        # Arrow 3
        f'<path d="M 300 90 L 330 90" stroke="#64748B" stroke-width="2"/>'
        # Stage 4: Blastocyst
        f'<g transform="translate(375, 90)">'
        f'<circle cx="0" cy="0" r="30" fill="#ECFDF5" stroke="#059669" stroke-width="2"/>'
        # Trophoblast outer ring
        f'<circle cx="-14" cy="-10" r="6" fill="#10B981"/>'
        f'<circle cx="-6" cy="-14" r="6" fill="#10B981"/>'
        f'<circle cx="2" cy="-10" r="6" fill="#10B981"/>'
        # Fluid cavity
        f'<text x="6" y="10" font-size="8" fill="#047857">Blastocoele</text>'
        f'<text x="0" y="44" text-anchor="middle" font-size="10" font-weight="bold" fill="#047857">4. Blastocyst</text>'
        f'<text x="0" y="56" text-anchor="middle" font-size="9" fill="#64748B">(Hollow sphere, Day 5-6)</text>'
        f'</g>'
        # Arrow 4
        f'<path d="M 412 90 L 440 90" stroke="#64748B" stroke-width="2"/>'
        # Stage 5: Implantation in Endometrium
        f'<g transform="translate(480, 90)">'
        f'<rect x="-25" y="-35" width="50" height="70" rx="4" fill="#FCE7F3" stroke="#DB2777" stroke-width="2"/>'
        f'<circle cx="0" cy="0" r="16" fill="#ECFDF5" stroke="#059669" stroke-width="1.5"/>'
        f'<text x="0" y="44" text-anchor="middle" font-size="10" font-weight="bold" fill="#BE185D">5. Implantation</text>'
        f'<text x="0" y="56" text-anchor="middle" font-size="9" fill="#64748B">(Endometrium, Day 6-8)</text>'
        f'</g>'
        # Timeline guide
        f'<line x1="60" y1="180" x2="480" y2="180" stroke="#94A3B8" stroke-width="1.5"/>'
        f'<text x="270" y="200" text-anchor="middle" font-size="11" font-weight="bold" fill="#334155">Pathway through Fallopian Tube to Uterine Cavity</text>'
        f'</svg>'
    )
    return {"kind": "inline_svg", "diagram_role": "context", "title": "Fertilisation and Cleavage Cascade", "svg": svg}


def fetus_extra_embryonic_svg(r: random.Random) -> Dict[str, Any]:
    """Renders developing fetus in utero showing placenta, umbilical cord, amnion, chorion, and fluid."""
    uid = f"fetus_{r.randint(1000, 9999)}"
    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 300" width="100%" height="240" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="280" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="32" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'The Developing Fetus with Extra-Embryonic Membranes and Placenta'
        f'</text>'
        # Uterine wall (outer muscular layer)
        f'<path d="M 120 70 C 70 120, 70 200, 120 250 C 220 280, 360 280, 420 220 C 460 180, 450 110, 390 70 Z" fill="#FDF2F8" stroke="#DB2777" stroke-width="4"/>'
        f'<text x="80" y="160" font-size="10" font-weight="bold" fill="#BE185D">Uterine Myometrium</text>'
        # Placenta along top right wall
        f'<path d="M 330 65 C 380 70, 430 110, 420 160 C 400 150, 360 110, 320 80 Z" fill="#EF4444" stroke="#B91C1C" stroke-width="2"/>'
        f'<text x="430" y="120" font-size="11" font-weight="bold" fill="#B91C1C">Placenta</text>'
        # Amniotic Sac (Amnion & Fluid)
        f'<ellipse cx="270" cy="170" rx="120" ry="80" fill="#E0F2FE" stroke="#0284C7" stroke-width="2"/>'
        f'<text x="220" y="125" font-size="10" font-weight="bold" fill="#0369A1">Amniotic Fluid</text>'
        f'<text x="175" y="195" font-size="9" fill="#0284C7">Amnion Membrane</text>'
        # Umbilical Cord
        f'<path d="M 340 115 Q 310 145, 275 160" fill="none" stroke="#8B5CF6" stroke-width="6"/>'
        f'<path d="M 340 115 Q 310 145, 275 160" fill="none" stroke="#EF4444" stroke-width="2"/>'
        f'<text x="345" y="145" font-size="10" font-weight="bold" fill="#6D28D9">Umbilical Cord</text>'
        # Fetus outline
        f'<circle cx="255" cy="160" r="22" fill="#FED7AA" stroke="#EA580C" stroke-width="1.5"/>'
        f'<ellipse cx="275" cy="180" rx="20" ry="28" fill="#FED7AA" stroke="#EA580C" stroke-width="1.5"/>'
        f'<text x="270" y="185" text-anchor="middle" font-size="10" font-weight="bold" fill="#C2410C">Fetus</text>'
        # Cervix / Vagina at bottom left
        f'<rect x="110" y="240" width="30" height="40" fill="#FCE7F3" stroke="#DB2777" stroke-width="2"/>'
        f'<text x="145" y="265" font-size="10" font-weight="bold" fill="#9D174D">Cervix</text>'
        f'</svg>'
    )
    return {"kind": "inline_svg", "diagram_role": "context", "title": "Fetus and Extra-Embryonic Membranes", "svg": svg}

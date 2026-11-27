"""Common types, helpers, and vector SVG builders for Grade 12 Life Sciences: Plant responses to the environment.

Covers:
- Plant hormones: Auxins (IAA), Gibberellins, Abscisic acid (ABA)
- Apical dominance and pruning
- Phototropism and geotropism mechanisms and classical experiments (Darwin, Boysen-Jensen, Went, Clinostat)
- Commercial applications: Synthetic auxins (2,4-D), rooting powder, parthenocarpy, fruit thinning
- Stomatal closure by ABA (ion efflux and turgor loss)
- Seed dormancy and germination (gibberellin alpha-amylase activation)
- Plant defence mechanisms: chemical (tannins, alkaloids, terpenes) and mechanical (thorns, spines, prickles, trichomes, raphides)
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, NamedTuple, Optional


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
        "Consider the biochemical action of plant hormones, tropism mechanisms, and physiological adaptations.",
        "Eliminate choices that reverse auxin distribution, confuse phototropism with geotropism, or misattribute hormone roles.",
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
        "topic": "Plant responses to the environment",
        "subskill": subskill_name,
        "subskill_index": subskill_idx,
        "question_text": item.question,
        "question_type": question_type,
        "options": options,
        "correct_answer": item.correct,
        "explanation": item.explanation,
        "hints": make_hints(item.hint, item.correct),
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "misconception_tags": misconception_tags,
        "marking_schema": [
            {"step": "State hormone, physiological process, or experimental component", "marks": 1},
            {"step": "Explain physiological mechanism, cellular elongation, or adaptation", "marks": 1},
        ],
    }

    if item.diagram_spec:
        res["diagram_spec"] = item.diagram_spec

    return res


# ============================================================================
# VECTOR 2D / GRAPH SVG BUILDERS (Dynamic Seed Variance via Jitter & IDs)
# ============================================================================

def phototropism_bending_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a seedling shoot exhibiting phototropic curvature toward unilateral light."""
    uid = f"phototrop_{r.randint(1000, 9999)}"
    light_dir = r.choice(["right", "left"])
    light_x = 460 if light_dir == "right" else 60
    beam_x1 = 430 if light_dir == "right" else 90
    beam_x2 = 300 if light_dir == "right" else 220
    bend_path = (
        "M 260 210 Q 260 140 330 90 Q 360 70 380 55"
        if light_dir == "right"
        else "M 260 210 Q 260 140 190 90 Q 160 70 140 55"
    )
    shaded_label_x = 210 if light_dir == "right" else 310
    illuminated_label_x = 350 if light_dir == "right" else 170

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="500" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="260" y="30" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'Phototropism: Unilateral Light &amp; Auxin Differential Elongation</text>'
        f'<rect x="200" y="210" width="120" height="20" rx="3" fill="#78350F"/>'
        f'<path d="{bend_path}" fill="none" stroke="#16A34A" stroke-width="16" stroke-linecap="round"/>'
        f'<circle cx="{light_x}" cy="80" r="24" fill="#FDE047" stroke="#EAB308" stroke-width="3"/>'
        f'<text x="{light_x}" y="85" text-anchor="middle" font-size="11" font-weight="bold" fill="#854D0E">Light</text>'
        f'<line x1="{beam_x1}" y1="80" x2="{beam_x2}" y2="100" stroke="#FACC15" stroke-width="2" stroke-dasharray="4,3"/>'
        f'<text x="{shaded_label_x}" y="150" font-size="11" fill="#1E293B" font-weight="bold">Shaded side (High auxin -> Faster elongation)</text>'
        f'<text x="{illuminated_label_x}" y="115" font-size="10" fill="#475569">Lit side (Lower auxin)</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
        "light_direction": light_dir,
    }


def geotropism_radicle_plumule_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a horizontally oriented germinating seed showing positive root and negative shoot geotropism."""
    uid = f"geotrop_{r.randint(1000, 9999)}"
    jitter_y = r.randint(-5, 5)

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="500" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="260" y="30" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'Geotropism / Gravitropism in a Horizontally Positioned Seedling</text>'
        f'<ellipse cx="260" cy="{130 + jitter_y}" rx="26" ry="18" fill="#92400E" stroke="#78350F" stroke-width="2"/>'
        f'<text x="260" y="{134 + jitter_y}" text-anchor="middle" font-size="10" fill="#FFFFFF" font-weight="bold">Seed</text>'
        f'<path d="M 285 {130 + jitter_y} Q 350 {130 + jitter_y} 390 {190 + jitter_y}" fill="none" stroke="#CA8A04" stroke-width="8" stroke-linecap="round"/>'
        f'<text x="400" y="{205 + jitter_y}" font-size="11" fill="#854D0E" font-weight="bold">Radicle: Positive geotropism (Bends down)</text>'
        f'<path d="M 235 {130 + jitter_y} Q 170 {130 + jitter_y} 130 {70 + jitter_y}" fill="none" stroke="#16A34A" stroke-width="8" stroke-linecap="round"/>'
        f'<text x="20" y="{65 + jitter_y}" font-size="11" fill="#15803D" font-weight="bold">Plumule: Negative geotropism (Bends up)</text>'
        f'<line x1="260" y1="165" x2="260" y2="210" stroke="#DC2626" stroke-width="2" marker-end="url(#arrow)"/>'
        f'<text x="270" y="195" font-size="11" fill="#DC2626" font-weight="bold">Gravity (g)</text>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def clinostat_experiment_svg(r: random.Random) -> Dict[str, Any]:
    """Renders a clinostat investigation: rotating setup (straight) vs stationary control (curved)."""
    uid = f"clino_{r.randint(1000, 9999)}"
    speed = r.choice(["slow continuous rotation", "constant rotation"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="30" text-anchor="middle" font-size="14" font-weight="bold" fill="#0F172A">'
        f'Clinostat Investigation: Gravitropic Perception Control</text>'
        f'<g transform="translate(40, 50)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>'
        f'<text x="100" y="24" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">Apparatus A: Rotating ({speed})</text>'
        f'<circle cx="100" cy="80" r="30" fill="#E2E8F0" stroke="#64748B" stroke-dasharray="3,3"/>'
        f'<line x1="70" y1="80" x2="130" y2="80" stroke="#16A34A" stroke-width="6" stroke-linecap="round"/>'
        f'<text x="100" y="130" text-anchor="middle" font-size="10" fill="#15803D" font-weight="bold">Result: Straight horizontal growth</text>'
        f'</g>'
        f'<g transform="translate(290, 50)">'
        f'<rect x="0" y="0" width="200" height="150" rx="4" fill="#F1F5F9" stroke="#94A3B8"/>'
        f'<text x="100" y="24" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">Apparatus B: Stationary Control</text>'
        f'<circle cx="100" cy="80" r="30" fill="#E2E8F0" stroke="#64748B"/>'
        f'<path d="M 70 80 Q 95 80 115 105" fill="none" stroke="#CA8A04" stroke-width="6" stroke-linecap="round"/>'
        f'<path d="M 70 80 Q 55 80 40 60" fill="none" stroke="#16A34A" stroke-width="6" stroke-linecap="round"/>'
        f'<text x="100" y="130" text-anchor="middle" font-size="10" fill="#854D0E" font-weight="bold">Result: Radicle curves down, shoot curves up</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def classical_darwin_coleoptile_svg(r: random.Random) -> Dict[str, Any]:
    """Renders the classical Darwin & Darwin (1880) coleoptile phototropism experiment series."""
    uid = f"darwin_{r.randint(1000, 9999)}"
    labels = ["1: Intact", "2: Decapitated", "3: Opaque Cap", "4: Clear Cap"]

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Classical Phototropism Experiments on Coleoptiles (Light from Right)</text>'
        f'<line x1="500" y1="60" x2="460" y2="75" stroke="#EAB308" stroke-width="2"/>'
        f'<text x="495" y="55" font-size="10" fill="#CA8A04" font-weight="bold">Light</text>'
        f'<g transform="translate(40, 50)">'
        f'<text x="35" y="160" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{labels[0]}</text>'
        f'<path d="M 20 140 Q 25 80 55 50" fill="none" stroke="#22C55E" stroke-width="10" stroke-linecap="round"/>'
        f'<text x="35" y="175" text-anchor="middle" font-size="9" fill="#15803D">Bends to light</text>'
        f'</g>'
        f'<g transform="translate(160, 50)">'
        f'<text x="35" y="160" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{labels[1]}</text>'
        f'<line x1="35" y1="140" x2="35" y2="80" stroke="#22C55E" stroke-width="10" stroke-linecap="butt"/>'
        f'<text x="35" y="175" text-anchor="middle" font-size="9" fill="#DC2626">No bending</text>'
        f'</g>'
        f'<g transform="translate(280, 50)">'
        f'<text x="35" y="160" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{labels[2]}</text>'
        f'<line x1="35" y1="140" x2="35" y2="60" stroke="#22C55E" stroke-width="10" stroke-linecap="round"/>'
        f'<rect x="27" y="50" width="16" height="20" rx="3" fill="#1E293B" stroke="#0F172A"/>'
        f'<text x="35" y="175" text-anchor="middle" font-size="9" fill="#DC2626">Grows straight</text>'
        f'</g>'
        f'<g transform="translate(400, 50)">'
        f'<text x="35" y="160" text-anchor="middle" font-size="10" font-weight="bold" fill="#334155">{labels[3]}</text>'
        f'<path d="M 20 140 Q 25 80 55 50" fill="none" stroke="#22C55E" stroke-width="10" stroke-linecap="round"/>'
        f'<rect x="48" y="40" width="16" height="20" rx="3" fill="#BAE6FD" fill-opacity="0.6" stroke="#0284C7"/>'
        f'<text x="35" y="175" text-anchor="middle" font-size="9" fill="#15803D">Bends to light</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def stomatal_closure_aba_svg(r: random.Random) -> Dict[str, Any]:
    """Renders guard cells in turgid open state vs flaccid closed state regulated by Abscisic Acid (ABA)."""
    uid = f"stoma_{r.randint(1000, 9999)}"
    conc_k = r.choice(["High K+ inside", "K+ ion accumulation"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Abscisic Acid (ABA) Regulation of Stomatal Closure in Drought Stress</text>'
        f'<g transform="translate(60, 50)">'
        f'<text x="80" y="15" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">Turgid: Stoma Open (Low ABA)</text>'
        f'<path d="M 50 40 C 25 70, 25 110, 50 140 C 65 110, 65 70, 50 40 Z" fill="#86EFAC" stroke="#16A34A" stroke-width="2"/>'
        f'<path d="M 110 40 C 135 70, 135 110, 110 140 C 95 110, 95 70, 110 40 Z" fill="#86EFAC" stroke="#16A34A" stroke-width="2"/>'
        f'<ellipse cx="80" cy="90" rx="14" ry="32" fill="#0F172A"/>'
        f'<text x="80" y="165" text-anchor="middle" font-size="10" fill="#15803D" font-weight="bold">{conc_k} -> Water enters</text>'
        f'</g>'
        f'<g transform="translate(320, 50)">'
        f'<text x="80" y="15" text-anchor="middle" font-size="12" font-weight="bold" fill="#0F172A">Flaccid: Stoma Closed (High ABA)</text>'
        f'<path d="M 65 40 C 45 70, 45 110, 65 140 C 78 110, 78 70, 65 40 Z" fill="#BBF7D0" stroke="#16A34A" stroke-width="2"/>'
        f'<path d="M 95 40 C 115 70, 115 110, 95 140 C 82 110, 82 70, 95 40 Z" fill="#BBF7D0" stroke="#16A34A" stroke-width="2"/>'
        f'<line x1="80" y1="50" x2="80" y2="130" stroke="#166534" stroke-width="2"/>'
        f'<text x="80" y="165" text-anchor="middle" font-size="10" fill="#DC2626" font-weight="bold">K+ efflux -> Water exits by osmosis</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
    }


def plant_defences_thorns_spines_prickles_svg(r: random.Random) -> Dict[str, Any]:
    """Renders comparative structural anatomy of plant mechanical defences: thorns, spines, and prickles."""
    uid = f"def_{r.randint(1000, 9999)}"
    plant_example = r.choice(["citrus, acacia, rose", "dovyalis, aloe, rose"])

    svg = (
        f'<svg id="{uid}" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 250" width="100%" height="220" '
        f'style="background:#F8FAFC; border-radius:8px; border:1px solid #CBD5E1; font-family:sans-serif;">'
        f'<!-- seed_entropy:{uid} -->'
        f'<rect x="10" y="10" width="520" height="230" rx="6" fill="#FFFFFF" stroke="#E2E8F0" stroke-width="1"/>'
        f'<text x="270" y="28" text-anchor="middle" font-size="13" font-weight="bold" fill="#0F172A">'
        f'Mechanical Plant Defences: Thorns, Spines, and Prickles</text>'
        f'<g transform="translate(40, 50)">'
        f'<text x="60" y="18" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Thorn (Modified Stem)</text>'
        f'<rect x="50" y="35" width="20" height="110" rx="2" fill="#78350F"/>'
        f'<polygon points="70,75 110,65 70,95" fill="#78350F" stroke="#451A03"/>'
        f'<line x1="60" y1="35" x2="60" y2="145" stroke="#FDE047" stroke-width="2"/>'
        f'<line x1="60" y1="85" x2="100" y2="70" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="60" y="165" text-anchor="middle" font-size="9" fill="#B45309" font-weight="bold">Has vascular tissue</text>'
        f'</g>'
        f'<g transform="translate(200, 50)">'
        f'<text x="60" y="18" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Spine (Modified Leaf)</text>'
        f'<rect x="50" y="35" width="20" height="110" rx="2" fill="#15803D"/>'
        f'<polygon points="70,60 115,50 70,80" fill="#15803D" stroke="#14532D"/>'
        f'<line x1="60" y1="35" x2="60" y2="145" stroke="#FDE047" stroke-width="2"/>'
        f'<line x1="60" y1="70" x2="105" y2="55" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="60" y="165" text-anchor="middle" font-size="9" fill="#15803D" font-weight="bold">Leaf origin (vascular)</text>'
        f'</g>'
        f'<g transform="translate(360, 50)">'
        f'<text x="60" y="18" text-anchor="middle" font-size="11" font-weight="bold" fill="#0F172A">Prickle (Epidermal Outgrowth)</text>'
        f'<rect x="50" y="35" width="20" height="110" rx="2" fill="#16A34A"/>'
        f'<path d="M 70 70 Q 95 65 105 85 Q 90 90 70 95 Z" fill="#DC2626" stroke="#991B1B"/>'
        f'<line x1="60" y1="35" x2="60" y2="145" stroke="#FDE047" stroke-width="2"/>'
        f'<text x="60" y="165" text-anchor="middle" font-size="9" fill="#DC2626" font-weight="bold">No vascular tissue</text>'
        f'</g>'
        f'</svg>'
    )
    return {
        "kind": "inline_svg",
        "diagram_role": "context",
        "svg": svg,
        "seed": r.randint(100, 999),
        "examples": plant_example,
    }

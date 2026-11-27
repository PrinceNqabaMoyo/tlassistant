"""Grade 10 Life Sciences: Transport Systems in Animals (Subskills 01-25)

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 2/05. Transport systems in animals.md
- South African National Curriculum Statement Standards for Life Sciences Grade 10

Diagram Policy:
- CAMPBELL_CURATED_PLATE with master="heart" (anchors: caps-ai-backend/app/data/diagram_anchors/heart.json)
- Inline vector SVGs for ECG waveforms, circulatory circuits, and blood vessel histology.

Covers:
01_open_vs_closed_circulation
02_single_vs_double_circulation
03_pulmonary_vs_systemic_circuits
04_external_cardiac_anatomy
05_cardiac_plate_superior_inferior_venae_cavae
06_cardiac_plate_right_atrium_tricuspid
07_cardiac_plate_right_ventricle_pulmonary_artery
08_cardiac_plate_pulmonary_veins_left_atrium
09_cardiac_plate_bicuspid_mitral_valve
10_cardiac_plate_aorta_systemic_arch
11_cardiac_plate_interventricular_septum
12_cardiac_plate_chordae_tendineae_papillary
13_cardiac_plate_semilunar_valves
14_cardiac_plate_myocardial_wall_thickness
15_cardiac_plate_electrical_nodes_sa_av
16_directional_blood_flow_sequence
17_cardiac_cycle_atrial_systole
18_cardiac_cycle_ventricular_systole
19_cardiac_cycle_general_diastole
20_heart_sounds_valve_closure_physics
21_cardiac_conduction_bundle_purkinje
22_ecg_waveform_deflections
23_autonomic_regulation_of_heart_rate
24_cardiac_output_and_stroke_volume_math
25_diagnostic_misconception_cardiac_flow
"""

from __future__ import annotations

import json
import os
import random
from hashlib import sha256
from typing import Any, Dict, List, Optional

ANCHORS_DIR = os.path.join(
    os.path.dirname(os.path.dirname(os.path.dirname(__file__))),
    "data",
    "diagram_anchors",
)


def _load_heart_anchors() -> Dict[str, Any]:
    path = os.path.join(ANCHORS_DIR, "heart.json")
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    return data.get("anchors", {})


HEART_ANCHORS = _load_heart_anchors()


def _make_ref(seed: int, key: str, index: int) -> str:
    raw = f"{seed}_{key}_{index}_salt_ls10_heart"
    return sha256(raw.encode("utf-8")).hexdigest()[:8]


def _build_heart_plate_spec(
    target_key: str,
    selected_keys: List[str],
    seed: int,
    view: str = "textbook",
) -> tuple[Dict[str, Any], str]:
    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx)
        anc = HEART_ANCHORS.get(k, {})
        anchor_coords = anc.get("anchor", [300, 240])
        default_box = anc.get("default_box", [60, 100 + idx * 80])
        side = anc.get("side", "left" if idx < 2 else "right")
        pins_payload.append({
            "pin": letter,
            "anchor": anchor_coords,
            "default_box": default_box,
            "side": side,
            "ref": ref,
        })
        if k == target_key:
            target_pin = letter

    landmarks = [
        {
            "id": p["ref"],
            "label": f"Structure {p['pin']}",
            "x": p["anchor"][0],
            "y": p["anchor"][1],
        }
        for p in pins_payload
    ]

    diag_spec = {
        "diagram_role": "identify",
        "image_type": "heart",
        "master": "heart",
        "view": view,
        "viewBox": "0 0 600 480",
        "grade_mask": "g10",
        "pins": pins_payload,
        "landmarks": landmarks,
        "target_pin": target_pin,
        "target_key": target_key,
        "seed": seed,
    }
    return diag_spec, target_pin


def _make_q(seed: int, num: str, archetype: str, prompt: str, correct: str, options: List[str],
            diagram_spec: Any = None, tags: List[str] = None, hints: List[str] = None,
            marks: int = 2, worked_solution: str = "", steps: List[str] = None, difficulty: str = "medium") -> Dict[str, Any]:
    return {
        "id": f"ls10_trans_{seed}_{num}",
        "archetype": archetype,
        "subskill": archetype,
        "topic": "Transport systems in animals",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 2,
        "caps_weight_percent": 16,
        "suggested_duration_mins": 3,
        "modality": "multiple_choice",
        "question_type": "multiple_choice",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diagram_spec,
        "misconception_tags": tags or [],
        "hints": hints or [],
        "marks": marks,
        "total_marks": marks,
        "sample_answer": correct,
        "worked_solution": worked_solution or correct,
        "canonical_solution": correct,
        "solution_steps": steps or [],
        "difficulty": difficulty,
        "mode": "compound",
    }


def _build_01_open_vs_closed_circulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    comparisons = [
        {
            "open_system": "In an open circulatory system (e.g. insects, arthropods), hemolymph is pumped by a tubular heart into open body cavities (the hemocoel), directly bathing tissues without being confined within continuous capillaries.",
            "closed_system": "In a closed circulatory system (e.g. vertebrates, annelids), blood remains strictly confined inside continuous blood vessels (arteries, capillaries, veins), allowing blood pressure and flow distribution to be tightly regulated.",
            "advantage": "A closed system maintains high hydrostatic pressure and high velocity, enabling rapid oxygen and nutrient delivery to sustain high metabolic rates in endothermic organisms.",
        },
        {
            "open_system": "Open systems operate under low hydrostatic pressure where fluid movement is sluggish and depends partly on bodily locomotion.",
            "closed_system": "Closed systems use high-pressure muscular pumps and elastic vascular beds to generate rapid, targeted directional perfusion.",
            "advantage": "Blood flow can be selectively shunted to active skeletal muscles or vital organs via precapillary vasoconstriction and vasodilation.",
        },
    ]
    c = rng.choice(comparisons)

    prompt = (
        "Compare the fundamental physiological features of an **open circulatory system** (as seen in insects) "
        "with a **closed circulatory system** (as seen in humans and other mammals).\n\n"
        "Which statement correctly contrasts their vascular anatomy and highlights the primary metabolic advantage of a closed system?"
    )
    correct = (
        f"Open: {c['open_system'].split(';')[0].split(',')[0]}. "
        f"Closed: Blood stays confined inside continuous vessels, maintaining high pressure and rapid targeted perfusion."
    )
    options = [
        correct,
        "Open system: Blood is enclosed in arteries and veins under 120 mmHg pressure; Closed system: Blood leaks freely into the lung cavities. Advantage: Open systems allow faster oxygen diffusion.",
        "Both open and closed systems lack blood vessels entirely; insects and humans absorb oxygen directly through dermal skin pores.",
        "Open systems possess four-chambered hearts with bicuspid valves, whereas closed systems have zero valves and rely solely on gravity.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="01", archetype="01_open_vs_closed_circulation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["confusing_open_and_closed_circulation", "misunderstanding_hemocoel"],
        hints=[
            "Open systems pump hemolymph into open body cavities called the hemocoel.",
            "Closed systems keep blood confined within continuous vessels.",
            "Closed systems generate higher pressure, supporting higher metabolic rates.",
        ],
        marks=2,
        worked_solution=(
            f"1. Open circulation: Hemolymph empties into the hemocoel bathed directly over organs.\n"
            f"2. Closed circulation: Blood stays strictly within arteries, capillaries, and veins.\n"
            f"3. Functional advantage: {c['advantage']}"
        ),
        steps=[
            "Distinguish hemocoel bathing from closed vascular confinement",
            "Identify pressure and transport velocity differences",
            "State metabolic advantage of closed circulatory dynamics",
        ],
        difficulty="easy",
    )


def _build_02_single_vs_double_circulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    p_gill = 30 + (seed % 5)
    p_mammal_aorta = 115 + (seed % 10)

    svg = (
        f'<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg" width="100%" height="320"><!-- seed:{seed} -->\n'
        f'  <rect width="700" height="320" fill="#FAFAFA" rx="8" />\n'
        f'  <text x="175" y="28" font-family="sans-serif" font-size="14" font-weight="bold" fill="#1E293B" text-anchor="middle">A: Single Circulation (Bony Fish)</text>\n'
        f'  <rect x="30" y="50" width="290" height="250" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="6" />\n'
        f'  <rect x="110" y="220" width="130" height="60" fill="#EFF6FF" stroke="#3B82F6" stroke-width="2" rx="6" />\n'
        f'  <text x="175" y="245" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1E40AF" text-anchor="middle">2-Chambered Heart</text>\n'
        f'  <text x="175" y="262" font-family="sans-serif" font-size="9" fill="#3B82F6" text-anchor="middle">Atrium + Ventricle</text>\n'
        f'  <rect x="110" y="70" width="130" height="45" fill="#FEE2E2" stroke="#EF4444" stroke-width="2" rx="6" />\n'
        f'  <text x="175" y="92" font-family="sans-serif" font-size="11" font-weight="bold" fill="#991B1B" text-anchor="middle">Gill Capillary Bed</text>\n'
        f'  <text x="175" y="106" font-family="sans-serif" font-size="9" fill="#DC2626" text-anchor="middle">Gas Exchange (~{p_gill} mmHg)</text>\n'
        f'  <rect x="110" y="145" width="130" height="45" fill="#F3E8FF" stroke="#8B5CF6" stroke-width="2" rx="6" />\n'
        f'  <text x="175" y="167" font-family="sans-serif" font-size="11" font-weight="bold" fill="#5B21B6" text-anchor="middle">Somatic Tissues</text>\n'
        f'  <text x="175" y="181" font-family="sans-serif" font-size="9" fill="#7C3AED" text-anchor="middle">Low Pressure Perfusion</text>\n'
        f'  <path d="M 175 220 L 175 190" stroke="#2563EB" stroke-width="3" stroke-dasharray="4,3" fill="none" />\n'
        f'  <path d="M 175 145 L 175 115" stroke="#DC2626" stroke-width="3" fill="none" />\n'
        f'  <path d="M 110 92 C 55 92 55 250 110 250" stroke="#2563EB" stroke-width="2.5" fill="none" />\n'
        f'  <text x="50" y="175" font-family="sans-serif" font-size="9" fill="#1E40AF" text-anchor="middle">Deoxygenated</text>\n'
        f'  <text x="525" y="28" font-family="sans-serif" font-size="14" font-weight="bold" fill="#1E293B" text-anchor="middle">B: Double Circulation (Mammal)</text>\n'
        f'  <rect x="380" y="50" width="290" height="250" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="1.5" rx="6" />\n'
        f'  <rect x="450" y="145" width="150" height="65" fill="#FEF2F2" stroke="#E11D48" stroke-width="2" rx="6" />\n'
        f'  <text x="525" y="170" font-family="sans-serif" font-size="11" font-weight="bold" fill="#9F1239" text-anchor="middle">4-Chambered Heart</text>\n'
        f'  <text x="525" y="185" font-family="sans-serif" font-size="9" fill="#BE123C" text-anchor="middle">Pulmonary + Systemic Pumps</text>\n'
        f'  <text x="525" y="199" font-family="sans-serif" font-size="9" font-weight="bold" fill="#059669" text-anchor="middle">Aorta ~{p_mammal_aorta} mmHg</text>\n'
        f'  <rect x="465" y="65" width="120" height="40" fill="#DBEAFE" stroke="#3B82F6" stroke-width="2" rx="6" />\n'
        f'  <text x="525" y="88" font-family="sans-serif" font-size="10" font-weight="bold" fill="#1E40AF" text-anchor="middle">Pulmonary Capillaries</text>\n'
        f'  <rect x="465" y="245" width="120" height="40" fill="#FCE7F3" stroke="#EC4899" stroke-width="2" rx="6" />\n'
        f'  <text x="525" y="268" font-family="sans-serif" font-size="10" font-weight="bold" fill="#9D174D" text-anchor="middle">Systemic Capillaries</text>\n'
        f'  <path d="M 495 145 L 495 105" stroke="#2563EB" stroke-width="2.5" fill="none" />\n'
        f'  <path d="M 555 105 L 555 145" stroke="#DC2626" stroke-width="2.5" fill="none" />\n'
        f'  <path d="M 555 210 L 555 245" stroke="#DC2626" stroke-width="2.5" fill="none" />\n'
        f'  <path d="M 495 245 L 495 210" stroke="#2563EB" stroke-width="2.5" fill="none" />\n'
        f'</svg>'
    )

    diag_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Comparative Single vs Double Circulation Schematics",
    }

    prompt = (
        "Refer to the comparative circulatory pathway schematic below comparing aquatic gill-breathing vertebrates with terrestrial mammals.\n\n"
        "State the principal hemodynamic difference between these two architectural plans regarding pressure delivery to metabolizing somatic tissues."
    )
    correct = (
        "In the fish plan, hydrostatic pressure drops significantly across gill capillary microvessels, resulting in sluggish flow to somatic tissues; mammals re-pressurize fluid in the left pump prior to systemic perfusion."
    )
    options = [
        correct,
        "Fish generate higher somatic velocity because gill filaments lack internal vascular friction.",
        "Mammals operate at lower mean arterial pressures than fish due to bidirectional backflow.",
        "Aquatic vertebrates utilize three accessory branchial pumps to maintain constant somatic acceleration.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="02", archetype="02_single_vs_double_circulation",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["single_vs_double_circulation_confusion", "capillary_bed_pressure_drop"],
        hints=[
            "Fish: 1 heart transit per circuit (Heart -> Gills -> Body -> Heart).",
            "Mammals: 2 heart transits per circuit (Right heart -> Lungs -> Left heart -> Body).",
            "Passing through capillaries drops pressure; the left ventricle re-pressurizes blood for the body.",
        ],
        marks=2,
        worked_solution=(
            "1. Single circulation: Blood passes through the two-chambered heart once per circuit.\n"
            "2. Double circulation: Blood passes through the four-chambered heart twice (pulmonary + systemic).\n"
            "3. Hemodynamic benefit: Re-pressurization by the left ventricle maintains rapid, high-pressure systemic perfusion in active endotherms."
        ),
        steps=[
            "Identify number of cardiac passages per circuit in single vs double plans",
            "Explain capillary resistance pressure loss in gills",
            "State systemic re-pressurization role of left ventricle",
        ],
        difficulty="medium",
    )


def _build_03_pulmonary_vs_systemic_circuits(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    circuits = [
        {
            "circuit": "Pulmonary circulation",
            "path": "Right ventricle -> Pulmonary trunk / Pulmonary arteries -> Alveolar capillaries (gas exchange: O2 absorbed, CO2 released) -> Pulmonary veins -> Left atrium.",
            "pressure": "Operates under low hydrostatic pressure (~25/10 mmHg) to prevent pulmonary oedema and capillary rupture in delicate alveolar membranes.",
        },
        {
            "circuit": "Systemic circulation",
            "path": "Left ventricle -> Aorta -> Systemic arteries -> Arterioles -> Systemic tissue capillaries -> Venules -> Venae cavae -> Right atrium.",
            "pressure": "Operates under high hydrostatic pressure (~120/80 mmHg) to overcome systemic vascular resistance and deliver blood to elevated organs (e.g. brain against gravity).",
        },
    ]
    c = rng.choice(circuits)

    prompt = (
        f"In the human double cardiovascular system, trace the complete anatomical route of **{c['circuit']}**, "
        f"and explain why this specific circuit operates under its characteristic hydrostatic pressure."
    )
    correct = f"Route: {c['path']} Hemodynamic rationale: {c['pressure']}"
    distractor = circuits[1] if c == circuits[0] else circuits[0]
    options = [
        correct,
        f"Route: {distractor['path']} Hemodynamic rationale: {distractor['pressure']}",
        "Route: Left ventricle -> Hepatic portal vein -> Kidney -> Right ventricle. Hemodynamic rationale: Zero pressure required.",
        "Route: Right atrium -> Aorta -> Brain -> Left ventricle. Hemodynamic rationale: Brain requires deoxygenated blood.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="03", archetype="03_pulmonary_vs_systemic_circuits",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["confusing_pulmonary_and_systemic_circuits", "blood_pressure_gradient_confusion"],
        hints=[
            "Pulmonary = lungs (Right ventricle -> Pulmonary artery -> Lungs -> Pulmonary vein -> Left atrium).",
            "Systemic = body (Left ventricle -> Aorta -> Body tissues -> Venae cavae -> Right atrium).",
            "Pulmonary is low pressure to protect lungs; systemic is high pressure to overcome peripheral resistance.",
        ],
        marks=2,
        worked_solution=(
            f"1. Circuit: {c['circuit']}.\n"
            f"2. Anatomical pathway: {c['path']}\n"
            f"3. Pressure requirement: {c['pressure']}"
        ),
        steps=[
            f"Identify anatomical circuit: {c['circuit']}",
            f"Trace sequential blood vessels and chambers: {c['path']}",
            f"Explain physiological pressure rationale: {c['pressure']}",
        ],
        difficulty="medium",
    )


def _build_04_external_cardiac_anatomy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    features = [
        {
            "feature": "Pericardium (pericardial sac)",
            "structure": "a double-layered fibroserous sac enclosing the heart, consisting of an outer fibrous layer and an inner serous layer separated by pericardial cavity containing serous lubricating fluid",
            "function": "anchors the heart within the mediastinum, prevents acute cardiac over-distension, and provides frictionless cardiac movement during systole and diastole",
        },
        {
            "feature": "Coronary blood vessels (coronary arteries and cardiac veins)",
            "structure": "arteries branching directly from the base of the ascending aorta, running along the coronary and interventricular sulci of the myocardium",
            "function": "supplies oxygenated, nutrient-rich blood directly to working cardiac myocytes and removes metabolic waste products like lactic acid and CO2",
        },
        {
            "feature": "Cardiac Apex",
            "structure": "the blunt, rounded inferior-lateral tip formed entirely by the thick-walled left ventricle, oriented downwards and pointing towards the left hip",
            "function": "serves as the primary anatomical landmark for locating the apical pulse (mitral area) at the 5th left intercostal space along the midclavicular line",
        },
    ]
    f = rng.choice(features)

    prompt = (
        f"Examine the external anatomical features of the mammalian heart. "
        f"Describe the structural composition and physiological function of the **{f['feature']}**."
    )
    correct = f"Structure: {f['structure']}. Function: {f['function']}."
    distractor_f = rng.choice([x for x in features if x != f])
    options = [
        correct,
        f"Structure: {distractor_f['structure']}. Function: {distractor_f['function']}.",
        "Structure: A rigid cartilage bone encasing the entire chest. Function: Prevents heart muscle contraction entirely.",
        "Structure: A hollow tube draining saliva into the stomach. Function: Absorbs gastric juices for heart fuel.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="04", archetype="04_external_cardiac_anatomy",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["confusing_pericardium_and_myocardium", "coronary_circulation_misunderstanding"],
        hints=[
            "The heart is enclosed in a double-layered membrane called the pericardium.",
            "Coronary arteries branch from the base of the aorta to nourish the heart muscle itself.",
            f"Review the specific anatomical properties of the {f['feature']}.",
        ],
        marks=2,
        worked_solution=(
            f"1. Anatomical entity: {f['feature']}.\n"
            f"2. Histological / macro-structure: {f['structure']}.\n"
            f"3. Vital physiological role: {f['function']}."
        ),
        steps=[
            f"Identify anatomical structure: {f['feature']}",
            f"Describe structural layout: {f['structure']}",
            f"Explain physiological role: {f['function']}",
        ],
        difficulty="easy",
    )


# ============================================================================
# ARCHETYPES 05-15: CAMPBELL CURATED PLATE CALLOUTS (master="heart")
# ============================================================================

def _build_05_cardiac_plate_superior_inferior_venae_cavae(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["superior_vena_cava", "inferior_vena_cava", "right_atrium", "pulmonary_artery"]
    diag_spec, target_pin = _build_heart_plate_spec("superior_vena_cava", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the major vessel indicated by **Pin {target_pin}**, specify whether it carries oxygenated or "
        f"deoxygenated blood, and identify the anatomical region of the body from which it returns blood to the heart."
    )
    correct = (
        f"Superior Vena Cava; carries deoxygenated blood returning from the upper body "
        f"(head, neck, thoracic wall, and upper limbs) into the right atrium."
    )
    options = [
        correct,
        f"Aorta; carries oxygenated blood under high pressure to all systemic organs of the body.",
        f"Pulmonary Vein; carries oxygenated blood from the alveolar capillary beds of the lungs into the left atrium.",
        f"Inferior Vena Cava; carries oxygenated blood from the liver to the left ventricle.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="05", archetype="05_cardiac_plate_superior_inferior_venae_cavae",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["venae_cavae_identification_error", "confusing_systemic_veins_with_pulmonary"],
        hints=[
            f"Locate Pin {target_pin} entering the top of the right atrium.",
            "This large vein drains venous blood from the head, neck, and arms.",
            "It carries deoxygenated blood.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} points to the Superior Vena Cava.\n"
            "2. Function: Drains deoxygenated systemic venous blood from the cranial regions and upper limbs.\n"
            "3. Discharges blood directly into the right atrium."
        ),
        steps=[
            f"Locate Pin {target_pin} on the heart plate",
            "Identify vessel as Superior Vena Cava",
            "State blood oxygenation (deoxygenated) and drainage region (upper body)",
        ],
        difficulty="medium",
    )


def _build_06_cardiac_plate_right_atrium_tricuspid(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["right_atrium", "tricuspid_valve", "right_ventricle", "inferior_vena_cava"]
    diag_spec, target_pin = _build_heart_plate_spec("tricuspid_valve", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the valve indicated by **Pin {target_pin}**, state the number of cusps (flaps) it possesses, "
        f"and describe its mechanical action during ventricular systole."
    )
    correct = (
        "Tricuspid Valve (three fibrous cusps); ventricular systole forces cusps shut, "
        "preventing deoxygenated blood backflow into the right atrium."
    )
    options = [
        correct,
        f"Bicuspid (Mitral) Valve; possesses two cusps and prevents backflow from the left ventricle into the aorta.",
        f"Aortic Semilunar Valve; possesses three pocket cusps and opens during ventricular diastole.",
        f"Pulmonary Semilunar Valve; prevents blood from returning from the lungs into the left atrium.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="06", archetype="06_cardiac_plate_right_atrium_tricuspid",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["tricuspid_vs_bicuspid_valve_confusion", "av_valve_action_misunderstanding"],
        hints=[
            f"Pin {target_pin} indicates the valve between the right atrium and right ventricle.",
            "Remember: 'Tricuspid' on the TRI-ght side (three cusps).",
            "It closes during ventricular systole to prevent regurgitation into the right atrium.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} points to the Tricuspid Valve located in the right atrioventricular orifice.\n"
            "2. Anatomy: Three fibrous flaps anchored by chordae tendineae.\n"
            "3. Physiology: Closes during ventricular systole (producing the S1 'lub' sound) to block regurgitation."
        ),
        steps=[
            f"Locate Pin {target_pin} in the right AV junction",
            "Identify valve as Tricuspid Valve (3 cusps)",
            "Explain closure mechanism during ventricular systole",
        ],
        difficulty="medium",
    )


def _build_07_cardiac_plate_right_ventricle_pulmonary_artery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["right_ventricle", "pulmonary_artery", "semilunar_valves", "right_atrium"]
    diag_spec, target_pin = _build_heart_plate_spec("pulmonary_artery", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the large blood vessel indicated by **Pin {target_pin}**, specify the gas concentration of the blood "
        f"it transports, and explain why it is classified as an **artery** despite its oxygen content."
    )
    correct = (
        "Pulmonary Artery; transports deoxygenated blood to the lungs. "
        "Classified as an artery because arteries always carry blood away from the heart."
    )
    options = [
        correct,
        f"Aorta; transports oxygenated blood away from the left ventricle to systemic tissues.",
        f"Pulmonary Vein; transports deoxygenated blood from the lungs towards the right atrium.",
        f"Superior Vena Cava; transports deoxygenated blood towards the heart from the brain.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="07", archetype="07_cardiac_plate_right_ventricle_pulmonary_artery",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["arteries_carry_oxygenated_blood_misconception", "pulmonary_artery_identification"],
        hints=[
            f"Pin {target_pin} points to the large vessel emerging from the right ventricle.",
            "This vessel splits into left and right branches leading to the lungs.",
            "Artery = Away from heart (it carries deoxygenated blood to the lungs).",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} indicates the Pulmonary Trunk / Artery.\n"
            "2. Blood state: Deoxygenated blood pumped from the right ventricle to the alveolar capillaries.\n"
            "3. Anatomical rule: Arteries carry blood AWAY from the heart; veins carry blood TOWARDS the heart."
        ),
        steps=[
            f"Locate Pin {target_pin} emerging from right ventricle",
            "Identify vessel as Pulmonary Artery",
            "State strict biological definition: Arteries carry blood AWAY from heart",
        ],
        difficulty="medium",
    )


def _build_08_cardiac_plate_pulmonary_veins_left_atrium(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["pulmonary_veins", "left_atrium", "bicuspid_valve", "aorta"]
    diag_spec, target_pin = _build_heart_plate_spec("pulmonary_veins", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the vessels indicated by **Pin {target_pin}**, identify the chamber into which they empty, "
        f"and describe the chemical composition of the blood they deliver."
    )
    correct = (
        f"Pulmonary Veins (four in total: two from each lung); empty into the Left Atrium. "
        f"They deliver freshly oxygenated blood (high in oxyhaemoglobin, low in carbaminohaemoglobin and CO2) "
        f"from the alveolar capillary beds."
    )
    options = [
        correct,
        f"Venae Cavae; empty into the Right Atrium delivering deoxygenated blood from the muscles.",
        f"Coronary Arteries; empty into the Left Ventricle delivering glucose-rich blood to the heart wall.",
        f"Carotid Arteries; empty into the brain delivering blood under 200 mmHg pressure.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="08", archetype="08_cardiac_plate_pulmonary_veins_left_atrium",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["pulmonary_veins_identification", "veins_always_deoxygenated_misconception"],
        hints=[
            f"Pin {target_pin} indicates the vessels entering the posterior wall of the left atrium.",
            "There are four pulmonary veins (two from left lung, two from right lung).",
            "They carry oxygen-rich blood from the lungs into the left atrium.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} indicates the Pulmonary Veins.\n"
            "2. Receiving chamber: Left Atrium.\n"
            "3. Blood state: Oxygenated blood from alveolar gas exchange."
        ),
        steps=[
            f"Locate Pin {target_pin} entering left atrium",
            "Identify vessels as Pulmonary Veins",
            "State oxygenated status and receiving chamber (left atrium)",
        ],
        difficulty="medium",
    )


def _build_09_cardiac_plate_bicuspid_mitral_valve(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["bicuspid_valve", "left_ventricle", "left_atrium", "aorta"]
    diag_spec, target_pin = _build_heart_plate_spec("bicuspid_valve", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the valve indicated by **Pin {target_pin}**, provide its anatomical alternative name, "
        f"and explain why this valve is subjected to the highest mechanical stress in the human cardiovascular system."
    )
    correct = (
        "Bicuspid (Mitral) Valve; endures the highest stress because the left ventricle generates ~120 mmHg "
        "systolic pressure to pump blood throughout the systemic circulation."
    )
    options = [
        correct,
        f"Tricuspid Valve; alternative name Aortic Valve; subjected to low pressure because it only pumps blood to the liver.",
        f"Pulmonary Semilunar Valve; alternative name Eustachian Valve; subjected to negative vacuum pressure from the trachea.",
        f"Interventricular Septum; alternative name Myocardium; subjected to osmotic pressure from lymph fluid.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="09", archetype="09_cardiac_plate_bicuspid_mitral_valve",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["mitral_valve_identification", "left_ventricular_pressure_stress"],
        hints=[
            f"Pin {target_pin} points to the valve between the left atrium and left ventricle.",
            "It has two cusps (bicuspid) and resembles a bishop's mitre (mitral valve).",
            "The left ventricle generates ~120 mmHg pressure, placing extreme mechanical stress on this valve.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} identifies the Bicuspid (Mitral) Valve.\n"
            "2. Alternative nomenclature: Mitral Valve / Left AV Valve.\n"
            "3. Biomechanical stress: Left ventricular systolic pressure (~120 mmHg) is 5x greater than right ventricular pressure (~25 mmHg)."
        ),
        steps=[
            f"Locate Pin {target_pin} in left atrioventricular junction",
            "Identify valve as Bicuspid / Mitral valve",
            "Explain extreme mechanical stress from left ventricular systemic systolic pressure",
        ],
        difficulty="medium",
    )


def _build_10_cardiac_plate_aorta_systemic_arch(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["aorta", "left_ventricle", "pulmonary_artery", "superior_vena_cava"]
    diag_spec, target_pin = _build_heart_plate_spec("aorta", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the massive systemic vessel indicated by **Pin {target_pin}**, name the cardiac chamber that empties into it, "
        f"and describe how its thick elastic wall maintains continuous blood flow during diastole."
    )
    correct = (
        "Aorta; receives oxygenated blood from the Left Ventricle. "
        "Its elastic tunica media expands in systole and recoils in diastole to maintain continuous blood flow."
    )
    options = [
        correct,
        f"Pulmonary Artery; receives blood from Right Ventricle and expands to collapse the lungs.",
        f"Vena Cava; receives blood from Left Atrium and uses peristalsis to move blood to the legs.",
        f"Carotid Artery; receives blood from the stomach and filters lactic acid during sleep.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="10", archetype="10_cardiac_plate_aorta_systemic_arch",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["aorta_identification_error", "windkessel_elastic_recoil_concept"],
        hints=[
            f"Pin {target_pin} indicates the largest artery in the human body, arching over the heart.",
            "It arises from the left ventricle.",
            "Its elastic walls expand in systole and recoil in diastole to keep blood moving.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} indicates the Aorta.\n"
            "2. Originating chamber: Left Ventricle.\n"
            "3. Elastic function: Expands under systolic ejection pressure and recoils during diastole to smooth pulsatile flow."
        ),
        steps=[
            f"Locate Pin {target_pin} on the ascending aorta / aortic arch",
            "Identify vessel as Aorta originating from Left Ventricle",
            "Explain elastic recoil mechanism maintaining diastolic pressure",
        ],
        difficulty="medium",
    )


def _build_11_cardiac_plate_interventricular_septum(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["interventricular_septum", "left_ventricle", "right_ventricle", "bicuspid_valve"]
    diag_spec, target_pin = _build_heart_plate_spec("interventricular_septum", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the thick muscular partition indicated by **Pin {target_pin}**, and explain the physiological "
        f"consequence if a congenital defect (Ventricular Septal Defect / VSD) creates an opening in this wall."
    )
    correct = (
        "Interventricular Septum. A septal defect allows left-to-right blood mixing, "
        "overloading pulmonary circulation and reducing systemic oxygen delivery (cyanosis)."
    )
    options = [
        correct,
        f"Pericardium; a defect causes the heart to fall out of the chest into the abdominal cavity.",
        f"Chordae Tendineae; a defect causes the bicuspid valve to dissolve in bile.",
        f"Coronary Sulcus; a defect prevents blood from reaching the brain entirely, causing instant fossilisation.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="11", archetype="11_cardiac_plate_interventricular_septum",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["septum_identification_error", "vsd_pathophysiology"],
        hints=[
            f"Pin {target_pin} points to the thick muscular wall dividing the right and left ventricles.",
            "This is the interventricular septum.",
            "A hole in this wall causes blood to shunt from high-pressure left to low-pressure right ventricle.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} points to the Interventricular Septum.\n"
            "2. Normal function: Completely isolates deoxygenated right ventricular blood from oxygenated left ventricular blood.\n"
            "3. VSD Pathology: Left-to-right shunt elevates pulmonary arterial pressure and decreases systemic arterial oxygen saturation."
        ),
        steps=[
            f"Locate Pin {target_pin} between ventricles",
            "Identify structure as Interventricular Septum",
            "Explain left-to-right shunt pathology of ventricular septal defect",
        ],
        difficulty="medium",
    )


def _build_12_cardiac_plate_chordae_tendineae_papillary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["tendinous_cords", "tricuspid_valve", "right_ventricle", "interventricular_septum"]
    diag_spec, target_pin = _build_heart_plate_spec("tendinous_cords", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the fibrous cords indicated by **Pin {target_pin}**, identify the muscular projections on the ventricular "
        f"wall to which they attach, and describe their vital function during ventricular contraction."
    )
    correct = (
        "Chordae Tendineae; attached to Papillary Muscles, anchoring AV valve cusps during systole to prevent prolapse."
    )
    options = [
        correct,
        f"Purkinje Fibres; they attach to the coronary arteries to pump adrenaline directly into red blood cells.",
        f"Semilunar Ligaments; they attach to the aorta to pull open the tricuspid valve during diastole.",
        f"Intercostal Tendons; they connect the heart directly to the ribs to expand the lungs during breathing.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="12", archetype="12_cardiac_plate_chordae_tendineae_papillary",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["chordae_tendineae_identification", "papillary_muscle_function"],
        hints=[
            f"Pin {target_pin} points to the tendon-like cords tethering the valve flaps.",
            "These are the chordae tendineae ('heart strings').",
            "They connect valve cusps to papillary muscles to prevent valve prolapse during systole.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} identifies the Chordae Tendineae.\n"
            "2. Ventricular attachment point: Papillary Muscles.\n"
            "3. Mechanism: Inelastic collagen cords maintain tension on valve cusps, preventing them from blowing backward into atria."
        ),
        steps=[
            f"Locate Pin {target_pin} on the cord-like structures in ventricle",
            "Identify as Chordae Tendineae anchored to Papillary Muscles",
            "Explain anti-eversion / anti-prolapse mechanism under systolic pressure",
        ],
        difficulty="medium",
    )


def _build_13_cardiac_plate_semilunar_valves(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["semilunar_valves", "aorta", "pulmonary_artery", "left_ventricle"]
    diag_spec, target_pin = _build_heart_plate_spec("semilunar_valves", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the valve indicated by **Pin {target_pin}**, describe its structural shape, "
        f"and explain what physical event causes it to snap shut during the cardiac cycle."
    )
    correct = (
        "Semilunar Valve (three pocket-like cusps); during diastole, backflowing blood fills the cusps and snaps them shut."
    )
    options = [
        correct,
        f"Tricuspid Valve; shaped like a long muscular tube that opens during atrial diastole.",
        f"Mitral Valve; closes when electrical shocks from the brain stun the cardiac muscle.",
        f"Vena Cava Valve; closes only when a person is standing on their head.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="13", archetype="13_cardiac_plate_semilunar_valves",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["semilunar_valve_identification", "backflow_closure_physics"],
        hints=[
            f"Pin {target_pin} points to the crescent/pocket-shaped valves at the base of the great exit arteries.",
            "These are the semilunar valves.",
            "When ventricles relax in diastole, backflowing arterial blood fills their pockets, snapping them shut.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} identifies the Semilunar Valves.\n"
            "2. Morphology: Three pocket-like cusps.\n"
            "3. Closure physics: Diastolic pressure drop causes retrograde flow into cusps, snapping valve shut and preventing regurgitation."
        ),
        steps=[
            f"Locate Pin {target_pin} at arterial base",
            "Identify as Semilunar Valve (aortic/pulmonary)",
            "Explain diastolic retrograde filling of pocket cusps producing closure",
        ],
        difficulty="medium",
    )


def _build_14_cardiac_plate_myocardial_wall_thickness(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["left_ventricle", "right_ventricle", "interventricular_septum", "left_atrium"]
    diag_spec, target_pin = _build_heart_plate_spec("left_ventricle", selected, seed)

    prompt = (
        f"Refer to the anatomical plate of the human heart.\n\n"
        f"Observe the cardiac chamber indicated by **Pin {target_pin}**.\n"
        f"Identify this chamber (between left ventricle, right ventricle, left atrium, interventricular septum) "
        f"and explain why its muscular wall has significantly greater thickness than that of the opposing ventricle."
    )
    correct = (
        "Left Ventricle: It must generate peak systolic pressure (~120 mmHg) to drive circulation through high-resistance systemic vascular beds throughout the body, whereas the right ventricle only supplies nearby low-resistance pulmonary vessels."
    )
    options = [
        correct,
        "Right Ventricle: It possesses a thicker wall due to higher frictional drag from venous valves.",
        "Left Atrium: It develops thicker walls to withstand high mechanical impact during ventricular contraction.",
        "Interventricular Septum: It is thicker solely to anchor the tricuspid and bicuspid valve leaflets.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="14", archetype="14_cardiac_plate_myocardial_wall_thickness",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["ventricular_wall_thickness_differentiation", "systemic_vs_pulmonary_resistance"],
        hints=[
            f"Pin {target_pin} points to the thick-walled left ventricle on the anatomical left.",
            "Compare the thickness of the left ventricular myocardium to the right ventricular myocardium.",
            "The left ventricle pumps to the entire body (high resistance), while the right ventricle pumps only to the lungs.",
        ],
        marks=2,
        worked_solution=(
            f"1. Chamber identified: Left Ventricle (indicated by Pin {target_pin}).\n"
            "2. Physiological basis of hypertrophy: Systemic circuit has far greater length, vascular resistance, and pressure load than pulmonary circuit.\n"
            "3. Thick myocardium generates ~120 mmHg vs ~25 mmHg for right ventricle."
        ),
        steps=[
            f"Locate Pin {target_pin} on the left ventricle",
            "Identify chamber as Left Ventricle",
            "Explain 3x myocardial thickness as adaptation to high systemic peripheral resistance",
        ],
        difficulty="medium",
    )


def _build_15_cardiac_plate_electrical_nodes_sa_av(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["sa_node", "av_node", "right_atrium", "superior_vena_cava"]
    diag_spec, target_pin = _build_heart_plate_spec("sa_node", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Identify the specialized cardiac pacemaker tissue indicated by **Pin {target_pin}**, "
        f"state its precise location within the heart wall, and explain why it is designated the **primary pacemaker**."
    )
    correct = (
        "Sinoatrial (SA) Node in the upper right atrium; primary pacemaker with the fastest intrinsic depolarization rate (~70–80 bpm)."
    )
    options = [
        correct,
        f"Atrioventricular (AV) Node; located in the left ventricle to stimulate the bicuspid valve.",
        f"Bundle of His; located in the aorta to measure oxygen content.",
        f"Purkinje Fibres; located in the pericardium to generate chest hair.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="15", archetype="15_cardiac_plate_electrical_nodes_sa_av",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["sa_node_identification", "primary_pacemaker_electrophysiology"],
        hints=[
            f"Pin {target_pin} indicates the node located near the superior vena cava entrance in the right atrium.",
            "This is the Sinoatrial (SA) Node.",
            "It generates action potentials faster than any other autorhythmic cardiac cell, setting the baseline rhythm.",
        ],
        marks=2,
        worked_solution=(
            f"1. Pin {target_pin} indicates the Sinoatrial (SA) Node.\n"
            "2. Anatomical position: Superior right atrial wall near superior vena cava junction.\n"
            "3. Electrophysiological role: Primary pacemaker with highest intrinsic depolarization rate (~72 bpm)."
        ),
        steps=[
            f"Locate Pin {target_pin} in upper right atrium",
            "Identify as Sinoatrial (SA) Node",
            "Explain pacemaker role due to fastest spontaneous rhythmic depolarization",
        ],
        difficulty="medium",
    )


def _build_16_directional_blood_flow_sequence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Trace the complete, uninterrupted pathway of a red blood cell returning from the capillary beds of the kidneys "
        "as it passes through the heart chambers, lungs, and back out to the cerebral capillary beds of the brain.\n\n"
        "Which sequence lists the anatomical structures in the exact chronological order of blood flow?"
    )
    correct = (
        "Inferior Vena Cava -> Right Atrium -> Tricuspid Valve -> Right Ventricle -> Pulmonary Semilunar Valve -> "
        "Pulmonary Artery -> Lungs (Alveolar Capillaries) -> Pulmonary Veins -> Left Atrium -> Bicuspid Valve -> "
        "Left Ventricle -> Aortic Semilunar Valve -> Aorta -> Carotid Arteries -> Brain Capillaries."
    )
    options = [
        correct,
        "Inferior Vena Cava -> Left Atrium -> Bicuspid Valve -> Left Ventricle -> Pulmonary Artery -> Lungs -> Right Atrium -> Aorta.",
        "Aorta -> Right Ventricle -> Tricuspid Valve -> Right Atrium -> Pulmonary Veins -> Lungs -> Left Ventricle -> Vena Cava.",
        "Superior Vena Cava -> Lungs -> Pulmonary Artery -> Left Atrium -> Right Ventricle -> Aortic Valve -> Body.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="16", archetype="16_directional_blood_flow_sequence",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["directional_blood_flow_sequence_error", "inverting_right_and_left_circulations"],
        hints=[
            "Start with Inferior Vena Cava (from kidney).",
            "Flow goes: Right heart -> Lungs -> Left heart -> Aorta -> Body.",
            "Remember: Right = Tricuspid & Pulmonary; Left = Bicuspid & Aortic.",
        ],
        marks=2,
        worked_solution=(
            "1. Venous return from lower body: Inferior Vena Cava.\n"
            "2. Right heart: Right Atrium -> Tricuspid Valve -> Right Ventricle -> Pulmonary Valve -> Pulmonary Artery.\n"
            "3. Pulmonary transit: Lungs -> Pulmonary Veins.\n"
            "4. Left heart: Left Atrium -> Bicuspid Valve -> Left Ventricle -> Aortic Valve -> Aorta -> Brain."
        ),
        steps=[
            "Trace venous entry via inferior vena cava",
            "Trace right heart transit and pulmonary artery exit",
            "Trace pulmonary gas exchange and pulmonary vein return",
            "Trace left heart transit and systemic aortic ejection",
        ],
        difficulty="medium",
    )


def _build_17_cardiac_cycle_atrial_systole(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Consider **Phase 1 of the Cardiac Cycle: Atrial Systole** (duration ~0.1 seconds).\n\n"
        "Which statement describes the state of the atria, ventricles, and heart valves during this phase, "
        "and what percentage of ventricular filling does atrial systole contribute under resting conditions?"
    )
    correct = (
        "Atria: Contract; Ventricles: Relaxed; AV valves: Open; Semilunar valves: Closed; contributes ~20–30% of ventricular filling."
    )
    options = [
        correct,
        "Atria: Relaxed; Ventricles: Contracting violently; AV valves: Closed; Semilunar valves: Open; contributes 100% of blood.",
        "Both atria and ventricles contract simultaneously; all four valves open fully; zero blood moves.",
        "Atria contract; AV valves snap shut; semilunar valves burst open; blood flows backward into veins.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="17", archetype="17_cardiac_cycle_atrial_systole",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["atrial_systole_mechanics", "atrial_kick_percentage_misconception"],
        hints=[
            "Atrial systole lasts ~0.1 s.",
            "AV valves are open, semilunar valves are closed.",
            "Most ventricular filling (~70–80%) happens passively before atria even contract; atria add the final ~20–30%.",
        ],
        marks=2,
        worked_solution=(
            "1. Chronology: Atrial systole begins following P wave (atrial depolarization).\n"
            "2. Valve configuration: AV valves open, semilunar valves closed.\n"
            "3. Hemodynamics: Tops off ventricles with the final 20–30% of end-diastolic volume (EDV)."
        ),
        steps=[
            "Identify chamber states: atria contract, ventricles in diastole",
            "Identify valve states: AV valves open, semilunars closed",
            "Quantify active filling fraction (~20–30%)",
        ],
        difficulty="medium",
    )


def _build_18_cardiac_cycle_ventricular_systole(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Consider **Phase 2 of the Cardiac Cycle: Ventricular Systole** (duration ~0.3 seconds).\n\n"
        "Explain the sequential mechanical events occurring in the ventricles, including isovolumetric contraction, "
        "valve actions, and ventricular ejection."
    )
    correct = (
        "Ventricles contract from apex upward -> AV valves snap shut (S1 'lub') -> brief isovolumetric contraction -> "
        "semilunar valves forced open to eject stroke volume."
    )
    options = [
        correct,
        "Ventricles relax completely; semilunar valves close; AV valves open; blood flows backwards into liver.",
        "Ventricles contract while AV valves stay wide open; semilunar valves lock shut permanently; blood boils.",
        "Atria contract while ventricles sleep; all four valves disappear; blood flows by diffusion alone.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="18", archetype="18_cardiac_cycle_ventricular_systole",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["ventricular_systole_mechanics", "isovolumetric_contraction_concept"],
        hints=[
            "Ventricular systole lasts ~0.3 s.",
            "First: AV valves snap shut (lub sound S1).",
            "Pressure builds until it exceeds aortic/pulmonary pressure, forcing semilunar valves open for ejection.",
        ],
        marks=2,
        worked_solution=(
            "1. Initiation: QRS depolarization triggers myocyte cross-bridge cycling.\n"
            "2. Pressure rise: Closes AV valves immediately (S1 'lub').\n"
            "3. Isovolumetric phase: Volume unchanged while pressure spikes.\n"
            "4. Rapid ejection: Semilunars open once arterial afterload pressure is exceeded."
        ),
        steps=[
            "Detail onset of ventricular contraction and AV valve closure (S1)",
            "Explain brief isovolumetric contraction phase",
            "Detail semilunar valve opening and stroke volume ejection",
        ],
        difficulty="medium",
    )


def _build_19_cardiac_cycle_general_diastole(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Consider **Phase 3 of the Cardiac Cycle: General Diastole** (duration ~0.4 seconds).\n\n"
        "Which statement accurately describes the pressure dynamics and blood filling mechanics occurring during this resting phase?"
    )
    correct = (
        "All four chambers relax; semilunar valves snap shut (S2 'dub'), while AV valves open passively "
        "for ~70% to 80% of ventricular filling."
    )
    options = [
        correct,
        "All four chambers contract simultaneously under 300 mmHg pressure, forcing semilunar valves into the coronary sinus.",
        "The heart stops beating completely for 5 minutes while the lungs take over pumping blood.",
        "AV valves are locked shut while semilunar valves leak blood into the abdominal cavity.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="19", archetype="19_cardiac_cycle_general_diastole",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["general_diastole_mechanics", "passive_ventricular_filling"],
        hints=[
            "General diastole lasts ~0.4 s (the longest phase).",
            "All chambers are relaxed.",
            "Semilunar valves close (dub sound S2); AV valves open for passive filling.",
        ],
        marks=2,
        worked_solution=(
            "1. Phase duration: ~0.4 s in a standard 0.8 s cardiac cycle (75 bpm).\n"
            "2. Valves: Semilunars snap shut (S2 'dub'); AV valves open.\n"
            "3. Filling: Passive inflow through atria directly into relaxing ventricles accounts for 70–80% of volume."
        ),
        steps=[
            "Identify general relaxation of all 4 chambers",
            "Detail semilunar closure (S2) and passive AV opening",
            "State passive inflow contribution (~70–80%)",
        ],
        difficulty="medium",
    )


def _build_20_heart_sounds_valve_closure_physics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "When listening to a human heartbeat through a stethoscope, a physician hears the rhythmic sounds classically described as **'lub-dub'**.\n\n"
        "What physical and anatomical events produce these two distinct heart sounds ($S_1$ and $S_2$), "
        "and what clinical abnormality is indicated if a whooshing or hissing sound (heart murmur) is heard between them?"
    )
    correct = (
        "1. 'Lub' (S1): Closure of AV valves at ventricular systole; "
        "2. 'Dub' (S2): Closure of Semilunar valves at diastole; "
        "3. Murmur: Turbulent flow from a leaky or narrowed valve."
    )
    options = [
        correct,
        "1. Lub: Contraction of the ribcage bones; 2. Dub: Air rushing into the windpipe; 3. Murmur: Normal breathing sounds.",
        "1. Lub: Opening of the semilunar valves; 2. Dub: Opening of the tricuspid valve; 3. Murmur: High blood sugar.",
        "1. Lub: Blood slamming against the skull; 2. Dub: Muscle cramp in the biceps; 3. Murmur: Stomach digestion.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="20", archetype="20_heart_sounds_valve_closure_physics",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["heart_sounds_valve_closure_physics", "heart_murmur_etiology"],
        hints=[
            "Heart sounds are caused by valve CLOSURE, never valve opening.",
            "Lub (S1) = closure of AV valves (tricuspid + bicuspid).",
            "Dub (S2) = closure of Semilunar valves (aortic + pulmonary).",
            "Murmurs = turbulent backflow from faulty/leaking valves.",
        ],
        marks=2,
        worked_solution=(
            "1. S1 ('lub'): AV valves close as ventricles contract; lower pitch, longer duration.\n"
            "2. S2 ('dub'): Semilunar valves close as ventricles relax; higher pitch, shorter crisper duration.\n"
            "3. Murmur: Turbulence from stenosis (narrowing) or incompetence (regurgitation/leakage)."
        ),
        steps=[
            "Attribute S1 'lub' to AV valve closure",
            "Attribute S2 'dub' to Semilunar valve closure",
            "Identify heart murmur as turbulence from valve incompetence or stenosis",
        ],
        difficulty="easy",
    )


def _build_21_cardiac_conduction_bundle_purkinje(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Trace the complete pathway of the intrinsic electrical conduction system of the heart that coordinates "
        "rhythmic cardiac contraction.\n\n"
        "Which sequence correctly outlines the electrical pathway, and why is the approximately **0.1-second delay** "
        "at the Atrioventricular (AV) node essential for efficient cardiac function?"
    )
    correct = (
        "Pathway: SA node -> AV node -> Bundle of His -> Bundle Branches -> Purkinje fibres. "
        "AV delay (0.1 s): Lets atria finish contracting and emptying into ventricles before systole."
    )
    options = [
        correct,
        "Pathway: Brainstem -> Spinal cord -> Ribs -> Ventricles -> SA node. Delay function: Allows the heart to cool down.",
        "Pathway: Purkinje fibres -> Aorta -> AV node -> SA node. Delay function: Reverses blood flow into the lungs.",
        "Pathway: SA node -> Purkinje fibres -> AV node -> Vena cava. Delay function: Prevents blood from clotting.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="21", archetype="21_cardiac_conduction_bundle_purkinje",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["cardiac_conduction_system_sequence", "av_nodal_delay_significance"],
        hints=[
            "Order: SA node -> AV node -> Bundle of His -> Bundle Branches -> Purkinje fibres.",
            "The 0.1 s AV delay ensures atria finish contracting before ventricles start contracting.",
        ],
        marks=2,
        worked_solution=(
            "1. Pacemaker origin: SA node fires in right atrial wall.\n"
            "2. Atrial spread: Propagates across atria to AV node.\n"
            "3. AV delay: 0.1 s latency allows complete ventricular filling before ventricular excitation.\n"
            "4. Rapid ventricular propagation: Bundle of His -> Bundle branches -> Purkinje arborisation ensures apex-to-base contraction."
        ),
        steps=[
            "Trace electrical sequence: SA node -> AV node -> His bundle -> branches -> Purkinje",
            "Explain physiological necessity of 0.1 s AV node delay for atrial emptying",
        ],
        difficulty="medium",
    )


def _build_22_ecg_waveform_deflections(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    hr = rng.choice([60, 72, 75, 80])

    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 500 220" width="100%" height="220">
  <!-- seed:{seed} -->
  <rect width="500" height="220" fill="#f8fafc" rx="8"/>
  <text x="250" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Standard Electrocardiogram (ECG) Waveform Trace</text>
  
  <!-- ECG Grid Lines -->
  <g stroke="#fecdd3" stroke-width="0.8">
    <line x1="40" y1="60" x2="460" y2="60"/><line x1="40" y1="90" x2="460" y2="90"/>
    <line x1="40" y1="120" x2="460" y2="120"/><line x1="40" y1="150" x2="460" y2="150"/><line x1="40" y1="180" x2="460" y2="180"/>
  </g>

  <!-- Baseline & Trace -->
  <path d="M 40,140 L 90,140 Q 110,110 130,140 L 150,140 L 160,155 L 175,45 L 190,165 L 200,140 L 230,140 Q 260,105 290,140 L 350,140 Q 370,110 390,140 L 410,140" fill="none" stroke="#dc2626" stroke-width="2.5"/>

  <!-- Waveform Labels -->
  <text x="110" y="105" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="bold" fill="#1e293b">P</text>
  <text x="156" y="172" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1e293b">Q</text>
  <text x="175" y="38" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#1e293b">R</text>
  <text x="195" y="180" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1e293b">S</text>
  <text x="260" y="100" text-anchor="middle" font-family="sans-serif" font-size="12" font-weight="bold" fill="#1e293b">T</text>

  <text x="250" y="205" text-anchor="middle" font-family="sans-serif" font-size="11" fill="#475569">Heart Rate = {hr} bpm | Calibration: 25 mm/s, 10 mm/mV</text>
</svg>'''

    prompt = (
        f"Refer to the accompanying vector diagram illustrating a standard **Electrocardiogram (ECG) trace**.\n\n"
        f"Correctly correlate each of the labelled electrical deflections (**P wave**, **QRS complex**, and **T wave**) "
        f"with its corresponding electrophysiological event in the cardiac muscle."
    )
    correct = (
        "P wave: Atrial depolarization; "
        "QRS complex: Ventricular depolarization (masks atrial repolarization); "
        "T wave: Ventricular repolarization."
    )
    options = [
        correct,
        "P wave: Ventricular contraction; QRS complex: Atrial relaxation; T wave: Closure of aortic valve.",
        "P wave: Blood flowing into brain; QRS complex: Heart attack occurring; T wave: Pulse in the wrist.",
        "P wave: Ventricular repolarization; QRS complex: SA node recharging; T wave: Atrial depolarization.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="22", archetype="22_ecg_waveform_deflections",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["ecg_wave_correlation_error", "confusing_depolarization_and_repolarization"],
        hints=[
            "P wave = atrial depolarization.",
            "QRS complex = ventricular depolarization (much larger due to thick ventricular muscle).",
            "T wave = ventricular repolarization.",
        ],
        marks=3,
        worked_solution=(
            "1. P wave: Depolarization of atria initiating atrial systole.\n"
            "2. QRS complex: Rapid depolarization of massive ventricular myocardium.\n"
            "3. T wave: Ventricular repolarization resetting resting membrane potentials for the next cycle."
        ),
        steps=[
            "Correlate P wave with atrial depolarization",
            "Correlate QRS complex with ventricular depolarization",
            "Correlate T wave with ventricular repolarization",
        ],
        difficulty="medium",
    )


def _build_23_autonomic_regulation_of_heart_rate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    scenarios = [
        {
            "state": "High intense aerobic sprinting (fight-or-flight response)",
            "nerve": "Sympathetic cardiac accelerator nerve and hormonal adrenaline release",
            "action": "releases noradrenaline and circulating adrenaline which bind to beta-1 adrenergic receptors on the SA node, increasing permeability to Na+ and Ca2+, elevating heart rate and ventricular contractile force",
        },
        {
            "state": "Deep sleep and resting postprandial state (rest-and-digest response)",
            "nerve": "Parasympathetic vagus nerve (Cranial Nerve X)",
            "action": "releases acetylcholine which binds to muscarinic receptors on the SA node, increasing K+ permeability and hyperpolarizing cardiac cells, decreasing heart rate back to resting levels (~60–75 bpm)",
        },
    ]
    sc = rng.choice(scenarios)

    prompt = (
        f"The autonomic nervous system continually modulates cardiac output to match metabolic demand. "
        f"Consider a subject experiencing **{sc['state']}**.\n\n"
        f"Which division of the autonomic nervous system is active, which neurotransmitter/hormone is secreted, "
        f"and how does it alter cardiac electrophysiology at the Sinoatrial (SA) node?"
    )
    correct = f"Active division: {sc['nerve']}. Physiological action: {sc['action']}."
    distractor_sc = scenarios[1] if sc == scenarios[0] else scenarios[0]
    options = [
        correct,
        f"Active division: {distractor_sc['nerve']}. Physiological action: {distractor_sc['action']}.",
        "Active division: Somatic voluntary motor neurons; action: Person voluntarily commands individual heart cells to stop pumping.",
        "Active division: Enteric nervous system; action: Replaces blood in the heart with stomach acid.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="23", archetype="23_autonomic_regulation_of_heart_rate",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["sympathetic_vs_parasympathetic_cardiac_control", "autonomic_neurotransmitter_actions"],
        hints=[
            "Sympathetic = accelerator (noradrenaline, adrenaline) -> increases heart rate.",
            "Parasympathetic = brake (vagus nerve, acetylcholine) -> decreases heart rate.",
            f"Review the response during {sc['state']}.",
        ],
        marks=2,
        worked_solution=(
            f"1. Physiological state: {sc['state']}.\n"
            f"2. Efferent pathway: {sc['nerve']}.\n"
            f"3. Molecular mechanism: {sc['action']}."
        ),
        steps=[
            f"Identify physiological demand: {sc['state']}",
            f"Identify active autonomic division: {sc['nerve']}",
            f"Detail neurotransmitter receptor action at SA node: {sc['action']}",
        ],
        difficulty="medium",
    )


def _build_24_cardiac_output_and_stroke_volume_math(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    hr = rng.choice([60, 70, 75, 80, 120])
    sv = rng.choice([65, 70, 75, 80])
    co_cm3 = hr * sv
    co_litres = co_cm3 / 1000.0

    prompt = (
        f"A Grade 10 athlete has a resting heart rate of **{hr} beats per minute (bpm)** "
        f"and a resting stroke volume of **{sv} cm³ per beat**.\n\n"
        f"Using the physiological formula $CO = HR \\times SV$, calculate the athlete's **Cardiac Output (CO)** "
        f"in both **cm³/min** and **litres per minute (L/min)**. (Note: $1\\text{{ L}} = 1000\\text{{ cm}}^3$)."
    )
    correct = (
        f"Cardiac Output = {co_cm3} cm³/min and {co_litres:.2f} L/min "
        f"($CO = {hr}\\text{{ bpm}} \\times {sv}\\text{{ cm}}^3/\\text{{beat}} = {co_cm3}\\text{{ cm}}^3/\\text{{min}} = {co_litres:.2f}\\text{{ L/min}}$)"
    )
    distractor_div = round(hr / sv, 2)
    distractor_add = hr + sv
    options = [
        correct,
        f"Cardiac Output = {distractor_div} cm³/min and {distractor_div / 1000:.4f} L/min (Divided heart rate by stroke volume)",
        f"Cardiac Output = {distractor_add} cm³/min and {distractor_add / 1000:.3f} L/min (Added heart rate and stroke volume)",
        f"Cardiac Output = {co_cm3 * 10} cm³/min and {co_litres * 10:.1f} L/min (Applied incorrect conversion factor)",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="24", archetype="24_cardiac_output_and_stroke_volume_math",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["cardiac_output_calculation_error", "unit_conversion_cm3_to_litres"],
        hints=[
            "Cardiac Output = Heart Rate × Stroke Volume.",
            f"{hr} bpm × {sv} cm³/beat = {co_cm3} cm³/min.",
            "Convert cm³ to litres by dividing by 1000.",
        ],
        marks=2,
        worked_solution=(
            f"1. Formula: Cardiac Output (CO) = Heart Rate (HR) × Stroke Volume (SV)\n"
            f"2. Calculation in cm³/min: {hr} × {sv} = {co_cm3} cm³/min\n"
            f"3. Conversion to L/min: {co_cm3} / 1000 = {co_litres:.2f} L/min."
        ),
        steps=[
            "State formula: CO = HR × SV",
            f"Multiply HR by SV: {hr} × {sv} = {co_cm3} cm³/min",
            f"Convert to litres: {co_cm3} / 1000 = {co_litres:.2f} L/min",
        ],
        difficulty="easy",
    )


def _build_25_diagnostic_misconception_cardiac_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    misconceptions = [
        {
            "fallacy": "Arteries always carry oxygenated blood and veins always carry deoxygenated blood",
            "autopsy": "This is false. The biological definition of an artery is a vessel carrying blood AWAY from the heart, while a vein carries blood TOWARDS the heart. The Pulmonary Artery carries deoxygenated blood to the lungs, while the Pulmonary Veins carry oxygenated blood to the heart. Umbilical vessels in the fetus also follow this rule.",
        },
        {
            "fallacy": "The right side of the heart is on the viewer's right when looking at an anatomical diagram",
            "autopsy": "This is false. Anatomical convention always views the heart from the patient's anatomical perspective (in anatomical position). Therefore, the left chambers are on the viewer's right, and the right chambers are on the viewer's left.",
        },
        {
            "fallacy": "Heart valves open and close because the heart muscle pulls them with active nerves",
            "autopsy": "This is false. Heart valves are passive mechanical flaps that open and close strictly in response to hydrostatic fluid pressure gradients between adjacent chambers.",
        },
    ]
    m = rng.choice(misconceptions)

    prompt = (
        f"In Life Sciences examinations on animal transport systems, learners frequently fall prey to classic misconceptions.\n\n"
        f"Consider the common misconception: **\"{m['fallacy']}\"**.\n\n"
        f"Provide the authoritative, scientifically sound autopsy refuting this fallacy."
    )
    correct = m["autopsy"]
    options = [
        correct,
        "The statement is completely true and has no exceptions anywhere in the animal kingdom.",
        "The statement is false because veins do not contain blood, but rather lymphatic air.",
        "The statement is false because the human heart has only one chamber that pumps purple blood.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="25", archetype="25_diagnostic_misconception_cardiac_flow",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["arteries_veins_oxygenation_fallacy", "anatomical_perspective_misconception", "valve_passive_mechanics"],
        hints=[
            f"Focus on the fallacy: {m['fallacy']}.",
            "Remember exceptions like the pulmonary artery and pulmonary vein.",
            "Valves open and close due to pressure differences, not muscular pulling.",
        ],
        marks=2,
        worked_solution=(
            f"1. Misconception examined: {m['fallacy']}.\n"
            f"2. Scientific reality: {m['autopsy']}\n"
            "3. Accurate clinical terminology requires precise physiological definitions."
        ),
        steps=[
            f"Identify flawed assumption: {m['fallacy']}",
            f"Deliver authoritative scientific rebuttal: {m['autopsy']}",
        ],
        difficulty="medium",
    )


BUILDERS_01_25 = {
    "01_open_vs_closed_circulation": _build_01_open_vs_closed_circulation,
    "02_single_vs_double_circulation": _build_02_single_vs_double_circulation,
    "03_pulmonary_vs_systemic_circuits": _build_03_pulmonary_vs_systemic_circuits,
    "04_external_cardiac_anatomy": _build_04_external_cardiac_anatomy,
    "05_cardiac_plate_superior_inferior_venae_cavae": _build_05_cardiac_plate_superior_inferior_venae_cavae,
    "06_cardiac_plate_right_atrium_tricuspid": _build_06_cardiac_plate_right_atrium_tricuspid,
    "07_cardiac_plate_right_ventricle_pulmonary_artery": _build_07_cardiac_plate_right_ventricle_pulmonary_artery,
    "08_cardiac_plate_pulmonary_veins_left_atrium": _build_08_cardiac_plate_pulmonary_veins_left_atrium,
    "09_cardiac_plate_bicuspid_mitral_valve": _build_09_cardiac_plate_bicuspid_mitral_valve,
    "10_cardiac_plate_aorta_systemic_arch": _build_10_cardiac_plate_aorta_systemic_arch,
    "11_cardiac_plate_interventricular_septum": _build_11_cardiac_plate_interventricular_septum,
    "12_cardiac_plate_chordae_tendineae_papillary": _build_12_cardiac_plate_chordae_tendineae_papillary,
    "13_cardiac_plate_semilunar_valves": _build_13_cardiac_plate_semilunar_valves,
    "14_cardiac_plate_myocardial_wall_thickness": _build_14_cardiac_plate_myocardial_wall_thickness,
    "15_cardiac_plate_electrical_nodes_sa_av": _build_15_cardiac_plate_electrical_nodes_sa_av,
    "16_directional_blood_flow_sequence": _build_16_directional_blood_flow_sequence,
    "17_cardiac_cycle_atrial_systole": _build_17_cardiac_cycle_atrial_systole,
    "18_cardiac_cycle_ventricular_systole": _build_18_cardiac_cycle_ventricular_systole,
    "19_cardiac_cycle_general_diastole": _build_19_cardiac_cycle_general_diastole,
    "20_heart_sounds_valve_closure_physics": _build_20_heart_sounds_valve_closure_physics,
    "21_cardiac_conduction_bundle_purkinje": _build_21_cardiac_conduction_bundle_purkinje,
    "22_ecg_waveform_deflections": _build_22_ecg_waveform_deflections,
    "23_autonomic_regulation_of_heart_rate": _build_23_autonomic_regulation_of_heart_rate,
    "24_cardiac_output_and_stroke_volume_math": _build_24_cardiac_output_and_stroke_volume_math,
    "25_diagnostic_misconception_cardiac_flow": _build_25_diagnostic_misconception_cardiac_flow,
}

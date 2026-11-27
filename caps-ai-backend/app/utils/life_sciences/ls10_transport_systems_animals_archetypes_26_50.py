"""Grade 10 Life Sciences: Transport Systems in Animals (Subskills 26-50)

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 2/05. Transport systems in animals.md
- South African National Curriculum Statement Standards for Life Sciences Grade 10

Diagram Policy:
- CAMPBELL_CURATED_PLATE with master="heart" (anchors: caps-ai-backend/app/data/diagram_anchors/heart.json)
- Inline vector SVGs for blood vessel histology, lymphatic drainage, and capillary fluid exchange.

Covers:
26_blood_vessel_histology_tunics
27_arterial_structure_and_pulse_wave
28_vein_structure_and_pocket_valves
29_venous_return_mechanisms
30_capillary_microcirculation_exchange
31_capillary_fluid_exchange_starling
32_tissue_fluid_formation_and_composition
33_lymphatic_system_vessels_and_lacteals
34_lymph_nodes_and_immune_filtration
35_lymph_circulation_and_venous_drainage
36_lymphatic_functions_and_oedema
37_blood_pressure_measurement_sphygmomanometer
38_hypertension_pathophysiology_and_risks
39_atherosclerosis_plaque_progression
40_coronary_artery_disease_and_angina
41_myocardial_infarction_and_cardiac_arrest
42_coronary_angioplasty_and_stents
43_coronary_artery_bypass_graft_cabg
44_artificial_cardiac_pacemakers
45_heart_valve_replacement_surgery
46_heart_transplantation_and_immunosuppression
47_aneurysms_and_stroke_pathology
48_cardiovascular_fitness_and_heart_rate_recovery
49_capstone_hemodynamic_synthesis_rider
50_diagnostic_misconception_circulatory_pathology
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
    raw = f"{seed}_{key}_{index}_salt_ls10_heart_p2"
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


def _build_26_blood_vessel_histology_tunics(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 520 220" width="100%" height="220">
  <!-- seed:{seed} -->
  <rect width="520" height="220" fill="#f8fafc" rx="8"/>
  <text x="260" y="24" text-anchor="middle" font-family="sans-serif" font-size="13" font-weight="bold" fill="#0f172a">Histology of Blood Vessels: Artery vs Vein vs Capillary</text>
  
  <!-- Artery Cross-section -->
  <g transform="translate(90, 115)">
    <circle cx="0" cy="0" r="55" fill="#fee2e2" stroke="#dc2626" stroke-width="8"/>
    <circle cx="0" cy="0" r="35" fill="#fecaca" stroke="#b91c1c" stroke-width="12"/>
    <circle cx="0" cy="0" r="18" fill="#ffffff" stroke="#991b1b" stroke-width="2"/>
    <text x="0" y="75" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#b91c1c">Artery</text>
    <text x="0" y="90" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#475569">Thick muscular wall</text>
  </g>

  <!-- Vein Cross-section -->
  <g transform="translate(260, 115)">
    <ellipse cx="0" cy="0" rx="60" ry="45" fill="#dbeafe" stroke="#2563eb" stroke-width="4"/>
    <ellipse cx="0" cy="0" rx="52" ry="38" fill="#bfdbfe" stroke="#1d4ed8" stroke-width="5"/>
    <ellipse cx="0" cy="0" rx="42" ry="28" fill="#ffffff" stroke="#1e40af" stroke-width="2"/>
    <text x="0" y="75" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#1d4ed8">Vein</text>
    <text x="0" y="90" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#475569">Thin wall, wide lumen</text>
  </g>

  <!-- Capillary Cross-section -->
  <g transform="translate(420, 115)">
    <circle cx="0" cy="0" r="12" fill="#ffffff" stroke="#10b981" stroke-width="2"/>
    <ellipse cx="0" cy="0" rx="8" ry="4" fill="#ef4444"/>
    <text x="0" y="75" text-anchor="middle" font-family="sans-serif" font-size="11" font-weight="bold" fill="#047857">Capillary</text>
    <text x="0" y="90" text-anchor="middle" font-family="sans-serif" font-size="9" fill="#475569">1 cell thick wall</text>
  </g>
</svg>'''

    prompt = (
        "Refer to the accompanying vector diagram illustrating transverse cross-sections of an artery, a vein, and a capillary.\n\n"
        "Identify the three histological layers (tunics) of an arterial wall from inside to outside, "
        "and explain how the structural makeup of the **tunica media** adapts arteries to withstand high pulsatile blood pressure."
    )
    correct = (
        "Layers: Tunica intima, Tunica media, Tunica externa. "
        "Adaptation: Thick elastic tunica media stretches to absorb systolic pressure surges and recoils during diastole."
    )
    options = [
        correct,
        "Layers: Pericardium, Myocardium, Endocardium. Adaptation: Made of cartilage to keep the vessel permanently frozen open.",
        "Layers: Mucosa, Submucosa, Muscularis. Adaptation: Absorbs nutrients directly from the bone marrow.",
        "Layers: Epidermis, Dermis, Hypodermis. Adaptation: Prevents sunburn during intense running.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="26", archetype="26_blood_vessel_histology_tunics",
        prompt=prompt, correct=correct, options=options,
        diagram_spec={"kind": "inline_svg", "svg": svg},
        tags=["blood_vessel_histology_tunics", "tunica_media_elastic_adaptation"],
        hints=[
            "Three tunics: Intima (inner endothelium), Media (smooth muscle + elastic tissue), Externa (collagen).",
            "Arteries have a very thick tunica media to handle high systolic pressure from the left ventricle.",
        ],
        marks=2,
        worked_solution=(
            "1. Three vascular tunics: Tunica intima, Tunica media, Tunica externa.\n"
            "2. Arterial adaptation: Thick tunica media rich in elastic fibers and vascular smooth muscle stretches under systolic peak pressure."
        ),
        steps=[
            "Name three tunics in correct order from lumen outward",
            "Identify smooth muscle and elastic fiber composition of tunica media",
            "Explain elastic stretch-and-recoil mechanism preventing vessel rupture",
        ],
        difficulty="medium",
    )


def _build_27_arterial_structure_and_pulse_wave(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "When placing two fingers over the radial artery at the wrist, a rhythmic throbbing is palpated as the **arterial pulse**.\n\n"
        "Explain the physiological mechanics responsible for generating the arterial pulse wave, and contrast the **lumen diameter** "
        "and **internal pressure** of arteries compared to veins."
    )
    correct = (
        "Generation: Ventricular systole ejects blood into the aorta, creating an elastic arterial expansion wave; "
        "arteries have narrower lumens and much higher pressure (~120/80 mmHg) than wide-lumened veins (~5–10 mmHg)."
    )
    options = [
        correct,
        "Generation: The radial bone vibrates rhythmically against the wrist skin. Arteries have wider lumens and zero pressure.",
        "Generation: Air bubbles in the blood explode every second. Arteries operate under vacuum suction pressure.",
        "Generation: Skeletal muscles in the forearm squeeze veins backwards. Arteries have no elastic tissue.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="27", archetype="27_arterial_structure_and_pulse_wave",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["pulse_wave_generation_physics", "artery_vs_vein_hemodynamics"],
        hints=[
            "The pulse is a wave of pressure expansion traveling along elastic artery walls following left ventricular ejection.",
            "Arteries: narrow lumen, thick wall, high pressure.",
            "Veins: wide lumen, thin wall, low pressure.",
        ],
        marks=2,
        worked_solution=(
            "1. Pulse origin: Systolic pressure wave generated by left ventricular ejection stretching elastic arterial walls.\n"
            "2. Vessel geometry: Arteries have smaller lumen to maintain pressure; veins have larger lumen to reduce resistance.\n"
            "3. Hemodynamic gradient: ~120/80 mmHg in arteries vs ~5–10 mmHg in veins."
        ),
        steps=[
            "Explain pulse wave propagation from ventricular systolic ejection",
            "Contrast arterial narrow lumen with venous wide lumen",
            "Contrast high arterial hydrostatic pressure with low venous pressure",
        ],
        difficulty="easy",
    )


def _build_28_vein_structure_and_pocket_valves(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Veins transport deoxygenated blood from systemic tissues back towards the heart under very low hydrostatic pressure.\n\n"
        "What specialized anatomical structures are present inside veins (especially in the lower limbs) that are absent in arteries, "
        "and how do they prevent the backflow of blood against gravity?"
    )
    correct = (
        "Semilunar pocket valves (folds of tunica intima): forward flow flattens cusps against the wall, "
        "while backflow fills the pockets and seals the lumen."
    )
    options = [
        correct,
        "Muscular sphincters that clamp veins shut permanently when standing up.",
        "Cartilage rings that pump blood upward by contracting every 5 seconds.",
        "Electrical electrodes that zap blood cells to give them kinetic energy.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="28", archetype="28_vein_structure_and_pocket_valves",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["venous_pocket_valves_function", "prevention_of_venous_retrograde_flow"],
        hints=[
            "Veins contain internal semilunar valves (especially in legs).",
            "They are folds of endothelium (tunica intima).",
            "Retrograde flow fills the valve pockets, snapping them shut.",
        ],
        marks=2,
        worked_solution=(
            "1. Anatomical structure: Semilunar venous pocket valves.\n"
            "2. Histological origin: Endothelial folds of tunica intima.\n"
            "3. Biomechanical action: Blood flowing forward flattens cusps; retrograde flow fills pockets, occluding the lumen."
        ),
        steps=[
            "Identify semilunar pocket valves in veins",
            "Detail retrograde cusp filling mechanism",
            "Explain prevention of pooling in lower extremities",
        ],
        difficulty="easy",
    )


def _build_29_venous_return_mechanisms(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    mechanisms = [
        {
            "name": "Skeletal muscle pump",
            "action": "During locomotion (e.g. walking, running), contracting skeletal muscles swell and compress deep veins passing between them, squeezing blood upward toward the heart through one-way semilunar valves.",
            "pathology": "Prolonged motionless standing leads to venous pooling in lower limbs, decreased venous return, diminished cardiac output, and orthostatic syncope (fainting).",
        },
        {
            "name": "Respiratory (thoracoabdominal) pump",
            "action": "During inhalation, the diaphragm descends, increasing intra-abdominal pressure (compressing abdominal veins) while decreasing intrathoracic pressure (expanding thoracic veins and right atrium), creating a pressure gradient that draws blood upwards into the heart.",
            "pathology": "Severe respiratory compromise can impair venous return and reduce stroke volume.",
        },
    ]
    m = rng.choice(mechanisms)

    prompt = (
        f"Because venous blood pressure is extremely low (~5–10 mmHg), the body relies on auxiliary physiological mechanisms "
        f"to return blood from the lower extremities to the heart against gravity. Consider the **{m['name']}**.\n\n"
        f"Describe how this mechanism propels blood toward the right atrium, and state the physiological consequence of its failure."
    )
    correct = f"Mechanism: {m['action']} Clinical consequence: {m['pathology']}"
    distractor_m = mechanisms[1] if m == mechanisms[0] else mechanisms[0]
    options = [
        correct,
        f"Mechanism: {distractor_m['action']} Clinical consequence: {distractor_m['pathology']}",
        "Mechanism: Blood is boiled by muscles and turns into steam that rises upward. Clinical consequence: Lung explosion.",
        "Mechanism: Capillaries suck blood backwards into the toes. Clinical consequence: Heart stops permanently.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="29", archetype="29_venous_return_mechanisms",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["skeletal_muscle_pump_mechanics", "respiratory_pump_mechanics", "orthostatic_syncope_etiology"],
        hints=[
            "Skeletal muscle pump: muscles squeeze veins, valves ensure one-way flow.",
            "Respiratory pump: breathing creates pressure differences between abdomen and chest.",
            f"Review the specific mechanics of the {m['name']}.",
        ],
        marks=2,
        worked_solution=(
            f"1. Auxiliary venous pump: {m['name']}.\n"
            f"2. Physical mechanism: {m['action']}\n"
            f"3. Pathological consequence: {m['pathology']}"
        ),
        steps=[
            f"Identify venous return mechanism: {m['name']}",
            f"Detail physical compression and pressure gradient dynamics: {m['action']}",
            f"State clinical consequence of venous stasis: {m['pathology']}",
        ],
        difficulty="medium",
    )


def _build_30_capillary_microcirculation_exchange(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    diam = 7.5 + (seed % 3) * 0.5
    vel = 0.05 + (seed % 3) * 0.02

    svg = (
        f'<svg viewBox="0 0 700 320" xmlns="http://www.w3.org/2000/svg" width="100%" height="320"><!-- seed:{seed} -->\n'
        f'  <rect width="700" height="320" fill="#F8FAFC" rx="8" />\n'
        f'  <text x="350" y="28" font-family="sans-serif" font-size="14" font-weight="bold" fill="#1E293B" text-anchor="middle">Capillary Microcirculation &amp; Metabolic Solute Exchange</text>\n'
        f'  <rect x="50" y="70" width="600" height="180" fill="#FFFFFF" stroke="#CBD5E1" stroke-width="2" rx="10" />\n'
        f'  <!-- Capillary Endothelial Wall Upper -->\n'
        f'  <rect x="50" y="70" width="600" height="30" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.5" />\n'
        f'  <text x="350" y="90" font-family="sans-serif" font-size="11" font-weight="bold" fill="#92400E" text-anchor="middle">Simple Squamous Endothelium (~0.5 μm wall)</text>\n'
        f'  <!-- Capillary Endothelial Wall Lower -->\n'
        f'  <rect x="50" y="220" width="600" height="30" fill="#FEF3C7" stroke="#F59E0B" stroke-width="1.5" />\n'
        f'  <text x="350" y="240" font-family="sans-serif" font-size="11" font-weight="bold" fill="#92400E" text-anchor="middle">Endothelial Nucleus &amp; Intercellular Slits</text>\n'
        f'  <!-- Capillary Lumen -->\n'
        f'  <rect x="50" y="100" width="600" height="120" fill="#FFF1F2" />\n'
        f'  <!-- RBCs in single file -->\n'
        f'  <ellipse cx="140" cy="160" rx="35" ry="25" fill="#EF4444" stroke="#B91C1C" stroke-width="2" />\n'
        f'  <text x="140" y="164" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">Erythrocyte</text>\n'
        f'  <ellipse cx="280" cy="160" rx="35" ry="25" fill="#EF4444" stroke="#B91C1C" stroke-width="2" />\n'
        f'  <text x="280" y="164" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">RBC</text>\n'
        f'  <ellipse cx="420" cy="160" rx="35" ry="25" fill="#EF4444" stroke="#B91C1C" stroke-width="2" />\n'
        f'  <text x="420" y="164" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">RBC</text>\n'
        f'  <ellipse cx="560" cy="160" rx="35" ry="25" fill="#EF4444" stroke="#B91C1C" stroke-width="2" />\n'
        f'  <text x="560" y="164" font-family="sans-serif" font-size="10" font-weight="bold" fill="#FFFFFF" text-anchor="middle">RBC</text>\n'
        f'  <!-- Annotations -->\n'
        f'  <text x="350" y="125" font-family="sans-serif" font-size="10" font-weight="bold" fill="#DC2626" text-anchor="middle">Narrow Lumen Calibre: ~{diam:.1f} μm (Single-file transit)</text>\n'
        f'  <text x="350" y="200" font-family="sans-serif" font-size="10" font-weight="bold" fill="#2563EB" text-anchor="middle">Slow Microvascular Velocity: ~{vel:.2f} cm/s (Maximal exchange time)</text>\n'
        f'  <text x="350" y="285" font-family="sans-serif" font-size="11" fill="#475569" text-anchor="middle">Surrounding Interstitial Fluid &amp; Somatic Cells</text>\n'
        f'</svg>'
    )

    diag_spec = {
        "kind": "inline_svg",
        "svg": svg,
        "diagram_role": "context",
        "title": "Capillary Microcirculation and Solute Exchange Architecture",
    }

    prompt = (
        "Refer to the capillary microcirculation diagram below illustrating the intimate interface between vascular endothelium and surrounding tissues.\n\n"
        "Which statement accurately describes how the architectural dimensions of the capillary wall and lumen optimize bidirectional solute transport?"
    )
    correct = (
        "A single squamous endothelial cell layer minimizes diffusion distance (~0.5 μm), while a narrow lumen (~7–8 μm) forces erythrocytes into single-file transit to maximize contact surface and transit time."
    )
    options = [
        correct,
        "A stratified cuboidal layer provides hydrostatic resistance against arterial systolic surges without permitting nutrient passage.",
        "A wide multi-layered muscular wall accelerates erythrocyte velocity to prevent adhesion to the tunica intima.",
        "A porous cartilage sheath allows unrestricted plasma filtration while blocking gaseous equilibrium.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="30", archetype="30_capillary_microcirculation_exchange",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["capillary_structural_adaptations", "flow_velocity_vs_cross_sectional_area"],
        hints=[
            "Capillary walls are a single layer of endothelial cells (minimal diffusion distance).",
            "Lumen is ~7–8 μm (single file for red blood cells).",
            "Huge total cross-sectional area causes blood velocity to slow dramatically, allowing time for diffusion.",
        ],
        marks=3,
        worked_solution=(
            "1. Diffusion distance: Single squamous cell layer (~0.5 μm) satisfies Fick's Law of Diffusion.\n"
            "2. Single file flow: Erythrocytes squeeze through, placing haemoglobin directly against capillary membrane.\n"
            "3. Velocity inverse relationship: Velocity = Flow / Area; massive total area yields slowest velocity (<0.1 cm/s)."
        ),
        steps=[
            "Detail single-cell-layer endothelial wall thickness",
            "Detail narrow lumen forcing erythrocyte single file transit",
            "Explain inverse relationship between total cross-sectional area and flow velocity",
        ],
        difficulty="medium",
    )


def _build_31_capillary_fluid_exchange_starling(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    hp_art = 35
    bop = 25
    hp_ven = 15
    net_filt = hp_art - bop
    net_reabs = bop - hp_ven

    prompt = (
        f"At the microcirculatory bed, fluid movement across capillary membranes is governed by **Starling's forces**.\n\n"
        f"At the arterial end: Blood hydrostatic pressure = **{hp_art} mmHg**, Blood colloid oncotic pressure = **{bop} mmHg**.\n"
        f"At the venous end: Blood hydrostatic pressure = **{hp_ven} mmHg**, Blood colloid oncotic pressure = **{bop} mmHg**.\n\n"
        f"Calculate the **net filtration pressure** at the arterial end and the **net reabsorption pressure** at the venous end, "
        f"and describe the physiological fate of the slight excess fluid left behind in the interstitial space."
    )
    correct = (
        f"Arterial end: +{net_filt} mmHg ($HP - COP$); Venous end: +{net_reabs} mmHg ($COP - HP$). "
        "Excess unabsorbed interstitial fluid (~10%) drains into lymphatic capillaries as lymph."
    )
    options = [
        correct,
        f"Arterial end: -{net_filt} mmHg; Venous end: -{net_reabs} mmHg. Excess fluid is evaporated through fingernails.",
        "Arterial end: 0 mmHg; Venous end: 0 mmHg. No fluid ever leaves capillaries under any circumstances.",
        f"Arterial end: +{hp_art + bop} mmHg; Venous end: +{hp_ven + bop} mmHg. Excess fluid causes immediate brain hemorrhage.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="31", archetype="31_capillary_fluid_exchange_starling",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["starling_forces_capillary_exchange", "net_filtration_pressure_calculation", "lymph_formation_origin"],
        hints=[
            f"Arterial net filtration = Hydrostatic ({hp_art}) - Oncotic ({bop}) = +{net_filt} mmHg (fluid pushed out).",
            f"Venous net reabsorption = Oncotic ({bop}) - Hydrostatic ({hp_ven}) = +{net_reabs} mmHg (fluid pulled back in).",
            "Excess unabsorbed fluid enters the lymphatic system.",
        ],
        marks=3,
        worked_solution=(
            f"1. Arterial end: Hydrostatic pressure ({hp_art} mmHg) > Oncotic pressure ({bop} mmHg) -> Net filtration = +{net_filt} mmHg.\n"
            f"2. Venous end: Oncotic pressure ({bop} mmHg) > Hydrostatic pressure ({hp_ven} mmHg) -> Net reabsorption = +{net_reabs} mmHg.\n"
            "3. Fluid balance: Filtration slightly exceeds reabsorption; excess tissue fluid is collected by initial lymphatics."
        ),
        steps=[
            f"Calculate arterial filtration pressure: {hp_art} - {bop} = +{net_filt} mmHg",
            f"Calculate venous reabsorption pressure: {bop} - {hp_ven} = +{net_reabs} mmHg",
            "Identify lymphatic drainage of net excess interstitial fluid",
        ],
        difficulty="hard",
    )


def _build_32_tissue_fluid_formation_and_composition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Tissue fluid (interstitial fluid) directly bathes all living somatic cells in the human body.\n\n"
        "Explain how tissue fluid is formed from blood plasma, and contrast its chemical and cellular composition "
        "with that of circulating whole blood."
    )
    correct = (
        "Formation: Arterial hydrostatic pressure filters plasma water and small solutes out of capillaries. "
        "Composition: Lacks red blood cells, platelets, and large plasma proteins."
    )
    options = [
        correct,
        "Formation: Formed by saliva dripping into tissues. Composition: Pure hydrochloric acid containing teeth.",
        "Formation: Formed by bone marrow leaking. Composition: 100% red blood cells with zero water.",
        "Tissue fluid and whole blood are 100% identical in every component, including red blood cell concentration.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="32", archetype="32_tissue_fluid_formation_and_composition",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["tissue_fluid_formation_filtration", "interstitial_fluid_vs_plasma_composition"],
        hints=[
            "Tissue fluid is filtered blood plasma.",
            "Small molecules pass through: water, glucose, ions, oxygen.",
            "Large components are retained in blood: red blood cells, platelets, large proteins (albumin).",
        ],
        marks=2,
        worked_solution=(
            "1. Filtration mechanism: Ultrafiltration driven by arteriolar hydrostatic pressure.\n"
            "2. Retention: Endothelial junctions block cells (RBCs, platelets) and macromolecular colloids (albumin, globulins).\n"
            "3. Permeate: Aqueous solution of crystalloid nutrients, gases, and metabolites."
        ),
        steps=[
            "Explain ultrafiltration origin of tissue fluid",
            "List small permeating solutes (glucose, amino acids, ions, O2)",
            "Identify excluded macromolecules and cellular elements (RBCs, albumin)",
        ],
        difficulty="medium",
    )


def _build_33_lymphatic_system_vessels_and_lacteals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "The lymphatic system forms an extensive auxiliary drainage network that runs parallel to the venous circulation.\n\n"
        "Describe the unique anatomical structure of **lymphatic capillaries**, and explain the specialized role of "
        "**lacteals** inside the intestinal villi."
    )
    correct = (
        "Lymphatic capillaries: Blind-ending endothelial tubes with one-way flap valves that admit excess tissue fluid. "
        "Lacteals: Specialized villus lymphatics that absorb dietary lipids as milky chyle."
    )
    options = [
        correct,
        "Lymphatic capillaries: Open circular pipes that pump blood directly into the stomach. Lacteals: Digest carbohydrates in the mouth.",
        "Lymphatic capillaries: Rigid metal tubes under 500 mmHg pressure. Lacteals: Produce breast milk during pregnancy.",
        "Lymphatic capillaries: Veins that have lost their walls completely. Lacteals: Absorb pure iron nails from the colon.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="33", archetype="33_lymphatic_system_vessels_and_lacteals",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["lymphatic_capillary_structure", "lacteal_lipid_absorption_chyle"],
        hints=[
            "Lymph capillaries are blind-ended (dead-end tubes), unlike blood capillaries.",
            "They have overlapping endothelial cells that act as one-way flap valves.",
            "Lacteals in intestinal villi absorb fats (forming milky chyle).",
        ],
        marks=2,
        worked_solution=(
            "1. Capillary architecture: Blind-ended with flap-like minivalves opened by interstitial fluid pressure.\n"
            "2. Lacteal specialization: Intestinal villi lacteals absorb digested lipids/chylomicrons too large for blood capillaries."
        ),
        steps=[
            "Describe blind-ending minivalve morphology of lymph capillaries",
            "Identify lacteals in intestinal villi",
            "Explain chylomicron / lipid transport as milky chyle",
        ],
        difficulty="medium",
    )


def _build_34_lymph_nodes_and_immune_filtration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Along the path of lymphatic vessels, lymph passes through hundreds of bean-shaped encapsulated organs termed **lymph nodes** "
        "(clustered in the neck, armpits, and groin).\n\n"
        "Describe the internal histological structure of a lymph node, and explain its two primary immunological functions."
    )
    correct = (
        "Structure: Fibrous capsule enclosing an outer cortex (lymphoid follicles) and inner medulla with sinuses. "
        "Functions: 1. Macrophage filtration of pathogens; 2. Lymphocyte activation and antibody synthesis."
    )
    options = [
        correct,
        "Structure: Solid bone spheres that crush red blood cells. Functions: 1. Making stomach acid; 2. Cooling the brain.",
        "Structure: Hollow air sacks filled with carbon dioxide. Functions: 1. Breathing underwater; 2. Making bile.",
        "Structure: Muscular pumps with four valves. Functions: 1. Pumping lymph at 200 mmHg; 2. Removing oxygen.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="34", archetype="34_lymph_nodes_and_immune_filtration",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["lymph_node_histology", "immune_filtration_and_lymphocyte_activation"],
        hints=[
            "Lymph nodes are clustered in the cervical (neck), axillary (armpit), and inguinal (groin) regions.",
            "Macrophages filter and engulf bacteria/debris.",
            "Lymphocytes (B and T cells) proliferate and produce antibodies.",
        ],
        marks=2,
        worked_solution=(
            "1. Macro/Micro-anatomy: Fibrous capsule, afferent/efferent vessels, cortical germinal centres, medullary cords.\n"
            "2. Phagocytic filtration: Macrophages clear foreign pathogens.\n"
            "3. Adaptive immunity: Antigen presentation triggers clonal expansion of B and T lymphocytes (causing swollen glands during infection)."
        ),
        steps=[
            "Describe lymph node anatomy (capsule, cortex, germinal centres, sinuses)",
            "Detail macrophage phagocytic filtration",
            "Detail lymphocyte activation and antibody synthesis",
        ],
        difficulty="medium",
    )


def _build_35_lymph_circulation_and_venous_drainage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Unlike blood in the cardiovascular system, lymph does not have a central muscular pump like the heart.\n\n"
        "1. What forces propel lymph fluid through the lymphatic vessels?\n"
        "2. Into which major blood vessels does the entire lymphatic volume eventually drain to rejoin systemic venous circulation?"
    )
    correct = (
        "1. Smooth muscle contraction, skeletal muscle compression, respiratory pressure changes, and one-way valves. "
        "2. Drains into the subclavian veins at the base of the neck."
    )
    options = [
        correct,
        "1. High pressure from the left ventricle. 2. Drains directly into the kidneys through the ureters.",
        "1. Peristalsis in the esophagus. 2. Drains into the stomach to produce gastric acid.",
        "1. Solar radiation. 2. Drains out of tear ducts in the eyes.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="35", archetype="35_lymph_circulation_and_venous_drainage",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["lymph_propulsion_mechanisms", "subclavian_vein_lymphatic_drainage"],
        hints=[
            "Lymph propulsion relies on skeletal muscle compression, smooth muscle in vessel walls, and valves.",
            "Lymph re-enters the blood at the subclavian veins near the neck.",
            "Thoracic duct drains ~75% of body; right lymphatic duct drains upper right quadrant.",
        ],
        marks=2,
        worked_solution=(
            "1. Extrinsic propulsion: Skeletal muscle contraction, respiratory pump, pulsatile arterial neighbor compression.\n"
            "2. Intrinsic propulsion: Lymphangion smooth muscle peristalsis and semilunar valves.\n"
            "3. Venous re-entry: Thoracic duct and right lymphatic duct empty into subclavian veins."
        ),
        steps=[
            "Identify passive and active forces driving lymph flow",
            "Name the two terminal ducts (Thoracic duct and Right lymphatic duct)",
            "Identify venous drainage terminus: Subclavian veins at base of neck",
        ],
        difficulty="medium",
    )


def _build_36_lymphatic_functions_and_oedema(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "State the **three primary biological functions** of the human lymphatic system, "
        "and explain the pathophysiological cause of **oedema (tissue swelling)** when lymphatic vessels become blocked or surgically removed."
    )
    correct = (
        "Functions: 1. Fluid homeostasis; 2. Lipid absorption via lacteals; 3. Immune defense. "
        "Oedema: Obstruction of lymphatic drainage traps excess fluid in interstitial spaces, causing tissue swelling."
    )
    options = [
        correct,
        "Functions: 1. Pumping air; 2. Storing bile; 3. Making bones. Oedema: Caused by drinking pure water.",
        "Functions: 1. Making hair; 2. Digesting starch; 3. Smelling flowers. Oedema: Caused by cold weather.",
        "Functions: 1. Breaking down urea; 2. Making adrenaline; 3. Cooling legs. Oedema: Caused by running too fast.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="36", archetype="36_lymphatic_functions_and_oedema",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["three_lymphatic_functions", "oedema_lymphedema_etiology"],
        hints=[
            "Three functions: fluid balance, fat absorption (lacteals), and immune defense (nodes).",
            "Blocked lymphatic drainage leads to fluid accumulation in tissues, termed oedema (or lymphedema).",
        ],
        marks=2,
        worked_solution=(
            "1. Three cardinal roles: Fluid return (homeostasis), lipid transport (chyle in lacteals), adaptive immunity (lymphocytes in nodes).\n"
            "2. Oedema pathology: Disruption of lymphatic return leaves net ultrafiltered fluid trapped in interstitial spaces."
        ),
        steps=[
            "State three primary lymphatic functions",
            "Explain interstitial fluid accumulation upon lymphatic obstruction (oedema)",
        ],
        difficulty="medium",
    )


def _build_37_blood_pressure_measurement_sphygmomanometer(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sys_val = rng.choice([115, 120, 125, 130])
    dia_val = rng.choice([75, 80, 85])
    pulse_p = sys_val - dia_val

    prompt = (
        f"A nurse measures a patient's arterial blood pressure using an inflatable cuff (**sphygmomanometer**) and a stethoscope over the brachial artery.\n"
        f"The gauge reads **{sys_val}/{dia_val} mmHg**.\n\n"
        f"1. Explain what physiological events correspond to the **systolic pressure ({sys_val} mmHg)** and the **diastolic pressure ({dia_val} mmHg)**.\n"
        f"2. Calculate the patient's **pulse pressure**."
    )
    correct = (
        f"1. Systolic ({sys_val} mmHg): peak pressure during ventricular systole; "
        f"Diastolic ({dia_val} mmHg): baseline pressure during ventricular diastole. "
        f"2. Pulse Pressure = {pulse_p} mmHg."
    )
    distractor_pp = sys_val + dia_val
    options = [
        correct,
        f"1. Systolic: Pressure in lungs; Diastolic: Pressure in stomach; 2. Pulse Pressure = {distractor_pp} mmHg (Added values).",
        f"1. Systolic: Minimum resting pressure; Diastolic: Maximum peak pressure; 2. Pulse Pressure = {sys_val} mmHg.",
        "1. Systolic: Pressure of oxygen; Diastolic: Pressure of carbon dioxide; 2. Pulse Pressure = 0 mmHg.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="37", archetype="37_blood_pressure_measurement_sphygmomanometer",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["sphygmomanometer_measurement_principles", "systolic_diastolic_korotkoff_sounds", "pulse_pressure_math"],
        hints=[
            "Systolic = peak pressure during ventricular contraction (first Korotkoff sound).",
            "Diastolic = baseline pressure during ventricular relaxation (sound disappears).",
            f"Pulse Pressure = Systolic - Diastolic = {sys_val} - {dia_val} = {pulse_p} mmHg.",
        ],
        marks=2,
        worked_solution=(
            f"1. Systolic ({sys_val} mmHg): Maximum ejection pressure in brachial artery during ventricular systole.\n"
            f"2. Diastolic ({dia_val} mmHg): Minimum baseline vascular tone during ventricular general diastole.\n"
            f"3. Pulse pressure: Systolic - Diastolic = {sys_val} - {dia_val} = {pulse_p} mmHg."
        ),
        steps=[
            "Define systolic pressure and correlate with first Korotkoff sound",
            "Define diastolic pressure and correlate with cessation of sound",
            f"Calculate pulse pressure: {sys_val} - {dia_val} = {pulse_p} mmHg",
        ],
        difficulty="medium",
    )


def _build_38_hypertension_pathophysiology_and_risks(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Hypertension (chronically elevated arterial blood pressure) is commonly referred to in clinical medicine as the **'silent killer'**.\n\n"
        "1. What resting blood pressure threshold defines clinical stage 1 hypertension in an adult?\n"
        "2. Why is hypertension called the 'silent killer'?\n"
        "3. List **three target organs** that suffer irreversible damage from chronic untreated hypertension."
    )
    correct = (
        "1. Threshold: >= 140/90 mmHg. "
        "2. 'Silent killer': Asymptomatic for years while damaging arteries. "
        "3. Target organs: Heart, Brain, and Kidneys."
    )
    options = [
        correct,
        "1. Threshold: 80/40 mmHg; 2. Silent killer: Because it causes immediate muteness; 3. Target organs: Fingernails, hair, toenails.",
        "1. Threshold: 250/180 mmHg; 2. Silent killer: Because patients stop snoring; 3. Target organs: Teeth, cartilage, vocal cords.",
        "1. Threshold: 100/60 mmHg; 2. Silent killer: Because it only affects assassins; 3. Target organs: Appendix, earlobe, tongue.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="38", archetype="38_hypertension_pathophysiology_and_risks",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["hypertension_clinical_threshold", "silent_killer_pathophysiology", "target_organ_damage"],
        hints=[
            "Hypertension threshold is >= 140/90 mmHg.",
            "It is asymptomatic for years ('silent killer').",
            "Primary target organs damaged: heart, brain, kidneys, eyes.",
        ],
        marks=2,
        worked_solution=(
            "1. Clinical diagnosis: Persistent resting BP >= 140/90 mmHg.\n"
            "2. Asymptomatic nature: High pressure damages arterial endothelium silently without causing pain.\n"
            "3. End-organ sequelae: Cardiomegaly/heart failure, cerebrovascular stroke, glomerulosclerosis/kidney failure."
        ),
        steps=[
            "State clinical hypertension diagnostic threshold (>= 140/90 mmHg)",
            "Explain asymptomatic 'silent killer' concept",
            "Identify target organs damaged: heart, brain, kidneys, eyes",
        ],
        difficulty="easy",
    )


def _build_39_atherosclerosis_plaque_progression(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "**Atherosclerosis** is a progressive inflammatory cardiovascular disease affecting large and medium-sized arteries.\n\n"
        "Outline the chronological stages of atherosclerotic plaque (atheroma) development, and explain how it compromises blood flow."
    )
    correct = (
        "1. Endothelial injury; 2. LDL cholesterol infiltration and oxidation; "
        "3. Macrophages form foam cells; 4. Fibrous plaque cap forms; "
        "5. Calcification narrows the lumen and increases resistance."
    )
    options = [
        correct,
        "1. Blood turns into bone; 2. The heart stops completely; 3. Veins swell into balloons; 4. Blood leaves the body through pores.",
        "1. White blood cells eat all red blood cells; 2. Capillaries dissolve; 3. Blood pressure drops to zero.",
        "1. Heart valves fall off; 2. Arteries become veins; 3. Hemolymph replaces blood completely.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="39", archetype="39_atherosclerosis_plaque_progression",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["atherosclerosis_pathogenesis", "ldl_foam_cell_formation", "fibrous_cap_calcification"],
        hints=[
            "Atherosclerosis begins with endothelial damage.",
            "LDL cholesterol enters the intima and is engulfed by macrophages, forming foam cells.",
            "A fibrous plaque forms, calcifies, and narrows the arterial lumen.",
        ],
        marks=2,
        worked_solution=(
            "1. Endothelial damage -> 2. LDL oxidation in subendothelial intima -> 3. Macrophage phagocytosis yielding foam cells -> "
            "4. Smooth muscle migration forming fibrous cap -> 5. Calcification, stenosis, and plaque vulnerability."
        ),
        steps=[
            "Identify initial endothelial injury trigger",
            "Detail LDL subendothelial penetration and foam cell formation",
            "Explain fibrous cap maturation, lumen stenosis, and calcification",
        ],
        difficulty="medium",
    )


def _build_40_coronary_artery_disease_and_angina(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["aorta", "left_ventricle", "pulmonary_artery", "right_atrium"]
    diag_spec, target_pin = _build_heart_plate_spec("aorta", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"Right at the base of the massive vessel indicated by **Pin {target_pin}**, the left and right **coronary arteries** branch off.\n"
        f"Explain what happens physiologically when atherosclerotic plaques narrow these coronary arteries by >70%, "
        f"and define the clinical condition known as **angina pectoris**."
    )
    correct = (
        "Vessel: Aorta. Pathophysiology: Coronary stenosis causes myocardial ischemia during exertion, "
        "producing crushing chest pain (angina pectoris) from lactic acid buildup."
    )
    options = [
        correct,
        f"Vessel: Aorta. Pathophysiology: Angina pectoris is a fungal infection of the heart valves that turns blood yellow.",
        f"Vessel: Pulmonary Artery. Pathophysiology: Narrowing causes oxygen to rush into the liver, causing hiccups.",
        f"Vessel: Vena Cava. Pathophysiology: Angina pectoris occurs when the heart permanently rotates 180 degrees.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="40", archetype="40_coronary_artery_disease_and_angina",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["coronary_circulation_origin_aorta", "myocardial_ischemia_mechanism", "angina_pectoris_pathology"],
        hints=[
            f"Pin {target_pin} points to the aorta, from which coronary arteries branch.",
            "Narrowed coronary arteries cause myocardial ischemia (oxygen deficit).",
            "Angina pectoris is the resulting crushing chest pain during exertion.",
        ],
        marks=2,
        worked_solution=(
            f"1. Vessel identified: Aorta (Pin {target_pin}); coronary arteries branch from aortic sinuses.\n"
            "2. Ischemic cascade: Reduced lumen diameter restricts coronary perfusion.\n"
            "3. Angina pectoris: Exertional chest pain caused by myocardial hypoxia and lactic acid accumulation."
        ),
        steps=[
            f"Locate Pin {target_pin} as aorta giving rise to coronary arteries",
            "Detail myocardial ischemia from coronary stenosis",
            "Define angina pectoris as transient hypoxia-induced chest pain",
        ],
        difficulty="medium",
    )


def _build_41_myocardial_infarction_and_cardiac_arrest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In clinical cardiology, a **heart attack (Myocardial Infarction / MI)** and **sudden cardiac arrest** "
        "are often confused by the public, but represent fundamentally different medical emergencies.\n\n"
        "Contrast the underlying pathophysiology, symptoms, and immediate emergency interventions for these two conditions."
    )
    correct = (
        "1. Heart attack (MI): Blocked coronary artery kills heart muscle; patient is usually conscious with chest pain (reperfusion therapy). "
        "2. Cardiac arrest: Fatal electrical arrhythmia stops heartbeat; instant collapse (CPR + AED)."
    )
    options = [
        correct,
        "Heart attack: The heart explodes like a balloon; Cardiac arrest: The heart shrinks to the size of a pea. Both treated with cough syrup.",
        "Heart attack and cardiac arrest are 100% identical terms referring to stomach cramps after eating dinner.",
        "Heart attack: Electrical fault in brain; Cardiac arrest: Air bubble in ear. Both treated by drinking cold water.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="41", archetype="41_myocardial_infarction_and_cardiac_arrest",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["myocardial_infarction_vs_cardiac_arrest", "coronary_thrombosis_pathology", "aed_defibrillation_concept"],
        hints=[
            "Heart attack = plumbing problem (blocked coronary artery causing muscle death). Patient is usually conscious with chest pain.",
            "Cardiac arrest = electrical problem (fatal arrhythmia, heart stops pumping). Patient collapses unconscious immediately; requires CPR + AED.",
        ],
        marks=2,
        worked_solution=(
            "1. Myocardial Infarction: Thrombotic coronary occlusion -> ischemic necrosis of myocardium ('plumbing failure').\n"
            "2. Cardiac Arrest: Abrupt cessation of cardiac pump function triggered by ventricular fibrillation/asystole ('electrical failure').\n"
            "3. Emergency management: MI requires reperfusion therapy; cardiac arrest mandates instant CPR and defibrillation."
        ),
        steps=[
            "Differentiate MI (coronary occlusion) from cardiac arrest (electrical arrhythmia)",
            "Compare conscious presentation vs immediate collapse and cessation of breathing",
            "Detail emergency treatments: reperfusion vs CPR/AED defibrillation",
        ],
        difficulty="medium",
    )


def _build_42_coronary_angioplasty_and_stents(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A patient diagnosed with severe coronary artery stenosis undergoes **percutaneous coronary intervention (angioplasty)**.\n\n"
        "Describe the surgical procedure of balloon angioplasty and stent placement, and explain the function of "
        "**drug-eluting stents (DES)** compared to bare-metal stents."
    )
    correct = (
        "Procedure: A balloon catheter compresses the plaque and expands a wire mesh stent to keep the lumen open. "
        "Drug-eluting stents: Release medication to prevent smooth muscle regrowth (restenosis)."
    )
    options = [
        correct,
        "Procedure: The surgeon cuts open the heart and removes all four chambers, replacing them with a plastic pump. Stents: Filter water.",
        "Procedure: A needle injects acid into the coronary artery to dissolve the entire blood vessel. Stents: Absorb blood clots.",
        "Procedure: The patient swallows a magnet that pulls the chest open from the outside. Stents: Generate electricity.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="42", archetype="42_coronary_angioplasty_and_stents",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["coronary_angioplasty_procedure", "stent_placement_mechanics", "drug_eluting_stents_restenosis"],
        hints=[
            "Angioplasty uses a balloon catheter to widen blocked coronary arteries.",
            "A stent is an expandable metal mesh tube left in place to keep the lumen open.",
            "Drug-eluting stents release medication to prevent scar tissue regrowth (restenosis).",
        ],
        marks=2,
        worked_solution=(
            "1. Catheterization: Vascular access via femoral or radial artery guided by fluoroscopy.\n"
            "2. Balloon inflation: Compresses atheromatous plaque and expands metal stent.\n"
            "3. Drug-eluting technology: Cytostatic drugs (e.g. sirolimus, paclitaxel) inhibit neointimal hyperplasia."
        ),
        steps=[
            "Detail catheter balloon navigation and plaque compression",
            "Explain stent scaffolding function maintaining lumen patency",
            "Explain drug-eluting action preventing restenosis",
        ],
        difficulty="medium",
    )


def _build_43_coronary_artery_bypass_graft_cabg(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    vessels = [
        {"donor": "Great saphenous vein from the leg", "location": "harvested from medial thigh/calf and reversed so valves do not block flow"},
        {"donor": "Internal thoracic (mammary) artery from the chest wall", "location": "mobilized directly from inner chest wall with excellent long-term patency"},
    ]
    v = rng.choice(vessels)

    prompt = (
        "When coronary arteries have multiple complex calcified blockages unsuitable for angioplasty, "
        "a patient undergoes **Coronary Artery Bypass Graft (CABG)** surgery.\n\n"
        "Explain how a bypass graft restores myocardial perfusion, and identify the donor vessel utilized: **{v['donor']}**."
    )
    correct = (
        f"Principle: Creates a vascular detour around the blocked coronary artery. "
        f"Donor vessel: {v['donor']}, anastomosed from the aorta to distal to the blockage."
    )
    options = [
        correct,
        "Principle: The heart is removed and attached directly to the stomach. Donor vessel: The umbilical cord of a shark.",
        "Principle: All blood is diverted away from the heart permanently so the heart never has to pump again.",
        "Principle: The surgeon replaces the aorta with an artificial plastic hose connected to an external battery.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="43", archetype="43_coronary_artery_bypass_graft_cabg",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["cabg_bypass_surgical_principle", "donor_graft_vessels_saphenous_mammary"],
        hints=[
            "CABG = Coronary Artery Bypass Graft.",
            "It creates a detour around blocked arteries using healthy blood vessels from the patient's own body.",
            "Common donor vessels: great saphenous vein from leg or internal mammary artery from chest.",
        ],
        marks=2,
        worked_solution=(
            f"1. Surgical principle: Detour bypassing atherosclerotic stenosis.\n"
            f"2. Graft vessel: {v['donor']} ({v['location']}).\n"
            "3. Anastomosis: Proximal connection to ascending aorta; distal connection to coronary artery past the lesion."
        ),
        steps=[
            "Explain bypass concept restoring flow distal to stenosis",
            f"Identify autologous donor vessel: {v['donor']}",
            "Detail aortic to distal coronary anastomosis",
        ],
        difficulty="medium",
    )


def _build_44_artificial_cardiac_pacemakers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    conditions = [
        {"name": "Sick Sinus Syndrome", "issue": "the natural SA node pacemaker fires too slowly (severe bradycardia) or irregularly"},
        {"name": "Complete Heart Block (Third-Degree AV Block)", "issue": "electrical impulses from atria cannot pass through damaged AV node to ventricles"},
    ]
    cond = rng.choice(conditions)

    prompt = (
        f"A patient is diagnosed with **{cond['name']}**, wherein {cond['issue']}.\n\n"
        f"Describe the structure and operation of an **artificial electronic cardiac pacemaker**, "
        f"and explain how it restores hemodynamic stability."
    )
    correct = (
        "Structure: Subclavicular pulse generator with insulated leads threaded via the subclavian vein into heart chambers. "
        "Operation: Senses rhythm and emits timed electrical impulses when natural pacing fails."
    )
    options = [
        correct,
        "Structure: A large mechanical crank attached to the patient's elbow that must be wound up by hand every 10 minutes.",
        "Structure: A plastic jar in the stomach that pumps air into the vena cava to speed up blood flow.",
        "Structure: A radioactive rod inserted into the brain that commands the lungs to take over heart pumping.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="44", archetype="44_artificial_cardiac_pacemakers",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["artificial_pacemaker_structure", "demand_pacing_electrophysiology", "heart_block_indication"],
        hints=[
            "Artificial pacemakers are implanted under the collarbone (clavicle).",
            "Lead wires pass through the subclavian vein into the heart chambers.",
            "They deliver electrical impulses when the natural SA or AV node fails.",
        ],
        marks=2,
        worked_solution=(
            f"1. Clinical indication: {cond['name']} ({cond['issue']}).\n"
            "2. Device architecture: Subclavicular pulse generator + transvenous intracardiac endocardial leads.\n"
            "3. Electrophysiological action: Senses rhythm and delivers artificial action potentials to maintain heart rate."
        ),
        steps=[
            f"Identify clinical indication: {cond['name']}",
            "Describe pulse generator and transvenous lead architecture",
            "Explain demand electrical pacing maintaining hemodynamic stability",
        ],
        difficulty="medium",
    )


def _build_45_heart_valve_replacement_surgery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    selected = ["bicuspid_valve", "left_ventricle", "left_atrium", "aorta"]
    diag_spec, target_pin = _build_heart_plate_spec("bicuspid_valve", selected, seed)

    prompt = (
        f"Refer to the accompanying anatomical plate of the human heart.\n\n"
        f"The valve indicated by **Pin {target_pin}** has become severely stenosed due to rheumatic heart disease.\n"
        f"Compare the two primary types of prosthetic replacement valves: **Mechanical valves** vs **Biological (tissue) valves**,\n"
        f"focusing on durability and requirement for lifelong anticoagulant medication."
    )
    correct = (
        "Valve: Bicuspid (Mitral) Valve. Mechanical valves last a lifetime but require lifelong warfarin anticoagulation; "
        "Biological valves need no warfarin but wear out in 10–15 years."
    )
    options = [
        correct,
        f"Valve: Bicuspid Valve. Mechanical valves dissolve in blood after 1 week; Biological valves are made of plastic and never wear out.",
        f"Valve: Tricuspid Valve. Mechanical valves require no medicine; Biological valves cause instant kidney failure.",
        f"Valve: Pulmonary Valve. Both types of valves must be removed every month for cleaning in soap.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="45", archetype="45_heart_valve_replacement_surgery",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=diag_spec,
        tags=["mitral_valve_replacement", "mechanical_vs_biological_prosthetic_valves", "warfarin_anticoagulation_requirement"],
        hints=[
            f"Pin {target_pin} identifies the Bicuspid (Mitral) valve.",
            "Mechanical valves: last a lifetime, but require lifelong blood-thinners (warfarin).",
            "Biological valves (pig/cow): no blood-thinners needed, but wear out in 10–15 years.",
        ],
        marks=2,
        worked_solution=(
            f"1. Target valve: Bicuspid (Mitral) valve (Pin {target_pin}).\n"
            "2. Mechanical prostheses: Pyrolytic carbon, high durability (20+ yrs), thrombogenic -> lifelong anticoagulation (warfarin).\n"
            "3. Bioprosthetic tissue: Porcine/bovine origin, physiological flow, no warfarin, structural degeneration in ~12–15 yrs."
        ),
        steps=[
            f"Identify Pin {target_pin} as Bicuspid (Mitral) valve",
            "Contrast mechanical valve durability with lifelong warfarin requirement",
            "Contrast biological valve natural flow with limited 10–15 year lifespan",
        ],
        difficulty="medium",
    )


def _build_46_heart_transplantation_and_immunosuppression(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In 1967, South African cardiac surgeon **Dr. Christiaan Barnard** performed the world's first successful human-to-human "
        "heart transplant at Groote Schuur Hospital in Cape Town.\n\n"
        "Explain the immunological challenge of **allograft organ rejection** following heart transplantation, "
        "and describe how modern **immunosuppressive drug therapy** (such as cyclosporine) prevents rejection while introducing new health risks."
    )
    correct = (
        "Organ rejection: Recipient T-cells attack foreign donor HLA/MHC antigens. "
        "Immunosuppression (cyclosporine) blocks T-cell activation but increases vulnerability to opportunistic infections."
    )
    options = [
        correct,
        "Organ rejection: The donor heart rejects the patient's blood because the blood smells different. Treated with antibiotics.",
        "Organ rejection: The heart falls off its blood vessels because stitches dissolve in water. Treated with superglue.",
        "Organ rejection occurs only if donor and recipient speak different languages. Immunosuppression is completely harmless with zero side effects.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="46", archetype="46_heart_transplantation_and_immunosuppression",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["christiaan_barnard_heart_transplant", "allograft_rejection_immunology", "immunosuppression_risks_cyclosporine"],
        hints=[
            "First heart transplant: Dr. Christiaan Barnard, Groote Schuur Hospital, Cape Town, 1967.",
            "Rejection: Recipient T-cells recognize donor HLA/MHC antigens as foreign.",
            "Immunosuppressive drugs (cyclosporine) prevent rejection but increase vulnerability to infections.",
        ],
        marks=2,
        worked_solution=(
            "1. Historical heritage: First human heart transplant by Dr. Christiaan Barnard (Cape Town, 1967).\n"
            "2. Rejection immunology: T-cell mediated cytotoxicity against foreign donor MHC/HLA surface glycoproteins.\n"
            "3. Pharmacological immunosuppression: Calcineurin inhibitors (cyclosporine/tacrolimus) suppress T-cell activation; increases opportunistic infection risk."
        ),
        steps=[
            "Acknowledge historical breakthrough in Cape Town (1967)",
            "Explain T-lymphocyte allograft rejection against foreign MHC/HLA antigens",
            "Detail immunosuppressive drug action and opportunistic infection trade-off",
        ],
        difficulty="medium",
    )


def _build_47_aneurysms_and_stroke_pathology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Cardiovascular diseases can produce acute vascular catastrophes in the brain and major arteries.\n\n"
        "1. Define an **aneurysm**, explain how chronic hypertension contributes to its formation, and state the danger of rupture.\n"
        "2. Distinguish an **ischemic stroke** from a **hemorrhagic stroke**."
    )
    correct = (
        "1. Aneurysm: Ballooning of a weakened arterial wall (hypertension degrades tunica media; rupture causes fatal hemorrhage). "
        "2. Ischemic stroke: Clot blocks cerebral artery; Hemorrhagic stroke: Vessel ruptures into brain."
    )
    options = [
        correct,
        "1. Aneurysm: A bone growing inside an artery; 2. Ischemic stroke: Sleeping with open eyes; Hemorrhagic stroke: Bleeding from fingernails.",
        "1. Aneurysm: A harmless muscle spasm; 2. Ischemic stroke: High blood pressure in legs; Hemorrhagic stroke: Loss of memory.",
        "1. Aneurysm: Air bubble in the lungs; 2. Both strokes are identical and caused by tooth decay.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="47", archetype="47_aneurysms_and_stroke_pathology",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["aneurysm_pathology_and_rupture", "ischemic_vs_hemorrhagic_stroke"],
        hints=[
            "Aneurysm = ballooning/dilation of a weakened arterial wall.",
            "Ischemic stroke = blood clot blocks brain blood vessel (no oxygen).",
            "Hemorrhagic stroke = blood vessel ruptures and bleeds into brain tissue.",
        ],
        marks=2,
        worked_solution=(
            "1. Aneurysm: Localized wall dilation from degraded tunica media; fatal if ruptured.\n"
            "2. Ischemic stroke: Thrombotic or embolic vascular occlusion depriving neurons of ATP.\n"
            "3. Hemorrhagic stroke: Vascular rupture causing intracerebral hemorrhage and mass effect."
        ),
        steps=[
            "Define arterial aneurysm and explain hypertensive wall degradation",
            "Distinguish ischemic stroke (thrombotic blockage)",
            "Distinguish hemorrhagic stroke (vascular rupture and bleeding)",
        ],
        difficulty="medium",
    )


def _build_48_cardiovascular_fitness_and_heart_rate_recovery(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rest_athlete = 50
    rest_unfit = 78
    peak = 160
    rec_athlete = 2
    rec_unfit = 8

    prompt = (
        f"A Life Sciences class investigates cardiovascular fitness in two learners: an endurance athlete and an untrained individual.\n"
        f"• Athlete: Resting HR = **{rest_athlete} bpm**; Peak exercise HR = **{peak} bpm**; Time to return to resting HR = **{rec_athlete} minutes**.\n"
        f"• Untrained: Resting HR = **{rest_unfit} bpm**; Peak exercise HR = **{peak} bpm**; Time to return to resting HR = **{rec_unfit} minutes**.\n\n"
        f"Explain why the endurance athlete has a lower resting heart rate (athlete's bradycardia) and recovers significantly faster following exercise."
    )
    correct = (
        f"Training increases Stroke Volume (SV), so $CO = HR \\times SV$ is met at a lower resting HR ({rest_athlete} bpm). "
        f"Faster recovery ({rec_athlete} min) reflects superior oxygen debt clearance and vagal tone."
    )
    options = [
        correct,
        "The athlete's heart is damaged and beating too slowly because exercise destroys heart cells; the untrained person is healthier.",
        "The athlete has fewer blood vessels, so blood doesn't have to travel as far; recovery time is zero because athletes don't produce lactic acid.",
        "Heart rate has zero relationship to exercise or fitness; the differences are completely random measuring errors.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="48", archetype="48_cardiovascular_fitness_and_heart_rate_recovery",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["cardiovascular_fitness_adaptations", "athletes_bradycardia_stroke_volume", "heart_rate_recovery_kinetics"],
        hints=[
            "Training strengthens the heart muscle and increases Stroke Volume (SV).",
            "Since CO = HR × SV, a higher SV means a lower resting HR can deliver the required blood.",
            "Fit individuals clear lactic acid faster and their autonomic nervous system resets HR more rapidly.",
        ],
        marks=2,
        worked_solution=(
            f"1. Cardiac adaptation: Exercise increases left ventricular end-diastolic volume and contractility -> elevated SV.\n"
            f"2. Formula linkage: CO = HR × SV. Higher SV necessitates lower resting HR ({rest_athlete} bpm vs {rest_unfit} bpm).\n"
            f"3. Recovery kinetics: Rapid vagal reactivation and efficient myoglobin/glycogen replenishment return HR to baseline in {rec_athlete} min."
        ),
        steps=[
            "Correlate athletic training with increased stroke volume",
            "Apply CO = HR × SV to explain resting bradycardia",
            "Explain rapid recovery via superior oxygen debt clearance and vagal tone",
        ],
        difficulty="medium",
    )


def _build_49_capstone_hemodynamic_synthesis_rider(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A 62-year-old patient presents to the clinic with persistent shortness of breath (dyspnoea), swollen ankles (peripheral oedema), "
        "and severe fatigue. Clinical examination reveals:\n"
        "• Blood Pressure: 165/102 mmHg\n"
        "• Auscultation: A prominent systolic heart murmur loudest over the apex (5th left intercostal space)\n"
        "• ECG: Left ventricular hypertrophy with inverted T waves\n"
        "• Chest X-ray: Cardiomegaly (enlarged heart) and pulmonary vascular congestion\n\n"
        "Synthesize these clinical findings: Which heart valve is defective, what hemodynamic failure has occurred, "
        "and what is the sequence of events leading from hypertension to pulmonary congestion and ankle oedema?"
    )
    correct = (
        "Defective valve: Bicuspid (Mitral) Valve regurgitation. "
        "Hypertension -> LV dilation stretches mitral ring -> pulmonary congestion (dyspnoea) -> right heart backup -> ankle oedema."
    )
    options = [
        correct,
        "Defective valve: Tricuspid valve; the patient swallowed too much chewing gum which lodged in the aorta, turning the blood green.",
        "Defective valve: Pulmonary valve; the patient has lung cancer that dissolved the right ventricle.",
        "The patient is completely healthy with zero abnormalities; swollen ankles are a natural sign of youthful vitality.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="49", archetype="49_capstone_hemodynamic_synthesis_rider",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["capstone_hemodynamic_synthesis", "mitral_regurgitation_congestive_heart_failure", "pulmonary_and_peripheral_oedema_cascade"],
        hints=[
            "Apical systolic murmur = Mitral (bicuspid) valve regurgitation.",
            "Hypertension causes left ventricular hypertrophy.",
            "Left heart backpressure causes pulmonary congestion (dyspnoea).",
            "Right heart backpressure causes peripheral systemic venous pooling (ankle oedema).",
        ],
        marks=3,
        worked_solution=(
            "1. Auscultation localizer: Apical systolic murmur localized to 5th intercostal space = Mitral regurgitation.\n"
            "2. Hemodynamic cascade: Hypertension -> LV hypertrophy -> annular dilation -> mitral regurgitation.\n"
            "3. Upstream congestion: Left atrial pressure rise -> pulmonary venous hypertension -> alveolar transudation (dyspnoea).\n"
            "4. Biventricular failure: Elevated right ventricular afterload -> systemic venous hypertension -> dependent ankle oedema."
        ),
        steps=[
            "Correlate apical systolic murmur with mitral (bicuspid) valve incompetence",
            "Trace hypertensive left ventricular strain and dilation",
            "Detail retrograde pulmonary venous congestion causing dyspnoea",
            "Explain systemic venous congestion causing peripheral ankle oedema",
        ],
        difficulty="hard",
    )


def _build_50_diagnostic_misconception_circulatory_pathology(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    misconceptions = [
        {
            "fallacy": "All cholesterol is inherently bad and should be eliminated completely from the human body",
            "autopsy": "This is false. Cholesterol is essential for cell membrane fluidity, steroid hormones, vitamin D, and bile salts; HDL scavenges excess cholesterol, whereas only oxidized LDL drives plaque pathology.",
        },
        {
            "fallacy": "Drinking lots of water will instantly cure and unclog blocked atherosclerotic arteries",
            "autopsy": "This is false. Atherosclerotic plaques are embedded structural lesions of oxidized lipids, smooth muscle, collagen, and calcium inside the arterial wall that cannot be flushed out by drinking water.",
        },
    ]
    m = rng.choice(misconceptions)

    prompt = (
        f"In public health and cardiovascular biology, several persistent misconceptions circulate.\n\n"
        f"Consider the fallacy: **\"{m['fallacy']}\"**.\n\n"
        f"Conduct an authoritative scientific autopsy explaining the biological reality."
    )
    correct = m["autopsy"]
    options = [
        correct,
        "The statement is completely true; doctors recommend removing all cell membranes to eliminate cholesterol.",
        "The statement is false because cholesterol is a protein found only in fingernails.",
        "The statement is false because water permanently dissolves human arteries.",
    ]
    rng.shuffle(options)

    return _make_q(
        seed=seed, num="50", archetype="50_diagnostic_misconception_circulatory_pathology",
        prompt=prompt, correct=correct, options=options,
        diagram_spec=None,
        tags=["cholesterol_essential_roles_vs_ldl_pathology", "atherosclerosis_irreversibility_fallacy"],
        hints=[
            f"Focus on the fallacy: {m['fallacy']}.",
            "Cholesterol is vital for cell membranes, steroid hormones, and bile salts.",
            "Atherosclerotic plaques are structural lesions within the wall, not loose grease in the lumen.",
        ],
        marks=2,
        worked_solution=(
            f"1. Misconception addressed: {m['fallacy']}.\n"
            f"2. Scientific reality: {m['autopsy']}\n"
            "3. Proper biological literacy distinguishes physiological biochemistry from vascular pathology."
        ),
        steps=[
            f"Identify flawed assumption: {m['fallacy']}",
            f"Detail biological reality and therapeutic implications: {m['autopsy']}",
        ],
        difficulty="medium",
    )


BUILDERS_26_50 = {
    "26_blood_vessel_histology_tunics": _build_26_blood_vessel_histology_tunics,
    "27_arterial_structure_and_pulse_wave": _build_27_arterial_structure_and_pulse_wave,
    "28_vein_structure_and_pocket_valves": _build_28_vein_structure_and_pocket_valves,
    "29_venous_return_mechanisms": _build_29_venous_return_mechanisms,
    "30_capillary_microcirculation_exchange": _build_30_capillary_microcirculation_exchange,
    "31_capillary_fluid_exchange_starling": _build_31_capillary_fluid_exchange_starling,
    "32_tissue_fluid_formation_and_composition": _build_32_tissue_fluid_formation_and_composition,
    "33_lymphatic_system_vessels_and_lacteals": _build_33_lymphatic_system_vessels_and_lacteals,
    "34_lymph_nodes_and_immune_filtration": _build_34_lymph_nodes_and_immune_filtration,
    "35_lymph_circulation_and_venous_drainage": _build_35_lymph_circulation_and_venous_drainage,
    "36_lymphatic_functions_and_oedema": _build_36_lymphatic_functions_and_oedema,
    "37_blood_pressure_measurement_sphygmomanometer": _build_37_blood_pressure_measurement_sphygmomanometer,
    "38_hypertension_pathophysiology_and_risks": _build_38_hypertension_pathophysiology_and_risks,
    "39_atherosclerosis_plaque_progression": _build_39_atherosclerosis_plaque_progression,
    "40_coronary_artery_disease_and_angina": _build_40_coronary_artery_disease_and_angina,
    "41_myocardial_infarction_and_cardiac_arrest": _build_41_myocardial_infarction_and_cardiac_arrest,
    "42_coronary_angioplasty_and_stents": _build_42_coronary_angioplasty_and_stents,
    "43_coronary_artery_bypass_graft_cabg": _build_43_coronary_artery_bypass_graft_cabg,
    "44_artificial_cardiac_pacemakers": _build_44_artificial_cardiac_pacemakers,
    "45_heart_valve_replacement_surgery": _build_45_heart_valve_replacement_surgery,
    "46_heart_transplantation_and_immunosuppression": _build_46_heart_transplantation_and_immunosuppression,
    "47_aneurysms_and_stroke_pathology": _build_47_aneurysms_and_stroke_pathology,
    "48_cardiovascular_fitness_and_heart_rate_recovery": _build_48_cardiovascular_fitness_and_heart_rate_recovery,
    "49_capstone_hemodynamic_synthesis_rider": _build_49_capstone_hemodynamic_synthesis_rider,
    "50_diagnostic_misconception_circulatory_pathology": _build_50_diagnostic_misconception_circulatory_pathology,
}

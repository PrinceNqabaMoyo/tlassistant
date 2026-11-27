"""Life Sciences Grade 10 Term 1: Cells the Basic Units of Life - Archetypes 26 to 50.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Cells the basic units of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)

Archetypes 26-50:
26_simple_diffusion_concentration_gradient
27_factors_affecting_diffusion_rate
28_osmosis_water_potential_gradient
29_osmosis_plant_cells_turgor_and_plasmolysis
30_osmosis_animal_cells_crenation_and_lysis
31_potato_osmoscope_experimental_investigation
32_dialysis_tubing_model_osmometer
33_facilitated_diffusion_carrier_and_channel_proteins
34_active_transport_atp_driven_carrier_pumps
35_bulk_transport_endocytosis_and_exocytosis
36_nucleus_ultrastructure_and_genetic_control
37_mitochondrion_ultrastructure_and_endosymbiosis
38_chloroplast_ultrastructure_and_photosynthetic_phases
39_plastid_interconversion_and_leucoplast_functions
40_endoplasmic_reticulum_rough_vs_smooth_specialization
41_ribosomes_protein_translation_machinery
42_golgi_body_cisternae_and_vesicle_trafficking
43_lysosomes_acid_hydrolases_and_cellular_autophagy
44_vacuole_tonoplast_turgor_and_anthocyanin_storage
45_centrosome_centrioles_and_spindle_apparatus
46_cytoskeleton_microfilaments_and_microtubules
47_plant_vs_animal_cells_comparative_matrix
48_surface_area_to_volume_ratio_and_cell_size_limits
49_capstone_cellular_ultrastructure_synthesis
50_diagnostic_misconception_autopsy_cytology
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ============================================================================
# ARCHETYPES 26-35: MEMBRANE TRANSPORT & EXPERIMENTS
# ============================================================================

def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_simple_diffusion_concentration_gradient: Passive simple diffusion."""
    rng = random.Random(seed)
    solutes = [
        ("oxygen (O2)", "carbon dioxide (CO2)", "Small, non-polar uncharged particles dissolve directly through the interior fatty core of the bilayer"),
        ("carbon dioxide (CO2)", "oxygen (O2)", "Lipid-soluble gas particles disperse down their partial pressure slope without protein carriers"),
        ("fatty acids", "glycerol", "Hydrophobic lipid solutes dissolve readily across the internal hydrocarbon chains"),
    ]
    s1, s2, rationale = rng.choice(solutes)

    prompt = (
        f"Which biophysical mechanism explains why {s1} and {s2} penetrate into and out of "
        f"respiring cells across the plasma membrane spontaneously without cellular work?"
    )
    correct = f"Net thermal dispersion down a partial pressure slope; {rationale}"
    distractors = [
        "Uphill carrier pumping via ATP-dependent transporters embedded in the cellulose mesh",
        "Osmotic suction driven by vacuolar hydrostatic tension",
        "Bulk packaging mediated by centriolar contractile fibers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_26",
        "archetype": "26_simple_diffusion_concentration_gradient",
        "subskill": "26_simple_diffusion_concentration_gradient",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["gas_exchange_active_transport_confusion", "simple_diffusion_definition_error"],
        "hints": [
            "Diffusion is a spontaneous transport mechanism driven by molecular kinetic agitation.",
            "Solutes move down their respective concentration gradients.",
            rationale,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify solute characteristics ({s1}, {s2}).\nStep 2: Apply principles of simple diffusion.\nStep 3: Correct choice is {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Identify passive transport mechanism",
            "Relate to non-polar nature of gases",
            f"Select: {correct}",
        ],
    }


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_factors_affecting_diffusion_rate: Temperature, gradient, surface area."""
    rng = random.Random(seed)
    factor = rng.choice(["temperature", "gradient_steepness", "surface_area_distance"])

    if factor == "temperature":
        prompt = (
            "A biology class measures the rate of diffusion of potassium permanganate crystals in beakers of water at "
            "$10^\\circ\\text{C}$, $25^\\circ\\text{C}$, and $50^\\circ\\text{C}$. Why does the rate of diffusion increase as temperature rises?"
        )
        correct = "Higher thermal kinetic energy causes water and solute particles to move and collide more rapidly, accelerating dispersion"
        distractors = [
            "Higher temperature activates carrier protein pumps to actively transport permanganate ions",
            "Heating breaks the covalent bonds of water molecules, creating empty space for crystals",
            "Higher temperature increases the density of the liquid, pulling solutes down by gravity",
        ]
    elif factor == "gradient_steepness":
        prompt = (
            "How does increasing the concentration difference (steepness of the concentration gradient) between "
            "the intracellular fluid and extracellular environment affect the net rate of solute diffusion?"
        )
        correct = "The net rate of diffusion increases proportionally because more molecules per unit time randomly move from the high concentration side"
        distractors = [
            "The net rate of diffusion drops to zero as carrier proteins become permanently denatured",
            "The rate becomes negative, forcing molecules to reverse direction against the gradient",
            "The rate remains completely invariant because diffusion velocity is independent of concentration",
        ]
    else:
        prompt = (
            "According to Fick's Law of diffusion, which combination of physical membrane adaptations maximizes "
            "the rate of gaseous diffusion across a cellular respiratory surface?"
        )
        correct = "Large exchange surface area, extremely thin diffusion barrier (short distance), and a steep concentration gradient"
        distractors = [
            "Small surface area, thick multi-layered wall, and equal concentrations on both sides",
            "Dehydrated dry surface, low temperature, and impermeable wax covering",
            "Thick secondary lignified boundary, minimal surface area, and zero concentration gradient",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_27",
        "archetype": "27_factors_affecting_diffusion_rate",
        "subskill": "27_factors_affecting_diffusion_rate",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["diffusion_rate_factors_confusion", "temperature_kinetic_energy_misapplication"],
        "hints": [
            "Diffusion rate is governed by particle kinetic energy and collision frequency.",
            "Consider Fick's Law: Rate is proportional to (Surface Area * Gradient) / Distance.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify factor: {factor}.\nStep 2: Relate to molecular kinetic theory.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze influence of {factor}",
            "Apply kinetic principles",
            f"Select: {correct}",
        ],
    }


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_osmosis_water_potential_gradient: Definition of osmosis and water potential."""
    rng = random.Random(seed)
    psi_pure = 0
    psi_solution = rng.choice([-200, -400, -750, -1200])

    prompt = (
        f"Pure distilled water has a standard water potential ($\\psi$) of ${psi_pure}\\text{{ kPa}}$. "
        f"When sucrose solutes are dissolved into water to form a solution with $\\psi = {psi_solution}\\text{{ kPa}}$, "
        f"how does water move across a selectively permeable membrane separating the two compartments?"
    )
    correct = f"Water moves passively by osmosis from the region of higher water potential (${psi_pure}\\text{{ kPa}}$) to the region of lower water potential (${psi_solution}\\text{{ kPa}}$)"
    distractors = [
        f"Water moves actively from the low water potential solution (${psi_solution}\\text{{ kPa}}$) to pure water using ATP",
        f"Sucrose solutes diffuse through the membrane into pure water until water potentials reach ${psi_pure}\\text{{ kPa}}$",
        "No net water movement occurs because water potential is unaffected by dissolved sucrose molecules",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_28",
        "archetype": "28_osmosis_water_potential_gradient",
        "subskill": "28_osmosis_water_potential_gradient",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["water_potential_direction_inversion", "negative_water_potential_confusion"],
        "hints": [
            "Pure water has the maximum possible water potential: 0 kPa.",
            "Adding solutes binds water molecules, making water potential negative.",
            "Water always flows down a water potential gradient from less negative (higher) to more negative (lower).",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify water potentials: pure water = {psi_pure} kPa, solution = {psi_solution} kPa.\n"
            f"Step 2: Recognize that {psi_pure} kPa is higher than {psi_solution} kPa.\n"
            f"Step 3: Deduce direction of osmosis: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Compare {psi_pure} kPa vs {psi_solution} kPa",
            "Establish flow from higher to lower water potential",
            f"Select: {correct}",
        ],
    }


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_osmosis_plant_cells_turgor_and_plasmolysis: Turgid vs plasmolysed plant cell SVG."""
    rng = random.Random(seed)
    state = rng.choice(["hypotonic", "hypertonic"])

    vacuole_rx = 70 if state == "hypotonic" else 35
    vacuole_ry = 50 if state == "hypotonic" else 25
    membrane_gap = 4 if state == "hypotonic" else 22
    state_title = "Turgid Plant Cell (Hypotonic Solution)" if state == "hypotonic" else "Plasmolysed Plant Cell (Hypertonic Solution)"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">{state_title}</text>'
        f'<rect x="70" y="45" width="300" height="150" fill="none" stroke="#15803d" stroke-width="6" rx="10"/>'
        f'<rect x="{70 + membrane_gap}" y="{45 + membrane_gap}" width="{300 - 2 * membrane_gap}" height="{150 - 2 * membrane_gap}" fill="#dcfce7" stroke="#16a34a" stroke-width="2" rx="8"/>'
        f'<ellipse cx="220" cy="120" rx="{vacuole_rx}" ry="{vacuole_ry}" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>'
        f'<circle cx="310" cy="90" r="14" fill="#fde047" stroke="#ca8a04" stroke-width="1.5"/>'
        f'<text x="220" y="125" font-size="11" font-weight="bold" fill="#0369a1" text-anchor="middle">Vacuole</text>'
        f'<text x="310" y="94" font-size="9" font-weight="bold" fill="#713f12" text-anchor="middle">N</text>'
        f'<text x="220" y="222" font-size="10" fill="#475569" text-anchor="middle">Outer Green: Cellulose Wall | Inner Green: Plasma Membrane</text>'
        f'</svg>'
    )

    if state == "hypotonic":
        prompt = (
            "When a plant cell is placed in a hypotonic medium (e.g. pure distilled water), water moves into the cell "
            "by osmosis. Why does the plant cell become turgid rather than swelling and bursting like an animal cell?"
        )
        correct = "The rigid, inelastic cellulose cell wall exerts inward wall pressure (turgor pressure) counteracting endosmosis when full turgidity is reached"
        distractors = [
            "The plasma membrane instantly synthesizes extra cholesterol to block water channels",
            "The tonoplast pumps all incoming water into the nucleus to preserve the vacuole",
            "Plant mitochondria consume all internal water molecules during dark respiration",
        ]
    else:
        prompt = (
            "When a plant cell is placed in a concentrated hypertonic salt solution, water exits the cell by osmosis. "
            "What term describes the condition where the vacuole shrinks and the protoplast pulls away from the cell wall?"
        )
        correct = "Plasmolysis (the cell is flaccid and the plasma membrane detaches from the rigid cellulose wall)"
        distractors = [
            "Haemolysis (the cellulose cell wall dissolves and the cell fragments into vesicles)",
            "Crenation (the nucleus collapses and histone proteins are expelled into the sap)",
            "Turgidity (the protoplast pushes outward with maximum hydrostatic pressure)",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_29",
        "archetype": "29_osmosis_plant_cells_turgor_and_plasmolysis",
        "subskill": "29_osmosis_plant_cells_turgor_and_plasmolysis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "state": state,
        },
        "misconception_tags": ["plant_cell_lysis_misconception", "plasmolysis_crenation_confusion"],
        "hints": [
            "The plant cell wall provides mechanical resistance against osmotic bursting.",
            f"In a {state} solution, observe whether the plasma membrane remains flush against the wall or pulls away.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify osmotic conditions ({state} solution).\n"
            f"Step 2: Trace net water movement and resulting structural state of protoplast.\n"
            f"Step 3: Conclude: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify osmotic state: {state}",
            "Relate to cellulose wall mechanical resistance",
            f"Select: {correct}",
        ],
    }


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_osmosis_animal_cells_crenation_and_lysis: Animal red blood cells in solutions SVG."""
    rng = random.Random(seed)
    solution_type = rng.choice(["hypotonic", "hypertonic", "isotonic"])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Erythrocyte Osmotic Behavior: {solution_type.capitalize()} Medium</text>'
    )
    if solution_type == "hypotonic":
        svg += (
            f'<circle cx="220" cy="115" r="55" fill="#f87171" stroke="#b91c1c" stroke-width="2" stroke-dasharray="6,4"/>'
            f'<circle cx="220" cy="115" r="32" fill="#fca5a5" opacity="0.6"/>'
            f'<line x1="120" y1="115" x2="160" y2="115" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="320" y1="115" x2="280" y2="115" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="220" y1="40" x2="220" y2="58" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="220" y1="180" x2="220" y2="172" stroke="#0284c7" stroke-width="2"/>'
            f'<text x="220" y="195" font-size="11" font-weight="bold" fill="#b91c1c" text-anchor="middle">Lysis / Bursting (Ghost Cell)</text>'
        )
    elif solution_type == "hypertonic":
        svg += (
            f'<path d="M 200 90 L 220 80 L 240 95 L 255 115 L 245 140 L 220 150 L 195 135 L 185 110 Z" fill="#ef4444" stroke="#991b1b" stroke-width="2"/>'
            f'<line x1="165" y1="115" x2="125" y2="115" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="275" y1="115" x2="315" y2="115" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="220" y1="75" x2="220" y2="48" stroke="#0284c7" stroke-width="2"/>'
            f'<line x1="220" y1="155" x2="220" y2="178" stroke="#0284c7" stroke-width="2"/>'
            f'<text x="220" y="195" font-size="11" font-weight="bold" fill="#991b1b" text-anchor="middle">Crenated / Shriveled Erythrocyte</text>'
        )
    else:
        svg += (
            f'<ellipse cx="220" cy="115" rx="50" ry="30" fill="#ef4444" stroke="#991b1b" stroke-width="2"/>'
            f'<ellipse cx="220" cy="115" rx="25" ry="14" fill="#fca5a5" stroke="#b91c1c" stroke-width="1.5"/>'
            f'<line x1="130" y1="108" x2="165" y2="108" stroke="#0284c7" stroke-width="1.5"/>'
            f'<line x1="165" y1="122" x2="130" y2="122" stroke="#0284c7" stroke-width="1.5"/>'
            f'<line x1="275" y1="108" x2="310" y2="108" stroke="#0284c7" stroke-width="1.5"/>'
            f'<line x1="310" y1="122" x2="275" y2="122" stroke="#0284c7" stroke-width="1.5"/>'
            f'<text x="220" y="195" font-size="11" font-weight="bold" fill="#15803d" text-anchor="middle">Normal Biconcave Disc (Isotonic 0,9% Saline)</text>'
        )
    svg += f'</svg>'

    if solution_type == "hypotonic":
        prompt = (
            "When human red blood cells (erythrocytes) are suspended in pure distilled water, what physiological change occurs "
            "and what biological term identifies this rupture?"
        )
        correct = "Water enters rapidly by endosmosis; lacking a rigid cell wall, the plasma membrane stretches beyond elastic limits and bursts (haemolysis / osmotic lysis)"
        distractors = [
            "Water leaves the cell by exosmosis, causing the erythrocyte to become wrinkled and crenated",
            "The cell synthesizes an immediate secondary cellulose wall and develops steady turgor",
            "The cell initiates mitotic metaphase and splits into two smaller nucleated platelets",
        ]
    elif solution_type == "hypertonic":
        prompt = (
            "When human red blood cells are suspended in a $5\\%$ sodium chloride solution, what occurs to their morphology "
            "and what biological term describes this change?"
        )
        correct = "Water leaves the cells by exosmosis down the water potential gradient, causing erythrocytes to shrivel with scalloped margins (crenation)"
        distractors = [
            "Water enters by endosmosis, causing the cells to swell into turgid spheres (plasmolysis)",
            "The cells undergo haemolysis, releasing free haemoglobin into the surrounding serum",
            "The cells maintain their normal biconcave shape because active transport blocks water movement",
        ]
    else:
        prompt = (
            "Why is a $0{,}9\\%$ physiological saline solution routinely used for intravenous (IV) medical drips in hospital patients?"
        )
        correct = "It is isotonic to human blood plasma, having an identical water potential so that no net osmotic gain or loss of water occurs across erythrocyte membranes"
        distractors = [
            "It is strongly hypotonic, deliberately stimulating rapid haemolysis to release iron into tissues",
            "It is strongly hypertonic, deliberately shrinking red blood cells to reduce blood vessel resistance",
            "It contains active transport enzymes that catalyze glucose synthesis in red blood cell vacuoles",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_30",
        "archetype": "30_osmosis_animal_cells_crenation_and_lysis",
        "subskill": "30_osmosis_animal_cells_crenation_and_lysis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "solution_type": solution_type,
        },
        "misconception_tags": ["crenation_vs_plasmolysis_confusion", "haemolysis_definition_error"],
        "hints": [
            "Animal cells lack a rigid cell wall.",
            f"Consider whether water enters or leaves in a {solution_type} environment.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Evaluate osmotic environment ({solution_type}).\n"
            f"Step 2: Determine net water flux and membrane response in animal cells.\n"
            f"Step 3: Conclude: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify solution tonicity: {solution_type}",
            "Trace water flux across animal membrane",
            f"Select: {correct}",
        ],
    }


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_potato_osmoscope_experimental_investigation: Potato cylinders % mass change."""
    rng = random.Random(seed)
    initial_mass = rng.choice([5.0, 6.0, 8.0, 10.0])
    sucrose_conc = rng.choice([0.0, 0.2, 0.4, 0.8, 1.0])
    
    # % change decreases linearly from +15% at 0.0 M to -20% at 1.0 M
    pct_change = round(15.0 - (sucrose_conc * 35.0), 1)
    final_mass = round(initial_mass * (1.0 + pct_change / 100.0), 2)

    init_str = f"{str(initial_mass).replace('.', '{,}')}\\text{{ g}}"
    fin_str = f"{str(final_mass).replace('.', '{,}')}\\text{{ g}}"
    pct_str = f"{str(pct_change).replace('.', '{,}')}\\%"
    conc_str = f"{str(sucrose_conc).replace('.', '{,}')}\\text{{ mol}}\\cdot\\text{{dm}}^{{-3}}"

    prompt = (
        f"In a laboratory osmosis investigation, uniform potato cylinders with an initial mass of ${init_str}$ "
        f"were immersed for 2 hours in a sucrose solution of concentration ${conc_str}$. "
        f"The final mass of the cylinder was recorded as ${fin_str}$. Calculate the percentage change in mass "
        f"and state whether net water gained (endosmosis) or net water lost (exosmosis) occurred."
    )
    if pct_change >= 0:
        correct = f"${pct_str}$; Net water gained by endosmosis (the solution was hypotonic to potato tissue sap)"
        distractors = [
            f"$-{pct_str.lstrip('+')}$; Net water lost by exosmosis (the solution was hypertonic)",
            f"${str(round(pct_change * 2, 1)).replace('.', '{,}')}\\%$; Mass gained by active sucrose absorption",
            f"$0{{,}}0\\%$; The solution was strictly isotonic to the cell sap",
        ]
    else:
        correct = f"${pct_str}$; Net water lost by exosmosis (the solution was hypertonic to potato tissue sap)"
        distractors = [
            f"${str(abs(pct_change)).replace('.', '{,}')}\\%$; Net water gained by endosmosis (the solution was hypotonic)",
            f"$-{str(round(abs(pct_change) / 2, 1)).replace('.', '{,}')}\\%$; Water gained by active sucrose pump",
            f"$0{{,}}0\\%$; No change occurred because the potato skin was impermeable",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_31",
        "archetype": "31_potato_osmoscope_experimental_investigation",
        "subskill": "31_potato_osmoscope_experimental_investigation",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "practical_laboratory",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["percentage_mass_change_formula_inversion", "potato_osmosis_sign_error"],
        "hints": [
            "Use the standard formula: Percentage Change = ((Final Mass - Initial Mass) / Initial Mass) * 100%.",
            f"Difference: ${fin_str} - {init_str} = {final_mass - initial_mass:.2f}\\text{{ g}}$.",
            f"Percentage: $(({final_mass - initial_mass:.2f}) / {initial_mass}) \\times 100 = {pct_str}$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Formula: $\\text{{% Change}} = \\frac{{\\text{{Final Mass}} - \\text{{Initial Mass}}}}{{\\text{{Initial Mass}}}} \\times 100\\%$.\n"
            f"Step 2: $\\text{{% Change}} = \\frac{{{final_mass} - {initial_mass}}}{{{initial_mass}}} \\times 100\\% = {pct_str}$.\n"
            f"Step 3: State conclusion: {correct}."
        ),
        "canonical_solution": f"$\\text{{% Change}} = {pct_str}$. {correct}.",
        "solution_steps": [
            f"Compute delta mass = {final_mass} - {initial_mass}",
            f"Divide by initial mass {initial_mass} and multiply by 100",
            f"Result: {pct_str}",
        ],
    }


def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_dialysis_tubing_model_osmometer: Visking tubing osmometer SVG."""
    rng = random.Random(seed)
    sucrose_conc = rng.choice([10, 15, 20, 30])
    rise_mm = sucrose_conc * rng.choice([2, 3])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Visking Tubing Osmometer Apparatus</text>'
        f'<rect x="130" y="70" width="180" height="130" fill="#e0f2fe" stroke="#0284c7" stroke-width="2" rx="4"/>'
        f'<text x="140" y="90" font-size="10" fill="#0369a1">Pure Water (0 kPa)</text>'
        f'<rect x="195" y="110" width="50" height="75" fill="#fef08a" stroke="#ca8a04" stroke-width="2" rx="10"/>'
        f'<text x="220" y="150" font-size="9" font-weight="bold" fill="#854d0e" text-anchor="middle">{sucrose_conc}% Sucrose</text>'
        f'<rect x="216" y="35" width="8" height="100" fill="#ffffff" stroke="#0f172a" stroke-width="1.5"/>'
        f'<rect x="216" y="{90 - rise_mm // 3}" width="8" height="{45 + rise_mm // 3}" fill="#facc15"/>'
        f'<line x1="230" y1="90" x2="260" y2="90" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<line x1="230" y1="{90 - rise_mm // 3}" x2="260" y2="{90 - rise_mm // 3}" stroke="#0f172a" stroke-width="1.5" stroke-dasharray="2,2"/>'
        f'<text x="265" y="{95 - rise_mm // 6}" font-size="10" font-weight="bold" fill="#0f172a">Rise: {rise_mm} mm</text>'
        f'</svg>'
    )

    prompt = (
        f"A laboratory osmometer is constructed using selectively permeable Visking (dialysis) tubing filled with "
        f"a ${sucrose_conc}\\%$ sucrose solution and connected to a vertical capillary tube. The tubing is immersed "
        f"in a beaker of pure distilled water. Over 60 minutes, the liquid column rises by ${rise_mm}\\text{{ mm}}$. "
        f"Why does the liquid column rise, and why does sucrose not diffuse into the beaker water?"
    )
    correct = "Water enters the tubing by osmosis down the water potential gradient; sucrose molecules are too large to pass through the submicroscopic pores of the Visking membrane"
    distractors = [
        "Sucrose molecules actively pump water molecules into the capillary tube using ATP hydrolysis",
        "Atmospheric air pressure pushes the beaker water through the glass capillary tube from above",
        "Sucrose molecules evaporate inside the tube, creating a negative vacuum that pulls air upward",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_32",
        "archetype": "32_dialysis_tubing_model_osmometer",
        "subskill": "32_dialysis_tubing_model_osmometer",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "rise_mm": rise_mm,
            "sucrose_conc": sucrose_conc,
        },
        "misconception_tags": ["visking_pore_size_misconception", "osmotic_rise_mechanism_error"],
        "hints": [
            "Visking dialysis tubing acts as a selectively permeable membrane based on pore diameter.",
            "Water molecules are small enough to cross; disaccharide sucrose molecules are too bulky.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify solute/solvent sizes (water is small, sucrose is a large disaccharide).\n"
            f"Step 2: Recognize net osmotic water influx into the concentrated sucrose solution.\n"
            f"Step 3: State explanation: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify Visking selective permeability",
            "Explain liquid column rise via osmosis",
            f"Select: {correct}",
        ],
    }


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_facilitated_diffusion_carrier_and_channel_proteins: Facilitated diffusion."""
    rng = random.Random(seed)
    transport_case = rng.choice([
        ("glucose", "carrier protein", "undergoes a reversible conformational shape change binding glucose on the high concentration side and releasing it into the cytosol"),
        ("potassium ions (K+)", "gated channel protein", "provides a hydrophilic polar pore lined with amino acids allowing rapid passage down the electrochemical gradient"),
        ("water molecules", "aquaporin channel", "provides a specialized tetrameric channel for billions of water molecules to pass per second without ATP expenditure"),
    ])
    molecule, protein_type, mechanism = transport_case

    prompt = (
        f"How do polar or charged substances such as {molecule} cross the hydrophobic lipid bilayer of the plasma "
        f"membrane during facilitated diffusion?"
    )
    correct = f"Via specific transmembrane {protein_type}s down their concentration gradient without consuming cellular ATP; the protein {mechanism}"
    distractors = [
        f"Via direct active transport against their concentration gradient requiring continuous ATP hydrolysis by {protein_type}s",
        "By dissolving directly through the hydrophobic hydrocarbon fatty acid tails without protein involvement",
        "By fusing directly with outer cellulose microfibrils to form temporary endocytic vesicles",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_33",
        "archetype": "33_facilitated_diffusion_carrier_and_channel_proteins",
        "subskill": "33_facilitated_diffusion_carrier_and_channel_proteins",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["facilitated_diffusion_requires_atp_error", "channel_carrier_mechanism_confusion"],
        "hints": [
            "Facilitated diffusion is passive: it relies entirely on the concentration gradient and uses NO ATP.",
            "Specific proteins facilitate the movement of polar molecules that cannot cross the lipid core.",
            mechanism,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify transport type: facilitated diffusion (passive, down gradient).\nStep 2: Match protein mechanism: {mechanism}.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Classify facilitated diffusion as passive",
            f"Relate to {protein_type} mechanism",
            f"Select: {correct}",
        ],
    }


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_active_transport_atp_driven_carrier_pumps: Active transport & ATP pumps."""
    rng = random.Random(seed)
    biological_examples = [
        (
            "Root hair cells of terrestrial plants absorbing mineral nitrate ions (NO3-) from very dilute soil solution into the concentrated root cell sap",
            "Active transport against the concentration gradient via ATP-driven carrier protein pumps in the root hair plasma membrane",
            [
                "Simple diffusion down the concentration gradient through the non-living cellulose wall",
                "Osmosis of nitrate ions across the tonoplast driven by transpiration pull",
                "Phagocytosis of soil particles by root hair centrioles",
            ],
            "Nitrates are at much lower concentration in soil than inside root cells, requiring uphill active transport.",
        ),
        (
            "Animal nerve and muscle cells maintaining high intracellular potassium (K+) and low intracellular sodium (Na+) concentrations",
            "The sodium-potassium pump (Na+/K+-ATPase) hydrolyzing ATP to pump 3 Na+ out and 2 K+ in against their electrochemical gradients",
            [
                "Passive facilitated diffusion equalizing sodium and potassium concentrations across the membrane",
                "Simple osmosis of sodium ions through the lipid bilayer down the water gradient",
                "Bulk exocytosis of potassium ions via Golgi secretory cisternae",
            ],
            "The sodium-potassium pump consumes roughly 30% of an animal cell's basal ATP budget.",
        ),
    ]
    scenario, correct, distractors, exp = rng.choice(biological_examples)
    options = [correct] + distractors
    rng.shuffle(options)

    prompt = (
        f"Which cellular transport mechanism is responsible for the following biological process: "
        f"\"{scenario}\"?"
    )

    return {
        "id": f"ls10_cells_{seed}_34",
        "archetype": "34_active_transport_atp_driven_carrier_pumps",
        "subskill": "34_active_transport_atp_driven_carrier_pumps",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["active_transport_direction_confusion", "atp_hydrolysis_transport_link_error"],
        "hints": [
            "Active transport moves substances AGAINST a concentration gradient (from low to high concentration).",
            "It requires metabolic energy supplied by ATP hydrolysis.",
            exp,
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Analyze concentration gradient (uphill transport).\nStep 2: Identify energy requirement (ATP).\nStep 3: Correct mechanism: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Identify uphill transport against gradient",
            "Assign ATP-dependent active transport",
            f"Select: {correct}",
        ],
    }


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_bulk_transport_endocytosis_and_exocytosis: Endocytosis vs exocytosis."""
    rng = random.Random(seed)
    bulk_type = rng.choice(["phagocytosis", "pinocytosis", "exocytosis"])

    if bulk_type == "phagocytosis":
        prompt = (
            "When a human macrophage (white blood cell) encounters a pathogenic bacterium, it extends pseudopodia to "
            "engulf the solid microbe into an intracellular phagosome vesicle. What biological term defines this process?"
        )
        correct = "Phagocytosis ('cell eating'; a form of endocytosis for engulfing large solid particles)"
        distractors = [
            "Pinocytosis ('cell drinking'; the uptake of extracellular fluid droplets)",
            "Exocytosis (the fusion of secretory vesicles with the outer membrane)",
            "Facilitated diffusion (passive transport through transmembrane channel proteins)",
        ]
    elif bulk_type == "pinocytosis":
        prompt = (
            "What term describes the non-specific bulk uptake of extracellular fluid containing dissolved nutrients "
            "by microscopic invaginations of the plasma membrane that pinch off into tiny fluid-filled vesicles?"
        )
        correct = "Pinocytosis ('cell drinking'; bulk endocytosis of liquid droplets)"
        distractors = [
            "Phagocytosis ('cell eating'; bulk engulfment of large solid debris)",
            "Exocytosis (the release of cellular products into the external environment)",
            "Simple diffusion (passive gas movement through phospholipid tails)",
        ]
    else:
        prompt = (
            "Pancreatic beta cells synthesize the peptide hormone insulin on rough ER and package it in Golgi vesicles. "
            "How is insulin released from the cell into the bloodstream?"
        )
        correct = "Exocytosis; secretory vesicles migrate to and fuse with the plasma membrane, releasing their contents into extracellular space"
        distractors = [
            "Endocytosis; insulin is drawn inward through the nuclear pores into the nucleoplasm",
            "Osmosis; insulin passes through water aquaporin channels down the hydrostatic gradient",
            "Plasmolysis; insulin escapes as the outer cell wall temporarily fractures",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_35",
        "archetype": "35_bulk_transport_endocytosis_and_exocytosis",
        "subskill": "35_bulk_transport_endocytosis_and_exocytosis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["phagocytosis_pinocytosis_confusion", "endocytosis_exocytosis_direction_error"],
        "hints": [
            "Bulk transport moves macromolecules and particles via vesicle formation.",
            "Endo = into the cell; Exo = out of the cell.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify particle state (solid/liquid) and direction (inward/outward).\nStep 2: Apply cytological bulk transport terminology.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Classify {bulk_type} bulk transport",
            "Distinguish direction and vesicle mechanism",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 36-46: ORGANELLE ULTRASTRUCTURE & BIOCHEMISTRY
# ============================================================================

def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_nucleus_ultrastructure_and_genetic_control: Nucleus ultrastructure."""
    rng = random.Random(seed)
    prompt = (
        "The nucleus is the eukaryotic cell's command center. Which structural feature of the nuclear envelope "
        "allows mature messenger RNA (mRNA) transcripts to exit into the cytoplasm while retaining large chromosomal DNA inside?"
    )
    correct = "Nuclear pores; multiprotein octagonal complexes that selectively regulate the transport of macromolecules between nucleoplasm and cytoplasm"
    distractors = [
        "Plasmodesmata; channels running across the outer cellulose wall",
        "Cristae; inward folds of the inner membrane that synthesize ATP",
        "Thylakoid gaps; openings between grana stacks in the stroma",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_36",
        "archetype": "36_nucleus_ultrastructure_and_genetic_control",
        "subskill": "36_nucleus_ultrastructure_and_genetic_control",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["nuclear_pore_selectivity_confusion", "dna_cytoplasm_leak_misconception"],
        "hints": [
            "The nuclear envelope is a double membrane perforated with specialized pores.",
            "DNA cannot leave the nucleus; only mRNA passes through nuclear pores to reach ribosomes.",
            "Nuclear pores act as gatekeepers for RNA export and protein import.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify nuclear export requirements (mRNA must exit, DNA must remain).\n"
            "Step 2: Name the regulating structures: nuclear pores.\n"
            "Step 3: Correct answer: Nuclear pores."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify nuclear envelope ultrastructure",
            "Relate nuclear pores to mRNA transit",
            f"Select: {correct}",
        ],
    }


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_mitochondrion_ultrastructure_and_endosymbiosis: Mitochondria & endosymbiotic theory."""
    rng = random.Random(seed)
    prompt = (
        "According to Lynn Margulis's Endosymbiotic Theory, mitochondria evolved from ancestral aerobic prokaryotes "
        "engulfed by primitive eukaryotic cells. Which combination of evidence supports this evolutionary origin?"
    )
    correct = "Mitochondria possess double membranes, their own circular DNA (mtDNA) without histones, and 70S ribosomes, replicating independently by binary fission"
    distractors = [
        "Mitochondria possess a cellulose cell wall, 80S ribosomes, and undergo mitotic spindle division",
        "Mitochondria contain linear DNA chromosomes wrapped in histones and synthesize chlorophyll pigments",
        "Mitochondria lack membranes and are assembled de novo from amino acids by the Golgi apparatus",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_37",
        "archetype": "37_mitochondrion_ultrastructure_and_endosymbiosis",
        "subskill": "37_mitochondrion_ultrastructure_and_endosymbiosis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["endosymbiotic_theory_evidence_confusion", "70s_vs_80s_ribosome_error"],
        "hints": [
            "Prokaryotes have circular DNA, 70S ribosomes, and divide by binary fission.",
            "Mitochondria share these exact prokaryotic characteristics.",
            "The inner membrane represents the original bacterial membrane; the outer membrane represents the host vesicle.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Review Endosymbiotic Theory criteria for mitochondria.\n"
            "Step 2: Check for circular DNA, 70S ribosomes, and binary fission.\n"
            "Step 3: Correct choice is: Mitochondria possess double membranes, circular DNA, and 70S ribosomes."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall prokaryotic features of mitochondria",
            "Cite circular mtDNA and 70S ribosomes",
            f"Select: {correct}",
        ],
    }


def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_chloroplast_ultrastructure_and_photosynthetic_phases: Chloroplast biochemistry."""
    rng = random.Random(seed)
    prompt = (
        "How is the internal ultrastructure of a chloroplast adapted to maximize light harvesting and carbohydrate synthesis?"
    )
    correct = "Thylakoid membranes are stacked into grana to provide vast surface area for chlorophyll pigments, while the liquid stroma contains enzymes for the Calvin cycle"
    distractors = [
        "The inner membrane is folded into cristae with electron transport chains that convert glucose into lactic acid",
        "The stroma is packed with acid hydrolytic enzymes that break down foreign pathogens in darkness",
        "Thylakoid discs are composed of rigid cellulose fibers that prevent osmotic swelling in bright sunlight",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_38",
        "archetype": "38_chloroplast_ultrastructure_and_photosynthetic_phases",
        "subskill": "38_chloroplast_ultrastructure_and_photosynthetic_phases",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["chloroplast_cristae_confusion", "calvin_cycle_location_error"],
        "hints": [
            "Thylakoid discs contain chlorophyll for light absorption.",
            "Stroma is the fluid matrix where carbon fixation takes place.",
            "Stacked grana multiply membrane surface area dramatically.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Match chloroplast structures to photosynthetic functions.\n"
            "Step 2: Grana = light absorption; Stroma = enzymatic carbon fixation.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Relate thylakoids/grana to light harvesting",
            "Relate stroma to Calvin cycle enzymatic reactions",
            f"Select: {correct}",
        ],
    }


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_plastid_interconversion_and_leucoplast_functions: Plastid types & interconversion."""
    rng = random.Random(seed)
    scenario = rng.choice([
        ("potato_greening", "When potato tubers (underground storage stems) are exposed to prolonged sunlight, they turn green. What cellular process occurs within their plastids?", "Leucoplasts (amyloplasts) develop thylakoid membranes and chlorophyll pigments, transforming into photosynthetic chloroplasts", ["Chromoplasts lose their carotenoids and convert into storage vacuoles", "Cell walls absorb green sunlight wavelengths and convert cellulose into starch", "Mitochondria duplicate their cristae and fuse together to form giant plastids"]),
        ("fruit_ripening", "As a green tomato ripens into a bright red fruit, what plastid transformation takes place?", "Chloroplasts degrade their chlorophyll and synthesize red/yellow carotenoid pigments, converting into chromoplasts to attract seed dispersers", ["Chloroplasts lose their membranes and dissolve into the central vacuole cell sap", "Leucoplasts convert into rigid secondary xylem vessels", "Chromoplasts convert into starch-storing amyloplasts"]),
    ])
    tag, prompt, correct, distractors = scenario
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_39",
        "archetype": "39_plastid_interconversion_and_leucoplast_functions",
        "subskill": "39_plastid_interconversion_and_leucoplast_functions",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["plastid_permanence_myth", "leucoplast_function_confusion"],
        "hints": [
            "All plastids derive from proplastids and can interconvert based on environmental signals like light.",
            "Leucoplasts store starch (amyloplasts); chloroplasts contain chlorophyll; chromoplasts contain carotenoids.",
            "Sunlight stimulates chlorophyll synthesis in exposed tubers.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify initial and final plastid types.\nStep 2: Recognize plastid interconversion dynamics.\nStep 3: Correct choice is: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Identify plastid interconversion mechanism",
            "Trace conversion under sunlight/ripening",
            f"Select: {correct}",
        ],
    }


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_endoplasmic_reticulum_rough_vs_smooth_specialization: ER specializations."""
    rng = random.Random(seed)
    tissue_type = rng.choice(["pancreas", "liver", "adrenal"])

    if tissue_type == "pancreas":
        prompt = (
            "Pancreatic acinar cells synthesize and secrete immense quantities of digestive enzymes (proteins). "
            "Which organelle is exceptionally abundant in these specialized cells?"
        )
        correct = "Rough Endoplasmic Reticulum (RER); its dense ribosome coating provides high capacity for protein synthesis, folding, and vesicular export"
        distractors = [
            "Smooth Endoplasmic Reticulum (SER); responsible for synthesizing glycogen walls",
            "Chloroplasts; synthesizing digestive enzymes via photolysis",
            "Large central vacuoles; storing hydrochloric acid under turgor pressure",
        ]
    elif tissue_type == "liver":
        prompt = (
            "Liver hepatocytes are responsible for detoxifying lipid-soluble drugs, alcohol, and metabolic poisons. "
            "Which organelle is predominantly developed to carry out this biochemical detoxification?"
        )
        correct = "Smooth Endoplasmic Reticulum (SER); contains enzymes (such as cytochrome P450) that chemically modify and detoxify harmful hydrophobic compounds"
        distractors = [
            "Rough Endoplasmic Reticulum (RER); studded with nucleoli that digest drugs",
            "Centrosomes; whose centrioles physically crush alcohol molecules",
            "Mitochondrial cristae; which convert all toxic molecules directly into glucose",
        ]
    else:
        prompt = (
            "Cells of the adrenal cortex synthesize steroid hormones (such as aldosterone and cortisol) from cholesterol precursors. "
            "Which cellular organelle is predominantly developed to synthesize these lipid hormones?"
        )
        correct = "Smooth Endoplasmic Reticulum (SER); the primary site of lipid, phospholipid, and steroid hormone biosynthesis"
        distractors = [
            "Rough Endoplasmic Reticulum (RER); which synthesizes lipids using 80S ribosomes",
            "Lysosomes; which assemble cholesterol into steroid hormones using acid hydrolases",
            "Nucleolus; which stores steroid lipids inside chromatin fibers",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_40",
        "archetype": "40_endoplasmic_reticulum_rough_vs_smooth_specialization",
        "subskill": "40_endoplasmic_reticulum_rough_vs_smooth_specialization",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["er_specialization_confusion", "rough_vs_smooth_er_biochemistry_error"],
        "hints": [
            "Rough ER specializes in secretory proteins (enzymes, peptide hormones).",
            "Smooth ER specializes in lipids, steroids, and detoxification.",
            f"Relate {tissue_type} tissue function to the appropriate ER compartment.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Determine biological product of {tissue_type} cells.\nStep 2: Assign to Rough ER (proteins) or Smooth ER (lipids/detox).\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify physiological task of {tissue_type}",
            "Match to Rough ER vs Smooth ER specialization",
            f"Select: {correct}",
        ],
    }


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_ribosomes_protein_translation_machinery: Ribosome structure and translation."""
    rng = random.Random(seed)
    prompt = (
        "What is the functional difference between free ribosomes suspended in the cytosol and bound ribosomes "
        "attached to the cytosolic face of the rough endoplasmic reticulum?"
    )
    correct = "Free ribosomes synthesize soluble proteins destined to function within the cytosol; bound ribosomes synthesize proteins destined for insertion into membranes, packaging into lysosomes, or extracellular export"
    distractors = [
        "Free ribosomes synthesize RNA molecules; bound ribosomes synthesize chromosomal DNA for mitosis",
        "Free ribosomes operate only in plant cells; bound ribosomes operate exclusively in animal cells",
        "Free ribosomes produce ATP energy; bound ribosomes consume glucose during cellular respiration",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_41",
        "archetype": "41_ribosomes_protein_translation_machinery",
        "subskill": "41_ribosomes_protein_translation_machinery",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["free_vs_bound_ribosome_fate_confusion", "ribosome_protein_destination_error"],
        "hints": [
            "Ribosomes are the universal sites of protein synthesis (translation).",
            "Free ribosomes make enzymes used inside the cytoplasm (e.g. glycolytic enzymes).",
            "Bound ribosomes feed nascent polypeptides directly into the ER lumen for export or lysosomes.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Differentiate cytosolic free ribosomes from rough ER bound ribosomes.\n"
            "Step 2: Trace protein destination (intracellular cytosolic use vs export/membrane/lysosome).\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Distinguish free vs bound ribosomes",
            "State respective protein fates",
            f"Select: {correct}",
        ],
    }


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_golgi_body_cisternae_and_vesicle_trafficking: Golgi cis to trans trafficking."""
    rng = random.Random(seed)
    prompt = (
        "The Golgi apparatus exhibits structural and functional polarity. Which face receives transport vesicles "
        "arriving from the rough ER, and which face buds off mature secretory vesicles destined for the plasma membrane?"
    )
    correct = "The cis face (receiving face, convex, facing ER) receives vesicles; the trans face (shipping face, concave, facing membrane) buds off secretory vesicles"
    distractors = [
        "The trans face receives vesicles from the ER; the cis face discharges vesicles into the nucleolus",
        "The tonoplast face receives vesicles; the crista face buds off digestive enzymes into chloroplasts",
        "Both faces receive and discharge vesicles randomly without any biochemical polarity",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_42",
        "archetype": "42_golgi_body_cisternae_and_vesicle_trafficking",
        "subskill": "42_golgi_body_cisternae_and_vesicle_trafficking",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["cis_trans_golgi_inversion", "golgi_polarity_misunderstanding"],
        "hints": [
            "The Golgi apparatus is polarized: cis means 'on the same side' (as the ER); trans means 'across' (facing plasma membrane).",
            "Proteins travel from cis cisternae through medial saccules to the trans face.",
            "Secretory vesicles bud from the trans face.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify Golgi polar faces (cis and trans).\n"
            "Step 2: Assign cis = receiving from ER, trans = shipping to membrane.\n"
            "Step 3: Correct answer: cis receives, trans ships."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Define cis face as receiving",
            "Define trans face as shipping",
            f"Select: {correct}",
        ],
    }


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_lysosomes_acid_hydrolases_and_cellular_autophagy: Autophagy & autolysis."""
    rng = random.Random(seed)
    prompt = (
        "When an animal liver cell has damaged or non-functional mitochondria, how does the cell safely dismantle and "
        "recycle the components of these worn-out organelles?"
    )
    correct = "Via autophagy; a double membrane encloses the damaged mitochondrion to form an autophagosome, which fuses with a primary lysosome whose acid hydrolases digest and recycle organic monomers"
    distractors = [
        "Via plasmolysis; the cell wall expels the mitochondrion into intercellular bile ducts",
        "Via binary fission; the mitochondrion reverses its development and converts into a ribosome",
        "Via active transport; carrier proteins pump the intact mitochondrion directly across the plasma membrane",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_43",
        "archetype": "43_lysosomes_acid_hydrolases_and_cellular_autophagy",
        "subskill": "43_lysosomes_acid_hydrolases_and_cellular_autophagy",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["autophagy_autolysis_distinction_error", "lysosome_organelle_recycling_confusion"],
        "hints": [
            "Autophagy literally means 'self-eating' and is the cell's internal recycling system.",
            "Lysosomes contain hydrolytic enzymes that break macromolecules down into reusable subunits.",
            "Autophagosomes deliver worn-out organelles to lysosomes.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify organelle recycling process (autophagy).\n"
            "Step 2: Describe role of lysosomal acid hydrolases in monomer recovery.\n"
            "Step 3: State correct mechanism."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify autophagy recycling pathway",
            "Relate to lysosomal enzymatic digestion",
            f"Select: {correct}",
        ],
    }


def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_vacuole_tonoplast_turgor_and_anthocyanin_storage: Vacuole pigments & turgor."""
    rng = random.Random(seed)
    prompt = (
        "In addition to generating turgor pressure for mechanical plant support, what secondary functions do large "
        "central vacuoles perform in specialized plant tissues like flower petals and beetroot roots?"
    )
    correct = "Storing water-soluble anthocyanin pigments (red, purple, blue) to attract pollinators, and sequestering toxic waste metabolites and defense compounds"
    distractors = [
        "Translating mRNA into chloroplast proteins using membrane-bound 70S ribosomes",
        "Undergoing mitotic cytokinesis by constricting an actin-myosin cleavage furrow",
        "Synthesizing ATP by oxidative phosphorylation across the tonoplast folds",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_44",
        "archetype": "44_vacuole_tonoplast_turgor_and_anthocyanin_storage",
        "subskill": "44_vacuole_tonoplast_turgor_and_anthocyanin_storage",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["anthocyanin_chlorophyll_confusion", "vacuole_storage_role_error"],
        "hints": [
            "Chlorophyll is lipid-soluble and located in chloroplasts.",
            "Water-soluble pigments like anthocyanins (giving beetroot its deep red color) reside in the cell sap of vacuoles.",
            "Vacuoles also sequester metabolic byproducts and defense alkaloids.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Distinguish lipid-soluble plastid pigments from water-soluble vacuolar pigments.\n"
            "Step 2: Recall that anthocyanins are dissolved in cell sap within the vacuole.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify vacuole solute composition",
            "Assign anthocyanin storage and defense roles",
            f"Select: {correct}",
        ],
    }


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_centrosome_centrioles_and_spindle_apparatus: Centrosome & centrioles 9+0 array."""
    rng = random.Random(seed)
    prompt = (
        "What is the characteristic ultrastructural arrangement of microtubules inside a centriole, and what structure "
        "does a centriole become when it nucleates a eukaryotic cilium or flagellum?"
    )
    correct = "Nine sets of triplet microtubules arranged in a cylinder (9+0 pattern); it acts as a basal body (kinetosome) anchoring the axoneme"
    distractors = [
        "Nine doublets surrounding a central pair (9+2 pattern); it becomes a chloroplast grana stack",
        "A solid bundle of actin filaments; it becomes the middle lamella of the cell wall",
        "A single giant hollow microtubule; it transforms into the nucleolus during prophase",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_45",
        "archetype": "45_centrosome_centrioles_and_spindle_apparatus",
        "subskill": "45_centrosome_centrioles_and_spindle_apparatus",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["9_plus_0_vs_9_plus_2_array_confusion", "centriole_basal_body_relationship_error"],
        "hints": [
            "Centrioles have a 9+0 triplet microtubule architecture without central microtubules.",
            "Cilia and flagella shafts possess a 9+2 doublet architecture.",
            "The basal body at the base of a cilium is structurally identical to a centriole.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify microtubule arrangement in centrioles: 9 triplets (9+0 array).\n"
            "Step 2: Identify role at the base of cilia/flagella: basal body.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall 9+0 triplet structure of centrioles",
            "Relate to basal body formation",
            f"Select: {correct}",
        ],
    }


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_cytoskeleton_microfilaments_and_microtubules: Cytoskeleton components & cyclosis."""
    rng = random.Random(seed)
    prompt = (
        "Cytoplasmic streaming (cyclosis)—the directed circular flow of cytosol and chloroplasts observed in living "
        "plant cells like Elodea—is actively driven by interactions between which cytoskeletal element and motor protein?"
    )
    correct = "Actin microfilaments interacting with myosin motor proteins"
    distractors = [
        "Tubulin microtubules interacting with dynein and kinesin motors only",
        "Cellulose microfibrils interacting with pectin cement in the cell wall",
        "Keratin intermediate filaments interacting with histone chromatin proteins",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_46",
        "archetype": "46_cytoskeleton_microfilaments_and_microtubules",
        "subskill": "46_cytoskeleton_microfilaments_and_microtubules",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["cyclosis_mechanism_confusion", "microfilament_microtubule_distinction_error"],
        "hints": [
            "Cyclosis distributes nutrients and organelles around large plant cells.",
            "Actin microfilaments are the thinnest cytoskeletal fibers (~7 nm).",
            "Actin-myosin interactions drive streaming, amoeboid movement, and cleavage furrows.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify mechanism of cyclosis/cytoplasmic streaming.\n"
            "Step 2: Recognize actin microfilaments and myosin motor proteins as the motor machinery.\n"
            "Step 3: Confirm choice."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify cytoplasmic streaming (cyclosis)",
            "Assign to actin-myosin motor system",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 47-50: COMPARATIVE MATRICES, SIZE LIMITS & SYNTHESIS
# ============================================================================

def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_plant_vs_animal_cells_comparative_matrix: Comprehensive comparative matrix."""
    rng = random.Random(seed)
    criteria = [
        ("carbohydrate storage", "Starch granules (chloroplasts/amyloplasts)", "Glycogen granules (cytosol)", "Plants store starch; animals store glycogen"),
        ("cytokinesis mechanism", "Formation of a cell plate (phragmoplast) developing into a new cell wall", "Cleavage furrow constriction mediated by a contractile ring of actin microfilaments", "Cell plate in plants vs cleavage furrow in animals"),
        ("intercellular communication", "Plasmodesmata (cytoplasmic channels across primary walls)", "Gap junctions (connexin protein channels)", "Plasmodesmata in plants vs gap junctions in animals"),
    ]
    criterion, plant_val, animal_val, rationale = rng.choice(criteria)

    prompt = (
        f"In a comparative cytological analysis between plant and animal cells, which row correctly contrasts "
        f"their characteristics regarding {criterion}?"
    )
    correct = f"Plant cells: {plant_val}; Animal cells: {animal_val}"
    distractors = [
        f"Plant cells: {animal_val}; Animal cells: {plant_val}",
        f"Both plant and animal cells exhibit {plant_val} exclusively",
        f"Neither plant nor animal cells possess {criterion}",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_47",
        "archetype": "47_plant_vs_animal_cells_comparative_matrix",
        "subskill": "47_plant_vs_animal_cells_comparative_matrix",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "tabular_matrix",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["plant_animal_storage_confusion", "cytokinesis_mechanism_inversion"],
        "hints": [
            f"Consider how plant cells differ fundamentally from animal cells regarding {criterion}.",
            rationale,
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Review criterion: {criterion}.\nStep 2: {rationale}.\nStep 3: State correct row: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Evaluate {criterion}",
            "Contrast plant vs animal cellular traits",
            f"Select: {correct}",
        ],
    }


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_surface_area_to_volume_ratio_and_cell_size_limits: SA:V ratio calculation SVG."""
    rng = random.Random(seed)
    side_small = rng.choice([10, 20])
    side_large = side_small * rng.choice([2, 3])

    sa_small = 6 * (side_small ** 2)
    vol_small = side_small ** 3
    ratio_small = sa_small / vol_small

    sa_large = 6 * (side_large ** 2)
    vol_large = side_large ** 3
    ratio_large = sa_large / vol_large

    ratio_small_str = f"{str(round(ratio_small, 2)).replace('.', '{,}')}\\text{{ \\mu m}}^{{-1}}"
    ratio_large_str = f"{str(round(ratio_large, 2)).replace('.', '{,}')}\\text{{ \\mu m}}^{{-1}}"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Cell Size &amp; Surface-Area-to-Volume Ratio</text>'
        f'<rect x="60" y="70" width="40" height="40" fill="#bae6fd" stroke="#0284c7" stroke-width="2"/>'
        f'<polygon points="60,70 72,58 112,58 100,70" fill="#e0f2fe" stroke="#0284c7" stroke-width="1.5"/>'
        f'<polygon points="100,70 112,58 112,98 100,110" fill="#7dd3fc" stroke="#0284c7" stroke-width="1.5"/>'
        f'<text x="80" y="130" font-size="10" font-weight="bold" fill="#0369a1" text-anchor="middle">s = {side_small} um</text>'
        f'<text x="80" y="145" font-size="9" fill="#0369a1" text-anchor="middle">SA/V = {ratio_small:.2f}</text>'
        f'<rect x="220" y="50" width="100" height="100" fill="#fed7aa" stroke="#ea580c" stroke-width="2"/>'
        f'<polygon points="220,50 245,30 345,30 320,50" fill="#ffedd5" stroke="#ea580c" stroke-width="1.5"/>'
        f'<polygon points="320,50 345,30 345,130 320,150" fill="#fdba74" stroke="#ea580c" stroke-width="1.5"/>'
        f'<text x="270" y="170" font-size="10" font-weight="bold" fill="#c2410c" text-anchor="middle">s = {side_large} um</text>'
        f'<text x="270" y="185" font-size="9" fill="#c2410c" text-anchor="middle">SA/V = {ratio_large:.2f}</text>'
        f'<text x="220" y="220" font-size="10" fill="#475569" text-anchor="middle">As cell size increases, SA/V ratio decreases dramatically</text>'
        f'</svg>'
    )

    prompt = (
        f"Consider two hypothetical cubical cells: Cell X with side length $s = {side_small}\\text{{ \\mu m}}$ "
        f"and Cell Y with side length $s = {side_large}\\text{{ \\mu m}}$. Calculate the surface-area-to-volume "
        f"(SA/V) ratio of both cells and explain why eukaryotic cells are constrained to remain microscopic in size."
    )
    correct = (
        f"Cell X ratio = ${ratio_small_str}$, Cell Y ratio = ${ratio_large_str}$; as cells grow larger, volume increases "
        f"as the cube of the radius ($s^3$) while surface area increases only as the square ($s^2$), causing the SA/V ratio "
        f"to drop below the threshold needed for efficient diffusion of nutrients and metabolic wastes"
    )
    distractors = [
        f"Cell X ratio = ${ratio_large_str}$, Cell Y ratio = ${ratio_small_str}$; larger cells have more surface area relative to volume, causing cells to starve",
        f"Cell X ratio = $1{{,}}0$, Cell Y ratio = $1{{,}}0$; SA/V ratio remains invariant regardless of cell diameter",
        f"Cell X ratio = ${ratio_small_str}$, Cell Y ratio = ${ratio_large_str}$; larger cells divide because nuclear chromatin runs out of hydrogen bonds",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_48",
        "archetype": "48_surface_area_to_volume_ratio_and_cell_size_limits",
        "subskill": "48_surface_area_to_volume_ratio_and_cell_size_limits",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "bio_diagram",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": {
            "kind": "inline_svg",
            "svg": svg,
            "diagram_role": "context",
            "seed": seed,
            "cell_small_um": side_small,
            "cell_large_um": side_large,
            "ratio_small": ratio_small,
            "ratio_large": ratio_large,
        },
        "misconception_tags": ["sa_vol_ratio_scaling_error", "cell_size_limitation_misunderstanding"],
        "hints": [
            "Formula for cube: Surface Area = 6s^2, Volume = s^3, Ratio = 6/s.",
            f"Cell X ratio: $6 / {side_small} = {ratio_small:.2f}$. Cell Y ratio: $6 / {side_large} = {ratio_large:.2f}$.",
            "A small cell has a larger surface area per unit volume, facilitating rapid diffusion.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Compute ratio for Cell X: $\\text{{SA}}/\\text{{V}} = 6 / {side_small} = {ratio_small_str}$.\n"
            f"Step 2: Compute ratio for Cell Y: $\\text{{SA}}/\\text{{V}} = 6 / {side_large} = {ratio_large_str}$.\n"
            f"Step 3: Relate diminishing ratio to diffusion bottleneck: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Compute SA/V for side {side_small} um: {ratio_small:.2f}",
            f"Compute SA/V for side {side_large} um: {ratio_large:.2f}",
            "Explain diffusion limitation on cell size",
        ],
    }


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_capstone_cellular_ultrastructure_synthesis: Protein secretion pathway tracking."""
    rng = random.Random(seed)
    prompt = (
        "In a pulse-chase autoradiography experiment, living cells are briefly supplied with radioactive amino acids "
        "($^{3}\\text{H}$-leucine) and the radioactive signal is tracked over time. What is the chronological sequence of "
        "cellular organelles through which a secretory digestive enzyme travels before being discharged into the extracellular space?"
    )
    correct = "Bound Ribosome on Rough ER -> Rough ER Lumen -> Transport Vesicle -> Golgi cis face -> Golgi cisternae -> Golgi trans face -> Secretory Vesicle -> Exocytosis across Plasma Membrane"
    distractors = [
        "Free Cytosolic Ribosome -> Nucleus -> Nuclear Pore -> Mitochondrion -> Central Vacuole -> Cell Wall",
        "Golgi apparatus -> Rough ER -> Smooth ER -> Centrosome -> Lysosome -> Active Pump",
        "Plasma Membrane -> Pinocytic Vesicle -> Lysosome -> Mitochondrion Cristae -> Nucleolus",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_cells_{seed}_49",
        "archetype": "49_capstone_cellular_ultrastructure_synthesis",
        "subskill": "49_capstone_cellular_ultrastructure_synthesis",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["secretory_pathway_sequence_inversion", "endomembrane_system_traffic_error"],
        "hints": [
            "Proteins for secretion are translated by bound ribosomes directly into the rough ER lumen.",
            "Transport vesicles carry them from ER to the cis face of the Golgi body.",
            "After packaging, secretory vesicles fuse with the plasma membrane during exocytosis.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify site of initial translation of secretory proteins (bound ribosomes on rough ER).\n"
            "Step 2: Trace vesicular transport to Golgi apparatus (cis to trans face).\n"
            "Step 3: Follow secretory vesicle to plasma membrane exocytosis.\n"
            f"Step 4: Full pathway: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Trace translation on rough ER",
            "Trace processing in Golgi cisternae",
            "Trace exocytosis at plasma membrane",
            f"Select: {correct}",
        ],
    }


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_diagnostic_misconception_autopsy_cytology: Repair top 3 cytology misconceptions."""
    rng = random.Random(seed)
    misconception = rng.choice([
        (
            "A learner states: 'Plant cells carry out photosynthesis using chloroplasts during the day, so they do not contain mitochondria and do not perform cellular respiration.'",
            "Plant cells contain numerous active mitochondria and must perform aerobic cellular respiration continuously (24 hours a day) to generate ATP for cellular metabolism; chloroplasts only produce glucose when light is present",
            [
                "Plant cells convert chloroplasts into mitochondria every evening at sunset by shedding thylakoids",
                "Plant cells respire exclusively through their cellulose cell walls without requiring organelles",
                "Plant cells do not require ATP because turgor pressure supplies all cellular energy",
            ],
            "Mitochondria in plants misconception",
        ),
        (
            "A learner writes in an exam: 'The cell wall and the cell membrane are the same structure; both act as selectively permeable barriers that regulate which solutes enter the cell.'",
            "The cellulose cell wall is a non-living, rigid, and freely permeable fibrous meshwork, whereas the inner plasma membrane is a living, fluid, selectively permeable phospholipid bilayer with transport proteins",
            [
                "The cell wall is selectively permeable to ions, while the cell membrane is completely impermeable to all substances including water",
                "The cell wall is made of phospholipids, while the cell membrane is made of cellulose fibrils",
                "Both structures are completely impermeable and substances only cross via pinocytic vesicles",
            ],
            "Cell wall vs membrane permeability misconception",
        ),
        (
            "A learner argues: 'When a plant cell is placed in pure water, it will undergo endosmosis until it bursts, exactly like an animal red blood cell.'",
            "Plant cells possess a rigid cellulose cell wall that resists expansion; as water enters, internal turgor pressure builds until it equals osmotic pressure, halting net water intake at full turgidity without bursting",
            [
                "Plant cells absorb water until the tonoplast dissolves, releasing water harmlessly into the soil",
                "Plant cells burst immediately because the cell wall is softer and more elastic than animal membranes",
                "Plant cells actively pump water out of the cell using centrioles to prevent lysis",
            ],
            "Plant osmotic lysis misconception",
        ),
    ])
    flawed_stmt, correct, distractors, topic_tag = misconception
    options = [correct] + distractors
    rng.shuffle(options)

    prompt = (
        f"A diagnostic autopsy of student exam responses identified the following common misconception: "
        f"\"{flawed_stmt}\" "
        f"Which statement provides the rigorous, scientifically accurate correction?"
    )

    return {
        "id": f"ls10_cells_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_cytology",
        "subskill": "50_diagnostic_misconception_autopsy_cytology",
        "topic": "Cells the basic units of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "conceptual_scientific",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["cytology_diagnostic_autopsy", "plant_mitochondria_misconception", "cell_wall_permeability_confusion"],
        "hints": [
            "Evaluate the scientific flaw in the student statement.",
            f"Focus on the accurate biological reality regarding {topic_tag}.",
            "Compare prokaryotic vs eukaryotic and plant vs animal organelle functions to eliminate structurally impossible options.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Diagnose the error in the student response: {flawed_stmt}\n"
            f"Step 2: State the correct cytological mechanism: {correct}\n"
            f"Step 3: Confirm repair."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify flawed statement: {flawed_stmt}",
            "Provide rigorous factual correction",
            f"Select: {correct}",
        ],
    }


BUILDERS_26_50: Dict[str, Any] = {
    "26_simple_diffusion_concentration_gradient": build_subskill_26,
    "27_factors_affecting_diffusion_rate": build_subskill_27,
    "28_osmosis_water_potential_gradient": build_subskill_28,
    "29_osmosis_plant_cells_turgor_and_plasmolysis": build_subskill_29,
    "30_osmosis_animal_cells_crenation_and_lysis": build_subskill_30,
    "31_potato_osmoscope_experimental_investigation": build_subskill_31,
    "32_dialysis_tubing_model_osmometer": build_subskill_32,
    "33_facilitated_diffusion_carrier_and_channel_proteins": build_subskill_33,
    "34_active_transport_atp_driven_carrier_pumps": build_subskill_34,
    "35_bulk_transport_endocytosis_and_exocytosis": build_subskill_35,
    "36_nucleus_ultrastructure_and_genetic_control": build_subskill_36,
    "37_mitochondrion_ultrastructure_and_endosymbiosis": build_subskill_37,
    "38_chloroplast_ultrastructure_and_photosynthetic_phases": build_subskill_38,
    "39_plastid_interconversion_and_leucoplast_functions": build_subskill_39,
    "40_endoplasmic_reticulum_rough_vs_smooth_specialization": build_subskill_40,
    "41_ribosomes_protein_translation_machinery": build_subskill_41,
    "42_golgi_body_cisternae_and_vesicle_trafficking": build_subskill_42,
    "43_lysosomes_acid_hydrolases_and_cellular_autophagy": build_subskill_43,
    "44_vacuole_tonoplast_turgor_and_anthocyanin_storage": build_subskill_44,
    "45_centrosome_centrioles_and_spindle_apparatus": build_subskill_45,
    "46_cytoskeleton_microfilaments_and_microtubules": build_subskill_46,
    "47_plant_vs_animal_cells_comparative_matrix": build_subskill_47,
    "48_surface_area_to_volume_ratio_and_cell_size_limits": build_subskill_48,
    "49_capstone_cellular_ultrastructure_synthesis": build_subskill_49,
    "50_diagnostic_misconception_autopsy_cytology": build_subskill_50,
}

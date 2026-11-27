"""Life Sciences Grade 10 Term 1: The Chemistry of Life - Archetypes 01 to 25.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. The chemistry of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)

Archetypes 01-25:
01_water_molecular_polarity_hydrogen_bonding
02_water_thermal_properties_temperature_regulation
03_water_as_universal_solvent_and_reaction_medium
04_water_form_support_turgor_hydrostatic_skeleton
05_water_transport_and_lubrication_roles
06_minerals_macronutrients_vs_micronutrients
07_plant_minerals_nitrogen_phosphorus_potassium
08_plant_mineral_deficiencies_chlorosis_stunting
09_human_minerals_calcium_phosphorus_skeletal
10_human_mineral_deficiencies_anaemia_goitre_rickets
11_agricultural_fertilisers_npk_ratio_calculations
12_eutrophication_environmental_cascade_cycle
13_indigenous_knowledge_natural_fertilisers
14_organic_vs_inorganic_carbon_backbone_definition
15_carbohydrates_general_formula_and_elements
16_monosaccharides_glucose_fructose_galactose
17_monosaccharide_ring_structures_hexose
18_disaccharides_condensation_and_hydrolysis
19_disaccharides_maltose_sucrose_lactose
20_polysaccharides_starch_structure_and_storage
21_polysaccharides_glycogen_animal_storage
22_polysaccharides_cellulose_structural_wall
23_carbohydrates_structural_comparison_matrix
24_food_test_starch_iodine_investigation
25_food_test_reducing_sugars_benedicts_assay
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ============================================================================
# ARCHETYPES 01-05: WATER - INORGANIC MOLECULE OF LIFE
# ============================================================================

def build_subskill_01(seed: int) -> Dict[str, Any]:
    """01_water_molecular_polarity_hydrogen_bonding: Dipole structure and H-bonding."""
    rng = random.Random(seed)
    prompt = (
        "Water ($H_2O$) is an inorganic polar dipole. How does the electronegativity difference between oxygen and hydrogen "
        "give rise to hydrogen bonding between adjacent water molecules?"
    )
    correct = (
        "Oxygen exerts a stronger pull on shared electrons, acquiring a partial negative charge ($\\delta^-$) while hydrogen "
        "acquires a partial positive charge ($\\delta^+$); weak electrostatic attractions (hydrogen bonds) form between "
        "opposite partial charges of neighbouring molecules"
    )
    distractors = [
        "Hydrogen transfers electrons completely to oxygen, creating ionic lattices that remain permanently frozen at room temperature",
        "Oxygen and hydrogen share electrons equally, making water completely non-polar and insoluble to minerals",
        "Hydrogen atoms form covalent triple bonds between adjacent molecules, giving water an indestructible solid structure",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_01",
        "archetype": "01_water_molecular_polarity_hydrogen_bonding",
        "subskill": "01_water_molecular_polarity_hydrogen_bonding",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["water_polarity_ionic_confusion", "hydrogen_bonding_covalent_confusion"],
        "hints": [
            "Oxygen is far more electronegative than hydrogen.",
            "Water molecules are dipoles with delta-negative and delta-positive poles.",
            "Hydrogen bonds are intermolecular attractions, not covalent bonds within the molecule.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify the polar covalent nature of the O-H bond.\n"
            "Step 2: Note the partial charges: oxygen is delta-negative, hydrogen is delta-positive.\n"
            "Step 3: Deduce that intermolecular hydrogen bonding arises from these opposite partial charges."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain electronegativity difference in H2O",
            "Define delta-negative and delta-positive poles",
            f"Select: {correct}",
        ],
    }


def build_subskill_02(seed: int) -> Dict[str, Any]:
    """02_water_thermal_properties_temperature_regulation: Specific heat & evaporative cooling."""
    rng = random.Random(seed)
    mechanism = rng.choice(["specific_heat", "latent_heat"])

    if mechanism == "specific_heat":
        prompt = (
            "Water has a high specific heat capacity, requiring $4{,}184\\text{ J}$ of heat to raise the temperature of "
            "$1\\text{ g}$ of water by $1^\\circ\\text{C}$. What biological advantage does this thermal property provide to aquatic organisms and cellular cytoplasm?"
        )
        correct = (
            "Water absorbs and releases substantial amounts of thermal energy with minimal temperature changes, buffering cells and aquatic habitats against lethal fluctuations"
        )
        distractors = [
            "Water boils instantly upon exposure to direct sunlight, accelerating cellular mitosis",
            "Water prevents any chemical reactions from taking place at temperatures above $10^\\circ\\text{C}$",
            "Water forces all dissolved enzymes to undergo permanent thermal denaturation",
        ]
    else:
        prompt = (
            "Mammals sweat and plants transpire water vapor from leaves. Which physical property of water allows sweating and "
            "transpiration to act as effective evaporative cooling mechanisms?"
        )
        correct = (
            "High latent heat of vaporization; as water evaporates, it absorbs substantial thermal energy from skin or leaf surfaces to break hydrogen bonds, cooling the organism"
        )
        distractors = [
            "Low boiling point; water freezes on skin surfaces to form insulating frost layers",
            "Non-polar surface tension; water molecules dissolve fatty acids on skin to generate cold ions",
            "High density; heavy water droplets physically compress sweat glands to stop heat generation",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_02",
        "archetype": "02_water_thermal_properties_temperature_regulation",
        "subskill": "02_water_thermal_properties_temperature_regulation",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["specific_heat_vs_latent_heat_confusion", "evaporative_cooling_misconception"],
        "hints": [
            "Hydrogen bonding holds water molecules together tightly.",
            "Much thermal energy must be absorbed to break hydrogen bonds before temperature rises or phase changes.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify thermal property: {mechanism}.\nStep 2: Relate to thermal homeostasis.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze thermal property: {mechanism}",
            "Relate to physiological cooling/buffering",
            f"Select: {correct}",
        ],
    }


def build_subskill_03(seed: int) -> Dict[str, Any]:
    """03_water_as_universal_solvent_and_reaction_medium: Universal solvent & metabolism."""
    rng = random.Random(seed)
    prompt = (
        "Why is water termed the 'universal biological solvent', and why is an aqueous medium indispensable for cellular metabolism?"
    )
    correct = (
        "Water's polar dipole molecules surround and dissolve ionic and polar solutes by forming hydration shells, allowing reactants to collide freely and undergo enzymatic reactions"
    )
    distractors = [
        "Water dissolves non-polar waxes and cell membrane lipids completely, turning them into liquid cytoplasm",
        "Water provides the covalent carbon backbone for all amino acids synthesized in the nucleus",
        "Water is completely unreactive and chemically inert, preventing any metabolic enzymes from binding substrates",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_03",
        "archetype": "03_water_as_universal_solvent_and_reaction_medium",
        "subskill": "03_water_as_universal_solvent_and_reaction_medium",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["solvent_properties_confusion", "hydration_shell_misunderstanding"],
        "hints": [
            "Water dissolves salts, sugars, and amino acids because of its dipole structure.",
            "Metabolic reactions (like glycolysis) require dissolved reactants to collide with enzymes.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Recall dipole nature of water.\n"
            "Step 2: Note formation of hydration spheres around ions and polar molecules.\n"
            "Step 3: Recognize that aqueous dispersion enables metabolic collision kinetics."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain solvent mechanics via hydration shells",
            "Relate to cellular collision kinetics",
            f"Select: {correct}",
        ],
    }


def build_subskill_04(seed: int) -> Dict[str, Any]:
    """04_water_form_support_turgor_hydrostatic_skeleton: Form & support in plants and soft invertebrates."""
    rng = random.Random(seed)
    organism = rng.choice(["earthworm", "herbaceous_plant"])

    if organism == "earthworm":
        prompt = (
            "Soft-bodied invertebrates such as earthworms lack bones or external shells. How does water provide structural "
            "support and locomotion in these organisms?"
        )
        correct = (
            "Incompressible coelomic fluid acts as a hydrostatic skeleton; circular and longitudinal body-wall muscles contract against fluid pressure to maintain form and drive movement"
        )
        distractors = [
            "Water molecules freeze within the digestive tract, forming rigid ice rods that act as internal endoskeletons",
            "Water evaporates from the skin, leaving hard crystalline mineral deposits that support the body wall",
            "Water binds to chitin in the blood, converting the coelom into a rigid secondary xylem vessel",
        ]
    else:
        prompt = (
            "Non-woody herbaceous plants (such as lettuce or sunflower seedlings) rely heavily on water for mechanical support. "
            "What cellular mechanism keeps their stems and leaves upright?"
        )
        correct = (
            "Endosmosis fills the central vacuoles of parenchyma cells with water, generating internal turgor pressure that presses the protoplast firmly against the rigid cellulose cell wall"
        )
        distractors = [
            "Water molecules undergo condensation synthesis, turning into solid lignin crystals inside chloroplasts",
            "Water drains out of vacuoles into the soil, causing plasmolysis which stiffens the cell walls",
            "Water evaporates through stomata, creating an internal vacuum that pulls stems upward",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_04",
        "archetype": "04_water_form_support_turgor_hydrostatic_skeleton",
        "subskill": "04_water_form_support_turgor_hydrostatic_skeleton",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["hydrostatic_skeleton_confusion", "turgor_support_misunderstanding"],
        "hints": [
            "Water is practically incompressible under physiological pressures.",
            f"Consider how water generates support in {organism.replace('_', ' ')}s.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify organism type: {organism}.\nStep 2: Relate water incompressibility to mechanical support.\nStep 3: State correct mechanism: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze water incompressibility in {organism}",
            "Relate to turgor or hydrostatic skeleton",
            f"Select: {correct}",
        ],
    }


def build_subskill_05(seed: int) -> Dict[str, Any]:
    """05_water_transport_and_lubrication_roles: Transport media & biological lubricants."""
    rng = random.Random(seed)
    prompt = (
        "Water serves critical roles as a transport medium and biological lubricant in humans. Which row accurately "
        "pairs a water-based transport medium with a water-based lubricating fluid?"
    )
    correct = "Transport medium: Blood plasma (transports glucose, urea, and hormones); Lubricating fluid: Synovial fluid (reduces friction between articulating joint bones)"
    distractors = [
        "Transport medium: Synovial fluid; Lubricating fluid: Xylem sap",
        "Transport medium: Adipose tissue; Lubricating fluid: Hydroxyapatite bone matrix",
        "Transport medium: Bile salts; Lubricating fluid: Keratin fibrous layers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_05",
        "archetype": "05_water_transport_and_lubrication_roles",
        "subskill": "05_water_transport_and_lubrication_roles",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["body_fluids_function_confusion", "lubrication_transport_overlap"],
        "hints": [
            "Blood plasma is over 90% water and carries dissolved solutes around the body.",
            "Synovial fluid, mucus, saliva, and pleural fluid prevent friction between moving surfaces.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify transport fluids (blood plasma, lymph, xylem/phloem sap).\n"
            "Step 2: Identify lubricating fluids (synovial fluid, saliva, mucus).\n"
            "Step 3: Confirm valid pairing."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Distinguish transport from lubrication fluids",
            "Match blood plasma and synovial fluid",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 06-13: MINERALS, DEFICIENCY DISEASES & FERTILISERS
# ============================================================================

def build_subskill_06(seed: int) -> Dict[str, Any]:
    """06_minerals_macronutrients_vs_micronutrients: Macro vs micro mineral elements."""
    rng = random.Random(seed)
    prompt = (
        "In human and plant nutrition, dietary mineral elements are classified into macronutrients and micronutrients (trace elements). "
        "What is the defining scientific criterion separating these two categories?"
    )
    correct = (
        "Macronutrients are required in large quantities daily (grams or hundreds of milligrams); micronutrients (trace elements) are required only in minute trace quantities (micrograms to few milligrams)"
    )
    distractors = [
        "Macronutrients are organic molecules containing carbon rings; micronutrients are inorganic gases lacking mass",
        "Macronutrients can only be synthesized by plants; micronutrients can only be absorbed by animal kidneys",
        "Macronutrients are toxic in any amount; micronutrients must make up over 90% of total dietary energy intake",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_06",
        "archetype": "06_minerals_macronutrients_vs_micronutrients",
        "subskill": "06_minerals_macronutrients_vs_micronutrients",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["macro_micro_nutrient_definition_error", "mineral_organic_confusion"],
        "hints": [
            "The prefix 'macro' means large; 'micro' means small.",
            "Both macronutrients and micronutrients are essential, but in vastly different daily quantities.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Review definition of macro vs micronutrients.\nStep 2: Note requirement threshold (grams vs micrograms).\nStep 3: Confirm: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            "Define macronutrients and micronutrients",
            "Distinguish daily requirement thresholds",
            f"Select: {correct}",
        ],
    }


def build_subskill_07(seed: int) -> Dict[str, Any]:
    """07_plant_minerals_nitrogen_phosphorus_potassium: Roles of N, P, K in plants."""
    rng = random.Random(seed)
    element = rng.choice(["nitrogen", "phosphorus", "potassium"])

    if element == "nitrogen":
        prompt = "Why is nitrogen (absorbed as nitrates, $NO_3^-$) an indispensable macronutrient for healthy plant development?"
        correct = "Nitrogen is a structural component of all amino acids, proteins, nucleic acids (DNA/RNA), and the green photosynthetic pigment chlorophyll"
        distractors = [
            "Nitrogen serves as the primary structural lipid of secondary xylem cell walls",
            "Nitrogen acts as the sole solvent in vacuolar sap for starch dissolution",
            "Nitrogen binds carbon dioxide directly to form cellulose without light",
        ]
    elif element == "phosphorus":
        prompt = "Why is phosphorus (absorbed as phosphates, $H_2PO_4^-$) vital for plant cellular physiology?"
        correct = "Phosphorus forms the high-energy bonds of ATP, the sugar-phosphate backbone of nucleic acids, and the phospholipid bilayer of all cell membranes"
        distractors = [
            "Phosphorus is the central metal ion coordinating light absorption in chlorophyll",
            "Phosphorus forms the extracellular pectin cement holding cell walls together",
            "Phosphorus dissolves cuticle wax to allow stomatal transpiration",
        ]
    else:
        prompt = "What is the primary physiological role of potassium ($K^+$) in green plant tissues?"
        correct = "Potassium acts as an osmotic regulator controlling the opening and closing of stomata via guard cell turgor, and acts as an enzyme activator for protein synthesis"
        distractors = [
            "Potassium forms the peptide bonds of structural proteins in root hairs",
            "Potassium is converted directly into sucrose during the Calvin cycle",
            "Potassium is the chief constituent of middle lamella calcium pectate",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_07",
        "archetype": "07_plant_minerals_nitrogen_phosphorus_potassium",
        "subskill": "07_plant_minerals_nitrogen_phosphorus_potassium",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["npk_plant_role_confusion", "potassium_stomata_mechanism_error"],
        "hints": [
            f"Think about the biochemical molecules that contain {element}.",
            f"Nitrogen is in proteins/chlorophyll; phosphorus is in ATP/DNA; potassium controls stomata.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify mineral: {element}.\nStep 2: Match to biochemical pathway or organelle.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Recall physiological role of {element}",
            "Assign to corresponding plant process",
            f"Select: {correct}",
        ],
    }


def build_subskill_08(seed: int) -> Dict[str, Any]:
    """08_plant_mineral_deficiencies_chlorosis_stunting: Plant deficiency symptoms."""
    rng = random.Random(seed)
    symptoms = [
        ("nitrogen", "Stunted vegetative growth and generalized chlorosis (uniform yellowing of leaves starting in older foliage)", "Nitrogen deficiency hinders protein synthesis and causes premature chlorophyll degradation"),
        ("phosphorus", "Stunted root system development and leaves developing a dark green colour with prominent purple or bronze pigmentation", "Phosphorus deficiency impairs ATP-dependent root elongation and leads to anthocyanin accumulation"),
        ("potassium", "Yellowing of leaf margins that scorch and turn brown (marginal necrosis), with weakened stems prone to lodging", "Potassium deficiency impairs stomatal osmoregulation and carbohydrate transport"),
        ("magnesium", "Interveinal chlorosis (yellowing of leaf tissue between green veins) in older leaves", "Magnesium is the central coordinating atom in chlorophyll molecules; lacking it halts chlorophyll synthesis"),
    ]
    elem, symp, rationale = rng.choice(symptoms)

    prompt = (
        f"A maize farmer observes that crop plants exhibit the following diagnostic deficiency symptoms: "
        f"\"{symp}\". Which essential mineral element is lacking in the soil?"
    )
    correct = elem.capitalize()
    distractors = [s[0].capitalize() for s in symptoms if s[0] != elem]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_08",
        "archetype": "08_plant_mineral_deficiencies_chlorosis_stunting",
        "subskill": "08_plant_mineral_deficiencies_chlorosis_stunting",
        "topic": "The chemistry of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "practical_agricultural",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["chlorosis_nitrogen_vs_magnesium_confusion", "phosphorus_purple_leaves_misunderstanding"],
        "hints": [
            "Match the visual leaf symptom to the specific mineral deficiency.",
            "Consider which mineral is a core component of chlorophyll versus ATP/nucleic acids versus stomatal osmoregulation.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Analyze visual symptoms: {symp}.\nStep 2: {rationale}.\nStep 3: Correct deficient element: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze symptom: {symp}",
            f"Match to deficient element: {correct}",
            f"Select: {correct}",
        ],
    }


def build_subskill_09(seed: int) -> Dict[str, Any]:
    """09_human_minerals_calcium_phosphorus_skeletal: Calcium and phosphorus in human body."""
    rng = random.Random(seed)
    prompt = (
        "Approximately $99\\%$ of total body calcium and $85\\%$ of phosphorus are sequestered in the human skeleton. "
        "In addition to forming hard hydroxyapatite bone mineral, what non-skeletal physiological functions do calcium ions ($Ca^{2+}$) perform?"
    )
    correct = "Essential cofactor in the blood clotting cascade, transmission of nerve impulses across synapses, and muscle fiber contraction"
    distractors = [
        "Primary fuel substrate for glycolysis producing pyruvate in red blood cells",
        "Carries oxygen gas in erythrocytes in place of iron haemoglobin",
        "Synthesizes lipid steroid hormones in the smooth endoplasmic reticulum",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_09",
        "archetype": "09_human_minerals_calcium_phosphorus_skeletal",
        "subskill": "09_human_minerals_calcium_phosphorus_skeletal",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["calcium_role_beyond_bones_error", "blood_clotting_calcium_link_confusion"],
        "hints": [
            "Calcium is vital for bone hardness, but free calcium ions in blood plasma are essential for survival.",
            "Without calcium, prothrombin cannot convert to thrombin during blood coagulation.",
            "Calcium also triggers actin-myosin interaction in contracting muscle fibers.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Review physiological roles of calcium in humans.\n"
            "Step 2: Identify non-skeletal roles: clotting cofactor, synaptic transmission, muscle contraction.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify non-skeletal functions of calcium",
            "Cite blood clotting, nerve transmission, and muscle contraction",
            f"Select: {correct}",
        ],
    }


def build_subskill_10(seed: int) -> Dict[str, Any]:
    """10_human_mineral_deficiencies_anaemia_goitre_rickets: Human mineral deficiency diseases."""
    rng = random.Random(seed)
    pairs = [
        ("iron", "Anaemia", "fatigue, pale skin, weakness, and shortness of breath due to impaired haemoglobin synthesis and reduced oxygen delivery to tissues"),
        ("iodine", "Goitre", "enlargement of the thyroid gland in the neck due to insufficient synthesis of thyroxine hormone"),
        ("calcium", "Rickets in children (osteomalacia in adults)", "soft, weak, malformed leg bones that bend under body weight due to poor mineralisation"),
    ]
    mineral, disease, symptoms = rng.choice(pairs)

    prompt = (
        f"A medical clinic patient presents with: \"{symptoms}\". "
        f"Which dietary mineral deficiency is the root cause of this condition ({disease})?"
    )
    correct = mineral.capitalize()
    distractors = [p[0].capitalize() for p in pairs if p[0] != mineral] + ["Sodium", "Potassium"]
    options = [correct] + distractors[:3]
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_10",
        "archetype": "10_human_mineral_deficiencies_anaemia_goitre_rickets",
        "subskill": "10_human_mineral_deficiencies_anaemia_goitre_rickets",
        "topic": "The chemistry of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "clinical_diagnostic",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["anaemia_iron_link_confusion", "goitre_iodine_deficiency_error"],
        "hints": [
            f"Relate {disease} to the lacking trace or macro mineral.",
            "Consider which essential mineral supports oxygen-carrying pigment synthesis, thyroid hormone production, or bone mineralisation.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Diagnose condition: {disease}.\nStep 2: Identify deficient dietary mineral.\nStep 3: Correct mineral: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify symptoms of {disease}",
            f"Match to deficient mineral: {correct}",
            f"Select: {correct}",
        ],
    }


def build_subskill_11(seed: int) -> Dict[str, Any]:
    """11_agricultural_fertilisers_npk_ratio_calculations: Calculating % from NPK ratios."""
    rng = random.Random(seed)
    r_n = rng.choice([2, 3])
    r_p = rng.choice([1, 2])
    r_k = rng.choice([4, 5])
    total_parts = r_n + r_p + r_k
    total_pct = rng.choice([24, 28, 30])  # Total nutrient % in bag

    # Target nutrient
    target = rng.choice(["nitrogen", "phosphorus", "potassium"])
    if target == "nitrogen":
        parts = r_n
    elif target == "phosphorus":
        parts = r_p
    else:
        parts = r_k

    nutrient_pct = round((parts / total_parts) * total_pct, 1)
    target_str = str(nutrient_pct).replace('.', '{,}')

    prompt = (
        f"A commercial agricultural fertilizer bag is labeled with the formulation ratio: "
        f"${r_n}:{r_p}:{r_k}({total_pct})$. "
        f"Calculate the actual percentage of {target} present in this fertilizer."
    )
    correct = f"${target_str}\\%$"
    distractors = [
        f"${str(round((parts / total_parts) * 100, 1)).replace('.', '{,}')}\\%$",
        f"${str(round(total_pct - nutrient_pct, 1)).replace('.', '{,}')}\\%$",
        f"${str(round(nutrient_pct / 2, 1)).replace('.', '{,}')}\\%$",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_11",
        "archetype": "11_agricultural_fertilisers_npk_ratio_calculations",
        "subskill": "11_agricultural_fertilisers_npk_ratio_calculations",
        "topic": "The chemistry of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "mathematical_biology",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["npk_ratio_total_sum_error", "fertiliser_percentage_inversion"],
        "hints": [
            f"The formulation ratio is N:P:K({total_pct}% active nutrients).",
            f"Total ratio parts: ${r_n} + {r_p} + {r_k} = {total_parts}$.",
            f"Fraction of {target}: ${parts} / {total_parts}$. Multiply by total percentage: $({parts} / {total_parts}) \\times {total_pct}\\% = {target_str}\\%$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Calculate total ratio parts: ${r_n} + {r_p} + {r_k} = {total_parts}$.\n"
            f"Step 2: Identify parts of {target}: {parts} parts.\n"
            f"Step 3: Calculate percentage: $\\frac{{{parts}}}{{{total_parts}}} \\times {total_pct}\\% = {correct}$."
        ),
        "canonical_solution": f"$\\text{{Percentage}} = ({parts} / {total_parts}) \\times {total_pct}\\% = {correct}$.",
        "solution_steps": [
            f"Sum ratio parts: {r_n} + {r_p} + {r_k} = {total_parts}",
            f"Compute fraction for {target}: {parts} / {total_parts}",
            f"Multiply by {total_pct}%: {correct}",
        ],
    }


def build_subskill_12(seed: int) -> Dict[str, Any]:
    """12_eutrophication_environmental_cascade_cycle: Eutrophication flowchart SVG."""
    rng = random.Random(seed)
    
    svg = (
        f'<svg viewBox="0 0 460 250" width="100%" height="250" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="460" height="250" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="230" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Eutrophication Environmental Cascade</text>'
        f'<rect x="20" y="45" width="120" height="40" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5" rx="4"/>'
        f'<text x="80" y="68" font-size="9" font-weight="bold" fill="#854d0e" text-anchor="middle">1. Fertiliser Runoff</text>'
        f'<line x1="140" y1="65" x2="170" y2="65" stroke="#0f172a" stroke-width="2" marker-end="url(#arr)"/>'
        f'<rect x="170" y="45" width="120" height="40" fill="#bbf7d0" stroke="#16a34a" stroke-width="1.5" rx="4"/>'
        f'<text x="230" y="68" font-size="9" font-weight="bold" fill="#14532d" text-anchor="middle">2. Algal Bloom</text>'
        f'<line x1="290" y1="65" x2="320" y2="65" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="320" y="45" width="120" height="40" fill="#fed7aa" stroke="#ea580c" stroke-width="1.5" rx="4"/>'
        f'<text x="380" y="68" font-size="9" font-weight="bold" fill="#7c2d12" text-anchor="middle">3. Submerged Plants Die</text>'
        f'<line x1="380" y1="85" x2="380" y2="135" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="320" y="135" width="120" height="40" fill="#e9d5ff" stroke="#9333ea" stroke-width="1.5" rx="4"/>'
        f'<text x="380" y="158" font-size="9" font-weight="bold" fill="#581c87" text-anchor="middle">4. Bacterial Boom</text>'
        f'<line x1="320" y1="155" x2="290" y2="155" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="170" y="135" width="120" height="40" fill="#fecdd3" stroke="#e11d48" stroke-width="1.5" rx="4"/>'
        f'<text x="230" y="158" font-size="9" font-weight="bold" fill="#881337" text-anchor="middle">5. Dissolved O2 Depleted</text>'
        f'<line x1="170" y1="155" x2="140" y2="155" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="20" y="135" width="120" height="40" fill="#cbd5e1" stroke="#475569" stroke-width="1.5" rx="4"/>'
        f'<text x="80" y="158" font-size="9" font-weight="bold" fill="#0f172a" text-anchor="middle">6. Aquatic Hypoxia &amp; Death</text>'
        f'<text x="230" y="225" font-size="10" fill="#475569" text-anchor="middle">Nutrient enrichment triggers complete ecological collapse</text>'
        f'</svg>'
    )

    prompt = (
        "Excess synthetic agricultural nitrogen and phosphorus fertilisers leach into aquatic ecosystems such as dams and rivers. "
        "What is the chronological sequence of biological events leading to aquatic hypoxia during eutrophication?"
    )
    correct = (
        "Nutrient enrichment -> Rapid algal bloom on surface -> Sunlight blocked causing submerged plants to die -> Aerobic bacteria decompose dead organic biomass -> Dissolved oxygen is depleted -> Fish and aquatic invertebrates die from asphyxiation"
    )
    distractors = [
        "Nutrient enrichment -> Direct poisoning of fish by nitrogen gas -> Algae absorb all water causing the dam to dry up -> Bacteria synthesize new water",
        "Nutrient enrichment -> Submerged plants overgrow -> Oxygen supersaturates the water -> Fish explode from hyperoxia",
        "Nutrient enrichment -> Algae convert into predatory zooplankton -> Fish are eaten directly by giant amoebae",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_12",
        "archetype": "12_eutrophication_environmental_cascade_cycle",
        "subskill": "12_eutrophication_environmental_cascade_cycle",
        "topic": "The chemistry of life",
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
            "process": "eutrophication_cascade",
        },
        "misconception_tags": ["eutrophication_sequence_inversion", "algae_oxygen_consumption_myth"],
        "hints": [
            "Algae themselves do not deplete oxygen while alive in sunlight; it is the aerobic DECOMPOSERS (bacteria) feeding on dead algae that consume dissolved oxygen.",
            "Decomposition spikes Biological Oxygen Demand (BOD), driving dissolved O2 levels to near zero.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify initial trigger: fertilizer nutrient enrichment (N and P).\n"
            "Step 2: Trace surface algal bloom and subsequent light blockage.\n"
            "Step 3: Follow bacterial decomposition and dissolved O2 depletion leading to fish death.\n"
            f"Step 4: Confirm sequence: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Trace algal bloom from nutrient enrichment",
            "Explain light blockage and plant death",
            "Explain bacterial oxygen consumption causing fish asphyxiation",
            f"Select: {correct}",
        ],
    }


def build_subskill_13(seed: int) -> Dict[str, Any]:
    """13_indigenous_knowledge_natural_fertilisers: Organic manure & crop rotation."""
    rng = random.Random(seed)
    practice = rng.choice(["crop_rotation", "compost_kraal_manure"])

    if practice == "crop_rotation":
        prompt = (
            "In traditional African agro-ecological farming systems, subsistence farmers routinely practice crop rotation, "
            "alternating maize with leguminous crops such as cowpeas, groundnuts, or beans. How does this indigenous practice "
            "naturally replenish soil fertility without chemical synthetic fertilisers?"
        )
        correct = (
            "Legume root nodules harbour symbiotic nitrogen-fixing bacteria (Rhizobium) that convert inert atmospheric nitrogen gas (N2) into bioavailable ammonium and nitrates in the soil"
        )
        distractors = [
            "Cowpea plants synthesize synthetic urea crystals directly in their floral nectar and secrete them through roots",
            "Legumes absorb toxic heavy metals and transform them into radioactive isotopes that sterilize weed seeds",
            "Bean roots physically crush quartz stones to release potassium ions directly into the groundwater",
        ]
    else:
        prompt = (
            "Why is the application of decomposed compost and livestock kraal manure biologically advantageous over synthetic "
            "chemical fertilisers for long-term soil structure and sustainable agricultural yield?"
        )
        correct = (
            "Organic manure adds humus which improves soil water-retention capacity, promotes beneficial microbial soil fauna, and releases mineral ions slowly without risking sudden toxic runoff"
        )
        distractors = [
            "Kraal manure contains pure hydrochloric acid that instantly dissolves all soil minerals into gas",
            "Compost completely eliminates the need for water, allowing crops to grow in totally dry sand",
            "Organic manure permanently stops plant cellular respiration so that crops live forever",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_13",
        "archetype": "13_indigenous_knowledge_natural_fertilisers",
        "subskill": "13_indigenous_knowledge_natural_fertilisers",
        "topic": "The chemistry of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "indigenous_knowledge_systems",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["nitrogen_fixation_rhizobium_confusion", "organic_vs_synthetic_fertiliser_error"],
        "hints": [
            "Legumes form mutualistic symbioses with Rhizobium bacteria.",
            "Organic matter creates humus, improving soil structure and aeration.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify indigenous agricultural practice: {practice}.\nStep 2: Identify scientific rationale.\nStep 3: State correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze sustainable practice: {practice}",
            "Explain biological mechanism (Rhizobium / humus)",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 14-25: ORGANIC MACROMOLECULES & CARBOHYDRATES
# ============================================================================

def build_subskill_14(seed: int) -> Dict[str, Any]:
    """14_organic_vs_inorganic_carbon_backbone_definition: Carbon versatility & definitions."""
    rng = random.Random(seed)
    prompt = (
        "What defines an organic compound in biological sciences, and what chemical property of carbon allows it to "
        "form the skeleton of diverse macromolecules (carbohydrates, lipids, proteins, and nucleic acids)?"
    )
    correct = (
        "Organic compounds contain carbon bonded to hydrogen (and often oxygen, nitrogen); carbon's tetravalency (4 valence electrons) allows it to form four stable covalent bonds in chains, branches, and rings"
    )
    distractors = [
        "Organic compounds consist purely of water and mineral salts; carbon is completely unreactive",
        "Organic compounds must contain carbon bonded to chlorine; carbon forms ionic bonds with 8 electrons",
        "Organic compounds are produced exclusively inside rocks via radioactive half-life decay",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_14",
        "archetype": "14_organic_vs_inorganic_carbon_backbone_definition",
        "subskill": "14_organic_vs_inorganic_carbon_backbone_definition",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["organic_definition_co2_exception_confusion", "carbon_tetravalency_misunderstanding"],
        "hints": [
            "Carbon has atomic number 6 with 4 valence electrons.",
            "It forms covalent bonds (catenation).",
            "Molecules like CO2 and carbonates are considered inorganic exceptions because they lack C-H bonds.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Define organic compound (C-H containing macromolecules).\n"
            "Step 2: Explain carbon tetravalency (4 covalent bonds, catenation).\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Define organic chemistry in biology",
            "Cite carbon tetravalency and covalent bonding",
            f"Select: {correct}",
        ],
    }


def build_subskill_15(seed: int) -> Dict[str, Any]:
    """15_carbohydrates_general_formula_and_elements: Empirical ratio & elements."""
    rng = random.Random(seed)
    prompt = (
        "Carbohydrates are organic macromolecules consisting of carbon, hydrogen, and oxygen. What is the characteristic "
        "empirical hydrogen-to-oxygen atomic ratio in carbohydrates, and what is their primary cellular role?"
    )
    correct = (
        "Hydrogen to oxygen ratio of $2:1$ (identical to water, general empirical formula $(CH_2O)_n$); primarily serve as cellular respiration energy substrates and structural support"
    )
    distractors = [
        "Hydrogen to oxygen ratio of $1:1$; primarily serve as antibodies for immune protection",
        "Hydrogen to oxygen ratio of $10:1$; primarily serve as genetic templates inside the nucleus",
        "Hydrogen to oxygen ratio of $1:4$; primarily serve as fat-soluble vitamin carriers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_15",
        "archetype": "15_carbohydrates_general_formula_and_elements",
        "subskill": "15_carbohydrates_general_formula_and_elements",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["carbohydrate_ratio_lipid_confusion", "carbohydrate_formula_inversion"],
        "hints": [
            "Carbo = carbon; hydrate = water (H2O).",
            "In glucose ($C_6H_{12}O_6$), notice $12:6 = 2:1$.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Check elements in carbohydrates: C, H, O.\n"
            "Step 2: Identify H:O ratio: 2:1.\n"
            "Step 3: State cellular role: primary fuel substrate."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall carbohydrate empirical formula (CH2O)n",
            "Establish H:O ratio as 2:1",
            f"Select: {correct}",
        ],
    }


def build_subskill_16(seed: int) -> Dict[str, Any]:
    """16_monosaccharides_glucose_fructose_galactose: Monomer hexoses."""
    rng = random.Random(seed)
    prompt = (
        "Glucose, fructose, and galactose all share the identical molecular formula $C_6H_{12}O_6$. What term defines "
        "molecules that share the same molecular formula but have different structural arrangements, and what is glucose's direct role in respiration?"
    )
    correct = (
        "Structural isomers; glucose is the universal monomer broken down during glycolysis in cellular respiration to yield ATP"
    )
    distractors = [
        "Polypeptides; glucose is a hormone that hydrolyzes starch in plant roots",
        "Isotopes; glucose is a radioactive marker used to test for protein denaturation",
        "Hydrophobic polymers; glucose forms the waterproof cuticle on xerophytic leaves",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_16",
        "archetype": "16_monosaccharides_glucose_fructose_galactose",
        "subskill": "16_monosaccharides_glucose_fructose_galactose",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["isomer_isotope_confusion", "monosaccharide_structure_error"],
        "hints": [
            "Molecules with the same formula but different atom arrangements are structural isomers.",
            "Glucose is an aldohexose; fructose is a ketohexose.",
            "Glucose is the primary respiratory fuel for all cells.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify chemical relationship between C6H12O6 sugars (structural isomers).\n"
            "Step 2: Identify glucose biological role (respiratory substrate for ATP production).\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Define structural isomers",
            "Relate glucose to ATP cellular respiration",
            f"Select: {correct}",
        ],
    }


def build_subskill_17(seed: int) -> Dict[str, Any]:
    """17_monosaccharide_ring_structures_hexose: Alpha-D-glucose hexose ring SVG."""
    rng = random.Random(seed)
    carbon_target = rng.choice([1, 4, 6])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Hexose Ring: Alpha-D-Glucose (C6H12O6)</text>'
        f'<polygon points="220,60 280,95 280,165 220,200 160,165 160,95" fill="#e0f2fe" stroke="#0284c7" stroke-width="2.5"/>'
        f'<circle cx="280" cy="95" r="8" fill="#ef4444"/>'
        f'<text x="280" y="99" font-size="9" font-weight="bold" fill="#ffffff" text-anchor="middle">O</text>'
        f'<text x="295" y="170" font-size="11" font-weight="bold" fill="#0f172a">C-1</text>'
        f'<text x="220" y="218" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">C-2</text>'
        f'<text x="145" y="170" font-size="11" font-weight="bold" fill="#0f172a">C-3</text>'
        f'<text x="145" y="95" font-size="11" font-weight="bold" fill="#0f172a">C-4</text>'
        f'<text x="220" y="50" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">C-5</text>'
        f'<text x="210" y="32" font-size="10" font-weight="bold" fill="#15803d">C-6 (CH2OH)</text>'
        f'</svg>'
    )

    if carbon_target == 1:
        prompt = (
            "Examine the hexose ring structure of glucose. Which carbon atom (C-1) forms the reactive reducing group "
            "that reacts with Benedict's reagent and participates in alpha-1,4-glycosidic bonds?"
        )
        correct = "Carbon-1 (the anomeric carbon adjacent to the ring oxygen atom)"
        distractors = [
            "Carbon-6 (situated in the protruding -CH2OH side group)",
            "Carbon-3 (the central carbon opposite to the ring oxygen)",
            "Carbon-5 (the carbon holding the phosphate ester bond)",
        ]
    elif carbon_target == 4:
        prompt = (
            "In the hexose ring structure of glucose, which carbon atom (C-4) provides the hydroxyl group that condenses "
            "with Carbon-1 of an adjacent glucose unit to form the unbranched alpha-1,4-glycosidic chains of maltose and starch?"
        )
        correct = "Carbon-4 (situated opposite to Carbon-1 across the pyranose ring)"
        distractors = [
            "Carbon-2 (situated next to the anomeric carbon)",
            "Carbon-6 (situated above the ring plane)",
            "The ring oxygen atom itself",
        ]
    else:
        prompt = (
            "In the hexose structure of glucose, which carbon atom forms the protruding side-chain ($-CH_2OH$) "
            "and participates in forming alpha-1,6-glycosidic branch points in glycogen and amylopectin?"
        )
        correct = "Carbon-6 (the exocyclic carbon atom attached to Carbon-5)"
        distractors = [
            "Carbon-1 (the anomeric ring carbon)",
            "Carbon-3 (the internal ring carbon)",
            "Carbon-2 (the carbon holding an equatorial hydroxyl group)",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_17",
        "archetype": "17_monosaccharide_ring_structures_hexose",
        "subskill": "17_monosaccharide_ring_structures_hexose",
        "topic": "The chemistry of life",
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
            "carbon_target": carbon_target,
        },
        "misconception_tags": ["glucose_ring_carbon_locant_confusion", "glycosidic_bond_carbon_numbering_error"],
        "hints": [
            "Carbon numbering starts from the right of the ring oxygen (C-1) and proceeds clockwise to C-5, with C-6 outside the ring.",
            f"Focus on Carbon-{carbon_target}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Locate Carbon-{carbon_target} on the pyranose ring.\n"
            f"Step 2: Identify its biochemical bonding role in carbohydrates.\n"
            f"Step 3: Correct answer: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            f"Locate Carbon-{carbon_target} on pyranose ring",
            "Identify biochemical participation in glycosidic linkage",
            f"Select: {correct}",
        ],
    }


def build_subskill_18(seed: int) -> Dict[str, Any]:
    """18_disaccharides_condensation_and_hydrolysis: Condensation vs hydrolysis reactions."""
    rng = random.Random(seed)
    reaction_type = rng.choice(["condensation", "hydrolysis"])

    if reaction_type == "condensation":
        prompt = (
            "When two glucose molecules join together to form the disaccharide maltose, what type of chemical reaction "
            "occurs and what inorganic by-product is eliminated?"
        )
        correct = "Condensation synthesis (dehydration reaction); one molecule of water ($H_2O$) is eliminated as a glycosidic bond forms"
        distractors = [
            "Hydrolysis reaction; one molecule of water ($H_2O$) is consumed to split the ring",
            "Decarboxylation reaction; one molecule of carbon dioxide ($CO_2$) is released",
            "Oxidative phosphorylation; two molecules of ATP are created from ADP",
        ]
    else:
        prompt = (
            "During human digestion in the small intestine, the enzyme maltase breaks down maltose into two glucose molecules. "
            "What type of chemical reaction takes place and what molecule is consumed?"
        )
        correct = "Hydrolysis reaction; one molecule of water ($H_2O$) is consumed to break the glycosidic bond"
        distractors = [
            "Condensation synthesis; one molecule of water ($H_2O$) is produced and released",
            "Polymerisation reaction; maltose is converted directly into cellulose fibers",
            "Fermentation; maltose is transformed into ethanol and carbon dioxide gas",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_18",
        "archetype": "18_disaccharides_condensation_and_hydrolysis",
        "subskill": "18_disaccharides_condensation_and_hydrolysis",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["condensation_hydrolysis_inversion", "water_role_in_digestion_confusion"],
        "hints": [
            "Condensation builds polymers and releases water ('makes water').",
            "Hydrolysis ('water-splitting') uses water to break chemical bonds during digestion.",
            f"Reaction: {reaction_type}.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify reaction direction: {reaction_type}.\nStep 2: Note water's role (produced in condensation, consumed in hydrolysis).\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Classify reaction as {reaction_type}",
            "Determine water involvement (eliminated vs consumed)",
            f"Select: {correct}",
        ],
    }


def build_subskill_19(seed: int) -> Dict[str, Any]:
    """19_disaccharides_maltose_sucrose_lactose: Monomer composition of disaccharides."""
    rng = random.Random(seed)
    disaccs = [
        ("Maltose (malt sugar)", "Glucose + Glucose", "formed during starch digestion in germinating barley seeds"),
        ("Sucrose (table sugar)", "Glucose + Fructose", "transport sugar synthesized in photosynthetic plant leaves and translocated in phloem"),
        ("Lactose (milk sugar)", "Glucose + Galactose", "disaccharide synthesized in mammalian mammary glands to nourish infants"),
    ]
    name, monomers, context = rng.choice(disaccs)

    prompt = (
        f"Which combination of monosaccharide monomers unites via a glycosidic bond to form {name} ({context})?"
    )
    correct = monomers
    distractors = [d[1] for d in disaccs if d[1] != monomers] + ["Fructose + Galactose"]
    options = [correct] + distractors[:3]
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_19",
        "archetype": "19_disaccharides_maltose_sucrose_lactose",
        "subskill": "19_disaccharides_maltose_sucrose_lactose",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["disaccharide_monomer_pairing_error", "sucrose_composition_confusion"],
        "hints": [
            "All three common disaccharides contain at least one glucose monomer.",
            "Maltose = Glu + Glu; Sucrose = Glu + Fru; Lactose = Glu + Gal.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify disaccharide: {name}.\nStep 2: Recall biochemical monomer pairings.\nStep 3: Correct monomers: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify disaccharide: {name}",
            f"Match to monomers: {correct}",
            f"Select: {correct}",
        ],
    }


def build_subskill_20(seed: int) -> Dict[str, Any]:
    """20_polysaccharides_starch_structure_and_storage: Starch amylose & amylopectin."""
    rng = random.Random(seed)
    prompt = (
        "Plants store surplus carbohydrates as starch inside leucoplasts (amyloplasts) and chloroplasts. "
        "What are the two structural forms of starch, and why is starch an ideal storage polysaccharide compared to glucose?"
    )
    correct = (
        "Amylose (unbranched helical polymer) and amylopectin (branched polymer); starch is insoluble in water, exerting zero osmotic pressure and preventing cell swelling or leakage"
    )
    distractors = [
        "Cellulose and chitin; starch is highly soluble, maximizing hydrostatic turgor pressure in dry soil",
        "Glycogen and insulin; starch hydrolyzes spontaneously in the dark to form sucrose crystals",
        "Keratin and collagen; starch forms hard peptide bonds that strengthen xylem cell walls",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_20",
        "archetype": "20_polysaccharides_starch_structure_and_storage",
        "subskill": "20_polysaccharides_starch_structure_and_storage",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["starch_insolubility_osmotic_advantage_error", "amylose_amylopectin_confusion"],
        "hints": [
            "If cells stored free glucose, high solute concentration would draw in massive amounts of water by osmosis.",
            "Starch is a huge insoluble polymer that has no osmotic effect on the cell.",
            "Amylose is straight and helical; amylopectin is branched.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify components of starch (amylose and amylopectin).\n"
            "Step 2: Explain osmotic advantage of insolubility.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify amylose and amylopectin",
            "Explain osmotic neutrality of insoluble starch",
            f"Select: {correct}",
        ],
    }


def build_subskill_21(seed: int) -> Dict[str, Any]:
    """21_polysaccharides_glycogen_animal_storage: Glycogen structure in liver & muscle."""
    rng = random.Random(seed)
    prompt = (
        "Glycogen is the primary storage polysaccharide in humans and animals, stored mainly in the liver and skeletal muscles. "
        "How does the structural branching of glycogen facilitate rapid glucose mobilization during vigorous muscular exercise?"
    )
    correct = (
        "Extensive alpha-1,6-branching creates numerous terminal ends for glycogen phosphorylase enzymes to simultaneously cleave multiple glucose molecules rapidly"
    )
    distractors = [
        "Unbranched straight chains pack into crystalline sheets that dissolve only when exposed to extreme acidic pH",
        "Glycogen is stored inside lysosomes where acid hydrolases convert it into steroid hormones",
        "Glycogen dissolves directly into blood plasma to increase osmotic suction in exercising muscles",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_21",
        "archetype": "21_polysaccharides_glycogen_animal_storage",
        "subskill": "21_polysaccharides_glycogen_animal_storage",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["glycogen_branching_advantage_confusion", "glycogen_vs_starch_animal_storage_error"],
        "hints": [
            "Glycogen is more highly branched than plant amylopectin.",
            "Enzymes can only cleave glucose from the terminal ends of the branches.",
            "More branch ends = faster glucose release into blood for ATP production.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Note that glycogen is a highly branched alpha-glucose polymer.\n"
            "Step 2: Relate multiple branch ends to simultaneous enzymatic cleavage rate.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Analyze glycogen alpha-1,6-branching",
            "Relate terminal ends to rapid glucose mobilization",
            f"Select: {correct}",
        ],
    }


def build_subskill_22(seed: int) -> Dict[str, Any]:
    """22_polysaccharides_cellulose_structural_wall: Cellulose microfibrils & dietary roughage."""
    rng = random.Random(seed)
    prompt = (
        "Cellulose is the most abundant organic polymer on Earth, forming the primary cell wall of plants. "
        "What structural feature confers extreme tensile strength to cellulose, and why is cellulose indigestible to humans while acting as beneficial dietary roughage?"
    )
    correct = (
        "Straight unbranched beta-glucose chains are cross-linked by hydrogen bonds into microfibrils; humans lack the cellulase enzyme to hydrolyze beta-1,4-glycosidic bonds, so cellulose adds bulk that stimulates peristalsis"
    )
    distractors = [
        "Alpha-glucose chains form helical coils that dissolve in stomach acid; humans convert cellulose into cholesterol",
        "Branched glycogen chains form solid minerals in the gut; humans cannot absorb cellulose because it is toxic",
        "Cellulose is an animal protein made of keratin; it cannot be digested without bile salts",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_22",
        "archetype": "22_polysaccharides_cellulose_structural_wall",
        "subskill": "22_polysaccharides_cellulose_structural_wall",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["cellulose_digestibility_human_myth", "beta_glycosidic_bond_cellulase_error"],
        "hints": [
            "Cellulose is made of beta-glucose monomers flipped 180 degrees relative to each other.",
            "Hydrogen bonds between parallel chains form strong microfibrils.",
            "Humans lack cellulase enzymes; undigested cellulose forms dietary fiber/roughage.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify cellulose structure (beta-glucose microfibrils linked by H-bonds).\n"
            "Step 2: Note human lack of cellulase enzyme.\n"
            f"Step 3: Recognize dietary fiber role in stimulating peristalsis: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain cellulose microfibril architecture",
            "State human lack of cellulase and role as dietary fiber",
            f"Select: {correct}",
        ],
    }


def build_subskill_23(seed: int) -> Dict[str, Any]:
    """23_carbohydrates_structural_comparison_matrix: Comparative matrix of carbohydrates."""
    rng = random.Random(seed)
    criteria = [
        ("Glucose", "Monosaccharide (monomer)", "High (sweet, dissolves easily)", "Primary respiratory substrate for ATP synthesis"),
        ("Sucrose", "Disaccharide (glucose + fructose)", "High (sweet, dissolves easily)", "Transport carbohydrate in plant phloem"),
        ("Starch", "Polysaccharide (alpha-glucose)", "Insoluble (no osmotic effect)", "Energy storage in plant amyloplasts"),
        ("Cellulose", "Polysaccharide (beta-glucose)", "Insoluble (fibrous microfibrils)", "Structural mechanical strength in plant cell walls"),
    ]
    target = rng.choice(criteria)
    name, class_type, solubility, function = target

    prompt = (
        f"In a comparative biochemical classification of carbohydrates, which row correctly details the molecular class, "
        f"solubility in water, and biological function of {name}?"
    )
    correct = f"Class: {class_type}; Water solubility: {solubility}; Function: {function}"
    other = [c for c in criteria if c[0] != name]
    distractors = [
        f"Class: {o[1]}; Water solubility: {o[2]}; Function: {o[3]}" for o in other[:3]
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_23",
        "archetype": "23_carbohydrates_structural_comparison_matrix",
        "subskill": "23_carbohydrates_structural_comparison_matrix",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["carbohydrate_classification_confusion", "solubility_function_mismatch"],
        "hints": [
            f"Consider whether {name} is a small sweet soluble sugar or a large insoluble polymer.",
            f"Class: {class_type}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Classify {name}.\nStep 2: Determine water solubility and physiological role.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Classify {name}",
            "Assign solubility and biological role",
            f"Select: {correct}",
        ],
    }


def build_subskill_24(seed: int) -> Dict[str, Any]:
    """24_food_test_starch_iodine_investigation: Iodine food test with test tube SVG."""
    rng = random.Random(seed)
    is_positive = rng.choice([True, False])
    sample_name = "potato extract" if is_positive else "egg white solution"
    color = "#1e1b4b" if is_positive else "#ca8a04"  # blue-black vs yellow-brown
    result_text = "Blue-black colouration (Positive for starch)" if is_positive else "Yellow-brown / amber colouration (Negative for starch)"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Food Test: Starch Assay with Iodine Solution</text>'
        f'<rect x="195" y="55" width="50" height="130" fill="#ffffff" stroke="#334155" stroke-width="2" rx="25"/>'
        f'<path d="M 197 120 C 197 175, 243 175, 243 120 Z" fill="{color}" opacity="0.85"/>'
        f'<text x="220" y="150" font-size="10" font-weight="bold" fill="#ffffff" text-anchor="middle">Sample</text>'
        f'<text x="220" y="215" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">{result_text}</text>'
        f'</svg>'
    )

    prompt = (
        f"A learner adds a few drops of yellow-brown iodine solution to a test tube containing an unknown {sample_name}. "
        f"The mixture changes colour to {result_text.split(' (')[0].lower()}. What biological conclusion must the learner record?"
    )
    if is_positive:
        correct = "Starch is present in the sample; iodine molecules slip into helical amylose coils to form a blue-black polyiodide complex"
        distractors = [
            "Starch is absent; the sample contains reducing monosaccharides that reduced iodine to blue iodide ions",
            "Lipids are present; iodine dissolved the fatty acid tails to form a dark emulsion",
            "Proteins are present; iodine formed peptide bonds with tyrosine residues",
        ]
    else:
        correct = "Starch is absent from the sample; the iodine reagent remains yellow-brown because no helical amylose coils are present"
        distractors = [
            "Starch is present at extremely toxic concentrations, preventing the iodine from reacting",
            "Reducing sugars are present and have bleached the iodine completely blue-black",
            "Water was lacking, so iodine reacted with atmospheric nitrogen instead",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_24",
        "archetype": "24_food_test_starch_iodine_investigation",
        "subskill": "24_food_test_starch_iodine_investigation",
        "topic": "The chemistry of life",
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
            "is_positive": is_positive,
            "reagent": "iodine",
        },
        "misconception_tags": ["iodine_colour_interpretation_error", "starch_assay_mechanism_confusion"],
        "hints": [
            "Iodine solution is naturally yellow-brown/amber.",
            "A positive test turns blue-black (or dark purple).",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Observe colour change in test tube ({result_text}).\n"
            f"Step 2: Relate to iodine starch assay standards.\n"
            f"Step 3: State conclusion: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Observe test tube colouration",
            "Interpret iodine assay result",
            f"Select: {correct}",
        ],
    }


def build_subskill_25(seed: int) -> Dict[str, Any]:
    """25_food_test_reducing_sugars_benedicts_assay: Benedict's test with test tube SVG."""
    rng = random.Random(seed)
    concentration_level = rng.choice(["none", "low", "high"])

    if concentration_level == "none":
        color = "#2563eb"  # blue
        result_desc = "remains clear blue (negative for reducing sugar)"
        interpretation = "Zero reducing sugar is present in the sample"
    elif concentration_level == "low":
        color = "#16a34a"  # green
        result_desc = "turns green / yellow (trace / low concentration)"
        interpretation = "A low concentration of reducing sugar (e.g. glucose) is present"
    else:
        color = "#dc2626"  # brick red
        result_desc = "forms a dense brick-red precipitate (high concentration)"
        interpretation = "A high concentration of reducing sugar (e.g. glucose) is present"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Benedict\'s Assay for Reducing Sugars (Heated in Water Bath)</text>'
        f'<rect x="195" y="55" width="50" height="130" fill="#ffffff" stroke="#334155" stroke-width="2" rx="25"/>'
        f'<path d="M 197 120 C 197 175, 243 175, 243 120 Z" fill="{color}" opacity="0.9"/>'
        f'<text x="220" y="150" font-size="10" font-weight="bold" fill="#ffffff" text-anchor="middle">Heated</text>'
        f'<text x="220" y="215" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">{result_desc.capitalize()}</text>'
        f'</svg>'
    )

    prompt = (
        f"A learner adds blue Benedict's reagent to a food solution and heats the mixture in a boiling water bath for 5 minutes. "
        f"The solution {result_desc}. What is the correct scientific deduction regarding the tested food sample?"
    )
    correct = (
        f"{interpretation}; copper(II) ions ($Cu^{{2+}}$, blue) are reduced by aldehyde/ketone groups of the sugar to insoluble copper(I) oxide ($Cu_2O$) precipitate"
    )
    distractors = [
        "The food sample contains insoluble starch microfibrils that oxidized copper into gas",
        "The food sample contains peptide bonds that reacted with sodium hydroxide",
        "The food sample contains saturated lipids that dissolved the blue dye into fat droplets",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_25",
        "archetype": "25_food_test_reducing_sugars_benedicts_assay",
        "subskill": "25_food_test_reducing_sugars_benedicts_assay",
        "topic": "The chemistry of life",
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
            "concentration": concentration_level,
            "reagent": "benedicts",
        },
        "misconception_tags": ["benedicts_heat_requirement_omission", "reducing_sugar_colour_spectrum_error"],
        "hints": [
            "Benedict's test requires heating in a water bath to at least 80-100 degrees Celsius.",
            "The color spectrum indicates concentration: Blue (none) -> Green (trace) -> Yellow (low) -> Orange (moderate) -> Brick-red (high).",
            f"Observed result: {result_desc}.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify assay: Benedict's test for reducing sugars (with heating).\n"
            f"Step 2: Interpret colour ({result_desc}).\n"
            f"Step 3: Deduce sugar concentration and chemical reduction mechanism: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify Benedict's test heating requirement",
            f"Interpret colour: {result_desc}",
            f"Select: {correct}",
        ],
    }


BUILDERS_01_25: Dict[str, Any] = {
    "01_water_molecular_polarity_hydrogen_bonding": build_subskill_01,
    "02_water_thermal_properties_temperature_regulation": build_subskill_02,
    "03_water_as_universal_solvent_and_reaction_medium": build_subskill_03,
    "04_water_form_support_turgor_hydrostatic_skeleton": build_subskill_04,
    "05_water_transport_and_lubrication_roles": build_subskill_05,
    "06_minerals_macronutrients_vs_micronutrients": build_subskill_06,
    "07_plant_minerals_nitrogen_phosphorus_potassium": build_subskill_07,
    "08_plant_mineral_deficiencies_chlorosis_stunting": build_subskill_08,
    "09_human_minerals_calcium_phosphorus_skeletal": build_subskill_09,
    "10_human_mineral_deficiencies_anaemia_goitre_rickets": build_subskill_10,
    "11_agricultural_fertilisers_npk_ratio_calculations": build_subskill_11,
    "12_eutrophication_environmental_cascade_cycle": build_subskill_12,
    "13_indigenous_knowledge_natural_fertilisers": build_subskill_13,
    "14_organic_vs_inorganic_carbon_backbone_definition": build_subskill_14,
    "15_carbohydrates_general_formula_and_elements": build_subskill_15,
    "16_monosaccharides_glucose_fructose_galactose": build_subskill_16,
    "17_monosaccharide_ring_structures_hexose": build_subskill_17,
    "18_disaccharides_condensation_and_hydrolysis": build_subskill_18,
    "19_disaccharides_maltose_sucrose_lactose": build_subskill_19,
    "20_polysaccharides_starch_structure_and_storage": build_subskill_20,
    "21_polysaccharides_glycogen_animal_storage": build_subskill_21,
    "22_polysaccharides_cellulose_structural_wall": build_subskill_22,
    "23_carbohydrates_structural_comparison_matrix": build_subskill_23,
    "24_food_test_starch_iodine_investigation": build_subskill_24,
    "25_food_test_reducing_sugars_benedicts_assay": build_subskill_25,
}

"""Life Sciences Grade 10 Term 1: The Chemistry of Life - Archetypes 26 to 50.

Grounding:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. The chemistry of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)

Archetypes 26-50:
26_food_test_non_reducing_sugars_acid_hydrolysis
27_lipids_elemental_makeup_and_triglyceride_structure
28_lipids_saturated_vs_unsaturated_fatty_acids
29_lipids_cholesterol_atherosclerosis_cardiovascular
30_lipids_biological_functions_insulation_protection
31_food_test_lipids_ethanol_emulsion_grease_spot
32_proteins_amino_acid_monomer_structure
33_proteins_peptide_bond_condensation_synthesis
34_proteins_four_levels_of_structural_folding
35_proteins_denaturation_causes_and_consequences
36_proteins_functional_diversity_structural_enzymes_hormones
37_food_test_proteins_biuret_test_investigation
38_enzymes_biological_catalysts_activation_energy
39_enzymes_lock_and_key_catalytic_mechanism
40_enzymes_temperature_velocity_and_optimum_curve
41_enzymes_ph_sensitivity_and_stomach_vs_intestine
42_enzymes_substrate_concentration_saturation_vmax
43_enzymes_everyday_applications_biotech
44_nucleic_acids_nucleotide_monomer_overview
45_vitamins_fat_soluble_adk_metabolic_roles
46_vitamins_water_soluble_bc_deficiency_scurvy
47_recommended_dietary_allowance_rda_and_balanced_diet
48_comprehensive_biochemical_nutritional_label_analysis
49_capstone_biochemical_synthesis_rider
50_diagnostic_misconception_autopsy_chemistry_of_life
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional


# ============================================================================
# ARCHETYPES 26-31: NON-REDUCING SUGARS & LIPIDS
# ============================================================================

def build_subskill_26(seed: int) -> Dict[str, Any]:
    """26_food_test_non_reducing_sugars_acid_hydrolysis: Two-step sucrose assay."""
    rng = random.Random(seed)
    prompt = (
        "When table sugar (sucrose) is directly tested with Benedict's reagent and heated, the solution remains blue. "
        "Which two-step laboratory procedure must be performed to prove that sucrose is composed of reducing sugar subunits?"
    )
    correct = (
        "Boil the sucrose solution with dilute hydrochloric acid (HCl) to hydrolyze the glycosidic bond into glucose and fructose, "
        "neutralize with sodium bicarbonate (NaHCO3), and then re-test with Benedict's reagent in a boiling water bath"
    )
    distractors = [
        "Add concentrated sulfuric acid directly and freeze the mixture for 24 hours to precipitate cellulose crystals",
        "Add Biuret reagent and iodine solution simultaneously without heating until the liquid turns transparent",
        "Add ethanol and shake vigorously until a white precipitate of pure glycogen floats on the surface",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_26",
        "archetype": "26_food_test_non_reducing_sugars_acid_hydrolysis",
        "subskill": "26_food_test_non_reducing_sugars_acid_hydrolysis",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["non_reducing_sugar_hydrolysis_omission", "neutralization_step_error"],
        "hints": [
            "Sucrose is a non-reducing disaccharide because its anomeric carbons are tied up in the glycosidic bond.",
            "Acid hydrolysis breaks sucrose down into its constituent reducing monomers (glucose + fructose).",
            "The acid must be neutralized because Benedict's reagent requires alkaline conditions to reduce copper.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Recognize that sucrose does not reduce Benedict's reagent directly.\n"
            "Step 2: Acid hydrolysis (HCl + heat) cleaves glycosidic linkages.\n"
            f"Step 3: Neutralization with NaHCO3 prepares alkaline medium for Benedict's reduction: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain acid hydrolysis of non-reducing sugars",
            "State requirement for alkaline neutralization",
            f"Select: {correct}",
        ],
    }


def build_subskill_27(seed: int) -> Dict[str, Any]:
    """27_lipids_elemental_makeup_and_triglyceride_structure: Triglyceride composition."""
    rng = random.Random(seed)
    energy_kj = 37  # kJ/g for fat vs 17 for carbs

    prompt = (
        f"Lipids (fats and oils) are composed of carbon, hydrogen, and oxygen, yielding approximately ${energy_kj}\\text{{ kJ/g}}$ "
        f"upon oxidation compared to $17\\text{{ kJ/g}}$ for carbohydrates. What is the fundamental molecular architecture "
        f"of a true fat (triglyceride) molecule?"
    )
    correct = (
        "One molecule of glycerol covalently joined to three fatty acid chains through condensation synthesis, forming three ester bonds"
    )
    distractors = [
        "Three molecules of glycerol linked to one long chain of alpha-glucose by peptide bonds",
        "One long chain of amino acids wrapped around a central cholesterol steroid nucleus",
        "A single fatty acid molecule attached to three molecules of ribose sugar and a phosphate group",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_27",
        "archetype": "27_lipids_elemental_makeup_and_triglyceride_structure",
        "subskill": "27_lipids_elemental_makeup_and_triglyceride_structure",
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
        "misconception_tags": ["triglyceride_structure_ratio_error", "ester_vs_peptide_bond_confusion"],
        "hints": [
            "Glycerol is a 3-carbon alcohol with three hydroxyl (-OH) groups.",
            "Each fatty acid reacts with one -OH group of glycerol to eliminate a water molecule.",
            f"Formula: 1 glycerol + 3 fatty acids = 1 triglyceride + 3 H2O.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify components of triglycerides (glycerol and fatty acids).\n"
            "Step 2: Note stoichiometry (1 glycerol : 3 fatty acids).\n"
            "Step 3: Confirm ester linkage formed by condensation."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify 1 glycerol and 3 fatty acids stoichiometry",
            "Cite ester bonds formed via condensation",
            f"Select: {correct}",
        ],
    }


def build_subskill_28(seed: int) -> Dict[str, Any]:
    """28_lipids_saturated_vs_unsaturated_fatty_acids: Saturated vs unsaturated fats."""
    rng = random.Random(seed)
    fat_type = rng.choice(["saturated", "unsaturated"])

    if fat_type == "saturated":
        prompt = (
            "Butter and lard consist predominantly of saturated fatty acids. What structural characteristic explains why "
            "saturated fats possess higher melting points and remain solid at room temperature ($20^\\circ\\text{C}$)?"
        )
        correct = (
            "Carbon atoms are linked by single covalent bonds with maximum hydrogen saturation; the straight hydrocarbon chains pack tightly together, maximizing intermolecular van der Waals forces"
        )
        distractors = [
            "Carbon chains contain multiple double bonds that create permanent kinks preventing molecules from packing",
            "Hydrocarbon chains contain peptide bonds that cross-link into rigid crystalline matrices",
            "Saturated fats contain high concentrations of water molecules that freeze into solid ice lattices",
        ]
    else:
        prompt = (
            "Plant seed oils (such as sunflower oil and olive oil) consist largely of unsaturated fatty acids. What structural "
            "feature keeps unsaturated plant oils liquid at room temperature?"
        )
        correct = (
            "One or more carbon-carbon double bonds ($C=C$) introduce kinks into the hydrocarbon chains, preventing tight molecular packing and lowering the melting point"
        )
        distractors = [
            "Complete absence of carbon atoms, allowing the oil to flow as a pure aqueous mineral solution",
            "Presence of rigid triple bonds that dissolve all ester bonds into free glycerol alcohol",
            "Excess hydrogen atoms that evaporate continuously to maintain low fluid viscosity",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_28",
        "archetype": "28_lipids_saturated_vs_unsaturated_fatty_acids",
        "subskill": "28_lipids_saturated_vs_unsaturated_fatty_acids",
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
        "misconception_tags": ["saturated_unsaturated_bonding_inversion", "melting_point_packing_confusion"],
        "hints": [
            "Saturated = saturated with hydrogen = all C-C single bonds = straight chains = solid animal fats.",
            "Unsaturated = C=C double bonds = kinked chains = loose packing = liquid plant oils.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Analyze bonding in {fat_type} fatty acids.\nStep 2: Relate chain geometry (straight vs kinked) to melting point.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Examine {fat_type} hydrocarbon chain geometry",
            "Relate packing density to physical state at room temperature",
            f"Select: {correct}",
        ],
    }


def build_subskill_29(seed: int) -> Dict[str, Any]:
    """29_lipids_cholesterol_atherosclerosis_cardiovascular: Cholesterol and cardiovascular health."""
    rng = random.Random(seed)
    prompt = (
        "Cholesterol is an essential steroid lipid synthesized in the liver and ingested in animal foods. "
        "However, chronically elevated levels of low-density lipoprotein (LDL) cholesterol in the bloodstream represent "
        "a severe health risk. What pathological condition arises and how can it lead to myocardial infarction (heart attack)?"
    )
    correct = (
        "Atherosclerosis; excess LDL cholesterol deposits as fatty plaques within coronary artery walls, narrowing the lumen and restricting blood flow; plaque rupture triggers thrombus formation that occludes cardiac muscle oxygen supply"
    )
    distractors = [
        "Goitre; excess cholesterol accumulates in thyroid gland follicles, preventing the synthesis of thyroxine hormone",
        "Rickets; cholesterol dissolves bone hydroxyapatite, causing the femur and tibia to bend under body weight",
        "Anaemia; cholesterol binds irreversibly to red blood cell membranes, forcing haemoglobin into the bile duct",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_29",
        "archetype": "29_lipids_cholesterol_atherosclerosis_cardiovascular",
        "subskill": "29_lipids_cholesterol_atherosclerosis_cardiovascular",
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
        "misconception_tags": ["cholesterol_atherosclerosis_pathway_error", "ldl_hdl_health_impact_confusion"],
        "hints": [
            "Atherosclerosis is the hardening and narrowing of arteries due to fatty plaque buildup.",
            "Coronary arteries supply oxygen and glucose to heart muscle tissue.",
            "If a coronary artery is blocked, heart muscle dies (heart attack / myocardial infarction).",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify condition caused by arterial lipid plaque: atherosclerosis.\n"
            "Step 2: Trace consequence to coronary circulation and cardiac ischemia.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Define atherosclerosis from excess LDL cholesterol",
            "Trace arterial narrowing to myocardial infarction",
            f"Select: {correct}",
        ],
    }


def build_subskill_30(seed: int) -> Dict[str, Any]:
    """30_lipids_biological_functions_insulation_protection: Insulation & mechanical cushioning."""
    rng = random.Random(seed)
    function_target = rng.choice(["insulation", "protection", "waterproofing"])

    if function_target == "insulation":
        prompt = (
            "Marine mammals inhabiting sub-polar waters (such as whales, seals, and penguins) survive freezing sea temperatures "
            "without hypothermia. How does their thick layer of subcutaneous adipose lipid tissue enable thermal homeostasis?"
        )
        correct = (
            "Adipose lipids conduct heat extremely poorly, acting as an efficient thermal insulating blanket that minimizes metabolic heat loss to icy water"
        )
        distractors = [
            "Subcutaneous fat absorbs sea salt actively to lower the freezing point of the surrounding ocean",
            "Adipose cells undergo rapid photolysis, converting sunlight into boiling steam inside muscle tissue",
            "Fat stores release high concentrations of hydrochloric acid to warm circulating venous blood",
        ]
    elif function_target == "protection":
        prompt = (
            "In human anatomy, delicate internal organs such as the kidneys and heart are enveloped in substantial cushions of adipose fat. "
            "What mechanical protective function does this lipid cushion serve?"
        )
        correct = (
            "Acts as a shock-absorbing mechanical cushion that buffers vital visceral organs against traumatic external physical impacts"
        )
        distractors = [
            "Synthesizes bone marrow cells directly to repair fractured ribs",
            "Filters blood plasma continuously to remove nitrogenous urea before it reaches nephrons",
            "Exerts hydrostatic turgor pressure against the spine to keep the human skeleton erect",
        ]
    else:
        prompt = (
            "Terrestrial plant leaves are coated with a waxy cuticle composed of the lipid cutin. What vital physiological role "
            "does this hydrophobic lipid layer perform?"
        )
        correct = (
            "Forms an impermeable waterproof barrier that restricts excessive evaporative water loss (cuticular transpiration) from epidermal cells"
        )
        distractors = [
            "Absorbs green wavelengths of light to power the dark phase of photosynthesis in the epidermis",
            "Attracts fungal spores and bacteria to stimulate immune antibody production in parenchyma",
            "Releases oxygen gas directly into the atmosphere by hydrolyzing cutin fatty acids",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_30",
        "archetype": "30_lipids_biological_functions_insulation_protection",
        "subskill": "30_lipids_biological_functions_insulation_protection",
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
        "misconception_tags": ["lipid_functional_roles_confusion", "cuticle_waterproofing_error"],
        "hints": [
            "Lipids are hydrophobic and poor thermal conductors.",
            f"Target role: {function_target}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify lipid function: {function_target}.\nStep 2: Relate lipid biophysical properties to physiological advantage.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze lipid role: {function_target}",
            "Relate hydrophobic/insulating properties to survival",
            f"Select: {correct}",
        ],
    }


def build_subskill_31(seed: int) -> Dict[str, Any]:
    """31_food_test_lipids_ethanol_emulsion_grease_spot: Lipid assays with test tube SVG."""
    rng = random.Random(seed)
    is_positive = rng.choice([True, False])
    sample_name = "cooking oil extract" if is_positive else "pure sucrose solution"
    emulsion_color = "#f8fafc" if is_positive else "#e0f2fe"  # milky cloudy vs clear
    result_desc = "forms a cloudy, milky-white emulsion" if is_positive else "remains completely clear and transparent"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Food Test: Lipid Ethanol Emulsion Assay</text>'
        f'<rect x="195" y="55" width="50" height="130" fill="#ffffff" stroke="#334155" stroke-width="2" rx="25"/>'
        f'<path d="M 197 110 C 197 175, 243 175, 243 110 Z" fill="{emulsion_color}" stroke="#64748b" stroke-width="1.5" opacity="0.95"/>'
        f'<text x="220" y="145" font-size="9" font-weight="bold" fill="#0f172a" text-anchor="middle">{"Milky" if is_positive else "Clear"}</text>'
        f'<text x="220" y="215" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">{result_desc.capitalize()}</text>'
        f'</svg>'
    )

    prompt = (
        f"A learner adds absolute ethanol to an unknown sample of {sample_name}, shakes thoroughly to dissolve any soluble components, "
        f"and decants the liquid into a second test tube containing cold water. The mixture {result_desc}. "
        f"What is the correct biological conclusion?"
    )
    if is_positive:
        correct = (
            "Lipids are present in the sample; lipids dissolve in non-polar ethanol but are insoluble in water, precipitating out as microscopic lipid droplets that scatter light as a milky emulsion"
        )
        distractors = [
            "Reducing sugars are present and reacted with ethanol to produce copper oxide gas",
            "Proteins are present and were hydrolyzed into purple amino acid crystals",
            "Starch is present and formed helical coils with cold ethanol molecules",
        ]
    else:
        correct = (
            "Lipids are absent from the sample; ethanol and water mix completely to form a transparent single phase because no insoluble lipid droplets precipitate"
        )
        distractors = [
            "Lipids are present at fatal concentrations that cleared the solution completely",
            "The sample contained pure bile salts that digested all ethanol molecules instantly",
            "Proteins precipitated as invisible clear glass beads at the bottom of the tube",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_31",
        "archetype": "31_food_test_lipids_ethanol_emulsion_grease_spot",
        "subskill": "31_food_test_lipids_ethanol_emulsion_grease_spot",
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
            "assay": "ethanol_emulsion",
        },
        "misconception_tags": ["ethanol_emulsion_mechanism_error", "lipid_solubility_confusion"],
        "hints": [
            "Lipids are insoluble in water but soluble in organic solvents like ethanol.",
            "When water is added to the ethanol-lipid solution, lipids are forced out of solution as an emulsion.",
            f"Observed outcome: {result_desc}.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify assay: Ethanol emulsion test for lipids.\n"
            f"Step 2: Interpret physical appearance ({result_desc}).\n"
            f"Step 3: State deduction based on lipid solubility: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall ethanol emulsion solubility principle",
            f"Interpret appearance: {result_desc}",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 32-37: PROTEINS & THE BIURET TEST
# ============================================================================

def build_subskill_32(seed: int) -> Dict[str, Any]:
    """32_proteins_amino_acid_monomer_structure: Amino acid general structure SVG."""
    rng = random.Random(seed)
    target_group = rng.choice(["amino", "carboxyl", "r_group"])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Generalized Amino Acid Monomer Structure</text>'
        f'<circle cx="220" cy="115" r="18" fill="#e0f2fe" stroke="#0284c7" stroke-width="2"/>'
        f'<text x="220" y="120" font-size="12" font-weight="bold" fill="#0369a1" text-anchor="middle">C</text>'
        f'<line x1="202" y1="115" x2="140" y2="115" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="70" y="95" width="70" height="40" fill="#fbcfe8" stroke="#db2777" stroke-width="1.5" rx="4"/>'
        f'<text x="105" y="120" font-size="11" font-weight="bold" fill="#9d174d" text-anchor="middle">-NH2</text>'
        f'<line x1="238" y1="115" x2="300" y2="115" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="300" y="95" width="70" height="40" fill="#bbf7d0" stroke="#16a34a" stroke-width="1.5" rx="4"/>'
        f'<text x="335" y="120" font-size="11" font-weight="bold" fill="#14532d" text-anchor="middle">-COOH</text>'
        f'<line x1="220" y1="97" x2="220" y2="55" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="195" y="40" width="50" height="30" fill="#fed7aa" stroke="#ea580c" stroke-width="1.5" rx="4"/>'
        f'<text x="220" y="60" font-size="11" font-weight="bold" fill="#7c2d12" text-anchor="middle">-H</text>'
        f'<line x1="220" y1="133" x2="220" y2="175" stroke="#0f172a" stroke-width="2"/>'
        f'<rect x="195" y="175" width="50" height="35" fill="#fef08a" stroke="#ca8a04" stroke-width="1.5" rx="4"/>'
        f'<text x="220" y="198" font-size="11" font-weight="bold" fill="#854d0e" text-anchor="middle">-R</text>'
        f'</svg>'
    )

    if target_group == "amino":
        prompt = (
            "Examine the generalized amino acid diagram. What is the chemical formula and functional property of the "
            "basic amino group ($-NH_2$) attached to the central alpha-carbon?"
        )
        correct = "$-NH_2$; acts as a base by accepting a proton ($H^+$) to form $-NH_3^+$ in physiological solutions"
        distractors = [
            "$-COOH$; acts as an acid by releasing a proton into the nucleoplasm",
            "$-CH_2OH$; acts as a reducing sugar that reacts with iodine solution",
            "$-PO_4^{3-}$; forms high-energy triphosphate bonds during glycolysis",
        ]
    elif target_group == "carboxyl":
        prompt = (
            "Examine the generalized amino acid diagram. What is the chemical formula and functional property of the "
            "acidic carboxyl group ($-COOH$) attached to the central alpha-carbon?"
        )
        correct = "$-COOH$; acts as an organic acid by donating a proton ($H^+$) to form a negatively charged carboxylate ion ($-COO^-$)"
        distractors = [
            "$-NH_2$; acts as a base by releasing hydroxide ions into mitochondrial cristae",
            "$-SH$; forms covalent disulfide bridges between adjacent fatty acid tails",
            "$-OH$; dissolves cellulose microfibrils during plant cytokinesis",
        ]
    else:
        prompt = (
            "Examine the generalized amino acid diagram. What is the biological significance of the variable "
            "residual side chain (designated as the 'R-group')?"
        )
        correct = (
            "There are 20 different R-groups that distinguish the 20 natural amino acids, determining each amino acid's specific size, charge, polarity, and 3D folding behavior"
        )
        distractors = [
            "All 20 amino acids share an identical R-group consisting of pure glycerol alcohol",
            "The R-group serves solely to link the amino acid to a chloroplast thylakoid disc",
            "The R-group is absent in humans and only exists in leguminous root nodules",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_32",
        "archetype": "32_proteins_amino_acid_monomer_structure",
        "subskill": "32_proteins_amino_acid_monomer_structure",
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
            "target_group": target_group,
        },
        "misconception_tags": ["amino_carboxyl_group_confusion", "r_group_variability_error"],
        "hints": [
            "Every amino acid has 4 groups around the central carbon: -H, -NH2, -COOH, and -R.",
            "-NH2 is the basic amino group; -COOH is the acidic carboxyl group.",
            "The variable R-group gives each of the 20 amino acids its unique chemical identity.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify target functional group: {target_group}.\nStep 2: Recall biochemical properties.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze {target_group} group on amino acid skeleton",
            "State acid/base property or chemical diversity",
            f"Select: {correct}",
        ],
    }


def build_subskill_33(seed: int) -> Dict[str, Any]:
    """33_proteins_peptide_bond_condensation_synthesis: Peptide bond condensation."""
    rng = random.Random(seed)
    prompt = (
        "During protein synthesis on a ribosome, two amino acids join together to form a dipeptide. "
        "Between which two functional groups does the covalent peptide bond ($-CONH-$) form, and what molecule is released?"
    )
    correct = (
        "Between the carboxyl group ($-COOH$) of the first amino acid and the amino group ($-NH_2$) of the second amino acid; one molecule of water ($H_2O$) is eliminated via condensation synthesis"
    )
    distractors = [
        "Between the two variable R-groups; one molecule of carbon dioxide ($CO_2$) is eliminated",
        "Between the central alpha-carbons; one molecule of methane ($CH_4$) is produced",
        "Between the hydrogen atom and the carboxyl group; two molecules of oxygen gas are consumed",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_33",
        "archetype": "33_proteins_peptide_bond_condensation_synthesis",
        "subskill": "33_proteins_peptide_bond_condensation_synthesis",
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
        "misconception_tags": ["peptide_bond_functional_group_confusion", "condensation_elimination_error"],
        "hints": [
            "The -OH from the carboxyl group and the -H from the amino group combine to form H2O.",
            "The remaining C and N atoms form the covalent peptide link (-CO-NH-).",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify participating functional groups (-COOH and -NH2).\n"
            "Step 2: Recognize condensation synthesis eliminating H2O.\n"
            "Step 3: Confirm peptide bond structure."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify -COOH and -NH2 condensation",
            "State elimination of water to yield -CONH- bond",
            f"Select: {correct}",
        ],
    }


def build_subskill_34(seed: int) -> Dict[str, Any]:
    """34_proteins_four_levels_of_structural_folding: 4 levels of protein structure."""
    rng = random.Random(seed)
    level = rng.choice(["primary", "secondary", "tertiary", "quaternary"])

    if level == "primary":
        prompt = "What defines the Primary Structure of a protein?"
        correct = "The specific linear sequence of amino acids joined by covalent peptide bonds, determined directly by genetic mRNA codons"
        distractors = [
            "The local coiling of polypeptides into alpha-helices held by hydrogen bonds",
            "The overall 3D folding of a single polypeptide stabilized by disulfide bridges",
            "The aggregation of two or more polypeptide subunits into a functional multimer",
        ]
    elif level == "secondary":
        prompt = "What defines the Secondary Structure of a polypeptide?"
        correct = "Regular local spatial coiling (alpha-helix) or folding (beta-pleated sheet) stabilized by hydrogen bonds between backbone peptide links"
        distractors = [
            "The linear sequence of amino acids coded by nuclear DNA genes",
            "The complex 3D globular shape formed by hydrophobic interactions of R-groups",
            "The quaternary assembly of multiple globin subunits around iron haem groups",
        ]
    elif level == "tertiary":
        prompt = "What defines the Tertiary Structure of a protein?"
        correct = "The comprehensive 3D globular or fibrous conformation of a single polypeptide, stabilized by disulfide bridges, ionic bonds, and hydrophobic interactions between R-groups"
        distractors = [
            "The simple linear chain of amino acids with no folding whatsoever",
            "The combination of four separate polypeptide chains linked by ester bonds",
            "The formation of double helices between deoxyribose sugars and phosphates",
        ]
    else:
        prompt = "What defines the Quaternary Structure of a protein such as haemoglobin?"
        correct = "The precise spatial arrangement and combination of two or more polypeptide subunits working together as a single functional multi-subunit protein complex"
        distractors = [
            "The linear sequence of amino acids linked together by condensation synthesis",
            "The local alpha-helical coil formed inside the nucleolus",
            "The irreversible denaturation of a protein caused by extreme temperature",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_34",
        "archetype": "34_proteins_four_levels_of_structural_folding",
        "subskill": "34_proteins_four_levels_of_structural_folding",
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
        "misconception_tags": ["protein_folding_level_confusion", "quaternary_vs_tertiary_error"],
        "hints": [
            "Primary = sequence; Secondary = alpha-helix/beta-sheet; Tertiary = 3D shape; Quaternary = multiple subunits.",
            f"Level: {level.capitalize()} structure.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify structural level: {level}.\nStep 2: Match to characteristic bonding and conformation.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Define {level} protein structure",
            "Identify stabilizing chemical interactions",
            f"Select: {correct}",
        ],
    }


def build_subskill_35(seed: int) -> Dict[str, Any]:
    """35_proteins_denaturation_causes_and_consequences: Denaturation mechanisms."""
    rng = random.Random(seed)
    factor = rng.choice(["heat", "extreme_ph"])

    if factor == "heat":
        prompt = (
            "When egg white (clear albumin protein) is cooked in a frying pan above $60^\\circ\\text{C}$, it turns opaque white and solidifies. "
            "What biochemical process has occurred, and can this change be reversed by cooling the egg back to room temperature?"
        )
        correct = (
            "Irreversible denaturation; excessive thermal kinetic energy ruptures hydrogen and ionic bonds, causing the tertiary structure to unfold and cross-link randomly into an insoluble solid"
        )
        distractors = [
            "Reversible condensation; cooling will instantly restore the liquid transparent albumin protein",
            "Hydrolysis; the amino acids were converted into glucose and carbon dioxide gas",
            "Active transport; the albumin was pumped into the yolk via sodium-potassium pumps",
        ]
    else:
        prompt = (
            "Why does exposing globular proteins (such as salivary amylase) to strongly acidic solutions (e.g. stomach gastric acid, pH 2) "
            "cause immediate loss of catalytic function?"
        )
        correct = (
            "Excess hydrogen ions ($H^+$) alter the electrical charges on basic and acidic amino acid R-groups, disrupting ionic bonds that hold the 3D active site in its functional conformation"
        )
        distractors = [
            "Acid molecules digest all peptide bonds instantly, turning the protein into individual nitrogen atoms",
            "Acid freezes the water molecules inside the protein into solid ice microfibrils",
            "Acid converts the protein into saturated cholesterol plaques that block the enzyme",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_35",
        "archetype": "35_proteins_denaturation_causes_and_consequences",
        "subskill": "35_proteins_denaturation_causes_and_consequences",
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
        "misconception_tags": ["denaturation_vs_hydrolysis_confusion", "denaturation_reversibility_myth"],
        "hints": [
            "Denaturation disrupts secondary, tertiary, and quaternary structure, NOT primary peptide bonds.",
            "The polypeptide chain unfolds, destroying the functional 3D conformation.",
            "High heat or extreme pH denaturation is almost always irreversible.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify disruptive agent: {factor}.\nStep 2: Note disruption of non-covalent tertiary folding bonds.\nStep 3: Conclude: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Analyze denaturation via {factor}",
            "State loss of tertiary structure and biological activity",
            f"Select: {correct}",
        ],
    }


def build_subskill_36(seed: int) -> Dict[str, Any]:
    """36_proteins_functional_diversity_structural_enzymes_hormones: Functional classes."""
    rng = random.Random(seed)
    protein_examples = [
        ("Keratin and collagen", "Structural proteins", "Keratin provides mechanical toughness in hair and nails; collagen provides tensile strength in skin, tendons, and bones"),
        ("Haemoglobin", "Transport protein", "Quaternary protein in erythrocytes that binds four oxygen molecules to transport them from lungs to respiring tissues"),
        ("Antibodies (immunoglobulins)", "Defence / immune proteins", "Y-shaped proteins synthesized by plasma B-lymphocytes that bind specifically to foreign antigens on pathogens"),
        ("Insulin", "Hormonal / regulatory protein", "Peptide hormone synthesized by pancreatic beta cells that stimulates cellular glucose uptake to lower blood glucose levels"),
        ("Actin and myosin", "Contractile proteins", "Filamentous proteins in muscle fibers that slide past each other to power muscular contraction"),
    ]
    name, role, details = rng.choice(protein_examples)

    prompt = (
        f"Proteins exhibit extraordinary functional diversity in living organisms. To which functional class does "
        f"{name} belong, and what vital physiological task does it perform?"
    )
    correct = f"{role}; {details}"
    other = [p for p in protein_examples if p[0] != name]
    distractors = [f"{o[1]}; {o[2]}" for o in other[:3]]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_36",
        "archetype": "36_proteins_functional_diversity_structural_enzymes_hormones",
        "subskill": "36_proteins_functional_diversity_structural_enzymes_hormones",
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
        "misconception_tags": ["protein_functional_classification_error", "hormone_vs_enzyme_protein_confusion"],
        "hints": [
            f"Consider whether {name} is structural, enzymatic, regulatory, or defensive.",
            f"Class: {role}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify protein: {name}.\nStep 2: Match to functional category.\nStep 3: Confirm details: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Classify {name}",
            f"Match to {role} and physiological task",
            f"Select: {correct}",
        ],
    }


def build_subskill_37(seed: int) -> Dict[str, Any]:
    """37_food_test_proteins_biuret_test_investigation: Biuret test with test tube SVG."""
    rng = random.Random(seed)
    is_positive = rng.choice([True, False])
    sample_name = "dilute egg albumin solution" if is_positive else "pure glucose solution"
    color = "#8b5cf6" if is_positive else "#38bdf8"  # violet/purple vs light blue
    result_desc = "changes to a distinct violet / purple colour" if is_positive else "remains pale blue"

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Food Test: Biuret Assay for Proteins</text>'
        f'<rect x="195" y="55" width="50" height="130" fill="#ffffff" stroke="#334155" stroke-width="2" rx="25"/>'
        f'<path d="M 197 115 C 197 175, 243 175, 243 115 Z" fill="{color}" opacity="0.9"/>'
        f'<text x="220" y="145" font-size="9" font-weight="bold" fill="#ffffff" text-anchor="middle">{"Violet" if is_positive else "Blue"}</text>'
        f'<text x="220" y="215" font-size="11" font-weight="bold" fill="#0f172a" text-anchor="middle">{result_desc.capitalize()}</text>'
        f'</svg>'
    )

    prompt = (
        f"A learner adds Biuret reagent (sodium hydroxide, NaOH, and dilute copper sulfate, CuSO4) to an unknown {sample_name}. "
        f"The mixture {result_desc}. What is the correct scientific deduction regarding the chemical bonds present in the sample?"
    )
    if is_positive:
        correct = (
            "Proteins are present; copper(II) ions ($Cu^{2+}$) coordinate with nitrogen atoms in peptide bonds ($-CONH-$) under alkaline conditions, forming a violet-coloured chelate complex"
        )
        distractors = [
            "Reducing sugars are present and reduced copper ions to brick-red precipitate",
            "Lipids are present and dissolved copper into an emulsion of fatty acids",
            "Starch is present and formed an iodine polyiodide complex",
        ]
    else:
        correct = (
            "Proteins are absent from the sample; no peptide bonds are present to react with copper(II) ions, so the reagent retains its original pale blue colour"
        )
        distractors = [
            "Proteins are present at super-high concentrations that neutralized the purple colour completely",
            "The sample contained concentrated hydrochloric acid that synthesized new amino acids",
            "Non-reducing sucrose was present and bleached the reagent",
        ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_37",
        "archetype": "37_food_test_proteins_biuret_test_investigation",
        "subskill": "37_food_test_proteins_biuret_test_investigation",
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
            "assay": "biuret_test",
        },
        "misconception_tags": ["biuret_reagent_composition_error", "biuret_peptide_bond_specificity_confusion"],
        "hints": [
            "Biuret reagent consists of NaOH (alkaline medium) and CuSO4 (copper ions).",
            "Copper ions specifically complex with peptide bonds (-CONH-) to produce a violet/purple colour.",
            f"Observed result: {result_desc}.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify assay: Biuret test for proteins.\n"
            f"Step 2: Interpret colour ({result_desc}).\n"
            f"Step 3: Relate violet colour to copper complexation with peptide bonds: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Identify Biuret test for peptide bonds",
            f"Interpret colour: {result_desc}",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 38-43: ENZYMES - BIOLOGICAL CATALYSTS
# ============================================================================

def build_subskill_38(seed: int) -> Dict[str, Any]:
    """38_enzymes_biological_catalysts_activation_energy: Activation energy graph SVG."""
    rng = random.Random(seed)
    
    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Enzyme Catalysis: Lowering of Activation Energy (Ea)</text>'
        f'<line x1="60" y1="200" x2="400" y2="200" stroke="#0f172a" stroke-width="2"/>'
        f'<line x1="60" y1="200" x2="60" y2="40" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="230" y="225" font-size="10" fill="#0f172a" text-anchor="middle">Reaction Progress</text>'
        f'<text x="25" y="120" font-size="10" fill="#0f172a" transform="rotate(-90 25,120)" text-anchor="middle">Potential Energy</text>'
        f'<path d="M 60 160 Q 180 30, 220 50 Q 260 70, 390 170" fill="none" stroke="#ef4444" stroke-width="2.5"/>'
        f'<text x="220" y="45" font-size="10" font-weight="bold" fill="#dc2626" text-anchor="middle">Without Enzyme (High Ea)</text>'
        f'<path d="M 60 160 Q 180 90, 220 105 Q 260 120, 390 170" fill="none" stroke="#16a34a" stroke-width="2.5"/>'
        f'<text x="220" y="100" font-size="10" font-weight="bold" fill="#15803d" text-anchor="middle">With Enzyme (Low Ea)</text>'
        f'</svg>'
    )

    prompt = (
        "How do biological enzymes accelerate metabolic reaction velocities by millions of times without being consumed "
        "or altering the chemical equilibrium of the reaction?"
    )
    correct = (
        "Enzymes lower the activation energy ($E_a$) required to reach the transition state, allowing a far greater fraction of reactant molecules to react at physiological temperatures"
    )
    distractors = [
        "Enzymes raise the total thermal energy of the cell by burning cellular glucose in the nucleus",
        "Enzymes alter the overall free energy change ($\\Delta G$) of the reaction, turning endergonic reactions into ATP",
        "Enzymes become permanently incorporated into the products, acting as covalent structural monomers",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_38",
        "archetype": "38_enzymes_biological_catalysts_activation_energy",
        "subskill": "38_enzymes_biological_catalysts_activation_energy",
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
            "concept": "activation_energy_lowering",
        },
        "misconception_tags": ["activation_energy_vs_delta_g_confusion", "enzyme_consumed_in_reaction_myth"],
        "hints": [
            "Activation energy is the initial energy barrier required to start a reaction.",
            "Enzymes provide an alternative reaction pathway with a lower activation energy.",
            "The enzyme is unchanged at the end of the reaction.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Analyze reaction energy profile.\n"
            "Step 2: Note that the green curve (with enzyme) has a much lower peak (lower Ea).\n"
            "Step 3: State mechanism: lowering activation energy."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Define catalyst mode of action",
            "State lowering of activation energy without altering equilibrium",
            f"Select: {correct}",
        ],
    }


def build_subskill_39(seed: int) -> Dict[str, Any]:
    """39_enzymes_lock_and_key_catalytic_mechanism: Lock and key hypothesis."""
    rng = random.Random(seed)
    prompt = (
        "According to the classical 'lock-and-key' model proposed by Emil Fischer, what accounts for the exquisite substrate "
        "specificity exhibited by metabolic enzymes?"
    )
    correct = (
        "The active site of the enzyme possesses a precise, rigid 3D shape complementary to the substrate molecule (the key), forming a temporary enzyme-substrate complex where bonds are strained and catalyzed"
    )
    distractors = [
        "Enzymes absorb any molecule randomly, reshaping their primary amino acid sequence to fit the substrate",
        "Enzymes destroy all surrounding non-polar lipids so that substrates are forced into the active site by pressure",
        "Substrates dissolve the entire enzyme protein into free amino acids to release energy",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_39",
        "archetype": "39_enzymes_lock_and_key_catalytic_mechanism",
        "subskill": "39_enzymes_lock_and_key_catalytic_mechanism",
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
        "misconception_tags": ["lock_and_key_specificity_misconception", "active_site_complementarity_error"],
        "hints": [
            "The active site is the specific pocket where the substrate binds.",
            "Shape complementarity ensures only one specific substrate fits into the active site.",
            "Once products are formed, they detach, leaving the active site free to bind another substrate.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Review lock-and-key hypothesis.\n"
            "Step 2: Active site = lock; Substrate = key.\n"
            "Step 3: Confirm complementary 3D shape mechanism."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain lock-and-key hypothesis",
            "Relate active site complementarity to substrate specificity",
            f"Select: {correct}",
        ],
    }


def build_subskill_40(seed: int) -> Dict[str, Any]:
    """40_enzymes_temperature_velocity_and_optimum_curve: Temperature curve SVG."""
    rng = random.Random(seed)
    optimum_t = rng.choice([37, 40])

    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Enzyme Activity vs Temperature Curve</text>'
        f'<line x1="60" y1="200" x2="400" y2="200" stroke="#0f172a" stroke-width="2"/>'
        f'<line x1="60" y1="200" x2="60" y2="40" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="230" y="225" font-size="10" fill="#0f172a" text-anchor="middle">Temperature (C)</text>'
        f'<text x="25" y="120" font-size="10" fill="#0f172a" transform="rotate(-90 25,120)" text-anchor="middle">Reaction Rate</text>'
        f'<path d="M 60 195 Q 150 170, 230 50 Q 250 65, 290 195" fill="none" stroke="#2563eb" stroke-width="2.5"/>'
        f'<line x1="230" y1="50" x2="230" y2="200" stroke="#0f172a" stroke-dasharray="3,3"/>'
        f'<text x="230" y="42" font-size="10" font-weight="bold" fill="#1d4ed8" text-anchor="middle">Optimum (~{optimum_t} C)</text>'
        f'<text x="330" y="120" font-size="10" font-weight="bold" fill="#dc2626">Thermal Denaturation (>45 C)</text>'
        f'</svg>'
    )

    prompt = (
        f"A human digestive enzyme has an optimum operating temperature of approximately ${optimum_t}^\\circ\\text{{C}}$. "
        f"Why does the enzymatic reaction rate decline sharply to zero when the temperature is raised above $50^\\circ\\text{{C}}$, "
        f"whereas cooling the enzyme to $4^\\circ\\text{{C}}$ merely inactivates it reversibly?"
    )
    correct = (
        "Above $50^\\circ\\text{C}$, high thermal kinetic vibrations rupture hydrogen and ionic bonds, causing irreversible denaturation (permanent alteration of the active site); at $4^\\circ\\text{C}$, the enzyme is intact but collisions are infrequent due to low kinetic energy"
    )
    distractors = [
        "Above $50^\\circ\\text{C}$, the enzyme converts into an inorganic gas; at $4^\\circ\\text{C}$, the enzyme hydrolyzes into pure glucose",
        "Above $50^\\circ\\text{C}$, the substrate freezes into ice crystals; at $4^\\circ\\text{C}$, the enzyme undergoes rapid mitosis",
        "Above $50^\\circ\\text{C}$, the enzyme becomes an antibody; at $4^\\circ\\text{C}$, the active site expands permanently",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_40",
        "archetype": "40_enzymes_temperature_velocity_and_optimum_curve",
        "subskill": "40_enzymes_temperature_velocity_and_optimum_curve",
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
            "optimum_temp": optimum_t,
        },
        "misconception_tags": ["low_temperature_denaturation_myth", "irreversible_vs_reversible_inactivation_error"],
        "hints": [
            "Low temperature does NOT denature enzymes; it only slows down molecular motion (inactivation).",
            "High temperature permanently breaks the tertiary bonds of the active site (denaturation).",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Contrast low temperature (low kinetic energy, reversible inactivation) with high temperature.\n"
            "Step 2: Explain thermal denaturation above optimum.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Distinguish cold inactivation from heat denaturation",
            "Explain rupture of active site tertiary bonds",
            f"Select: {correct}",
        ],
    }


def build_subskill_41(seed: int) -> Dict[str, Any]:
    """41_enzymes_ph_sensitivity_and_stomach_vs_intestine: pH optima curves SVG."""
    rng = random.Random(seed)
    
    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Enzyme Activity vs pH: Stomach Pepsin vs Intestinal Trypsin</text>'
        f'<line x1="50" y1="200" x2="400" y2="200" stroke="#0f172a" stroke-width="2"/>'
        f'<line x1="50" y1="200" x2="50" y2="40" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="225" y="225" font-size="10" fill="#0f172a" text-anchor="middle">pH Scale (1 to 12)</text>'
        f'<text x="20" y="120" font-size="10" fill="#0f172a" transform="rotate(-90 20,120)" text-anchor="middle">Activity</text>'
        f'<path d="M 60 195 Q 100 50, 140 195" fill="none" stroke="#ef4444" stroke-width="2.5"/>'
        f'<text x="100" y="42" font-size="10" font-weight="bold" fill="#dc2626" text-anchor="middle">Pepsin (Optimum pH ~2)</text>'
        f'<path d="M 240 195 Q 290 50, 340 195" fill="none" stroke="#16a34a" stroke-width="2.5"/>'
        f'<text x="290" y="42" font-size="10" font-weight="bold" fill="#15803d" text-anchor="middle">Trypsin (Optimum pH ~8)</text>'
        f'</svg>'
    )

    prompt = (
        "In the human digestive tract, pepsin operates in the stomach while trypsin operates in the duodenum (small intestine). "
        "What explains why pepsin ceases to function completely once acidic stomach chyme enters the alkaline duodenum?"
    )
    correct = (
        "Pepsin has an acidic optimum pH (~2); when exposed to the alkaline environment of the duodenum (pH ~8 maintained by bile and pancreatic bicarbonate), the alteration in H+ concentration disrupts ionic bonds in pepsin's active site, denaturing it"
    )
    distractors = [
        "Pepsin is converted directly into trypsin by intestinal villi through enzymatic condensation synthesis",
        "Pepsin dissolves into water and evaporates through the mesenteric blood vessels",
        "Pepsin freezes because the duodenum is much colder than the stomach",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_41",
        "archetype": "41_enzymes_ph_sensitivity_and_stomach_vs_intestine",
        "subskill": "41_enzymes_ph_sensitivity_and_stomach_vs_intestine",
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
            "pepsin_ph": 2,
            "trypsin_ph": 8,
        },
        "misconception_tags": ["enzyme_ph_optimum_universality_myth", "ionic_charge_disruption_ph_error"],
        "hints": [
            "Enzymes have distinct pH optima adapted to their anatomical locations.",
            "Stomach pepsin works at pH ~2 (acidic); duodenal trypsin works at pH ~8 (alkaline).",
            "Shifting an enzyme away from its optimum pH alters ionic charges, causing denaturation.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify pH optima for pepsin (pH 2) and trypsin (pH 8).\n"
            "Step 2: Note that changing pH from 2 to 8 in the duodenum denatures pepsin.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Compare stomach vs intestinal pH environments",
            "Explain pH denaturation via ionic charge disruption",
            f"Select: {correct}",
        ],
    }


def build_subskill_42(seed: int) -> Dict[str, Any]:
    """42_enzymes_substrate_concentration_saturation_vmax: Substrate concentration & Vmax SVG."""
    rng = random.Random(seed)
    
    svg = (
        f'<svg viewBox="0 0 440 240" width="100%" height="240" xmlns="http://www.w3.org/2000/svg">'
        f'<!-- Seed: {seed} -->'
        f'<rect width="440" height="240" fill="#f8fafc" stroke="#cbd5e1" stroke-width="2" rx="8"/>'
        f'<text x="220" y="24" font-size="12" font-weight="bold" fill="#0f172a" text-anchor="middle">Enzyme Velocity vs Substrate Concentration: Vmax Plateau</text>'
        f'<line x1="60" y1="200" x2="400" y2="200" stroke="#0f172a" stroke-width="2"/>'
        f'<line x1="60" y1="200" x2="60" y2="40" stroke="#0f172a" stroke-width="2"/>'
        f'<text x="230" y="225" font-size="10" fill="#0f172a" text-anchor="middle">[Substrate Concentration]</text>'
        f'<text x="25" y="120" font-size="10" fill="#0f172a" transform="rotate(-90 25,120)" text-anchor="middle">Velocity (V)</text>'
        f'<path d="M 60 200 Q 150 70, 400 70" fill="none" stroke="#7c3aed" stroke-width="2.5"/>'
        f'<line x1="60" y1="70" x2="400" y2="70" stroke="#0f172a" stroke-dasharray="3,3"/>'
        f'<text x="90" y="62" font-size="11" font-weight="bold" fill="#6d28d9">Vmax Plateau</text>'
        f'<text x="280" y="105" font-size="10" fill="#475569">All Active Sites Saturated</text>'
        f'</svg>'
    )

    prompt = (
        "When substrate concentration is increased progressively in an enzyme-catalyzed reaction, the reaction rate "
        "initially increases linearly, but eventually plateaus at a constant maximum velocity ($V_{\\max}$). "
        "What factor becomes limiting at this plateau phase?"
    )
    correct = (
        "Enzyme concentration becomes limiting; all available active sites are completely saturated with substrate molecules, so increasing substrate concentration further cannot increase the turnover rate"
    )
    distractors = [
        "Substrate molecules run out of thermal kinetic energy and freeze in place",
        "Water molecules are completely consumed by dehydration condensation synthesis in the active site",
        "Enzymes undergo spontaneous denaturation because of excess substrate collision",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_42",
        "archetype": "42_enzymes_substrate_concentration_saturation_vmax",
        "subskill": "42_enzymes_substrate_concentration_saturation_vmax",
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
            "curve_type": "saturation_vmax",
        },
        "misconception_tags": ["vmax_limiting_factor_confusion", "substrate_saturation_error"],
        "hints": [
            "At low substrate concentration, active sites are empty (substrate is limiting).",
            "At high substrate concentration, all enzyme active sites are occupied (enzyme concentration is limiting).",
            "To increase the rate past Vmax, more enzyme must be added.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Analyze hyperbolic saturation curve.\n"
            "Step 2: Identify limiting factor at plateau: enzyme active site availability.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain Michaelis-Menten saturation kinetics",
            "Identify enzyme active site saturation at Vmax",
            f"Select: {correct}",
        ],
    }


def build_subskill_43(seed: int) -> Dict[str, Any]:
    """43_enzymes_everyday_applications_biotech: Biotechnology applications of enzymes."""
    rng = random.Random(seed)
    applications = [
        ("biological washing powders", "Proteases and lipases", "hydrolyze insoluble protein stains (blood, egg) and lipid stains (grease, oil) into soluble amino acids and fatty acids at gentle washing temperatures (30-40 C)"),
        ("fruit juice clarification", "Pectinases", "hydrolyze insoluble pectin cement in plant cell walls, increasing juice yield and producing clear, transparent fruit juices"),
        ("meat tenderization", "Proteolytic enzymes (such as papain from papaya)", "break down tough structural connective tissue proteins (collagen and elastin) to make meat tender before cooking"),
    ]
    app_name, enzyme_used, mechanism = rng.choice(applications)

    prompt = (
        f"In industrial biotechnology, enzymes are widely utilized in commercial products. Which enzyme class is used in "
        f"{app_name}, and how does it function ({mechanism})?"
    )
    correct = f"{enzyme_used}; {mechanism}"
    other = [a for a in applications if a[0] != app_name]
    distractors = [f"{o[1]}; {o[2]}" for o in other[:2]] + [
        "Cellulose synthases; synthesize extra cell wall fibrils to preserve food freshness"
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_43",
        "archetype": "43_enzymes_everyday_applications_biotech",
        "subskill": "43_enzymes_everyday_applications_biotech",
        "topic": "The chemistry of life",
        "grade": 10,
        "subject": "Life Sciences",
        "term": 1,
        "caps_weight_percent": 15,
        "suggested_duration_mins": 3,
        "modality": "applied_biotechnology",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": None,
        "misconception_tags": ["biotech_enzyme_application_confusion", "biological_washing_powder_mechanism_error"],
        "hints": [
            f"Think about the biochemical substrates that need to be broken down in {app_name}.",
            f"Enzyme: {enzyme_used}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify biotechnology application: {app_name}.\nStep 2: Match to specific enzyme catalyst.\nStep 3: Confirm mechanism: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify enzyme used in {app_name}",
            "Explain industrial catalytic benefit",
            f"Select: {correct}",
        ],
    }


# ============================================================================
# ARCHETYPES 44-50: NUCLEIC ACIDS, VITAMINS, RDA & SYNTHESIS
# ============================================================================

def build_subskill_44(seed: int) -> Dict[str, Any]:
    """44_nucleic_acids_nucleotide_monomer_overview: DNA vs RNA nucleotides."""
    rng = random.Random(seed)
    prompt = (
        "Nucleic acids (DNA and RNA) are informational macromolecules composed of nucleotide monomers. "
        "What three chemical components make up every individual nucleotide, and what pentose sugar distinguishes DNA from RNA?"
    )
    correct = (
        "A pentose sugar, a phosphate group, and a nitrogenous base; DNA contains deoxyribose sugar (with thymine), while RNA contains ribose sugar (with uracil)"
    )
    distractors = [
        "A glycerol molecule, three fatty acids, and an amino group; DNA contains glucose while RNA contains sucrose",
        "An amino acid, a carboxyl group, and a peptide bond; DNA contains keratin while RNA contains collagen",
        "A cellulose microfibril, a calcium pectate layer, and starch; DNA contains maltose while RNA contains lactose",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_44",
        "archetype": "44_nucleic_acids_nucleotide_monomer_overview",
        "subskill": "44_nucleic_acids_nucleotide_monomer_overview",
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
        "misconception_tags": ["nucleotide_components_error", "dna_rna_sugar_distinction_confusion"],
        "hints": [
            "Every nucleotide consists of sugar + phosphate + nitrogenous base.",
            "Deoxyribose has one less oxygen than ribose.",
            "DNA uses Thymine; RNA uses Uracil.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: List nucleotide 3 components.\n"
            "Step 2: Differentiate DNA (deoxyribose, thymine) from RNA (ribose, uracil).\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "List 3 components of nucleotides",
            "Contrast DNA deoxyribose/thymine with RNA ribose/uracil",
            f"Select: {correct}",
        ],
    }


def build_subskill_45(seed: int) -> Dict[str, Any]:
    """45_vitamins_fat_soluble_adk_metabolic_roles: Fat-soluble vitamins A, D, E, K."""
    rng = random.Random(seed)
    vitamins = [
        ("Vitamin A (retinol)", "Rhodopsin vision pigment in retina rods", "Night blindness (nyctalopia) and dry cornea (xerophthalmia)"),
        ("Vitamin D (calciferol)", "Stimulating active calcium absorption in intestine for bone calcification", "Rickets in children (soft bowed leg bones) and osteomalacia in adults"),
        ("Vitamin K (phylloquinone)", "Synthesis of prothrombin and blood clotting factors in liver", "Defective blood coagulation and uncontrolled haemorrhage/bleeding"),
    ]
    name, role, defic = rng.choice(vitamins)

    prompt = (
        f"Vitamins A, D, E, and K are fat-soluble organic compounds stored in adipose tissue and liver. "
        f"What is the vital physiological role and deficiency condition associated with {name}?"
    )
    correct = f"Role: {role}; Deficiency: {defic}"
    other = [v for v in vitamins if v[0] != name]
    distractors = [f"Role: {o[1]}; Deficiency: {o[2]}" for o in other[:2]] + [
        "Role: Hydrolyzes starch into glucose; Deficiency: Kwashiorkor"
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_45",
        "archetype": "45_vitamins_fat_soluble_adk_metabolic_roles",
        "subskill": "45_vitamins_fat_soluble_adk_metabolic_roles",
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
        "misconception_tags": ["fat_soluble_vitamin_confusion", "vitamin_deficiency_symptom_error"],
        "hints": [
            "Fat-soluble vitamins: A, D, E, K.",
            f"Focus on {name}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": f"Step 1: Identify vitamin: {name}.\nStep 2: Match to biochemical role and deficiency disorder.\nStep 3: Correct answer: {correct}.",
        "canonical_solution": correct,
        "solution_steps": [
            f"Identify {name} function",
            f"Match to {defic}",
            f"Select: {correct}",
        ],
    }


def build_subskill_46(seed: int) -> Dict[str, Any]:
    """46_vitamins_water_soluble_bc_deficiency_scurvy: Water-soluble vitamins B & C."""
    rng = random.Random(seed)
    prompt = (
        "Vitamin C (ascorbic acid) is a water-soluble vitamin that cannot be synthesized by human cells. "
        "Why is daily dietary intake of Vitamin C essential, and what clinical deficiency disease develops when fresh fruit and vegetables are absent from the diet?"
    )
    correct = (
        "Vitamin C is a required cofactor for collagen protein synthesis and antioxidant protection; deficiency causes scurvy (bleeding gums, fragile capillaries, poor wound healing, and loose teeth)"
    )
    distractors = [
        "Vitamin C synthesizes glycogen in the liver; deficiency causes beriberi and paralysis",
        "Vitamin C forms the central atom of chlorophyll; deficiency causes goitre in the neck",
        "Vitamin C builds calcium hydroxyapatite; deficiency causes kwashiorkor and swollen abdomen",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_46",
        "archetype": "46_vitamins_water_soluble_bc_deficiency_scurvy",
        "subskill": "46_vitamins_water_soluble_bc_deficiency_scurvy",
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
        "misconception_tags": ["scurvy_vitamin_c_collagen_link_error", "water_soluble_vitamin_storage_confusion"],
        "hints": [
            "Water-soluble vitamins cannot be stored in large amounts; excess is excreted in urine.",
            "Vitamin C is essential for proline hydroxylation during collagen synthesis.",
            "Collagen failure leads to capillary fragility and bleeding gums (scurvy).",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Identify role of Vitamin C (collagen synthesis).\n"
            "Step 2: Identify deficiency disease: scurvy.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Explain Vitamin C requirement for collagen",
            "Identify scurvy symptoms",
            f"Select: {correct}",
        ],
    }


def build_subskill_47(seed: int) -> Dict[str, Any]:
    """47_recommended_dietary_allowance_rda_and_balanced_diet: RDA & macronutrient ratios."""
    rng = random.Random(seed)
    prompt = (
        "According to nutritional science guidelines for adolescents, what is the Recommended Dietary Allowance (RDA) "
        "energy contribution proportion across the three primary macronutrient classes in a healthy, balanced diet?"
    )
    correct = (
        "Carbohydrates: $55\\text{--}60\\%$ (primary energy); Lipids: $25\\text{--}30\\%$ (essential fatty acids and insulation); Proteins: $10\\text{--}15\\%$ (growth, repair, and enzymes)"
    )
    distractors = [
        "Carbohydrates: $10\\%$; Lipids: $80\\%$; Proteins: $10\\%$",
        "Carbohydrates: $5\\%$; Lipids: $15\\%$; Proteins: $80\\%$",
        "Carbohydrates: $33{,}3\\%$; Lipids: $33{,}3\\%$; Proteins: $33{,}3\\%$ exactly",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_47",
        "archetype": "47_recommended_dietary_allowance_rda_and_balanced_diet",
        "subskill": "47_recommended_dietary_allowance_rda_and_balanced_diet",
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
        "misconception_tags": ["rda_macronutrient_distribution_error", "balanced_diet_proportions_confusion"],
        "hints": [
            "Carbohydrates should provide more than half of daily caloric intake.",
            "Proteins are building blocks needed in moderate amounts (~10-15%).",
            "Fats provide concentrated energy (~25-30%).",
        ],
        "marks": 2,
        "total_marks": 2,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Review dietary guidelines for macronutrients.\n"
            "Step 2: Allocate energy proportions: ~55-60% carbs, ~25-30% lipids, ~10-15% proteins.\n"
            "Step 3: Confirm answer."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Recall dietary macronutrient balance",
            "Assign ~55% carbs, ~30% fat, ~15% protein",
            f"Select: {correct}",
        ],
    }


def build_subskill_48(seed: int) -> Dict[str, Any]:
    """48_comprehensive_biochemical_nutritional_label_analysis: Quantitative food label energy math."""
    rng = random.Random(seed)
    carbs_g = rng.choice([20, 25, 30, 40])
    protein_g = rng.choice([5, 8, 10, 12])
    fat_g = rng.choice([4, 6, 8, 10])

    # 17 kJ per g carbs, 17 kJ per g protein, 37 kJ per g fat
    carbs_kj = carbs_g * 17
    protein_kj = protein_g * 17
    fat_kj = fat_g * 37
    total_energy_kj = carbs_kj + protein_kj + fat_kj

    prompt = (
        f"A packaged breakfast cereal bar nutritional label displays the following macronutrient composition per serving: "
        f"Carbohydrates: ${carbs_g}\\text{{ g}}$, Proteins: ${protein_g}\\text{{ g}}$, Total Fat: ${fat_g}\\text{{ g}}$. "
        f"Using biological energy values of $17\\text{{ kJ/g}}$ for carbohydrates, $17\\text{{ kJ/g}}$ for proteins, and "
        f"$37\\text{{ kJ/g}}$ for fats, calculate the total energy content of one cereal bar in kilojoules ($\\text{{kJ}}$)."
    )
    correct = f"${total_energy_kj}\\text{{ kJ}}$"
    distractors = [
        f"${(carbs_g + protein_g + fat_g) * 17}\\text{{ kJ}}$",
        f"${(carbs_g + protein_g + fat_g) * 37}\\text{{ kJ}}$",
        f"${total_energy_kj // 2}\\text{{ kJ}}$",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_48",
        "archetype": "48_comprehensive_biochemical_nutritional_label_analysis",
        "subskill": "48_comprehensive_biochemical_nutritional_label_analysis",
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
        "misconception_tags": ["energy_value_per_gram_error", "nutritional_label_math_confusion"],
        "hints": [
            "Energy from carbs = Mass * 17 kJ/g.",
            "Energy from protein = Mass * 17 kJ/g.",
            "Energy from fat = Mass * 37 kJ/g.",
            f"Total = ${carbs_kj} + {protein_kj} + {fat_kj} = {total_energy_kj}\\text{{ kJ}}$.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Energy from carbohydrates: ${carbs_g}\\text{{ g}} \\times 17\\text{{ kJ/g}} = {carbs_kj}\\text{{ kJ}}$.\n"
            f"Step 2: Energy from proteins: ${protein_g}\\text{{ g}} \\times 17\\text{{ kJ/g}} = {protein_kj}\\text{{ kJ}}$.\n"
            f"Step 3: Energy from fats: ${fat_g}\\text{{ g}} \\times 37\\text{{ kJ/g}} = {fat_kj}\\text{{ kJ}}$.\n"
            f"Step 4: Total energy: ${carbs_kj} + {protein_kj} + {fat_kj} = {correct}$."
        ),
        "canonical_solution": f"$\\text{{Total Energy}} = ({carbs_g}\\times 17) + ({protein_g}\\times 17) + ({fat_g}\\times 37) = {correct}$.",
        "solution_steps": [
            f"Compute carb energy: {carbs_g} * 17 = {carbs_kj} kJ",
            f"Compute protein energy: {protein_g} * 17 = {protein_kj} kJ",
            f"Compute fat energy: {fat_g} * 37 = {fat_kj} kJ",
            f"Sum total: {correct}",
        ],
    }


def build_subskill_49(seed: int) -> Dict[str, Any]:
    """49_capstone_biochemical_synthesis_rider: 4-test deductive autopsy rider."""
    rng = random.Random(seed)
    prompt = (
        "A food science laboratory conducts four diagnostic biochemical assays on an unknown homogenized food sample X:\n"
        "1. **Iodine test**: Stays yellow-brown.\n"
        "2. **Benedict's test (heated)**: Turns dense brick-red precipitate.\n"
        "3. **Biuret test**: Turns distinct violet/purple.\n"
        "4. **Ethanol emulsion test**: Remains completely clear.\n"
        "What is the definitive nutritional macromolecular profile of food sample X?"
    )
    correct = "Sample X contains reducing sugars and proteins, but lacks starch and lipids"
    distractors = [
        "Sample X contains starch and lipids, but lacks reducing sugars and proteins",
        "Sample X contains all four nutrient classes (starch, reducing sugars, proteins, and lipids)",
        "Sample X contains only inorganic water and mineral salts with zero organic nutrients",
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "id": f"ls10_chem_{seed}_49",
        "archetype": "49_capstone_biochemical_synthesis_rider",
        "subskill": "49_capstone_biochemical_synthesis_rider",
        "topic": "The chemistry of life",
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
        "misconception_tags": ["biochemical_reagent_matrix_synthesis_error", "food_test_interpretation_confusion"],
        "hints": [
            "Iodine yellow-brown = NO starch.",
            "Benedict's brick-red = YES reducing sugars.",
            "Biuret violet = YES proteins.",
            "Ethanol emulsion clear = NO lipids.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            "Step 1: Iodine negative -> No starch.\n"
            "Step 2: Benedict's positive -> Reducing sugars present.\n"
            "Step 3: Biuret positive -> Proteins present.\n"
            "Step 4: Ethanol emulsion negative -> No lipids.\n"
            f"Step 5: Deduce profile: {correct}."
        ),
        "canonical_solution": correct,
        "solution_steps": [
            "Evaluate Iodine test result (negative for starch)",
            "Evaluate Benedict's test result (positive for reducing sugars)",
            "Evaluate Biuret test result (positive for proteins)",
            "Evaluate Ethanol test result (negative for lipids)",
            f"Synthesize: {correct}",
        ],
    }


def build_subskill_50(seed: int) -> Dict[str, Any]:
    """50_diagnostic_misconception_autopsy_chemistry_of_life: Repair top 3 biochemistry misconceptions."""
    rng = random.Random(seed)
    misconceptions = [
        (
            "A learner states: 'Water is an organic molecule because it is essential for living organisms and makes up 70% of human body mass.'",
            "Water ($H_2O$) is an inorganic compound because its molecules lack carbon atoms; living necessity does not define organic chemistry",
            [
                "Water is an organic molecule because it contains oxygen atoms that participate in respiration",
                "Water is an organic protein made of amino acids bonded to hydrogen gas",
                "Water is a carbohydrate because it has a 2:1 hydrogen-to-oxygen ratio",
            ],
            "Inorganic vs organic definition misconception",
        ),
        (
            "A learner writes in an exam: 'When boiled above 60 C, enzymes are killed because they are living organisms.'",
            "Enzymes are non-living biological protein molecules; heating does not 'kill' them but causes thermal denaturation (rupture of hydrogen and ionic bonds), destroying the active site's 3D catalytic shape",
            [
                "Enzymes are single-celled bacteria that die from fever heat inside lysosomes",
                "Enzymes are living organelles that undergo apoptosis when exposed to sunlight",
                "Enzymes freeze into solid bone minerals when heated above 60 C",
            ],
            "Enzymes are alive myth",
        ),
        (
            "A learner argues: 'All dietary fats are unhealthy poisons that should be completely eliminated from the human diet.'",
            "Fats are essential macronutrients; unsaturated fatty acids (omega-3 and omega-6) are vital for cell membrane structure, nervous tissue function, shock absorption, and absorbing fat-soluble vitamins (A, D, E, K); only excess saturated and trans-fats increase cardiovascular disease risk",
            [
                "Fats are toxic because they cannot be digested by any human digestive enzyme",
                "All fats convert into hydrochloric acid inside the bloodstream within 10 minutes",
                "Fats are non-essential because human liver cells synthesize all essential fatty acids directly from atmospheric nitrogen",
            ],
            "All fats are bad misconception",
        ),
    ]
    flawed_stmt, correct, distractors, topic_tag = rng.choice(misconceptions)
    options = [correct] + distractors
    rng.shuffle(options)

    prompt = (
        f"A diagnostic autopsy of learner exam scripts highlighted the following common misconception: "
        f"\"{flawed_stmt}\" "
        f"Which statement provides the rigorous, scientifically accurate correction?"
    )

    return {
        "id": f"ls10_chem_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_chemistry_of_life",
        "subskill": "50_diagnostic_misconception_autopsy_chemistry_of_life",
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
        "misconception_tags": ["chemistry_of_life_diagnostic_autopsy", "enzyme_living_myth", "water_organic_confusion"],
        "hints": [
            "Diagnose the conceptual error in the student statement.",
            f"Focus on the biological reality regarding {topic_tag}.",
            "Cross-check the macromolecule monomers, reagent colour changes, and mineral/vitamin deficiency symptoms to rule out mismatches.",
        ],
        "marks": 3,
        "total_marks": 3,
        "sample_answer": correct,
        "worked_solution": (
            f"Step 1: Identify error in student assertion: {flawed_stmt}\n"
            f"Step 2: Provide precise biochemical correction: {correct}\n"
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
    "26_food_test_non_reducing_sugars_acid_hydrolysis": build_subskill_26,
    "27_lipids_elemental_makeup_and_triglyceride_structure": build_subskill_27,
    "28_lipids_saturated_vs_unsaturated_fatty_acids": build_subskill_28,
    "29_lipids_cholesterol_atherosclerosis_cardiovascular": build_subskill_29,
    "30_lipids_biological_functions_insulation_protection": build_subskill_30,
    "31_food_test_lipids_ethanol_emulsion_grease_spot": build_subskill_31,
    "32_proteins_amino_acid_monomer_structure": build_subskill_32,
    "33_proteins_peptide_bond_condensation_synthesis": build_subskill_33,
    "34_proteins_four_levels_of_structural_folding": build_subskill_34,
    "35_proteins_denaturation_causes_and_consequences": build_subskill_35,
    "36_proteins_functional_diversity_structural_enzymes_hormones": build_subskill_36,
    "37_food_test_proteins_biuret_test_investigation": build_subskill_37,
    "38_enzymes_biological_catalysts_activation_energy": build_subskill_38,
    "39_enzymes_lock_and_key_catalytic_mechanism": build_subskill_39,
    "40_enzymes_temperature_velocity_and_optimum_curve": build_subskill_40,
    "41_enzymes_ph_sensitivity_and_stomach_vs_intestine": build_subskill_41,
    "42_enzymes_substrate_concentration_saturation_vmax": build_subskill_42,
    "43_enzymes_everyday_applications_biotech": build_subskill_43,
    "44_nucleic_acids_nucleotide_monomer_overview": build_subskill_44,
    "45_vitamins_fat_soluble_adk_metabolic_roles": build_subskill_45,
    "46_vitamins_water_soluble_bc_deficiency_scurvy": build_subskill_46,
    "47_recommended_dietary_allowance_rda_and_balanced_diet": build_subskill_47,
    "48_comprehensive_biochemical_nutritional_label_analysis": build_subskill_48,
    "49_capstone_biochemical_synthesis_rider": build_subskill_49,
    "50_diagnostic_misconception_autopsy_chemistry_of_life": build_subskill_50,
}

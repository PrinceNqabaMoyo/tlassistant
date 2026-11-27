"""Grade 11 Life Sciences: Cellular Respiration Archetypes 01 to 25.

Covers:
- 01: Cellular respiration definition and catabolic exergonic nature
- 02: ATP molecular structure (adenine, ribose, three phosphate groups)
- 03: ATP-ADP energy cycle and biological energy currency
- 04: Aerobic cellular respiration word and chemical equations
- 05: Mitochondrion outer and inner double membrane structure
- 06: Mitochondrion cristae folding and surface area adaptation
- 07: Mitochondrion liquid matrix composition, enzymes, and mtDNA
- 08: Three stages overview and cellular compartmentalisation
- 09: Glycolysis location, raw materials, and initial ATP investment
- 10: Glycolysis glucose splitting into two pyruvic acid molecules
- 11: Glycolysis net ATP yield (2 ATP) and NADH reduction
- 12: Transition link reaction (pyruvate to acetyl-CoA in transit)
- 13: Krebs cycle exact matrix location and starting reactants
- 14: Krebs cycle cyclical decarboxylation and carbon loss (CO2 release)
- 15: Krebs cycle coenzyme reduction (NADH and FADH2)
- 16: Krebs cycle substrate-level ATP generation
- 17: Oxidative phosphorylation cristae location and protein complexes
- 18: Electron transport chain redox flow and cytochromes
- 19: Chemiosmotic proton gradient pumping across inner membrane
- 20: ATP synthase stalked rotor particles and oxidative phosphorylation
- 21: Molecular oxygen as terminal electron acceptor forming water
- 22: Quantitative aerobic ATP accounting (36 to 38 ATP budget)
- 23: Anaerobic respiration definition and oxygen deprivation
- 24: Lactic acid fermentation in human skeletal muscle during exercise
- 25: Lactic acid fermentation regeneration of NAD+ for glycolysis

Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_cellular_respiration_common import (
    _fmt_sa,
    _make_id,
    build_mitochondrion_ultrastructure_svg,
    build_atp_adp_cycle_svg,
    build_aerobic_pathway_overview_svg,
    build_krebs_cycle_svg,
    build_oxidative_phosphorylation_etc_svg,
    build_fermentation_comparison_svg,
)


# =============================================================================
# ARCHETYPES 01 - 25
# =============================================================================

def build_01_cellular_respiration_definition_and_catabolic_nature(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_01", seed, 1)
    svg_data = build_atp_adp_cycle_svg(seed)

    prompt = (
        "All active living cells require a continuous supply of metabolic energy.\n\n"
        "1. Define the biological process of cellular respiration.\n"
        "2. Explain why cellular respiration is categorized as a catabolic and exergonic reaction.\n"
        "3. Name the primary organic substrate broken down during cellular respiration."
    )
    ans = (
        "1. Cellular respiration is the chemical breakdown of organic food molecules (glucose) inside cells to release energy in the form of ATP; "
        "2. Catabolic because complex glucose is broken down into simple inorganic molecules (CO2 and H2O); exergonic because energy is released; "
        "3. Glucose."
    )
    memo = (
        "1. Definition [2]: The biochemical breakdown of organic compounds (glucose) within living cells [1] to release chemical energy stored in ATP molecules [1].\n"
        "2. Catabolic and exergonic classification [3]: Catabolic because it breaks down large, energy-rich organic molecules (glucose) into smaller, simpler inorganic compounds (carbon dioxide and water) [2]; exergonic because it releases free energy rather than absorbing it [1].\n"
        "3. Primary organic substrate [1]: Glucose (monosaccharide) [1]."
    )
    hints = {
        "tier_1": "Respiration breaks down food to make ATP for the cell.",
        "tier_2": "Catabolic means breaking down; exergonic means releasing energy.",
        "tier_3": "1. Biochemical breakdown of glucose releasing ATP. 2. Breaks complex glucose to simple CO2/H2O; releases energy. 3. Glucose.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "01_cellular_respiration_definition_and_catabolic_nature",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["respiration_confused_with_breathing", "catabolic_exergonic_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Cellular respiration formal definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Catabolic and exergonic explanation", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Glucose primary substrate named", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_02_atp_molecular_structure_and_adenosine_nucleotide(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_02", seed, 2)
    svg_data = build_atp_adp_cycle_svg(seed)

    prompt = (
        "Adenosine triphosphate (ATP) serves as the universal energy carrier of all living organisms.\n\n"
        "1. Write out the full biological name for the abbreviation ATP.\n"
        "2. List the three chemical components that constitute a single molecule of ATP.\n"
        "3. Identify which specific chemical bond is broken when ATP delivers energy to power cellular work."
    )
    ans = (
        "1. Adenosine triphosphate; "
        "2. Nitrogenous base (adenine), 5-carbon pentose sugar (ribose), and three phosphate groups; "
        "3. The high-energy terminal phosphoanhydride bond between the second and third phosphate groups."
    )
    memo = (
        "1. Full name [1]: Adenosine triphosphate [1].\n"
        "2. Three chemical components [3]: Nitrogenous base adenine [1], pentose ribose sugar [1], and three phosphate groups [1].\n"
        "3. High-energy bond [2]: The terminal (outermost / third) high-energy phosphate bond [1] linking the second and third phosphate groups [1]."
    )
    hints = {
        "tier_1": "ATP has adenine, ribose, and three phosphates.",
        "tier_2": "The energy is released when the third (outer) phosphate bond breaks.",
        "tier_3": "1. Adenosine triphosphate. 2. Adenine, ribose, 3 phosphates. 3. Terminal high-energy phosphate bond.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "02_atp_molecular_structure_and_adenosine_nucleotide",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["atp_abbreviation_error", "terminal_phosphate_bond_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Adenosine triphosphate naming", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Three chemical building blocks listed", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Terminal phosphate bond identification", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_03_atp_adp_cycle_and_biological_energy_currency(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_03", seed, 3)
    svg_data = build_atp_adp_cycle_svg(seed)

    prompt = (
        "Cellular energy transactions operate via the reversible ATP-ADP cycle.\n\n"
        "1. Write down the chemical equation representing the hydrolysis of ATP.\n"
        "2. State two specific cellular functions that directly consume ATP energy.\n"
        "3. Explain why ATP is called the 'energy currency' rather than glucose."
    )
    ans = (
        "1. ATP + H2O -> ADP + Pi + Energy; "
        "2. Muscle contraction, active transport (sodium-potassium pump), protein synthesis, cell division; "
        "3. ATP releases manageable, standardized packets of energy immediately usable in single-step cellular reactions, whereas glucose contains too much energy for direct one-step utilization."
    )
    memo = (
        "1. Hydrolysis equation [2]: ATP -> ADP + Inorganic phosphate (Pi) + Free Energy [2].\n"
        "2. Two cellular functions [2]: Any two of: Active transport / pump mechanisms [1], muscle contraction / mechanical work [1], anabolic synthesis of biomolecules [1], nerve impulse conduction [1].\n"
        "3. Energy currency concept [2]: Glucose stores too large a packet of energy to be spent directly on single molecular reactions [1]; ATP provides small, immediate, standardized units of energy readily accepted by all enzymes [1]."
    )
    hints = {
        "tier_1": "ATP becomes ADP + Pi when it releases energy.",
        "tier_2": "Cells use ATP for muscle movement, active transport, and building proteins.",
        "tier_3": "1. ATP -> ADP + Pi + Energy. 2. Active transport and muscle contraction. 3. Immediate, manageable energy packets.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "03_atp_adp_cycle_and_biological_energy_currency",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["atp_hydrolysis_equation_error", "energy_currency_concept_vague"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "ATP hydrolysis chemical equation", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Two cellular energy-consuming processes", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Energy currency analogy explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_04_aerobic_cellular_respiration_word_and_chemical_equation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_04", seed, 4)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "In the presence of molecular oxygen, eukaryotic cells carry out complete aerobic oxidation of glucose.\n\n"
        "1. Write down the complete word equation for aerobic cellular respiration.\n"
        "2. Write down the balanced chemical formula equation for aerobic cellular respiration.\n"
        "3. Name the two metabolic waste products produced that are expelled from the organism."
    )
    ans = (
        "1. Glucose + Oxygen -> Carbon dioxide + Water + Energy (ATP); "
        "2. C6H12O6 + 6O2 -> 6CO2 + 6H2O + 36-38 ATP; "
        "3. Carbon dioxide (CO2) and water (H2O)."
    )
    memo = (
        "1. Word equation [2]: Glucose + Oxygen [1] -> Carbon dioxide + Water + Energy (ATP) [1].\n"
        "2. Balanced chemical equation [3]:\n"
        "   $$\\text{C}_6\\text{H}_{12}\\text{O}_6 + 6\\text{O}_2 \\rightarrow 6\\text{CO}_2 + 6\\text{H}_2\\text{O} + 36\\text{--}38\\text{ ATP}$$\n"
        "   (1 mark for reactants, 1 mark for products, 1 mark for correct stoichiometric balancing).\n"
        "3. Two waste products [2]: Carbon dioxide (CO₂) [1] and excess water (H₂O) [1]."
    )
    hints = {
        "tier_1": "Reactants are glucose and oxygen; products are CO2, water, and ATP.",
        "tier_2": "Formula equation: C6H12O6 + 6O2 -> 6CO2 + 6H2O + 36-38 ATP.",
        "tier_3": "1. Glucose + Oxygen -> CO2 + Water + ATP. 2. C6H12O6 + 6O2 -> 6CO2 + 6H2O + ATP. 3. Carbon dioxide and water.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "04_aerobic_cellular_respiration_word_and_chemical_equation",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 7,
        "hints": hints,
        "misconception_tags": ["respiration_equation_balancing_error", "waste_product_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Word equation components", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Balanced chemical equation stoichiometry", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Two waste products identified", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_05_mitochondrion_outer_and_inner_double_membrane(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_05", seed, 5)
    svg_data = build_mitochondrion_ultrastructure_svg(seed, highlight="outer_membrane")

    prompt = (
        "Mitochondria are bounded by an envelope consisting of two distinct lipid bilayers.\n\n"
        "1. Contrast the structural appearance of the outer mitochondrial membrane with the inner mitochondrial membrane.\n"
        "2. State the biological function of the narrow intermembrane space enclosed between them.\n"
        "3. Name the organelle known as the 'powerhouse of the cell'."
    )
    ans = (
        "1. The outer membrane is smooth, while the inner membrane is deeply folded into cristae; "
        "2. Serves as a narrow compartment to accumulate pumped protons (H+), creating a steep electrochemical gradient for ATP synthesis; "
        "3. Mitochondrion (plural: mitochondria)."
    )
    memo = (
        "1. Structural contrast [2]: The outer membrane is smooth and continuous [1]; the inner membrane is extensively folded into finger-like projections called cristae [1].\n"
        "2. Intermembrane space function [2]: Acts as a restricted reservoir where hydrogen protons (H⁺) are pumped by the electron transport chain [1], establishing a steep electrochemical proton gradient [1].\n"
        "3. Powerhouse organelle [1]: Mitochondrion / mitochondria [1]."
    )
    hints = {
        "tier_1": "Outer is smooth; inner has folds called cristae.",
        "tier_2": "Protons are pumped into the space between the membranes.",
        "tier_3": "1. Smooth outer vs folded inner cristae. 2. Accumulates H+ protons for chemiosmosis. 3. Mitochondrion.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "05_mitochondrion_outer_and_inner_double_membrane",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["smooth_vs_folded_inverted", "proton_reservoir_function_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Outer vs inner membrane structural contrast", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Intermembrane space proton accumulation role", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Mitochondrion identification", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_06_mitochondrion_cristae_surface_area_adaptation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_06", seed, 6)
    svg_data = build_mitochondrion_ultrastructure_svg(seed)

    prompt = (
        "Infoldings of the inner mitochondrial membrane are designated as cristae.\n\n"
        "1. Give the biological term for the internal shelf-like folds of the inner membrane.\n"
        "2. Explain how the folded nature of cristae serves as a structural adaptation for aerobic respiration.\n"
        "3. Name two vital biochemical complexes embedded directly within the cristae membranes."
    )
    ans = (
        "1. Cristae (singular: crista); "
        "2. Greatly increases the surface area to accommodate thousands of electron transport chain protein complexes and ATP synthase stalked enzymes; "
        "3. Cytochromes / electron transport complexes and ATP synthase enzymes."
    )
    memo = (
        "1. Term [1]: Cristae [1].\n"
        "2. Structural adaptation [2]: Folding drastically expands the inner membrane surface area [1], allowing densely packed insertion of respiratory enzymes, cytochromes, and ATP synthase machinery to maximize ATP production rate [1].\n"
        "3. Embedded complexes [2]: Cytochrome electron carriers (ETC complexes I–IV) [1] and ATP synthase stalked particles [1]."
    )
    hints = {
        "tier_1": "Folds are called cristae, and folds always increase surface area.",
        "tier_2": "More surface area means more room for electron carriers and ATP synthase.",
        "tier_3": "1. Cristae. 2. Greatly increases surface area. 3. Electron transport cytochromes and ATP synthase.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "06_mitochondrion_cristae_surface_area_adaptation",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["cristae_confused_with_grana", "surface_area_mechanism_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Cristae terminology", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Surface area expansion adaptation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Two embedded enzyme/carrier complexes named", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_07_mitochondrion_liquid_matrix_composition_and_mtdna(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_07", seed, 7)
    svg_data = build_mitochondrion_ultrastructure_svg(seed, highlight="matrix")

    prompt = (
        "The interior chamber bounded by the cristae contains a dense gel-like matrix.\n\n"
        "1. Identify the name of this internal fluid compartment.\n"
        "2. State which of the three stages of aerobic respiration occurs dissolved in this compartment.\n"
        "3. Name two distinct hereditary or protein-synthesizing structures found floating in this fluid, and state their evolutionary significance."
    )
    ans = (
        "1. Mitochondrial matrix; "
        "2. Krebs cycle (and the link reaction); "
        "3. Circular mitochondrial DNA (mtDNA) and 70S ribosomes; supports the Endosymbiotic Theory that mitochondria evolved from engulfed aerobic prokaryotes."
    )
    memo = (
        "1. Compartment name [1]: Mitochondrial matrix [1].\n"
        "2. Stage of respiration [1]: Krebs cycle / citric acid cycle [1].\n"
        "3. Structures and evolutionary link [3]: Circular mtDNA [1] and 70S ribosomes [1]; provides evidence for the Endosymbiotic Theory (mitochondria originated as free-living aerobic bacteria engulfed by ancestral eukaryotic cells) [1]."
    )
    hints = {
        "tier_1": "The fluid inside mitochondria is the matrix.",
        "tier_2": "Krebs cycle happens here. Mitochondria have their own circular DNA and ribosomes.",
        "tier_3": "1. Matrix. 2. Krebs cycle. 3. Circular mtDNA and 70S ribosomes (Endosymbiotic Theory).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "07_mitochondrion_liquid_matrix_composition_and_mtdna",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["matrix_confused_with_stroma", "endosymbiotic_evidence_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Matrix compartment naming", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Krebs cycle site identification", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "mtDNA and ribosomes with endosymbiotic significance", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_08_three_stages_overview_and_cellular_compartmentalisation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_08", seed, 8)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "Aerobic cellular respiration proceeds in three sequential biochemical stages.\n\n"
        "List the three stages in correct chronological order, and specify the exact cellular compartment in which each occurs."
    )
    ans = (
        "1. Glycolysis in the cytosol / cytoplasm; "
        "2. Krebs cycle in the mitochondrial matrix; "
        "3. Oxidative phosphorylation on the mitochondrial cristae (inner membrane)."
    )
    memo = (
        "Three sequential stages and their cellular locations [6 marks - 1 mark per stage, 1 per location]:\n"
        "1. Stage 1: Glycolysis [1] -> Cytosol / Cytoplasm [1].\n"
        "2. Stage 2: Krebs Cycle / Citric Acid Cycle [1] -> Mitochondrial Matrix [1].\n"
        "3. Stage 3: Oxidative Phosphorylation / Electron Transport Chain [1] -> Inner mitochondrial membrane / Cristae [1]."
    )
    hints = {
        "tier_1": "1. Glycolysis, 2. Krebs cycle, 3. Oxidative phosphorylation.",
        "tier_2": "Locations: Cytoplasm -> Matrix -> Cristae.",
        "tier_3": "Glycolysis (cytosol) -> Krebs cycle (matrix) -> Oxidative phosphorylation (cristae).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "08_three_stages_overview_and_cellular_compartmentalisation",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["stages_out_of_chronological_order", "cellular_sites_swapped"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Glycolysis and cytosol site", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Krebs cycle and matrix site", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Oxidative phosphorylation and cristae site", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_09_glycolysis_location_raw_materials_and_reactants(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_09", seed, 9)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "Glycolysis represents the ancient first stage of cellular energy harvest.\n\n"
        "1. Where does glycolysis occur within the living cell?\n"
        "2. Explain why glycolysis requires an initial investment of 2 ATP molecules.\n"
        "3. Does glycolysis directly require molecular oxygen (O2) to proceed? Justify your answer."
    )
    ans = (
        "1. Cytosol / cytoplasm; "
        "2. To phosphorylate and activate the stable 6-carbon glucose molecule, making it chemically reactive for splitting; "
        "3. No, glycolysis is strictly anaerobic and operates identically in the presence or absence of oxygen."
    )
    memo = (
        "1. Location [1]: Cytosol / cytoplasm [1].\n"
        "2. Initial ATP investment [2]: 2 ATP molecules donate phosphate groups to phosphorylate glucose into fructose-1,6-bisphosphate [1], providing activation energy to make the hexose sugar unstable enough to be split [1].\n"
        "3. Oxygen requirement [2]: No, glycolysis does not require oxygen [1]; its glycolytic enzymes do not utilize O₂ and operate under both aerobic and anaerobic conditions [1]."
    )
    hints = {
        "tier_1": "Glycolysis takes place in the cytoplasm, not inside mitochondria.",
        "tier_2": "It spends 2 ATP to activate glucose, and does not need oxygen.",
        "tier_3": "1. Cytoplasm. 2. Phosphorylates/activates glucose. 3. No, strictly anaerobic.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "09_glycolysis_location_raw_materials_and_reactants",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["glycolysis_site_mitochondrion_myth", "oxygen_requirement_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Cytosol location", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Activation energy phosphorylation rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Anaerobic nature justification", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_10_glycolysis_glucose_splitting_to_pyruvic_acid(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_10", seed, 10)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "During glycolysis, the activated 6-carbon sugar is enzymatically cleaved.\n\n"
        "1. Name the 3-carbon end-product molecule formed when glucose is split in glycolysis.\n"
        "2. State how many molecules of this 3-carbon compound are produced per single glucose molecule.\n"
        "3. What determines the subsequent metabolic pathway taken by this compound?"
    )
    ans = (
        "1. Pyruvic acid (pyruvate); "
        "2. Two molecules of pyruvic acid; "
        "3. The presence or absence of molecular oxygen (aerobic respiration in mitochondria vs anaerobic fermentation in cytoplasm)."
    )
    memo = (
        "1. End-product identity [1]: Pyruvic acid / pyruvate [1].\n"
        "2. Stoichiometry [1]: 2 molecules of pyruvic acid [1].\n"
        "3. Fate determinant [2]: The availability of oxygen [1]; if oxygen is present, pyruvate enters the mitochondrion for aerobic respiration; if oxygen is absent/insufficient, it remains in the cytosol for anaerobic fermentation [1]."
    )
    hints = {
        "tier_1": "6 carbons split into two 3-carbon molecules called pyruvate.",
        "tier_2": "If oxygen is available, it goes into mitochondria; if not, fermentation occurs.",
        "tier_3": "1. Pyruvic acid / pyruvate. 2. 2 molecules. 3. Presence or absence of oxygen.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "10_glycolysis_glucose_splitting_to_pyruvic_acid",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["pyruvate_carbon_number_error", "fate_determinant_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Pyruvate naming", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Two molecules produced", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oxygen availability fate explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_11_glycolysis_net_atp_yield_and_nadh_reduction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_11", seed, 11)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "Consider the net chemical accounting of energy carriers synthesized during glycolysis.\n\n"
        "1. State the gross number of ATP synthesized and the net gain of ATP per glucose molecule.\n"
        "2. Explain why the net ATP yield differs from the gross ATP produced.\n"
        "3. Name the coenzyme carrier reduced in glycolysis and state how many reduced molecules are produced."
    )
    ans = (
        "1. Gross: 4 ATP; Net: 2 ATP; "
        "2. 2 ATP molecules are invested/consumed during the initial activation phosphorylation of glucose; "
        "3. NAD+ reduced to 2 molecules of NADH."
    )
    memo = (
        "1. ATP figures [2]: Gross = 4 ATP synthesized [1]; Net gain = 2 ATP [1].\n"
        "2. Discrepancy explanation [2]: 2 ATP molecules are consumed/invested in the initial energy-investment phase to activate glucose [2] ($4 - 2 = 2$).\n"
        "3. Coenzyme reduction [2]: Coenzyme $\\text{NAD}^+$ [1] is reduced to form 2 molecules of NADH [1]."
    )
    hints = {
        "tier_1": "You make 4 ATP, but had to spend 2 ATP to start, leaving a net gain of 2.",
        "tier_2": "The hydrogen carrier in respiration is NAD+ (reduced to NADH).",
        "tier_3": "1. Gross 4, Net 2. 2. 2 ATP invested in glucose activation. 3. NAD+ makes 2 NADH.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "11_glycolysis_net_atp_yield_and_nadh_reduction",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["gross_vs_net_atp_confusion", "nad_vs_nadp_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Gross and net ATP numbers", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Energy investment phase subtraction explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "NAD+ reduced to 2 NADH", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_12_transition_link_reaction_pyruvate_to_acetyl_coa(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_12", seed, 12)
    svg_data = build_krebs_cycle_svg(seed)

    prompt = (
        "Before entering the Krebs cycle, pyruvic acid undergoes the transition link reaction.\n\n"
        "1. Where does the link reaction occur?\n"
        "2. Describe the two chemical changes that convert 3-carbon pyruvic acid into 2-carbon acetyl-CoA.\n"
        "3. What gas is released as a waste product during this transition?"
    )
    ans = (
        "1. As pyruvate is transported across the mitochondrial membranes into the matrix; "
        "2. Decarboxylation (removal of a carboxyl group as CO2) and oxidation/dehydrogenation (transfer of hydrogen to NAD+ forming NADH), after which the 2C acetyl binds to Coenzyme A; "
        "3. Carbon dioxide (CO2)."
    )
    memo = (
        "1. Location [1]: Transition across mitochondrial membranes into the matrix [1].\n"
        "2. Two chemical changes [3]: Decarboxylation: Pyruvate loses one carbon atom as carbon dioxide gas [1]; Dehydrogenation / oxidation: Hydrogen atoms are removed and transferred to $\\text{NAD}^+$ to form NADH [1]; the resulting 2-carbon acetyl group attaches to Coenzyme A to form acetyl-CoA [1].\n"
        "3. Released gas [1]: Carbon dioxide (CO₂) [1]."
    )
    hints = {
        "tier_1": "3C pyruvate loses a carbon to become 2C acetyl-CoA.",
        "tier_2": "The lost carbon leaves as CO2, and NAD+ picks up hydrogen.",
        "tier_3": "1. Entering mitochondrial matrix. 2. Decarboxylation (CO2 lost) and oxidation (NADH formed). 3. Carbon dioxide.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "12_transition_link_reaction_pyruvate_to_acetyl_coa",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["link_reaction_location_omitted", "decarboxylation_concept_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Matrix entry location", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Decarboxylation and oxidation explained", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Carbon dioxide gas released", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_13_krebs_cycle_exact_location_and_starting_reactants(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_13", seed, 13)
    svg_data = build_krebs_cycle_svg(seed)

    prompt = (
        "The Krebs cycle operates as a continuous cyclical metabolic pathway.\n\n"
        "1. State the exact location within the mitochondrion where the Krebs cycle takes place.\n"
        "2. Name the 2-carbon molecule that delivers carbon atoms into the cycle.\n"
        "3. Name the 4-carbon compound that accepts these carbons, and the 6-carbon acid produced as a result."
    )
    ans = (
        "1. Mitochondrial matrix; "
        "2. Acetyl-CoA; "
        "3. Oxaloacetate (4C) combines with acetyl-CoA to produce citric acid (6C)."
    )
    memo = (
        "1. Location [1]: Fluid matrix of the mitochondrion [1].\n"
        "2. 2-carbon entering molecule [1]: Acetyl-CoA (acetyl coenzyme A) [1].\n"
        "3. Reactant and product [2]: 4-carbon oxaloacetate (oxaloacetic acid) [1] combines with the 2-carbon acetyl to form 6-carbon citric acid (citrate) [1]."
    )
    hints = {
        "tier_1": "Krebs cycle occurs in the fluid matrix.",
        "tier_2": "2C Acetyl + 4C Oxaloacetate = 6C Citric acid.",
        "tier_3": "1. Matrix. 2. Acetyl-CoA. 3. Oxaloacetate (4C) makes Citric acid (6C).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "13_krebs_cycle_exact_location_and_starting_reactants",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["krebs_location_error", "oxaloacetate_name_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Mitochondrial matrix site", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Acetyl-CoA identification", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oxaloacetate and citric acid naming", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_14", seed, 14)
    svg_data = build_krebs_cycle_svg(seed)

    prompt = (
        "During one complete revolution of the Krebs cycle, the 6-carbon citric acid is systematically dismantled.\n\n"
        "1. Define the term decarboxylation.\n"
        "2. State how many molecules of CO2 are released per single turn of the Krebs cycle, and per original glucose molecule.\n"
        "3. Explain why the cycle must turn twice for every glucose molecule entering cellular respiration."
    )
    ans = (
        "1. The chemical removal of a carboxyl group from an organic compound, releasing carbon dioxide gas; "
        "2. Per turn: 2 CO2; Per glucose: 4 CO2 (or 6 CO2 including link reaction); "
        "3. Glycolysis splits each 6C glucose into two 3C pyruvate molecules, yielding two acetyl-CoA molecules that enter the Krebs cycle separately."
    )
    memo = (
        "1. Decarboxylation definition [1]: An enzymatic reaction in which carbon and oxygen atoms are removed from an organic acid and released as carbon dioxide (CO₂) gas [1].\n"
        "2. Number of CO2 molecules [2]: 2 molecules of CO₂ released per turn of the cycle [1]; 4 molecules of CO₂ per glucose from the cycle proper (plus 2 from link reaction = 6 total) [1].\n"
        "3. Why cycle turns twice [2]: One glucose molecule produces two pyruvate molecules in glycolysis [1]; each pyruvate produces one acetyl-CoA, driving two complete turns of the cycle per glucose [1]."
    )
    hints = {
        "tier_1": "Decarboxylation releases CO2.",
        "tier_2": "Each turn loses 2 carbons as 2 CO2. Two turns occur because glucose made 2 pyruvates.",
        "tier_3": "1. Removal of carbon as CO2. 2. 2 CO2 per turn (4 per glucose in cycle). 3. Glucose yields 2 acetyl-CoA molecules.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "14_krebs_cycle_cyclical_decarboxylation_and_carbon_loss",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["co2_accounting_single_vs_double_turn", "decarboxylation_misconception"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Decarboxylation definition", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "CO2 released per turn and per glucose", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Dual turn rationale from two pyruvates", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_15", seed, 15)
    svg_data = build_krebs_cycle_svg(seed)

    prompt = (
        "The primary purpose of the Krebs cycle is harvesting high-energy electrons onto coenzymes.\n\n"
        "1. Name the two coenzymes that act as hydrogen and electron acceptors in the Krebs cycle.\n"
        "2. State how many molecules of each reduced coenzyme are synthesized per single turn of the cycle.\n"
        "3. Where do these reduced coenzymes travel to deliver their high-energy electrons?"
    )
    ans = (
        "1. NAD+ and FAD; "
        "2. 3 NADH and 1 FADH2 per single turn (6 NADH and 2 FADH2 per glucose); "
        "3. To the electron transport chain located on the inner mitochondrial membrane (cristae)."
    )
    memo = (
        "1. Two coenzymes [2]: $\\text{NAD}^+$ (nicotinamide adenine dinucleotide) [1] and $\\text{FAD}$ (flavin adenine dinucleotide) [1].\n"
        "2. Yield per single turn [2]: 3 molecules of NADH [1] and 1 molecule of $\\text{FADH}_2$ [1].\n"
        "3. Destination [1]: To the electron transport chain (cytochromes) on the inner mitochondrial membrane / cristae [1]."
    )
    hints = {
        "tier_1": "The carriers are NAD+ and FAD.",
        "tier_2": "Per turn: 3 NADH and 1 FADH2. They deliver electrons to the cristae.",
        "tier_3": "1. NAD+ and FAD. 2. 3 NADH and 1 FADH2. 3. Electron transport chain on cristae.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "15_krebs_cycle_reduction_of_coenzymes_nadh_and_fadh2",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["fad_carrier_omitted", "stoichiometric_carrier_count_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "NAD+ and FAD identified", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "3 NADH and 1 FADH2 counts stated", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Cristae electron transport chain destination", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_16_krebs_cycle_substrate_level_atp_synthesis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_16", seed, 16)
    svg_data = build_krebs_cycle_svg(seed)

    prompt = (
        "In addition to reducing coenzymes, the Krebs cycle directly synthesizes high-energy phosphate bonds.\n\n"
        "1. Define substrate-level phosphorylation.\n"
        "2. How many ATP molecules are synthesized directly by substrate-level phosphorylation per glucose molecule in the Krebs cycle?\n"
        "3. Contrast substrate-level phosphorylation with oxidative phosphorylation."
    )
    ans = (
        "1. Direct enzymatic transfer of a phosphate group from a phosphorylated substrate molecule to ADP to form ATP; "
        "2. 2 ATP (1 ATP per turn of the cycle); "
        "3. Substrate-level phosphorylation is a direct single enzyme transfer without an electron transport chain or proton gradient, whereas oxidative phosphorylation uses chemiosmosis driven by an electrochemical proton gradient."
    )
    memo = (
        "1. Substrate-level phosphorylation definition [2]: Synthesis of ATP by direct enzymatic transfer of a high-energy phosphate group [1] from an intermediate metabolic substrate directly to ADP [1].\n"
        "2. ATP yield per glucose [1]: 2 ATP molecules (1 ATP per cycle turn $\\times$ 2 turns) [1].\n"
        "3. Contrast with oxidative phosphorylation [2]: Substrate-level is direct single-step chemical catalysis without membrane gradients [1]; oxidative phosphorylation requires an electron transport chain, proton pumping across cristae, and ATP synthase rotary turbines [1]."
    )
    hints = {
        "tier_1": "Substrate-level phosphorylation is direct phosphate transfer.",
        "tier_2": "Krebs cycle yields 1 ATP per turn = 2 ATP per glucose.",
        "tier_3": "1. Direct transfer of phosphate to ADP. 2. 2 ATP per glucose. 3. Direct chemical transfer vs proton-driven chemiosmosis.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "16_krebs_cycle_substrate_level_atp_synthesis",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["substrate_vs_oxidative_phosphorylation_confusion", "atp_accounting_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Substrate-level phosphorylation definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "2 ATP yield stated", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Contrast with oxidative chemiosmosis", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_17_oxidative_phosphorylation_exact_location_and_machinery(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_17", seed, 17)
    svg_data = build_oxidative_phosphorylation_etc_svg(seed)

    prompt = (
        "The grand finale of aerobic respiration produces the vast majority of cellular ATP.\n\n"
        "1. State the exact location in the mitochondrion where oxidative phosphorylation takes place.\n"
        "2. Identify the two main structural/biochemical systems embedded in this membrane.\n"
        "3. What general term describes the specialized iron-containing protein carriers that transport electrons?"
    )
    ans = (
        "1. Inner mitochondrial membrane / cristae; "
        "2. The electron transport chain (complexes I-IV) and ATP synthase enzymes; "
        "3. Cytochromes."
    )
    memo = (
        "1. Exact location [1]: Inner mitochondrial membrane / cristae [1].\n"
        "2. Two biochemical systems [2]: Electron transport chain (cytochrome complexes I–IV) [1] and ATP synthase complexes (stalked particles) [1].\n"
        "3. Iron-containing carriers [1]: Cytochromes [1]."
    )
    hints = {
        "tier_1": "This happens in the folds of the inner membrane (cristae).",
        "tier_2": "The systems are the electron transport chain and ATP synthase.",
        "tier_3": "1. Inner membrane / cristae. 2. Electron transport chain and ATP synthase. 3. Cytochromes.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "17_oxidative_phosphorylation_exact_location_and_machinery",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["cristae_site_omitted", "cytochrome_terminology_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Cristae inner membrane site", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "ETC and ATP synthase systems identified", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Cytochromes terminology", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_18_electron_transport_chain_redox_flow_and_cytochromes(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_18", seed, 18)
    svg_data = build_oxidative_phosphorylation_etc_svg(seed)

    prompt = (
        "High-energy electrons donated by NADH and FADH2 cascade down a series of electron carriers.\n\n"
        "1. What happens to the energy level of electrons as they are passed along the cytochrome chain?\n"
        "2. What is this released energy directly used to accomplish?\n"
        "3. What happen to the coenzymes NADH and FADH2 after releasing their electrons and hydrogen?"
    )
    ans = (
        "1. Energy level progressively decreases (step-down redox cascade); "
        "2. Powers the active pumping of hydrogen ions (protons) from the matrix across into the intermembrane space; "
        "3. Oxidized back into NAD+ and FAD, which return to glycolysis, the link reaction, and the Krebs cycle to be reused."
    )
    memo = (
        "1. Electron energy trend [1]: Free energy decreases in controlled sequential increments through a series of redox reactions [1].\n"
        "2. Energy utilization [2]: Released energy powers proton pumps (Complexes I, III, IV) [1] to actively transport H⁺ protons from the matrix into the intermembrane space against their concentration gradient [1].\n"
        "3. Fate of coenzymes [2]: Oxidized back into $\\text{NAD}^+$ and $\\text{FAD}$ [1]; recycled back to glycolysis and the Krebs cycle to accept more hydrogens [1]."
    )
    hints = {
        "tier_1": "Electrons lose energy as they move down the chain.",
        "tier_2": "The energy pumps protons into the space between membranes. Empty carriers return to Krebs/glycolysis.",
        "tier_3": "1. Decreases. 2. Pumps H+ into intermembrane space. 3. Oxidized back to NAD+ and FAD for recycling.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "18_electron_transport_chain_redox_flow_and_cytochromes",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["electron_energy_constant_myth", "proton_pumping_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Energy decrease trend", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Proton pumping mechanism explained", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Oxidation and recycling of NAD+ and FAD", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_19_chemiosmotic_proton_gradient_pumping_across_inner_membrane(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_19", seed, 19)
    svg_data = build_oxidative_phosphorylation_etc_svg(seed)

    prompt = (
        "The establishment of an electrochemical proton gradient is termed chemiosmosis.\n\n"
        "1. Define the term chemiosmosis.\n"
        "2. Compare the proton (H+) concentration in the intermembrane space versus the mitochondrial matrix.\n"
        "3. Explain why protons cannot simply diffuse freely back across the lipid bilayer into the matrix."
    )
    ans = (
        "1. The generation of ATP using the energy of an electrochemical proton gradient across a semi-permeable membrane; "
        "2. High proton concentration (low pH) in the intermembrane space; low proton concentration (higher pH) in the matrix; "
        "3. Protons are positively charged hydrophilic ions and cannot pass through the hydrophobic core of the phospholipid bilayer."
    )
    memo = (
        "1. Chemiosmosis definition [2]: The coupling of electron transport energy to ATP synthesis [1] via the generation and dissipation of a transmembrane electrochemical proton gradient [1].\n"
        "2. Proton concentration gradient [2]: Intermembrane space has a high concentration of $\\text{H}^+$ ions (acidic / low pH) [1]; matrix has a low concentration of $\\text{H}^+$ ions [1].\n"
        "3. Bilayer impermeability [2]: The inner membrane is composed of a hydrophobic phospholipid bilayer [1]; charged hydrogen ions ($\text{H}^+$) are repelled and cannot diffuse across except through channel proteins [1]."
    )
    hints = {
        "tier_1": "Chemiosmosis uses a proton gradient across the membrane.",
        "tier_2": "Protons are packed tight in the intermembrane space. Charged ions can't pass fatty lipid membranes.",
        "tier_3": "1. ATP synthesis driven by proton gradient. 2. High in intermembrane space, low in matrix. 3. Charged ions blocked by hydrophobic lipid core.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "19_chemiosmotic_proton_gradient_pumping_across_inner_membrane",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["chemiosmosis_definition_missing", "hydrophobic_core_barrier_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Chemiosmosis definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Gradient comparison (high vs low)", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Hydrophobic lipid bilayer barrier explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_20_atp_synthase_stalked_particles_and_rotary_phosphorylation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_20", seed, 20)
    svg_data = build_oxidative_phosphorylation_etc_svg(seed)

    prompt = (
        "Protons return to the mitochondrial matrix exclusively through ATP synthase complexes.\n\n"
        "1. What is the proton motive force?\n"
        "2. Explain how the movement of protons through ATP synthase drives the synthesis of ATP.\n"
        "3. Approximately how many ATP molecules are synthesized by oxidative phosphorylation per glucose molecule?"
    )
    ans = (
        "1. The potential energy stored in the electrochemical proton gradient across the inner membrane; "
        "2. Protons flow down their concentration gradient through ATP synthase, causing its rotor turbine to spin and mechanically catalysing the bonding of ADP and Pi into ATP; "
        "3. Approximately 32 to 34 ATP molecules."
    )
    memo = (
        "1. Proton motive force [1]: The electrochemical potential energy created by the combined concentration and electrical gradient of protons across the cristae membrane [1].\n"
        "2. Rotary catalysis mechanism [2]: Protons diffuse passively down their gradient through the channel of ATP synthase into the matrix [1]; this proton flow causes the rotor subunit to rotate, inducing conformational changes that bind ADP and $\\text{P}_i$ to synthesize ATP [1].\n"
        "3. ATP output [1]: Approximately 32 to 34 ATP molecules [1]."
    )
    hints = {
        "tier_1": "Protons flow through ATP synthase like water through a dam turbine.",
        "tier_2": "The spinning of the enzyme joins ADP and Pi into ATP. Makes ~32-34 ATP.",
        "tier_3": "1. Stored energy of proton gradient. 2. Protons spin the rotor to join ADP + Pi. 3. ~32-34 ATP.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "20_atp_synthase_stalked_particles_and_rotary_phosphorylation",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["atp_synthase_mechanism_misunderstood", "atp_accounting_discrepancy"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Proton motive force definition", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Turbine rotation mechanism for phosphorylation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "32-34 ATP yield stated", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_21_oxygen_as_terminal_electron_acceptor_and_water_synthesis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_21", seed, 21)
    svg_data = build_oxidative_phosphorylation_etc_svg(seed)

    prompt = (
        "Molecular oxygen (O2) inhaled into the body plays an exact terminal role in aerobic respiration.\n\n"
        "1. What is the specific biochemical role of oxygen in the electron transport chain?\n"
        "2. Write the chemical equation showing how oxygen combines with electrons and protons.\n"
        "3. Explain what happens to the electron transport chain and ATP synthesis if oxygen is completely absent."
    )
    ans = (
        "1. Functions as the final (terminal) electron and proton acceptor at the end of the electron transport chain; "
        "2. 4e- + 4H+ + O2 -> 2H2O (or 1/2 O2 + 2H+ + 2e- -> H2O); "
        "3. Cytochromes remain reduced, electrons back up, proton pumping halts, the gradient collapses, and oxidative phosphorylation stops entirely."
    )
    memo = (
        "1. Specific biochemical role [2]: Functions as the terminal (final) electron and proton acceptor [1]; clears spent electrons from Complex IV so the electron flow does not jam [1].\n"
        "2. Reduction equation [2]:\n"
        "   $$\\frac{1}{2}\\text{O}_2 + 2\\text{H}^+ + 2e^- \\rightarrow \\text{H}_2\\text{O}$$\n"
        "   (or $4e^- + 4\\text{H}^+ + \\text{O}_2 \\rightarrow 2\\text{H}_2\\text{O}$) [2].\n"
        "3. Consequence of oxygen absence [2]: Electrons back up along cytochromes like a traffic jam [1]; proton pumping stops, proton gradient dissipates, and ATP synthesis via oxidative phosphorylation ceases completely [1]."
    )
    hints = {
        "tier_1": "Oxygen is the final electron acceptor; it catches electrons and H+ to make water.",
        "tier_2": "Without oxygen, electrons jam the chain and all mitochondrial ATP production halts.",
        "tier_3": "1. Terminal electron acceptor. 2. 1/2 O2 + 2H+ + 2e- -> H2O. 3. Electrons jam, proton pumping stops, ATP synthesis halts.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "21_oxygen_as_terminal_electron_acceptor_and_water_synthesis",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["oxygen_role_vague", "electron_traffic_jam_concept_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Terminal electron acceptor function", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Water formation chemical equation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Absence consequences and pathway shutdown", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_22_quantitative_aerobic_atp_accounting_and_energy_balance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_22", seed, 22)
    svg_data = build_aerobic_pathway_overview_svg(seed)

    prompt = (
        "Construct the complete balance sheet of ATP production for one molecule of glucose undergoing aerobic cellular respiration.\n\n"
        "State the exact ATP yield contributed by:\n"
        "1. Glycolysis (net).\n"
        "2. Krebs cycle (substrate-level).\n"
        "3. Oxidative phosphorylation.\n"
        "4. Total overall aerobic ATP yield."
    )
    ans = "1. Glycolysis: 2 ATP; 2. Krebs cycle: 2 ATP; 3. Oxidative phosphorylation: 32 to 34 ATP; 4. Total: 36 to 38 ATP."
    memo = (
        "ATP Balance Sheet per glucose molecule [4 marks - 1 per stage + total]:\n"
        "1. Glycolysis (cytosol net gain): 2 ATP [1].\n"
        "2. Krebs Cycle (mitochondrial matrix substrate-level): 2 ATP [1].\n"
        "3. Oxidative Phosphorylation (cristae chemiosmosis): 32 to 34 ATP [1].\n"
        "4. Total overall theoretical yield: 36 to 38 ATP per glucose molecule [1]."
    )
    hints = {
        "tier_1": "2 from glycolysis + 2 from Krebs + 32-34 from oxidative phosphorylation = 36-38 total.",
        "tier_2": "The cristae produce by far the most ATP.",
        "tier_3": "1. 2 ATP. 2. 2 ATP. 3. 32-34 ATP. 4. 36-38 ATP total.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 4,
        "subskill": "22_quantitative_aerobic_atp_accounting_and_energy_balance",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["atp_accounting_summation_error", "stage_yield_misattributed"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Glycolysis 2 ATP", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Krebs cycle 2 ATP", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oxidative phosphorylation 32-34 ATP", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "Total 36-38 ATP", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_23_anaerobic_respiration_definition_and_oxygen_absence(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_23", seed, 23)
    svg_data = build_fermentation_comparison_svg(seed)

    prompt = (
        "When environmental or physiological conditions starve cells of oxygen, anaerobic pathways engage.\n\n"
        "1. Define the biological term anaerobic respiration.\n"
        "2. Which single stage of respiration is shared between aerobic and anaerobic pathways?\n"
        "3. Compare the net ATP yield of anaerobic respiration to aerobic respiration per glucose molecule."
    )
    ans = (
        "1. The chemical breakdown of glucose to release energy in the complete absence of oxygen; "
        "2. Glycolysis; "
        "3. Anaerobic produces only 2 ATP per glucose, whereas aerobic respiration produces 36 to 38 ATP."
    )
    memo = (
        "1. Definition [2]: Cellular respiration taking place in the absence of molecular oxygen [1], resulting in the incomplete breakdown of glucose to release a small amount of ATP [1].\n"
        "2. Shared stage [1]: Glycolysis [1].\n"
        "3. ATP yield comparison [2]: Anaerobic yields only 2 ATP per glucose [1], whereas aerobic yields 36 to 38 ATP per glucose (approx. 18 to 19 times more energy) [1]."
    )
    hints = {
        "tier_1": "Anaerobic means without oxygen.",
        "tier_2": "Glycolysis is the only stage that happens without oxygen. It yields only 2 ATP.",
        "tier_3": "1. Respiration without oxygen. 2. Glycolysis. 3. 2 ATP (anaerobic) vs 36-38 ATP (aerobic).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "23_anaerobic_respiration_definition_and_oxygen_absence",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 5,
        "hints": hints,
        "misconception_tags": ["anaerobic_atp_overestimation", "shared_stage_unrecognized"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Anaerobic respiration definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Glycolysis as shared pathway", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "2 ATP vs 36-38 ATP comparison", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_24_lactic_acid_fermentation_in_human_skeletal_muscle(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_24", seed, 24)
    svg_data = build_fermentation_comparison_svg(seed)

    prompt = (
        "During a 400-meter sprint, human skeletal muscle cells rapidly exhaust their available oxygen supply.\n\n"
        "1. Name the type of fermentation that occurs in mammalian muscle tissue.\n"
        "2. Write down the word equation for this process in human muscle.\n"
        "3. State the organic acid that accumulates in muscle tissue as a result."
    )
    ans = (
        "1. Lactic acid fermentation; "
        "2. Glucose -> Lactic acid + 2 ATP (Energy); "
        "3. Lactic acid (lactate)."
    )
    memo = (
        "1. Fermentation type [1]: Lactic acid fermentation [1].\n"
        "2. Word equation [2]: Glucose [1] -> Lactic acid + Energy (2 ATP) [1].\n"
        "3. Accumulating product [1]: Lactic acid / lactate [1]."
    )
    hints = {
        "tier_1": "In sprint athletes, muscle cells make lactic acid.",
        "tier_2": "Equation: Glucose -> Lactic acid + 2 ATP.",
        "tier_3": "1. Lactic acid fermentation. 2. Glucose -> Lactic acid + ATP. 3. Lactic acid.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 4,
        "subskill": "24_lactic_acid_fermentation_in_human_skeletal_muscle",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 4,
        "hints": hints,
        "misconception_tags": ["muscle_alcohol_fermentation_myth", "co2_produced_in_lactic_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Lactic acid fermentation identified", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Word equation stated correctly", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Lactic acid named", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }


def build_25_lactic_acid_fermentation_regeneration_of_nad_plus(seed: int, mode: str = "compound") -> Dict[str, Any]:
    qid = _make_id("ls11_resp_25", seed, 25)
    svg_data = build_fermentation_comparison_svg(seed)

    prompt = (
        "Lactic acid synthesis produces no additional ATP beyond what was made in glycolysis.\n\n"
        "1. Explain the vital biochemical purpose of converting pyruvic acid into lactic acid in oxygen-starved cells.\n"
        "2. What happens to glycolysis if all intracellular NAD+ becomes tied up as NADH?\n"
        "3. Name the enzyme that catalyses the conversion of pyruvate to lactic acid."
    )
    ans = (
        "1. It oxidizes NADH back into NAD+, regenerating free NAD+ so glycolysis can continue producing 2 ATP; "
        "2. Glycolysis halts completely because it lacks an electron acceptor (NAD+), cutting off all cellular ATP production and causing cell death; "
        "3. Lactate dehydrogenase (LDH)."
    )
    memo = (
        "1. Biochemical purpose [3]: Pyruvate acts as an electron sink [1]; transferring electrons from NADH to pyruvate oxidizes NADH back into $\\text{NAD}^+$ [1]; free $\\text{NAD}^+$ is recycled back to glycolysis to maintain continuous substrate-level ATP generation [1].\n"
        "2. Consequence of NAD+ depletion [2]: Glycolysis stalls and halts [1]; without $\\text{NAD}^+$ to accept electrons, the cell cannot even produce the emergency 2 ATP, leading to rapid energy collapse and necrosis [1].\n"
        "3. Enzyme [1]: Lactate dehydrogenase (LDH) [1]."
    )
    hints = {
        "tier_1": "Making lactic acid frees up NAD+ so glycolysis can keep running.",
        "tier_2": "Without NAD+, glycolysis stops completely.",
        "tier_3": "1. Regenerates NAD+ from NADH. 2. Glycolysis halts without free NAD+. 3. Lactate dehydrogenase.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "25_lactic_acid_fermentation_regeneration_of_nad_plus",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 6,
        "hints": hints,
        "misconception_tags": ["fermentation_atp_production_misconception", "nad_recycling_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "NAD+ regeneration purpose explained", "marks": 3, "editable": True},
                {"id": "mp2", "desc": "Glycolysis stalling consequence", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Lactate dehydrogenase named", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

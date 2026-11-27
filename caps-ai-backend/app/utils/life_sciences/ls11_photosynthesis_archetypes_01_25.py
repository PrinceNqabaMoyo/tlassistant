"""Grade 11 Life Sciences: Photosynthesis Archetypes 01 to 25.

Covers:
- 01: Word equation and energy conversion (radiant to chemical potential)
- 02: Balanced chemical equation and stoichiometry
- 03: Anabolic nature and endergonic glucose synthesis
- 04: Chloroplast double membrane and compartmentalisation
- 05: Chloroplast thylakoids, grana ultrastructure and surface area
- 06: Chloroplast liquid stroma matrix and soluble enzymes
- 07: Chloroplast pigments and chlorophyll absorption spectrum
- 08: Chloroplast starch granules and osmotic balance
- 09: Light-dependent phase exact cellular site and requirements
- 10: Photolysis of water and oxygen by-product release
- 11: Photophosphorylation and ATP synthesis
- 12: NADPH formation and coenzyme reduction
- 13: Light-independent phase (Calvin cycle) site and requirements
- 14: Carbon dioxide fixation catalyzed by RuBisCO
- 15: Reduction of fixed carbon intermediates into glucose
- 16: Regeneration of RuBP and ADP / NADP recycling
- 17: Comparative matrix: light-dependent vs light-independent phases
- 18: Fate of synthesized glucose in plant metabolism
- 19: Ecological role of primary production in food chains
- 20: Global carbon cycle and atmospheric gas regulation
- 21: Limiting factor principle and Blackman's law
- 22: Light intensity limiting curve and saturation plateau
- 23: Light compensation point and net gaseous exchange
- 24: Carbon dioxide concentration limiting curve
- 25: Temperature bell curve and enzyme denaturation kinetics

Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_photosynthesis_common import (
    _fmt_sa,
    _make_id,
    build_chloroplast_ultrastructure_svg,
    build_photosynthesis_equation_svg,
    build_light_dependent_phase_svg,
    build_calvin_cycle_svg,
    build_limiting_factor_curve_svg,
)

# =============================================================================
# ARCHETYPES 01 - 25
# =============================================================================

def build_01_photosynthesis_word_equation_and_energy_conversion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_01", seed, 1)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Green plants function as autotrophic primary producers by trapping solar energy.\n\n"
        "1. State the form of energy absorbed by plants and the form into which it is converted.\n"
        "2. Write down the complete word equation representing photosynthesis.\n"
        "3. Identify the biological catalyst and the green intracellular pigment required for this transformation."
    )
    ans = (
        "1. Radiant energy (sunlight) converted into chemical potential energy; "
        "2. Carbon dioxide + Water -> Glucose + Oxygen (in presence of light and chlorophyll); "
        "3. Catalyst: Enzymes; Green pigment: Chlorophyll."
    )
    memo = (
        "1. Energy conversion [2]: Radiant energy / light energy [1] is converted into chemical potential energy stored in organic bonds [1].\n"
        "2. Word equation [3]: Carbon dioxide + Water [1] -> Glucose + Oxygen [1] (over arrow: radiant energy / chlorophyll / enzymes) [1].\n"
        "3. Catalyst and pigment [2]: Photosynthetic enzymes [1]; Chlorophyll [1]."
    )
    hints = {
        "tier_1": "Think about where sunlight goes and how glucose stores energy in chemical bonds.",
        "tier_2": "Reactants are carbon dioxide and water; products are glucose and oxygen gas.",
        "tier_3": "1. Radiant to chemical energy. 2. Carbon dioxide + water -> glucose + oxygen. 3. Enzymes and chlorophyll.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "01_photosynthesis_word_equation_and_energy_conversion",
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
        "misconception_tags": ["energy_form_confusion", "incomplete_word_equation"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Radiant to chemical potential energy conversion", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Word equation reactants and products", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Enzymes and chlorophyll identification", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_02_photosynthesis_balanced_chemical_equation_and_stoichiometry(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_02", seed, 2)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Consider the stoichiometric balance of raw materials utilized during carbohydrate synthesis.\n\n"
        "1. Write down the balanced chemical formula equation for photosynthesis.\n"
        "2. State how many molecules of carbon dioxide are required to synthesize one molecule of glucose.\n"
        "3. Name the atmospheric by-product and state its molecular formula."
    )
    ans = "1. 6CO2 + 6H2O -> C6H12O6 + 6O2; 2. 6 molecules of CO2; 3. Oxygen gas, O2."
    memo = (
        "1. Balanced chemical equation [3]:\n"
        "   6CO₂ + 6H₂O -> C₆H₁₂O₆ + 6O₂\n"
        "   (1 mark for correct molecular formulas of reactants, 1 mark for products, 1 mark for correct balancing).\n"
        "2. Number of CO2 molecules [1]: 6 molecules of carbon dioxide [1].\n"
        "3. By-product [2]: Oxygen gas [1], formula O₂ [1]."
    )
    hints = {
        "tier_1": "Glucose has six carbon atoms (C6H12O6).",
        "tier_2": "Each glucose requires 6 carbons from 6 molecules of CO2 and 12 hydrogens from 6 molecules of H2O.",
        "tier_3": "1. 6CO2 + 6H2O -> C6H12O6 + 6O2. 2. 6 molecules. 3. Oxygen (O2).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "02_photosynthesis_balanced_chemical_equation_and_stoichiometry",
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
        "misconception_tags": ["unbalanced_chemical_equation", "incorrect_glucose_formula"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Balanced chemical equation stoichiometry", "marks": 3, "editable": True},
                {"id": "mp2", "desc": "Molar ratio of CO2 per glucose molecule", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Oxygen gas identity and formula", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_03_anabolic_nature_and_endergonic_glucose_synthesis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_03", seed, 3)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Cellular metabolism consists of continuous anabolism and catabolism.\n\n"
        "1. Define the term anabolism.\n"
        "2. Explain why photosynthesis is classified as an anabolic and endergonic biochemical pathway.\n"
        "3. Contrast photosynthesis with cellular respiration in terms of overall energy transfer."
    )
    ans = (
        "1. Anabolism is the synthesis of complex organic molecules from simpler inorganic molecules requiring an input of energy; "
        "2. Photosynthesis synthesizes complex glucose (C6H12O6) from simple CO2 and H2O, absorbing solar radiant energy; "
        "3. Photosynthesis stores radiant energy as chemical energy, whereas cellular respiration breaks down glucose to release energy as ATP."
    )
    memo = (
        "1. Definition of anabolism [2]: Chemical reactions that synthesize larger, complex molecules from smaller simpler subunits [1], requiring an input of energy [1].\n"
        "2. Why photosynthesis is anabolic and endergonic [3]: It builds large glucose molecules from simple inorganic carbon dioxide and water [1]; it absorbs and traps external radiant energy into newly formed covalent bonds [2].\n"
        "3. Contrast with respiration [2]: Photosynthesis is energy-storing (anabolic) [1], while respiration is energy-releasing (catabolic) [1]."
    )
    hints = {
        "tier_1": "Anabolism builds up molecules, while catabolism tears them down.",
        "tier_2": "Photosynthesis requires an input of solar energy to build high-energy glucose bonds.",
        "tier_3": "1. Building up complex molecules. 2. Simple CO2 and H2O form complex glucose; energy absorbed. 3. Photosynthesis stores energy, respiration releases energy.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "03_anabolic_nature_and_endergonic_glucose_synthesis",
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
        "misconception_tags": ["confused_anabolism_with_catabolism", "endergonic_vs_exergonic_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Anabolism definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Photosynthesis anabolic justification", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Comparison with respiration energy flow", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_04_chloroplast_double_membrane_and_internal_compartmentalisation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_04", seed, 4)
    svg_data = build_chloroplast_ultrastructure_svg(seed, highlight="outer_membrane")

    prompt = (
        "Examine the ultrastructure of the photosynthetic organelle.\n\n"
        "1. Name the organelle that serves as the site for photosynthesis in plant cells.\n"
        "2. State the structural characteristic of the boundary envelope surrounding this organelle.\n"
        "3. Explain one biological advantage of cellular compartmentalisation provided by this envelope."
    )
    ans = (
        "1. Chloroplast; "
        "2. Double membrane (outer membrane and inner membrane separated by an intermembrane space); "
        "3. Concentrates enzymes, maintains specific pH gradients, and isolates photochemical reactions from other cellular processes."
    )
    memo = (
        "1. Organelle identity [1]: Chloroplast [1].\n"
        "2. Boundary envelope [2]: Double membrane composed of outer and inner phospholipid bilayers [2].\n"
        "3. Advantage of compartmentalisation [2]: Isolates photosynthetic enzymes and substrates in optimal concentrations [1], allowing proton gradient generation across membranes without interference from cytosol [1]."
    )
    hints = {
        "tier_1": "Recall the organelle in green leaves containing chlorophyll.",
        "tier_2": "Like mitochondria, chloroplasts have two distinct enclosing membranes.",
        "tier_3": "1. Chloroplast. 2. Double membrane. 3. Concentrates enzymes and maintains pH gradients.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "04_chloroplast_double_membrane_and_internal_compartmentalisation",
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
        "misconception_tags": ["single_membrane_error", "organelle_misidentification"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Chloroplast identification", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Double membrane envelope description", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Compartmentalisation physiological advantage", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_05", seed, 5)
    svg_data = build_chloroplast_ultrastructure_svg(seed)

    prompt = (
        "Internal disc-shaped membranes within the chloroplast are organized into layered stacks.\n\n"
        "1. Give the biological term for a single disc-like sac and for a stack of these discs.\n"
        "2. Name the tubular membrane structures that interconnect separate stacks.\n"
        "3. Explain how the stacked architecture of grana enhances the rate of light absorption."
    )
    ans = (
        "1. Single disc: Thylakoid; Stack: Granum (plural: grana); "
        "2. Intergranal lamellae (stroma lamellae); "
        "3. Stacking provides a very large surface area to pack millions of light-absorbing chlorophyll pigment molecules."
    )
    memo = (
        "1. Structural terms [2]: Single flattened disc = Thylakoid [1]; Stack of thylakoids = Granum (grana) [1].\n"
        "2. Connecting structures [1]: Stroma lamellae / intergranal lamellae [1].\n"
        "3. Structural adaptation [2]: Stacking increases surface area to volume ratio [1], enabling maximum embedding of photosystems, chlorophyll, and electron transport proteins [1]."
    )
    hints = {
        "tier_1": "Think of stacks of coins inside the chloroplast.",
        "tier_2": "Each coin is a thylakoid; the whole stack is a granum.",
        "tier_3": "1. Thylakoid and granum. 2. Stroma lamellae. 3. Greatly increases surface area for chlorophyll.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "05_chloroplast_thylakoid_grana_ultrastructure_and_surface_area",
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
        "misconception_tags": ["confused_thylakoid_with_granum", "surface_area_adaptation_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Thylakoid and granum naming", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Stroma lamellae naming", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Surface area structural adaptation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_06_chloroplast_liquid_stroma_matrix_and_enzymes(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_06", seed, 6)
    svg_data = build_chloroplast_ultrastructure_svg(seed, highlight="stroma")

    prompt = (
        "Surrounding the grana is a gel-like fluid matrix known as the stroma.\n\n"
        "1. Name two important biochemical substances or structures suspended within the stroma.\n"
        "2. Identify the major carbon-fixing enzyme located dissolved in the stroma.\n"
        "3. State which phase of photosynthesis occurs exclusively in the stroma."
    )
    ans = (
        "1. Ribosomes (70S), circular chloroplast DNA (cpDNA), soluble enzymes, and starch granules; "
        "2. RuBisCO (Ribulose-1,5-bisphosphate carboxylase-oxygenase); "
        "3. Light-independent phase (Calvin cycle)."
    )
    memo = (
        "1. Suspended substances [2]: Any two of: Soluble enzymes [1], 70S ribosomes [1], circular cpDNA [1], starch granules [1], lipid droplets [1].\n"
        "2. Key enzyme [1]: RuBisCO / Ribulose bisphosphate carboxylase [1].\n"
        "3. Photosynthetic phase [1]: Light-independent phase / Calvin cycle [1]."
    )
    hints = {
        "tier_1": "The stroma is the liquid cytoplasm-like space of the chloroplast.",
        "tier_2": "The enzyme fixing CO2 begins with RuB...",
        "tier_3": "1. Enzymes and ribosomes/DNA. 2. RuBisCO. 3. Light-independent phase.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "06_chloroplast_liquid_stroma_matrix_and_enzymes",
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
        "misconception_tags": ["confused_stroma_with_stoma", "enzymatic_location_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Stroma suspended components", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "RuBisCO enzyme identity", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Light-independent phase site", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_07_chloroplast_pigments_chlorophyll_absorption_spectrum(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_07", seed, 7)
    svg_data = build_chloroplast_ultrastructure_svg(seed)

    prompt = (
        "Green plants contain photosynthetic pigments embedded in thylakoid membranes.\n\n"
        "1. Name the primary green pigment and one accessory pigment present in chloroplasts.\n"
        "2. Which two wavelength regions of the visible light spectrum are absorbed most strongly by chlorophyll?\n"
        "3. Explain why leaves appear green to the human eye."
    )
    ans = (
        "1. Primary: Chlorophyll a; Accessory: Chlorophyll b or carotenoids (xanthophyll/carotene); "
        "2. Blue light (approx. 430-450 nm) and red light (approx. 650-680 nm); "
        "3. Green light wavelengths are not absorbed by chlorophyll; they are transmitted and reflected back to our eyes."
    )
    memo = (
        "1. Pigments [2]: Primary pigment = Chlorophyll a [1]; Accessory pigment = Chlorophyll b / Carotenoids / Carotene / Xanthophyll [1].\n"
        "2. Absorption peaks [2]: Blue wavelengths [1] and Red wavelengths [1].\n"
        "3. Why leaves appear green [2]: Chlorophyll reflects and transmits green light wavelengths [1], while absorbing red and blue light; the reflected green photons strike retinal photoreceptors [1]."
    )
    hints = {
        "tier_1": "Think about the rainbow (ROYGBIV) and which colours leaves absorb versus reflect.",
        "tier_2": "Chlorophyll absorbs blue and red wavelengths, but cannot absorb green.",
        "tier_3": "1. Chlorophyll a and carotenoids. 2. Blue and red. 3. Green light is reflected, not absorbed.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "07_chloroplast_pigments_chlorophyll_absorption_spectrum",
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
        "misconception_tags": ["green_light_absorbed_myth", "accessory_pigment_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Primary and accessory pigment names", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Blue and red absorption peaks", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Green reflection optical explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_08_chloroplast_starch_granule_storage_and_osmoregulation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_08", seed, 8)
    svg_data = build_chloroplast_ultrastructure_svg(seed)

    prompt = (
        "During active daylight photosynthesis, synthesized glucose is rapidly converted into starch granules.\n\n"
        "1. Identify the chemical nature of starch compared to glucose.\n"
        "2. Explain the physiological danger to the plant cell if glucose remained stored as a soluble monosaccharide.\n"
        "3. State how starch is mobilized when transported out of leaves to growing roots at night."
    )
    ans = (
        "1. Starch is an insoluble polysaccharide, while glucose is a soluble monosaccharide; "
        "2. Soluble glucose would lower cell water potential, causing excessive osmotic water influx, swelling and cellular lysis; "
        "3. Hydrolyzed back into disaccharide sucrose and translocated through the phloem."
    )
    memo = (
        "1. Chemical nature [2]: Starch is an insoluble polysaccharide macromolecule [1]; glucose is a soluble simple sugar (monosaccharide) [1].\n"
        "2. Osmotic hazard [2]: High concentration of dissolved glucose would drastically lower intracellular water potential [1], causing osmotic water uptake that could rupture chloroplasts and cells [1]. Insoluble starch exerts zero osmotic pressure.\n"
        "3. Night-time transport [2]: Starch is enzymatically converted to soluble sucrose [1], which is translocated via phloem sieve tubes to sink tissues [1]."
    )
    hints = {
        "tier_1": "Consider how dissolved sugar affects osmosis and water potential.",
        "tier_2": "Insoluble molecules do not draw in water by osmosis.",
        "tier_3": "1. Insoluble polysaccharide vs soluble sugar. 2. Osmotic swelling and burst. 3. Converted to sucrose for phloem transport.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "08_chloroplast_starch_granule_storage_and_osmoregulation",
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
        "misconception_tags": ["osmotic_pressure_misunderstood", "starch_transport_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Polysaccharide vs monosaccharide distinction", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Osmotic pressure and water potential rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Hydrolysis to sucrose for phloem transport", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_09_light_dependent_phase_exact_site_and_requirements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_09", seed, 9)
    svg_data = build_light_dependent_phase_svg(seed)

    prompt = (
        "The initial phase of photosynthesis requires direct light energy.\n\n"
        "1. State the exact location in the chloroplast where this light-dependent phase occurs.\n"
        "2. List the two primary raw material inputs required for this phase to take place.\n"
        "3. Name the two energy-rich chemical products formed that are passed to the light-independent phase."
    )
    ans = (
        "1. Thylakoid membranes / Grana; "
        "2. Radiant energy (light) and Water (H2O); "
        "3. ATP and NADPH (reduced NADP)."
    )
    memo = (
        "1. Exact location [1]: Thylakoids / Grana of chloroplasts [1].\n"
        "2. Two inputs [2]: Radiant energy / sunlight [1] and Water (H₂O) [1].\n"
        "3. Energy-rich products [2]: ATP (adenosine triphosphate) [1] and NADPH (reduced nicotinamide adenine dinucleotide phosphate) [1]."
    )
    hints = {
        "tier_1": "This phase happens where chlorophyll is embedded in disc stacks.",
        "tier_2": "Water is split here, and two carrier molecules store the trapped energy.",
        "tier_3": "1. Grana/thylakoids. 2. Light and water. 3. ATP and NADPH.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "09_light_dependent_phase_exact_site_and_requirements",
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
        "misconception_tags": ["light_phase_site_error", "nadph_atp_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Thylakoid / grana site location", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Light and water inputs", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "ATP and NADPH products", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_10_photolysis_of_water_and_oxygen_byproduct_release(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_10", seed, 10)
    svg_data = build_light_dependent_phase_svg(seed)

    prompt = (
        "During the light-dependent phase, absorbed solar energy is used to split water molecules.\n\n"
        "1. Provide the biological term for the splitting of water by light energy.\n"
        "2. State the three products generated when water molecules undergo this splitting.\n"
        "3. Explain what happens to the oxygen molecules produced during this reaction."
    )
    ans = (
        "1. Photolysis; "
        "2. Hydrogen ions (protons, H+), electrons (e-), and oxygen gas (O2); "
        "3. Some oxygen is used internally for cellular respiration; excess oxygen diffuses out through stomata into the atmosphere."
    )
    memo = (
        "1. Term [1]: Photolysis [1].\n"
        "2. Three products [3]: Hydrogen ions / protons (H⁺) [1], high-energy electrons (e⁻) [1], and oxygen gas (O₂) [1].\n"
        "3. Fate of oxygen [2]: A portion is consumed by mitochondria during plant cellular respiration [1]; the remaining excess diffuses through intercellular air spaces and stomata into the atmosphere [1]."
    )
    hints = {
        "tier_1": "'Photo' means light and 'lysis' means splitting.",
        "tier_2": "Water (H2O) breaks down into H+, electrons, and oxygen.",
        "tier_3": "1. Photolysis. 2. H+ ions, electrons, and O2 gas. 3. Used in respiration or diffuses through stomata.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "10_photolysis_of_water_and_oxygen_byproduct_release",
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
        "misconception_tags": ["photolysis_definition_error", "oxygen_fate_misconception"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Photolysis term", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Three products of photolysis", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Dual fate of released oxygen", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_11_photophosphorylation_and_atp_synthesis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_11", seed, 11)
    svg_data = build_light_dependent_phase_svg(seed)

    prompt = (
        "Energy harnessed by excited chlorophyll electrons drives ATP synthesis in thylakoids.\n\n"
        "1. What term describes the addition of a phosphate group to ADP using light energy?\n"
        "2. State the word equation for this ATP generation process.\n"
        "3. Describe the role of ATP when it reaches the stroma."
    )
    ans = (
        "1. Photophosphorylation; "
        "2. ADP + Inorganic phosphate (Pi) + Energy -> ATP; "
        "3. Provides chemical energy to drive the reduction of carbon dioxide into glucose during the Calvin cycle."
    )
    memo = (
        "1. Term [1]: Photophosphorylation [1].\n"
        "2. Equation [2]: Adenosine diphosphate (ADP) + Inorganic phosphate (Pi) -> Adenosine triphosphate (ATP) [2].\n"
        "3. Role in stroma [2]: Hydrolyzed to release chemical energy [1] needed to power enzymatic reduction steps in the light-independent Calvin cycle [1]."
    )
    hints = {
        "tier_1": "Phosphorylation means adding phosphate; 'photo' means driven by light.",
        "tier_2": "ADP + Pi becomes ATP.",
        "tier_3": "1. Photophosphorylation. 2. ADP + Pi -> ATP. 3. Powers glucose synthesis in Calvin cycle.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "11_photophosphorylation_and_atp_synthesis",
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
        "misconception_tags": ["photophosphorylation_confused_with_oxidative", "atp_role_in_calvin_cycle"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Photophosphorylation terminology", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "ADP to ATP conversion equation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Energy coupling in stroma", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_12_nadph_formation_and_coenzyme_reduction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_12", seed, 12)
    svg_data = build_light_dependent_phase_svg(seed)

    prompt = (
        "Hydrogen ions and high-energy electrons from photolysis do not float freely in the cytoplasm.\n\n"
        "1. Name the coenzyme carrier that accepts hydrogen ions during the light-dependent phase.\n"
        "2. State the reduced form of this coenzyme.\n"
        "3. Explain why the transfer of hydrogen by this coenzyme is essential for carbohydrate production."
    )
    ans = (
        "1. NADP+ (Nicotinamide adenine dinucleotide phosphate); "
        "2. NADPH; "
        "3. Carries reducing hydrogen to the stroma to convert fixed carbon dioxide into glucose; without hydrogen, carbon cannot form sugars."
    )
    memo = (
        "1. Coenzyme carrier [1]: NADP⁺ [1].\n"
        "2. Reduced form [1]: NADPH (reduced NADP) [1].\n"
        "3. Essential purpose [3]: Acts as a mobile hydrogen and electron carrier [1]; delivers reducing power to the stroma [1] where hydrogen reduces 3-PGA/carbon intermediates to synthesize high-energy glucose (C₆H₁₂O₆) [1]."
    )
    hints = {
        "tier_1": "Recall the hydrogen carrier with the 'P' for plant/photosynthesis.",
        "tier_2": "NADP+ picks up H+ and electrons to become NADPH.",
        "tier_3": "1. NADP+. 2. NADPH. 3. Delivers hydrogen needed to build glucose.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "12_nadph_formation_and_coenzyme_reduction",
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
        "misconception_tags": ["confused_nadp_with_nad", "hydrogen_carrier_function_misunderstood"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "NADP+ identification", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "NADPH reduced formula", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Reducing power role in glucose synthesis", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_13_light_independent_phase_exact_site_and_requirements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_13", seed, 13)
    svg_data = build_calvin_cycle_svg(seed)

    prompt = (
        "The second phase of photosynthesis does not directly consume photons.\n\n"
        "1. Name the internal region of the chloroplast where this phase takes place.\n"
        "2. List the three essential chemical requirements for this phase to operate.\n"
        "3. Explain why this phase ceases shortly after a plant is placed into complete darkness, even if CO2 is plentiful."
    )
    ans = (
        "1. Stroma; "
        "2. Carbon dioxide (CO2), ATP, and NADPH; "
        "3. It relies on a continuous supply of ATP and NADPH generated by the light phase; in the dark, ATP and NADPH pools are quickly depleted."
    )
    memo = (
        "1. Location [1]: Stroma of the chloroplast [1].\n"
        "2. Three requirements [3]: Carbon dioxide (CO₂) [1], ATP [1], and NADPH [1].\n"
        "3. Stoppage in dark [2]: Although light is not directly used by enzymes, the phase is dependent on ATP and NADPH from the light-dependent phase [1]; without light, synthesis of ATP and NADPH stops and existing stores run out within minutes [1]."
    )
    hints = {
        "tier_1": "This takes place in the fluid matrix of the chloroplast.",
        "tier_2": "The Calvin cycle requires CO2, ATP, and NADPH.",
        "tier_3": "1. Stroma. 2. CO2, ATP, and NADPH. 3. Runs out of ATP and NADPH made in the light.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "13_light_independent_phase_exact_site_and_requirements",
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
        "misconception_tags": ["dark_phase_occurs_only_at_night_myth", "independent_phase_inputs_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Stroma location", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Three chemical inputs identified", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Explanation of dependency on light products", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_14_calvin_cycle_carbon_dioxide_fixation_by_rubisco(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_14", seed, 14)
    svg_data = build_calvin_cycle_svg(seed)

    prompt = (
        "Atmospheric carbon dioxide enters leaf tissue through open stomata to be assimilated.\n\n"
        "1. Define the term carbon dioxide fixation.\n"
        "2. Name the 5-carbon compound that initially binds with CO2 in the stroma.\n"
        "3. Name the enzyme that catalyzes this fixation reaction."
    )
    ans = (
        "1. Conversion of inorganic carbon dioxide into an organic molecule; "
        "2. Ribulose bisphosphate (RuBP); "
        "3. RuBisCO (Ribulose-1,5-bisphosphate carboxylase-oxygenase)."
    )
    memo = (
        "1. Definition [2]: The chemical incorporation of inorganic carbon dioxide gas [1] into an organic compound [1].\n"
        "2. Carbon acceptor [1]: Ribulose bisphosphate (RuBP) [1].\n"
        "3. Catalytic enzyme [1]: RuBisCO / ribulose bisphosphate carboxylase [1]."
    )
    hints = {
        "tier_1": "Fixation means turning inorganic gas into organic molecules.",
        "tier_2": "The 5-carbon acceptor is RuBP, catalyzed by RuBisCO.",
        "tier_3": "1. Turning inorganic CO2 into organic compounds. 2. RuBP. 3. RuBisCO.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "14_calvin_cycle_carbon_dioxide_fixation_by_rubisco",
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
        "misconception_tags": ["rubisco_enzyme_error", "carbon_fixation_definition_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Carbon fixation definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "RuBP identification", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "RuBisCO identification", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_15_reduction_of_fixed_carbon_to_glucose(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_15", seed, 15)
    svg_data = build_calvin_cycle_svg(seed)

    prompt = (
        "Once carbon is fixed, it undergoes chemical reduction to form monosaccharide carbohydrates.\n\n"
        "1. Identify which molecule supplies the electrons and hydrogen atoms needed for reduction.\n"
        "2. Identify which molecule supplies the chemical energy needed to drive the reaction.\n"
        "3. Name the primary 6-carbon monosaccharide manufactured as a result."
    )
    ans = "1. NADPH; 2. ATP; 3. Glucose (C6H12O6)."
    memo = (
        "1. Hydrogen/electron donor [1]: NADPH [1].\n"
        "2. Energy currency [1]: ATP (adenosine triphosphate) [1].\n"
        "3. Primary monosaccharide product [2]: Glucose [1], molecular formula C₆H₁₂O₆ [1]."
    )
    hints = {
        "tier_1": "NADPH carries hydrogen; ATP carries energy.",
        "tier_2": "The final product of photosynthesis is the 6-carbon sugar glucose.",
        "tier_3": "1. NADPH. 2. ATP. 3. Glucose.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 4,
        "subskill": "15_reduction_of_fixed_carbon_to_glucose",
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
        "misconception_tags": ["carrier_role_confusion", "glucose_synthesis_misconception"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "NADPH donor role", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "ATP energy role", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Glucose naming and formula", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_16_regeneration_of_adp_and_nadp_recycling(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_16", seed, 16)
    svg_data = build_calvin_cycle_svg(seed)

    prompt = (
        "Cellular economy depends upon recycling chemical carrier molecules between compartments.\n\n"
        "1. What do ATP and NADPH become after releasing their energy and hydrogen in the stroma?\n"
        "2. To which chloroplast compartment do these spent carriers return?\n"
        "3. Explain why photosynthesis would halt if these carriers were unable to return."
    )
    ans = (
        "1. ADP + Inorganic phosphate (Pi), and NADP+; "
        "2. Thylakoid membranes / Grana; "
        "3. The light-dependent phase requires available NADP+ to accept photolysis electrons and ADP to receive energy; without them, electron transport halts."
    )
    memo = (
        "1. Spent carriers [2]: ADP + Pi [1], and NADP⁺ [1].\n"
        "2. Destination [1]: Grana / thylakoid membranes [1].\n"
        "3. Why photosynthesis halts [2]: The light-dependent phase requires free NADP⁺ as final electron acceptors [1] and ADP to synthesize ATP; if depleted, electrons accumulate in photosystems, halting photolysis and ATP synthesis [1]."
    )
    hints = {
        "tier_1": "Think of rechargeable batteries returning to the charger.",
        "tier_2": "ADP and NADP+ must return to the grana to be recharged by sunlight.",
        "tier_3": "1. ADP + Pi and NADP+. 2. Grana/thylakoids. 3. Light phase needs them to accept energy and electrons.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "16_regeneration_of_adp_and_nadp_recycling",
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
        "misconception_tags": ["carrier_recycling_omitted", "feedback_inhibition_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "ADP, Pi and NADP+ identification", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Return to grana location", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Halting rationale on electron transport chain", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_17_comparative_matrix_light_dependent_vs_light_independent_phases(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_17", seed, 17)
    svg_data = build_calvin_cycle_svg(seed)

    prompt = (
        "Photosynthesis consists of two coordinated biochemical stages.\n\n"
        "Tabulate a comparison between the light-dependent phase and the light-independent phase regarding:\n"
        "1. Exact location within the chloroplast.\n"
        "2. Direct requirement for light energy.\n"
        "3. Primary raw material input from the environment.\n"
        "4. Primary product released or synthesized."
    )
    ans = (
        "Table comparison: "
        "Location: Light phase (Grana/Thylakoids) vs Light-independent phase (Stroma); "
        "Direct light requirement: Light phase (Yes) vs Light-independent phase (No); "
        "Raw material: Light phase (Water, H2O) vs Light-independent phase (Carbon dioxide, CO2); "
        "Primary product: Light phase (Oxygen, O2) vs Light-independent phase (Glucose, C6H12O6)."
    )
    memo = (
        "Comparative Table [8 marks - 1 mark per correct entry in structured table + 1 table format mark]:\n\n"
        "| Feature | Light-Dependent Phase | Light-Independent Phase |\n"
        "| :--- | :--- | :--- |\n"
        "| **Exact Location** | Thylakoids / Grana [1] | Liquid Stroma [1] |\n"
        "| **Direct Light Need** | Yes (strictly light-dependent) [1] | No (enzyme-driven) [1] |\n"
        "| **Raw Material Input**| Water (H₂O) [1] | Carbon dioxide (CO₂) [1] |\n"
        "| **Primary Product** | Oxygen gas (O₂) [1] | Glucose (C₆H₁₂O₆) [1] |\n\n"
        "*(Mark for table format: heading and enclosed rows)*"
    )
    hints = {
        "tier_1": "Draw a neat table with rows for location, light need, raw materials, and products.",
        "tier_2": "Grana vs stroma; water vs CO2; oxygen vs glucose.",
        "tier_3": "Grana vs Stroma | Yes vs No | Water vs CO2 | Oxygen vs Glucose.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 7,
        "subskill": "17_comparative_matrix_light_dependent_vs_light_independent_phases",
        "mode": mode,
        "question_type": "short_answer",
        "question": prompt,
        "question_text": prompt,
        "correct_answer": ans,
        "sample_answer": ans,
        "worked_solution": memo,
        "explanation": memo,
        "marks": 8,
        "hints": hints,
        "misconception_tags": ["tabular_format_error", "phase_characteristics_inverted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 8,
            "marking_points": [
                {"id": "mp1", "desc": "Location row", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Light requirement row", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Raw material row", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Primary product row", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_18_fate_of_synthesized_glucose_in_plant_metabolism(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_18", seed, 18)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Glucose manufactured during photosynthesis serves as the precursor for diverse biomolecules.\n\n"
        "State four distinct biochemical fates of synthesized glucose within the plant body, naming the specific molecule formed in each case."
    )
    ans = (
        "1. Immediate cellular respiration to produce ATP; "
        "2. Converted into insoluble starch for storage in plastids; "
        "3. Converted into cellulose to construct rigid cell walls; "
        "4. Combined with nitrates to synthesize amino acids and proteins, or converted into lipids/oils in seeds."
    )
    memo = (
        "Four biochemical fates of glucose [4]:\n"
        "1. Energy release: Broken down during cellular respiration to synthesize ATP [1].\n"
        "2. Storage: Polymerized into insoluble starch granules stored in roots, stems, and seeds [1].\n"
        "3. Structural support: Converted into cellulose microfibrils to build plant cell walls [1].\n"
        "4. Organic synthesis: Converted to sucrose for phloem transport [1] OR converted into lipids/oils in storage seeds OR combined with absorbed mineral nitrates to synthesize amino acids and proteins [1]."
    )
    hints = {
        "tier_1": "Plants use glucose for energy, structure, transport, and storage.",
        "tier_2": "Think of starch, cellulose, sucrose, and proteins.",
        "tier_3": "1. Respiration. 2. Starch storage. 3. Cellulose walls. 4. Sucrose/lipids/proteins.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "18_fate_of_synthesized_glucose_in_plant_metabolism",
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
        "misconception_tags": ["glucose_fate_limited_to_starch", "cellulose_synthesis_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Cellular respiration fate", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Starch storage fate", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Cellulose structural fate", "marks": 1, "editable": True},
                {"id": "mp4", "desc": "Lipids/proteins/sucrose conversion fate", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_19_ecological_role_primary_production_and_food_chains(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_19", seed, 19)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Photosynthesis underpins terrestrial and aquatic trophic structures.\n\n"
        "1. Define the ecological term primary producer.\n"
        "2. Explain why all heterotrophic consumers depend upon photosynthesis for survival, even obligate carnivores.\n"
        "3. Name the trophic level occupied by photosynthesizing green plants in a food chain."
    )
    ans = (
        "1. An organism that synthesizes organic biomass from inorganic materials using solar or chemical energy; "
        "2. Carnivores feed on herbivores that consumed photosynthetic plants; solar energy fixed by plants is the sole energy source flowing up the trophic chain; "
        "3. First trophic level (T1)."
    )
    memo = (
        "1. Primary producer definition [2]: Autotrophic organisms that manufacture complex organic matter from simple inorganic substances using solar energy [2].\n"
        "2. Carnivore dependency [2]: Herbivores consume plant biomass; carnivores consume herbivores [1]. Therefore, the chemical energy flowing through all consumer tiers originates exclusively from solar energy captured by photosynthesis [1].\n"
        "3. Trophic level [1]: Trophic level 1 (T1) / base of trophic pyramid [1]."
    )
    hints = {
        "tier_1": "Green plants are at the base of every food chain.",
        "tier_2": "Energy flows from the sun to plants, then herbivores, then carnivores.",
        "tier_3": "1. Autotroph building organic food. 2. Herbivores eat plants, carnivores eat herbivores. 3. Trophic level 1.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "19_ecological_role_primary_production_and_food_chains",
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
        "misconception_tags": ["carnivore_photosynthesis_independence_myth", "trophic_level_numbering_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Primary producer definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Trophic energy flow dependency", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Trophic level 1 identification", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_20_global_carbon_cycle_and_atmospheric_gas_balance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_20", seed, 20)
    svg_data = build_photosynthesis_equation_svg(seed)

    prompt = (
        "Global ecosystems depend on the continuous exchange of gases between living organisms and the atmosphere.\n\n"
        "1. State the normal atmospheric concentration of oxygen and carbon dioxide.\n"
        "2. Explain how photosynthesis and cellular respiration maintain the balance of these gases.\n"
        "3. Describe one catastrophic ecological consequence of widespread deforestation on this balance."
    )
    ans = (
        "1. Oxygen approx. 21%, Carbon dioxide approx. 0.04% (400-420 ppm); "
        "2. Photosynthesis absorbs CO2 and releases O2, while cellular respiration absorbs O2 and releases CO2, maintaining steady atmospheric levels; "
        "3. Reduced carbon fixation leads to rising atmospheric CO2 levels, exacerbating the enhanced greenhouse effect and climate change."
    )
    memo = (
        "1. Atmospheric gas proportions [2]: Oxygen approx. 21% [1]; Carbon dioxide approx. 0,04% (400–420 ppm) [1].\n"
        "2. Gaseous homeostasis [3]: Photosynthesis removes CO₂ from the atmosphere and releases O₂ [1]; cellular respiration and decomposition remove O₂ and release CO₂ [1]; these opposing metabolic pathways counterbalance one another [1].\n"
        "3. Impact of deforestation [2]: Removes massive carbon sinks [1], leading to increased atmospheric CO₂ concentrations which accelerate global warming and climate change [1]."
    )
    hints = {
        "tier_1": "Air is 21% oxygen and only a fraction of a percent CO2.",
        "tier_2": "Plants take in CO2 and release O2; animals and plants breathe in O2 and release CO2.",
        "tier_3": "1. 21% O2 and 0.04% CO2. 2. Respiration and photosynthesis balance each other. 3. Deforestation increases CO2 and global warming.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "20_global_carbon_cycle_and_atmospheric_gas_balance",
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
        "misconception_tags": ["carbon_cycle_gas_ratios_inverted", "enhanced_greenhouse_effect_confusion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Atmospheric gas concentrations", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Opposing gas balance mechanism", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Deforestation and global warming link", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_21_limiting_factor_principle_blackman_law(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_21", seed, 21)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="light")

    prompt = (
        "The velocity of multi-step physiological processes is governed by external variables.\n\n"
        "1. Define the term limiting factor in biological contexts.\n"
        "2. State Blackman's Principle of Limiting Factors.\n"
        "3. List the three principal environmental limiting factors that directly govern the rate of photosynthesis."
    )
    ans = (
        "1. An environmental factor that is in the shortest supply and restricts the rate of a physiological process; "
        "2. When a process is conditioned by several factors, its rate is limited by the factor that is nearest its minimum value; "
        "3. Light intensity, carbon dioxide concentration, and temperature."
    )
    memo = (
        "1. Limiting factor definition [2]: An environmental condition or resource in shortest supply [1] that restricts or dictates the maximum rate of a biological process [1].\n"
        "2. Blackman's Principle [2]: When a physiological process is affected by several separate factors, the rate of the process is governed by the factor that is at its minimum value (most scarce) [2].\n"
        "3. Three limiting factors [3]: Light intensity [1], Carbon dioxide (CO₂) concentration [1], and Temperature [1]."
    )
    hints = {
        "tier_1": "A chain is only as strong as its weakest link.",
        "tier_2": "The factor in lowest supply limits the entire rate.",
        "tier_3": "1. Factor in shortest supply restricting rate. 2. Rate limited by factor nearest minimum. 3. Light, CO2, temperature.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "21_limiting_factor_principle_blackman_law",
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
        "misconception_tags": ["limiting_factor_definition_imprecise", "omitted_co2_or_temperature"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Limiting factor biological definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Blackman's principle statement", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Three major limiting factors listed", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_22_light_intensity_limiting_curve_and_saturation_plateau(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_22", seed, 22)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="light")

    prompt = (
        "Observe the relationship between light intensity and the rate of photosynthesis.\n\n"
        "1. Describe the trend in photosynthetic rate as light intensity increases from zero to moderate levels.\n"
        "2. Explain why the rate levels off and forms a horizontal plateau at high light intensities.\n"
        "3. Name two other factors that could be limiting the rate once the plateau is reached."
    )
    ans = (
        "1. The rate increases proportionally / linearly with light intensity; "
        "2. Light is no longer the limiting factor; all chlorophyll reaction centers are saturated, and another factor limits the rate; "
        "3. Carbon dioxide concentration or temperature."
    )
    memo = (
        "1. Trend description [2]: As light intensity increases, the rate of photosynthesis increases proportionally (linear relationship) [1] because light is the limiting factor [1].\n"
        "2. Plateau explanation [2]: Beyond the light saturation point, light is in excess [1]; the rate cannot increase further because another environmental factor (CO₂ or temperature) has become limiting, or photosynthetic enzymes are working at maximum turnover [1].\n"
        "3. Other limiting factors [2]: Carbon dioxide concentration [1] and Temperature [1]."
    )
    hints = {
        "tier_1": "First it goes up, then it flattens into a plateau.",
        "tier_2": "Once light is abundant, CO2 or temperature becomes the limiting factor.",
        "tier_3": "1. Increases proportionally. 2. Light saturation reached; another factor limits. 3. CO2 and temperature.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "22_light_intensity_limiting_curve_and_saturation_plateau",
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
        "misconception_tags": ["light_saturation_misunderstood", "infinite_linear_increase_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Initial proportional increase description", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Saturation plateau explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Alternative limiting factors identified", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_23_light_compensation_point_and_net_gas_exchange(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_23", seed, 23)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="light")

    prompt = (
        "Plants continuously respire while photosynthesizing during daylight hours.\n\n"
        "1. Define the term light compensation point.\n"
        "2. State the net gaseous exchange of carbon dioxide and oxygen at this exact light intensity.\n"
        "3. Explain what happens to the plant's net carbohydrate reserves if it is maintained permanently below its compensation point."
    )
    ans = (
        "1. The light intensity at which the rate of photosynthesis exactly equals the rate of cellular respiration; "
        "2. Zero net gaseous exchange (rate of CO2 uptake equals rate of CO2 release; rate of O2 release equals rate of O2 uptake); "
        "3. Carbohydrate reserves are consumed faster than they are synthesized, causing the plant to starve and eventually die."
    )
    memo = (
        "1. Definition [2]: The specific light intensity where the rate of photosynthetic carbon fixation equals the rate of respiratory carbon release [2].\n"
        "2. Net gas exchange [2]: Zero net exchange of CO₂ and O₂ [1]; all CO₂ produced by respiration is used in photosynthesis, and all O₂ produced by photosynthesis is used in respiration [1].\n"
        "3. Long-term consequence [2]: Rate of respiration exceeds photosynthesis; stored carbohydrates (starch) are depleted [1], leading to starvation, stunted growth, and eventual death [1]."
    )
    hints = {
        "tier_1": "Compensation means balance: photosynthesis rate = respiration rate.",
        "tier_2": "At this point, CO2 taken in equals CO2 given out.",
        "tier_3": "1. Photosynthesis rate equals respiration rate. 2. Zero net gas exchange. 3. Starvation and death.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "23_light_compensation_point_and_net_gas_exchange",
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
        "misconception_tags": ["compensation_point_confused_with_saturation", "net_exchange_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Light compensation point definition", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Zero net gaseous exchange rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Sub-compensation starvation explanation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_24_carbon_dioxide_concentration_limiting_curve(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_24", seed, 24)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="carbon_dioxide")

    prompt = (
        "Carbon dioxide provides the carbon atoms essential for organic synthesis.\n\n"
        "1. Describe how photosynthetic rate responds as carbon dioxide concentration rises from 0% to 0.1% in bright light.\n"
        "2. Explain why atmospheric carbon dioxide (approximately 0.04%) is normally the major limiting factor under natural outdoor daylight.\n"
        "3. What happens to the rate if CO2 concentration is increased to an excessive level (e.g. above 2%)?"
    )
    ans = (
        "1. The rate increases rapidly until it reaches a plateau (saturation level); "
        "2. 0.04% is far below the photosynthetic saturation level of most C3 plants; under bright sun, light and temp are abundant while CO2 is scarce; "
        "3. The rate plateaus and may decline because high CO2 can induce stomatal closure and cellular toxicity."
    )
    memo = (
        "1. Trend [2]: Photosynthetic rate increases proportionally with rising CO₂ concentration [1] until reaching an optimum plateau at approximately 0,1% [1].\n"
        "2. Normal ambient limitation [2]: Ambient atmospheric CO₂ (approx. 0,04%) is very low relative to chloroplast capacity [1]; in bright sunlight, light is abundant while CO₂ is the scarcest raw material, making it the primary limiting factor [1].\n"
        "3. Excessive concentrations [2]: Rate ceases to rise [1]; very high CO₂ triggers stomatal closure, reducing transpiration and photosynthesis [1]."
    )
    hints = {
        "tier_1": "Under bright sunlight, outdoor plants have plenty of light but not enough CO2.",
        "tier_2": "CO2 increases the rate up to about 0.1%, then levels off.",
        "tier_3": "1. Increases to a plateau. 2. 0.04% is well below chloroplast saturation. 3. Levels off or drops due to stomatal closure.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "24_carbon_dioxide_concentration_limiting_curve",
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
        "misconception_tags": ["co2_limiting_curve_plateau_error", "atmospheric_abundance_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "CO2 rate curve trend", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Ambient 0.04% limitation explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Excessive CO2 consequences", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_25_temperature_bell_curve_and_optimum_enzyme_kinetics(seed: int, mode: str = "compound") -> Dict[str, Any]:
    opt_temp = random.Random(seed).choice([28, 30, 32, 35])
    qid = _make_id("ls11_photo_25", seed, 25)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="temperature", optimum_temp=opt_temp)

    prompt = (
        f"Consider the effect of ambient temperature on the rate of photosynthesis, with an optimum at {opt_temp}°C.\n\n"
        "1. Describe the shape of the temperature versus photosynthetic rate curve.\n"
        f"2. Explain why the rate of photosynthesis is slow at 5°C.\n"
        f"3. Explain why the rate collapses abruptly when the temperature rises above 45°C."
    )
    ans = (
        "1. Asymmetrical bell-shaped curve; "
        "2. At 5°C, molecules possess low kinetic energy; enzyme-substrate collisions are infrequent, resulting in slow reaction rates; "
        "3. Above 45°C, high thermal energy denatures photosynthetic enzymes (e.g. RuBisCO), altering active site shape permanently."
    )
    memo = (
        "1. Curve shape [1]: Bell-shaped / unimodal optimum curve [1].\n"
        "2. Low temperature explanation [2]: Kinetic energy of enzymes and substrate molecules is very low [1]; molecular collision frequency is minimal, leading to inactive or sluggish enzyme catalysis [1].\n"
        "3. High temperature collapse [3]: Excessive heat breaks hydrogen and ionic bonds holding the tertiary structure of proteins [1]; enzymes such as RuBisCO denature [1]; active sites change shape irreversibly so substrate molecules can no longer bind [1]."
    )
    hints = {
        "tier_1": "Photosynthesis is controlled by enzymes, which are temperature-sensitive.",
        "tier_2": "Cold temperature means low kinetic energy; high temperature causes enzyme denaturation.",
        "tier_3": "1. Bell curve. 2. Low kinetic energy and few collisions. 3. Enzymes denature (active site altered).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "25_temperature_bell_curve_and_optimum_enzyme_kinetics",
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
        "misconception_tags": ["denaturation_confused_with_killing_cells", "kinetic_energy_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Bell curve shape", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Low kinetic energy explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Enzyme denaturation at elevated temperatures", "marks": 3, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

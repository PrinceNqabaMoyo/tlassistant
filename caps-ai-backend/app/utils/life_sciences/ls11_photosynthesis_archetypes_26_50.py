"""Grade 11 Life Sciences: Photosynthesis Archetypes 26 to 50.

Covers:
- 26: Combined limiting factors bivariate analysis
- 27: Greenhouse carbon dioxide enrichment agronomy
- 28: Greenhouse supplementary lighting and photoperiod
- 29: Greenhouse temperature regulation and ventilation
- 30: Hydroponic and greenhouse yield optimization economics
- 31: Scientific investigation destarching rationale (48 hrs dark)
- 32: Starch test step 1: boiling water cell disruption
- 33: Starch test step 2: boiling ethanol water bath chlorophyll extraction & safety
- 34: Starch test steps 3 & 4: warm water rinse and iodine solution colour change
- 35: Investigation: light requirement using foil screen technique
- 36: Investigation: light requirement experimental controls and variables
- 37: Investigation: carbon dioxide requirement chemical absorbents (KOH/NaOH)
- 38: Investigation: carbon dioxide requirement bell jar deductions
- 39: Investigation: chlorophyll requirement variegated leaf anatomy
- 40: Investigation: chlorophyll requirement deductions and starch mapping
- 41: Investigation: oxygen gas release Elodea funnel apparatus
- 42: Investigation: oxygen release glowing splint confirmatory test
- 43: Investigation: rate measurement bubble counting method
- 44: Investigation: rate measurement Audus micro-burette apparatus
- 45: Investigation: distance and light intensity inverse square law
- 46: Investigation: sodium bicarbonate (NaHCO3) concentration gradient
- 47: Investigation: water bath temperature series and bubble rate
- 48: Investigation: optical wavelength filters and action spectrum
- 49: Experimental design: controlled variables and heat shielding
- 50: Investigation: scientific validity, reliability, and data tabulation

Zero _subskill_N shims. Strictly complies with the 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_photosynthesis_common import (
    _fmt_sa,
    _make_id,
    build_bivariate_limiting_factor_svg,
    build_greenhouse_diagram_svg,
    build_starch_test_steps_svg,
    build_foil_strip_investigation_svg,
    build_variegated_leaf_investigation_svg,
    build_carbon_dioxide_bell_jar_svg,
    build_oxygen_release_elodea_svg,
    build_audus_microburette_svg,
    build_wavelength_filters_svg,
    build_limiting_factor_curve_svg,
)

# =============================================================================
# ARCHETYPES 26 - 50
# =============================================================================

def build_26_combined_limiting_factors_bivariate_analysis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_26", seed, 26)
    svg_data = build_bivariate_limiting_factor_svg(seed)

    prompt = (
        "In nature, environmental factors interact simultaneously rather than in isolation.\n\n"
        "1. Identify the factor limiting photosynthetic rate in Curve A at high light intensity.\n"
        "2. Explain why Curve B achieves a significantly higher saturation plateau than Curve A.\n"
        "3. State how an agronomist could raise the rate beyond Curve B's plateau."
    )
    ans = (
        "1. Carbon dioxide concentration (limited to 0.04%); "
        "2. Curve B has enriched CO2 (0.10%), allowing higher carbon fixation turnover before light or temperature becomes limiting; "
        "3. Elevate ambient temperature towards the enzymatic optimum (~25-30°C) or provide further CO2."
    )
    memo = (
        "1. Limiting factor in Curve A [2]: Carbon dioxide concentration [1]; light is in excess at the plateau, so low CO₂ (0,04%) restricts the rate [1].\n"
        "2. Why Curve B is higher [2]: Higher CO₂ supply (0,10%) increases the substrate concentration for RuBisCO [1], enabling higher carbon fixation and elevating the maximum rate [1].\n"
        "3. Raising beyond Curve B [2]: Increase temperature to optimum range (~25°C–30°C) [1] if temperature has now become the new limiting factor [1]."
    )
    hints = {
        "tier_1": "Look at the two curves: one has 0.04% CO2, the other has 0.10% CO2.",
        "tier_2": "When light is high, the curve with more CO2 can go faster.",
        "tier_3": "1. CO2 concentration. 2. Higher CO2 increases enzyme substrate. 3. Optimize temperature.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "26_combined_limiting_factors_bivariate_analysis",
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
        "misconception_tags": ["single_factor_assumption", "bivariate_interaction_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Curve A limiting factor identification", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Curve B higher plateau explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Subsequent limiting factor adjustment", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_27_greenhouse_carbon_dioxide_enrichment_agronomy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    ppm_val = rng.choice([800, 950, 1100, 1200])
    qid = _make_id("ls11_photo_27", seed, 27)
    svg_data = build_greenhouse_diagram_svg(seed, co2_ppm=ppm_val)

    prompt = (
        f"Commercial greenhouses enrich ambient air with carbon dioxide up to {ppm_val} ppm.\n\n"
        "1. Compare this enriched level with standard atmospheric CO2 concentration.\n"
        "2. Explain the biochemical benefit of CO2 enrichment on greenhouse tomato yields.\n"
        "3. Name one practical method commercial growers use to pump CO2 into closed greenhouses."
    )
    ans = (
        f"1. Standard air is ~400-420 ppm (0.04%); {ppm_val} ppm is 2 to 3 times higher; "
        "2. Increases substrate availability for RuBisCO, accelerating the Calvin cycle and producing more glucose for fruit growth; "
        "3. Burning paraffin/propane burners or releasing compressed liquid CO2 from cylinders."
    )
    memo = (
        f"1. Comparison [2]: Standard atmosphere is approx. 400–420 ppm (0,04%) [1]; {ppm_val} ppm represents a 2 to 3-fold enrichment [1].\n"
        "2. Biochemical mechanism [2]: Higher CO₂ gradient accelerates diffusion into stomata [1]; provides more substrate for RuBisCO to accelerate glucose and starch synthesis, maximizing crop fruit mass [1].\n"
        "3. Practical method [1]: Burning hydrocarbon fuel (paraffin / natural gas / propane burners) [1] OR releasing bottled liquid CO₂ via ducting [1]."
    )
    hints = {
        "tier_1": "Normal air is around 400 ppm. 1000 ppm is much higher.",
        "tier_2": "More CO2 means faster Calvin cycle and larger fruits.",
        "tier_3": "1. 400 ppm vs enriched. 2. Speeds up RuBisCO and glucose production. 3. Paraffin burners or CO2 cylinders.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "27_greenhouse_carbon_dioxide_enrichment_agronomy",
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
        "misconception_tags": ["co2_ppm_numerical_scale_error", "enrichment_mechanism_vague"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "PPM comparison with ambient baseline", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Calvin cycle productivity link", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Burner or cylinder technology named", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_28_greenhouse_supplementary_lighting_photoperiod(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_28", seed, 28)
    svg_data = build_greenhouse_diagram_svg(seed)

    prompt = (
        "Greenhouse operators frequently install high-intensity overhead LED arrays.\n\n"
        "1. Define the botanical term photoperiod.\n"
        "2. Explain two benefits of supplementary lighting during cloudy days or winter months.\n"
        "3. Which light colours (wavelengths) are most energy-efficient for plant growth lamps?"
    )
    ans = (
        "1. The duration of daylight hours an organism receives daily; "
        "2. Maintains light intensity above saturation level and extends hours of active photosynthesis; "
        "3. Red and blue wavelengths (absorbed maximally by chlorophyll)."
    )
    memo = (
        "1. Photoperiod definition [1]: The relative duration of light and dark hours received by an organism in a 24-hour cycle [1].\n"
        "2. Two agronomic benefits [2]: Prevents light from becoming a limiting factor on overcast days [1]; extends daylight hours to prolong daily carbohydrate accumulation and accelerate growth cycles [1].\n"
        "3. Optimum wavelengths [2]: Red light (~650-680 nm) [1] and Blue light (~430-450 nm) [1]."
    )
    hints = {
        "tier_1": "Photoperiod is day length.",
        "tier_2": "Extra light extends working hours for plants and prevents cloudy-day slowdowns.",
        "tier_3": "1. Day length duration. 2. Prevents light limitation and extends daily photosynthesis. 3. Red and blue light.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "28_greenhouse_supplementary_lighting_photoperiod",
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
        "misconception_tags": ["photoperiod_definition_error", "green_grow_lights_myth"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Photoperiod definition", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Overcast and day-length benefits", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Red and blue wavelength efficiency", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_29_greenhouse_temperature_regulation_and_ventilation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    opt_temp = rng.choice([25, 27, 28])
    qid = _make_id("ls11_photo_29", seed, 29)
    svg_data = build_greenhouse_diagram_svg(seed, temp_c=opt_temp)

    prompt = (
        f"Greenhouse climates are thermostatically maintained around {opt_temp}°C.\n\n"
        "1. Explain why greenhouse temperature can rise dangerously high on hot summer afternoons without ventilation.\n"
        "2. Explain what occurs to the photosynthetic rate and plant enzymes if internal temperatures exceed 48°C.\n"
        "3. Name two engineering controls used in modern greenhouses to prevent overheating."
    )
    ans = (
        "1. Glass traps incoming solar infrared thermal radiation (greenhouse effect); "
        "2. Photosynthetic enzymes (e.g. RuBisCO) denature, active sites deform irreversibly, and rate plummets to zero; "
        "3. Roof ventilation louvres, evaporative wet-wall cooling pads, shade cloth screens, or exhaust fans."
    )
    memo = (
        "1. Trapping of heat [2]: Short-wave solar radiation enters through glass; heat is absorbed and re-emitted as longer infrared radiation which cannot escape, raising temperature [2].\n"
        "2. Effect of excessive heat [3]: Photosynthetic rate drops sharply towards zero [1]; extreme heat denatures RuBisCO and Calvin cycle enzymes [1]; permanently destroys active site configurations [1].\n"
        "3. Two ventilation controls [2]: Any two of: Roof ventilation louvres / vents [1], automated shade cloth curtains [1], extractor exhaust fans [1], evaporative cooling misting/pads [1]."
    )
    hints = {
        "tier_1": "Glass traps heat like a car parked in the sun.",
        "tier_2": "Above 45°C, enzymes denature.",
        "tier_3": "1. Trapped infrared heat. 2. Enzyme denaturation and rate drops to zero. 3. Vents, fans, shade cloth.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "29_greenhouse_temperature_regulation_and_ventilation",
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
        "misconception_tags": ["greenhouse_thermal_trapping_omitted", "denaturation_temperature_threshold"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 7,
            "marking_points": [
                {"id": "mp1", "desc": "Greenhouse effect infrared trapping", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Enzyme denaturation and rate collapse", "marks": 3, "editable": True},
                {"id": "mp3", "desc": "Two cooling engineering controls", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_30_hydroponic_and_greenhouse_yield_optimization_economics(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_30", seed, 30)
    svg_data = build_greenhouse_diagram_svg(seed)

    prompt = (
        "Agricultural producers must balance optimal environmental inputs against commercial expenditure.\n\n"
        "1. Define the agronomic law of diminishing returns in crop yield management.\n"
        "2. Explain why continuing to burn paraffin to raise CO2 from 1200 ppm to 3000 ppm may cause financial loss.\n"
        "3. Name two additional inputs (other than light, CO2, and temp) required in hydroponic crop cultivation."
    )
    ans = (
        "1. Beyond an optimal input level, additional investment yields progressively smaller gains in crop output; "
        "2. The rate of photosynthesis plateaus above saturation; extra fuel cost yields no additional fruit mass, reducing profit; "
        "3. Mineral nutrient solution (nitrates, phosphates, potassium) and water."
    )
    memo = (
        "1. Law of diminishing returns [2]: As additional units of a production factor are added, after a certain point, the marginal gain in yield decreases [2].\n"
        "2. Economic loss of excess CO2 [2]: Photosynthetic enzymes are already saturated at 1200 ppm [1]; further increases in CO₂ do not increase yield, while fuel costs continue to rise, resulting in financial loss [1].\n"
        "3. Hydroponic inputs [2]: Mineral nutrient solution / dissolved salts (N, P, K, Mg) [1] and continuous aerated water [1]."
    )
    hints = {
        "tier_1": "Spending money on extra gas when the plant can't use it wastes profit.",
        "tier_2": "Once saturated, more CO2 gives zero extra crop yield.",
        "tier_3": "1. Diminishing returns. 2. Rate plateaus so extra fuel cost reduces profit. 3. Minerals (fertilizer) and water.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "30_hydroponic_and_greenhouse_yield_optimization_economics",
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
        "misconception_tags": ["infinite_profit_fallacy", "hydroponic_nutrient_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Diminishing returns principle", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Plateau cost-benefit justification", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Hydroponic mineral nutrients named", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_31_scientific_investigation_destarching_rationale(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    hours_dark = rng.choice([48, 72])
    qid = _make_id("ls11_photo_31", seed, 31)
    svg_data = build_starch_test_steps_svg(seed, highlight_step=1)

    prompt = (
        f"Prior to conducting any investigation on photosynthesis, potted plants are placed in total darkness for {hours_dark} hours.\n\n"
        "1. What is the technical term for this preliminary procedure?\n"
        "2. Explain the biochemical reason why plants lose their stored starch during this period.\n"
        "3. Explain why this step is essential to ensure the scientific validity of subsequent experiments."
    )
    ans = (
        "1. Destarching; "
        "2. Photosynthesis ceases without light, but cellular respiration continues; starch is broken down into sucrose and consumed for energy; "
        "3. Ensures that any starch detected at the end of the experiment was synthesized newly during the experimental test period."
    )
    memo = (
        "1. Technical term [1]: Destarching [1].\n"
        "2. Biochemical mechanism [2]: In darkness, photosynthesis halts so no new glucose is produced [1]; continuous cellular respiration forces the plant to hydrolyze stored starch into glucose/sucrose to maintain life [1].\n"
        "3. Scientific validity [2]: Eliminates pre-existing starch as a confounding factor [1]; guarantees that any starch detected after light exposure was manufactured strictly during the investigation [1]."
    )
    hints = {
        "tier_1": "Destarching means removing existing starch.",
        "tier_2": "The plant starves in the dark and uses up its starch reserves in respiration.",
        "tier_3": "1. Destarching. 2. Starch broken down for respiration without new synthesis. 3. Ensures detected starch was made during the test.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "31_scientific_investigation_destarching_rationale",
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
        "misconception_tags": ["destarching_purpose_misunderstood", "confounded_with_chlorophyll_removal"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Destarching terminology", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Starch catabolism during darkness", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Validity justification regarding new starch", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_32_starch_test_boiling_water_step_membrane_disruption(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_32", seed, 32)
    svg_data = build_starch_test_steps_svg(seed, highlight_step=1)

    prompt = (
        "In Step 1 of the leaf starch test, a freshly picked leaf is immersed into a beaker of boiling water for 60 to 120 seconds.\n\n"
        "State two physiological reasons for boiling the leaf in water before performing chemical extractions."
    )
    ans = (
        "1. Kills the protoplasm/cells, stopping all enzymatic and metabolic reactions immediately; "
        "2. Softens the cell walls and disrupts the semi-permeable cell membranes, making them permeable to chemical reagents."
    )
    memo = (
        "Two reasons for boiling leaf in water [4 marks - 2 per reason]:\n"
        "1. Kills the living cell protoplasm [1], instantly denaturing all metabolic enzymes and halting further biochemical synthesis or breakdown [1].\n"
        "2. Softens the rigid cell walls and ruptures selective cell membranes [1], allowing alcohol and subsequent iodine reagents to penetrate deep into internal tissues [1]."
    )
    hints = {
        "tier_1": "Boiling water kills living tissue and makes cells leaky.",
        "tier_2": "It stops enzymes and makes cell membranes permeable.",
        "tier_3": "1. Kills cells and stops enzymes. 2. Breaks cell membranes and softens walls for reagent penetration.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 4,
        "subskill": "32_starch_test_boiling_water_step_membrane_disruption",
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
        "misconception_tags": ["boiling_step_confused_with_alcohol", "membrane_permeability_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Killing protoplasm and stopping enzymes", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Permeability and softening of cell boundaries", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_33_starch_test_ethanol_water_bath_chlorophyll_extraction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_33", seed, 33)
    svg_data = build_starch_test_steps_svg(seed, highlight_step=2)

    prompt = (
        "In Step 2 of the starch test, the boiled leaf is placed in a boiling tube of ethanol standing in a water bath.\n\n"
        "1. Explain why the leaf must be treated with ethanol.\n"
        "2. State the appearance and physical texture of the leaf upon removal from hot ethanol.\n"
        "3. Explain why the ethanol must be heated in a water bath and NEVER directly over a Bunsen flame."
    )
    ans = (
        "1. Ethanol dissolves and extracts green chlorophyll pigment, decolorizing the leaf so colour changes can be seen; "
        "2. Appearance: pale white/cream; Texture: hard and brittle; "
        "3. Ethanol is highly volatile and flammable; direct open flame risks igniting the alcohol and causing a laboratory fire."
    )
    memo = (
        "1. Purpose of ethanol [2]: Chlorophyll is soluble in alcohol [1]; ethanol extracts the green pigment to decolorize the leaf so that subsequent iodine colour reactions can be observed without masking [1].\n"
        "2. Appearance and texture [2]: Appearance is white / cream-coloured / pale [1]; texture is brittle and rigid [1].\n"
        "3. Safety precaution [2]: Ethanol is highly flammable [1]; heating it directly over a naked flame poses an extreme fire/explosion hazard, so a hot water bath is mandatory [1]."
    )
    hints = {
        "tier_1": "Alcohol dissolves the green colour. Alcohol burns easily.",
        "tier_2": "Chlorophyll is extracted to see the iodine test. Water bath prevents fire.",
        "tier_3": "1. Extracts green chlorophyll. 2. Pale white and brittle. 3. Ethanol is highly flammable.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "33_starch_test_ethanol_water_bath_chlorophyll_extraction",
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
        "misconception_tags": ["open_flame_safety_violation", "chlorophyll_extraction_rationale_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Chlorophyll solubility and decolorization", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "White appearance and brittle texture", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Flammability and water bath safety", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_34_starch_test_warm_rinse_and_iodine_colour_interpretation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_34", seed, 34)
    svg_data = build_starch_test_steps_svg(seed, highlight_step=4)

    prompt = (
        "Following ethanol treatment, the leaf is rinsed in warm water and tested with iodine solution.\n\n"
        "1. State the purpose of dipping the brittle leaf into warm water before spreading it out.\n"
        "2. What is the original colour of dilute iodine solution?\n"
        "3. State the colour observed when starch is present versus when starch is absent."
    )
    ans = (
        "1. To wash off residual ethanol and rehydrate/soften the brittle leaf so it can be flattened without tearing; "
        "2. Brown / yellow-brown / amber; "
        "3. Present: Blue-black; Absent: Remains yellow-brown."
    )
    memo = (
        "1. Purpose of warm water rinse [2]: Softens the brittle leaf tissue [1] and removes residual alcohol, allowing it to be spread flat on a tile without tearing [1].\n"
        "2. Original iodine colour [1]: Yellow-brown / amber / orange-brown [1].\n"
        "3. Interpretation [2]: Starch present = Blue-black [1]; Starch absent = Yellow-brown / no colour change [1]."
    )
    hints = {
        "tier_1": "Warm water makes the brittle leaf soft again. Iodine turns blue-black with starch.",
        "tier_2": "Original iodine is yellow-brown; blue-black indicates starch.",
        "tier_3": "1. Softens brittle leaf. 2. Yellow-brown. 3. Blue-black (positive) vs yellow-brown (negative).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "34_starch_test_warm_rinse_and_iodine_colour_interpretation",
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
        "misconception_tags": ["iodine_colour_inversion", "rinse_step_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Warm water softening rationale", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Original iodine colour", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Blue-black vs yellow-brown diagnostic interpretation", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_35_investigation_light_requirement_foil_screen_technique(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_35", seed, 35)
    svg_data = build_foil_strip_investigation_svg(seed)

    prompt = (
        "A destarched potted plant has a strip of light-proof aluminium foil fastened across one leaf before sun exposure.\n\n"
        "1. Predict the final iodine test colour for the exposed portion of the leaf.\n"
        "2. Predict the final iodine test colour for the portion covered by aluminium foil.\n"
        "3. Provide the biological deduction linking these two observations."
    )
    ans = (
        "1. Blue-black (starch present); "
        "2. Yellow-brown (starch absent); "
        "3. Starch was manufactured only in regions receiving radiant light; light is mandatory for photosynthesis."
    )
    memo = (
        "1. Exposed portion colour [1]: Blue-black [1].\n"
        "2. Covered portion colour [1]: Yellow-brown / no colour change [1].\n"
        "3. Biological deduction [2]: Since starch is the product of photosynthesis, its exclusive detection in illuminated sections proves that radiant light is an indispensable requirement for carbohydrate manufacture [2]."
    )
    hints = {
        "tier_1": "Light can't penetrate foil.",
        "tier_2": "Where light hit, starch was made (blue-black). Where foil blocked light, no starch formed (yellow-brown).",
        "tier_3": "1. Blue-black. 2. Yellow-brown. 3. Light is required for photosynthesis.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "35_investigation_light_requirement_foil_screen_technique",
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
        "misconception_tags": ["foil_investigation_deduction_missing", "colour_inversion"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 4,
            "marking_points": [
                {"id": "mp1", "desc": "Exposed blue-black prediction", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Covered yellow-brown prediction", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Biological conclusion linking light to starch", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_36_investigation_light_requirement_experimental_controls_and_variables(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_36", seed, 36)
    svg_data = build_foil_strip_investigation_svg(seed)

    prompt = (
        "In the foil strip investigation on a single leaf:\n\n"
        "1. Identify the independent variable.\n"
        "2. Identify the dependent variable.\n"
        "3. State two variables that were kept constant (controlled) between the covered and uncovered leaf areas.\n"
        "4. Explain why testing both conditions on the same leaf enhances scientific validity."
    )
    ans = (
        "1. Independent variable: Presence or absence of light (light exposure); "
        "2. Dependent variable: Presence of starch (photosynthesis occurred); "
        "3. Carbon dioxide availability, ambient temperature, plant genetics, water supply; "
        "4. Ensures identical genetics, age, hydration and external conditions, eliminating confounding factors."
    )
    memo = (
        "1. Independent variable [1]: Exposure to light / light intensity [1].\n"
        "2. Dependent variable [1]: Presence/absence of starch / rate of photosynthesis [1].\n"
        "3. Two controlled variables [2]: Any two of: Ambient temperature [1], Carbon dioxide availability [1], water supply from petiole [1], leaf age/cell genetics [1].\n"
        "4. Same-leaf validity [2]: Both experimental and control treatments experience exactly the same environmental variables and internal physiology [1], proving difference in result is solely due to light [1]."
    )
    hints = {
        "tier_1": "Independent variable is what you change (light); dependent is what you measure (starch).",
        "tier_2": "Temperature and CO2 are kept identical for both parts.",
        "tier_3": "1. Light presence. 2. Starch presence. 3. Temperature and CO2. 4. Controls all genetic and environmental factors.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "36_investigation_light_requirement_experimental_controls_and_variables",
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
        "misconception_tags": ["variable_identification_inverted", "validity_explanation_vague"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Independent variable", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Dependent variable", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Two controlled variables", "marks": 2, "editable": True},
                {"id": "mp4", "desc": "Internal control same-leaf validity rationale", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_37_investigation_carbon_dioxide_requirement_chemical_absorbents(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_37", seed, 37)
    svg_data = build_carbon_dioxide_bell_jar_svg(seed)

    prompt = (
        "To test whether carbon dioxide is needed for photosynthesis, chemical absorbents are placed inside enclosed apparatus.\n\n"
        "1. Name two chemical substances commonly used in the laboratory to absorb carbon dioxide gas.\n"
        "2. State the chemical purpose of placing a control apparatus containing water alongside the experimental setup.\n"
        "3. Why must the rims of bell jars or flask stoppers be sealed with petroleum jelly (vaseline)?"
    )
    ans = (
        "1. Potassium hydroxide (KOH) or Sodium hydroxide (NaOH) or soda lime; "
        "2. To prove that the absence of carbon dioxide, rather than enclosure in a bell jar, caused the lack of photosynthesis; "
        "3. To create an airtight seal preventing atmospheric CO2 from leaking inside."
    )
    memo = (
        "1. Chemical absorbents [2]: Potassium hydroxide (KOH) [1] or Sodium hydroxide (NaOH) / Soda lime [1].\n"
        "2. Purpose of control [2]: To serve as a baseline for comparison [1], demonstrating that plant growth conditions under the jar were suitable and that only CO₂ absence prevented starch synthesis [1].\n"
        "3. Petroleum jelly airtight seal [1]: Prevents external atmospheric CO₂ from entering the experimental chamber [1]."
    )
    hints = {
        "tier_1": "KOH and NaOH absorb carbon dioxide. Vaseline keeps air out.",
        "tier_2": "A control shows that the jar itself didn't stop photosynthesis.",
        "tier_3": "1. KOH or NaOH. 2. Provides baseline comparison. 3. Airtight seal against air leakage.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "37_investigation_carbon_dioxide_requirement_chemical_absorbents",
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
        "misconception_tags": ["chemical_absorbent_misnamed", "control_purpose_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Two CO2 absorbents named", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Control baseline comparison purpose", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Vaseline airtight sealing function", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_38_investigation_carbon_dioxide_requirement_bell_jar_deductions(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_38", seed, 38)
    svg_data = build_carbon_dioxide_bell_jar_svg(seed)

    prompt = (
        "Two destarched potted plants were sealed in bell jars: Apparatus A with KOH, and Apparatus B with water.\n"
        "Both were exposed to bright sunlight for 6 hours, after which leaves from each were tested with iodine solution.\n\n"
        "1. State the final iodine colour of the leaf from Apparatus A and the leaf from Apparatus B.\n"
        "2. Explain the biochemical difference causing these contrasting colours.\n"
        "3. Write down a definitive conclusion for this investigation."
    )
    ans = (
        "1. Apparatus A: Yellow-brown; Apparatus B: Blue-black; "
        "2. Apparatus A lacked CO2 (absorbed by KOH), so no Calvin cycle or starch could form; Apparatus B had CO2, producing starch; "
        "3. Carbon dioxide is an essential requirement for photosynthesis."
    )
    memo = (
        "1. Final colours [2]: Leaf from Apparatus A = Yellow-brown [1]; Leaf from Apparatus B = Blue-black [1].\n"
        "2. Biochemical explanation [2]: In Apparatus A, KOH absorbed all CO₂, halting the Calvin cycle and starch synthesis [1]; in Apparatus B, CO₂ remained available, allowing carbon fixation into glucose and stored starch [1].\n"
        "3. Conclusion [1]: Carbon dioxide is an indispensable requirement for photosynthesis [1]."
    )
    hints = {
        "tier_1": "Apparatus A has no CO2; Apparatus B has CO2.",
        "tier_2": "Without CO2, no starch forms (yellow-brown). With CO2, starch forms (blue-black).",
        "tier_3": "1. A = yellow-brown, B = blue-black. 2. A had no CO2 for Calvin cycle. 3. CO2 is required for photosynthesis.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "38_investigation_carbon_dioxide_requirement_bell_jar_deductions",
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
        "misconception_tags": ["apparatus_result_inverted", "conclusion_not_linked_to_aim"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Both final colours stated", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Calvin cycle biochemical rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Definitive conclusion stated", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_39_investigation_chlorophyll_requirement_variegated_leaf_anatomy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_39", seed, 39)
    svg_data = build_variegated_leaf_investigation_svg(seed)

    prompt = (
        "Variegated leaves (such as certain Pelargonium or Coleus varieties) exhibit green and white zones.\n\n"
        "1. What is meant by a variegated leaf?\n"
        "2. Explain why the white portions of the leaf do not appear green.\n"
        "3. Why is it unnecessary to use two separate plants when testing chlorophyll requirement?"
    )
    ans = (
        "1. A leaf possessing regions of different colours, typically green and white/cream; "
        "2. The white areas lack chloroplasts/chlorophyll pigment; "
        "3. The single leaf contains both the experimental zone (white, lacking chlorophyll) and the control zone (green, possessing chlorophyll)."
    )
    memo = (
        "1. Variegated leaf definition [1]: A leaf displaying distinct multicolored patterns, having green chlorophyll areas alongside white or cream areas [1].\n"
        "2. Why white zones lack green [2]: Plastids in these cells fail to develop chlorophyll pigments [1], leaving them white/colourless [1].\n"
        "3. Single leaf advantage [2]: The green area serves as an internal positive control while the white area serves as the experiment [1]; both share identical leaf tissues and water supplies [1]."
    )
    hints = {
        "tier_1": "Variegated means multicolored.",
        "tier_2": "The white parts have no chlorophyll.",
        "tier_3": "1. Multi-coloured leaf. 2. Lacks chlorophyll. 3. Has both experiment and control on one leaf.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "39_investigation_chlorophyll_requirement_variegated_leaf_anatomy",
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
        "misconception_tags": ["variegation_misunderstood", "control_presence_unrecognized"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Variegated leaf definition", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Lack of chlorophyll in white zones", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Dual control/experimental nature of single leaf", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_40_investigation_chlorophyll_requirement_deductions_and_mapping(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_40", seed, 40)
    svg_data = build_variegated_leaf_investigation_svg(seed)

    prompt = (
        "A student traced the green and white areas of a fresh variegated leaf on tracing paper before testing it for starch.\n\n"
        "1. Predict the colour pattern observed after staining with iodine solution.\n"
        "2. Explain why sketching the original pattern before boiling is crucial.\n"
        "3. State the conclusion regarding chlorophyll's role in photosynthesis."
    )
    ans = (
        "1. The originally green zones turn blue-black; the originally white zones turn yellow-brown; "
        "2. Boiling in ethanol extracts all green chlorophyll, turning the entire leaf pale white so the original pattern would be lost; "
        "3. Chlorophyll is an essential requirement for starch synthesis in photosynthesis."
    )
    memo = (
        "1. Stained pattern prediction [2]: Originally green areas turn blue-black [1]; originally white areas turn yellow-brown / stain negative [1].\n"
        "2. Why pre-tracing is essential [2]: Ethanol extraction removes all chlorophyll, rendering the whole leaf uniformly white [1]; without the trace, it would be impossible to verify where green regions originally lay [1].\n"
        "3. Conclusion [1]: Chlorophyll is strictly required for photosynthesis [1]."
    )
    hints = {
        "tier_1": "Ethanol makes the whole leaf white, erasing the pattern.",
        "tier_2": "Where chlorophyll was present, starch turns blue-black.",
        "tier_3": "1. Green turns blue-black, white turns yellow-brown. 2. Ethanol erases original green color. 3. Chlorophyll is required.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "40_investigation_chlorophyll_requirement_deductions_and_mapping",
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
        "misconception_tags": ["chlorophyll_extraction_erases_pattern_overlooked", "conclusion_omitted"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Predicted colour distribution", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Pre-tracing rationale due to ethanol decolorization", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Definitive conclusion", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_41_investigation_oxygen_release_elodea_funnel_apparatus(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    dist = rng.choice([15, 20, 25])
    qid = _make_id("ls11_photo_41", seed, 41)
    svg_data = build_oxygen_release_elodea_svg(seed, distance_cm=dist)

    prompt = (
        "An aquatic pondweed (Elodea) is set up under an inverted glass funnel inside a beaker of water.\n\n"
        "1. Why is an aquatic plant specifically used rather than a terrestrial potted plant?\n"
        "2. Explain why the gas displaces water downwards in the inverted test tube.\n"
        "3. Name the chemical salt frequently added in small amounts to the water to ensure carbon dioxide is not limiting."
    )
    ans = (
        "1. In water plants, released gas bubbles can be directly observed and collected by water displacement; "
        "2. Gas is less dense than water and accumulates at the closed top, exerting pressure that pushes water down; "
        "3. Sodium bicarbonate (NaHCO3) or potassium bicarbonate (KHCO3)."
    )
    memo = (
        "1. Reason for aquatic plant [2]: Gas produced underwater emerges as visible bubbles from cut stems [1] and can be captured easily via upward collection / downward water displacement [1].\n"
        "2. Downward displacement [2]: The collected gas has a lower density than water and rises to the top [1]; as gas volume increases, gas pressure forces the water meniscus downwards [1].\n"
        "3. Chemical salt [1]: Sodium bicarbonate (NaHCO₃) [1]."
    )
    hints = {
        "tier_1": "You can see bubbles in water, but not in air.",
        "tier_2": "Gas rises to the top and pushes water down. Baking soda provides CO2.",
        "tier_3": "1. Bubbles easily seen and collected underwater. 2. Gas pressure displaces water. 3. Sodium bicarbonate (NaHCO3).",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "41_investigation_oxygen_release_elodea_funnel_apparatus",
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
        "misconception_tags": ["aquatic_plant_selection_misunderstood", "co2_source_salt_misidentified"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Aquatic plant bubble collection rationale", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Downward water displacement physics", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Sodium bicarbonate salt named", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_42_investigation_oxygen_release_glowing_splint_confirmatory_test(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_42", seed, 42)
    svg_data = build_oxygen_release_elodea_svg(seed)

    prompt = (
        "Once sufficient gas has accumulated in the test tube above the inverted funnel, a confirmatory gas test is performed.\n\n"
        "1. Describe step-by-step how to test the collected gas with a wooden splint.\n"
        "2. State the positive result observed and identify the gas confirmed.\n"
        "3. Name the exact photochemical reaction in photosynthesis that generated this gas."
    )
    ans = (
        "1. Carefully lift the test tube, sealing the mouth with a thumb; introduce a glowing (embering) wooden splint into the gas; "
        "2. The glowing splint relights / bursts into flame, confirming oxygen gas (O2); "
        "3. Photolysis of water in the light-dependent phase."
    )
    memo = (
        "1. Confirmatory test method [2]: Lift tube keeping mouth downward, sealed with thumb [1]; insert a glowing wooden splint (flame blown out, leaving glowing ember) into the gas column [1].\n"
        "2. Observation and gas identity [2]: The glowing splint relights / reignites into flame [1], confirming the gas is oxygen (O₂) [1].\n"
        "3. Generating reaction [1]: Photolysis of water in the grana/thylakoids [1]."
    )
    hints = {
        "tier_1": "Oxygen supports combustion and reignites a glowing ember.",
        "tier_2": "A glowing splint bursts into flame in oxygen.",
        "tier_3": "1. Insert glowing splint into tube. 2. Splint relights, confirming O2. 3. Photolysis of water.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "42_investigation_oxygen_release_glowing_splint_confirmatory_test",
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
        "misconception_tags": ["glowing_splint_confused_with_burning_splint", "photolysis_origin_missing"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Glowing splint procedure description", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Relighting observation and oxygen confirmation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Photolysis of water origin identified", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_43_investigation_rate_measurement_bubble_counting_method(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    counts = [rng.randint(24, 28), rng.randint(25, 29), rng.randint(24, 27)]
    avg_count = _fmt_sa(sum(counts) / len(counts), 1)
    qid = _make_id("ls11_photo_43", seed, 43)
    svg_data = build_oxygen_release_elodea_svg(seed, bubbles_count=int(float(avg_count.replace(",", "."))))

    prompt = (
        f"A student counted the number of bubbles emerging from a cut Elodea stem over three 1-minute trials: "
        f"{counts[0]}, {counts[1]}, and {counts[2]} bubbles/min.\n\n"
        f"1. Calculate the average rate of bubbling per minute.\n"
        "2. Explain why counting bubbles provides an indirect measure of photosynthetic rate.\n"
        "3. State one significant limitation or source of experimental error in counting bubbles."
    )
    ans = (
        f"1. Average = ({counts[0]} + {counts[1]} + {counts[2]}) / 3 = {avg_count} bubbles/min; "
        "2. Oxygen is a direct by-product of photosynthesis; more bubbles indicate faster photolysis and photosynthesis; "
        "3. Bubbles are not all of equal volume, and some oxygen dissolves in water or is used in cellular respiration."
    )
    memo = (
        f"1. Average calculation [2]: ({counts[0]} + {counts[1]} + {counts[2]}) / 3 [1] = {avg_count} bubbles per minute [1].\n"
        "2. Indirect measurement [2]: Oxygen gas is a product of photolysis [1]; the volume of O₂ produced per unit time reflects the velocity of photosynthesis [1].\n"
        "3. Experimental limitation [2]: Any one of: Bubble volume/size is variable (not all bubbles contain identical volume) [2], some oxygen remains dissolved in water [2], or some oxygen is consumed by plant respiration [2]."
    )
    hints = {
        "tier_1": "Add the three numbers and divide by 3.",
        "tier_2": "Bubbles can be different sizes, making the count imprecise.",
        "tier_3": f"1. {avg_count} bubbles/min. 2. Oxygen is a direct product. 3. Variable bubble size or dissolved oxygen.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "43_investigation_rate_measurement_bubble_counting_method",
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
        "misconception_tags": ["average_calculation_error", "bubble_volume_inconsistency_ignored"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Calculation of average bubbling rate", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Indirect measurement rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Experimental limitation articulated", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_44_investigation_rate_measurement_audus_microburette_apparatus(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    len_mm = rng.choice([15, 22, 30])
    qid = _make_id("ls11_photo_44", seed, 44)
    svg_data = build_audus_microburette_svg(seed, bubble_len_mm=len_mm)

    prompt = (
        f"In an Audus microburette apparatus, gas produced by pondweed collects in a capillary tube.\n"
        f"A syringe plunger is drawn back to pull the oxygen bubble against a millimeter scale, measuring {len_mm} mm in 10 minutes.\n\n"
        "1. Explain why this apparatus is more accurate than simple bubble counting.\n"
        "2. If the capillary bore has a cross-sectional area of 0.5 mm², calculate the volume of gas produced.\n"
        "3. State how the rate of oxygen release per minute would be determined."
    )
    vol_mm3 = _fmt_sa(len_mm * 0.5, 1)
    rate_min = _fmt_sa((len_mm * 0.5) / 10.0, 2)
    ans = (
        f"1. Measures true volume of gas rather than assuming all bubbles have equal size; "
        f"2. Volume = length x area = {len_mm} mm x 0.5 mm² = {vol_mm3} mm³; "
        f"3. Rate = {vol_mm3} mm³ / 10 min = {rate_min} mm³/min."
    )
    memo = (
        "1. Accuracy advantage [2]: Eliminates error from variable bubble diameter [1]; quantitatively measures exact volume of gas evolved [1].\n"
        f"2. Volume calculation [2]: Volume = length × cross-sectional area [1] = {len_mm} × 0,5 = {vol_mm3} mm³ [1].\n"
        f"3. Rate per minute [2]: Rate = Total volume ÷ time in minutes [1] = {vol_mm3} / 10 = {rate_min} mm³ per minute [1]."
    )
    hints = {
        "tier_1": "Volume = length x cross-sectional area.",
        "tier_2": "Rate is volume divided by time (10 minutes).",
        "tier_3": f"1. True volume measurement. 2. {vol_mm3} mm3. 3. {rate_min} mm3/min.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "44_investigation_rate_measurement_audus_microburette_apparatus",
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
        "misconception_tags": ["capillary_volume_formula_error", "rate_time_unit_conversion_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Audus accuracy advantage over bubble counting", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Volume calculation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Rate per minute determination", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_45_investigation_distance_and_light_intensity_inverse_square_law(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    d1 = 10
    d2 = 20
    qid = _make_id("ls11_photo_45", seed, 45)
    svg_data = build_oxygen_release_elodea_svg(seed, distance_cm=d2)

    prompt = (
        f"A lamp was initially positioned {d1} cm from pondweed, then moved back to {d2} cm.\n\n"
        "1. State the relationship between distance from a light source and light intensity (Inverse Square Law).\n"
        f"2. When distance is doubled from {d1} cm to {d2} cm, by what factor does light intensity decrease?\n"
        "3. What effect will this distance change have on the rate of bubble emission?"
    )
    ans = (
        "1. Light intensity is inversely proportional to the square of the distance (I proportional to 1/d²); "
        "2. Decreases by a factor of 4 (drops to 1/4 of initial intensity); "
        "3. The rate of bubble emission will decrease significantly."
    )
    memo = (
        "1. Inverse Square Law [2]: Light intensity is inversely proportional to the square of the distance [2] ($I \\propto 1/d^2$).\n"
        f"2. Factor of decrease [2]: Doubling distance ($2^2 = 4$) reduces light intensity to one quarter (1/4 or 25%) of its initial value [2].\n"
        "3. Effect on bubbling [1]: The rate of bubbling / photosynthesis decreases substantially [1]."
    )
    hints = {
        "tier_1": "Intensity = 1 / d^2.",
        "tier_2": "If distance doubles, 2 squared is 4, so light drops to 1/4.",
        "tier_3": "1. Inverse square law. 2. Decreases to 1/4 (factor of 4). 3. Bubbling rate decreases.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "45_investigation_distance_and_light_intensity_inverse_square_law",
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
        "misconception_tags": ["linear_distance_fallacy", "inverse_square_law_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Inverse square law mathematical relationship", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Factor of 4 reduction deduction", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Bubbling rate drop prediction", "marks": 1, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_46_investigation_sodium_bicarbonate_concentration_gradient(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_46", seed, 46)
    svg_data = build_oxygen_release_elodea_svg(seed)

    prompt = (
        "An investigation measured Elodea bubble production under identical bright light across different NaHCO3 concentrations:\n"
        "0.0% (boiled water): 2 bubbles/min; 0.2%: 14 bubbles/min; 0.5%: 28 bubbles/min; 1.0%: 35 bubbles/min; 2.0%: 35 bubbles/min.\n\n"
        "1. Identify the independent and dependent variables in this investigation.\n"
        "2. Explain why boiling the water in the 0.0% setup ensured minimal dissolved CO2.\n"
        "3. Explain why the rate leveled off at 35 bubbles/min between 1.0% and 2.0% NaHCO3."
    )
    ans = (
        "1. Independent: NaHCO3 (CO2) concentration; Dependent: Photosynthetic rate (bubbles/min); "
        "2. Boiling water expels all dissolved gases, including carbon dioxide; "
        "3. CO2 was no longer the limiting factor; light intensity or temperature became limiting."
    )
    memo = (
        "1. Variables [2]: Independent variable = Sodium bicarbonate (CO₂) concentration [1]; Dependent variable = Rate of photosynthesis (number of bubbles per minute) [1].\n"
        "2. Boiled water rationale [2]: Boiling liquid drives out all dissolved gases [1], ensuring the baseline contains essentially zero carbon dioxide [1].\n"
        "3. Plateau explanation [2]: Above 1,0% NaHCO₃, carbon dioxide is saturated [1]; another environmental factor (such as light intensity or temperature) has become limiting [1]."
    )
    hints = {
        "tier_1": "NaHCO3 provides CO2 to water.",
        "tier_2": "Boiling expels gases. Above 1%, the rate plateaus because light or temp limits.",
        "tier_3": "1. Independent: NaHCO3; Dependent: Bubbles/min. 2. Boiling drives out dissolved CO2. 3. Light or temp became limiting.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "46_investigation_sodium_bicarbonate_concentration_gradient",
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
        "misconception_tags": ["boiled_water_degassing_omitted", "saturation_limiting_factor_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Independent and dependent variables", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Boiled water degassing rationale", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Plateau limiting factor shift", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_47_investigation_water_bath_temperature_series_and_bubble_rate(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_47", seed, 47)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="temperature", optimum_temp=30)

    prompt = (
        "An Elodea apparatus is placed into water baths at 5°C, 15°C, 25°C, 35°C, and 50°C under constant light and CO2.\n\n"
        "1. Predict which temperature will yield the highest bubbling rate.\n"
        "2. Explain why the bubbling rate is very low at 5°C.\n"
        "3. Explain why the bubbling rate collapses to zero at 50°C."
    )
    ans = (
        "1. Approx. 25°C - 35°C (near optimum temperature for plant enzymes); "
        "2. At 5°C, kinetic energy is very low, so enzyme-substrate collisions are infrequent and catalysis is sluggish; "
        "3. At 50°C, photosynthetic enzymes denature, destroying active sites permanently."
    )
    memo = (
        "1. Highest rate temperature [1]: 25°C to 35°C (within enzymatic optimum zone) [1].\n"
        "2. Low rate at 5°C [2]: Low kinetic energy of molecules [1]; few effective collisions between photosynthetic enzymes and substrates [1].\n"
        "3. Zero rate at 50°C [2]: High thermal energy denatures enzymes like RuBisCO [1]; alters the 3D tertiary structure and active site permanently, ending catalysis [1]."
    )
    hints = {
        "tier_1": "Room temperature to 30°C is best for plant enzymes.",
        "tier_2": "Cold slows down molecules; hot denatures enzymes.",
        "tier_3": "1. 25-35°C. 2. Low kinetic energy. 3. Enzymes denature at 50°C.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "47_investigation_water_bath_temperature_series_and_bubble_rate",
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
        "misconception_tags": ["temperature_kinetic_vs_denaturation_confusion", "optimum_range_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Optimum temperature prediction", "marks": 1, "editable": True},
                {"id": "mp2", "desc": "Kinetic energy explanation at 5°C", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Enzyme denaturation at 50°C", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_48_investigation_optical_wavelength_filters_and_action_spectrum(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_48", seed, 48)
    svg_data = build_wavelength_filters_svg(seed)

    prompt = (
        "Cellophane filters of different colours (Blue, Red, Green, and Clear) are placed around bubbling Elodea tubes.\n\n"
        "1. Rank the colours in descending order of photosynthetic bubbling rate (highest to lowest).\n"
        "2. Explain why the rate is lowest under green cellophane.\n"
        "3. Explain why red and blue light produce the highest photosynthetic rates."
    )
    ans = (
        "1. Clear / Blue / Red (high) > Green (lowest); "
        "2. Chlorophyll reflects and transmits green light, absorbing almost no green photons; "
        "3. Chlorophyll pigments possess primary absorption peaks in the blue (~430-450 nm) and red (~650-680 nm) spectrum."
    )
    memo = (
        "1. Ranking [2]: Clear light (highest/all wavelengths) [1], Blue & Red light (high rates) [1], Green light (lowest rate) [1]. (Allow Blue/Red > Green)\n"
        "2. Low rate in green light [2]: Chlorophyll pigments cannot efficiently absorb green light [1]; green light is reflected, so insufficient photons activate photosystems [1].\n"
        "3. High rate in red and blue [2]: Chlorophyll a and b have major absorption spectrum peaks in blue and red wavelengths [2]."
    )
    hints = {
        "tier_1": "Chlorophyll is green because it reflects green light.",
        "tier_2": "Chlorophyll absorbs red and blue light best.",
        "tier_3": "1. Blue/Red > Green. 2. Green light is reflected, not absorbed. 3. Chlorophyll has absorption peaks in blue and red.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "48_investigation_optical_wavelength_filters_and_action_spectrum",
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
        "misconception_tags": ["green_absorption_myth", "action_spectrum_ranking_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Colour ranking order", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Green reflection optical explanation", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Red and blue absorption peaks", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_49_experimental_design_controlled_variables_and_heat_shielding(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_49", seed, 49)
    svg_data = build_oxygen_release_elodea_svg(seed)

    prompt = (
        "When investigating the effect of light intensity by moving a desk lamp closer to Elodea:\n\n"
        "1. Explain why placing a large beaker of clear water between the lamp and the plant is essential.\n"
        "2. What confounding variable does this water shield control?\n"
        "3. Explain why the plant must be allowed to equilibrate for 5 minutes after moving the lamp before counting begins."
    )
    ans = (
        "1. The water acts as a heat shield / heat sink, absorbing infrared heat emitted by the lamp; "
        "2. Temperature (prevents thermal fluctuations from acting as a second uncontrolled variable); "
        "3. Allows photosynthetic apparatus and enzyme kinetics to adjust to the new light level, reaching steady-state bubbling."
    )
    memo = (
        "1. Heat shield purpose [2]: The water barrier absorbs thermal/infrared radiation from incandescent lamps [1], allowing visible light photons to pass through while keeping heat out [1].\n"
        "2. Confounding variable [1]: Temperature [1].\n"
        "3. 5-minute acclimation rationale [2]: Photosynthetic electron transport and stomatal openings require an adjustment period [1]; waiting ensures measurement reflects a steady-state rate rather than transient fluctuation [1]."
    )
    hints = {
        "tier_1": "Lamps get hot. Moving a lamp closer adds heat as well as light.",
        "tier_2": "Water absorbs heat so only light changes. Acclimation stabilizes bubbling.",
        "tier_3": "1. Water absorbs infrared heat. 2. Temperature. 3. Reaches steady-state rate at new light level.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 5,
        "subskill": "49_experimental_design_controlled_variables_and_heat_shielding",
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
        "misconception_tags": ["heat_shield_function_omitted", "equilibration_period_ignored"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 5,
            "marking_points": [
                {"id": "mp1", "desc": "Heat shield infrared absorption rationale", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Temperature confounding variable identification", "marks": 1, "editable": True},
                {"id": "mp3", "desc": "Equilibration steady-state justification", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

def build_50_investigation_validity_reliability_and_data_tabulation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    qid = _make_id("ls11_photo_50", seed, 50)
    svg_data = build_limiting_factor_curve_svg(seed, factor_type="light")

    prompt = (
        "Rigorous scientific investigations require high validity and high reliability.\n\n"
        "1. Distinguish between the scientific concepts of validity and reliability in photosynthesis practicals.\n"
        "2. State two practical ways a student can improve the reliability of bubble counting results.\n"
        "3. State two rules for drawing a scientific line graph to represent experimental rate data."
    )
    ans = (
        "1. Validity refers to whether the experiment actually tests the stated hypothesis by controlling all other variables; reliability refers to the consistency/repeatability of results; "
        "2. Repeat the count three or more times per distance and calculate the average, and increase sample size / count for longer intervals; "
        "3. Clear descriptive title mentioning both variables, independent variable on x-axis and dependent variable on y-axis with units, correct linear scales, accurately plotted points connected with neat lines."
    )
    memo = (
        "1. Validity vs Reliability [2]: Validity = The extent to which an experiment accurately measures what it intends to measure by controlling all extraneous variables [1]; Reliability = The consistency and reproducibility of results upon repetition [1].\n"
        "2. Improving reliability [2]: Any two of: Repeat measurements three or more times at each condition and compute an average [1], eliminate anomalous outliers [1], increase count duration (e.g. 3 minutes instead of 1 minute) [1].\n"
        "3. Graphing criteria [2]: Any two of: Complete descriptive title with independent and dependent variables [1], independent variable on X-axis and dependent on Y-axis with correct units [1], linear and evenly spaced axis scales [1], accurate plotting of points connected point-to-point or with a line of best fit [1]."
    )
    hints = {
        "tier_1": "Reliability = repeat and average. Validity = fair test (controlled variables).",
        "tier_2": "Graph needs title, correct axes with units, and linear scale.",
        "tier_3": "1. Validity = fair test; Reliability = consistency. 2. Repeat 3 times and average. 3. Correct axes with units and title.",
    }
    return {
        "id": qid,
        "question_id": qid,
        "term": 2,
        "caps_weight_percent": 18,
        "suggested_duration_mins": 6,
        "subskill": "50_investigation_validity_reliability_and_data_tabulation",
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
        "misconception_tags": ["validity_confused_with_reliability", "graphical_axis_orientation_error"],
        "diagram_spec": {"kind": "inline_svg", "svg": svg_data, "diagram_role": "context"},
        "marking_schema": {
            "total_marks": 6,
            "marking_points": [
                {"id": "mp1", "desc": "Validity vs reliability distinction", "marks": 2, "editable": True},
                {"id": "mp2", "desc": "Two ways to improve reliability", "marks": 2, "editable": True},
                {"id": "mp3", "desc": "Two scientific graphing rules", "marks": 2, "editable": True},
            ],
            "deductions": [],
            "carry_forward_rule": "consequential_accuracy",
        },
    }

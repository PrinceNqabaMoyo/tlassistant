"""Grade 10 Life Sciences Term 2: Support and Transport Systems in Plants Archetypes 26 to 50.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 2/04. Support and transport systems in plants.md
- Subskills 26-32: Transpiration & Environmental Factors (Light, Temp, Wind, Humidity, Stomatal K+ Mechanism)
- Subskills 33-37: Potometer Investigations (Bubble Potometer Math, Setup Precautions, Weight Potometer, Wilting)
- Subskills 38-42: Water Uptake Pathways (Apoplast, Symplast, Root Pressure, Guttation, Cohesion-Tension Pull)
- Subskills 43-45: Phloem Translocation (Münch Mass Flow Source-to-Sink) & Xerophytic Adaptations
- Subskills 46-48: Practical Labs (Cobalt Chloride Paper, Eosin Dye Tracing, Girdling Ring Experiment)
- Subskills 49-50: Capstone Integrated Transport Rider & Diagnostic Misconception Autopsy
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import math
import random
from typing import Any, Dict, List, Optional, Tuple


def _build_potometer_svg(seed: int, bubble_mm: int) -> str:
    """Generates an inline vector SVG representing a bubble potometer measuring transpiration rate."""
    r = random.Random(seed)
    bx = 120 + bubble_mm * 2
    return (
        f'<svg viewBox="0 0 400 240" width="100%" height="220" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="200" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Ganong Potometer Setup [Seed {seed % 1000}]</text>'
        # Beaker of water
        f'<rect x="30" y="140" width="50" height="70" fill="#1E293B" stroke="#38BDF8" stroke-width="1.5" rx="3"/>'
        f'<rect x="35" y="155" width="40" height="50" fill="#0284C7" opacity="0.6"/>'
        # Capillary tube
        f'<path d="M 55 180 L 55 120 L 320 120 L 320 150" fill="none" stroke="#64748B" stroke-width="6"/>'
        f'<path d="M 55 180 L 55 120 L 320 120 L 320 150" fill="none" stroke="#38BDF8" stroke-width="2"/>'
        # Air bubble in capillary tube
        f'<rect x="{bx}" y="117" width="14" height="6" fill="#F43F5E" rx="2"/>'
        # Millimeter scale
        f'<line x1="120" y1="132" x2="300" y2="132" stroke="#CBD5E1" stroke-width="1.5"/>'
        f'<text x="120" y="145" fill="#94A3B8" font-size="8">0 mm</text>'
        f'<text x="210" y="145" fill="#94A3B8" font-size="8">45 mm</text>'
        f'<text x="300" y="145" fill="#94A3B8" font-size="8">90 mm</text>'
        # Leafy twig connected to right arm
        f'<rect x="312" y="145" width="16" height="25" fill="#15803D" stroke="#22C55E" rx="2"/>'
        f'<path d="M 320 145 L 320 80 M 320 80 Q 290 60, 275 80 Q 300 100, 320 80 M 320 70 Q 350 40, 365 65 Q 340 85, 320 70" '
        f'stroke="#16A34A" stroke-width="3" fill="#15803D"/>'
        # Reservoir with tap
        f'<rect x="230" y="55" width="30" height="45" fill="#1E293B" stroke="#F59E0B" stroke-width="1.5" rx="3"/>'
        f'<line x1="245" y1="100" x2="245" y2="120" stroke="#F59E0B" stroke-width="3"/>'
        f'<text x="245" y="50" fill="#F59E0B" font-size="8" text-anchor="middle">Water Reservoir</text>'
        # Labels
        f'<text x="200" y="225" fill="#CBD5E1" font-size="10" text-anchor="middle">Air Bubble Displacement: {bubble_mm} mm</text>'
        f'</svg>'
    )


def _build_pathways_svg(seed: int) -> str:
    """Generates an inline vector SVG representing Apoplast, Symplast, and Vacuolar pathways through root tissues."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 390 230" width="100%" height="210" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="195" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Water Pathways Across Root Cortex [Seed {seed % 1000}]</text>'
        # Root hair & Epidermis
        f'<rect x="30" y="45" width="50" height="110" fill="#1E293B" stroke="#64748B" stroke-width="1.5"/>'
        # Cortex cells (3 cells)
        f'<circle cx="120" cy="100" r="28" fill="#1E293B" stroke="#475569" stroke-width="2"/>'
        f'<circle cx="180" cy="100" r="28" fill="#1E293B" stroke="#475569" stroke-width="2"/>'
        f'<circle cx="240" cy="100" r="28" fill="#1E293B" stroke="#475569" stroke-width="2"/>'
        # Endodermis with Casparian Strip
        f'<rect x="285" y="45" width="30" height="110" fill="#0F172A" stroke="#F59E0B" stroke-width="2"/>'
        f'<rect x="295" y="45" width="10" height="110" fill="#EF4444" opacity="0.8"/>'  # Casparian strip
        # Xylem Vessel
        f'<rect x="330" y="45" width="35" height="110" fill="#0284C7" stroke="#38BDF8" stroke-width="2"/>'
        # Apoplast Pathway (red dashed line along cell walls blocked at Casparian strip)
        f'<path d="M 50 70 L 95 72 L 150 72 L 210 72 L 285 72" fill="none" stroke="#F43F5E" stroke-width="2.5" stroke-dasharray="4,3"/>'
        f'<line x1="285" y1="72" x2="285" y2="95" stroke="#F43F5E" stroke-width="2.5"/>'  # Forced inward
        # Symplast Pathway (blue solid line through cytoplasm & plasmodesmata into xylem)
        f'<path d="M 50 100 L 120 100 L 180 100 L 240 100 L 300 100 L 345 100" fill="none" stroke="#38BDF8" stroke-width="2.5"/>'
        # Labels
        f'<text x="50" y="180" fill="#F43F5E" font-size="9">--- Apoplast (Blocked by Strip)</text>'
        f'<text x="50" y="198" fill="#38BDF8" font-size="9">—— Symplast (Passes via Living Cytoplasm)</text>'
        f'<text x="300" y="180" fill="#EF4444" font-size="9">Casparian Strip</text>'
        f'<text x="348" y="198" fill="#38BDF8" font-size="9">Xylem</text>'
        f'</svg>'
    )


def _build_guttation_svg(seed: int) -> str:
    """Generates an inline vector SVG representing guttation water droplets at leaf hydathodes."""
    r = random.Random(seed)
    return (
        f'<svg viewBox="0 0 360 220" width="100%" height="200" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Guttation Droplets at Leaf Margin Hydathodes [Seed {seed % 1000}]</text>'
        # Serrated Leaf Blade
        f'<path d="M 50 160 Q 180 60, 310 160 Q 240 140, 180 150 Q 110 140, 50 160 Z" fill="#15803D" stroke="#22C55E" stroke-width="2"/>'
        # Vein endings
        f'<path d="M 180 150 L 180 90 M 180 115 L 120 105 M 180 115 L 240 105" stroke="#86EFAC" stroke-width="1.5"/>'
        # Water droplets at margins
        f'<circle cx="110" cy="100" r="7" fill="#38BDF8" stroke="#F0F9FF" stroke-width="1.5"/>'
        f'<circle cx="180" cy="80" r="8" fill="#38BDF8" stroke="#F0F9FF" stroke-width="1.5"/>'
        f'<circle cx="250" cy="100" r="7" fill="#38BDF8" stroke="#F0F9FF" stroke-width="1.5"/>'
        f'<text x="180" y="195" fill="#CBD5E1" font-size="10" text-anchor="middle">High Root Pressure + Low Transpiration (Humid Night)</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 26 TO 32: TRANSPIRATION & ENVIRONMENTAL FACTORS
# ============================================================================

def builder_26_transpiration_definition_and_cuticular_vs_stomatal(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In plant physiology, what is the precise scientific definition of **transpiration**, "
        "and what proportion of total transpirational water loss occurs through **stomata** compared to the **cuticle**?"
    )
    correct = "Transpiration is the evaporative loss of water vapour from aerial parts of living plants (chiefly leaves); approximately 90% to 95% occurs through stomata (stomatal transpiration), with only 5% to 10% escaping across the waxy cuticle (cuticular transpiration)"
    distractors = [
        "Transpiration is the active pumping of liquid water droplets out of stem bark; 100% occurs through lenticels",
        "Transpiration is the absorption of atmospheric humidity into chloroplasts; 95% occurs through roots",
        "Transpiration is the conversion of sucrose into starch; 50% occurs in seeds and 50% in flowers",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_26",
        "archetype": "26_transpiration_definition_and_cuticular_vs_stomatal",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "26_transpiration_definition_and_cuticular_vs_stomatal",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["transpiration_definition_error", "stomatal_vs_cuticular_ratio_misunderstanding"],
        "hints": [
            "Transpiration specifically refers to the loss of water in the form of water vapour.",
            "Because the cuticle is waxy and waterproof, 90-95% of water escapes through open stomatal pores.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define transpiration as evaporative loss of water vapour from aerial plant organs.\nStep 2: Attribute 90-95% to stomatal transpiration and 5-10% to cuticular transpiration.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define transpiration precisely (water vapour loss).",
            "Step 2: Contrast stomatal (90-95%) vs cuticular (5-10%) proportions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_27_transpiration_environmental_factor_temperature(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    temp_scenario = r.choice(["an increase in ambient temperature from 18 °C to 34 °C", "warm sunny afternoon conditions"])
    prompt = (
        f"How does {temp_scenario} influence the rate of transpiration in a well-watered mesophytic plant?"
    )
    correct = "It significantly increases the rate of transpiration by increasing the kinetic energy of water molecules (accelerating evaporation from mesophyll walls) and lowering relative humidity of surrounding air, steepening the water potential gradient"
    distractors = [
        "It stops transpiration entirely because heat melts the leaf veins into liquid wax",
        "It causes water molecules to freeze solid inside the xylem, preventing any evaporation from mesophyll walls",
        "It converts stomatal guard cells into root hairs that absorb atmospheric ozone",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_27",
        "archetype": "27_transpiration_environmental_factor_temperature",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "27_transpiration_environmental_factor_temperature",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["temperature_transpiration_effect_error", "kinetic_energy_diffusion_gradient_misunderstanding"],
        "hints": [
            "Higher temperatures increase water molecule kinetic energy and evaporation rate.",
            "Warm air can hold more water vapour, lowering relative humidity and steepening the diffusion gradient.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Connect temperature rise to higher water kinetic energy and increased evaporation.\nStep 2: Note steeper water potential gradient between substomatal cavity and air.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the effect of temperature on transpiration rate.",
            "Step 2: Explain physical mechanism (kinetic energy and vapor pressure deficit).",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_28_transpiration_environmental_factor_light_intensity(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When solar irradiance climbs during the morning hours under stable ambient thermal levels, "
        "why does foliar water vapor efflux accelerate?"
    )
    correct = "Photon absorption stimulates proton-extruding ATPases and drives potassium solute loading into aperture boundary cells, lowering osmotic potential and generating hydrostatic wall bowing that dilates stomatal pores"
    distractors = [
        "Irradiance dissolves the protective epicuticular wax plates completely, leaving bare mesophyll exposed",
        "Sunlight induces vascular tracheary elements to contract rhythmically like visceral muscles",
        "Photons accelerate water molecules by converting liquid sap into radioactive gamma rays",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_28",
        "archetype": "28_transpiration_environmental_factor_light_intensity",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "28_transpiration_environmental_factor_light_intensity",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["light_intensity_stomatal_opening_error", "photoreceptor_k_influx_misunderstanding"],
        "hints": [
            "Guard cells open in response to light to allow $CO_2$ in for photosynthesis.",
            "When stomata open, water vapour escapes freely, causing transpiration to rise.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Relate light intensity to guard cell photoreceptor activation.\nStep 2: Note $K^+$ accumulation, osmotic turgor increase, and stomatal opening.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify light as the primary trigger for stomatal opening.",
            "Step 2: Relate stomatal opening to accelerated transpirational vapour loss.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_29_transpiration_environmental_factor_wind_air_movement(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When an electric fan is placed in front of a leafy plant under still laboratory conditions, "
        "what immediate effect does moving air (**wind**) have on the rate of transpiration, and by what mechanism?"
    )
    correct = "It increases transpiration rate because moving air sweeps away the still, humid **boundary layer** of water vapour lingering over stomata, steepening the concentration gradient between leaf interior and exterior air"
    distractors = [
        "It decreases transpiration rate because wind blows water molecules backwards through stomata into veins",
        "It has zero effect because water evaporation only depends on moonlight and soil fertility",
        "It causes stomatal guard cells to convert immediately into lignified bark",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_29",
        "archetype": "29_transpiration_environmental_factor_wind_air_movement",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "29_transpiration_environmental_factor_wind_air_movement",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["boundary_layer_removal_mechanism_error", "wind_effect_on_transpiration_confusion"],
        "hints": [
            "In still air, a layer of moist, humid air (boundary layer) accumulates right over the leaf surface.",
            "Wind blows this humid air away, making the air drier and steepening the diffusion gradient.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify boundary layer of still humid air.\nStep 2: Explain wind sweeping boundary layer away, steepening water potential gradient.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the effect of wind on transpiration rate.",
            "Step 2: Explain boundary layer removal and gradient steepening.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_30_transpiration_environmental_factor_relative_humidity(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "If a well-watered plant is enclosed under a sealed, clear plastic bag in a greenhouse, "
        "what happens to the rate of transpiration as **relative humidity** inside the bag approaches 100%?"
    )
    correct = "Transpiration rate decreases dramatically to near zero because the external air becomes saturated with water vapour, flattening the concentration gradient between the sub-stomatal cavity and outside air"
    distractors = [
        "Transpiration rate increases exponentially because humid air sucks water out of roots like a vacuum",
        "The plant switches to absorbing water from the air through its roots while pumping sucrose into the soil",
        "The stomatal guard cells burst open, releasing all plant sap into the plastic bag within seconds",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_30",
        "archetype": "30_transpiration_environmental_factor_relative_humidity",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "30_transpiration_environmental_factor_relative_humidity",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["humidity_transpiration_inverse_relationship_error", "diffusion_gradient_flattening_misconception"],
        "hints": [
            "Water vapour diffuses from high concentration (inside leaf ~100%) to low concentration (outside air).",
            "When outside air is also at 100% humidity, there is no concentration gradient, so net diffusion ceases.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Note that high relative humidity saturates air with water vapour.\nStep 2: Recognize elimination of the water potential gradient between leaf and air.\nStep 3: Confirm dramatic reduction in transpiration. Conclude {correct}.",
        "solution_steps": [
            "Step 1: State the inverse relationship between relative humidity and transpiration rate.",
            "Step 2: Explain flattening of the water potential gradient.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_31_stomata_guard_cell_potassium_ion_turgor_mechanism(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "What is the precise biochemical and osmotic sequence of events that causes stomatal guard cells to **open** at daybreak?"
    )
    correct = "1. Active proton pumping ($H^+$-ATPase) drives $K^+$ ions into guard cells; 2. Water potential inside guard cells becomes more negative; 3. Water enters via osmosis; 4. Turgor pressure rises; 5. Inelastic thick inner walls cause guard cells to bow outwards, opening the pore"
    distractors = [
        "1. Guard cells lose all water; 2. Cells become flaccid; 3. Lignin dissolves; 4. Cells shrink until a hole appears",
        "1. Guard cells divide mitotically; 2. Daughter cells push each other apart; 3. Starch grains explode",
        "1. Nitrogen gas enters through endodermis; 2. Casparian strip melts; 3. Pore is ripped open by wind",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_31",
        "archetype": "31_stomata_guard_cell_potassium_ion_turgor_mechanism",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "31_stomata_guard_cell_potassium_ion_turgor_mechanism",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["potassium_pump_turgor_sequence_error", "guard_cell_osmotic_mechanism_inversion"],
        "hints": [
            "Light stimulates active $K^+$ uptake into guard cells.",
            "Higher solute concentration draws water in by osmosis, swelling guard cells and pulling the pore open.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Active influx of potassium ions ($K^+$) into guard cells.\nStep 2: Osmotic water influx down water potential gradient.\nStep 3: Asymmetric wall expansion (turgid bowing) opening pore. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify $K^+$ ion accumulation as the primary osmotic driver.",
            "Step 2: Follow sequence from ion uptake to turgor-driven outward bowing.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_32_transpiration_rate_comparative_environmental_matrix(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Under which set of combined environmental conditions will a healthy leafy plant exhibit the **highest rate of transpiration**?"
    )
    correct = "**High light intensity**, **high temperature**, **low relative humidity (dry air)**, and **moderate wind breeze**"
    distractors = [
        "**Darkness**, **freezing cold (2 °C)**, **100% relative humidity**, and **stagnant calm air**",
        "**Darkness**, **high humidity**, **cold temperature**, and **stagnant air**",
        "**High humidity (98%)**, **freezing cold**, **low light**, and **gale-force freezing rain**",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_32",
        "archetype": "32_transpiration_rate_comparative_environmental_matrix",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "32_transpiration_rate_comparative_environmental_matrix",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["environmental_factors_matrix_synthesis_error", "transpiration_maximization_conditions_confusion"],
        "hints": [
            "Think about drying laundry on a washing line: clothes dry fastest on a warm, sunny, breezy, dry day.",
            "Transpiration follows the exact same physical evaporation principles.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Synthesize all 4 transpiration drivers: light (stomata open), temperature (high kinetic energy), dry air (steep gradient), wind (boundary layer cleared).\nStep 2: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Evaluate combined environmental drivers.",
            "Step 2: Conclude that warm, bright, dry, windy conditions maximize transpiration.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 33 TO 37: POTOMETER INVESTIGATIONS
# ============================================================================

def builder_33_potometer_apparatus_setup_and_airtight_precautions(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When setting up a **Ganong potometer** to measure the rate of water uptake by a leafy shoot, "
        "what two critical experimental precautions must be executed to ensure valid and accurate results?"
    )
    correct = "1. Cut the leafy stem at a slant under water to prevent air bubbles from entering and blocking the xylem vessels (preventing embolism); 2. Seal all glass joints and rubber bungs with petroleum jelly (Vaseline) to guarantee an airtight system"
    distractors = [
        "1. Boil the leafy stem in hydrochloric acid to remove all stomata; 2. Leave all connections open to air",
        "1. Strip all leaves off the stem so that transpiration stops completely; 2. Fill the capillary tube with cooking oil",
        "1. Place the potometer inside a refrigerator in total darkness; 2. Submerge the entire plant including leaves under water",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_33",
        "archetype": "33_potometer_apparatus_setup_and_airtight_precautions",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "33_potometer_apparatus_setup_and_airtight_precautions",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["potometer_setup_precautions_error", "cutting_underwater_embolism_rationale_misunderstanding"],
        "hints": [
            "Xylem sap is under negative tension; cutting in air would draw air into the tubes (cavitation/embolism).",
            "Petroleum jelly ensures that bubble movement reflects ONLY water absorbed by the plant, not leaks.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Explain cutting under water to maintain continuous water column without air locks.\nStep 2: Explain petroleum jelly application ensuring airtight seal.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify precaution for shoot excision (under water at a slant).",
            "Step 2: Identify precaution for apparatus sealing (petroleum jelly).",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_34_potometer_bubble_distance_transpiration_rate_calculation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    dist_mm = r.choice([20, 25, 30, 40, 50])
    time_mins = r.choice([5, 10])
    rate = dist_mm / time_mins
    rate_str = f"{rate:.1f}".rstrip("0").rstrip(".")
    pot_svg = _build_potometer_svg(seed, dist_mm)
    prompt = (
        f"In a potometer investigation, a learner records that the capillary air bubble travels a distance of "
        f"**{dist_mm} mm** over a measured duration of **{time_mins} minutes**.\n"
        f"Calculate the rate of water uptake by the leafy shoot in mm/min."
    )
    correct = f"{rate_str} mm/min"
    wrong_1 = f"{(dist_mm * time_mins):.0f} mm/min"
    wrong_2 = f"{(dist_mm + time_mins):.0f} mm/min"
    wrong_3 = f"{(time_mins / dist_mm):.2f} mm/min"
    options = [correct, wrong_1, wrong_2, wrong_3]
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": pot_svg,
        "title": "Potometer Investigation",
        "seed": seed,
    }
    return {
        "id": f"ls10_trans_{seed}_34",
        "archetype": "34_potometer_bubble_distance_transpiration_rate_calculation",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "34_potometer_bubble_distance_transpiration_rate_calculation",
        "modality": "quantitative_calculation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["potometer_rate_calculation_error", "distance_over_time_formula_misapplication"],
        "hints": [
            "Formula: Rate = Distance moved (mm) / Time elapsed (minutes).",
            f"Divide the measured bubble distance ({dist_mm} mm) by the elapsed duration ({time_mins} min) to get mm/min.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: State formula: Rate = Distance / Time.\nStep 2: Substitute values: {dist_mm} mm / {time_mins} min.\nStep 3: Conclude Rate = {correct}.",
        "solution_steps": [
            "Step 1: State the rate calculation formula.",
            f"Step 2: Compute {dist_mm} / {time_mins} = {rate_str}.",
            f"Step 3: State final value with correct units ({correct}).",
        ],
    }


def builder_35_potometer_controlled_investigation_fair_testing(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In an experimental inquiry evaluating how aerodynamic airflow influences hydraulic ascent in leafy shoots, "
        "how are the test variables categorized for rigorous experimental validity?"
    )
    correct = "The manipulated condition is airflow velocity; the recorded response is meniscus displacement velocity per unit time; the fixed parameter is total foliar surface area of the excised shoot"
    distractors = [
        "The manipulated condition is water uptake; the recorded response is wind speed; the fixed parameter is none",
        "The manipulated condition is type of glass; the recorded response is barometric pressure; the fixed parameter is air speed",
        "The manipulated condition is soil pH; the recorded response is chloroplast DNA; the fixed parameter is electric current",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_35",
        "archetype": "35_potometer_controlled_investigation_fair_testing",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "35_potometer_controlled_investigation_fair_testing",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["potometer_variables_identification_error", "independent_vs_dependent_inversion"],
        "hints": [
            "Independent = The factor deliberately altered by the investigator.",
            "Dependent = The factor measured as the outcome (water uptake rate).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify manipulated condition (airflow velocity).\nStep 2: Identify recorded response (meniscus displacement velocity per unit time).\nStep 3: Identify fixed parameter (foliar surface area of excised shoot). Confirm: {correct}.",
        "solution_steps": [
            "Step 1: Identify independent and dependent variables.",
            "Step 2: List essential controlled variables for fair testing.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_36_weight_potometer_evaporative_water_loss_measurement(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a **weight potometer** investigation, a rooted plant in a beaker of water is placed on a sensitive digital balance. "
        "Why is a thin layer of cooking oil poured on top of the water in the flask, and what does the loss in mass over 24 hours represent?"
    )
    correct = "The oil layer prevents direct evaporative water loss from the water surface into the air, ensuring that the measured loss in mass is due solely to transpirational water loss through the plant leaves"
    distractors = [
        "The oil layer acts as a fertilizer that feeds the plant lipids to accelerate leaf growth",
        "The oil layer dissolves the glass beaker so that the balance can weigh the roots directly",
        "The oil layer reflects sunlight to prevent the balance from overheating",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_36",
        "archetype": "36_weight_potometer_evaporative_water_loss_measurement",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "36_weight_potometer_evaporative_water_loss_measurement",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["weight_potometer_oil_layer_purpose_error", "gravimetric_transpiration_measurement_misunderstanding"],
        "hints": [
            "Without the oil layer, water would evaporate directly from the flask opening.",
            "The oil seals the liquid surface, so mass loss = transpiration only.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify oil layer function: preventing direct evaporation from flask.\nStep 2: Conclude mass loss directly measures transpirational water loss.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the purpose of the oil layer.",
            "Step 2: Explain gravimetric transpiration measurement.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "On an extremely hot, windy summer afternoon, a herbaceous garden plant begins to droop and **wilt**. "
        "What physiological cellular state causes wilting, and why can temporary wilting be considered an adaptive emergency response?"
    )
    correct = "Wilting occurs when the rate of transpirational water loss exceeds the rate of root water absorption, causing parenchyma cells to lose turgor pressure and become flaccid; the resulting leaf drooping reduces exposed surface area to solar rays, slowing further water loss"
    distractors = [
        "Wilting occurs when xylem vessels fill with solid lignin crystals that snap the petiole permanently and block sap",
        "Wilting occurs when phloem cells divide mitotically and consume all the water in the root cap",
        "Wilting occurs because the plant has permanently died and can never recover even if watered",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_37",
        "archetype": "37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["wilting_cause_turgor_loss_error", "temporary_wilting_adaptive_response_confusion"],
        "hints": [
            "Herbaceous stems rely on turgid parenchyma cells for hydrostatic support (no secondary wood).",
            "When transpiration > absorption, cells lose turgidity and droop.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define wilting condition (transpiration rate > absorption rate).\nStep 2: Relate to loss of vacuolar turgor pressure and drooping.\nStep 3: Note protective reduction in solar exposure. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Explain cellular cause of wilting (turgor loss in parenchyma).",
            "Step 2: Describe ecological benefit of reduced surface exposure.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 38 TO 42: WATER UPTAKE PATHWAYS, FORCES & GUTTATION
# ============================================================================

def builder_38_water_uptake_pathways_apoplast_symplast_vacuolar(seed: int, mode: str = "practice") -> Dict[str, Any]:
    path_svg = _build_pathways_svg(seed)
    prompt = (
        "Observe the diagram illustrating water movement pathways from root hair to xylem vessels across the root cortex. "
        "Which option correctly differentiates the **apoplastic pathway** from the **symplastic pathway**?"
    )
    correct = "The **apoplastic pathway** moves water through non-living porous cell walls and intercellular spaces (blocked at the Casparian strip), whereas the **symplastic pathway** moves water through living cytoplasm interconnected by plasmodesmata"
    distractors = [
        "The apoplastic pathway moves water through living mitochondria, whereas the symplastic pathway moves water through dead xylem only",
        "The apoplastic pathway is active transport requiring ATP, whereas the symplastic pathway is passive wind propulsion",
        "Both pathways are completely identical and refer to water evaporating out of root hairs into the soil",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": path_svg,
        "title": "Apoplast and Symplast Pathways",
        "seed": seed,
    }
    return {
        "id": f"ls10_trans_{seed}_38",
        "archetype": "38_water_uptake_pathways_apoplast_symplast_vacuolar",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "38_water_uptake_pathways_apoplast_symplast_vacuolar",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["apoplast_vs_symplast_pathway_error", "casparian_strip_checkpoint_confusion"],
        "hints": [
            "Apoplast = A (Around/Along walls), non-living route.",
            "Symplast = S (Shared cytoplasm via plasmodesmata), living route.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define apoplast (cell wall/intercellular continuum).\nStep 2: Define symplast (cytoplasmic continuum via plasmodesmata).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Distinguish apoplast and symplast anatomical routes.",
            "Step 2: Highlight Casparian strip diversion point.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_39_root_pressure_active_mineral_pumping_osmosis(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When a decapitated stem of a well-watered herbaceous plant exudes sap from the cut stump, "
        "what physiological force is responsible, and how is it generated in the roots?"
    )
    correct = "**Root pressure**: endodermal cells actively pump mineral ions into root xylem vessels using ATP, lowering the xylem water potential and drawing water inward by osmosis, generating positive hydrostatic pressure that pushes sap upwards"
    distractors = [
        "**Transpiration pull**: overhead wind sucks sap out of the severed stump through vacuum tubes",
        "**Capillarity**: water molecules repel each other so violently that they burst out of the cut stump",
        "**Gravity**: atmospheric air pressure forces the stem to squeeze all water out into the garden",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_39",
        "archetype": "39_root_pressure_active_mineral_pumping_osmosis",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "39_root_pressure_active_mineral_pumping_osmosis",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["root_pressure_active_mechanism_error", "positive_vs_negative_pressure_confusion"],
        "hints": [
            "Notice that there are NO leaves on the cut stump, so transpiration pull CANNOT be responsible.",
            "Active mineral accumulation in xylem creates positive hydrostatic push from below.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify root pressure as positive push generated in roots.\nStep 2: Explain active solute pumping creating osmotic influx into stele xylem.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify root pressure in bleeding cut stumps.",
            "Step 2: Detail active ion transport and osmotic water movement.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_40_guttation_hydathodes_vs_dew_condensation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    gut_svg = _build_guttation_svg(seed)
    prompt = (
        "Observe the diagram showing droplets of liquid water exuded along the serrated margins of plant leaves at dawn. "
        "What biological process is this, through which structures does it occur, and how does it differ fundamentally from atmospheric **dew**?"
    )
    correct = "This is **guttation**, the exudation of liquid xylem sap through specialized pore structures called **hydathodes** caused by high root pressure under humid conditions; whereas **dew** is purely atmospheric water vapour condensing directly onto cold leaf surfaces"
    distractors = [
        "This is transpiration; water evaporates out of stomata as ice crystals that melt into puddles",
        "This is translocation; phloem sieve tubes rupture and dump pure sugar onto the leaf margin to feed insects",
        "This is guttation, which is 100% identical to dew and has no connection to root pressure or hydathodes",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": gut_svg,
        "title": "Guttation at Leaf Hydathodes",
        "seed": seed,
    }
    return {
        "id": f"ls10_trans_{seed}_40",
        "archetype": "40_guttation_hydathodes_vs_dew_condensation",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "40_guttation_hydathodes_vs_dew_condensation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["guttation_vs_dew_confusion", "hydathodes_pore_identity_error"],
        "hints": [
            "Guttation = droplets pushed out from INSIDE the plant via vein endings (hydathodes).",
            "Dew = condensation from OUTSIDE air onto cold surfaces.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify guttation via leaf margin hydathodes driven by root pressure.\nStep 2: Contrast internal biological guttation sap with external physical atmospheric dew condensation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define guttation and identify hydathodes.",
            "Step 2: Distinguish guttation from atmospheric dew.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_41_capillarity_adhesion_cohesion_in_xylem_vessels(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Within narrow xylem vessels and tracheids, **capillarity** assists the upward movement of water. "
        "Which two physical properties of water molecules account for capillarity in xylem tubes?"
    )
    correct = "**Adhesion** (attractive hydrogen bonding between water molecules and hydrophilic xylem cellulose/lignin walls) and **cohesion** (attractive hydrogen bonding between adjacent water molecules themselves)"
    distractors = [
        "**Magnetic repulsion** between water ions and copper deposits in bark, combined with gravity acceleration",
        "**Covalent bonding** between liquid water and gaseous oxygen bubbles, combined with nuclear fusion",
        "**Suberin dissolution** in phloem, combined with active peristaltic pumping by companion cells",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_41",
        "archetype": "41_capillarity_adhesion_cohesion_in_xylem_vessels",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "41_capillarity_adhesion_cohesion_in_xylem_vessels",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["adhesion_vs_cohesion_definitions_error", "capillarity_physical_basis_misunderstanding"],
        "hints": [
            "Adhesion = water sticking to xylem walls (Adhere = stick to other things).",
            "Cohesion = water sticking to water (Co = together with each other).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define adhesion (water-to-wall hydrogen bonding).\nStep 2: Define cohesion (water-to-water hydrogen bonding).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Distinguish adhesion and cohesion.",
            "Step 2: Explain role in capillary meniscus elevation in narrow xylem conduits.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_42_transpiration_pull_dixon_joly_cohesion_tension_theory(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In tall trees (such as redwoods and yellowwoods reaching up to 100 metres in height), "
        "what is the primary physical force responsible for lifting massive volumes of water from soil to canopy, "
        "as explained by the **Cohesion-Tension Theory** (Dixon & Joly)?"
    )
    correct = "**Transpiration pull**: solar evaporation of water from mesophyll cell walls generates a steep negative hydrostatic pressure (suction tension) that pulls a continuous, unbroken column of water upwards through xylem conduits held together by cohesive hydrogen bonds"
    distractors = [
        "**Root pressure**: root cells pump water with over 50 atmospheres of positive hydraulic pressure",
        "**Atmospheric barometric push**: air pressure pushes water up open stem bark tubes like a straw",
        "**Active transport by xylem cells**: living vessel elements actively pump water molecules up cell walls using ATP",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_42",
        "archetype": "42_transpiration_pull_dixon_joly_cohesion_tension_theory",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "42_transpiration_pull_dixon_joly_cohesion_tension_theory",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cohesion_tension_theory_principles_error", "transpiration_pull_magnitude_misunderstanding"],
        "hints": [
            "Root pressure can only lift water a few metres; transpiration pull lifts water up to 100+ metres.",
            "The driving force is solar evaporation at the leaves creating negative tension.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Cohesion-Tension theory as the primary mechanism for sap ascent in tall trees.\nStep 2: Connect mesophyll evaporation to negative hydrostatic tension and cohesive water columns.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify transpiration pull as the dominant upward force.",
            "Step 2: Explain negative tension and unbroken cohesive water columns.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 43 TO 45: PHLOEM TRANSLOCATION & XEROPHYTIC ADAPTATIONS
# ============================================================================

def builder_43_phloem_translocation_mass_flow_source_to_sink(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "According to the **Münch Mass Flow (Pressure Flow) Hypothesis**, how is manufactured sucrose translocated "
        "through the phloem from a **source** (mature leaf) to a **sink** (growing fruit or root storage organ)?"
    )
    correct = "Sucrose is actively loaded into sieve tubes at the source, drawing water in by osmosis and generating high hydrostatic pressure; at the sink, sucrose is actively unloaded, water exits, generating lower pressure; this turgor gradient drives bulk mass flow of sap"
    distractors = [
        "Sucrose molecules are pulled up into the clouds by solar wind and rain down onto tree roots",
        "Phloem sieve tubes contract rhythmically like human intestines using peristaltic smooth muscle fibres in bark",
        "Sucrose turns into gaseous carbon dioxide that floats freely through dead xylem vessels",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_43",
        "archetype": "43_phloem_translocation_mass_flow_source_to_sink",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "43_phloem_translocation_mass_flow_source_to_sink",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["mass_flow_hypothesis_mechanism_error", "source_sink_turgor_gradient_misunderstanding"],
        "hints": [
            "Source = high sucrose loading -> water enters -> high turgor pressure.",
            "Sink = sucrose unloading -> water leaves -> low turgor pressure.",
            "Sap flows down this hydrostatic pressure gradient.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Define source (producer) and sink (consumer/storage).\nStep 2: Explain osmotic pressure gradient driving bulk flow through phloem sieve tubes.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe active sucrose loading at source and unloading at sink.",
            "Step 2: Explain hydrostatic pressure gradient driving mass flow.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_44_xerophytic_structural_adaptations_reduced_transpiration(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Flora thriving in extremely dry biomes (such as arid succulent Karoo habitats) possess specialized histological traits. "
        "Which combination of adaptations minimizes desiccation?"
    )
    correct = "Heavy epidermal cutin deposits, stomatal apertures secluded within stomatal pits lined with micro-foliar trichomes, microphyllous or spine-modified foliage, and extensive mucilaginous water-retaining medullary parenchyma"
    distractors = [
        "Broad thin foliar blades, apertures restricted entirely to the upper sun-exposed surface, and completely absent cuticles",
        "Open hollow air chambers (aerenchyma) with thin non-lignified walls to absorb sudden flash floods",
        "Lacking root systems and possessing continuous open pores that absorb atmospheric dust",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_44",
        "archetype": "44_xerophytic_structural_adaptations_reduced_transpiration",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "44_xerophytic_structural_adaptations_reduced_transpiration",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["xerophytic_adaptations_error", "sunken_stomata_crypt_rationale_misunderstanding"],
        "hints": [
            "Xerophytes must conserve every drop of water.",
            "Sunken stomata and hairs trap humid boundary air, reducing transpirational gradients.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify xerophytic adaptations (thick cuticle, sunken stomata, trichomes, spine reduction, succulence).\nStep 2: Relate each to boundary layer trapping and surface area reduction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: List key xerophytic leaf specializations.",
            "Step 2: Explain how each structural modification mitigates transpirational loss.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_45_hydrophytic_vs_xerophytic_anatomical_comparison(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "How does the internal anatomy of a **hydrophyte** (aquatic plant like a water lily) contrast sharply with that of a **xerophyte**?"
    )
    correct = "Hydrophytes feature thin or absent cuticles, extensive **aerenchyma** for buoyancy and aeration, stomata restricted to the upper epidermis, and poorly developed xylem; whereas xerophytes feature thick cuticles, sunken lower stomata, and robust lignified xylem"
    distractors = [
        "Hydrophytes feature massive woody bark with 50 annual rings, while xerophytes float on rivers using air bubbles",
        "Hydrophytes lack leaves completely, while xerophytes lack roots and grow as floating moss",
        "Both plant groups have identical internal anatomy and differ only in flower color",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_45",
        "archetype": "45_hydrophytic_vs_xerophytic_anatomical_comparison",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "45_hydrophytic_vs_xerophytic_anatomical_comparison",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["hydrophyte_vs_xerophyte_anatomy_error", "floating_leaf_stomatal_position_misunderstanding"],
        "hints": [
            "Water lilies have stomata on the UPPER surface (since the lower surface is in water!).",
            "Hydrophytes have reduced xylem because water is abundant, but need aerenchyma to float.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Contrast hydrophyte adaptations (aerenchyma, upper stomata, reduced xylem) with xerophytes (thick cuticle, sunken lower stomata, heavy xylem).\nStep 2: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Compare anatomical features of aquatic vs arid plants.",
            "Step 2: Explain functional rationale for stomatal positioning and vascular development.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 46 TO 48: PRACTICAL LABS & CLASSIC EXPERIMENTS
# ============================================================================

def builder_46_practical_investigation_cobalt_chloride_paper_leaf_surfaces(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a classic biology practical, strips of dry **blue cobalt chloride paper** are strapped using clear glass slides and tape "
        "to both the upper and lower surfaces of a living dicot leaf. What colour change occurs, and on which surface does the change happen first?"
    )
    correct = "Cobalt chloride paper changes from **blue to pink** in the presence of moisture; the paper on the **lower epidermis** turns pink much faster because the lower surface has a significantly higher density of stomata releasing water vapour"
    distractors = [
        "The paper turns from pink to blue on the upper surface only because sunlight destroys cobalt atoms",
        "The paper turns bright green on both surfaces at the exact same instant because chlorophyll bleeds through glass",
        "The paper catches fire spontaneously on the lower surface due to high transpiration friction",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_46",
        "archetype": "46_practical_investigation_cobalt_chloride_paper_leaf_surfaces",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "46_practical_investigation_cobalt_chloride_paper_leaf_surfaces",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["cobalt_chloride_color_transition_error", "upper_vs_lower_stomatal_transpiration_confusion"],
        "hints": [
            "Cobalt chloride test: Dry = Blue, Hydrated/Wet = Pink.",
            "Lower surface has more stomata -> more water vapour released -> turns pink first.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: State cobalt chloride color change (dry blue -> hydrated pink).\nStep 2: Relate faster transition on lower surface to higher stomatal frequency.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify chemical color change of cobalt chloride paper.",
            "Step 2: Explain differential timing based on stomatal distribution.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_47_practical_investigation_celery_eosin_dye_xylem_tracing(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "A freshly cut leafy stalk of celery (*Apium graveolens*) is stood upright in a beaker containing **red eosin dye** solution for 4 hours. "
        "When cross-sections of the stalk and leaf veins are examined, which tissue is stained bright red, and what fundamental principle does this demonstrate?"
    )
    correct = "Only the **xylem vessels** in the vascular bundles are stained bright red, demonstrating that water and dissolved mineral solutes are transported upwards through non-living xylem conduits driven by transpiration pull"
    distractors = [
        "Only the phloem companion cells are stained red, demonstrating that dye is converted into sucrose",
        "The entire stalk turns uniformly red including the epidermis, demonstrating that plants lack vascular bundles",
        "Only the outer waxy cuticle is stained red, demonstrating that water travels up the exterior of stems",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_47",
        "archetype": "47_practical_investigation_celery_eosin_dye_xylem_tracing",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "47_practical_investigation_celery_eosin_dye_xylem_tracing",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["eosin_dye_tracing_tissue_error", "xylem_specific_conduction_misunderstanding"],
        "hints": [
            "Eosin dye dissolves in water and travels wherever water flows.",
            "It selectively stains xylem vessels because xylem conducts the transpiration stream.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify xylem vessels as the selectively stained tissue in the vascular bundle.\nStep 2: Deduce upward water conduction via transpiration pull.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify xylem staining in celery cross-section.",
            "Step 2: Relate to upward transport of water and solutes.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_48_bark_ringing_girdling_experiment_phloem_swelling(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a classic **ringing (girdling)** experiment, a complete ring of bark (including the phloem and cork cambium) "
        "is stripped from the trunk of a woody tree, leaving the deeper central wood (xylem) completely intact. "
        "What observable swelling develops over the following months, and what happens to the tree long-term?"
    )
    correct = "A distinct swelling develops immediately **above the ring** due to the accumulation of downwards-translocated sucrose blocked by phloem removal; long-term, the roots eventually starve and die, followed by the death of the entire tree"
    distractors = [
        "A swelling develops below the ring because water cannot travel up to the leaves",
        "The tree immediately explodes due to excess pressure in the pith",
        "The tree experiences no effect because sugars are transported through intercellular air spaces in the bark",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_48",
        "archetype": "48_bark_ringing_girdling_experiment_phloem_swelling",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "48_bark_ringing_girdling_experiment_phloem_swelling",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["ringing_experiment_swelling_location_error", "phloem_downward_transport_blockage_confusion"],
        "hints": [
            "Leaves produce sucrose and export it downwards towards roots through outer phloem.",
            "When the ring of phloem is removed, sugars pile up ABOVE the ring, causing cells to divide and swell.",
            "Roots eventually starve of carbohydrates and die.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify tissue removed in girdling (phloem in bark).\nStep 2: Relate sugar accumulation above incision to downward translocation blockage.\nStep 3: Explain root starvation and tree death. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Explain girdling and phloem interruption.",
            "Step 2: Describe sugar accumulation and swelling above the cut.",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 49 TO 50: CAPSTONE SYNTHESIS & DIAGNOSTIC AUTOPSY
# ============================================================================

def builder_49_capstone_integrated_water_transport_soil_to_atmosphere(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Trace the complete integrated pathway of a single water molecule from its entry in soil solution to its exit into the atmosphere. "
        "Which option correctly outlines the continuous anatomical and physiological journey?"
    )
    correct = "Soil water → Root hair osmosis → Cortex parenchyma (apoplast/symplast) → Endodermis Casparian checkpoint (forced symplast) → Root xylem → Stem xylem vessels (cohesion-tension stream) → Leaf petiole & vein xylem → Mesophyll cell wall evaporation → Sub-stomatal cavity → Stomatal pore diffusion into atmosphere"
    distractors = [
        "Soil water → Leaf cuticle → Stem pith → Endodermis → Companion cells → Phloem sieve tubes → Root hair excretion back into soil",
        "Soil water → Hydathodes → Chloroplasts → Pericycle → Cork cambium → Guttation into atmosphere",
        "Atmospheric water → Stomata → Spongy mesophyll → Stem cortex → Root cap excretion into bedrock",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_49",
        "archetype": "49_capstone_integrated_water_transport_soil_to_atmosphere",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "49_capstone_integrated_water_transport_soil_to_atmosphere",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["integrated_transport_pathway_error", "soil_to_atmosphere_continuity_inversion"],
        "hints": [
            "Begin in the soil solution and trace absorption through the root epidermis and cortex toward the vascular cylinder.",
            "Remember that the Casparian strip forces water into the symplast before it enters xylem vessels for upward cohesion-tension transport.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Follow water uptake in root.\nStep 2: Follow ascent in stem xylem via cohesion-tension.\nStep 3: Follow transpirational exit through leaf mesophyll and stomata. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Trace root absorption and endodermal filtration.",
            "Step 2: Trace xylem ascent.",
            f"Step 3: Trace stomatal transpirational efflux ({correct}).",
        ],
    }


def builder_50_diagnostic_misconception_autopsy_plant_transport(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In a nationwide diagnostic autopsy of Life Sciences exam responses, examiners identified the four most prevalent learner misconceptions "
        "regarding plant support and transport systems. Which statement scientifically repairs one of these critical misconceptions?"
    )
    correct = "A potometer measures the **rate of water uptake**, which is slightly greater than the actual rate of transpiration because a small fraction of absorbed water (~1-2%) is retained for cellular turgidity and utilized in photosynthesis"
    distractors = [
        "Guttation is identical to dew condensation and is caused by solar radiation evaporating water off root hairs",
        "Phloem sieve tubes are dead hollow conduits that pump liquid wood upward under negative pressure",
        "The Casparian strip is a permeable net of cellulose that allows mineral ions to bypass plasma membranes freely",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_50",
        "archetype": "50_diagnostic_misconception_autopsy_plant_transport",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "50_diagnostic_misconception_autopsy_plant_transport",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["potometer_uptake_vs_transpiration_distinction_error", "plant_transport_diagnostic_autopsy_repair"],
        "hints": [
            "Crucial exam distinction: Potometer measures water UPTAKE, not transpiration directly.",
            "Water uptake ≈ transpiration, but not 100% equal because ~1-2% of water is used in cells for growth, turgor, and photosynthesis.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Evaluate common student misconceptions.\nStep 2: Distinguish water uptake from transpiration rate.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify prevalence of uptake vs transpiration confusion.",
            "Step 2: Explain why water uptake exceeds transpiration by ~1-2%.",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# EXPORT DICTIONARY
# ============================================================================

BUILDERS_26_50 = {
    "26_transpiration_definition_and_cuticular_vs_stomatal": builder_26_transpiration_definition_and_cuticular_vs_stomatal,
    "27_transpiration_environmental_factor_temperature": builder_27_transpiration_environmental_factor_temperature,
    "28_transpiration_environmental_factor_light_intensity": builder_28_transpiration_environmental_factor_light_intensity,
    "29_transpiration_environmental_factor_wind_air_movement": builder_29_transpiration_environmental_factor_wind_air_movement,
    "30_transpiration_environmental_factor_relative_humidity": builder_30_transpiration_environmental_factor_relative_humidity,
    "31_stomata_guard_cell_potassium_ion_turgor_mechanism": builder_31_stomata_guard_cell_potassium_ion_turgor_mechanism,
    "32_transpiration_rate_comparative_environmental_matrix": builder_32_transpiration_rate_comparative_environmental_matrix,
    "33_potometer_apparatus_setup_and_airtight_precautions": builder_33_potometer_apparatus_setup_and_airtight_precautions,
    "34_potometer_bubble_distance_transpiration_rate_calculation": builder_34_potometer_bubble_distance_transpiration_rate_calculation,
    "35_potometer_controlled_investigation_fair_testing": builder_35_potometer_controlled_investigation_fair_testing,
    "36_weight_potometer_evaporative_water_loss_measurement": builder_36_weight_potometer_evaporative_water_loss_measurement,
    "37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems": builder_37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems,
    "38_water_uptake_pathways_apoplast_symplast_vacuolar": builder_38_water_uptake_pathways_apoplast_symplast_vacuolar,
    "39_root_pressure_active_mineral_pumping_osmosis": builder_39_root_pressure_active_mineral_pumping_osmosis,
    "40_guttation_hydathodes_vs_dew_condensation": builder_40_guttation_hydathodes_vs_dew_condensation,
    "41_capillarity_adhesion_cohesion_in_xylem_vessels": builder_41_capillarity_adhesion_cohesion_in_xylem_vessels,
    "42_transpiration_pull_dixon_joly_cohesion_tension_theory": builder_42_transpiration_pull_dixon_joly_cohesion_tension_theory,
    "43_phloem_translocation_mass_flow_source_to_sink": builder_43_phloem_translocation_mass_flow_source_to_sink,
    "44_xerophytic_structural_adaptations_reduced_transpiration": builder_44_xerophytic_structural_adaptations_reduced_transpiration,
    "45_hydrophytic_vs_xerophytic_anatomical_comparison": builder_45_hydrophytic_vs_xerophytic_anatomical_comparison,
    "46_practical_investigation_cobalt_chloride_paper_leaf_surfaces": builder_46_practical_investigation_cobalt_chloride_paper_leaf_surfaces,
    "47_practical_investigation_celery_eosin_dye_xylem_tracing": builder_47_practical_investigation_celery_eosin_dye_xylem_tracing,
    "48_bark_ringing_girdling_experiment_phloem_swelling": builder_48_bark_ringing_girdling_experiment_phloem_swelling,
    "49_capstone_integrated_water_transport_soil_to_atmosphere": builder_49_capstone_integrated_water_transport_soil_to_atmosphere,
    "50_diagnostic_misconception_autopsy_plant_transport": builder_50_diagnostic_misconception_autopsy_plant_transport,
}

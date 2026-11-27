"""Grade 10 Life Sciences Term 2: Support and Transport Systems in Plants Archetypes 01 to 25.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 2/04. Support and transport systems in plants.md
- Subskills 01-14: Campbell Curated Plates (plant_leaf master plate with calibrated pins)
  Satisfies topic_diagram_policy_manifest.json requirement (min 12 curated plates).
- Subskills 15-25: Root & Stem Anatomy, Casparian Strip, Secondary Growth & Dendrochronology
- Zero LLM calls, 100% deterministic SymPy/Python logic.
"""

from __future__ import annotations

import json
import math
from pathlib import Path
import random
from typing import Any, Dict, List, Optional, Tuple

LEAF_DATA_PATH = Path(__file__).resolve().parent.parent.parent / "data" / "diagram_anchors" / "plant_leaf.json"
try:
    with open(LEAF_DATA_PATH, "r", encoding="utf-8") as f:
        LEAF_DATA = json.load(f)
except Exception:
    LEAF_DATA = {"master": "plant_leaf", "anchors": {}}


def _make_ref(seed: int, key: str, idx: int) -> str:
    r = random.Random(seed + idx * 7919)
    return f"pin_leaf_{key}_{r.randint(1000, 9999)}"


def _build_leaf_curated_diagram_spec(seed: int, target_key: str, subskill: str) -> Tuple[Dict[str, Any], str, Dict[str, Any]]:
    """Builds a Campbell curated plate diagram_spec referencing plant_leaf with isolated pins."""
    r = random.Random(seed)
    anchors = LEAF_DATA.get("anchors", {})
    allowed_keys = list(anchors.keys())

    other_keys = [k for k in allowed_keys if k != target_key]
    r.shuffle(other_keys)
    selected_keys = [target_key] + other_keys[:3]
    r.shuffle(selected_keys)

    pin_letters = ["A", "B", "C", "D"]
    pins_payload = []
    target_pin = "A"

    for idx, k in enumerate(selected_keys):
        letter = pin_letters[idx]
        ref = _make_ref(seed, k, idx)
        pins_payload.append({
            "pin": letter,
            "anchor": anchors[k]["anchor"],
            "default_box": anchors[k]["default_box"],
            "side": anchors[k]["side"],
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

    diag_payload = {
        "diagram_role": "identify",
        "image_type": "plant_leaf",
        "master": "plant_leaf",
        "view": "dicotyledonous_leaf_transverse_section",
        "viewBox": "0 0 600 480",
        "grade_mask": "g10",
        "pins": pins_payload,
        "landmarks": landmarks,
        "target_pin": target_pin,
        "target_key": target_key,
        "seed": seed,
    }
    return diag_payload, target_pin, anchors.get(target_key, {})


def _build_stem_ring_svg(seed: int) -> str:
    """Generates an inline vector SVG representing open vascular bundles in a dicot stem ring."""
    r = random.Random(seed)
    cx, cy, r_ring = 180, 125, 70
    bundle_elements = []
    for i in range(8):
        angle = (2 * math.pi / 8) * i
        bx = cx + r_ring * math.cos(angle)
        by = cy + r_ring * math.sin(angle)
        bundle_elements.append(
            f'<ellipse cx="{bx:.1f}" cy="{by:.1f}" rx="14" ry="8" transform="rotate({math.degrees(angle):.1f} {bx:.1f} {by:.1f})" '
            f'fill="#0284C7" stroke="#38BDF8" stroke-width="1.5"/>'
        )
    return (
        f'<svg viewBox="0 0 360 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Dicot Stem: Open Vascular Bundles in a Ring [Seed {seed % 1000}]</text>'
        f'<circle cx="{cx}" cy="{cy}" r="105" fill="#1E293B" stroke="#64748B" stroke-width="2.5"/>'
        f'<circle cx="{cx}" cy="{cy}" r="45" fill="#0F172A" stroke="#475569" stroke-width="1.5"/>'
        f'{"".join(bundle_elements)}'
        f'<text x="{cx}" y="{cy+4}" fill="#94A3B8" font-size="10" text-anchor="middle">Central Pith</text>'
        f'<text x="{cx}" y="240" fill="#CBD5E1" font-size="10" text-anchor="middle">Vascular Bundles arranged in a Peripheral Ring</text>'
        f'</svg>'
    )


def _build_annual_rings_svg(seed: int) -> str:
    """Generates an inline vector SVG representing secondary thickening annual growth rings in a woody trunk."""
    r = random.Random(seed)
    cx, cy = 180, 125
    return (
        f'<svg viewBox="0 0 360 250" width="100%" height="230" xmlns="http://www.w3.org/2000/svg" style="background:#0F172A;border-radius:8px;">'
        f'<text x="180" y="20" fill="#38BDF8" font-size="12" font-weight="bold" text-anchor="middle">Woody Trunk: Annual Growth Rings [Seed {seed % 1000}]</text>'
        f'<circle cx="{cx}" cy="{cy}" r="105" fill="#78350F" stroke="#92400E" stroke-width="4"/>'  # Bark & Cork
        f'<circle cx="{cx}" cy="{cy}" r="92" fill="#B45309" stroke="#D97706" stroke-width="2"/>'   # Secondary Phloem
        f'<circle cx="{cx}" cy="{cy}" r="88" fill="none" stroke="#F59E0B" stroke-width="2" stroke-dasharray="3,3"/>' # Vascular Cambium
        f'<circle cx="{cx}" cy="{cy}" r="75" fill="none" stroke="#FDE68A" stroke-width="1.5"/>'  # Year 3 Ring
        f'<circle cx="{cx}" cy="{cy}" r="55" fill="none" stroke="#FDE68A" stroke-width="1.5"/>'  # Year 2 Ring
        f'<circle cx="{cx}" cy="{cy}" r="35" fill="none" stroke="#FDE68A" stroke-width="1.5"/>'  # Year 1 Ring
        f'<circle cx="{cx}" cy="{cy}" r="15" fill="#451A03" stroke="#78350F" stroke-width="1.5"/>' # Primary Pith
        f'<text x="{cx}" y="240" fill="#CBD5E1" font-size="10" text-anchor="middle">Secondary Xylem Rings (Wood) + Cambium + Bark</text>'
        f'</svg>'
    )


# ============================================================================
# SUBSKILLS 01 TO 14: CAMPBELL CURATED PLATES (plant_leaf)
# ============================================================================

def builder_01_leaf_anatomy_waxy_cuticle_desiccation_barrier(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "waxy_cuticle", "01_leaf_anatomy_waxy_cuticle_desiccation_barrier")
    prompt = (
        f"In the anatomical transverse cross-section of the dicotyledonous leaf plate, examine **Structure {target_pin}** "
        f"located on the outermost adaxial boundary. What is this structure, and how does its biochemical composition prevent excessive water loss?"
    )
    correct = f"Structure {target_pin} is the **waxy cuticle**, composed of hydrophobic cutin and waxes that form an impermeable physical barrier to minimize cuticular transpiration"
    distractors = [
        f"Structure {target_pin} is the spongy mesophyll, composed of air chambers that pump nitrogen gas into veins",
        f"Structure {target_pin} is the xylem vessel, composed of open perforated end plates that absorb rainfall",
        f"Structure {target_pin} is the phloem sieve tube, composed of living companion cells that secrete nectar",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_01",
        "archetype": "01_leaf_anatomy_waxy_cuticle_desiccation_barrier",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "01_leaf_anatomy_waxy_cuticle_desiccation_barrier",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["cuticle_identification_error", "cutin_hydrophobic_barrier_misunderstanding"],
        "hints": [
            f"Locate Pin {target_pin} at the very top surface of the leaf.",
            "This thin, clear waxy layer covers the epidermal cells and repels water.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as the outermost non-cellular waxy cuticle.\nStep 2: Note cutin composition preventing desiccation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as the waxy cuticle.",
            "Step 2: Relate hydrophobic cutin to water loss prevention.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_02_leaf_anatomy_upper_epidermis_light_transmission(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "upper_epidermis", "02_leaf_anatomy_upper_epidermis_light_transmission")
    prompt = (
        f"Refer to the anatomical transverse section of the leaf. Identify **Structure {target_pin}** "
        f"situated directly beneath the waxy cuticle. Why are these cells transparent and devoid of chloroplasts?"
    )
    correct = f"Structure {target_pin} is the **upper epidermis**; its cells are tightly packed, transparent, and lack chloroplasts to allow maximum transmission of radiant sunlight to the underlying photosynthetic palisade mesophyll"
    distractors = [
        f"Structure {target_pin} is the vascular bundle sheath; its cells lack chloroplasts because they exclusively transport sucrose",
        f"Structure {target_pin} is the lower stomatal pore; it lacks chloroplasts because it only opens during midnight thunderstorms",
        f"Structure {target_pin} is the pericycle; its cells lack chloroplasts because they produce lateral branch roots",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_02",
        "archetype": "02_leaf_anatomy_upper_epidermis_light_transmission",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "02_leaf_anatomy_upper_epidermis_light_transmission",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["upper_epidermis_transparency_error", "epidermal_chloroplast_absence_misconception"],
        "hints": [
            f"Pin {target_pin} indicates the single row of barrel-shaped cells beneath the cuticle.",
            "Ordinary epidermal cells lack chloroplasts so light can pass freely to the palisade layer below.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as upper epidermis.\nStep 2: Explain structural adaptation: transparent monolayer maximizing sunlight penetration.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as the upper epidermis.",
            "Step 2: Relate absence of chloroplasts to sunlight transmission.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_03_leaf_anatomy_palisade_mesophyll_chlorenchyma(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "palisade_mesophyll", "03_leaf_anatomy_palisade_mesophyll_chlorenchyma")
    prompt = (
        f"Examine **Structure {target_pin}** in the leaf anatomical cross-section plate. "
        f"What structural and cytological specializations make this tissue layer the primary site of photosynthesis?"
    )
    correct = f"Structure {target_pin} is the **palisade mesophyll**; it consists of vertically elongated, tightly packed columnar cells containing the highest density of chloroplasts positioned perpendicular to incoming solar rays"
    distractors = [
        f"Structure {target_pin} is the spongy mesophyll; it contains no chloroplasts and consists of dead hollow tubes",
        f"Structure {target_pin} is the waxy cuticle; it contains active mitotic nuclei that divide to produce floral buds",
        f"Structure {target_pin} is the lower epidermis; it stores concentrated starch in water-repelling suberin sacs",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_03",
        "archetype": "03_leaf_anatomy_palisade_mesophyll_chlorenchyma",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "03_leaf_anatomy_palisade_mesophyll_chlorenchyma",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["palisade_mesophyll_adaptations_error", "chloroplast_density_zonation_confusion"],
        "hints": [
            f"Pin {target_pin} points to the tall, brick-like columnar cells packed below the upper epidermis.",
            "This palisade layer contains more chloroplasts per cell than any other leaf tissue.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as palisade mesophyll.\nStep 2: Relate columnar geometry and high chloroplast density to light absorption.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Name Structure {target_pin} as palisade mesophyll.",
            "Step 2: Explain adaptations for maximum photosynthetic efficiency.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_04_leaf_anatomy_spongy_mesophyll_air_spaces(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "spongy_mesophyll", "04_leaf_anatomy_spongy_mesophyll_air_spaces")
    prompt = (
        f"Observe **Structure {target_pin}** in the ventral region of the mesophyll. "
        f"How does the histological architecture of this tissue facilitate both internal gas exchange and transpiration?"
    )
    correct = f"Structure {target_pin} is the **spongy mesophyll**; its loosely arranged, irregularly shaped cells with large intercellular air spaces provide an extensive moist surface area for carbon dioxide diffusion and water vapour evaporation"
    distractors = [
        f"Structure {target_pin} is the lignified sclerenchyma cap; it seals the leaf air-tight so water cannot evaporate",
        f"Structure {target_pin} is the endodermis; its Casparian strip forces carbon dioxide into solid crystals",
        f"Structure {target_pin} is the apical meristem; it continuously divides to lengthen the petiole",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_04",
        "archetype": "04_leaf_anatomy_spongy_mesophyll_air_spaces",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "04_leaf_anatomy_spongy_mesophyll_air_spaces",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["spongy_mesophyll_architecture_error", "gas_exchange_surface_area_misunderstanding"],
        "hints": [
            f"Pin {target_pin} identifies the loose cells below the palisade layer.",
            "The irregular cells create large air spaces connecting directly to stomatal chambers.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as spongy mesophyll.\nStep 2: Relate intercellular spaces to gas diffusion and evaporative water loss.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as spongy mesophyll.",
            "Step 2: Explain role of intercellular spaces in transpiration and photosynthesis.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_05_leaf_anatomy_intercellular_air_spaces_gas_diffusion(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "intercellular_air_space", "05_leaf_anatomy_intercellular_air_spaces_gas_diffusion")
    prompt = (
        f"In the leaf anatomical cross-section plate, identify **Structure {target_pin}** "
        f"which forms open gaps between mesophyll cells. What is the physiological importance of this network during daylight hours?"
    )
    correct = f"Structure {target_pin} is an **intercellular air space**; it creates continuous gas pathways allowing rapid diffusion of carbon dioxide from stomata to photosynthesizing cells and oxygen out of the leaf"
    distractors = [
        f"Structure {target_pin} is a xylem vessel; it transports concentrated starch from leaves down into the taproot",
        f"Structure {target_pin} is a companion cell; it pumps sucrose into the atmosphere during rainstorms",
        f"Structure {target_pin} is a trichome hair; it stores liquid resins to poison subterranean nematodes",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_05",
        "archetype": "05_leaf_anatomy_intercellular_air_spaces_gas_diffusion",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "05_leaf_anatomy_intercellular_air_spaces_gas_diffusion",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["intercellular_air_spaces_function_error", "internal_gas_diffusion_misunderstanding"],
        "hints": [
            f"Pin {target_pin} highlights the open internal air pockets between cells.",
            "Gases diffuse thousands of times faster through air spaces than through liquid cytoplasm.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as intercellular air space.\nStep 2: Note gas diffusion role connecting stomata to mesophyll cells.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as intercellular air space.",
            "Step 2: Relate to gas exchange kinetics.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_06_leaf_anatomy_lower_epidermis_stomatal_distribution(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "lower_epidermis", "06_leaf_anatomy_lower_epidermis_stomatal_distribution")
    prompt = (
        f"Locate **Structure {target_pin}** on the abaxial (ventral) leaf surface. "
        f"Why does the lower epidermis of typical dicotyledonous leaves contain a significantly higher density of stomata than the upper epidermis?"
    )
    correct = f"Structure {target_pin} is the **lower epidermis**; having higher stomatal density on the shaded lower surface shields stomata from direct solar irradiation and wind gusts, substantially reducing evaporative water loss"
    distractors = [
        f"Structure {target_pin} is the palisade layer; having stomata on the bottom allows leaves to absorb ground minerals directly from air",
        f"Structure {target_pin} is the cuticle; having stomata on the bottom prevents water from falling out of the leaf due to gravity",
        f"Structure {target_pin} is the xylem; having stomata on the bottom pumps sap upwards against atmospheric pressure",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_06",
        "archetype": "06_leaf_anatomy_lower_epidermis_stomatal_distribution",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "06_leaf_anatomy_lower_epidermis_stomatal_distribution",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["lower_epidermis_stomatal_density_error", "abaxial_shading_adaptation_misunderstanding"],
        "hints": [
            f"Pin {target_pin} marks the lower surface layer.",
            "Shaded lower surfaces stay cooler than direct-sun upper surfaces, minimizing transpirational water loss.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as lower epidermis.\nStep 2: Relate ventral stomatal distribution to shading and transpiration reduction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as lower epidermis.",
            "Step 2: Explain microclimatic benefits of higher lower stomatal frequency.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_07_leaf_anatomy_bundle_sheath_vein_protection(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "bundle_sheath", "07_leaf_anatomy_bundle_sheath_vein_protection")
    prompt = (
        f"In the vascular region of the leaf plate, observe **Structure {target_pin}** "
        f"encircling the conductive vein tissues. What is this cellular layer, and what is its dual structural function?"
    )
    correct = f"Structure {target_pin} is the **bundle sheath**; it encloses the vascular bundle to provide mechanical reinforcement against wilting and regulates the movement of water and solutes between mesophyll and conductive elements"
    distractors = [
        f"Structure {target_pin} is the waxy cuticle; it secretes digestive bile to break down airborne pollen grains",
        f"Structure {target_pin} is the root cap; it produces lubricating mucilage to push the vein through soil",
        f"Structure {target_pin} is the guard cell; it contracts voluntarily to pump blood through the leaf lamina",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_07",
        "archetype": "07_leaf_anatomy_bundle_sheath_vein_protection",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "07_leaf_anatomy_bundle_sheath_vein_protection",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["bundle_sheath_identification_error", "vein_mechanical_support_misunderstanding"],
        "hints": [
            f"Pin {target_pin} points to the protective ring of cells surrounding the vascular bundle (vein).",
            "This bundle sheath acts as a protective jacket and conduit gatekeeper.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as bundle sheath.\nStep 2: Note mechanical reinforcement and solute transport regulation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as bundle sheath.",
            "Step 2: Describe mechanical and transport functions.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_08_leaf_anatomy_xylem_vessels_water_delivery(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "xylem_vessels", "08_leaf_anatomy_xylem_vessels_water_delivery")
    prompt = (
        f"Examine **Structure {target_pin}** located on the upper (adaxial) side of the vascular bundle in the leaf section. "
        f"What conductive tissue is this, and what vital cargo does it deliver to the photosynthetic mesophyll?"
    )
    correct = f"Structure {target_pin} represents **xylem vessels**; they are hollow, non-living conduits with lignified walls that deliver water and dissolved inorganic mineral ions absorbed by roots to the mesophyll cells"
    distractors = [
        f"Structure {target_pin} represents phloem sieve tubes; they deliver manufactured sucrose down into root storage tubers",
        f"Structure {target_pin} represents spongy parenchyma; they deliver atmospheric nitrogen gas into guard cells",
        f"Structure {target_pin} represents collenchyma; they deliver liquid oxygen out of stomata into passing herbivores",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_08",
        "archetype": "08_leaf_anatomy_xylem_vessels_water_delivery",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "08_leaf_anatomy_xylem_vessels_water_delivery",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["leaf_xylem_adaxial_orientation_error", "xylem_cargo_misunderstanding"],
        "hints": [
            f"Pin {target_pin} marks the larger, hollow tubes on the top side of the leaf vein.",
            "In leaf veins, xylem is always positioned towards the upper (adaxial) surface.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as xylem vessels on upper half of vein.\nStep 2: Note water and mineral ion delivery under transpirational pull.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as xylem vessels.",
            "Step 2: Explain role in delivering water/minerals to mesophyll.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_09_leaf_anatomy_phloem_sieve_tubes_sugar_loading(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "phloem_sieve_tubes", "09_leaf_anatomy_phloem_sieve_tubes_sugar_loading")
    prompt = (
        f"Examine **Structure {target_pin}** situated on the lower (abaxial) side of the vascular bundle in the leaf plate. "
        f"Which tissue is this, and what is its physiological role following active daytime photosynthesis?"
    )
    correct = f"Structure {target_pin} represents **phloem sieve tubes** (with companion cells); they translocate manufactured sucrose and amino acids from photosynthetic mesophyll sources to storage and growth sinks via mass flow"
    distractors = [
        f"Structure {target_pin} represents xylem tracheids; they evaporate liquid carbon dioxide into stomatal air chambers",
        f"Structure {target_pin} represents cork cambium; it sheds old epidermal layers during leaf fall",
        f"Structure {target_pin} represents palisade chlorenchyma; it absorbs rainwater directly through the lower cuticle",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_09",
        "archetype": "09_leaf_anatomy_phloem_sieve_tubes_sugar_loading",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "09_leaf_anatomy_phloem_sieve_tubes_sugar_loading",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["leaf_phloem_abaxial_orientation_error", "sucrose_translocation_direction_misunderstanding"],
        "hints": [
            f"Pin {target_pin} points to the conductive cells on the lower side of the vein.",
            "In leaf veins, phloem faces the lower (abaxial) surface.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as phloem on lower side of vascular bundle.\nStep 2: Note sucrose translocation from source to sink.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Name Structure {target_pin} as phloem sieve tubes.",
            "Step 2: Explain role in sugar export from the leaf.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "sub_stomatal_cavity", "10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir")
    prompt = (
        f"Locate **Structure {target_pin}** positioned immediately internal to the stomatal opening. "
        f"What is this anatomical chamber called, and how does it function during transpiration?"
    )
    correct = f"Structure {target_pin} is the **sub-stomatal air cavity (chamber)**; it acts as an internal reservoir where water evaporating from mesophyll cell walls accumulates as saturated water vapour prior to diffusing out through the open stoma"
    distractors = [
        f"Structure {target_pin} is the Casparian strip; it condenses water vapour into liquid glucose for storage",
        f"Structure {target_pin} is the pericycle; it produces new guard cells when the old ones burst",
        f"Structure {target_pin} is the vascular cambium; it produces secondary xylem inside the leaf blade",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_10",
        "archetype": "10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["sub_stomatal_cavity_identification_error", "water_vapour_saturation_reservoir_misconception"],
        "hints": [
            f"Pin {target_pin} marks the empty chamber directly behind the guard cells.",
            "Water vapour collects in this chamber before exiting through the stomatal pore.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as sub-stomatal cavity.\nStep 2: Relate to accumulation of saturated water vapour.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as sub-stomatal cavity.",
            "Step 2: Explain role in transpirational vapour efflux.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_11_leaf_anatomy_guard_cells_chloroplast_turgor(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "guard_cells", "11_leaf_anatomy_guard_cells_chloroplast_turgor")
    prompt = (
        f"Examine **Structure {target_pin}** flanking the stomatal aperture in the lower epidermis. "
        f"How do these specialized cells regulate the opening of the stomatal pore in response to sunlight?"
    )
    correct = f"Structure {target_pin} represents **guard cells**; in sunlight, active $K^+$ ion accumulation causes osmotic water uptake, making guard cells turgid; their thicker inner walls resist stretching, causing them to bow outward and pull the pore open"
    distractors = [
        f"Structure {target_pin} represents epidermal trichomes; they shrink in sunlight to allow dust to enter the mesophyll",
        f"Structure {target_pin} represents sclereids; they dissolve their cell walls at dawn to create a temporary opening",
        f"Structure {target_pin} represents companion cells; they use ATP to physically drag the leaf veins apart",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_11",
        "archetype": "11_leaf_anatomy_guard_cells_chloroplast_turgor",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "11_leaf_anatomy_guard_cells_chloroplast_turgor",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["guard_cell_turgor_bowing_error", "inner_wall_asymmetric_thickening_misunderstanding"],
        "hints": [
            f"Pin {target_pin} indicates the bean-shaped cells flanking the stomatal pore.",
            "Their inner walls (facing the pore) are much thicker than their outer walls.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as guard cells.\nStep 2: Note asymmetric wall thickening and turgor-driven outward bowing.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as guard cells.",
            "Step 2: Explain osmotic turgor opening mechanism.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_12_leaf_anatomy_stomatal_pore_gas_exchange(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "stomatal_pore", "12_leaf_anatomy_stomatal_pore_gas_exchange")
    prompt = (
        f"In the anatomical plate of the leaf cross-section, locate **Structure {target_pin}**. "
        f"What is this microscopic aperture, and what dual physiological trade-off does its opening impose on the plant?"
    )
    correct = f"Structure {target_pin} is the **stomatal pore (stoma)**; its opening allows essential influx of $CO_2$ for photosynthesis, but unavoidably results in massive transpirational water loss (the photosynthetic-transpirational compromise)"
    distractors = [
        f"Structure {target_pin} is a bordered pit; it allows lateral sap movement while blocking soil oxygen",
        f"Structure {target_pin} is a hydathode; it allows liquid nectar secretion while blocking carbon dioxide",
        f"Structure {target_pin} is an intercellular tear; it forms when the leaf is damaged by hail",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_12",
        "archetype": "12_leaf_anatomy_stomatal_pore_gas_exchange",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "12_leaf_anatomy_stomatal_pore_gas_exchange",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["stomatal_compromise_error", "co2_influx_water_loss_tradeoff_misunderstanding"],
        "hints": [
            f"Pin {target_pin} points directly into the aperture between the two guard cells.",
            "Plants face the dilemma: open stomata to take in $CO_2$, but lose water vapor.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as stomatal pore.\nStep 2: Relate to the photosynthetic-transpiration dilemma ($CO_2$ gain vs $H_2O$ loss).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            f"Step 1: Identify Structure {target_pin} as the stomatal pore.",
            "Step 2: Describe the physiological trade-off.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "palisade_mesophyll", "13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio")
    prompt = (
        f"In dorsiventral leaves, compare **Structure {target_pin}** (palisade mesophyll) with the underlying spongy mesophyll. "
        f"Why is the mesophyll differentiated into these two distinctly organized sub-layers rather than a single uniform tissue?"
    )
    correct = f"Differentiating into palisade mesophyll (Structure {target_pin}) at the top optimizes light harvesting via vertically packed chloroplasts, while the lower spongy mesophyll optimizes carbon dioxide circulation and moisture retention via interconnected air spaces"
    distractors = [
        f"Structure {target_pin} is designed to freeze in cold weather to insulate the lower spongy layer",
        f"Structure {target_pin} stores solid rocks to weight down the leaf so it does not blow away in the wind",
        f"The two layers have identical cell shapes and chloroplast numbers, differing only in their color pigments",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_13",
        "archetype": "13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["dorsiventral_differentiation_rationale_error", "palisade_spongy_functional_division_confusion"],
        "hints": [
            "Upper palisade = light capture. Lower spongy = gas circulation.",
            "This division of labor maximizes photosynthetic efficiency while enabling rapid gas diffusion.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Contrast palisade mesophyll (Pin {target_pin}) with spongy mesophyll.\nStep 2: Relate spatial stratification to sunlight capture vs gas diffusion.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Analyze functional division in dorsiventral leaf mesophyll.",
            "Step 2: Contrast palisade (light harvesting) with spongy (gas exchange).",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial(seed: int, mode: str = "practice") -> Dict[str, Any]:
    diag_spec, target_pin, meta = _build_leaf_curated_diagram_spec(seed, "xylem_vessels", "14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial")
    prompt = (
        f"In the vascular bundle of the leaf, notice the positional orientation of **Structure {target_pin}** relative to phloem. "
        f"How does the developmental continuation from stem vascular bundles determine that xylem is adaxial (upper) and phloem is abaxial (lower) in the leaf?"
    )
    correct = f"As the stem vascular bundle bends outwards into the leaf petiole (leaf trace), the inner stem xylem naturally continues onto the upper (adaxial) side of the leaf (Structure {target_pin}), while outer stem phloem continues onto the lower (abaxial) side"
    distractors = [
        f"Xylem is on top because water is lighter than air, while phloem is on the bottom because sugar sinks under gravity",
        f"Xylem rotates 180 degrees every hour so that each tissue spends equal time facing the sun",
        f"Phloem is deliberately placed on the bottom so that caterpillars eat sugar instead of drinking xylem water",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_14",
        "archetype": "14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial",
        "modality": "diagram_identification",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["leaf_trace_divergence_orientation_error", "adaxial_abaxial_xylem_phloem_confusion"],
        "hints": [
            "In a stem, xylem is inside and phloem is outside.",
            "When the bundle bends outward into a branch or petiole, the inside faces up (adaxial) and the outside faces down (abaxial).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Pin {target_pin} as xylem on adaxial side.\nStep 2: Trace continuity of stem vascular bundles into leaf petiole.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Trace bundle orientation from stem to leaf.",
            "Step 2: Relate stem inner xylem to leaf upper (adaxial) xylem.",
            f"Step 3: Select {correct}.",
        ],
    }


# ============================================================================
# SUBSKILLS 15 TO 25: ROOT & STEM ANATOMY, CASPARIAN STRIP, SECONDARY GROWTH
# ============================================================================

def builder_15_monocot_vs_dicot_root_systems_fibrous_vs_taproot(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Contrast the underground morphology of angiosperms: how do the underground anchoring organs of eudicots differ from those of monocots?"
    )
    correct = "Eudicots possess a single persistent radicle-derived main central axis bearing lateral feeder offshoots, whereas monocots feature a cluster of adventitious cords of uniform calibre emerging from the stem base"
    distractors = [
        "Monocots develop deep woody taproots with annual rings, whereas eudicots have shallow rhizoids without true nuclei",
        "Eudicots absorb moisture exclusively through aerial bark lenticels, whereas monocots rely entirely on morning fog",
        "Both plant divisions possess identical root structures, differing only in whether their flowers produce cones",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_15",
        "archetype": "15_monocot_vs_dicot_root_systems_fibrous_vs_taproot",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "15_monocot_vs_dicot_root_systems_fibrous_vs_taproot",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["taproot_vs_fibrous_root_distinction_error", "radicle_persistence_monocot_dicot_confusion"],
        "hints": [
            "Dicot: Persistent radicle forms deep central taproot (e.g. carrot, acacia).",
            "Monocot: Radicle dies; adventitious fibrous root cluster forms from base of stem (e.g. maize, grass).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify dicot taproot system (radicle persistence, branching lateral roots).\nStep 2: Identify monocot fibrous root system (adventitious roots of similar diameter).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Define taproot and fibrous root systems.",
            "Step 2: Contrast monocot vs dicot root origins.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_16_root_zones_root_cap_meristem_elongation_maturation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "When a primary root grows into coarse soil, distinct functional longitudinal developmental zones are established. "
        "What is the correct sequential order of zones encountered from the very tip of the root moving upwards towards the stem?"
    )
    correct = "**Root cap** (protective mucilage) → **Apical meristem** (mitotic cell division) → **Zone of elongation** (cell lengthening) → **Zone of maturation (differentiation)** (root hair formation and vascular development)"
    distractors = [
        "Zone of maturation (root hairs) → Zone of elongation (vacuoles) → Apical meristem → Root cap",
        "Apical meristem → Root cap → Zone of maturation → Zone of elongation",
        "Zone of elongation → Zone of maturation → Root cap → Apical meristem",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_16",
        "archetype": "16_root_zones_root_cap_meristem_elongation_maturation",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "16_root_zones_root_cap_meristem_elongation_maturation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["root_growth_zones_order_error", "root_cap_position_misunderstanding"],
        "hints": [
            "The root cap covers the very tip like a thimble.",
            "Behind it: Dividing cells (meristem) -> Lengthening cells (elongation) -> Mature root hair cells (maturation).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify root tip structure: Root cap protecting apical meristem.\nStep 2: Follow basipetal progression: Meristem -> Elongation -> Maturation.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Trace root zones from apex upwards.",
            "Step 2: Confirm sequence: Root Cap -> Meristem -> Elongation -> Maturation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_17_root_hair_cell_osmotic_adaptations(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In the root zone of maturation, epidermal cells develop tubular outgrowths called **root hairs**. "
        "What specific morphological and physiological specializations enable root hair cells to absorb water continuously from soil solution via osmosis?"
    )
    correct = "They possess long finger-like projections that drastically expand absorptive surface area, thin unlignified primary cell walls, lack a waterproof cuticle, and maintain a large central vacuole with concentrated cell sap having lower water potential than soil water"
    distractors = [
        "They are covered by a thick waxy cuticle that repels excess soil moisture and contain thousands of beating cilia",
        "They are non-living hollow sclerenchyma cylinders that pump water using high-temperature steam pressure",
        "They have no cell membranes, allowing surrounding soil grains to flow directly into the phloem sieve tubes",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_17",
        "archetype": "17_root_hair_cell_osmotic_adaptations",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "17_root_hair_cell_osmotic_adaptations",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["root_hair_cuticle_absence_error", "water_potential_gradient_osmosis_misconception"],
        "hints": [
            "Root hairs must NOT have a waxy cuticle because cutin repels water.",
            "Water moves by osmosis from high water potential (dilute soil water) to lower water potential (concentrated cell sap vacuole).",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify root hair structural adaptations (surface area, absence of cuticle).\nStep 2: Explain osmotic water potential gradient driving water uptake.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State structural adaptations of root hair cells.",
            "Step 2: Relate vacuolar solute concentration to osmotic water movement.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_18_root_cortex_parenchyma_storage_intercellular_pathways(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **cortex** occupies the greatest volume of the young dicotyledonous root. "
        "What type of tissue constitutes the root cortex, and what dual physiological functions does it perform?"
    )
    correct = "It consists of loosely packed **parenchyma cells** with intercellular air spaces; it facilitates centripetal diffusion of water and dissolved minerals towards the stele while storing starch reserves in leucoplasts (amyloplasts)"
    distractors = [
        "It consists of dead sclerenchyma fibres that conduct electricity to attract underground earthworms",
        "It consists of collenchyma cells with heavy corner thickenings that photosynthesize in complete darkness",
        "It consists of meristematic cambium that produces secondary bark on root hairs",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_18",
        "archetype": "18_root_cortex_parenchyma_storage_intercellular_pathways",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "18_root_cortex_parenchyma_storage_intercellular_pathways",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["root_cortex_tissue_identity_error", "cortex_parenchyma_storage_conduction_misunderstanding"],
        "hints": [
            "The cortex is made of parenchyma packaging cells.",
            "It stores starch (e.g. in sweet potato and carrot roots) and allows water to travel across via apoplast and symplast.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify root cortex tissue as parenchyma.\nStep 2: Explain dual function: nutrient/starch storage and water conduction.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify cortex tissue as parenchyma.",
            "Step 2: State primary roles in storage and centripetal water transit.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_19_endodermis_casparian_strip_suberin_barrier(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "The **endodermis** forms the innermost boundary layer of the root cortex. "
        "What is the chemical composition of the **Casparian strip** embedded in endodermal radial and transverse cell walls, "
        "and what essential physiological gatekeeping role does it execute?"
    )
    correct = "It is an impermeable band of waxy **suberin** that blocks the apoplastic water pathway (through cell walls and intercellular spaces), forcing all incoming water and dissolved minerals to cross the selectively permeable plasma membrane into the living symplast"
    distractors = [
        "It is a band of calcium carbonate that completely stops all water movement, causing the root to dry out permanently",
        "It is an open perforated channel of cellulose that accelerates water flow directly into the pith without membrane filtration",
        "It is an elastic ring of contractile muscle protein that pumps root sap upward like a heart ventricle",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_19",
        "archetype": "19_endodermis_casparian_strip_suberin_barrier",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "19_endodermis_casparian_strip_suberin_barrier",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["casparian_strip_suberin_composition_error", "apoplast_to_symplast_conversion_misunderstanding"],
        "hints": [
            "Suberin is a waxy, waterproof lipid polymer.",
            "The Casparian strip acts as a biological checkpoint, forcing water into the living cell protoplast so the plant can regulate which mineral ions enter the xylem.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify Casparian strip biochemical composition (suberin).\nStep 2: Explain diversion of water from apoplast into symplast across plasma membrane.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the composition of the Casparian strip (waxy suberin).",
            "Step 2: Explain how it forces water into the symplast for selective filtration.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_20_endodermal_passage_cells_opposite_xylem_arms(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In older root regions where endodermal cells develop thickened secondary suberin layers on all walls, "
        "certain specialized endodermal cells remain thin-walled. What are these cells called, where are they located, and what is their function?"
    )
    correct = "**Passage cells**, located directly opposite the radiating arms of xylem protoxylem, allowing unobstructed passage of filtered water and mineral ions into the vascular cylinder"
    distractors = [
        "**Guard cells**, located opposite the phloem to release carbon dioxide into the soil",
        "**Sclereids**, located opposite the pericycle to crush soil nematodes",
        "**Companion cells**, located opposite the cortex to produce nectar underground",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_20",
        "archetype": "20_endodermal_passage_cells_opposite_xylem_arms",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "20_endodermal_passage_cells_opposite_xylem_arms",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["passage_cells_identity_error", "passage_cells_orientation_to_xylem_misunderstanding"],
        "hints": [
            "These thin-walled cells provide a 'passage' through the impermeable endodermis.",
            "They sit directly facing the xylem arms to channel water efficiently into the conducting tubes.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify passage cells in root endodermis.\nStep 2: Note strategic location opposite protoxylem arms.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Name endodermal passage cells.",
            "Step 2: Explain role in facilitating water transit into xylem.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_21_stele_pericycle_lateral_root_formation(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "Immediately internal to the endodermis lies the outermost layer of the stele: the **pericycle**. "
        "What critical developmental capacity does this layer of meristematic parenchyma cells retain?"
    )
    correct = "It initiates and generates **lateral (secondary) branch roots** endogenously by dividing mitotically and pushing new root primordia outwards through the cortex and epidermis"
    distractors = [
        "It generates photosynthetic flower petals directly underground from roots",
        "It produces digestive stomach enzymes that decompose underground coal deposits",
        "It transforms into bone tissue to anchor ancient trees into granite bedrock",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_21",
        "archetype": "21_stele_pericycle_lateral_root_formation",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "21_stele_pericycle_lateral_root_formation",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["pericycle_lateral_root_origin_error", "endogenous_branching_misunderstanding"],
        "hints": [
            "Unlike stem branches which arise from superficial axillary buds, root branches arise deep inside from the pericycle (endogenous origin).",
            "The dividing pericycle cells push out through the cortex.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify pericycle location (outer layer of stele).\nStep 2: Identify role: initiation of lateral branch roots through mitosis.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Identify the pericycle layer in root anatomy.",
            "Step 2: Explain its role in lateral root formation.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_22_dicot_stem_vascular_bundles_concentric_ring(seed: int, mode: str = "practice") -> Dict[str, Any]:
    stem_svg = _build_stem_ring_svg(seed)
    prompt = (
        "Observe the transverse cross-section of a typical **herbaceous dicotyledonous stem**. "
        "How are the vascular bundles arranged, and why are they described as **open collateral** vascular bundles?"
    )
    correct = "Vascular bundles are arranged in a distinct concentric ring enclosing a central pith; they are 'open' because a strip of meristematic **vascular cambium** is present between inner xylem and outer phloem, enabling secondary growth"
    distractors = [
        "Vascular bundles are scattered randomly throughout the cortex with no ring structure, and lack cambium entirely",
        "Vascular bundles form a single solid cross in the center without any pith, with phloem completely surrounding xylem",
        "Vascular bundles are open to the air through large gaps in the epidermis with no outer cortex present",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": stem_svg,
        "title": "Dicot Stem Ring Layout",
        "seed": seed,
    }
    return {
        "id": f"ls10_trans_{seed}_22",
        "archetype": "22_dicot_stem_vascular_bundles_concentric_ring",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "22_dicot_stem_vascular_bundles_concentric_ring",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["open_collateral_bundle_definition_error", "dicot_stem_ring_arrangement_confusion"],
        "hints": [
            "In dicot stems, vascular bundles form a tidy ring around the pith.",
            "'Open' means cambium is present between xylem and phloem, leaving growth potential 'open'.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify dicot stem ring pattern.\nStep 2: Define open collateral bundles (cambium sandwiched between xylem and phloem).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the characteristic arrangement of vascular bundles in dicot stems.",
            "Step 2: Explain the botanical meaning of 'open' vascular bundle.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_23_monocot_stem_scattered_vascular_bundles_closed(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "In contrast to dicotyledonous stems, a transverse section of a typical **monocotyledonous stem** (such as maize or bamboo) "
        "reveals which distinct vascular pattern and cambial condition?"
    )
    correct = "Numerous vascular bundles are **scattered irregularly** throughout the ground tissue (atactostele); each bundle is **closed** because it lacks vascular cambium and is enclosed by a sclerenchymatous bundle sheath, preventing secondary growth in girth"
    distractors = [
        "Vascular bundles form a single neat circle with a massive cambium ring that produces thick rings of bark",
        "Vascular bundles are completely absent; water simply flows freely through open intercellular spaces",
        "Xylem forms a solid X-shaped central stele identical to a dicot taproot",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_23",
        "archetype": "23_monocot_stem_scattered_vascular_bundles_closed",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "23_monocot_stem_scattered_vascular_bundles_closed",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["monocot_stem_scattered_bundles_error", "closed_vascular_bundle_no_cambium_confusion"],
        "hints": [
            "In monocot stems (like maize stalks), bundles look like scattered monkey faces throughout the ground tissue.",
            "They are 'closed' because they have NO cambium and cannot produce wood or true bark.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Contrast monocot stem (scattered bundles) with dicot stem (ring of bundles).\nStep 2: Note absence of vascular cambium (closed bundles).\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: Describe monocot stem vascular layout (scattered bundles).",
            "Step 2: Explain why closed bundles cannot undergo secondary thickening.",
            f"Step 3: Conclude {correct}.",
        ],
    }


def builder_24_secondary_growth_vascular_cambium_wood_and_bark(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prompt = (
        "During **secondary growth (secondary thickening)** in woody dicot stems, the fascicular and interfascicular cambium "
        "fuse to form a continuous ring of **vascular cambium**. Which tissues are produced by the mitotic activity of this cambial cylinder?"
    )
    correct = "It divides mitotically to produce **secondary xylem (wood)** towards the inside (centripetally) and **secondary phloem** towards the outside (centrifugally), with secondary xylem produced in far greater volume"
    distractors = [
        "It produces primary pith towards the outside and waxy cuticle towards the inside",
        "It produces root hairs towards the inside and palisade mesophyll towards the outside",
        "It produces non-living bone cells towards the inside and cardiac muscle towards the outside",
    ]
    options = [correct] + distractors
    r.shuffle(options)
    return {
        "id": f"ls10_trans_{seed}_24",
        "archetype": "24_secondary_growth_vascular_cambium_wood_and_bark",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "24_secondary_growth_vascular_cambium_wood_and_bark",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "misconception_tags": ["secondary_xylem_phloem_direction_error", "wood_as_secondary_xylem_misunderstanding"],
        "hints": [
            "Cambium cuts off secondary xylem to the inside (forming wood) and secondary phloem to the outside (part of bark).",
            "Far more xylem is produced than phloem each season.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Identify role of vascular cambium in secondary growth.\nStep 2: Note secondary xylem inward (wood) and secondary phloem outward.\nStep 3: Confirm {correct}.",
        "solution_steps": [
            "Step 1: State the directional output of the vascular cambium.",
            "Step 2: Identify secondary xylem as wood.",
            f"Step 3: Select {correct}.",
        ],
    }


def builder_25_annual_rings_spring_vs_autumn_wood_dendrochronology(seed: int, mode: str = "practice") -> Dict[str, Any]:
    rings_svg = _build_annual_rings_svg(seed)
    prompt = (
        "Observe the cross-section of a woody tree trunk displaying **annual growth rings**. "
        "What seasonal structural differences between **spring wood (early wood)** and **autumn wood (late wood)** "
        "create the visible boundary of an annual ring, and how is this applied in **dendrochronology**?"
    )
    correct = "Spring wood features wide, thin-walled xylem vessels produced during abundant water availability, whereas autumn wood features narrow, thick-walled vessels produced as growth slows; the sharp contrast creates an annual ring used to date trees and infer past paleoclimate conditions"
    distractors = [
        "Spring wood consists of photosynthetic green chlorophyll cells, while autumn wood consists of non-living red blood cells",
        "Spring wood is produced by root hairs, while autumn wood is produced by flower petals",
        "Annual rings are optical illusions caused by shadows from overhead clouds on tree bark",
    ]
    r = random.Random(seed)
    options = [correct] + distractors
    r.shuffle(options)
    diag_spec = {
        "kind": "inline_svg",
        "svg": rings_svg,
        "title": "Annual Growth Rings",
        "seed": seed,
    }
    return {
        "id": f"ls10_trans_{seed}_25",
        "archetype": "25_annual_rings_spring_vs_autumn_wood_dendrochronology",
        "topic": "Support and transport systems in plants",
        "subject": "Life Sciences",
        "grade": 10,
        "term": 2,
        "caps_weight_percent": 20,
        "suggested_duration_mins": 3,
        "subskill": "25_annual_rings_spring_vs_autumn_wood_dendrochronology",
        "modality": "concept_explanation",
        "question_type": "mcq",
        "prompt": prompt,
        "question_text": prompt,
        "correct_answer": correct,
        "options": options,
        "diagram_spec": diag_spec,
        "diagram_meta": diag_spec,
        "misconception_tags": ["early_vs_late_wood_morphology_error", "dendrochronology_climate_proxy_misunderstanding"],
        "hints": [
            "Spring/Early wood = wide vessels (rapid growth, good moisture).",
            "Autumn/Late wood = narrow, dense vessels (growth slows before winter dormancy).",
            "Dendrochronology uses ring width to determine tree age and past rainfall/climate patterns.",
            "Apply transpiration pull, root pressure, and xylem/phloem transport directions to rule out reversed or mismatched mechanisms.",
        ],
        "marks": 2,
        "worked_solution": f"Step 1: Distinguish spring wood (wide vessels) from autumn wood (dense narrow vessels).\nStep 2: Note sharp boundary forming annual ring.\nStep 3: Define dendrochronological dating and paleoclimate reconstruction. Confirm {correct}.",
        "solution_steps": [
            "Step 1: Contrast early wood and late wood vessel dimensions.",
            "Step 2: Explain annual ring formation and application in dendrochronology.",
            f"Step 3: Conclude {correct}.",
        ],
    }


# ============================================================================
# EXPORT DICTIONARY
# ============================================================================

BUILDERS_01_25 = {
    "01_leaf_anatomy_waxy_cuticle_desiccation_barrier": builder_01_leaf_anatomy_waxy_cuticle_desiccation_barrier,
    "02_leaf_anatomy_upper_epidermis_light_transmission": builder_02_leaf_anatomy_upper_epidermis_light_transmission,
    "03_leaf_anatomy_palisade_mesophyll_chlorenchyma": builder_03_leaf_anatomy_palisade_mesophyll_chlorenchyma,
    "04_leaf_anatomy_spongy_mesophyll_air_spaces": builder_04_leaf_anatomy_spongy_mesophyll_air_spaces,
    "05_leaf_anatomy_intercellular_air_spaces_gas_diffusion": builder_05_leaf_anatomy_intercellular_air_spaces_gas_diffusion,
    "06_leaf_anatomy_lower_epidermis_stomatal_distribution": builder_06_leaf_anatomy_lower_epidermis_stomatal_distribution,
    "07_leaf_anatomy_bundle_sheath_vein_protection": builder_07_leaf_anatomy_bundle_sheath_vein_protection,
    "08_leaf_anatomy_xylem_vessels_water_delivery": builder_08_leaf_anatomy_xylem_vessels_water_delivery,
    "09_leaf_anatomy_phloem_sieve_tubes_sugar_loading": builder_09_leaf_anatomy_phloem_sieve_tubes_sugar_loading,
    "10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir": builder_10_leaf_anatomy_sub_stomatal_cavity_vapour_reservoir,
    "11_leaf_anatomy_guard_cells_chloroplast_turgor": builder_11_leaf_anatomy_guard_cells_chloroplast_turgor,
    "12_leaf_anatomy_stomatal_pore_gas_exchange": builder_12_leaf_anatomy_stomatal_pore_gas_exchange,
    "13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio": builder_13_leaf_anatomy_bifacial_palisade_vs_spongy_ratio,
    "14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial": builder_14_leaf_anatomy_vascular_bundle_orientation_adaxial_abaxial,
    "15_monocot_vs_dicot_root_systems_fibrous_vs_taproot": builder_15_monocot_vs_dicot_root_systems_fibrous_vs_taproot,
    "16_root_zones_root_cap_meristem_elongation_maturation": builder_16_root_zones_root_cap_meristem_elongation_maturation,
    "17_root_hair_cell_osmotic_adaptations": builder_17_root_hair_cell_osmotic_adaptations,
    "18_root_cortex_parenchyma_storage_intercellular_pathways": builder_18_root_cortex_parenchyma_storage_intercellular_pathways,
    "19_endodermis_casparian_strip_suberin_barrier": builder_19_endodermis_casparian_strip_suberin_barrier,
    "20_endodermal_passage_cells_opposite_xylem_arms": builder_20_endodermal_passage_cells_opposite_xylem_arms,
    "21_stele_pericycle_lateral_root_formation": builder_21_stele_pericycle_lateral_root_formation,
    "22_dicot_stem_vascular_bundles_concentric_ring": builder_22_dicot_stem_vascular_bundles_concentric_ring,
    "23_monocot_stem_scattered_vascular_bundles_closed": builder_23_monocot_stem_scattered_vascular_bundles_closed,
    "24_secondary_growth_vascular_cambium_wood_and_bark": builder_24_secondary_growth_vascular_cambium_wood_and_bark,
    "25_annual_rings_spring_vs_autumn_wood_dendrochronology": builder_25_annual_rings_spring_vs_autumn_wood_dendrochronology,
}

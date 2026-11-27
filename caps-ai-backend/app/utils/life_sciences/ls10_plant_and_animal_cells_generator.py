"""Life Sciences Grade 10 Term 1: Cells the Basic Units of Life Dedicated 50-Archetype Generator.

Fully grounded in:
- curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. Cells the basic units of life.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 1)
- Campbell Curated Plates: animal_cell and plant_cell with diagram_anchors manifests.

Implements the 6-pillar contract with 50 distinct semantic archetypes (01 to 50):
01_microscope_total_magnification
02_microscope_actual_size_from_magnification
03_microscope_scale_bar_calculation
04_microscope_field_of_view_conversion
05_microscope_resolving_power_light_vs_electron
06_microscope_components_and_focus_protocol
07_cell_theory_three_postulates
08_plant_cell_plate_organelle_identification
09_plant_cell_plate_organelle_functions
10_plant_cell_plate_cellulose_wall_and_plasmodesmata
11_plant_cell_plate_chloroplast_photosynthesis
12_plant_cell_plate_large_central_vacuole_tonoplast
13_plant_cell_plate_mitochondrion_cellular_respiration
14_plant_cell_plate_nucleus_chromatin_nucleolus
15_animal_cell_plate_organelle_identification
16_animal_cell_plate_organelle_functions
17_animal_cell_plate_centrosome_and_centrioles
18_animal_cell_plate_lysosomes_digestive_hydrolases
19_animal_cell_plate_plasma_membrane_boundary
20_animal_cell_plate_rough_vs_smooth_er
21_animal_cell_plate_golgi_apparatus_secretory_pathway
22_plant_vs_animal_plate_diagnostic_comparison
23_fluid_mosaic_membrane_bilayer_structure
24_fluid_mosaic_membrane_proteins_and_glycoproteins
25_membrane_fluidity_cholesterol_and_saturation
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
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls10_plant_and_animal_cells_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_plant_and_animal_cells_archetypes_26_50 import (
    BUILDERS_26_50,
)

# Merge all 50 distinct subskill builders
BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ORDERED_SUBSKILLS: List[str] = [
    "01_microscope_total_magnification",
    "02_microscope_actual_size_from_magnification",
    "03_microscope_scale_bar_calculation",
    "04_microscope_field_of_view_conversion",
    "05_microscope_resolving_power_light_vs_electron",
    "06_microscope_components_and_focus_protocol",
    "07_cell_theory_three_postulates",
    "08_plant_cell_plate_organelle_identification",
    "09_plant_cell_plate_organelle_functions",
    "10_plant_cell_plate_cellulose_wall_and_plasmodesmata",
    "11_plant_cell_plate_chloroplast_photosynthesis",
    "12_plant_cell_plate_large_central_vacuole_tonoplast",
    "13_plant_cell_plate_mitochondrion_cellular_respiration",
    "14_plant_cell_plate_nucleus_chromatin_nucleolus",
    "15_animal_cell_plate_organelle_identification",
    "16_animal_cell_plate_organelle_functions",
    "17_animal_cell_plate_centrosome_and_centrioles",
    "18_animal_cell_plate_lysosomes_digestive_hydrolases",
    "19_animal_cell_plate_plasma_membrane_boundary",
    "20_animal_cell_plate_rough_vs_smooth_er",
    "21_animal_cell_plate_golgi_apparatus_secretory_pathway",
    "22_plant_vs_animal_plate_diagnostic_comparison",
    "23_fluid_mosaic_membrane_bilayer_structure",
    "24_fluid_mosaic_membrane_proteins_and_glycoproteins",
    "25_membrane_fluidity_cholesterol_and_saturation",
    "26_simple_diffusion_concentration_gradient",
    "27_factors_affecting_diffusion_rate",
    "28_osmosis_water_potential_gradient",
    "29_osmosis_plant_cells_turgor_and_plasmolysis",
    "30_osmosis_animal_cells_crenation_and_lysis",
    "31_potato_osmoscope_experimental_investigation",
    "32_dialysis_tubing_model_osmometer",
    "33_facilitated_diffusion_carrier_and_channel_proteins",
    "34_active_transport_atp_driven_carrier_pumps",
    "35_bulk_transport_endocytosis_and_exocytosis",
    "36_nucleus_ultrastructure_and_genetic_control",
    "37_mitochondrion_ultrastructure_and_endosymbiosis",
    "38_chloroplast_ultrastructure_and_photosynthetic_phases",
    "39_plastid_interconversion_and_leucoplast_functions",
    "40_endoplasmic_reticulum_rough_vs_smooth_specialization",
    "41_ribosomes_protein_translation_machinery",
    "42_golgi_body_cisternae_and_vesicle_trafficking",
    "43_lysosomes_acid_hydrolases_and_cellular_autophagy",
    "44_vacuole_tonoplast_turgor_and_anthocyanin_storage",
    "45_centrosome_centrioles_and_spindle_apparatus",
    "46_cytoskeleton_microfilaments_and_microtubules",
    "47_plant_vs_animal_cells_comparative_matrix",
    "48_surface_area_to_volume_ratio_and_cell_size_limits",
    "49_capstone_cellular_ultrastructure_synthesis",
    "50_diagnostic_misconception_autopsy_cytology",
]

SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)
ARCHETYPES: List[str] = list(ORDERED_SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "plant_cell": "08_plant_cell_plate_organelle_identification",
    "plant_cell_ultrastructure": "08_plant_cell_plate_organelle_identification",
    "plant_unique_features": "11_plant_cell_plate_chloroplast_photosynthesis",
    "animal_cell": "15_animal_cell_plate_organelle_identification",
    "animal_cell_ultrastructure": "15_animal_cell_plate_organelle_identification",
    "animal_unique_features": "17_animal_cell_plate_centrosome_and_centrioles",
    "organelle_identification": "08_plant_cell_plate_organelle_identification",
    "organelle_functions": "09_plant_cell_plate_organelle_functions",
    "organelle_biochemistry": "13_plant_cell_plate_mitochondrion_cellular_respiration",
    "mitochondria_cellular_respiration": "13_plant_cell_plate_mitochondrion_cellular_respiration",
    "membrane_transport": "28_osmosis_water_potential_gradient",
    "diffusion": "26_simple_diffusion_concentration_gradient",
    "osmosis": "28_osmosis_water_potential_gradient",
    "active_transport": "34_active_transport_atp_driven_carrier_pumps",
    "fluid_mosaic": "23_fluid_mosaic_membrane_bilayer_structure",
    "microscopy": "01_microscope_total_magnification",
}


def get_subskills() -> List[str]:
    """Return the complete list of 50 distinct semantic subskills."""
    return list(ORDERED_SUBSKILLS)


def generate_question(
    subskill: str,
    seed: int,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a given subskill and seed."""
    resolved = LEGACY_ALIASES.get(subskill, subskill)
    builder = BUILDERS.get(resolved)
    if not builder:
        # Fallback to deterministic selection based on seed
        rng = random.Random(seed)
        resolved = rng.choice(ORDERED_SUBSKILLS)
        builder = BUILDERS[resolved]
    return builder(seed)


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Universal 6-pillar entry point for Cells the Basic Units of Life."""
    rng = random.Random(seed)
    actual_seed = seed if seed is not None else rng.randint(1, 1_000_000_000)

    if subskill == "mixed" or not subskill:
        chosen_subskill = rng.choice(ORDERED_SUBSKILLS)
    else:
        chosen_subskill = LEGACY_ALIASES.get(subskill, subskill)
        if chosen_subskill not in BUILDERS:
            chosen_subskill = rng.choice(ORDERED_SUBSKILLS)

    question = generate_question(chosen_subskill, actual_seed, **kwargs)
    question["difficulty"] = difficulty
    question["mode"] = mode
    return question

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['10_plant_cell_plate_cellulose_wall_and_plasmodesmata', '11_plant_cell_plate_chloroplast_photosynthesis', '12_plant_cell_plate_large_central_vacuole_tonoplast', '13_plant_cell_plate_mitochondrion_cellular_respiration', '14_plant_cell_plate_nucleus_chromatin_nucleolus', '17_animal_cell_plate_centrosome_and_centrioles', '18_animal_cell_plate_lysosomes_digestive_hydrolases', '19_animal_cell_plate_plasma_membrane_boundary', '20_animal_cell_plate_rough_vs_smooth_er', '21_animal_cell_plate_golgi_apparatus_secretory_pathway', '23_fluid_mosaic_membrane_bilayer_structure', '24_fluid_mosaic_membrane_proteins_and_glycoproteins', '36_nucleus_ultrastructure_and_genetic_control', '37_mitochondrion_ultrastructure_and_endosymbiosis', '38_chloroplast_ultrastructure_and_photosynthetic_phases', '41_ribosomes_protein_translation_machinery', '42_golgi_body_cisternae_and_vesicle_trafficking', '43_lysosomes_acid_hydrolases_and_cellular_autophagy', '44_vacuole_tonoplast_turgor_and_anthocyanin_storage', '45_centrosome_centrioles_and_spindle_apparatus', '46_cytoskeleton_microfilaments_and_microtubules', '49_capstone_cellular_ultrastructure_synthesis'])
_AUTO1_DOMAIN = 'Life Sciences'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_q, _eff_seed + _idx, _AUTO1_DOMAIN)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    _maybe_ctx(_q, _idx)
            else:
                _maybe_ctx(_res, 0)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                _maybe_ctx(_q, _idx)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_question = _auto1_wrap_gen(generate_question)

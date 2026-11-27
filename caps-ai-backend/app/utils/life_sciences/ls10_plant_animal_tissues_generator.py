"""Grade 10 Life Sciences: Plant and Animal Tissues Question Generator.

Fully aligned with South African National Curriculum Standards:
- Term 2 Topic: Plant and animal tissues
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_plant_animal_tissues_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls10_plant_animal_tissues_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "plant_tissues": "01_plant_tissue_classification_meristematic_vs_permanent",
    "meristematic_tissue": "02_apical_meristem_shoot_and_root_tip_growth",
    "epidermal_tissue": "05_epidermis_waxy_cuticle_and_protection",
    "stomata": "06_epidermal_guard_cells_and_stomatal_mechanism",
    "parenchyma": "08_parenchyma_structure_and_thin_cell_walls",
    "chlorenchyma": "09_parenchyma_modifications_chlorenchyma_photosynthesis",
    "collenchyma": "11_collenchyma_uneven_corner_wall_thickenings",
    "sclerenchyma": "13_sclerenchyma_lignified_secondary_walls",
    "xylem": "15_xylem_vessel_elements_structure_and_perforations",
    "phloem": "18_phloem_sieve_tube_elements_and_sieve_plates",
    "dicot_stem": "21_dicot_stem_cross_section_vascular_bundle_layout",
    "dicot_root": "22_dicot_root_cross_section_central_stele_xylem_cross",
    "leaf_anatomy": "24_leaf_cross_section_tissue_integration_photosynthesis",
    "animal_tissues": "26_animal_tissue_four_primary_classes",
    "squamous_epithelium": "27_epithelial_simple_squamous_diffusion_barrier",
    "ciliated_epithelium": "31_epithelial_ciliated_columnar_mucociliary_escalator",
    "connective_tissue": "32_connective_tissue_areolar_loose_matrix",
    "tendons_ligaments": "34_connective_tissue_dense_regular_tendons_vs_ligaments",
    "cartilage": "35_connective_tissue_hyaline_elastic_fibrocartilage",
    "compact_bone": "36_connective_tissue_compact_bone_haversian_system",
    "blood": "37_connective_tissue_blood_erythrocytes_and_oxygen",
    "muscle_tissue": "39_muscle_tissue_skeletal_voluntary_striated",
    "cardiac_muscle": "41_muscle_tissue_cardiac_intercalated_discs",
    "nervous_tissue": "43_nervous_tissue_multipolar_neuron_structure",
    "stem_cells": "46_stem_cells_embryonic_vs_adult_differentiation",
    "indigenous_medicine": "48_indigenous_knowledge_medicinal_plants_tissues",
    "capstone_histology": "49_capstone_tissue_histology_identification_rider",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 10 Plant and Animal Tissues."""
    return list(ORDERED_SUBSKILLS)


def generate_question(seed: int, subskill: Optional[str] = None, mode: str = "practice") -> Dict[str, Any]:
    """Generates a single deterministic question conforming to the 6-pillar contract."""
    r = random.Random(seed)
    
    if subskill is None:
        chosen_subskill = r.choice(ORDERED_SUBSKILLS)
    elif subskill in LEGACY_ALIASES:
        chosen_subskill = LEGACY_ALIASES[subskill]
    elif subskill in BUILDERS:
        chosen_subskill = subskill
    else:
        # Fallback search
        matched = [s for s in ORDERED_SUBSKILLS if subskill in s]
        chosen_subskill = matched[0] if matched else r.choice(ORDERED_SUBSKILLS)
        
    builder_fn = BUILDERS[chosen_subskill]
    q = builder_fn(seed=seed, mode=mode)
    
    q["term"] = 2
    q["grade"] = 10
    q["subject"] = "Life Sciences"
    q["topic"] = "Plant and animal tissues"
    q["caps_weight_percent"] = 20
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade10_life_sciences_plant_animal_tissues"
    
    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with legacy test harnesses."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_plant_tissue_classification_meristematic_vs_permanent', '04_meristematic_cell_adaptations_cytoplasm_nucleus', '05_epidermis_waxy_cuticle_and_protection', '08_parenchyma_structure_and_thin_cell_walls', '09_parenchyma_modifications_chlorenchyma_photosynthesis', '11_collenchyma_uneven_corner_wall_thickenings', '13_sclerenchyma_lignified_secondary_walls', '15_xylem_vessel_elements_structure_and_perforations', '16_xylem_tracheids_tapering_ends_and_pits', '18_phloem_sieve_tube_elements_and_sieve_plates', '19_phloem_companion_cells_and_plasmodesmata', '20_xylem_vs_phloem_structural_functional_comparison', '21_dicot_stem_cross_section_vascular_bundle_layout', '22_dicot_root_cross_section_central_stele_xylem_cross', '24_leaf_cross_section_tissue_integration_photosynthesis', '25_plant_tissue_water_transport_pathway_soil_to_leaf', '26_animal_tissue_four_primary_classes', '30_epithelial_simple_columnar_microvilli_goblet_cells', '31_epithelial_ciliated_columnar_mucociliary_escalator', '32_connective_tissue_areolar_loose_matrix', '33_connective_tissue_adipose_fat_storage_insulation', '36_connective_tissue_compact_bone_haversian_system', '37_connective_tissue_blood_erythrocytes_and_oxygen', '39_muscle_tissue_skeletal_voluntary_striated', '41_muscle_tissue_cardiac_intercalated_discs', '42_muscle_tissue_three_types_comparative_matrix', '43_nervous_tissue_multipolar_neuron_structure', '44_nervous_tissue_myelin_sheath_and_saltatory_conduction', '45_nervous_tissue_sensory_motor_interneuron_pathway', '46_stem_cells_embryonic_vs_adult_differentiation', '50_diagnostic_misconception_autopsy_tissues'])
_AUTO1_DOMAIN = 'Life Sciences'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None and args and isinstance(args[0], int):
            _seed = args[0]
        _res = _orig_fn(*args, **kwargs)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                        _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
            elif str(_res.get('subskill') or _res.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_res, _seed if _seed is not None else 101, _AUTO1_DOMAIN)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                if isinstance(_q, dict) and str(_q.get('subskill') or _q.get('archetype') or '') in _AUTO1_STATIC_SUBSKILLS:
                    _auto1_apply_sa_ctx(_q, (_seed if _seed is not None else 101) + _idx, _AUTO1_DOMAIN)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_question = _auto1_wrap_gen(generate_question)

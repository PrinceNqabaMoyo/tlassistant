"""Natural Sciences Grade 9 Term 1: Cells as the Basic Units of Life Generator (50 Semantic Archetypes).
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 1/01. Cells as the basic units of life.md.
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .cells_archetypes_01_25 import BUILDERS as BUILDERS_01_25
from .cells_archetypes_26_50 import BUILDERS as BUILDERS_26_50

BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS
TOPIC_NAME = "Cells as the basic units of life"

LEGACY_MAP: Dict[str, str] = {
    "organelle_identification": "01_plant_cell_wall_cellulose_identification",
    "plant_vs_animal_comparison": "23_plant_vs_animal_cells_major_structural_differences",
    "respiration_vs_photosynthesis": "28_mitochondria_cellular_respiration_atp_energy_powerhouse",
    "specialized_cells": "38_specialized_cells_differentiation_and_division_of_labour",
    "biological_hierarchy_and_microscopy": "18_total_magnification_calculation_eyepiece_and_objective",
    "plant_cell": "01_plant_cell_wall_cellulose_identification",
    "plant_cell_anatomy": "01_plant_cell_wall_cellulose_identification",
    "animal_cell": "07_animal_cell_plasma_membrane_boundary_identification",
    "animal_cell_anatomy": "07_animal_cell_plasma_membrane_boundary_identification",
}


def get_archetypes() -> List[str]:
    return list(SUBSKILLS)


def _resolve_subskill(target: Optional[str]) -> str:
    if not target:
        return random.choice(SUBSKILLS)
    s = target.strip().lower()
    if s in BUILDERS:
        return s
    if s in LEGACY_MAP:
        return LEGACY_MAP[s]
    for k in SUBSKILLS:
        if k.startswith(s) or s in k:
            return k
    return SUBSKILLS[0]


def _normalize_res(res: Dict[str, Any]) -> Dict[str, Any]:
    if "topic" not in res:
        res["topic"] = TOPIC_NAME
    if "grade" not in res:
        res["grade"] = "9"
    if "term" not in res:
        res["term"] = 1
    if "question" not in res and "prompt" in res:
        res["question"] = res["prompt"]
    if "prompt" not in res and "question" in res:
        res["prompt"] = res["question"]
    if "marking_guide" not in res and "marking_schema" in res:
        res["marking_guide"] = res["marking_schema"]
    if "marking_schema" not in res and "marking_guide" in res:
        res["marking_schema"] = res["marking_guide"]
    return res


def generate(
    subskill: Optional[str] = None,
    archetype: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate deterministic questions for Grade 9 Natural Sciences: Cells as the basic units of life."""
    chosen_target = subskill or archetype
    rng = random.Random(seed) if seed is not None else random.Random()
    questions: List[Dict[str, Any]] = []

    for i in range(count):
        sub_seed = rng.randint(1000, 999999) if count > 1 else seed
        sub_rng = random.Random(sub_seed) if sub_seed is not None else rng
        if chosen_target and chosen_target not in ("mixed", "auto", "default", ""):
            chosen = _resolve_subskill(chosen_target)
        else:
            chosen = SUBSKILLS[i % len(SUBSKILLS)]
        builder = BUILDERS[chosen]
        q = builder(sub_rng)
        questions.append(_normalize_res(q))

    return questions

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_plant_cell_wall_cellulose_identification', '02_plant_cell_membrane_permeability_identification', '03_plant_cell_chloroplast_photosynthesis_identification', '04_plant_cell_large_central_vacuole_identification', '05_plant_cell_nucleus_genetic_control_identification', '06_plant_cell_mitochondrion_cellular_respiration_identification', '07_animal_cell_plasma_membrane_boundary_identification', '08_animal_cell_nucleus_chromatin_identification', '09_animal_cell_mitochondria_atp_synthesis_identification', '10_animal_cell_endoplasmic_reticulum_transport_identification', '11_animal_cell_golgi_apparatus_secretion_identification', '12_animal_cell_lysosome_hydrolytic_digestion_identification', '13_cell_theory_postulates_and_microscopic_nature_of_life', '14_robert_hooke_and_discovery_of_cork_cells_in_1665', '38_specialized_cells_differentiation_and_division_of_labour', '39_root_hair_cells_elongated_surface_area_water_absorption', '40_palisade_mesophyll_cells_chloroplast_density_photosynthesis', '41_guard_cells_stomata_regulation_transpiration_and_gas_exchange', '42_red_blood_cells_biconcave_anucleate_hemoglobin_adaptation', '44_muscle_cells_fibres_contractile_proteins_and_movement', '47_egg_cells_ovum_nutrient_yolk_and_protective_coat_adaptations'])
_AUTO1_DOMAIN = 'Natural Sciences'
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

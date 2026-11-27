"""Grade 11 Life Sciences: Population Ecology Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 11 Term 3 Topic: Population ecology (Chapter 9)
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_population_ecology_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_population_ecology_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    # Legacy 5 subskills
    "mark_recapture_lincoln_index": "07_mark_recapture_lincoln_petersen_formula_population_calculation",
    "validity_assumptions": "08_mark_recapture_assumption_closed_population_no_births_deaths",
    "growth_curves_logistic_exponential": "19_logistic_s_shaped_growth_curve_lag_accelerating_decelerating_phases",
    "predator_prey_dynamics": "26_predator_prey_population_cycles_lagged_oscillation_dynamics",
    "carrying_capacity": "20_carrying_capacity_k_definition_and_dynamic_equilibrium_fluctuations",
    # Additional common shortcuts
    "mark_recapture": "07_mark_recapture_lincoln_petersen_formula_population_calculation",
    "lincoln_index": "07_mark_recapture_lincoln_petersen_formula_population_calculation",
    "quadrat": "05_quadrat_sampling_method_density_calculation_per_square_metre" ,
    "quadrat_sampling": "05_quadrat_sampling_method_density_calculation_per_square_metre",
    "exponential_growth": "13_geometric_j_shaped_growth_curve_lag_and_exponential_phases",
    "j_shaped_growth": "13_geometric_j_shaped_growth_curve_lag_and_exponential_phases",
    "logistic_growth": "19_logistic_s_shaped_growth_curve_lag_accelerating_decelerating_phases",
    "s_shaped_growth": "19_logistic_s_shaped_growth_curve_lag_accelerating_decelerating_phases",
    "predator_prey": "26_predator_prey_population_cycles_lagged_oscillation_dynamics",
    "competition": "32_intraspecific_competition_for_mates_territory_and_resources",
    "resource_partitioning": "35_resource_partitioning_spatial_stratification_forest_canopy_zones",
    "symbiosis": "38_mutualism_positive_interaction_pollinators_nitrogen_fixing_rhizobia",
    "mutualism": "38_mutualism_positive_interaction_pollinators_nitrogen_fixing_rhizobia",
    "succession": "46_primary_succession_pioneer_lichens_mosses_bare_rock_to_climax_forest",
    "population_pyramids": "50_age_gender_population_pyramids_rapid_growth_stable_and_declining",
    "pyramids": "50_age_gender_population_pyramids_rapid_growth_stable_and_declining",
}


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    if not subskill or subskill in ("mixed", "auto", "compound", "all"):
        return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]

    if subskill in BUILDERS:
        return subskill

    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]

    s_clean = subskill.strip().lower()
    for k in ORDERED_SUBSKILLS:
        if s_clean == k.lower():
            return k
    for k in ORDERED_SUBSKILLS:
        if s_clean in k.lower():
            return k

    # Numerical matching (e.g. "1" or "01")
    if s_clean.isdigit():
        num = int(s_clean)
        if 1 <= num <= len(ORDERED_SUBSKILLS):
            return ORDERED_SUBSKILLS[num - 1]

    return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)

    chosen_subskill = _resolve_subskill(subskill, actual_seed)
    builder_fn = BUILDERS[chosen_subskill]

    question = builder_fn(actual_seed, mode=mode)
    question["difficulty"] = difficulty
    return question


def generate_batch(
    count: int = 10,
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    r = random.Random(seed)
    base_seed = seed if seed is not None else r.randint(1, 1_000_000_000)
    return [
        generate(subskill=subskill, difficulty=difficulty, mode=mode, seed=base_seed + i, **kwargs)
        for i in range(count)
    ]

# --- AUTO-2 Critical Topic Pedagogy (MCQ Shuffle + [M]/[A] Memo + SimuLearn Steps) ---
from app.utils._sa_context_entropy import shuffle_mcq_options as _auto2_shuffle_mcq, enrich_stepped_memo_and_simulearn as _auto2_enrich_memo

def _auto2_wrap_pedagogy(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _apply(_q, _idx=0):
            if isinstance(_q, dict):
                _auto2_shuffle_mcq(_q, _eff_seed + _idx)
                _auto2_enrich_memo(_q)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _i, _q in enumerate(_res['questions']):
                    _apply(_q, _i)
            else:
                _apply(_res, 0)
        elif isinstance(_res, list):
            for _i, _q in enumerate(_res):
                _apply(_q, _i)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = getattr(_orig_fn, '_wrapped_func', _orig_fn)
    return _wrapped
generate = _auto2_wrap_pedagogy(generate)
generate_batch = _auto2_wrap_pedagogy(generate_batch)

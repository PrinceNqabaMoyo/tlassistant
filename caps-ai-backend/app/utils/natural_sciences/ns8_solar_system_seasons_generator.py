"""Grade 8 Natural Sciences: Term 4 - The Solar System Generator.
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr8/Term 4/01. The Solar System.md.
50 Distinct Semantic Archetypes (01 to 50).
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .ns8_solar_system_seasons_archetypes_01_25 import BUILDERS_01_25
from .ns8_solar_system_seasons_archetypes_26_50 import BUILDERS_26_50

CURRICULUM_DOC = "curriculum_docs_auto/NaturalSciences_Gr8/Term 4/01. The Solar System.md"

ARCHETYPE_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())


def generate(
    subskill: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate questions for The Solar System.

    Returns a list of question dicts adhering to the 6-pillar contract.
    """
    rng = random.Random(seed) if seed is not None else random.Random()
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill
        if not chosen_subskill or chosen_subskill not in ARCHETYPE_BUILDERS:
            chosen_subskill = rng.choice(SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]
        q = builder(rng)
        # Ensure common metadata
        q.setdefault("grade", 8)
        q.setdefault("subject", "Natural Sciences")
        q.setdefault("term", 4)
        q.setdefault("topic", "The Solar System")
        results.append(q)

    return results


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Single question generation entry point."""
    return generate(subskill=subskill, count=1, seed=seed, **kwargs)[0]

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['04_safe_solar_observation_pinhole_projection', '05_solar_system_scale_and_astronomical_units', '06_terrestrial_vs_gas_giant_planets_contrast', '07_inner_planets_order_and_characteristics', '08_outer_planets_order_and_characteristics', '09_mercury_surface_temperature_extremes_craters', '10_venus_runaway_greenhouse_effect_atmosphere', '11_venus_retrograde_rotation_direction', '12_earth_habitable_characteristics_water_life', '13_mars_iron_oxide_surface_and_atmosphere', '14_mars_geological_features_olympus_mons', '16_asteroid_belt_location_between_mars_and_jupiter', '17_asteroid_composition_and_origin_leftovers', '20_jupiter_size_mass_and_fast_rotation', '21_jupiter_great_red_spot_atmospheric_storm', '23_saturn_ring_system_composition_ice_rock', '24_saturn_low_average_density_buoyancy', '25_saturn_moon_titan_nitrogen_atmosphere_methane', '37_comet_tail_orientation_away_from_sun'])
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
generate_question = _auto1_wrap_gen(generate_question)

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
generate_question = _auto2_wrap_pedagogy(generate_question)

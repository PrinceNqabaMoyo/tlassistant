"""Grade 9 Natural Sciences: Term 4 - Mining of Mineral Resources Generator.
100% Aligned with South African National Curriculum Standards.
Grounded directly in curriculum_docs_auto/NaturalSciences_Gr9/Term 4/03. Mining of mineral resources.md.
50 Distinct Semantic Archetypes (01 to 50).
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from .mining_resources_archetypes_01_25 import BUILDERS_01_25
from .mining_resources_archetypes_26_50 import BUILDERS_26_50

CURRICULUM_DOC = "curriculum_docs_auto/NaturalSciences_Gr9/Term 4/03. Mining of mineral resources.md"

ARCHETYPE_BUILDERS: Dict[str, Callable[[random.Random], Dict[str, Any]]] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = SUBSKILLS


def generate(
    subskill: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generate questions for Mining of Mineral Resources.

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
        q.setdefault("grade", 9)
        q.setdefault("subject", "Natural Sciences")
        q.setdefault("term", 4)
        q.setdefault("topic", "Mining of mineral resources")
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
_AUTO1_STATIC_SUBSKILLS = set(['01_mineral_vs_ore_economic_concentration_criteria', '03_gangue_minerals_vs_valuable_target_ores', '05_mineral_exploration_remote_sensing_satellite_radar', '07_geochemical_prospecting_soil_sampling_and_assays', '08_diamond_core_drilling_stratigraphy_logging', '10_underground_shaft_mining_hoists_and_stopes', '13_crushing_and_milling_comminution_grain_liberation', '16_magnetic_separation_ferrous_ore_recovery', '19_iron_smelting_blast_furnace_coke_and_flux', '20_calcium_carbonate_flux_slag_formation_silicates', '21_gold_cyanidation_leaching_and_carbon_in_pulp', '22_copper_heap_leaching_with_sulfuric_acid', '23_electrolytic_refining_high_purity_copper_cathodes', '24_aluminium_smelting_bauxite_bayer_hall_heroult', '26_indigenous_copper_smelting_phalaborwa_clay_furnaces', '27_traditional_iron_age_bloomery_smelting_tuyeres', '28_witwatersrand_gold_paleoplacer_conglomerate_basin', '30_sishen_and_kolomela_hematite_iron_ore_corridor', '31_kalahari_manganese_field_global_resource_significance', '32_highveld_coalfields_emalahleni_thermal_power_generation', '33_kimberley_big_hole_volcanic_pipe_diamond_rush', '34_cullinan_mine_gem_diamonds_premier_pipe', '35_phalaborwa_carbonatite_complex_copper_and_phosphate', '36_richards_bay_mineral_sands_titanium_and_zircon', '37_acid_mine_drainage_pyrite_oxidation_chemistry', '38_acid_mine_drainage_heavy_metal_aquatic_toxicity', '39_mine_tailings_storage_facilities_dust_and_stability', '40_dolomitic_dewatering_and_catastrophic_sinkholes', '41_silicosis_quartz_dust_respiratory_occupational_disease', '42_mine_safety_rockbursts_and_deep_seismic_mitigation', '43_mine_rehabilitation_topsoil_stockpiling_and_revegetation', '44_water_treatment_limestone_neutralization_of_acid_water', '45_mining_economic_significance_gdp_and_foreign_exchange', '49_environmental_impact_assessments_mining_licensing_laws'])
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

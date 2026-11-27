"""Grade 10 Life Sciences Term 1: History of Life on Earth Dedicated 50-Archetype Generator.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/01. History of life on earth.md
- 50 distinct semantic archetypes across 2 modular files:
    * archetypes_01_25: Timescale, Clock, Pre-Cambrian to Cenozoic, Fossilisation, Superposition, Radiometrics
    * archetypes_26_50: Continental Drift, Biogeography, The Big Five, South African Fossil Sites, Tourism
- Zero generic shims, zero LLM calls, 100% deterministic Python logic.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_history_of_life_earth_archetypes_01_25 import (
    BUILDERS as BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_history_of_life_earth_archetypes_26_50 import (
    BUILDERS as BUILDERS_26_50,
)

BUILDERS: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(SUBSKILLS)
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "geological_timescale": "01_geological_timescale_hierarchy_units",
    "geological_clock": "02_geological_clock_24_hour_analogy",
    "precambrian": "03_precambrian_hadean_archean_proterozoic",
    "stromatolites": "04_barberton_stromatolites_cyanobacteria",
    "cambrian_explosion": "05_cambrian_explosion_radiation_body_plans",
    "paleozoic": "06_paleozoic_era_overview_and_major_milestones",
    "mesozoic": "07_mesozoic_era_age_of_reptiles_dinosaur_dominance",
    "cenozoic": "08_cenozoic_era_age_of_mammals_and_grasslands",
    "fossil_formation": "11_fossilisation_taphonomy_anoxic_sedimentation",
    "relative_dating": "16_relative_dating_law_of_superposition",
    "radiometric_dating": "19_radiometric_dating_half_life_exponential_decay",
    "radiocarbon_dating": "20_radiocarbon_dating_c14_decay_calculations",
    "continental_drift": "26_continental_drift_hypothesis_alfred_wegener",
    "mass_extinctions": "33_mass_extinction_definition_and_ecological_impact",
    "fossil_tourism": "47_fossil_tourism_economic_empowerment_maropeng",
}


def get_subskills() -> List[Dict[str, str]]:
    """Return catalog of all 50 semantic subskills with readable names and descriptions."""
    items: List[Dict[str, str]] = []
    for s_id in SUBSKILLS:
        clean_title = s_id.split("_", 1)[1].replace("_", " ").title() if "_" in s_id else s_id
        items.append({
            "id": s_id,
            "name": clean_title,
            "description": f"Grade 10 Life Sciences mastery: {clean_title}",
        })
    return items


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: str = "practice",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a requested subskill."""
    if seed is None:
        seed = random.randint(1, 1_000_000_000)

    target_subskill = subskill
    if target_subskill in LEGACY_ALIASES:
        target_subskill = LEGACY_ALIASES[target_subskill]

    if not target_subskill or target_subskill not in BUILDERS:
        target_subskill = SUBSKILLS[seed % len(SUBSKILLS)]

    builder_fn = BUILDERS[target_subskill]
    q = builder_fn(seed=seed, mode=mode)
    q["difficulty"] = difficulty
    return q


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Top-level 6-pillar interface consumed by the curriculum engine and UniversalWorkspace."""
    if seed is None:
        seed = random.randint(1, 1_000_000_000)

    target_subskill = subskill
    if target_subskill == "mixed" or target_subskill not in BUILDERS:
        if target_subskill in LEGACY_ALIASES:
            target_subskill = LEGACY_ALIASES[target_subskill]
        else:
            target_subskill = SUBSKILLS[seed % len(SUBSKILLS)]

    return generate_question(
        subskill=target_subskill,
        seed=seed,
        difficulty=difficulty,
        mode=mode,
        **kwargs,
    )

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_geological_timescale_hierarchy_units', '02_geological_clock_24_hour_analogy', '03_precambrian_hadean_archean_proterozoic', '05_cambrian_explosion_radiation_body_plans', '06_paleozoic_era_overview_and_major_milestones', '07_mesozoic_era_age_of_reptiles_dinosaur_dominance', '08_cenozoic_era_age_of_mammals_and_grasslands', '09_transitional_fossil_archaeopteryx_reptile_bird', '10_coelacanth_living_fossil_lobe_finned_link', '11_fossilisation_taphonomy_anoxic_sedimentation', '12_fossil_types_petrification_permineralisation', '13_fossil_types_mould_and_cast_mechanisms', '16_relative_dating_law_of_superposition', '18_relative_dating_igneous_cross_cutting_intrusion', '21_uranium_lead_dating_deep_time_chronology', '22_potassium_argon_dating_volcanic_ash_layers', '23_carbon_dating_limitations_beyond_50000_years', '24_sedimentary_rock_stratigraphy_correlation', '25_deductive_reasoning_in_paleontology', '26_continental_drift_hypothesis_alfred_wegener', '27_plate_tectonics_lithosphere_convection_currents', '28_biogeographic_fossil_evidence_glossopteris', '29_biogeographic_fossil_evidence_mesosaurus', '30_biogeographic_fossil_evidence_lystrosaurus', '31_glacial_sediment_striation_gondwana_evidence', '32_pangea_breakup_three_phase_chronology', '33_mass_extinction_definition_and_ecological_impact', '34_big_five_ordovician_silurian_glaciation', '35_big_five_late_devonian_ocean_anoxia', '36_big_five_permian_triassic_the_great_dying', '37_big_five_triassic_jurassic_central_atlantic_magma', '38_big_five_cretaceous_paleogene_k_pg_asteroid', '39_k_pg_deccan_traps_flood_volcanism_theory', '40_iridium_anomaly_evidence_k_pg_boundary', '41_ongoing_sixth_anthropocene_mass_extinction', '44_karoo_supergroup_therapsid_transitional_succession', '45_west_coast_fossil_park_langebaanweg', '46_klasies_river_caves_anatomically_modern_humans', '47_fossil_tourism_economic_empowerment_maropeng', '48_south_african_heritage_protection_legislation_sahra', '49_capstone_history_of_life_geological_synthesis', '50_diagnostic_autopsy_evolutionary_history_misconceptions'])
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

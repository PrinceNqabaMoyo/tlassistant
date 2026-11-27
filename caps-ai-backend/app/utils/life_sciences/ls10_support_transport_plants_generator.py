"""Grade 10 Life Sciences: Support and Transport Systems in Plants Question Generator.

Fully aligned with South African National Curriculum Standards:
- Term 2 Topic: Support and transport systems in plants
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Subskills 01-14 backed by Campbell Curated Plate master="plant_leaf" (exceeds min 12 requirement)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_support_transport_plants_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls10_support_transport_plants_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "leaf_anatomy": "01_leaf_anatomy_waxy_cuticle_desiccation_barrier",
    "cuticle": "01_leaf_anatomy_waxy_cuticle_desiccation_barrier",
    "palisade_mesophyll": "03_leaf_anatomy_palisade_mesophyll_chlorenchyma",
    "spongy_mesophyll": "04_leaf_anatomy_spongy_mesophyll_air_spaces",
    "stomata": "11_leaf_anatomy_guard_cells_chloroplast_turgor",
    "dicot_root": "15_monocot_vs_dicot_root_systems_fibrous_vs_taproot",
    "root_hairs": "17_root_hair_cell_osmotic_adaptations",
    "casparian_strip": "19_endodermis_casparian_strip_suberin_barrier",
    "dicot_stem": "22_dicot_stem_vascular_bundles_concentric_ring",
    "secondary_growth": "24_secondary_growth_vascular_cambium_wood_and_bark",
    "annual_rings": "25_annual_rings_spring_vs_autumn_wood_dendrochronology",
    "transpiration": "26_transpiration_definition_and_cuticular_vs_stomatal",
    "temperature_transpiration": "27_transpiration_environmental_factor_temperature",
    "light_transpiration": "28_transpiration_environmental_factor_light_intensity",
    "wind_transpiration": "29_transpiration_environmental_factor_wind_air_movement",
    "humidity_transpiration": "30_transpiration_environmental_factor_relative_humidity",
    "potometer": "34_potometer_bubble_distance_transpiration_rate_calculation",
    "potometer_experiment": "35_potometer_controlled_investigation_fair_testing",
    "wilting": "37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems",
    "apoplast_symplast": "38_water_uptake_pathways_apoplast_symplast_vacuolar",
    "root_pressure": "39_root_pressure_active_mineral_pumping_osmosis",
    "guttation": "40_guttation_hydathodes_vs_dew_condensation",
    "capillarity": "41_capillarity_adhesion_cohesion_in_xylem_vessels",
    "transpiration_pull": "42_transpiration_pull_dixon_joly_cohesion_tension_theory",
    "translocation": "43_phloem_translocation_mass_flow_source_to_sink",
    "xerophytes": "44_xerophytic_structural_adaptations_reduced_transpiration",
    "girdling_experiment": "48_bark_ringing_girdling_experiment_phloem_swelling",
    "capstone_transport": "49_capstone_integrated_water_transport_soil_to_atmosphere",
    "diagnostic_transport": "50_diagnostic_misconception_autopsy_plant_transport",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 10 Support and Transport Systems in Plants."""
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
        matched = [s for s in ORDERED_SUBSKILLS if subskill in s]
        chosen_subskill = matched[0] if matched else r.choice(ORDERED_SUBSKILLS)

    builder_fn = BUILDERS[chosen_subskill]
    q = builder_fn(seed=seed, mode=mode)

    q["term"] = 2
    q["grade"] = 10
    q["subject"] = "Life Sciences"
    q["topic"] = "Support and transport systems in plants"
    q["caps_weight_percent"] = 20
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade10_life_sciences_support_transport_plants"

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with legacy test harnesses."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['15_monocot_vs_dicot_root_systems_fibrous_vs_taproot', '16_root_zones_root_cap_meristem_elongation_maturation', '17_root_hair_cell_osmotic_adaptations', '18_root_cortex_parenchyma_storage_intercellular_pathways', '19_endodermis_casparian_strip_suberin_barrier', '20_endodermal_passage_cells_opposite_xylem_arms', '21_stele_pericycle_lateral_root_formation', '22_dicot_stem_vascular_bundles_concentric_ring', '23_monocot_stem_scattered_vascular_bundles_closed', '24_secondary_growth_vascular_cambium_wood_and_bark', '25_annual_rings_spring_vs_autumn_wood_dendrochronology', '26_transpiration_definition_and_cuticular_vs_stomatal', '28_transpiration_environmental_factor_light_intensity', '29_transpiration_environmental_factor_wind_air_movement', '30_transpiration_environmental_factor_relative_humidity', '31_stomata_guard_cell_potassium_ion_turgor_mechanism', '32_transpiration_rate_comparative_environmental_matrix', '33_potometer_apparatus_setup_and_airtight_precautions', '35_potometer_controlled_investigation_fair_testing', '36_weight_potometer_evaporative_water_loss_measurement', '37_wilting_turgor_loss_vs_plasmolysis_in_herbaceous_stems', '38_water_uptake_pathways_apoplast_symplast_vacuolar', '39_root_pressure_active_mineral_pumping_osmosis', '40_guttation_hydathodes_vs_dew_condensation', '41_capillarity_adhesion_cohesion_in_xylem_vessels', '42_transpiration_pull_dixon_joly_cohesion_tension_theory', '43_phloem_translocation_mass_flow_source_to_sink', '44_xerophytic_structural_adaptations_reduced_transpiration', '45_hydrophytic_vs_xerophytic_anatomical_comparison', '46_practical_investigation_cobalt_chloride_paper_leaf_surfaces', '47_practical_investigation_celery_eosin_dye_xylem_tracing', '48_bark_ringing_girdling_experiment_phloem_swelling', '49_capstone_integrated_water_transport_soil_to_atmosphere', '50_diagnostic_misconception_autopsy_plant_transport'])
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

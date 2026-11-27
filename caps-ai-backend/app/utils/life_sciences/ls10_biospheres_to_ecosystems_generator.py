"""Life Sciences Grade 10 Term 3: Biospheres to Ecosystems Dedicated 50-Archetype Generator.

Fully grounded in:
- curriculum_docs_auto/LifeSciences_Gr10/Term 3/01. Biospheres to ecosystems.md
- South African National Curriculum Statement Standards for Grade 10 Life Sciences (Term 3)

Diagram Policy:
- VECTOR_2D_OR_GRAPH (using seed-varied inline vector SVGs for ecological pyramids,
  food webs, carbon/nitrogen/water/oxygen biogeochemical cycles, and climate charts).

Implements the 6-pillar contract with 50 distinct semantic archetypes (01 to 50):
01_biosphere_interconnected_spheres
02_sa_biomes_overview_climate_determinants
03_fynbos_biome_fire_ecology
04_succulent_karoo_biome_adaptations
05_nama_karoo_biome_semi_desert
06_savanna_biome_grass_tree_balance
07_grassland_biome_sweet_sour_veld
08_forest_biome_canopy_stratification
09_thicket_biome_spekboom
10_desert_biome_extremes
11_marine_aquatic_biomes
12_freshwater_lotic_vs_lentic
13_abiotic_physiographic_aspect_slope_altitude
14_abiotic_edaphic_soil_texture_ph
15_abiotic_light_photoperiod
16_abiotic_temperature_adaptations
17_abiotic_water_availability_plant_types
18_abiotic_atmospheric_gases_dissolved_oxygen
19_abiotic_wind_effects
20_biotic_producers_autotrophs
21_biotic_consumers_trophic_roles
22_biotic_decomposers_saprophytes
23_ecological_organisation_levels
24_biome_climate_chart_interpretation
25_diagnostic_misconception_biomes_abiotic
26_energy_flow_solar_capture_unidirectional
27_food_chain_linear_trophic_transfer
28_food_web_complexity_and_connectivity
29_trophic_levels_t1_to_t4_roles
30_ecological_pyramid_of_numbers_upright_inverted
31_ecological_pyramid_of_biomass_dry_mass
32_ecological_pyramid_of_energy_invariable_upright
33_lindeman_ten_percent_energy_rule_math
34_trophic_efficiency_metabolic_heat_dissipation
35_hydrological_water_cycle_pathways
36_carbon_cycle_fixation_and_respiration
37_carbon_cycle_fossil_fuel_combustion_ocean_sink
38_enhanced_greenhouse_effect_climate_forcing
39_nitrogen_cycle_atmospheric_fixation_rhizobium
40_nitrogen_cycle_nitrification_nitrosomonas_nitrobacter
41_nitrogen_cycle_assimilation_and_denitrification
42_oxygen_cycle_photosynthesis_vs_respiration
43_decomposers_and_saprophytes_nutrient_recycling
44_ecotourism_opportunities_in_south_africa
45_ecotourism_environmental_impacts_mitigation
46_alien_invasive_species_impact_on_biomes
47_fire_as_an_ecological_driver_in_fynbos_grassland
48_indigenous_knowledge_veldfire_management
49_capstone_ecosystem_energy_and_nutrient_synthesis
50_diagnostic_misconception_trophic_and_nutrient_misconceptions
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls10_biospheres_to_ecosystems_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_biospheres_to_ecosystems_archetypes_26_50 import (
    BUILDERS_26_50,
)

BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

ORDERED_SUBSKILLS: List[str] = [
    "01_biosphere_interconnected_spheres",
    "02_sa_biomes_overview_climate_determinants",
    "03_fynbos_biome_fire_ecology",
    "04_succulent_karoo_biome_adaptations",
    "05_nama_karoo_biome_semi_desert",
    "06_savanna_biome_grass_tree_balance",
    "07_grassland_biome_sweet_sour_veld",
    "08_forest_biome_canopy_stratification",
    "09_thicket_biome_spekboom",
    "10_desert_biome_extremes",
    "11_marine_aquatic_biomes",
    "12_freshwater_lotic_vs_lentic",
    "13_abiotic_physiographic_aspect_slope_altitude",
    "14_abiotic_edaphic_soil_texture_ph",
    "15_abiotic_light_photoperiod",
    "16_abiotic_temperature_adaptations",
    "17_abiotic_water_availability_plant_types",
    "18_abiotic_atmospheric_gases_dissolved_oxygen",
    "19_abiotic_wind_effects",
    "20_biotic_producers_autotrophs",
    "21_biotic_consumers_trophic_roles",
    "22_biotic_decomposers_saprophytes",
    "23_ecological_organisation_levels",
    "24_biome_climate_chart_interpretation",
    "25_diagnostic_misconception_biomes_abiotic",
    "26_energy_flow_solar_capture_unidirectional",
    "27_food_chain_linear_trophic_transfer",
    "28_food_web_complexity_and_connectivity",
    "29_trophic_levels_t1_to_t4_roles",
    "30_ecological_pyramid_of_numbers_upright_inverted",
    "31_ecological_pyramid_of_biomass_dry_mass",
    "32_ecological_pyramid_of_energy_invariable_upright",
    "33_lindeman_ten_percent_energy_rule_math",
    "34_trophic_efficiency_metabolic_heat_dissipation",
    "35_hydrological_water_cycle_pathways",
    "36_carbon_cycle_fixation_and_respiration",
    "37_carbon_cycle_fossil_fuel_combustion_ocean_sink",
    "38_enhanced_greenhouse_effect_climate_forcing",
    "39_nitrogen_cycle_atmospheric_fixation_rhizobium",
    "40_nitrogen_cycle_nitrification_nitrosomonas_nitrobacter",
    "41_nitrogen_cycle_assimilation_and_denitrification",
    "42_oxygen_cycle_photosynthesis_vs_respiration",
    "43_decomposers_and_saprophytes_nutrient_recycling",
    "44_ecotourism_opportunities_in_south_africa",
    "45_ecotourism_environmental_impacts_mitigation",
    "46_alien_invasive_species_impact_on_biomes",
    "47_fire_as_an_ecological_driver_in_fynbos_grassland",
    "48_indigenous_knowledge_veldfire_management",
    "49_capstone_ecosystem_energy_and_nutrient_synthesis",
    "50_diagnostic_misconception_trophic_and_nutrient_misconceptions",
]

SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "elementary_trophic_calculation": "33_lindeman_ten_percent_energy_rule_math",
    "elementary_ecological_pyramid": "32_ecological_pyramid_of_energy_invariable_upright",
    "elementary_abiotic_edaphic_factors": "14_abiotic_edaphic_soil_texture_ph",
    "elementary_nutrient_cycles": "36_carbon_cycle_fixation_and_respiration",
    "elementary_biomes_identification": "02_sa_biomes_overview_climate_determinants",
    "compound_ecosystem_analysis": "49_capstone_ecosystem_energy_and_nutrient_synthesis",
}

ARCHETYPES: Dict[str, Dict[str, Any]] = {
    subskill: {
        "id": subskill,
        "name": subskill.replace("_", " ").title(),
        "phase": 1 if i < 25 else 2,
    }
    for i, subskill in enumerate(ORDERED_SUBSKILLS)
}


def get_subskills() -> List[str]:
    return list(ORDERED_SUBSKILLS)


def _resolve_subskill(subskill: Optional[str]) -> str:
    if not subskill:
        return ORDERED_SUBSKILLS[0]
    if subskill in BUILDERS:
        return subskill
    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    for s in ORDERED_SUBSKILLS:
        if s.startswith(subskill) or subskill in s:
            return s
    return ORDERED_SUBSKILLS[0]


def generate_question(seed: int = 101, subskill: Optional[str] = None) -> Dict[str, Any]:
    resolved = _resolve_subskill(subskill)
    builder = BUILDERS.get(resolved, BUILDERS[ORDERED_SUBSKILLS[0]])
    return builder(seed)


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    effective_seed = seed if seed is not None else random.randint(1, 1000000)
    resolved_subskill = _resolve_subskill(subskill)
    builder = BUILDERS.get(resolved_subskill, BUILDERS[ORDERED_SUBSKILLS[0]])
    return builder(effective_seed)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['32_ecological_pyramid_of_energy_invariable_upright', '35_hydrological_water_cycle_pathways', '36_carbon_cycle_fixation_and_respiration', '39_nitrogen_cycle_atmospheric_fixation_rhizobium', '42_oxygen_cycle_photosynthesis_vs_respiration'])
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

"""Grade 11 Life Sciences: Biodiversity of Plants Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 11 Term 1 Topic: Biodiversity of plants
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_biodiversity_plants_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_biodiversity_plants_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "plantae_characteristics": "01_plantae_shared_characteristics_and_kingdom_membership",
    "four_divisions": "02_four_divisions_identified_from_whole_plant_forms",
    "classification_criteria": "03_division_classification_criteria_vascular_organs_reproduction_water",
    "cladogram_sequence": "04_cladogram_sequence_of_divisions_from_algal_ancestor",
    "cladogram_vascular": "05_cladogram_vascular_tissue_innovation",
    "cladogram_seeds": "06_cladogram_seed_and_pollen_innovation",
    "cladogram_flowers": "07_cladogram_flower_and_fruit_innovation",
    "terrestrial_transition": "08_aquatic_to_terrestrial_transition_adaptations",
    "bryophyte_thallus": "09_bryophyte_thallus_rhizoids_no_true_organs",
    "bryophyte_size_limit": "10_bryophyte_lack_of_vascular_tissue_limits_size",
    "bryophyte_gametophyte": "11_bryophyte_gametophyte_dominance_dependent_sporophyte",
    "bryophyte_fertilisation": "12_bryophyte_motile_sperm_need_water_for_fertilisation",
    "pteridophyte_organs": "13_pteridophyte_true_organs_frond_rhizome_adventitious_roots",
    "pteridophyte_sori": "14_pteridophyte_sori_sporangia_and_spores",
    "pteridophyte_vascular": "15_pteridophyte_vascular_tissue_height_and_range",
    "pteridophyte_sporophyte": "16_pteridophyte_sporophyte_dominance_and_prothallus_limits",
    "gymnosperm_organs": "17_gymnosperm_true_organs_needle_leaves_cuticle",
    "gymnosperm_cones": "18_gymnosperm_cones_naked_seeds_wind_pollination",
    "gymnosperm_tracheids": "19_gymnosperm_tracheids_without_vessels_softwood",
    "gymnosperm_uses": "20_gymnosperm_representatives_and_pine_commercial_use",
    "pine_adaptations": "21_pine_cold_habitat_and_winged_seed_dispersal_adaptations",
    "pine_alien_status": "22_pine_alien_status_and_water_competition_with_indigenous_vegetation",
    "angiosperm_features": "23_angiosperm_defining_features_dominant_sporophyte_and_fruit",
    "root_systems": "24_angiosperm_tap_versus_fibrous_root_systems",
    "stem_and_leaves": "25_angiosperm_nodes_internodes_and_leaf_cuticle",
    "water_dependence": "26_water_dependence_gradient_bryophytes_to_angiosperms",
    "alternation_generations": "27_alternation_of_generations_ploidy_and_process_terms",
    "chromosome_number": "28_chromosome_number_through_the_life_cycle_calculation",
    "dominant_generation": "29_dominant_generation_comparison_across_divisions",
    "reproduction_tradeoffs": "30_asexual_versus_sexual_reproduction_trade_offs_in_plants",
    "flower_whorls": "31_flower_whorls_calyx_corolla_androecium_gynoecium",
    "stamen_structure": "32_stamen_structure_anther_filament_and_pollen_production",
    "pistil_structure": "33_pistil_structure_stigma_style_ovary_and_ovules",
    "flower_perianth": "34_receptacle_pedicel_and_perianth_of_the_flower",
    "pollination_definition": "35_pollination_definition_self_versus_cross_and_genetic_diversity",
    "preventing_self_pollination": "36_mechanisms_preventing_self_pollination",
    "insect_pollination": "37_insect_pollinated_flower_adaptations",
    "bird_pollination": "38_bird_pollinated_flower_adaptations",
    "wind_pollination": "39_wind_pollinated_flower_adaptations",
    "identify_pollinator": "40_identify_pollination_agent_from_floral_structure",
    "pollen_grains": "41_pollen_grain_surface_and_quantity_wind_versus_animal",
    "double_fertilisation": "42_fertilisation_pollen_tube_and_double_fertilisation",
    "seed_fruit_origin": "43_seed_and_fruit_origin_from_ovule_and_ovary",
    "dicot_seed": "44_dicotyledon_seed_testa_cotyledons_plumule_radicle",
    "monocot_seed": "45_monocotyledon_seed_endosperm_and_monocot_dicot_contrast",
    "seed_banks": "46_seed_banks_purpose_and_storage_conditions",
    "seeds_as_food": "47_seeds_as_food_pulses_grains_and_endemic_crops",
    "phylogenetic_trees": "48_phylogenetic_tree_common_ancestors_and_divergence_times",
    "seed_investigation": "49_investigation_seed_germination_requirements_and_controls",
    "flower_investigation": "50_investigation_pollen_tube_germination_and_flower_dissection",
}


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 11 Biodiversity of plants."""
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

    q["term"] = 1
    q["grade"] = 11
    q["subject"] = "Life Sciences"
    q["topic"] = "Biodiversity of plants"
    q["caps_weight_percent"] = 15
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade11_life_sciences_biodiversity_plants"

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with test harnesses and generator registry."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

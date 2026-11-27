"""
Unified Generator for Grade 12 Life Sciences:
Topic: 'Human evolution' (Term 3).

Exposes 50 distinct semantic subskills:
  - 01–25: Handled in ls12_human_evolution_archetypes_01_25.py
  - 26–50: Handled in ls12_human_evolution_archetypes_26_50.py
"""
from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences import (
    ls12_human_evolution_archetypes_01_25 as a01_25,
    ls12_human_evolution_archetypes_26_50 as a26_50,
)

ARCHETYPES: Dict[str, Callable[[int], Dict[str, Any]]] = {
    # 01–25
    "01_taxonomic_classification_order_primates_family_hominidae": a01_25.archetype_01_taxonomic_classification_order_primates_family_hominidae,
    "02_primate_morphological_adaptations_hands_and_vision": a01_25.archetype_02_primate_morphological_adaptations_hands_and_vision,
    "03_primate_brain_and_reproductive_traits": a01_25.archetype_03_primate_brain_and_reproductive_traits,
    "04_shared_anatomical_traits_humans_and_african_apes": a01_25.archetype_04_shared_anatomical_traits_humans_and_african_apes,
    "05_genetic_homology_and_molecular_phylogeny": a01_25.archetype_05_genetic_homology_and_molecular_phylogeny,
    "06_primate_locomotion_modes": a01_25.archetype_06_primate_locomotion_modes,
    "07_bipedalism_adaptive_advantages_savannah_hypothesis": a01_25.archetype_07_bipedalism_adaptive_advantages_savannah_hypothesis,
    "08_foramen_magnum_position_and_spinal_articulation": a01_25.archetype_08_foramen_magnum_position_and_spinal_articulation,
    "09_vertebral_column_curvature_s_curve_vs_c_curve": a01_25.archetype_09_vertebral_column_curvature_s_curve_vs_c_curve,
    "10_pelvic_girdle_morphology_bowl_shaped_vs_elongated": a01_25.archetype_10_pelvic_girdle_morphology_bowl_shaped_vs_elongated,
    "11_femur_carrying_angle_and_valgus_knee": a01_25.archetype_11_femur_carrying_angle_and_valgus_knee,
    "12_foot_morphology_longitudinal_arches_and_hallux": a01_25.archetype_12_foot_morphology_longitudinal_arches_and_hallux,
    "13_limb_proportions_intermembral_index": a01_25.archetype_13_limb_proportions_intermembral_index,
    "14_centre_of_gravity_alignment": a01_25.archetype_14_centre_of_gravity_alignment,
    "15_skull_comparative_overview_ape_vs_human": a01_25.archetype_15_skull_comparative_overview_ape_vs_human,
    "16_facial_prognathism_and_orthognathism": a01_25.archetype_16_facial_prognathism_and_orthognathism,
    "17_cranial_capacity_evolutionary_trend": a01_25.archetype_17_cranial_capacity_evolutionary_trend,
    "18_dental_arcade_shape_parabolic_vs_rectangular": a01_25.archetype_18_dental_arcade_shape_parabolic_vs_rectangular,
    "19_dentition_canines_and_diastema": a01_25.archetype_19_dentition_canines_and_diastema,
    "20_palate_depth_and_masticatory_musculature": a01_25.archetype_20_palate_depth_and_masticatory_musculature,
    "21_brow_ridge_and_cranial_vault": a01_25.archetype_21_brow_ridge_and_cranial_vault,
    "22_sagittal_crest_and_chewing_forces": a01_25.archetype_22_sagittal_crest_and_chewing_forces,
    "23_mandible_size_and_chin_development": a01_25.archetype_23_mandible_size_and_chin_development,
    "24_cranial_index_and_post_orbital_constriction": a01_25.archetype_24_cranial_index_and_post_orbital_constriction,
    "25_brain_reorganisation_brocas_and_wernickes_areas": a01_25.archetype_25_brain_reorganisation_brocas_and_wernickes_areas,

    # 26–50
    "26_genus_ardipithecus_ramidus_traits": a26_50.archetype_26_genus_ardipithecus_ramidus_traits,
    "27_australopithecus_afarensis_lucy_and_laetoli": a26_50.archetype_27_australopithecus_afarensis_lucy_and_laetoli,
    "28_australopithecus_africanus_taung_child": a26_50.archetype_28_australopithecus_africanus_taung_child,
    "29_australopithecus_africanus_mrs_ples": a26_50.archetype_29_australopithecus_africanus_mrs_ples,
    "30_australopithecus_africanus_little_foot": a26_50.archetype_30_australopithecus_africanus_little_foot,
    "31_australopithecus_sediba_malapa_fossil": a26_50.archetype_31_australopithecus_sediba_malapa_fossil,
    "32_homo_habilis_handy_man_and_oldowan_tools": a26_50.archetype_32_homo_habilis_handy_man_and_oldowan_tools,
    "33_homo_erectus_migration_and_fire_control": a26_50.archetype_33_homo_erectus_migration_and_fire_control,
    "34_homo_neanderthalensis_cold_adaptations_and_culture": a26_50.archetype_34_homo_neanderthalensis_cold_adaptations_and_culture,
    "35_homo_naledi_rising_star_cave": a26_50.archetype_35_homo_naledi_rising_star_cave,
    "36_homo_sapiens_anatomical_modernity_and_symbolism": a26_50.archetype_36_homo_sapiens_anatomical_modernity_and_symbolism,
    "37_cradle_of_humankind_geological_formation": a26_50.archetype_37_cradle_of_humankind_geological_formation,
    "38_sterkfontein_caves_discoveries_and_scientists": a26_50.archetype_38_sterkfontein_caves_discoveries_and_scientists,
    "39_swartkrans_and_kromdraai_robust_paranthropus": a26_50.archetype_39_swartkrans_and_kromdraai_robust_paranthropus,
    "40_florisbad_and_klasies_river_mouth_sites": a26_50.archetype_40_florisbad_and_klasies_river_mouth_sites,
    "41_blombos_cave_and_pinnacle_point_symbolic_culture": a26_50.archetype_41_blombos_cave_and_pinnacle_point_symbolic_culture,
    "42_east_african_rift_valley_fossil_sites": a26_50.archetype_42_east_african_rift_valley_fossil_sites,
    "43_out_of_africa_hypothesis_fossil_evidence": a26_50.archetype_43_out_of_africa_hypothesis_fossil_evidence,
    "44_multiregional_hypothesis_and_scientific_evaluation": a26_50.archetype_44_multiregional_hypothesis_and_scientific_evaluation,
    "45_mitochondrial_dna_mtdna_molecular_clock": a26_50.archetype_45_mitochondrial_dna_mtdna_molecular_clock,
    "46_y_chromosome_dna_and_patrilineal_ancestry": a26_50.archetype_46_y_chromosome_dna_and_patrilineal_ancestry,
    "47_african_genetic_diversity_and_founder_effects": a26_50.archetype_47_african_genetic_diversity_and_founder_effects,
    "48_stone_tool_cultures_technological_evolution": a26_50.archetype_48_stone_tool_cultures_technological_evolution,
    "49_hominin_phylogenetic_tree_interpretation": a26_50.archetype_49_hominin_phylogenetic_tree_interpretation,
    "50_fossil_dating_techniques_radiometric_and_relative": a26_50.archetype_50_fossil_dating_techniques_radiometric_and_relative,
}

ARCHETYPE_KEYS: List[str] = list(ARCHETYPES.keys())


def generate(
    subskill: Optional[str] = None,
    subskill_id: Optional[str] = None,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generates a single question variant for Grade 12 Life Sciences: Human evolution."""
    actual_seed = seed if seed is not None else random.randint(1000, 99999)
    target = subskill or subskill_id or kwargs.get("archetype")

    if not target or target not in ARCHETYPES:
        rng = random.Random(actual_seed)
        target = rng.choice(ARCHETYPE_KEYS)

    builder = ARCHETYPES[target]
    payload = builder(actual_seed)
    payload["seed"] = actual_seed
    return payload


def generate_variant(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Compatibility wrapper returning a single variant payload."""
    return generate(subskill=subskill, seed=seed, **kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of 50 subskill IDs."""
    return list(ARCHETYPE_KEYS)


def get_topic_archetypes() -> Dict[str, Any]:
    """Returns archetype inventory for registry discovery."""
    return {
        "topic": "Human evolution",
        "grade": "12",
        "subject": "Life Sciences",
        "archetypes": list(ARCHETYPE_KEYS),
        "count": len(ARCHETYPE_KEYS),
    }

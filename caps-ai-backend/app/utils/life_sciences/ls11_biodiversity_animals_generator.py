"""Grade 11 Life Sciences: Biodiversity of Animals Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 11 Term 1 Topic: Biodiversity of animals
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_biodiversity_animals_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_biodiversity_animals_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "animalia_characteristics": "01_animalia_defining_characteristics_multicellular_heterotrophic_motile",
    "animal_cladogram": "02_animal_cladogram_evolutionary_milestones_and_nodes",
    "tissue_milestone": "03_cladogram_tissue_layer_milestone_and_phyla",
    "symmetry_milestone": "04_cladogram_symmetry_and_cephalisation_milestone",
    "coelom_milestone": "05_cladogram_coelom_and_through_gut_milestone",
    "segmentation_milestone": "06_cladogram_segmentation_milestone_annelida_arthropoda_chordata",
    "asymmetry": "07_body_symmetry_asymmetry_porifera_definition_and_examples",
    "radial_symmetry": "08_body_symmetry_radial_cnidaria_sessile_lifestyle",
    "bilateral_symmetry": "09_body_symmetry_bilateral_active_directional_locomotion",
    "cephalisation_definition": "10_cephalisation_anterior_sensory_concentration_and_brain",
    "cephalisation_advantage": "11_cephalisation_evolutionary_advantage_in_active_foraging_and_defence",
    "germ_layers": "12_germ_layers_primary_ectoderm_and_endoderm_differentiation",
    "diploblastic": "13_diploblastic_body_plan_cnidaria_mesoglea",
    "triploblastic": "14_triploblastic_body_plan_mesoderm_innovation_and_derivatives",
    "germ_layer_complexity": "15_diploblastic_versus_triploblastic_structural_complexity_comparison",
    "porifera_cellular": "16_cellular_grade_of_porifera_without_true_germ_layers",
    "acoelomate": "17_acoelomate_body_plan_platyhelminthes_solid_mesenchyme",
    "pseudocoelomate": "18_pseudocoelomate_body_plan_unlined_cavity_nematoda",
    "coelomate": "19_true_coelomate_body_plan_mesodermal_peritoneal_lining",
    "coelom_peristalsis": "20_coelom_advantages_hydrostatic_skeleton_and_independent_gut_peristalsis",
    "coelom_cushioning": "21_coelom_advantages_organ_cushioning_and_circulatory_transport",
    "blind_gut": "22_blind_ending_gut_single_opening_intake_and_egestion",
    "blind_gut_limitations": "23_blind_gut_limitations_on_feeding_rate_and_specialisation",
    "through_gut": "24_through_gut_two_openings_mouth_and_anus_efficiency",
    "gut_specialisation": "25_through_gut_regional_specialisation_stomach_intestines_crop_gizzard",
    "porifera_anatomy": "26_phylum_porifera_sessile_filter_feeding_choanocytes_and_spicules",
    "cnidaria_lifecycle": "27_phylum_cnidaria_polyp_and_medusa_dimorphic_lifecycle",
    "cnidocytes": "28_phylum_cnidaria_cnidocytes_nematocysts_prey_capture_and_defence",
    "planaria_anatomy": "29_phylum_platyhelminthes_free_living_planaria_anatomy",
    "tapeworm_adaptations": "30_phylum_platyhelminthes_parasitic_tapeworm_adaptations_scolex_proglottids",
    "annelida_segmentation": "31_phylum_annelida_metameric_segmentation_and_hydrostatic_movement",
    "annelida_circulation": "32_phylum_annelida_closed_circulatory_system_dorsal_ventral_vessels_hearts",
    "arthropoda_exoskeleton": "33_phylum_arthropoda_chitinous_waterproof_exoskeleton_and_terrestrial_success",
    "arthropoda_moulting": "34_phylum_arthropoda_ecdysis_moulting_and_growth_constraints",
    "arthropoda_appendages": "35_phylum_arthropoda_jointed_appendages_and_tagmata_specialisation",
    "arthropoda_haemocoel": "36_phylum_arthropoda_haemocoel_and_open_circulatory_system",
    "chordata_hallmarks": "37_phylum_chordata_four_hallmarks_notochord_nerve_cord_pharyngeal_slits_tail",
    "vertebral_column": "38_vertebrate_axial_support_notochord_replaced_by_vertebral_column",
    "circulatory_systems": "39_open_versus_closed_circulatory_systems_comparative_table",
    "surface_area_volume": "40_surface_area_to_volume_ratio_calculation_and_scaling_effects",
    "diffusion_gas_exchange": "41_surface_area_to_volume_flatworms_and_annelids_diffusion_gas_exchange",
    "thermoregulation": "42_thermoregulation_ectotherms_versus_endotherms_in_chordata",
    "pollination_importance": "43_invertebrate_pollination_ecological_keystone_and_crop_food_security",
    "pollinator_decline": "44_invertebrate_pollinator_decline_and_threats_to_agricultural_yields",
    "decomposition": "45_invertebrate_decomposition_detritus_to_humus_and_nutrient_recycling",
    "earthworm_soil_aeration": "46_earthworm_soil_aeration_burrowing_tunnels_drainage_and_root_penetration",
    "invertebrate_vectors": "47_invertebrate_parasites_and_vectors_agricultural_and_human_diseases",
    "phyla_matrix": "48_animal_phyla_diagnostic_comparison_matrix",
    "phylogenetic_trees": "49_phylogenetic_tree_interpretation_divergence_nodes_and_sister_taxa",
    "body_plan_misconceptions": "50_diagnostic_misconception_autopsy_body_plans_and_phylum_identifications",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 11 Biodiversity of animals."""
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
    q["topic"] = "Biodiversity of animals"
    q["caps_weight_percent"] = 15
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade11_life_sciences_biodiversity_animals"

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with test harnesses and generator registry."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

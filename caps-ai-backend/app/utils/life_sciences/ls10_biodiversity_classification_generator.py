"""Grade 10 Life Sciences: Biodiversity and Classification Question Generator.

Fully aligned with South African National Curriculum Standards:
- Term 3 Topic: Biodiversity and classification
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic SymPy/Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_biodiversity_classification_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls10_biodiversity_classification_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "biodiversity_levels": "01_biodiversity_definition_and_three_hierarchical_levels",
    "megadiverse": "02_south_africa_megadiverse_country_and_high_endemism",
    "biodiversity_hotspots": "03_global_biodiversity_hotspots_in_south_africa",
    "endemism": "04_endemism_concept_and_red_data_list_conservation",
    "threats_to_biodiversity": "05_anthropogenic_threats_to_biodiversity_in_south_africa",
    "history_classification": "06_history_of_classification_aristotle_to_linnaeus",
    "linnaean_hierarchy": "07_linnaean_taxonomic_hierarchy_ranks_domain_to_species",
    "species_concept": "08_species_biological_definition_and_reproductive_isolation",
    "binomial_nomenclature": "09_binomial_nomenclature_naming_rules_and_typography",
    "binomial_roots": "10_binomial_nomenclature_linguistic_roots_and_taxa",
    "dichotomous_key_logic": "11_dichotomous_key_structure_and_binary_branching_logic",
    "dichotomous_invertebrates": "12_dichotomous_key_specimen_identification_invertebrates",
    "dichotomous_plants": "13_dichotomous_key_specimen_identification_plants",
    "constructing_key": "14_constructing_a_dichotomous_key_from_phenotypic_traits",
    "identification_matrix": "15_identification_matrix_table_vs_branching_flowchart",
    "prokaryote_vs_eukaryote": "16_prokaryote_vs_eukaryote_cellular_architecture_comparison",
    "prokaryotic_ultrastructure": "17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes",
    "eukaryotic_compartments": "18_eukaryotic_compartmentalization_organelles_and_nucleus",
    "classification_history": "19_two_kingdom_to_five_kingdom_classification_history",
    "five_kingdoms_overview": "20_whittaker_five_kingdom_diagnostic_criteria_overview",
    "biological_drawings": "21_biological_drawings_conventions_and_scale_line_rules",
    "indigenous_knowledge": "22_indigenous_knowledge_systems_traditional_plant_classification",
    "biopiracy": "23_biopiracy_and_protection_of_indigenous_botanical_knowledge",
    "quadrat_sampling": "24_biodiversity_sampling_quadrats_and_transects_fieldwork",
    "binomial_misconceptions": "25_diagnostic_misconception_autopsy_binomial_rules_and_ranks",
    "monera_morphology": "26_kingdom_monera_bacterial_morphology_cocci_bacilli_spirilla",
    "monera_nutrition": "27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic",
    "beneficial_bacteria": "28_beneficial_bacteria_nitrogen_fixation_and_biotechnology",
    "pathogenic_bacteria": "29_pathogenic_bacteria_tuberculosis_cholera_and_antibiotics",
    "protista_overview": "30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview",
    "protist_locomotion": "31_protist_protozoa_locomotion_amoeba_paramecium_euglena",
    "protist_algae": "32_protist_algae_autotrophic_chloroplasts_and_phytoplankton",
    "fungi_structure": "33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls",
    "fungal_nutrition": "34_fungal_nutrition_saprophytic_extracellular_digestion",
    "fungal_ecology": "35_fungal_ecological_role_decomposers_and_nutrient_recycling",
    "fungal_symbiosis": "36_fungal_symbioses_mycorrhizae_and_lichens",
    "plantae_overview": "37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose",
    "bryophytes": "38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance",
    "pteridophytes": "39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem",
    "gymnosperms": "40_plant_evolution_gymnosperms_naked_seeds_and_cones",
    "angiosperms": "41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization",
    "animalia_symmetry": "42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry",
    "invertebrate_phyla": "43_invertebrate_phyla_porifera_cnidaria_platyhelminthes_annelida",
    "arthropods": "44_arthropod_classes_insects_arachnids_crustaceans_myriapods",
    "chordate_characteristics": "45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits",
    "vertebrate_classes": "46_vertebrate_classes_fish_amphibians_reptiles_birds_mammals",
    "phylogenetic_trees": "47_phylogenetic_trees_reading_common_ancestors_and_clades",
    "cladograms": "48_cladogram_construction_synapomorphies_and_derived_traits",
    "three_domains": "49_three_domain_system_woese_ribosomal_rna_tree_of_life",
    "kingdoms_misconceptions": "50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 10 Biodiversity and classification."""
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

    q["term"] = 3
    q["grade"] = 10
    q["subject"] = "Life Sciences"
    q["topic"] = "Biodiversity and classification"
    q["caps_weight_percent"] = 20
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade10_life_sciences_biodiversity_classification"

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with test harnesses and generator registry."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_biodiversity_definition_and_three_hierarchical_levels', '02_south_africa_megadiverse_country_and_high_endemism', '06_history_of_classification_aristotle_to_linnaeus', '07_linnaean_taxonomic_hierarchy_ranks_domain_to_species', '10_binomial_nomenclature_linguistic_roots_and_taxa', '11_dichotomous_key_structure_and_binary_branching_logic', '14_constructing_a_dichotomous_key_from_phenotypic_traits', '15_identification_matrix_table_vs_branching_flowchart', '16_prokaryote_vs_eukaryote_cellular_architecture_comparison', '17_prokaryotic_cell_ultrastructure_nucleoid_plasmids_ribosomes', '18_eukaryotic_compartmentalization_organelles_and_nucleus', '19_two_kingdom_to_five_kingdom_classification_history', '20_whittaker_five_kingdom_diagnostic_criteria_overview', '21_biological_drawings_conventions_and_scale_line_rules', '23_biopiracy_and_protection_of_indigenous_botanical_knowledge', '24_biodiversity_sampling_quadrats_and_transects_fieldwork', '25_diagnostic_misconception_autopsy_binomial_rules_and_ranks', '27_kingdom_monera_bacterial_nutrition_autotrophic_vs_heterotrophic', '30_kingdom_protista_polyphyletic_eukaryotic_diversity_overview', '32_protist_algae_autotrophic_chloroplasts_and_phytoplankton', '33_kingdom_fungi_hyphae_mycelium_and_chitinous_cell_walls', '34_fungal_nutrition_saprophytic_extracellular_digestion', '35_fungal_ecological_role_decomposers_and_nutrient_recycling', '37_kingdom_plantae_diagnostic_features_chlorophyll_cellulose', '38_plant_evolution_bryophytes_nonvascular_gametophyte_dominance', '39_plant_evolution_pteridophytes_seedless_vascular_xylem_phloem', '40_plant_evolution_gymnosperms_naked_seeds_and_cones', '41_plant_evolution_angiosperms_flowers_fruits_and_double_fertilization', '42_kingdom_animalia_tissue_differentiation_and_radial_vs_bilateral_symmetry', '45_chordate_characteristics_notochord_dorsal_nerve_cord_pharyngeal_slits', '47_phylogenetic_trees_reading_common_ancestors_and_clades', '48_cladogram_construction_synapomorphies_and_derived_traits', '49_three_domain_system_woese_ribosomal_rna_tree_of_life', '50_diagnostic_misconception_autopsy_five_kingdoms_and_phylogeny'])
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

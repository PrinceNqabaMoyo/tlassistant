"""Grade 11 Life Sciences: Biodiversity and Classification of Microorganisms Question Generator.

Fully aligned with South African National Curriculum Standards:
- Term 1 Topic: Biodiversity and classification of microorganisms
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls11_microorganisms_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls11_microorganisms_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "five_kingdoms": "01_five_kingdoms_and_virus_placement_acellularity",
    "bacteriophage": "02_bacteriophage_structure_capsid_and_nucleic_core",
    "hiv_structure": "03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase",
    "influenza": "04_influenza_virus_structure_ha_na_spikes_antigenic_drift",
    "viral_replication": "05_viral_replication_lytic_vs_lysogenic_cycle",
    "bacterial_shapes": "06_bacterial_morphology_cocci_bacilli_spirilla_vibrio",
    "bacterial_ultrastructure": "07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome",
    "plasmids": "08_bacterial_plasmids_and_horizontal_gene_transfer",
    "bacterial_motility": "09_bacterial_motility_flagellum_proton_gradient",
    "binary_fission": "10_bacterial_binary_fission_and_exponential_growth",
    "endospores": "11_bacterial_endospore_formation_and_survival",
    "bacterial_nutrition": "12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic",
    "protista_overview": "13_protista_overview_unicellular_eukaryotes_and_polyphyly",
    "amoeba": "14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles",
    "paramecium": "15_paramecium_caudatum_ciliary_propulsion_oral_groove",
    "euglena": "16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot",
    "phytoplankton": "17_phytoplankton_diatoms_dinoflagellates_marine_primary_production",
    "agar_algae": "18_algae_seaweeds_agar_extraction_gelidium",
    "fungi_structure": "19_fungi_structural_organization_hyphae_mycelium_chitin",
    "bread_mould": "20_rhizopus_stolonifer_bread_mould_anatomy_sporangia",
    "yeast_budding": "21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity",
    "fungal_nutrition": "22_fungal_saprotrophic_nutrition_extracellular_enzymes",
    "decomposers": "23_ecological_decomposers_carbon_and_nutrient_recycling",
    "nitrogen_cycle": "24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers",
    "symbiosis": "25_symbiotic_triad_mutualism_commensalism_parasitism",
    "lichens": "26_lichens_fungal_algal_photobiont_mutualism_pioneer_species",
    "mycorrhizae": "27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae",
    "gut_microbiome": "28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase",
    "alcoholic_fermentation": "29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine",
    "lactic_fermentation": "30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas",
    "insulin_production": "31_recombinant_dna_technology_human_insulin_production_in_ecoli",
    "penicillin_discovery": "32_antibiotic_discovery_alexander_fleming_penicillium_notatum",
    "antibiotic_mechanisms": "33_mechanisms_of_antibiotic_action_bacterial_targets",
    "antibiotic_resistance": "34_evolution_of_antibiotic_resistance_selection_and_superbugs",
    "antivirals": "35_antivirals_vs_antibiotics_selective_toxicity_limitations",
    "plant_immunity": "36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid",
    "animal_first_line": "37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator",
    "phagocytosis": "38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis",
    "antibodies": "39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding",
    "b_lymphocytes": "40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells",
    "t_lymphocytes": "41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells",
    "vaccines": "42_vaccination_primary_vs_secondary_immune_response_graph",
    "active_passive_immunity": "43_active_vs_passive_immunity_natural_and_artificial",
    "hiv_aids": "44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction",
    "tuberculosis": "45_pathogenic_bacterial_disease_tuberculosis_and_dots_program",
    "cholera": "46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration",
    "malaria": "47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control",
    "fungal_diseases": "48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot",
    "kirby_bauer": "49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay",
    "mould_growth_factors": "50_investigation_environmental_factors_agar_growth_temperature_moisture",
}


def get_subskills() -> List[str]:
    """Returns the ordered list of all 50 subskills for Grade 11 Biodiversity and classification of microorganisms."""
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
    q["topic"] = "Biodiversity and classification of microorganisms"
    q["caps_weight_percent"] = 18
    q["suggested_duration_mins"] = 3
    q["subskill"] = chosen_subskill
    q["generator_key"] = "grade11_life_sciences_microorganisms"

    return q


def generate(seed: int, subskill: Optional[str] = None, mode: str = "practice", **kwargs: Any) -> Dict[str, Any]:
    """Wrapper function for compatibility with test harnesses and generator registry."""
    return generate_question(seed=seed, subskill=subskill, mode=mode)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_five_kingdoms_and_virus_placement_acellularity', '02_bacteriophage_structure_capsid_and_nucleic_core', '03_hiv_virion_architecture_envelope_gp120_reverse_transcriptase', '04_influenza_virus_structure_ha_na_spikes_antigenic_drift', '05_viral_replication_lytic_vs_lysogenic_cycle', '06_bacterial_morphology_cocci_bacilli_spirilla_vibrio', '07_bacterial_cell_ultrastructure_peptidoglycan_nucleoid_ribosome', '08_bacterial_plasmids_and_horizontal_gene_transfer', '09_bacterial_motility_flagellum_proton_gradient', '11_bacterial_endospore_formation_and_survival', '12_bacterial_nutritional_modes_autotrophic_vs_heterotrophic', '13_protista_overview_unicellular_eukaryotes_and_polyphyly', '14_amoeba_proteus_pseudopodia_phagocytosis_vacuoles', '15_paramecium_caudatum_ciliary_propulsion_oral_groove', '16_euglena_gracilis_mixotrophy_pellicle_flagellum_eyespot', '17_phytoplankton_diatoms_dinoflagellates_marine_primary_production', '18_algae_seaweeds_agar_extraction_gelidium', '19_fungi_structural_organization_hyphae_mycelium_chitin', '20_rhizopus_stolonifer_bread_mould_anatomy_sporangia', '21_yeast_saccharomyces_cerevisiae_budding_and_unicellularity', '22_fungal_saprotrophic_nutrition_extracellular_enzymes', '23_ecological_decomposers_carbon_and_nutrient_recycling', '24_nitrogen_cycle_rhizobium_root_nodules_and_nitrifiers', '25_symbiotic_triad_mutualism_commensalism_parasitism', '26_lichens_fungal_algal_photobiont_mutualism_pioneer_species', '27_mycorrhizal_associations_endomycorrhizae_ectomycorrhizae', '28_gut_microbiome_escherichia_coli_vitamin_k_ruminant_cellulase', '29_biotechnology_yeast_alcoholic_fermentation_bread_beer_wine', '30_biotechnology_lactic_acid_fermentation_cheese_yoghurt_maas', '31_recombinant_dna_technology_human_insulin_production_in_ecoli', '32_antibiotic_discovery_alexander_fleming_penicillium_notatum', '33_mechanisms_of_antibiotic_action_bacterial_targets', '34_evolution_of_antibiotic_resistance_selection_and_superbugs', '35_antivirals_vs_antibiotics_selective_toxicity_limitations', '36_plant_immune_defences_cuticle_phytoalexins_salicylic_acid', '37_animal_first_line_defences_skin_lysozyme_mucociliary_escalator', '38_phagocytosis_macrophages_pseudopodia_phagolysosome_lysis', '39_antigen_antibody_interaction_y_shaped_immunoglobulin_binding', '40_b_lymphocyte_clonal_selection_plasma_cells_and_memory_cells', '41_t_lymphocyte_immunity_cd4_helper_cells_and_cd8_killer_cells', '42_vaccination_primary_vs_secondary_immune_response_graph', '43_active_vs_passive_immunity_natural_and_artificial', '44_pathogenic_viral_disease_hiv_aids_transmission_and_cd4_destruction', '45_pathogenic_bacterial_disease_tuberculosis_and_dots_program', '46_pathogenic_bacterial_disease_cholera_vibrio_and_oral_rehydration', '47_pathogenic_protist_disease_malaria_plasmodium_and_vector_control', '48_pathogenic_fungal_diseases_candida_thrush_and_athletes_foot', '49_investigation_kirby_bauer_antibiotic_disc_diffusion_assay', '50_investigation_environmental_factors_agar_growth_temperature_moisture'])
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

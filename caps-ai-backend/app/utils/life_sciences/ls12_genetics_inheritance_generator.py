"""Grade 12 Life Sciences: Genetics and Inheritance Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 12 Term 1 Topic: Genetics and inheritance (Chapter 5)
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / Graph diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_genetics_inheritance_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls12_genetics_inheritance_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    # Legacy topic subskills & common aliases
    "terminology": "01_genetic_terminology_genes_alleles_loci_homozygous_heterozygous",
    "genotype_phenotype": "02_genotype_versus_phenotype_definitions_and_distinctions",
    "mendel_laws": "04_mendels_first_law_of_segregation_meiotic_separation_of_alleles",
    "segregation": "04_mendels_first_law_of_segregation_meiotic_separation_of_alleles",
    "dominance": "05_mendels_second_law_of_dominance_masking_of_recessive_alleles",
    "monohybrid_cross": "06_monohybrid_cross_complete_dominance_homozygous_dominant_x_recessive",
    "monohybrid": "07_monohybrid_cross_complete_dominance_heterozygous_f1_self_cross_3_to_1",
    "test_cross": "08_test_cross_backcross_to_determine_unknown_dominant_genotype",
    "incomplete_dominance": "09_incomplete_dominance_intermediate_blending_snapdragons_1_2_1_ratio",
    "co_dominance": "10_co_dominance_simultaneous_expression_roan_coat_colour_cattle",
    "blood_groups": "12_abo_blood_groups_six_genotypes_to_four_phenotypes_mapping",
    "abo_blood": "12_abo_blood_groups_six_genotypes_to_four_phenotypes_mapping",
    "paternity": "14_paternity_dispute_resolution_using_abo_blood_group_exclusion",
    "rhesus_factor": "15_rhesus_blood_factor_rh_positive_vs_rh_negative_inheritance",
    "sex_determination": "17_sex_determination_human_karyotype_autosomes_vs_gonosomes_xx_xy",
    "sex_linked": "19_sex_linked_inheritance_x_chromosome_non_homologous_region",
    "haemophilia": "20_haemophilia_inheritance_carrier_mother_and_unaffected_father_cross",
    "colour_blindness": "22_red_green_colour_blindness_sex_linked_recessive_pedigree_and_punnett",
    "independent_assortment": "23_mendels_third_law_of_independent_assortment_meiotic_orientation",
    "dihybrid_cross": "25_dihybrid_cross_16_cell_punnett_square_classic_9_3_3_1_ratio",
    "dihybrid": "25_dihybrid_cross_16_cell_punnett_square_classic_9_3_3_1_ratio",
    "pedigree": "28_pedigree_symbols_and_conventions_males_females_mating_generations",
    "pedigree_diagram": "28_pedigree_symbols_and_conventions_males_females_mating_generations",
    "autosomal_dominant": "29_pedigree_interpretation_autosomal_dominant_trait_evidence",
    "autosomal_recessive": "30_pedigree_interpretation_autosomal_recessive_trait_carrier_parents",
    "x_linked_pedigree": "31_pedigree_interpretation_x_linked_recessive_trait_haemophilia",
    "biotechnology": "38_biotechnology_definition_traditional_versus_modern_genetic_engineering",
    "recombinant_dna": "39_recombinant_dna_technology_restriction_enzymes_and_sticky_ends",
    "insulin_production": "41_industrial_production_of_human_insulin_using_transformed_e_coli",
    "gmo": "42_genetically_modified_crops_bt_maize_insect_resistance_endotoxin",
    "bt_maize": "42_genetically_modified_crops_bt_maize_insect_resistance_endotoxin",
    "cloning": "45_reproductive_cloning_scnt_somatic_cell_nuclear_transfer_dolly",
    "therapeutic_cloning": "46_therapeutic_cloning_embryonic_stem_cells_and_tissue_regeneration",
    "stem_cells": "47_stem_cells_pluripotent_embryonic_versus_multipotent_adult_stem_cells",
    "human_genome": "48_human_genome_project_goals_findings_and_personalized_medicine",
    "genetic_counselling": "49_genetic_counselling_amniocentesis_karyotyping_and_risk_assessment",
    "mtdna": "50_mitochondrial_dna_mtdna_maternal_inheritance_and_african_origins",
}


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    if not subskill or subskill in ("mixed", "auto", "compound", "all"):
        return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]

    if subskill in BUILDERS:
        return subskill

    if subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]

    s_clean = subskill.strip().lower()
    for k in ORDERED_SUBSKILLS:
        if s_clean == k.lower():
            return k
    for k in ORDERED_SUBSKILLS:
        if s_clean in k.lower():
            return k

    # Numerical matching (e.g. "1" or "01")
    if s_clean.isdigit():
        num = int(s_clean)
        if 1 <= num <= len(ORDERED_SUBSKILLS):
            return ORDERED_SUBSKILLS[num - 1]

    return ORDERED_SUBSKILLS[seed % len(ORDERED_SUBSKILLS)]


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)

    chosen_subskill = _resolve_subskill(subskill, actual_seed)
    builder_fn = BUILDERS[chosen_subskill]

    question = builder_fn(actual_seed, mode=mode)
    question["difficulty"] = difficulty
    return question


def generate_batch(
    count: int = 10,
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Generates a batch of distinct seeded questions."""
    base_seed = seed if seed is not None else random.randint(1, 1_000_000_000)
    questions: List[Dict[str, Any]] = []
    for i in range(count):
        q = generate(
            subskill=subskill,
            difficulty=difficulty,
            mode=mode,
            seed=base_seed + i,
            **kwargs,
        )
        questions.append(q)
    return questions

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
generate_batch = _auto2_wrap_pedagogy(generate_batch)

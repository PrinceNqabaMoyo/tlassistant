"""Grade 12 Life Sciences: Meiosis Topic Generator.

Central router coordinating 50 distinct semantic subskills across:
- Chromosomal organization (chromosomes, chromatids, centromeres, homologous pairs, autosomes vs gonosomes)
- Meiosis I: Prophase I synapsis, bivalents, chiasmata, crossing over (Campbell Curated Plate: 'meiosis_crossing_over')
- Metaphase I double row alignment, Anaphase I segregation (intact centromeres), Telophase I, Interkinesis
- Meiosis II: Prophase II orthogonal spindle, Metaphase II single file row, Anaphase II centromere cleavage, Telophase II
- Quantitative accounting (2n -> n, 4C -> 2C -> 1C, 2^n independent assortment permutations)
- Non-disjunction in Anaphase I vs II, Down syndrome (Trisomy 21), karyotype diagnostic evaluation
- Mitosis vs Meiosis comparative matrix, gametogenesis (spermatogenesis vs oogenesis), and meiotic modelling investigations

Complies with 6-Pillar Generator Contract, Zero-Shim Rule, and Zero-Leak Diagram Policy.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.life_sciences.ls12_meiosis_archetypes_01_25 import (
    build_subskill_01,
    build_subskill_02,
    build_subskill_03,
    build_subskill_04,
    build_subskill_05,
    build_subskill_06,
    build_subskill_07,
    build_subskill_08,
    build_subskill_09,
    build_subskill_10,
    build_subskill_11,
    build_subskill_12,
    build_subskill_13,
    build_subskill_14,
    build_subskill_15,
    build_subskill_16,
    build_subskill_17,
    build_subskill_18,
    build_subskill_19,
    build_subskill_20,
    build_subskill_21,
    build_subskill_22,
    build_subskill_23,
    build_subskill_24,
    build_subskill_25,
)
from app.utils.life_sciences.ls12_meiosis_archetypes_26_50 import (
    build_subskill_26,
    build_subskill_27,
    build_subskill_28,
    build_subskill_29,
    build_subskill_30,
    build_subskill_31,
    build_subskill_32,
    build_subskill_33,
    build_subskill_34,
    build_subskill_35,
    build_subskill_36,
    build_subskill_37,
    build_subskill_38,
    build_subskill_39,
    build_subskill_40,
    build_subskill_41,
    build_subskill_42,
    build_subskill_43,
    build_subskill_44,
    build_subskill_45,
    build_subskill_46,
    build_subskill_47,
    build_subskill_48,
    build_subskill_49,
    build_subskill_50,
)

BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_chromosomal_organization_chromatids_centromere": build_subskill_01,
    "02_homologous_chromosome_pairs_bivalents": build_subskill_02,
    "03_diploid_vs_haploid_states": build_subskill_03,
    "04_interphase_s_phase_dna_replication": build_subskill_04,
    "05_meiosis_overview_two_successive_divisions": build_subskill_05,
    "06_meiosis_significance_chromosome_constancy": build_subskill_06,
    "07_meiosis_site_of_occurrence_gametogenesis": build_subskill_07,
    "08_prophase_i_centrosomes_and_spindle": build_subskill_08,
    "09_prophase_i_synapsis_and_bivalent_formation": build_subskill_09,
    "10_prophase_i_chiasmata_and_crossing_over_mechanism": build_subskill_10,
    "11_crossing_over_genetic_variation_significance": build_subskill_11,
    "12_metaphase_i_equatorial_alignment": build_subskill_12,
    "13_curated_plate_homologous_pair": build_subskill_13,
    "14_curated_plate_sister_chromatids": build_subskill_14,
    "15_curated_plate_non_sister_chromatids": build_subskill_15,
    "16_curated_plate_chiasma_location": build_subskill_16,
    "17_curated_plate_centromere": build_subskill_17,
    "18_curated_plate_recombinant_chromatids": build_subskill_18,
    "19_curated_plate_non_recombinant_chromatids": build_subskill_19,
    "20_curated_plate_synapsis_timing": build_subskill_20,
    "21_curated_plate_allele_swapping_allelic_recombination": build_subskill_21,
    "22_curated_plate_frequency_of_crossover": build_subskill_22,
    "23_curated_plate_distinguishing_homologous_vs_sister": build_subskill_23,
    "24_curated_plate_chiasmata_number_variation": build_subskill_24,
    "25_curated_plate_recombination_gamete_outcome": build_subskill_25,
    "26_anaphase_i_homologous_segregation": build_subskill_26,
    "27_telophase_i_and_cytokinesis": build_subskill_27,
    "28_interkinesis_absence_of_dna_replication": build_subskill_28,
    "29_prophase_ii_spindle_orthogonal_orientation": build_subskill_29,
    "30_metaphase_ii_single_file_alignment": build_subskill_30,
    "31_anaphase_ii_centromere_cleavage": build_subskill_31,
    "32_telophase_ii_and_four_gametes_formation": build_subskill_32,
    "33_comparison_metaphase_i_vs_metaphase_ii": build_subskill_33,
    "34_comparison_anaphase_i_vs_anaphase_ii": build_subskill_34,
    "35_chromosome_number_vs_dna_mass_tracking": build_subskill_35,
    "36_mathematical_permutations_independent_assortment": build_subskill_36,
    "37_non_disjunction_definition_anaphase_i_vs_ii": build_subskill_37,
    "38_non_disjunction_anaphase_i_gamete_outcomes": build_subskill_38,
    "39_non_disjunction_anaphase_ii_gamete_outcomes": build_subskill_39,
    "40_down_syndrome_trisomy_21_fertilization": build_subskill_40,
    "41_down_syndrome_phenotypic_characteristics": build_subskill_41,
    "42_karyotype_analysis_autosomes_vs_gonosomes": build_subskill_42,
    "43_maternal_age_correlation_amniocentesis": build_subskill_43,
    "44_polyploidy_in_plants_and_agriculture": build_subskill_44,
    "45_comparative_table_mitosis_vs_meiosis": build_subskill_45,
    "46_meiosis_role_in_gametogenesis_human": build_subskill_46,
    "47_sources_of_genetic_variation_summary": build_subskill_47,
    "48_abnormal_sex_chromosome_aneuploidies": build_subskill_48,
    "49_evolutionary_significance_natural_selection": build_subskill_49,
    "50_investigation_modelling_meiosis_plasticine": build_subskill_50,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    "meiosis_stages": "05_meiosis_overview_two_successive_divisions",
    "meiosis_crossing_over": "13_curated_plate_homologous_pair",
    "crossing_over": "10_prophase_i_chiasmata_and_crossing_over_mechanism",
    "bivalents": "09_prophase_i_synapsis_and_bivalent_formation",
    "metaphase_i": "12_metaphase_i_equatorial_alignment",
    "anaphase_i": "26_anaphase_i_homologous_segregation",
    "metaphase_ii": "30_metaphase_ii_single_file_alignment",
    "anaphase_ii": "31_anaphase_ii_centromere_cleavage",
    "non_disjunction": "37_non_disjunction_definition_anaphase_i_vs_ii",
    "nondisjunction_mechanics": "37_non_disjunction_definition_anaphase_i_vs_ii",
    "down_syndrome": "40_down_syndrome_trisomy_21_fertilization",
    "karyotype": "42_karyotype_analysis_autosomes_vs_gonosomes",
    "mitosis_vs_meiosis": "45_comparative_table_mitosis_vs_meiosis",
    "gametogenesis": "46_meiosis_role_in_gametogenesis_human",
    "independent_assortment": "36_mathematical_permutations_independent_assortment",
}


def get_subskills() -> List[str]:
    """Returns all 50 registered subskill identifiers."""
    return list(SUBSKILLS)


def generate(subskill: Optional[str] = None, seed: Optional[int] = None, **kwargs: Any) -> Dict[str, Any]:
    """Central entry point implementing the 6-pillar question generator contract."""
    if seed is None:
        seed = random.randint(1, 1000000)

    if subskill is None or subskill == "all" or subskill == "mixed":
        rng = random.Random(seed)
        subskill = rng.choice(SUBSKILLS)

    resolved_subskill = LEGACY_ALIASES.get(subskill, subskill)
    builder = BUILDERS.get(resolved_subskill)
    if not builder:
        builder = BUILDERS[SUBSKILLS[0]]
        resolved_subskill = SUBSKILLS[0]

    question_data = builder(seed)

    payload: Dict[str, Any] = {
        "grade": 12,
        "subject": "Life Sciences",
        "topic": "Meiosis",
        "subskill": resolved_subskill,
        "subskill_id": resolved_subskill,
        "seed": seed,
        "mode": f"elementary_{resolved_subskill}",
        "term": 1,
        "caps_weight_percent": 11,
        "suggested_duration_mins": 5,
        "title": question_data.get("title", "Meiosis"),
        "question_text": question_data["question_text"],
        "marking_schema": question_data["marking_schema"],
        "hints": question_data["hints"],
        "correct_answer": question_data["correct_answer"],
        "expected_answer": question_data["correct_answer"],
        "worked_solution": question_data["correct_answer"],
        "diagram_spec": question_data.get("diagram_spec"),
        "misconception_tags": [
            "sister_vs_homologous_confusion",
            "anaphase_i_centromere_cleavage_fallacy",
            "meiosis_i_vs_ii_nondisjunction_outcomes",
            "mitosis_equator_vs_metaphase_i_double_row",
            "chromosome_count_vs_chromatid_count_error",
        ],
    }

    return payload


def generate_variant(subskill: str, seed: int, **kwargs: Any) -> Dict[str, Any]:
    """Generates a specific subskill question variant with fixed seed."""
    return generate(subskill=subskill, seed=seed, **kwargs)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['03_diploid_vs_haploid_states', '05_meiosis_overview_two_successive_divisions', '07_meiosis_site_of_occurrence_gametogenesis', '08_prophase_i_centrosomes_and_spindle', '09_prophase_i_synapsis_and_bivalent_formation', '10_prophase_i_chiasmata_and_crossing_over_mechanism', '11_crossing_over_genetic_variation_significance', '12_metaphase_i_equatorial_alignment', '20_curated_plate_synapsis_timing', '21_curated_plate_allele_swapping_allelic_recombination', '23_curated_plate_distinguishing_homologous_vs_sister', '25_curated_plate_recombination_gamete_outcome', '26_anaphase_i_homologous_segregation', '27_telophase_i_and_cytokinesis', '28_interkinesis_absence_of_dna_replication', '29_prophase_ii_spindle_orthogonal_orientation', '30_metaphase_ii_single_file_alignment', '31_anaphase_ii_centromere_cleavage', '32_telophase_ii_and_four_gametes_formation', '33_comparison_metaphase_i_vs_metaphase_ii', '34_comparison_anaphase_i_vs_anaphase_ii', '37_non_disjunction_definition_anaphase_i_vs_ii', '38_non_disjunction_anaphase_i_gamete_outcomes', '39_non_disjunction_anaphase_ii_gamete_outcomes', '40_down_syndrome_trisomy_21_fertilization', '41_down_syndrome_phenotypic_characteristics', '42_karyotype_analysis_autosomes_vs_gonosomes', '45_comparative_table_mitosis_vs_meiosis', '46_meiosis_role_in_gametogenesis_human', '47_sources_of_genetic_variation_summary', '49_evolutionary_significance_natural_selection', '50_investigation_modelling_meiosis_plasticine'])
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
generate_variant = _auto2_wrap_pedagogy(generate_variant)

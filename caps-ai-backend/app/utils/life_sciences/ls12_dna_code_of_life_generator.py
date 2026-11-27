"""Grade 12 Life Sciences: DNA The Code of Life Question Generator.

Fully aligned with South African National Curriculum Standards:
- Grade 12 Term 1 Topic: DNA The code of life (Chapter 1)
- 50 discrete semantic subskills (01-25 in archetypes_01_25.py, 26-50 in archetypes_26_50.py)
- Vector 2D / diagram specs (inline SVG diagrams with seed variation)
- Zero LLM calls, 100% deterministic Python logic.
- Complies with 6-Pillar Generator Contract.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls12_dna_code_of_life_archetypes_01_25 import BUILDERS_01_25
from app.utils.life_sciences.ls12_dna_code_of_life_archetypes_26_50 import BUILDERS_26_50

BUILDERS: Dict[str, Any] = {**BUILDERS_01_25, **BUILDERS_26_50}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(BUILDERS.keys())
AVAILABLE_SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(BUILDERS.keys())

LEGACY_ALIASES: Dict[str, str] = {
    # Legacy topic subskills & common aliases
    "nucleotide_structure": "01_nucleotide_structure_phosphate_deoxyribose_nitrogenous_base",
    "purines_pyrimidines": "02_purines_adenine_guanine_versus_pyrimidines_thymine_cytosine",
    "base_pairing": "04_complementary_base_pairing_hydrogen_bonds_two_vs_three",
    "chargaff_rules": "06_chargaffs_rules_base_percentage_calculations_purine_pyrimidine_ratio",
    "dna_replication": "17_semi_conservative_dna_replication_timing_in_interphase_s_phase",
    "replication_fork": "19_dna_replication_fork_leading_and_lagging_template_strands",
    "dna_profiling": "23_dna_profiling_non_coding_vntr_and_str_short_tandem_repeats",
    "gel_electrophoresis": "25_gel_electrophoresis_agarose_matrix_molecular_size_separation",
    "forensics": "26_forensic_investigation_crime_scene_dna_suspect_band_matching",
    "paternity": "27_paternity_testing_maternal_and_paternal_band_origin_deduction",
    "central_dogma": "31_central_dogma_of_molecular_biology_dna_transcription_translation",
    "transcription": "32_transcription_rna_polymerase_binding_promoter_unwinding_locus",
    "mrna": "12_messenger_rna_mrna_linear_transcript_and_codons",
    "trna": "13_transfer_rna_trna_cloverleaf_anticodon_and_amino_acid_site",
    "translation": "38_translation_ribosomal_subunits_assembly_at_aug_start_codon",
    "protein_synthesis": "31_central_dogma_of_molecular_biology_dna_transcription_translation",
    "mutations": "45_gene_mutation_definition_and_environmental_mutagens_uv_radiation",
    "point_mutation": "47_point_mutation_missense_mutation_single_amino_acid_substitution",
    "frameshift_mutation": "49_frameshift_mutation_nucleotide_insertion_or_deletion_cascade",
    "sickle_cell": "50_sickle_cell_anaemia_mutation_b_globin_gag_to_gtg_valine_substitution",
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

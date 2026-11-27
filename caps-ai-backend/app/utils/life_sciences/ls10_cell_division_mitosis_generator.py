"""Grade 10 Life Sciences Term 1: Cell Division (Mitosis) Dedicated 50-Archetype Generator.

Fully aligned with South African National Curriculum Standards:
- Grounded in curriculum_docs_auto/LifeSciences_Gr10/Term 1/02. Cell division.md
- 50 distinct semantic archetypes across 2 modular files:
    * archetypes_01_25: Campbell Curated Plates (mitosis_stages) and Interphase/Cytokinesis
    * archetypes_26_50: Asexual Reproduction, Cancer Biology, Oncology, and Calculations
- Zero generic shims, zero LLM calls, 100% deterministic Python logic.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.life_sciences.ls10_cell_division_mitosis_archetypes_01_25 import (
    BUILDERS as BUILDERS_01_25,
)
from app.utils.life_sciences.ls10_cell_division_mitosis_archetypes_26_50 import (
    BUILDERS as BUILDERS_26_50,
)

BUILDERS: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

SUBSKILLS: List[str] = list(BUILDERS.keys())
ARCHETYPES: List[str] = list(SUBSKILLS)
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
AVAILABLE_SUBSKILLS: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    "mitosis_stages": "01_prophase_stage_identification",
    "mitosis": "01_prophase_stage_identification",
    "diagram": "01_prophase_stage_identification",
    "diagram_label": "01_prophase_stage_identification",
    "stage_identification": "01_prophase_stage_identification",
    "chromosome_behavior": "02_metaphase_equatorial_alignment",
    "mitosis_significance": "25_biological_significance_growth_and_repair",
    "cytokinesis_plant_animal": "23_plant_cytokinesis_cell_plate_phragmoplast",
    "cancer_cell_cycle": "28_cancer_uncontrolled_mitotic_proliferation",
    "mitosis_stages_grid": "01_prophase_stage_identification",
}


def get_subskills() -> List[Dict[str, str]]:
    """Return catalog of all 50 semantic subskills with readable names and descriptions."""
    items: List[Dict[str, str]] = []
    for s_id in SUBSKILLS:
        clean_title = s_id.split("_", 1)[1].replace("_", " ").title() if "_" in s_id else s_id
        items.append({
            "id": s_id,
            "name": clean_title,
            "description": f"Grade 10 Life Sciences mastery: {clean_title}",
        })
    return items


def generate_question(
    subskill: Optional[str] = None,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    mode: str = "practice",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single deterministic question for a requested subskill."""
    if seed is None:
        seed = random.randint(1, 1_000_000_000)

    target_subskill = subskill
    if target_subskill in LEGACY_ALIASES:
        target_subskill = LEGACY_ALIASES[target_subskill]

    if not target_subskill or target_subskill not in BUILDERS:
        target_subskill = SUBSKILLS[seed % len(SUBSKILLS)]

    builder_fn = BUILDERS[target_subskill]
    q = builder_fn(seed=seed, mode=mode)
    q["difficulty"] = difficulty
    return q


def generate(
    subskill: str = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Top-level 6-pillar interface consumed by the curriculum engine and UniversalWorkspace."""
    if seed is None:
        seed = random.randint(1, 1_000_000_000)

    target_subskill = subskill
    if target_subskill == "mixed" or target_subskill not in BUILDERS:
        if target_subskill in LEGACY_ALIASES:
            target_subskill = LEGACY_ALIASES[target_subskill]
        else:
            target_subskill = SUBSKILLS[seed % len(SUBSKILLS)]

    return generate_question(
        subskill=target_subskill,
        seed=seed,
        difficulty=difficulty,
        mode=mode,
        **kwargs,
    )

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['16_cell_cycle_interphase_duration_proportions', '20_chromosome_anatomy_sister_chromatids', '21_karyotype_diploid_somatic_human_cells', '22_plant_vs_animal_mitosis_centrioles', '23_plant_cytokinesis_cell_plate_phragmoplast', '24_animal_cytokinesis_cleavage_furrow', '28_cancer_uncontrolled_mitotic_proliferation', '30_benign_vs_malignant_tumor_capsule', '32_angiogenesis_in_solid_tumors', '33_carcinogen_classification_and_dna_damage', '36_viral_carcinogens_hpv_and_cervical_cancer', '38_conventional_treatment_surgical_resection', '39_conventional_treatment_ionizing_radiation', '40_conventional_treatment_cytotoxic_chemotherapy', '42_indigenous_medicine_sutherlandia_frutescens', '43_indigenous_medicine_hypoxis_hemerocallidea', '45_lifestyle_risk_reduction_strategies'])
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

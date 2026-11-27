"""Grade 10 Business Studies - Term 2 - Topic 19: Entrepreneurial qualities.
Central 50-Archetype Dispatcher & Generator Module.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade10_business_studies.term_2.entrepreneurial_qualities_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_business_studies.term_2.entrepreneurial_qualities_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)
from app.utils.grade10_business_studies.term_2.entrepreneurial_qualities_legacy_generator import (
    generate_entrepreneurial_qualities as generate_legacy_questions,
)

# ---------------------------------------------------------------------------
# Master 50-Archetype Registry
# ---------------------------------------------------------------------------

ARCHETYPE_BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
ARCHETYPE_BUILDERS.update(BUILDERS_01_25)
ARCHETYPE_BUILDERS.update(BUILDERS_26_50)

ALL_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = ALL_SUBSKILLS
ARCHETYPES: List[str] = ALL_SUBSKILLS
VALID_SUBSKILLS: List[str] = ALL_SUBSKILLS
AVAILABLE_SUBSKILLS: List[str] = ALL_SUBSKILLS


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype subskills."""
    return list(ALL_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns all 50 archetype subskills for curriculum manifest alignment."""
    return list(ALL_SUBSKILLS)


def generate(
    seed: Optional[int] = None,
    subskill_id: Optional[str] = None,
    subskill: Optional[str] = None,
    archetype: Optional[str] = None,
    mode: Optional[str] = None,
    count: int = 1,
    difficulty: str = "medium",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Primary 6-pillar generator dispatcher for Grade 10 Business Studies Entrepreneurial Qualities.

    Args:
        seed: Deterministic integer seed.
        subskill_id: Specific subskill identifier (01_... to 50_...).
        subskill: Alias for subskill_id.
        archetype: Alias for subskill_id.
        mode: Optional mode filter.
        count: Number of questions.
        difficulty: Question difficulty setting.
        **kwargs: Optional parameter forwarding.

    Returns:
        Fully-formed question dictionary conforming to the 6-pillar contract.
    """
    if seed is None:
        seed = random.randint(100, 999_999)

    rng = random.Random(seed)

    target_subskill = (
        subskill_id
        or subskill
        or archetype
        or (mode if mode in ARCHETYPE_BUILDERS else None)
    )

    if target_subskill and target_subskill in ARCHETYPE_BUILDERS:
        builder = ARCHETYPE_BUILDERS[target_subskill]
    else:
        chosen_subskill = rng.choice(ALL_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]

    return builder(seed)


def generate_single_archetype(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a single question for a given archetype subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}. Must be one of {len(ALL_SUBSKILLS)} archetypes.")
    return ARCHETYPE_BUILDERS[subskill_id](seed)


def generate_variant(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a question variant for a specific subskill (test suite alias)."""
    return generate_single_archetype(subskill_id, seed)


def generate_batch(subskill_id: str, count: int = 5, start_seed: int = 100) -> List[Dict[str, Any]]:
    """Generates a batch of distinct variants for a given subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}")
    return [ARCHETYPE_BUILDERS[subskill_id](start_seed + i) for i in range(count)]


def generate_questions(
    seed: Optional[int] = None,
    count: int = 1,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Multi-item generator adapter."""
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)
    questions = []
    for _ in range(count):
        s = rng.randint(1, 1_000_000)
        questions.append(generate(seed=s, subskill_id=subskill, **kwargs))
    return questions


# Backward compatibility alias for legacy route registrations
generate_entrepreneurial_qualities = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['12_quality_calculated_risk_taking_vs_gambling', '15_quality_persistence_in_achieving_goals', '23_quality_high_degree_of_commitment_and_dedication', '27_distinction_entrepreneur_vs_intrapreneur_resource_ownership', '28_intrapreneurship_corporate_innovation_benefits', '35_role_in_economy_gdp_growth_and_wealth_generation', '39_case_study_basetsana_kumalo_media_venture', '40_case_study_herman_mashaba_black_like_me', '41_case_study_dr_judy_dlamini_medical_and_retail', '42_case_study_evaluating_entrepreneurial_weaknesses', '43_case_study_remediating_poor_risk_management', '44_case_study_remediating_lack_of_perseverance', '45_case_study_remediating_authoritarian_leadership', '46_self_assessment_personal_entrepreneurial_audit', '47_self_assessment_swot_of_personal_qualities', '48_overcoming_fear_of_failure_and_mindset_shift'])
_AUTO1_DOMAIN = 'Business Studies'
_AUTO1_ENTROPY_WIRED = True

def _auto1_wrap_gen(_orig_fn):
    def _wrapped(*args, **kwargs):
        _seed = kwargs.get('seed')
        if _seed is None:
            for _a in args:
                if isinstance(_a, int) and not isinstance(_a, bool):
                    _seed = _a
                    break
        _eff_seed = _seed if _seed is not None else 101
        _res = _orig_fn(*args, **kwargs)
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS:
                _auto1_apply_sa_ctx(_q, _eff_seed + _idx, _AUTO1_DOMAIN)
        if isinstance(_res, dict):
            if isinstance(_res.get('questions'), list):
                for _idx, _q in enumerate(_res['questions']):
                    _maybe_ctx(_q, _idx)
            else:
                _maybe_ctx(_res, 0)
        elif isinstance(_res, list):
            for _idx, _q in enumerate(_res):
                _maybe_ctx(_q, _idx)
        return _res
    _wrapped.__name__ = getattr(_orig_fn, '__name__', '_wrapped')
    _wrapped._wrapped_func = _orig_fn
    return _wrapped
generate = _auto1_wrap_gen(generate)
generate_batch = _auto1_wrap_gen(generate_batch)
generate_entrepreneurial_qualities = _auto1_wrap_gen(generate_entrepreneurial_qualities)
generate_questions = _auto1_wrap_gen(generate_questions)
generate_single_archetype = _auto1_wrap_gen(generate_single_archetype)
generate_variant = _auto1_wrap_gen(generate_variant)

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
generate_entrepreneurial_qualities = _auto2_wrap_pedagogy(generate_entrepreneurial_qualities)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

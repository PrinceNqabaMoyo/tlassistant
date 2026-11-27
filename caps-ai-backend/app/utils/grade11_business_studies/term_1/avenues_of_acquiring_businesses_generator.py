"""Grade 11 Business Studies - Term 1 - Topic 7: Avenues of acquiring businesses.
Central 50-Archetype Dispatcher and 6-Pillar Generator Module.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
- 100% Deterministic Python execution (random.Random(seed))
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade11_business_studies.term_1.avenues_of_acquiring_businesses_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_business_studies.term_1.avenues_of_acquiring_businesses_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)
from app.utils.grade11_business_studies.term_1.avenues_of_acquiring_businesses_legacy_generator import (
    generate as generate_legacy_questions,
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
    """Primary 6-pillar generator dispatcher for Grade 11 Business Studies: Avenues of Acquiring Businesses.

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


# Backward compatibility aliases for legacy route registrations
generate_avenues_of_acquiring_businesses = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['15_franchising_definition_and_business_model_licence', '16_franchisor_vs_franchisee_roles_and_relationships', '17_franchising_as_distribution_and_marketing_system', '19_franchise_advantages_brand_recognition_and_trademarks', '20_franchise_advantages_bulk_buying_discounts', '22_franchise_advantages_easier_commercial_financing', '23_franchise_advantages_shared_national_advertising', '24_franchise_disadvantages_high_initial_setup_costs', '25_franchise_disadvantages_ongoing_royalties_burden', '28_franchise_contractual_implications_and_termination', '39_outsourcing_contractual_implications_sla_clauses', '41_lessor_vs_lessee_rights_and_responsibilities', '43_leasing_advantages_tax_deductible_operating_expenses', '46_leasing_disadvantages_no_asset_ownership_or_equity', '47_leasing_disadvantages_long_term_cost_reduces_net_profit', '48_leasing_disadvantages_treated_as_debt_by_lenders', '49_leasing_contractual_implications_terms_and_insurance', '50_comparative_avenues_decision_matrix_evaluation'])
_AUTO1_DOMAIN = 'Business Studies'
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
generate_questions = _auto1_wrap_gen(generate_questions)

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
generate_avenues_of_acquiring_businesses = _auto2_wrap_pedagogy(generate_avenues_of_acquiring_businesses)
generate_batch = _auto2_wrap_pedagogy(generate_batch)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

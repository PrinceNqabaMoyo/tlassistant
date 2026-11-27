"""Grade 11 Business Studies Term 2 Topic 10: Ethics and professionalism.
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

from app.utils.grade11_business_studies.term_2.professionalism_and_ethics_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade11_business_studies.term_2.professionalism_and_ethics_archetypes_26_50 import (
    BUILDERS_26_50,
)
from app.utils.grade11_business_studies.term_2.professionalism_and_ethics_legacy_generator import (
    generate as generate_legacy,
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


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype subskills."""
    return list(ALL_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns all 50 archetype subskills for curriculum manifest alignment."""
    return list(ALL_SUBSKILLS)


def generate(seed: Optional[int] = None, subskill_id: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
    """Primary 6-pillar generator dispatcher for Grade 11 Ethics & Professionalism.

    Args:
        seed: Deterministic integer seed.
        subskill_id: Specific subskill identifier (01_... to 50_...).
        **kwargs: Optional legacy parameter forwarding.

    Returns:
        Fully-formed question dictionary conforming to the 6-pillar contract.
    """
    if seed is None:
        seed = random.randint(100, 999_999)

    rng = random.Random(seed)

    # Legacy subskill parameter forwarding
    subskill = subskill_id or kwargs.get("subskill")
    if subskill and subskill in ARCHETYPE_BUILDERS:
        builder = ARCHETYPE_BUILDERS[subskill]
    else:
        chosen_subskill = rng.choice(ALL_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]

    return builder(seed)


def generate_single_archetype(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a single question for a given archetype subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise KeyError(f"Archetype subskill '{subskill_id}' not found in registry.")
    return ARCHETYPE_BUILDERS[subskill_id](seed)


def generate_variant(seed: int = 101, **kwargs: Any) -> Dict[str, Any]:
    """Variant dispatcher compatible with backend query params."""
    subskill_id = kwargs.get("subskill") or kwargs.get("subskill_id")
    return generate(seed=seed, subskill_id=subskill_id, **kwargs)


def generate_batch(seeds: List[int], subskill_id: Optional[str] = None) -> List[Dict[str, Any]]:
    """Generates a batch of questions across multiple seeds."""
    return [generate(seed=s, subskill_id=subskill_id) for s in seeds]


def generate_questions(seed: int = 101, count: int = 1) -> List[Dict[str, Any]]:
    """Legacy question list interface."""
    return [generate(seed=seed + i) for i in range(count)]


# Legacy router aliases
generate_ethics = generate
generate_professionalism = generate
generate_professionalism_and_ethics = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_meaning_of_ethical_behaviour', '03_differences_between_professionalism_and_ethics', '04_principles_of_ethics_competency', '05_principles_of_ethics_integrity_and_honesty', '06_principles_of_ethics_respect_and_dignity', '07_principles_of_ethics_objectivity_and_fairness', '08_principles_of_ethics_confidentiality_and_popia', '09_principles_of_ethics_transparency_and_full_disclosure', '10_principles_of_ethics_conflict_of_interest_avoidance', '11_principles_of_ethics_caring_and_social_responsibility', '12_principles_of_ethics_environmental_sustainability', '13_theories_of_ethics_consequentialist_theory', '14_theories_of_ethics_common_good_approach', '15_theories_of_ethics_rights_approach', '17_decision_making_good_vs_bad_decisions_distinction', '18_good_business_decisions_characteristics_and_examples', '19_bad_business_decisions_characteristics_and_consequences', '20_professional_business_practice_fair_wages_and_bcea', '21_professional_business_practice_overtime_and_leave', '22_professional_business_practice_safe_dignified_environment', '23_professional_business_practice_quality_goods_and_standards', '24_professional_business_practice_intellectual_property_respect', '25_professional_business_practice_equal_opportunity_access', '27_advantages_of_ethical_business_ventures_customer_loyalty', '28_advantages_of_ethical_business_ventures_staff_morale_retention', '29_advantages_of_ethical_business_ventures_legal_compliance', '30_unethical_practice_unfair_advertising_and_deception', '31_unethical_practice_rural_price_gouging_and_monopoly', '32_unethical_practice_tax_evasion_vs_tax_avoidance', '33_unethical_practice_insider_trading_and_securities_fraud', '34_unethical_practice_nepotism_and_unfair_patronage', '35_unethical_practice_bribery_corruption_and_kickbacks', '36_unethical_practice_environmental_pollution_dumping', '37_code_of_ethics_meaning_and_statutory_role', '38_code_of_ethics_core_components_and_design', '39_code_of_ethics_evaluation_and_audit_framework', '40_code_of_ethics_implementation_and_whistleblower_protection', '41_corporate_governance_king_iv_transparency', '42_corporate_governance_king_iv_accountability', '43_corporate_governance_king_iv_responsibility', '44_corporate_governance_king_iv_fairness', '45_ethical_perspectives_individual_moral_compass', '46_ethical_perspectives_cultural_and_religious_diversity', '49_strategic_alignment_ethics_sustainability_profitability', '50_master_ethics_professionalism_and_governance_synthesis'])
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
generate_batch = _auto2_wrap_pedagogy(generate_batch)
generate_ethics = _auto2_wrap_pedagogy(generate_ethics)
generate_professionalism = _auto2_wrap_pedagogy(generate_professionalism)
generate_professionalism_and_ethics = _auto2_wrap_pedagogy(generate_professionalism_and_ethics)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

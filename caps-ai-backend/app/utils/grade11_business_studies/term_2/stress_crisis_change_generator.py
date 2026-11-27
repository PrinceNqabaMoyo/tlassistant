"""Grade 11 Business Studies Term 2 Topic 9: Stress, crisis and change management.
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

from app.utils.grade11_business_studies.term_2.stress_crisis_change_archetypes_01_25 import (
    BUILDERS_01_25,
)
from app.utils.grade11_business_studies.term_2.stress_crisis_change_archetypes_26_50 import (
    BUILDERS_26_50,
)
from app.utils.grade11_business_studies.term_2.stress_crisis_change_legacy_generator import (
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
    """Primary 6-pillar generator dispatcher for Grade 11 Stress, Crisis & Change Management.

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
generate_stress = generate
generate_stress_crisis_change = generate
generate_crisis = generate
generate_change = generate

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['01_meaning_of_workplace_stress', '03_causes_of_stress_long_hours_and_shift_work', '04_causes_of_stress_incompetent_management', '05_causes_of_stress_job_insecurity_and_bullying', '06_causes_of_stress_technological_advancement', '07_causes_of_stress_inadequate_training_and_resources', '08_causes_of_stress_poor_working_conditions', '09_causes_of_stress_interpersonal_conflict_and_values', '11_effects_of_stress_productivity_and_morale', '12_effects_of_stress_decision_making_errors', '13_importance_of_stress_management_in_workplace', '14_employee_stress_management_time_management', '15_employee_stress_management_balanced_lifestyle', '16_employee_stress_management_self_awareness_and_breaks', '18_meaning_and_nature_of_workplace_crisis', '19_crisis_examples_fire_flood_and_property_loss', '20_crisis_examples_power_outages_and_load_shedding', '21_crisis_examples_machinery_breakdown_and_supply_chain', '22_crisis_examples_strikes_and_labour_unrest', '23_crisis_examples_theft_fraud_and_cyberattacks', '24_crisis_management_pre_crisis_planning_and_contingency', '27_crisis_management_stakeholder_communication', '28_crisis_management_post_crisis_debriefing_and_evaluation', '29_meaning_and_nature_of_organizational_change', '30_internal_causes_of_change_objectives_and_restructuring', '31_internal_causes_of_change_new_management_and_policies', '32_external_causes_of_change_economic_and_legal_shifts', '33_external_causes_of_change_technological_and_market_forces', '34_external_causes_of_change_social_and_political_factors', '35_major_change_retrenchment_mechanisms_and_impact', '36_major_change_unemployment_socio_economic_impact', '37_major_change_globalisation_challenges', '38_major_change_affirmative_action_and_eea_compliance', '39_business_strategies_to_deal_with_globalisation', '40_business_strategies_to_deal_with_affirmative_action', '41_kotter_step_1_establish_sense_of_urgency', '42_kotter_step_2_form_powerful_guiding_coalition', '43_kotter_step_3_create_vision_and_strategy', '44_kotter_step_4_communicate_vision', '45_kotter_step_5_empower_broad_based_action', '46_kotter_step_6_generate_short_term_wins', '47_kotter_step_7_consolidate_gains_and_produce_more_change', '48_kotter_step_8_anchor_changes_in_corporate_culture', '49_managing_employee_resistance_to_change', '50_master_stress_crisis_and_change_synthesis'])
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
generate_change = _auto2_wrap_pedagogy(generate_change)
generate_crisis = _auto2_wrap_pedagogy(generate_crisis)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_stress = _auto2_wrap_pedagogy(generate_stress)
generate_stress_crisis_change = _auto2_wrap_pedagogy(generate_stress_crisis_change)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

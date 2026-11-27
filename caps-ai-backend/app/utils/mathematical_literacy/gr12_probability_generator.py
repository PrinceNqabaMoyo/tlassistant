"""Grade 12 Mathematical Literacy - Term 3: PROBABILITY Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 3/02. Probability.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 124-145)
  - South African National Curriculum Standards (CAPS pp. 58-61)

Features:
  - 52 distinct subskill archetypes covering:
      * Probability Scale, Frequencies & Complements (Subskills 1 to 8)
      * Independent vs Dependent Events & Replacement (Subskills 9 to 16)
      * Two-Way Contingency Tables & Demographic Risk (Subskills 17 to 24)
      * Tree Diagrams & Multi-Stage Branching (Subskills 25 to 32)
      * Venn Diagrams, Sets & Overlaps (Subskills 33 to 40)
      * Fundamental Counting Principle & LOTTO Combinatorics (Subskills 41 to 46)
      * Medical Risk, Insurance Underwriting & Casino Edge (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Event / Sample Space Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Probability Interpretation [1 Mark: Accuracy]
  - Strict South African currency formatting (e.g. R 50 000,00) and comma decimals (e.g. 16,1%, 0,85).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_probability import (
    SUBSKILL_DISPATCH,
    SUBSKILL_LIST,
    SUBSKILL_METADATA,
    generate_subskill,
)

SUBSKILLS = [item[0] for item in SUBSKILL_LIST]
DISPATCH_TABLE = SUBSKILL_DISPATCH
SUBSKILLS_METADATA = SUBSKILL_METADATA


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 12 Mathematical Literacy: Probability."""
    r = random.Random(seed)
    results: List[Dict[str, Any]] = []

    for _ in range(max(1, count)):
        chosen_subskill = subskill

        if not chosen_subskill and archetype_index is not None:
            if 0 <= archetype_index < len(SUBSKILLS):
                chosen_subskill = SUBSKILLS[archetype_index]
            else:
                chosen_subskill = SUBSKILLS[archetype_index % len(SUBSKILLS)]

        if not chosen_subskill or chosen_subskill not in DISPATCH_TABLE:
            chosen_subskill = r.choice(SUBSKILLS)

        gen_fn = DISPATCH_TABLE[chosen_subskill]
        item = gen_fn(r)
        results.append(item)

    return results


def get_subskills() -> List[str]:
    """Return the list of all 52 supported subskill keys."""
    return list(SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['04_law_of_large_numbers', '07_general_addition_rule', '08_probability_scale_endpoints', '09_independent_events_classification', '10_dependent_events_without_replacement', '12_two_stage_draw_without_replacement', '13_identical_items_without_replacement', '14_at_least_one_desired_outcome', '15_testing_independence_rule', '16_gamblers_fallacy_misconception', '17_contingency_marginal_totals', '18_contingency_joint_probability', '19_contingency_conditional_probability', '20_evaluating_independence_contingency', '21_missing_cell_deduction', '23_school_pass_rates_contingency', '24_employment_by_education_qualification', '26_multiplying_along_branches', '27_summing_across_end_nodes', '28_weather_forecast_consecutive_rain', '30_three_offspring_gender_outcomes', '31_quality_control_inspection_stages', '42_pin_codes_with_repetition', '44_sa_national_lottery_odds', '46_expected_value_commercial_competitions', '47_medical_testing_false_positives', '51_sports_betting_implied_probability', '52_casino_house_edge_roulette'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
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

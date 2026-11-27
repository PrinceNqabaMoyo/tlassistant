"""Grade 11 Mathematical Literacy - Term 1: PATTERNS, RELATIONSHIPS AND REPRESENTATIONS Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr11/Term 1/01. PATTERNS RELATIONSHIPS AND REPRESENTATIONS.md
  - curriculum_source_files/Textbook_MathematicalLiteracy_Gr11_PATTERNS-RELATIONSHIPS-AND-REPRESENTATIONS.pdf
  - South African National Curriculum Standards (CAPS)

Features:
  - 52 distinct subskill archetypes covering:
      * Linear Relationships & Constant Differences (Subskills 1 to 9)
      * Inverse Proportion & Hyperbolic Curves (Subskills 10 to 18)
      * Constant Ratio & Exponential Growth/Decay (Subskills 19 to 27)
      * Step-Function Relationships & Discrete Tariffs (Subskills 28 to 36)
      * Break-Even Analysis & Business Cost Modelling (Subskills 37 to 44)
      * Two-Graph Systems, Simultaneous Comparisons & Decision Making (Subskills 45 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Concept / Method / Formula [1 Mark: Method]
      Step 2: Substitution & Intermediate Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Units [1 Mark: Accuracy]
  - Strict South African Rand formatting with 2 decimal places (e.g. R 1 250,00).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
  - Standardized diagram_spec payloads for Cartesian coordinate graphs, step functions, and break-even diagrams.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr11_patterns_relationships import DISPATCH_TABLE, SUBSKILLS


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 11 Mathematical Literacy: Patterns, Relationships and Representations."""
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
        item["subskill"] = chosen_subskill
        results.append(item)

    return results

DEFAULT_DIAGRAM_ROLE = 'context'
# All diagrams emitted by this generator specify diagram_role: "context" | "identify"

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['03_completing_missing_values_linear_input_output', '05_identifying_vertical_intercept_c_curve_trend_interpreting', '08_solving_independent_variable_given_total_dependent', '09_compare_two_linear_service_providers_using', '12_complete_missing_table_values_inverse_proportion', '16_interpreting_inverse_proportion_curve', '17_reduction_per_person_contribution_when_additional', '19_identify_constant_ratio_relationship_table_y', '21_compare_linear_growth_vs_constant_ratio', '22_exponential_population_growth_projection_urban_municipality', '23_exponential_decay_reducing_balance_depreciation_vehicle', '24_curve_trend_interpretation_identifying_exponential_curve_increasing', '25_curve_trend_interpretation_identifying_exponential_decay_decreasing', '29_reading_values_step_function_curve_trend_open', '30_explaining_why_step_function_curve_trend_consists', '35_combined_tariff_base_connection_fee_stepped', '36_compare_continuous_linear_billing_vs_stepped'])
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

"""Grade 12 Mathematical Literacy - Term 1: MEASURING WEIGHT, BMI AND MEDICINE DOSAGES Generator.

Exhaustively grounded in:
  - curriculum_docs_auto/MathematicalLiteracy_Gr12/Term 1/02. Measuring weight BMI medicine dosages.md
  - Via Afrika Mathematical Literacy Grade 12 (LB Pages 182-187)
  - South African National Curriculum Standards (CAPS pp. 71-73)

Features:
  - 52 distinct subskill archetypes covering:
      * Adult Body Mass Index (BMI) Calculations & Classifications (Subskills 1 to 8)
      * Child Growth Curves & BMI-for-Age Percentiles (Subskills 9 to 16)
      * Height & Weight Percentile Charts & Growth Benchmarks (Subskills 17 to 24)
      * Basal Metabolic Rate (BMR) & Ideal Body Weight Formulas (Subskills 25 to 32)
      * Pediatric Dosing Regimens & Liquid Suspensions (Subskills 33 to 40)
      * Historical Dosage Rules & Body Surface Area (BSA) Dosing (Subskills 41 to 46)
      * Clinical Dispensing, IV Flow Rates & Nutrition Calculations (Subskills 47 to 52)
  - Full step-by-step pedagogical worked solutions with explicit mark allocations:
      Step 1: Formula / Cutoff / Concentration Identification [1 Mark: Method]
      Step 2: Technical Substitution & Progressive Calculation [1 Mark: Method]
      Step 3: Solution Formulation & Final Units [1 Mark: Accuracy]
  - Strict South African number formatting with comma decimals and space grouping (e.g. 24,5 kg/m², 12,5 mL).
  - Strictly unique 4-option multiple-choice sets with zero duplicate choices.
  - 3-tier diagnostic pre-baked hints.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .gr12_measuring_weight_bmi_medicine_dosages import (
    BUILDERS,
    DISPATCH_TABLE,
    SUBSKILLS,
    SUBSKILLS_METADATA,
)


def generate(
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    archetype_index: Optional[int] = None,
    count: int = 1,
    **kwargs: Any
) -> List[Dict[str, Any]]:
    """Master generation entry point for Grade 12 Mathematical Literacy: Measuring Weight, BMI and Medicine Dosages."""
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
_AUTO1_STATIC_SUBSKILLS = set(['08_limitations_of_bmi_athletes_elderly', '15_age_vs_bmi_identical_value_different_status', '16_percentile_longitudinal_curve_tracking', '19_boys_weight_for_age_percentile', '20_girls_weight_for_age_percentile', '21_statistical_percentile_interpretation', '22_median_benchmark_50th_percentile_curve', '23_identifying_stunted_growth_height_deficit', '24_identifying_acute_wasting_weight_deficit', '27_aging_metabolic_rate_decline_effect', '32_biological_limitations_ideal_weight_formulas', '40_bottles_needed_for_completed_antibiotic_course', '46_clarks_vs_youngs_weight_superiority', '49_powdered_suspension_reconstitution_dilution'])
_AUTO1_DOMAIN = 'Mathematical Literacy'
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
        _req_sub = str(kwargs.get('subskill') or kwargs.get('subskill_id') or '')
        def _maybe_ctx(_q, _idx=0):
            if not isinstance(_q, dict):
                return
            _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
            if not _sub or _sub in _AUTO1_STATIC_SUBSKILLS or _req_sub in _AUTO1_STATIC_SUBSKILLS:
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

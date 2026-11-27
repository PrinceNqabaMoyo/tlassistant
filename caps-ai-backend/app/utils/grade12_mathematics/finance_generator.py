"""Grade 12 Mathematics - Financial Mathematics: 50-Archetype Deterministic Generator.
100% Aligned with South African National Curriculum Standards (CAPS Grade 12 Paper 1).
Grounded strictly in curriculum_docs_auto/Mathematics_Gr12/Term 2/01. Finance.md and Syllabus.md.
"""
from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from .finance_archetypes_01_25 import BUILDERS_01_25
from .finance_archetypes_26_50 import BUILDERS_26_50

TOPIC_ID = "grade12_mathematics"
SUBTOPIC_ID = "grade12_math_finance"
TOPIC_NAME = "Finance"
CURRICULUM_REFERENCE = "Grade 12 Mathematics > Term 2 > Finance (Paper 1)"

ARCHETYPE_BUILDERS: Dict[str, Any] = {
    **BUILDERS_01_25,
    **BUILDERS_26_50,
}

ORDERED_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = list(ORDERED_SUBSKILLS)

LEGACY_ALIAS_MAP: Dict[str, str] = {
    "future_value_annuity": "01_future_value_annuity_monthly_investment",
    "present_value_annuity": "11_present_value_annuity_home_loan_monthly_payment",
    "sinking_fund": "22_sinking_fund_monthly_deposit_calculation",
    "effective_nominal_rate": "23_nominal_vs_effective_interest_rate_annual",
    "loan_outstanding_balance": "16_outstanding_balance_loan_backward_method",
    "annuity_solve_n": "03_future_value_annuity_solve_time_period_n_log",
    "concepts": "01_future_value_annuity_monthly_investment",
}

DISPATCH_TABLE: Dict[str, Any] = {
    **ARCHETYPE_BUILDERS,
    **{alias: ARCHETYPE_BUILDERS[target] for alias, target in LEGACY_ALIAS_MAP.items() if target in ARCHETYPE_BUILDERS},
}

BUILDERS: Dict[str, Any] = DISPATCH_TABLE


def get_subskills() -> List[str]:
    """Return the ordered list of 50 semantic subskill identifiers."""
    return list(ORDERED_SUBSKILLS)


def _resolve_builder(subskill: Optional[str]) -> Optional[Any]:
    if not subskill:
        return None
    raw = str(subskill).strip()
    if raw in DISPATCH_TABLE:
        return DISPATCH_TABLE[raw]
    lowered = raw.lower()
    if lowered in DISPATCH_TABLE:
        return DISPATCH_TABLE[lowered]
    if lowered.startswith("elementary_"):
        stripped = lowered[len("elementary_"):]
        if stripped in DISPATCH_TABLE:
            return DISPATCH_TABLE[stripped]
        lowered = stripped
    if lowered in ("compound", "all", "mixed", "auto", "default", "none", "general"):
        return None
    for key, builder in ARCHETYPE_BUILDERS.items():
        if lowered in key.lower():
            return builder
    return None


def _apply_mode_meta(q: Dict[str, Any], difficulty: str, mode: str) -> Dict[str, Any]:
    out = dict(q)
    out.setdefault("difficulty", difficulty or "medium")
    if mode and (mode == "compound" or str(mode).startswith("elementary_")):
        out["mode"] = mode
    else:
        out.setdefault("mode", "compound")
    out.setdefault("curriculum_reference", CURRICULUM_REFERENCE)
    out.setdefault("term", 2)
    return out


def generate_question(
    subskill: Optional[str] = None,
    difficulty: str = "medium",
    mode: str = "scaffold",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generate a single question dictionary for the requested subskill or random archetype."""
    rng = random.Random(seed)
    target = subskill or (mode if isinstance(mode, str) and mode.startswith("elementary_") else None)
    builder = _resolve_builder(target)
    if builder is None:
        builder = rng.choice(list(ARCHETYPE_BUILDERS.values()))
    q = builder(rng)
    return _apply_mode_meta(q, difficulty, mode)


def generate(
    subskill: Optional[str] = None,
    count: int = 1,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Primary 6-pillar entry point returning a list of generated question dicts."""
    rng = random.Random(seed)
    total = max(1, int(count or 1))
    results: List[Dict[str, Any]] = []

    target = subskill or kwargs.get("mode")
    builder = _resolve_builder(target)

    for i in range(total):
        item_seed = rng.randint(1000, 999999) if seed is not None else None
        item_rng = random.Random(item_seed)
        if builder is not None:
            chosen_builder = builder
        else:
            chosen_builder = ARCHETYPE_BUILDERS[ORDERED_SUBSKILLS[i % len(ORDERED_SUBSKILLS)]]
        q = chosen_builder(item_rng)
        q = _apply_mode_meta(q, kwargs.get("difficulty", "medium"), kwargs.get("mode", "scaffold"))
        results.append(q)

    return results


def generate_questions(
    count: int = 1,
    seed: Optional[int] = None,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Legacy alias supporting generator_registry adapt_multi_item_generator."""
    return generate(subskill=subskill, count=count, seed=seed, **kwargs)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['08_future_value_annuity_interest_rate_change', '09_future_value_with_lump_sum_withdrawal', '10_future_value_with_additional_lump_sum_deposit', '13_present_value_annuity_solve_time_period_n_log', '14_present_value_deferred_loan_repayment', '15_loan_total_repayment_and_total_interest', '16_outstanding_balance_loan_backward_method', '17_outstanding_balance_loan_forward_method', '18_final_irregular_loan_payment', '21_sinking_fund_net_amount_required', '22_sinking_fund_monthly_deposit_calculation', '24_effective_to_nominal_interest_rate_quarterly', '25_comparing_two_loan_options_total_cost', '26_derivation_future_value_geometric_series', '27_derivation_present_value_geometric_series', '33_amortization_split_principal_interest_payment_k', '39_break_even_depreciation_and_outstanding_loan_balance', '40_effective_annual_rate_comparison_credit_options', '42_straight_line_vs_reducing_balance_depreciation_crossover', '46_sinking_fund_interest_rate_drop_shortfall_analysis', '48_loan_amortization_percentage_equity_after_half_term', '50_capstone_retirement_annuity_drawdown_and_bequest', 'loan_outstanding_balance', 'sinking_fund'])
_AUTO1_DOMAIN = 'Technical Mathematics'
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
generate_questions = _auto1_wrap_gen(generate_questions)

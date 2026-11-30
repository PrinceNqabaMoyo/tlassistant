"""Grade 12 Accounting Term 2 Topic 5: Analysis and Interpretation of Financial Statements.

Orchestrates 50 distinct semantic question archetypes across:
- Profitability & Operating Efficiency Indicators (01–15)
- Liquidity Indicators & Working Capital Management (16–25)
- Solvency, Gearing & Financial Risk (26–35)
- Return on Investment & Shareholder Indicators (36–45)
- Strategic Evaluation, King IV Commentary & Master Case (46–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.financial_indicators_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade12_accounting.financial_indicators_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)

BUILDERS: Dict[str, Any] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
ARCHETYPES: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {
    f"subskill_{i+1}": name for i, name in enumerate(SUBSKILLS)
}

# Legacy mappings from old financial_indicators_generator.py
LEGACY_ALIASES["elementary_acid_test"] = SUBSKILLS[16]          # 17_acid_test_ratio_calculation_and_evaluation
LEGACY_ALIASES["elementary_debt_equity"] = SUBSKILLS[28]        # 29_debt_equity_ratio_calculation
LEGACY_ALIASES["elementary_roshe_calc"] = SUBSKILLS[35]         # 36_return_on_average_shareholders_equity_roshe
LEGACY_ALIASES["current_ratio"] = SUBSKILLS[15]                 # 16_current_ratio_calculation_and_norm_evaluation
LEGACY_ALIASES["acid_test"] = SUBSKILLS[16]                     # 17_acid_test_ratio_calculation_and_evaluation
LEGACY_ALIASES["debt_equity"] = SUBSKILLS[28]                   # 29_debt_equity_ratio_calculation
LEGACY_ALIASES["roshe"] = SUBSKILLS[35]                         # 36_return_on_average_shareholders_equity_roshe
LEGACY_ALIASES["rotce"] = SUBSKILLS[37]                         # 38_return_on_total_capital_employed_rotce
LEGACY_ALIASES["eps"] = SUBSKILLS[39]                           # 40_earnings_per_share_eps_in_cents
LEGACY_ALIASES["dps"] = SUBSKILLS[40]                           # 41_dividends_per_share_dps_in_cents
LEGACY_ALIASES["solvency"] = SUBSKILLS[25]                      # 26_solvency_ratio_calculation_and_evaluation
LEGACY_ALIASES["stock_turnover"] = SUBSKILLS[21]                # 22_stock_turnover_rate_times_per_year
LEGACY_ALIASES["debtors_days"] = SUBSKILLS[18]                  # 19_debtors_collection_period_in_days
LEGACY_ALIASES["creditors_days"] = SUBSKILLS[19]                # 20_creditors_payment_period_in_days
LEGACY_ALIASES["nav"] = SUBSKILLS[26]                           # 27_net_asset_value_nav_per_share_in_cents
LEGACY_ALIASES["payout_ratio"] = SUBSKILLS[41]                  # 42_dividend_payout_and_retention_ratio
LEGACY_ALIASES["master_case"] = SUBSKILLS[49]                   # 50_comprehensive_financial_indicators_master_case


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    """Resolves subskill string or aliases into a canonical registered subskill key."""
    if subskill is not None and subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    if subskill is not None and subskill in BUILDERS:
        return subskill
    r = random.Random(seed)
    return r.choice(SUBSKILLS)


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


def generate_single_archetype(
    subskill: str,
    seed: Optional[int] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> Dict[str, Any]:
    """Generates a question payload specifically targeting the named subskill archetype."""
    return generate(subskill=subskill, seed=seed, mode=mode, **kwargs)


def generate_variant(
    subskill: str,
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Alias for generate_single_archetype."""
    return generate_single_archetype(subskill=subskill, seed=seed, **kwargs)


def generate_batch(
    seed: int,
    count: int = 50,
    mode: str = "practice",
) -> List[Dict[str, Any]]:
    """Generates a batch of questions covering the full spectrum of subskills."""
    results: List[Dict[str, Any]] = []
    rng = random.Random(seed)
    for i in range(count):
        subskill = SUBSKILLS[i % len(SUBSKILLS)]
        item_seed = rng.randint(100, 999999)
        results.append(generate(subskill=subskill, seed=item_seed, mode=mode))
    return results


def generate_questions(
    count: int = 1,
    seed: Optional[int] = None,
    difficulty: str = "medium",
    subskill: Optional[str] = None,
    mode: str = "compound",
    **kwargs: Any,
) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility adapter for legacy multi-item calls."""
    if count == 1:
        return generate(subskill=subskill, difficulty=difficulty, mode=mode, seed=seed, **kwargs)
    return generate_batch(seed=seed or random.randint(1, 999999), count=count, mode=mode)


def generate_financial_indicators_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g12_acct_indicators signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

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
generate_financial_indicators_questions = _auto2_wrap_pedagogy(generate_financial_indicators_questions)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=12, topic_family='analysis_interpretation')

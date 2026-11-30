"""Grade 11 Accounting Term 1 Topic 5: Disposal of Tangible Assets.

Orchestrates 50 distinct semantic question archetypes across:
- Asset Disposal Principles, Acquisition Cost & Carrying Value (01–10)
- General Journal Entries for Asset Disposal & Pro-Rata Depreciation (11–20)
- Profit or Loss on Disposal Calculation & Ledger Posting (21–25)
- General Ledger Postings & Accounting Equation (26–30)
- Trade-in Transactions & Simultaneous Acquisition of New Assets (31–40)
- Fixed Assets Note Disclosure (Note 3) & Financial Statement Presentation (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.asset_disposal_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.asset_disposal_archetypes_26_50 import (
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

# Legacy mappings for backward compatibility
LEGACY_ALIASES["pro_rata_depreciation_on_disposed_asset"] = SUBSKILLS[8]        # 09_pro_rata_depreciation_calculation_mid_year_straight_line
LEGACY_ALIASES["carrying_value_and_profit_loss_on_disposal"] = SUBSKILLS[20]    # 21_profit_on_sale_of_asset_calculation
LEGACY_ALIASES["asset_disposal_taccount_completion"] = SUBSKILLS[24]            # 25_asset_disposal_ledger_posting_zero_balance_verification
LEGACY_ALIASES["general_journal_entries_for_asset_disposal"] = SUBSKILLS[11]    # 12_step_two_journal_entry_transfer_cost_price
LEGACY_ALIASES["fixed_assets_note_disposal_column"] = SUBSKILLS[43]             # 44_disclosing_movements_disposals_strictly_at_carrying_value
LEGACY_ALIASES["trade_in_vs_cash_disposal_analysis"] = SUBSKILLS[30]            # 31_compound_trade_in_transaction_mechanics

# Topic aliases
LEGACY_ALIASES["asset_disposal"] = SUBSKILLS[0]
LEGACY_ALIASES["disposal_of_tangible_assets"] = SUBSKILLS[0]
LEGACY_ALIASES["profit_on_sale"] = SUBSKILLS[20]
LEGACY_ALIASES["loss_on_sale"] = SUBSKILLS[21]
LEGACY_ALIASES["trade_in"] = SUBSKILLS[30]
LEGACY_ALIASES["note_3_disposal"] = SUBSKILLS[43]
LEGACY_ALIASES["master_asset_disposal"] = SUBSKILLS[49]

# Elementary aliases
LEGACY_ALIASES["elementary_disposal_reasons"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_cost_capitalization"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_carrying_value"] = SUBSKILLS[3]
LEGACY_ALIASES["elementary_four_steps"] = SUBSKILLS[5]
LEGACY_ALIASES["elementary_pro_rata_depr"] = SUBSKILLS[8]
LEGACY_ALIASES["elementary_disposal_profit"] = SUBSKILLS[20]
LEGACY_ALIASES["elementary_trade_in"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_note_three"] = SUBSKILLS[40]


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


def generate_asset_disposal_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_disposal signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['41_standard_layout_note_three_tangible_assets'])
_AUTO1_DOMAIN = 'Accounting'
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

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='disposal_of_tangible_assets')

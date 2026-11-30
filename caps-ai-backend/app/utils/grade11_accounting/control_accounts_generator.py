"""Grade 11 Accounting Term 1 Topic 2: Control Accounts.

Orchestrates 50 distinct semantic question archetypes across:
- Control Accounts Principles & Architecture (01–10)
- Debtors Control Account Reconstruction & Subsidiary Ledger Balancing (11–20)
- Creditors Control Account Reconstruction & Subsidiary Ledger Balancing (21–30)
- Complex Adjustments, Contra Entries & Transposition Errors (31–40)
- Diagnostic Error Matrix, Internal Control & Master Reconciliation Cases (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.control_accounts_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.control_accounts_archetypes_26_50 import (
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
LEGACY_ALIASES["debtors_control_taccount_reconstruction"] = SUBSKILLS[10]       # 11_reconstructing_debtors_control_missing_opening_balance
LEGACY_ALIASES["creditors_control_taccount_reconstruction"] = SUBSKILLS[20]     # 21_reconstructing_creditors_control_missing_opening_balance
LEGACY_ALIASES["reconciling_debtors_control_with_debtors_list"] = SUBSKILLS[14] # 15_reconciling_debtors_list_with_debtors_control_balance
LEGACY_ALIASES["reconciling_creditors_control_with_creditors_list"] = SUBSKILLS[24] # 25_reconciling_creditors_list_with_creditors_control_balance
LEGACY_ALIASES["control_account_error_correction_matrix"] = SUBSKILLS[40]       # 41_four_quadrant_error_correction_impact_matrix
LEGACY_ALIASES["control_accounts_internal_controls"] = SUBSKILLS[43]            # 44_internal_controls_over_debtors_and_credit_granting

# Topic aliases
LEGACY_ALIASES["control_accounts"] = SUBSKILLS[0]
LEGACY_ALIASES["debtors_control"] = SUBSKILLS[1]
LEGACY_ALIASES["creditors_control"] = SUBSKILLS[2]
LEGACY_ALIASES["contra_entry"] = SUBSKILLS[30]
LEGACY_ALIASES["master_control_reconciliation"] = SUBSKILLS[49]

# Elementary aliases
LEGACY_ALIASES["elementary_control_purpose"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_debtors_reconstruction"] = SUBSKILLS[11]
LEGACY_ALIASES["elementary_creditors_reconstruction"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_debtors_list"] = SUBSKILLS[13]
LEGACY_ALIASES["elementary_creditors_list"] = SUBSKILLS[23]
LEGACY_ALIASES["elementary_contra_transfer"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_error_matrix"] = SUBSKILLS[40]
LEGACY_ALIASES["elementary_internal_control"] = SUBSKILLS[43]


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


def generate_control_accounts_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_ctrl_acc signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='control_accounts')

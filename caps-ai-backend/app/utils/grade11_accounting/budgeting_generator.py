"""Grade 11 Accounting Term 3 Topic 14: Budgeting.

Orchestrates 50 distinct semantic question archetypes across:
- Principles, Classifications & Non-Cash Items (01–10)
- Cash Receipts Forecasting & Debtors Collection Schedule (11–20)
- Cash Payments Forecasting & Creditors Payment Schedule (21–25)
- Payments Forecasting Continued: Salaries, Operating, Loans, Capital (26–30)
- Cash Budget Compilation & Bank Balance Trajectory (31–40)
- Cash Budget Variance Analysis, Internal Control & Master Case (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.budgeting_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.budgeting_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)

BUILDERS: Dict[str, Any] = {}
BUILDERS.update(BUILDERS_01_25)
BUILDERS.update(BUILDERS_26_50)

SUBSKILLS: List[str] = list(BUILDERS.keys())
ORDERED_SUBSKILLS: List[str] = list(SUBSKILLS)
ARCHETYPES: List[str] = list(SUBSKILLS)

LEGACY_ALIASES: Dict[str, str] = {f"subskill_{i + 1}": name for i, name in enumerate(SUBSKILLS)}

# Topic / convenience aliases
LEGACY_ALIASES["budget_principles"] = SUBSKILLS[0]
LEGACY_ALIASES["operating_vs_capital"] = SUBSKILLS[1]
LEGACY_ALIASES["cash_vs_profit"] = SUBSKILLS[2]
LEGACY_ALIASES["depreciation_exclusion"] = SUBSKILLS[3]
LEGACY_ALIASES["bad_debts_exclusion"] = SUBSKILLS[4]
LEGACY_ALIASES["debtors_collection"] = SUBSKILLS[11]
LEGACY_ALIASES["debtors_schedule"] = SUBSKILLS[15]
LEGACY_ALIASES["creditors_payment"] = SUBSKILLS[22]
LEGACY_ALIASES["creditors_schedule"] = SUBSKILLS[24]
LEGACY_ALIASES["salaries_budget"] = SUBSKILLS[25]
LEGACY_ALIASES["cash_budget_compilation"] = SUBSKILLS[30]
LEGACY_ALIASES["bank_overdraft"] = SUBSKILLS[34]
LEGACY_ALIASES["variance_analysis"] = SUBSKILLS[40]
LEGACY_ALIASES["variance_classification"] = SUBSKILLS[41]
LEGACY_ALIASES["budgetary_slack"] = SUBSKILLS[45]
LEGACY_ALIASES["master_budget_case"] = SUBSKILLS[49]


def _resolve_subskill(subskill: Optional[str], seed: int) -> str:
    """Resolves a subskill string or alias into a canonical registered subskill key."""
    if subskill is not None and subskill in LEGACY_ALIASES:
        return LEGACY_ALIASES[subskill]
    if subskill is not None and subskill in BUILDERS:
        return subskill
    return random.Random(seed).choice(SUBSKILLS)


def generate(
    subskill: Optional[str] = "mixed",
    difficulty: str = "medium",
    mode: str = "compound",
    seed: Optional[int] = None,
    **kwargs: Any,
) -> Dict[str, Any]:
    """Central entry point complying with the 6-pillar contract."""
    r = random.Random(seed)
    actual_seed = seed if seed is not None else r.randint(1, 1_000_000_000)
    chosen = _resolve_subskill(subskill, actual_seed)
    question = BUILDERS[chosen](actual_seed)
    question["difficulty"] = difficulty
    question["mode"] = mode
    return question


def generate_single_archetype(subskill: str, seed: Optional[int] = None, mode: str = "compound", **kwargs: Any) -> Dict[str, Any]:
    """Generates a question payload targeting the named subskill archetype."""
    return generate(subskill=subskill, seed=seed, mode=mode, **kwargs)


def generate_variant(subskill: str, seed: Optional[int] = None, **kwargs: Any) -> Dict[str, Any]:
    """Alias for generate_single_archetype."""
    return generate_single_archetype(subskill=subskill, seed=seed, **kwargs)


def generate_batch(seed: int, count: int = 50, mode: str = "practice") -> List[Dict[str, Any]]:
    """Generates a batch of questions covering the full spectrum of subskills."""
    rng = random.Random(seed)
    results: List[Dict[str, Any]] = []
    for i in range(count):
        item_seed = rng.randint(100, 999999)
        results.append(generate(subskill=SUBSKILLS[i % len(SUBSKILLS)], seed=item_seed, mode=mode))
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


def generate_budgeting_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper matching legacy signatures."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='budgets')

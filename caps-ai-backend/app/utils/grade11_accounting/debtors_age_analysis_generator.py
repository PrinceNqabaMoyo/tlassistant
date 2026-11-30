"""Grade 11 Accounting Term 1 Topic 4: Debtors Age Analysis.

Orchestrates 50 distinct semantic question archetypes across:
- Debtors Age Analysis Foundations & Credit Policy Mechanics (01–10)
- Age Analysis Table Compilation & Debtor Breakdown (11–20)
- Overdue Interest, Debt Collection Procedures & Legal Actions (21–30)
- Creditors Age Analysis Comparison & Working Capital Matching (31–40)
- Internal Control, Credit Vetting, Governance & Master Cases (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.debtors_age_analysis_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.debtors_age_analysis_archetypes_26_50 import (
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
LEGACY_ALIASES["debtors_age_schedule_completion"] = SUBSKILLS[10]       # 11_compiling_multi_debtor_age_analysis_summary
LEGACY_ALIASES["allocating_returns_and_receipts_to_aging_buckets"] = SUBSKILLS[7]  # 08_recording_credits_payments_fifo_rule
LEGACY_ALIASES["identifying_credit_limit_and_term_breaches"] = SUBSKILLS[13]       # 14_identifying_debtors_exceeding_credit_limits
LEGACY_ALIASES["overdue_interest_and_bad_debt_provision_from_aging"] = SUBSKILLS[20] # 21_calculating_interest_on_overdue_debtor_accounts
LEGACY_ALIASES["credit_control_remedial_actions_table"] = SUBSKILLS[24]            # 25_staged_escalation_level_three_ninety_days_stop_supply

# Topic aliases
LEGACY_ALIASES["debtors_age_analysis"] = SUBSKILLS[0]
LEGACY_ALIASES["credit_terms"] = SUBSKILLS[2]
LEGACY_ALIASES["credit_escalation"] = SUBSKILLS[22]
LEGACY_ALIASES["bad_debts_vat"] = SUBSKILLS[29]
LEGACY_ALIASES["working_capital_mismatch"] = SUBSKILLS[31]
LEGACY_ALIASES["master_debtors_case"] = SUBSKILLS[49]

# Elementary aliases
LEGACY_ALIASES["elementary_aging_definition"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_aging_buckets"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_fifo_credits"] = SUBSKILLS[7]
LEGACY_ALIASES["elementary_schedule_summary"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_credit_limit"] = SUBSKILLS[13]
LEGACY_ALIASES["elementary_interest_calc"] = SUBSKILLS[20]
LEGACY_ALIASES["elementary_escalation_protocol"] = SUBSKILLS[22]
LEGACY_ALIASES["elementary_working_capital"] = SUBSKILLS[31]
LEGACY_ALIASES["elementary_internal_controls"] = SUBSKILLS[42]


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


def generate_debtors_age_analysis_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_debtors signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='debtors_age_analysis')

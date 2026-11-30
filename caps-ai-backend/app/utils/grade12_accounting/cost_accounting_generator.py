"""Grade 12 Accounting Term 3 Topic 14: Manufacturing / Cost Accounting.

Orchestrates 50 distinct semantic question archetypes across:
- Direct / Prime Costs and Factory Overheads Notes (01–15)
- Production Cost Statement, WIP Adjustments, Finished Goods Trading & Income Statement (16–23)
- Reconstructions of Missing Costs and WIP Balances (24–27)
- Stock Damage/Theft, Joint Allocations & Multi-Product Statements (28–30)
- Unit Costs, Mark-ups & Variable/Fixed Cost Aggregation (31–37)
- Break-Even Analysis, Margin of Safety, Economies of Scale & Make-or-Buy (38–45)
- Internal Controls, Labour Fraud, Ethical Manufacturing & Master Case (46–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.cost_accounting_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade12_accounting.cost_accounting_archetypes_26_50 import (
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

# Legacy aliases from older versions of cost_accounting_generator
LEGACY_ALIASES["elementary_prime_cost"] = "10_prime_cost_calculation_and_ratio"
LEGACY_ALIASES["elementary_factory_overhead"] = "15_factory_overhead_complete_note"
LEGACY_ALIASES["elementary_wip_adjustment"] = "17_work_in_process_opening_and_closing_adjustment"
LEGACY_ALIASES["elementary_unit_cost_bep"] = "39_break_even_point_formula_calculation"
LEGACY_ALIASES["master_production_statement"] = "50_comprehensive_manufacturing_master_case"
LEGACY_ALIASES["prime_cost"] = "10_prime_cost_calculation_and_ratio"
LEGACY_ALIASES["factory_overhead"] = "15_factory_overhead_complete_note"
LEGACY_ALIASES["break_even"] = "39_break_even_point_formula_calculation"
LEGACY_ALIASES["master_case"] = "50_comprehensive_manufacturing_master_case"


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


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=12, topic_family='cost_accounting')

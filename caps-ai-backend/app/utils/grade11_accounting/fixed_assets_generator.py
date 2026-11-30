"""Grade 11 Accounting Term 1: Fixed Tangible Assets.

Orchestrates 50 distinct semantic question archetypes across:
- Asset Concepts, Historical Cost & Capitalization Rules (01-10)
- Straight-Line (Cost Price) Depreciation Mechanics (11-20)
- Diminishing Balance (Carrying Value) Depreciation Mechanics (21-30)
- Asset Disposals, Replacements & Asset Disposal Account (31-40)
- Note 3 (Tangible Assets) Compilation, Balance Sheet & Management Audits (41-50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.fixed_assets_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.fixed_assets_archetypes_26_50 import (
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
LEGACY_ALIASES["fixed_assets"] = SUBSKILLS[0]
LEGACY_ALIASES["fixed_tangible_assets"] = SUBSKILLS[0]
LEGACY_ALIASES["historical_cost"] = SUBSKILLS[1]
LEGACY_ALIASES["capital_vs_revenue"] = SUBSKILLS[2]
LEGACY_ALIASES["straight_line_depreciation"] = SUBSKILLS[10]
LEGACY_ALIASES["diminishing_balance_depreciation"] = SUBSKILLS[20]
LEGACY_ALIASES["asset_disposal"] = SUBSKILLS[31]
LEGACY_ALIASES["tangible_assets_note"] = SUBSKILLS[40]
LEGACY_ALIASES["fixed_assets_master_problem"] = SUBSKILLS[49]
for _i, _n in ((0, "elementary_asset_recognition"), (1, "elementary_historical_cost"), (10, "elementary_straight_line"),
               (20, "elementary_diminishing_balance"), (31, "elementary_disposal_procedure"), (40, "elementary_note_layout")):
    LEGACY_ALIASES[_n] = SUBSKILLS[_i]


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
    question = BUILDERS[chosen](actual_seed, mode=mode)
    question["difficulty"] = difficulty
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


def generate_fixed_assets_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper matching the legacy fixed_assets_generator signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='fixed_assets')

"""Grade 11 Accounting Term 2 Topic 12: Internal Control.

Orchestrates 50 distinct semantic question archetypes across:
- Internal Control Principles & COSO Framework (01–10)
- Internal Control over Cash, Banking & Payments (11–20)
- Internal Control over Inventories & Trading Stock (21–30)
- Internal Control over Debtors & Credit Management (31–40)
- Internal Control over Fixed Assets, Payroll, IT & Master Case (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.internal_control_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.internal_control_archetypes_26_50 import (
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
LEGACY_ALIASES["internal_control"] = SUBSKILLS[0]
LEGACY_ALIASES["coso_framework"] = SUBSKILLS[1]
LEGACY_ALIASES["segregation_of_duties"] = SUBSKILLS[3]
LEGACY_ALIASES["cash_receipts_controls"] = SUBSKILLS[10]
LEGACY_ALIASES["petty_cash_controls"] = SUBSKILLS[15]
LEGACY_ALIASES["bank_recon_control"] = SUBSKILLS[16]
LEGACY_ALIASES["stock_control"] = SUBSKILLS[20]
LEGACY_ALIASES["physical_stocktaking"] = SUBSKILLS[25]
LEGACY_ALIASES["debtors_control"] = SUBSKILLS[30]
LEGACY_ALIASES["credit_limits"] = SUBSKILLS[31]
LEGACY_ALIASES["fixed_assets_control"] = SUBSKILLS[40]
LEGACY_ALIASES["payroll_controls"] = SUBSKILLS[44]
LEGACY_ALIASES["internal_control_master_case"] = SUBSKILLS[49]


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


def generate_internal_control_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper matching legacy signatures."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['06_limitations_of_internal_control_collusion_and_override', '12_separation_cash_handling_from_bookkeeping_teeming_lading', '21_perpetual_versus_periodic_inventory_control_mechanisms'])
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
wrap_accounting_module_exports(globals(), grade=11, topic_family='internal_control')

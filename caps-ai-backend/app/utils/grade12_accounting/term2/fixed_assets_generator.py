"""Grade 12 Accounting Term 4 Topic 17: Fixed Assets.
Central 50-Archetype Dispatcher & Generator Module.

Strictly compliant with:
- 6-Pillar Generator Contract
- 50 distinct semantic snake_case subskills (zero _subskill_N shims)
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Optional

from app.utils.grade12_accounting.term2.fixed_assets_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade12_accounting.term2.fixed_assets_archetypes_26_50 import (
    BUILDERS_26_50,
    SUBSKILLS_26_50,
)
from app.utils.grade12_accounting.term2.fixed_assets_legacy_generator import (
    generate_questions as generate_legacy_questions,
)

# ---------------------------------------------------------------------------
# Master 50-Archetype Registry
# ---------------------------------------------------------------------------

ARCHETYPE_BUILDERS: Dict[str, Callable[[int], Dict[str, Any]]] = {}
ARCHETYPE_BUILDERS.update(BUILDERS_01_25)
ARCHETYPE_BUILDERS.update(BUILDERS_26_50)

ALL_SUBSKILLS: List[str] = list(ARCHETYPE_BUILDERS.keys())
SUBSKILLS: List[str] = ALL_SUBSKILLS
ARCHETYPES: List[str] = ALL_SUBSKILLS


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype subskills."""
    return list(ALL_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns all 50 archetype subskills for curriculum manifest alignment."""
    return list(ALL_SUBSKILLS)


def generate(seed: Optional[int] = None, subskill_id: Optional[str] = None, subskill: Optional[str] = None, **kwargs: Any) -> Dict[str, Any]:
    """Primary 6-pillar generator dispatcher for Grade 12 Fixed Assets.

    Args:
        seed: Deterministic integer seed.
        subskill_id: Specific subskill identifier (01_... to 50_...).
        subskill: Alias for subskill_id used by central generator registry.
        **kwargs: Optional legacy parameter forwarding.

    Returns:
        Fully-formed question dictionary conforming to the 6-pillar contract.
    """
    if seed is None:
        seed = random.randint(100, 999_999)

    rng = random.Random(seed)
    target = subskill_id or subskill or kwargs.get("archetype")
    if isinstance(target, str) and target in ARCHETYPE_BUILDERS:
        builder = ARCHETYPE_BUILDERS[target]
    elif isinstance(target, str) and target.strip() and target.strip().lower() not in ("mixed", "all", "compound", "default"):
        t_low = target.strip().lower()
        matched = next((k for k in ALL_SUBSKILLS if t_low == k.lower() or t_low in k.lower()), None)
        builder = ARCHETYPE_BUILDERS[matched] if matched else ARCHETYPE_BUILDERS[rng.choice(ALL_SUBSKILLS)]
    else:
        chosen_subskill = rng.choice(ALL_SUBSKILLS)
        builder = ARCHETYPE_BUILDERS[chosen_subskill]

    q = builder(seed)
    # Ensure deduplicated options & clean stepped working
    opts = q.get("options")
    if isinstance(opts, list) and len(opts) != len(set(str(o).strip() for o in opts)):
        seen = set()
        deduped = []
        for idx, o in enumerate(opts):
            s = str(o).strip()
            if s not in seen:
                seen.add(s)
                deduped.append(o)
        q["options"] = deduped
    return q


def generate_single_archetype(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a single question for a given archetype subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}. Must be one of {len(ALL_SUBSKILLS)} archetypes.")
    return ARCHETYPE_BUILDERS[subskill_id](seed)


def generate_variant(subskill_id: str, seed: int = 101) -> Dict[str, Any]:
    """Generates a question variant for a specific subskill (test suite alias)."""
    return generate_single_archetype(subskill_id, seed)


def generate_batch(subskill_id: str, count: int = 5, start_seed: int = 100) -> List[Dict[str, Any]]:
    """Generates a batch of distinct variants for a given subskill."""
    if subskill_id not in ARCHETYPE_BUILDERS:
        raise ValueError(f"Unknown subskill: {subskill_id}")
    return [ARCHETYPE_BUILDERS[subskill_id](start_seed + i) for i in range(count)]


def generate_questions(
    seed: Optional[int] = None,
    count: int = 1,
    subskill: Optional[str] = None,
    **kwargs: Any,
) -> List[Dict[str, Any]]:
    """Multi-item generator adapter."""
    if seed is None:
        seed = random.randint(100, 999_999)
    rng = random.Random(seed)
    questions = []
    for _ in range(count):
        s = rng.randint(1, 1_000_000)
        questions.append(generate(seed=s, subskill_id=subskill, **kwargs))
    return questions

# --- AUTO-2 Critical Topic Pedagogy (MCQ Shuffle + [M]/[A] Memo + SimuLearn Steps + SA Context) ---
from app.utils._sa_context_entropy import (
    apply_sa_seed_context as _auto1_apply_sa_ctx,
    shuffle_mcq_options as _auto2_shuffle_mcq,
    enrich_stepped_memo_and_simulearn as _auto2_enrich_memo,
)
_AUTO1_STATIC_SUBSKILLS = {
    "13_comparative_impact_straight_line_vs_diminishing_balance_later_years",
    "15_general_ledger_accumulated_depreciation_negative_asset_contra_account",
    "46_internal_control_physical_verification_against_asset_register",
    "47_internal_control_electronic_barcode_tagging_and_movement_logs",
    "48_king_iv_ethical_stewardship_and_preventing_asset_misappropriation",
    "49_king_iv_environmental_responsibility_disposal_of_electronic_e_waste",
    "50_master_comprehensive_fixed_assets_note_3_and_audit_case",
}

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
                _sub = str(_q.get('subskill') or _q.get('subskill_id') or _q.get('archetype') or '')
                if _sub in _AUTO1_STATIC_SUBSKILLS:
                    _auto1_apply_sa_ctx(_q, _eff_seed + _idx, 'Accounting')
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
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=12, topic_family='fixed_assets')

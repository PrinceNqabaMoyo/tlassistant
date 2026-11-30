"""Grade 12 Accounting Term 2 Topic 6: Bank reconciliation.

Orchestrates 50 distinct semantic question archetypes across:
- Bank Reconciliation Principles & Cash Journal Updates (01–15)
- Bank Reconciliation Statement Compilation & Balancing (16–30)
- Forensic Cash Audit, Internal Controls & Reconstructions (31–45)
- Comprehensive Bank Reconciliations & Master Cases (46–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.term2.bank_reconciliation_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade12_accounting.term2.bank_reconciliation_archetypes_26_50 import (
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

# Legacy topic aliases
LEGACY_ALIASES["bank_reconciliation_statement"] = SUBSKILLS[25]
LEGACY_ALIASES["cpj_crj_corrections"] = SUBSKILLS[2]
LEGACY_ALIASES["outstanding_cheques"] = SUBSKILLS[17]
LEGACY_ALIASES["outstanding_deposits"] = SUBSKILLS[16]
LEGACY_ALIASES["dishonoured_rd_cheques"] = SUBSKILLS[10]
LEGACY_ALIASES["post_dated_cheques"] = SUBSKILLS[27]
LEGACY_ALIASES["stale_cheques"] = SUBSKILLS[4]
LEGACY_ALIASES["lost_cheque_replacement"] = SUBSKILLS[29]
LEGACY_ALIASES["bank_errors_on_brs"] = SUBSKILLS[19]
LEGACY_ALIASES["business_errors"] = SUBSKILLS[21]
LEGACY_ALIASES["internal_control"] = SUBSKILLS[0]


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


def generate_bank_reconciliation_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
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
_AUTO1_STATIC_SUBSKILLS = set(['01_internal_control_purpose_of_bank_reconciliation', '02_timing_differences_vs_accounting_errors_classification', '16_bank_statement_favourable_vs_unfavourable_balance', '22_business_error_understated_payment_in_cpj', '23_business_error_overstated_payment_in_cpj', '24_business_error_understated_deposit_in_crj', '25_business_error_overstated_deposit_in_crj', '33_internal_controls_separation_of_cash_duties', '34_internal_controls_dual_authorization_of_efts', '37_reconstructing_missing_outstanding_deposit', '38_reconstructing_missing_outstanding_payments', '39_reconstructing_provisional_crj_or_cpj_totals', '41_dishonoured_cheque_legal_recourse_and_debtor_interest', '44_net_cash_flow_impact_of_reconciling_items', '45_auditor_verification_of_bank_confirmation_certificate', '46_comprehensive_bank_reconciliation_schedule_compilation', '47_bank_reconciliation_multi_error_diagnostic', '49_annual_financial_year_end_bank_reconciliation_audit', '50_master_comprehensive_bank_reconciliation_case_study'])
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
wrap_accounting_module_exports(globals(), grade=12, topic_family='bank_reconciliation')

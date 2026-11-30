"""Grade 12 Accounting Term 1 Topic 2: Companies.

Orchestrates 50 distinct semantic question archetypes across:
- Company Concepts, Governance & Legal Framework (01–15)
- Share Capital Issues & Buy-Back Accounting (16–25)
- Share Capital Schedules & Analysis (26–30)
- Income Tax & Dividends Accounting, Notes 7 & 8 (31–45)
- Corporate Governance, King IV Code & Master Case (46–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.companies_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade12_accounting.companies_archetypes_26_50 import (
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

# Legacy mappings from old companies_generator.py
LEGACY_ALIASES["elementary_concepts"] = SUBSKILLS[0]            # 01_public_vs_private_company_and_partnership
LEGACY_ALIASES["elementary_share_capital"] = SUBSKILLS[19]      # 20_weighted_average_issue_price_calculation
LEGACY_ALIASES["elementary_dividends_tax"] = SUBSKILLS[30]      # 31_income_tax_expense_corporate_rate_calculation
LEGACY_ALIASES["directors"] = SUBSKILLS[1]                      # 02_separation_of_ownership_and_control
LEGACY_ALIASES["auditors"] = SUBSKILLS[4]                       # 05_internal_vs_external_auditor_roles
LEGACY_ALIASES["shareholders"] = SUBSKILLS[9]                   # 10_rights_of_ordinary_shareholders
LEGACY_ALIASES["moi"] = SUBSKILLS[12]                           # 13_memorandum_of_incorporation_moi_role
LEGACY_ALIASES["agm"] = SUBSKILLS[13]                           # 14_agm_procedure_and_proxy_voting
LEGACY_ALIASES["share_capital"] = SUBSKILLS[5]                  # 06_authorised_vs_issued_share_capital
LEGACY_ALIASES["buyback"] = SUBSKILLS[19]                       # 20_weighted_average_issue_price_calculation
LEGACY_ALIASES["share_buyback"] = SUBSKILLS[20]                 # 21_share_buyback_at_average_price_osc_debit
LEGACY_ALIASES["dividends"] = SUBSKILLS[36]                     # 37_interim_dividends_calculation_and_disclosure
LEGACY_ALIASES["provisional_tax"] = SUBSKILLS[31]               # 32_provisional_tax_payments_and_ledger_entry
LEGACY_ALIASES["income_tax"] = SUBSKILLS[30]                    # 31_income_tax_expense_corporate_rate_calculation
LEGACY_ALIASES["note_7"] = SUBSKILLS[25]                        # 26_note_7_ordinary_share_capital_format
LEGACY_ALIASES["note_8"] = SUBSKILLS[41]                        # 42_note_8_retained_income_format_compilation
LEGACY_ALIASES["audit_opinions"] = SUBSKILLS[45]                # 46_unqualified_vs_qualified_audit_opinion
LEGACY_ALIASES["master_case"] = SUBSKILLS[49]                   # 50_comprehensive_companies_master_case


def _mask_svg_target_value(d_spec, ans_val):
    """Masks the active question's exact target answer inside the SVG <text> node at source."""
    if not ans_val or not d_spec:
        return d_spec
    import re as _re
    ans_s = str(ans_val).strip()
    if len(ans_s) < 3:
        return d_spec
    svg_s = d_spec.get("svg") if isinstance(d_spec, dict) else (d_spec if isinstance(d_spec, str) else "")
    if not svg_s or "<svg" not in svg_s:
        return d_spec
    pat = _re.compile(r"(<text[^>]*>\s*)" + _re.escape(ans_s) + r"(\s*</text>)", _re.IGNORECASE)
    if pat.search(svg_s):
        new_svg = pat.sub(r"\1?\2", svg_s)
        if isinstance(d_spec, dict):
            return {**d_spec, "svg": new_svg}
        return new_svg
    return d_spec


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


def generate_companies_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g12_acct_companies signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['07_no_par_value_shares_vs_par_value', '35_sars_income_tax_closing_classification'])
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
generate_companies_questions = _auto2_wrap_pedagogy(generate_companies_questions)
generate_questions = _auto2_wrap_pedagogy(generate_questions)
generate_single_archetype = _auto2_wrap_pedagogy(generate_single_archetype)
generate_variant = _auto2_wrap_pedagogy(generate_variant)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=12, topic_family='companies')

"""Grade 11 Accounting Term 1 Topic 8: Value Added Tax (VAT).

Orchestrates 50 distinct semantic question archetypes across:
- VAT Concepts, Rates, Zero-Rated vs Exempt Supplies (01–10)
- VAT Mathematical Conversions (100 / 15 / 115 Fractions) (11–20)
- Input VAT vs Output VAT Mechanics & Allowable Deductions (21–25)
- Allowable Deductions, Bad Debts & Fringe Benefits (26–30)
- Recording VAT in Subsidiary Journals & General Ledger (31–40)
- VAT Control Account, SARS Settlement, Internal Control & Master Case (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.vat_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.vat_archetypes_26_50 import (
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
LEGACY_ALIASES["vat_control_account_calculation"] = SUBSKILLS[41]       # 42_determining_net_vat_liability_payable_to_sars
LEGACY_ALIASES["vat_input_output_calculations"] = SUBSKILLS[12]         # 13_calculate_vat_amount_from_inclusive_price
LEGACY_ALIASES["vat_categories_and_compliance"] = SUBSKILLS[22]         # 23_transaction_classification_output_input_no_vat
LEGACY_ALIASES["vat_inclusive_and_exclusive_schedule"] = SUBSKILLS[14]  # 15_multi_line_transaction_vat_conversion_table
LEGACY_ALIASES["vat_control_taccount_schedule"] = SUBSKILLS[40]         # 41_posting_to_vat_control_account_in_general_ledger

# Topic aliases
LEGACY_ALIASES["vat"] = SUBSKILLS[0]
LEGACY_ALIASES["value_added_tax"] = SUBSKILLS[0]
LEGACY_ALIASES["vat_calculations"] = SUBSKILLS[10]
LEGACY_ALIASES["vat_control"] = SUBSKILLS[40]
LEGACY_ALIASES["zero_rated"] = SUBSKILLS[2]
LEGACY_ALIASES["exempt_supplies"] = SUBSKILLS[4]
LEGACY_ALIASES["vat_master_case"] = SUBSKILLS[49]

# Elementary aliases
LEGACY_ALIASES["elementary_vat_definition"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_vat_rates"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_zero_rated"] = SUBSKILLS[2]
LEGACY_ALIASES["elementary_exempt"] = SUBSKILLS[4]
LEGACY_ALIASES["elementary_standard_rate"] = SUBSKILLS[6]
LEGACY_ALIASES["elementary_vat_from_excl"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_vat_from_incl"] = SUBSKILLS[12]
LEGACY_ALIASES["elementary_output_vat"] = SUBSKILLS[20]
LEGACY_ALIASES["elementary_input_vat"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_prohibited_vat"] = SUBSKILLS[23]
LEGACY_ALIASES["elementary_vat_control"] = SUBSKILLS[40]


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


def generate_vat_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_vat signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['02_standard_vat_rate_statutory_percentage', '04_identification_of_zero_rated_basic_foodstuffs', '05_exempt_supplies_definition_and_input_tax_denial', '06_identification_of_exempt_goods_and_services', '07_identification_of_standard_rated_business_supplies', '09_compulsory_vs_voluntary_vat_registration_thresholds', '10_invoice_basis_vs_payments_basis_tax_periods'])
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
wrap_accounting_module_exports(globals(), grade=11, topic_family='vat')

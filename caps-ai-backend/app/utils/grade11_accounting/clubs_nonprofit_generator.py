"""Grade 11 Accounting Term 4 Topic 17: Non-Profit Organisations & Clubs.

Orchestrates 50 distinct semantic question archetypes across:
- Nature, Purpose, Legal Status & Receipts & Payments Statement (01–15)
- Membership Fees Ledger Account & Revenue Adjustments (16–25)
- Trading Activities in Clubs (Bar / Tuck Shop Trading Statement) (26–30)
- Income & Expenditure Statement Compilation (Accrual Basis, Surplus/Deficit) (31–40)
- Accumulated Fund, Balance Sheet & Master Case (41–50)

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade11_accounting.clubs_nonprofit_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade11_accounting.clubs_nonprofit_archetypes_26_50 import (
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

# Legacy mappings from old clubs_nonprofit_generator.py
LEGACY_ALIASES["make_membership_fees_account"] = SUBSKILLS[15]       # 16_membership_fees_taccount_ledger_structure
LEGACY_ALIASES["membership_fees_account"] = SUBSKILLS[15]            # 16_membership_fees_taccount_ledger_structure
LEGACY_ALIASES["make_receipts_payments_statement"] = SUBSKILLS[7]    # 08_compiling_receipts_and_payments_statement
LEGACY_ALIASES["receipts_payments_statement"] = SUBSKILLS[7]         # 08_compiling_receipts_and_payments_statement
LEGACY_ALIASES["make_income_expenditure_statement"] = SUBSKILLS[30]  # 31_income_expenditure_statement_accrual_basis
LEGACY_ALIASES["income_expenditure_statement"] = SUBSKILLS[30]       # 31_income_expenditure_statement_accrual_basis
LEGACY_ALIASES["gen_member_count"] = SUBSKILLS[9]                    # 10_membership_register_reconciliation
LEGACY_ALIASES["member_count"] = SUBSKILLS[9]                        # 10_membership_register_reconciliation
LEGACY_ALIASES["gen_membership_fee_income"] = SUBSKILLS[10]          # 11_membership_fee_income_earned_calculation
LEGACY_ALIASES["membership_fee_income"] = SUBSKILLS[10]              # 11_membership_fee_income_earned_calculation
LEGACY_ALIASES["gen_stock_profit"] = SUBSKILLS[28]                   # 29_bar_gross_profit_transfer_to_income_statement
LEGACY_ALIASES["stock_profit"] = SUBSKILLS[28]                       # 29_bar_gross_profit_transfer_to_income_statement
LEGACY_ALIASES["gen_stock_theft"] = SUBSKILLS[29]                    # 30_investigating_bar_stock_shrinkage_wastage
LEGACY_ALIASES["stock_theft"] = SUBSKILLS[29]                        # 30_investigating_bar_stock_shrinkage_wastage
LEGACY_ALIASES["gen_stock_turnover"] = SUBSKILLS[27]                 # 28_bar_cost_of_sales_calculation
LEGACY_ALIASES["stock_turnover"] = SUBSKILLS[27]                     # 28_bar_cost_of_sales_calculation
LEGACY_ALIASES["gen_markup_percentage"] = SUBSKILLS[29]              # 30_investigating_bar_stock_shrinkage_wastage
LEGACY_ALIASES["markup_percentage"] = SUBSKILLS[29]                  # 30_investigating_bar_stock_shrinkage_wastage
LEGACY_ALIASES["gen_receipts_payments_items"] = SUBSKILLS[8]         # 09_items_excluded_from_receipts_and_payments
LEGACY_ALIASES["receipts_payments_items"] = SUBSKILLS[8]             # 09_items_excluded_from_receipts_and_payments
LEGACY_ALIASES["gen_ethics_governance"] = SUBSKILLS[48]              # 49_ethical_governance_club_treasurer_fraud
LEGACY_ALIASES["ethics_governance"] = SUBSKILLS[48]                  # 49_ethical_governance_club_treasurer_fraud
LEGACY_ALIASES["gen_membership_fees_concepts"] = SUBSKILLS[3]        # 04_membership_fees_structure_and_annual_dues
LEGACY_ALIASES["membership_fees_concepts"] = SUBSKILLS[3]            # 04_membership_fees_structure_and_annual_dues
LEGACY_ALIASES["gen_honorarium_offset"] = SUBSKILLS[17]              # 18_honorarium_membership_fee_offset
LEGACY_ALIASES["honorarium_offset"] = SUBSKILLS[17]                  # 18_honorarium_membership_fee_offset
LEGACY_ALIASES["gen_entrance_fee_members"] = SUBSKILLS[18]           # 19_entrance_fees_revenue_vs_capitalization
LEGACY_ALIASES["entrance_fee_members"] = SUBSKILLS[18]               # 19_entrance_fees_revenue_vs_capitalization
LEGACY_ALIASES["gen_refreshments_cost_of_sales"] = SUBSKILLS[27]     # 28_bar_cost_of_sales_calculation
LEGACY_ALIASES["refreshments_cost_of_sales"] = SUBSKILLS[27]         # 28_bar_cost_of_sales_calculation

# Additional topic aliases
LEGACY_ALIASES["clubs"] = SUBSKILLS[0]
LEGACY_ALIASES["nonprofit"] = SUBSKILLS[0]
LEGACY_ALIASES["receipts_payments"] = SUBSKILLS[7]
LEGACY_ALIASES["income_expenditure"] = SUBSKILLS[30]
LEGACY_ALIASES["accumulated_fund"] = SUBSKILLS[40]
LEGACY_ALIASES["balance_sheet"] = SUBSKILLS[42]
LEGACY_ALIASES["master_case"] = SUBSKILLS[49]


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


def generate_clubs_questions(**kwargs: Any) -> List[Dict[str, Any]] | Dict[str, Any]:
    """Compatibility wrapper specifically matching g11_acct_clubs signature."""
    return generate_questions(**kwargs)


def list_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys."""
    return list(ORDERED_SUBSKILLS)


def get_topic_archetypes() -> List[str]:
    """Returns the ordered list of all 50 semantic archetype keys for registry inspection."""
    return list(ORDERED_SUBSKILLS)

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=11, topic_family='clubs_nonprofit')

"""Grade 10 Accounting Term 1 Topic: Managing Resources Generator.

Orchestrates 50 distinct semantic question archetypes across:
- Setting Selling Prices, Markups & Profit Margins:
  * Cost-plus markup calculation (Selling = Cost * (1 + Markup%))
  * Calculate Cost Price from Selling Price and Markup %
  * Calculate Markup % on Cost
  * Gross Profit Margin % on Sales
  * Markup vs Margin mathematical contrast
  * Factors influencing price setting (cost floor, competitors, customer willingness)
  * Competitive pricing strategy (pricing higher only with communicated differentiation)
  * Trade discount deduction (deducted on invoice, never entered in ledger)
  * Cash settlement discount incentive vs trade discount
  * Markdown calculations and inventory turnover acceleration
  * Seasonal promotions and loss leader strategy
  * Target profit and required unit sales volume
- Setting Cost of Sales & Inventory Control:
  * Cost of Sales periodic formula (Opening + Purchases + Carriage - Closing)
  * Perpetual vs periodic inventory system
  * Rate of stock turnover calculation (Cost of Sales / Average Stock)
  * Days stock on hand (Average Stock / Cost of Sales * 365)
  * Minimum and maximum stock levels and holding risks
  * Re-order point calculation (Daily Usage * Lead Time + Buffer)
  * Lead time and buffer stock function
  * Physical stocktake reconciliation and trading stock deficit/shrinkage
  * Internal control division of duties (ordering, receiving, recording)
  * Inventory carrying costs (storage, insurance, spoilage, tied-up capital)
- Labour Costs, Wage Structure & Statutory Deductions:
  * Labour cost by unit of work (worker/month) vs unit of time (effective productive hours)
  * Normal basic wage hourly calculation (Hours * Rate)
  * Overtime wage calculation (weekday 1.5x vs Sunday/holiday 2.0x)
  * Statutory UIF calculation (1% employee deduction + 1% employer contribution = 2% total)
  * Skills Development Levy (SDL: 1% employer-only contribution)
  * Statutory (UIF, PAYE) vs Non-statutory voluntary deductions (Pension, Medical aid)
  * Gross wage vs Total deductions vs Net take-home pay
  * Total cost of employment to the business (CTC = Gross + Employer Contributions)
  * Wage register General Ledger recording (Debit Wages, Debit UIF contribution; Credit Bank, Credit UIF Creditors)
  * Piecework output incentives vs time-rate hourly wages
  * South African National Minimum Wage Act compliance
  * Managing idle time and labour productivity per unit
- Managing Cash & Working Capital Resources:
  * Daily cash management: cash float, daily banking intact without making payments from till
  * Petty cash Imprest system: fixed float, vouchers, month-end reimbursement of exact amount spent
  * Bank overdraft management: Current liability classification, high interest, recall risk
  * Debtors credit screening, credit limits, and credit agreements
  * Debtors 30-day settlement incentives and early settlement discount
  * Charging interest on overdue debtor accounts (Debit Debtors Control, Credit Interest Income)
  * Creditors terms optimization (taking settlement discounts, avoiding penalties)
  * Cash conversion cycle (Inventory days + Debtors days - Creditors days)
- Break-Even Foundations & Capital Budgeting:
  * Fixed costs vs Variable costs behavior with output volume
  * Unit contribution margin (Price - Variable Cost) and contribution margin ratio
  * Break-even point in units (Fixed Costs / Unit Contribution)
  * Break-even sales turnover (Break-even Units * Selling Price)
  * Margin of safety in units and percentage (Budgeted Sales - Break-even Sales)
  * Sensitivity analysis: impact of cost and price changes on break-even point
  * Fixed asset capital budgeting: maintenance vs replacement vehicle decisions
  * Fixed Asset Register internal controls, asset tagging, and physical count reconciliation

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.managing_resources_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.managing_resources_archetypes_26_50 import (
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
# Legacy 5-subskill mappings for backward compatibility
LEGACY_ALIASES["cash_and_working_capital_management"] = SUBSKILLS[34]  # 35_cash_management_daily_takings_and_prompt_banking
LEGACY_ALIASES["inventory_reorder_and_shrinkage_management"] = SUBSKILLS[17]  # 18_inventory_control_reorder_point_calculation
LEGACY_ALIASES["debtors_credit_terms_and_early_settlement"] = SUBSKILLS[38]  # 39_debtors_management_30_day_settlement_and_discounts
LEGACY_ALIASES["creditors_trade_and_settlement_discounts"] = SUBSKILLS[40]  # 41_creditors_management_credit_terms_and_discounts
LEGACY_ALIASES["fixed_asset_depreciation_and_utilization"] = SUBSKILLS[49]  # 50_fixed_assets_security_and_asset_register_reconciliation

# Elementary aliases
LEGACY_ALIASES["elementary_pricing"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_markup_margin"] = SUBSKILLS[4]
LEGACY_ALIASES["elementary_cost_of_sales"] = SUBSKILLS[12]
LEGACY_ALIASES["elementary_inventory_turnover"] = SUBSKILLS[14]
LEGACY_ALIASES["elementary_reorder_point"] = SUBSKILLS[17]
LEGACY_ALIASES["elementary_basic_wage"] = SUBSKILLS[23]
LEGACY_ALIASES["elementary_overtime"] = SUBSKILLS[24]
LEGACY_ALIASES["elementary_statutory_deductions"] = SUBSKILLS[25]
LEGACY_ALIASES["elementary_cash_management"] = SUBSKILLS[34]
LEGACY_ALIASES["elementary_petty_cash"] = SUBSKILLS[35]
LEGACY_ALIASES["elementary_debtors_creditors"] = SUBSKILLS[38]
LEGACY_ALIASES["elementary_break_even"] = SUBSKILLS[44]
LEGACY_ALIASES["elementary_fixed_assets"] = SUBSKILLS[49]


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

# --- AUTO-1 Deterministic SA Context Variation for Static-Prompt Subskills ---
from app.utils._sa_context_entropy import apply_sa_seed_context as _auto1_apply_sa_ctx
_AUTO1_STATIC_SUBSKILLS = set(['05_pricing_markup_vs_margin_contrast', '23_labour_costs_unit_of_work_vs_unit_of_time', '28_labour_costs_non_statutory_voluntary_deductions', '31_labour_costs_wage_register_ledger_recording', '32_labour_costs_piece_work_vs_time_rate_incentives', '43_break_even_fixed_costs_vs_variable_costs'])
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
wrap_accounting_module_exports(globals(), grade=10, topic_family='managing_resources')

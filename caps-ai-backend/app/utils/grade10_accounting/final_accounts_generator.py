"""Grade 10 Accounting Term 3 Topic 3: Financial Accounts and Year-End Adjustments of a Sole Trader.

Orchestrates 50 distinct semantic question archetypes across:
- Year-End Accounting Cycle & Closing Transfers to Final Accounts (01–10):
  * 01: Concept and purpose of financial period and temporary vs permanent accounts
  * 02: The 9-step closing transfer sequence
  * 03: Closing Debtors' Allowances into Sales Account: General Journal entry to determine Net Sales
  * 04: Closing Sales into Trading Account: General Journal entry (Debit Sales, Credit Trading Account)
  * 05: Closing Cost of Sales into Trading Account: General Journal entry (Debit Trading Account, Credit Cost of Sales)
  * 06: Balancing the Trading Account: calculating Gross Profit and transferring to Profit and Loss Account
  * 07: Closing all Operating Income accounts into Profit and Loss Account
  * 08: Closing all Operating Expense accounts into Profit and Loss Account
  * 09: Balancing the Profit and Loss Account: calculating Net Profit and transferring to Capital Account
  * 10: Closing Drawings into Capital Account: General Journal entry (Debit Capital, Credit Drawings)
- Accrual Principle & Expense/Income Adjustments (11–20):
  * 11: The Matching / Accrual concept: matching expenses incurred to revenues earned
  * 12: Accrued Expenses (Expenses Payable / Owed): adjusting for unpaid expenses at year-end
  * 13: Prepaid Expenses (Expenses Paid in Advance): adjusting for expenses paid into next period
  * 14: Accrued Income (Income Receivable): adjusting for income earned but not yet received
  * 15: Deferred Income (Income Received in Advance): adjusting for income collected in advance
  * 16: Calculating monthly rate from unadjusted trial balance figure and adjusting for 13 or 14 months paid
  * 17: Reversal entries on day 1 of the new financial year for accrued and prepaid items
  * 18: The Accounting Equation impact of expense adjustments (Assets, Owner's Equity, Liabilities)
  * 19: The Accounting Equation impact of income adjustments (Assets, Owner's Equity, Liabilities)
  * 20: Distinction between Current Assets and Current Liabilities in adjustments
- Depreciation Adjustments & Fixed Asset Disposals (21–30):
  * 21: Concept of depreciation: systematic allocation of depreciable cost over estimated useful life
  * 22: Straight-line (cost price / fixed installment) method of depreciation calculation
  * 23: Diminishing balance (reducing balance / carrying value) method of depreciation calculation
  * 24: Pro-rata depreciation calculation for assets acquired during the financial year
  * 25: Year-end General Journal entry for depreciation: Debit Depreciation, Credit Accumulated Depreciation on Asset
  * 26: Carrying value (Book value) calculation: Cost Price minus Accumulated Depreciation
  * 27: Scrapping / disposal of fully depreciated assets at nominal R1 carrying value
  * 28: Asset disposal during the year: transferring cost and accumulated depreciation to Asset Disposal account
  * 29: Profit or Loss on sale of tangible assets: calculating proceeds vs carrying value
  * 30: Fixed Asset note disclosure preparation (Cost, Accumulated Depreciation, Carrying Value movements)
- Debtors Adjustments, Bad Debts & Stock Variances (31–40):
  * 31: Writing off Bad Debts at year-end: Debit Bad Debts (Expense), Credit Debtors Control (Asset reduction)
  * 32: VAT input relief on bad debts written off (claiming 15/115 back from SARS)
  * 33: Recovery of bad debts previously written off: Debit Bank, Credit Bad Debts Recovered (Operating Income)
  * 34: Consumable stores on hand (unused stationery/cleaning goods at year-end)
  * 35: Trading stock deficit (shrinkage/theft) at year-end: physical count less than perpetual balance
  * 36: Trading stock surplus (excess physical inventory): Debit Trading Stock, Credit Trading Stock Surplus
  * 37: Stock taken by owner for personal drawings at cost price: Debit Drawings, Credit Trading Stock
  * 38: Merchandise donated for charitable advertising: Debit Donations / Advertising, Credit Trading Stock
  * 39: Reconciliation of Debtors Control account after year-end adjustments
  * 40: Internal control measures to prevent inventory shrinkage and unrecorded bad debts
- Post-Adjustment Trial Balance, Balancing Capital & Master Integration (41–50):
  * 41: Compiling the General Journal adjustment column in an 8-column work sheet
  * 42: Post-Adjustment Trial Balance compilation: proving arithmetic equilibrium after all year-end adjustments
  * 43: Balancing the Capital account: incorporating Opening Capital, Additional Capital, Net Profit, less Drawings
  * 44: Post-Closing Trial Balance compilation: containing only Balance Sheet accounts with zero nominal accounts
  * 45: Impact of omitted adjustments on reported Net Profit: evaluating direction and magnitude of profit distortion
  * 46: Impact of omitted adjustments on reported Balance Sheet Owner's Equity and Working Capital
  * 47: Reconciling Bank account balance with outstanding year-end deposits and unpaid electronic payments
  * 48: Reconciling Loan statement and capitalized loan interest adjustments
  * 49: Comprehensive year-end adjustment analysis: determining combined net effect of multiple adjustments on Net Profit
  * 50: Comprehensive Final Accounts Master Problem: full General Journal adjustment entries and Capital balancing

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.final_accounts_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.final_accounts_archetypes_26_50 import (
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
LEGACY_ALIASES["adjustments"] = SUBSKILLS[11]                                 # 12_accrued_expenses_payable_adjustments
LEGACY_ALIASES["year_end_adjustments"] = SUBSKILLS[11]
LEGACY_ALIASES["income_statement"] = SUBSKILLS[8]                             # 09_balancing_profit_and_loss_net_profit
LEGACY_ALIASES["final_accounts"] = SUBSKILLS[8]
LEGACY_ALIASES["trial_balance"] = SUBSKILLS[41]                               # 42_post_adjustment_trial_balance_compilation
LEGACY_ALIASES["bad_debts_and_recoveries"] = SUBSKILLS[30]                    # 31_writing_off_bad_debts_year_end
LEGACY_ALIASES["bad_debts"] = SUBSKILLS[30]
LEGACY_ALIASES["error_corrections_and_reclassification"] = SUBSKILLS[38]      # 39_debtors_control_reconciliation_after_adjustments
LEGACY_ALIASES["interest_adjustments"] = SUBSKILLS[47]                        # 48_reconciling_loan_statement_and_capitalized_interest
LEGACY_ALIASES["consumable_stores_on_hand"] = SUBSKILLS[33]                   # 34_consumable_stores_on_hand_year_end
LEGACY_ALIASES["depreciation_core"] = SUBSKILLS[21]                           # 22_straight_line_cost_price_depreciation
LEGACY_ALIASES["capital_calculation"] = SUBSKILLS[42]                         # 43_balancing_capital_account_with_net_profit_drawings
LEGACY_ALIASES["capital"] = SUBSKILLS[42]
LEGACY_ALIASES["reversals"] = SUBSKILLS[16]                                   # 17_reversal_entries_day_one_new_year
LEGACY_ALIASES["accrued_income_and_reversals"] = SUBSKILLS[13]                # 14_accrued_income_receivable_adjustments
LEGACY_ALIASES["accrued_expenses_and_reversals"] = SUBSKILLS[11]              # 12_accrued_expenses_payable_adjustments
LEGACY_ALIASES["prepaid_expenses_and_reversals"] = SUBSKILLS[12]              # 13_prepaid_expenses_paid_in_advance
LEGACY_ALIASES["income_received_in_advance_and_reversals"] = SUBSKILLS[14]    # 15_deferred_income_received_in_advance
LEGACY_ALIASES["trading_stock_variances"] = SUBSKILLS[34]                     # 35_trading_stock_deficit_shrinkage
LEGACY_ALIASES["post_adjustment_trial_balance"] = SUBSKILLS[41]               # 42_post_adjustment_trial_balance_compilation
LEGACY_ALIASES["post_closing_trial_balance"] = SUBSKILLS[43]                  # 44_post_closing_trial_balance_compilation
LEGACY_ALIASES["post_closing_tb"] = SUBSKILLS[43]
LEGACY_ALIASES["final_accounts_trading_account"] = SUBSKILLS[5]               # 06_balancing_trading_account_gross_profit
LEGACY_ALIASES["trading_account"] = SUBSKILLS[5]
LEGACY_ALIASES["final_accounts_profit_and_loss"] = SUBSKILLS[8]               # 09_balancing_profit_and_loss_net_profit
LEGACY_ALIASES["profit_and_loss"] = SUBSKILLS[8]
LEGACY_ALIASES["integrated_final_accounts"] = SUBSKILLS[49]                   # 50_comprehensive_final_accounts_master_case

# Elementary aliases
LEGACY_ALIASES["elementary_closing_transfers"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_trading_account"] = SUBSKILLS[5]
LEGACY_ALIASES["elementary_profit_and_loss"] = SUBSKILLS[8]
LEGACY_ALIASES["elementary_drawings_capital"] = SUBSKILLS[9]
LEGACY_ALIASES["elementary_accrued_expense"] = SUBSKILLS[11]
LEGACY_ALIASES["elementary_prepaid_expense"] = SUBSKILLS[12]
LEGACY_ALIASES["elementary_accrued_income"] = SUBSKILLS[13]
LEGACY_ALIASES["elementary_deferred_income"] = SUBSKILLS[14]
LEGACY_ALIASES["elementary_depreciation"] = SUBSKILLS[21]
LEGACY_ALIASES["elementary_bad_debts"] = SUBSKILLS[30]
LEGACY_ALIASES["elementary_consumables"] = SUBSKILLS[33]
LEGACY_ALIASES["elementary_stock_deficit"] = SUBSKILLS[34]
LEGACY_ALIASES["elementary_closing_capital"] = SUBSKILLS[42]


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

# Interactive 2D Accounting Stationery Hook (Grades 10-12)
from app.utils.accounting_ledger_builder import wrap_accounting_module_exports
wrap_accounting_module_exports(globals(), grade=10, topic_family='final_accounts')

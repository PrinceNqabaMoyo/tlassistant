"""Grade 10 Accounting Term 4 Topic 1: Budgeting.

Orchestrates 50 distinct semantic question archetypes across:
- Fundamental Budgeting Concepts & Master Budget Structure (01–10):
  * 01: Concept and purpose of budgeting as a key financial management and planning tool
  * 02: Master Budget consolidation: coordinating operating budgets and financial budgets
  * 03: Operating budgets component analysis (Sales, Purchases, Operating Expenses)
  * 04: Financial budgets component analysis (Capital Budget, Cash Budget, Budgeted Balance Sheet)
  * 05: Sales budget: projecting sales volume, selling prices, and total turnover
  * 06: Capital budget: planning long-term investments in tangible fixed assets
  * 07: Financing budget: projecting external funding (loans, owner capital) for capital shortfalls
  * 08: Budgeted Income Statement: estimating projected gross and net profit
  * 09: Budgeted Balance Sheet: projecting financial position and net worth
  * 10: Contrast between Cash Budget and Budgeted Income Statement
- Cash Budget Structure & Non-Cash Filter (11–20):
  * 11: The 3-part architecture of a Cash Budget (Cash Receipts, Cash Payments, Bank Balances)
  * 12: Non-cash filter: identifying and excluding Depreciation from the Cash Budget
  * 13: Non-cash filter: identifying and excluding Bad Debts Written Off from the Cash Budget
  * 14: Non-cash filter: identifying and excluding Discount Allowed and Discount Received
  * 15: Non-cash filter: identifying and excluding Trading Stock Deficits (shrinkage)
  * 16: Classifying cash transactions vs credit transactions
  * 17: Capital transactions in the Cash Budget (cash purchase/sale of fixed assets, capital contributions)
  * 18: Financing cash flows: distinguishing loan principal repayment from interest expense
  * 19: Owner's cash drawings vs personal merchandise drawings
  * 20: Tax payments in the Cash Budget (VAT payments to SARS and provisional tax)
- Cash Inflows & Debtors' Collection Schedules (21–30):
  * 21: Credit sales vs cash sales split based on sales policy ratios
  * 22: Projecting monthly sales revenue from cost of sales and markup percentage
  * 23: Debtors' collection schedule mechanics: timing of receipts according to credit terms
  * 24: Debtors' settlement discount allowed: calculating net cash collected from prompt payers
  * 25: Factoring in uncollectable debts (bad debts allowance) in collection forecasts
  * 26: Multi-month comprehensive Debtors' Collection Schedule preparation
  * 27: Rent income receipts projection: accounting for annual rental escalation percentages
  * 28: Interest on fixed deposit and investment cash receipts
  * 29: Maturing fixed deposit investments and cash inflows
  * 30: Cash proceeds from the planned disposal of fixed assets
- Cash Outflows & Creditors' Payment Schedules (31–40):
  * 31: Projecting purchases of trading stock from cost of sales and inventory policy
  * 32: Cash purchases vs credit purchases split based on supplier payment terms
  * 33: Creditors' payment schedule mechanics: timing of cash disbursements to suppliers
  * 34: Creditors' settlement discount received: calculating net payments to suppliers
  * 35: Budgeted salaries and wages: incorporating annual increases and 13th cheque bonuses
  * 36: Variable operating expenses forecasting (delivery costs, sales commission, packaging)
  * 37: Semi-variable expenses forecasting (water and electricity, telephone and data)
  * 38: Fixed overhead expenses forecasting (rent expense, insurance, audit fees)
  * 39: Annual insurance payment adjustment: accounting for lump-sum advance payment in single month
  * 40: Commercial loan repayment: separating monthly capital installment from interest payment
- Cash Budget Completion, Variance Analysis & Corrective Actions (41–50):
  * 41: Calculating monthly Net Cash Surplus or Deficit (Cash Receipts minus Cash Payments)
  * 42: Calculating Bank Opening and Closing Balances across successive budget months
  * 43: Tracing closing bank balance of month 1 to opening balance of month 2
  * 44: Interpreting negative closing bank balance: bank overdraft implications and limits
  * 45: Budget vs Actual variance calculation: determining absolute Rand differences
  * 46: Classifying variances: Favourable vs Unfavourable impacts on cash flow
  * 47: Investigating significant budget variances and identifying root operational causes
  * 48: Management corrective actions for anticipated cash deficits (shortfalls)
  * 49: Management investment and deployment strategies for anticipated cash surpluses
  * 50: Comprehensive Cash Budget Master Problem: integrating inflows, outflows, and bank reconciliation

Completely compliant with the 6-Pillar Generator Contract. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.budgeting_archetypes_01_25 import (
    BUILDERS_01_25,
    SUBSKILLS_01_25,
)
from app.utils.grade10_accounting.budgeting_archetypes_26_50 import (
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
LEGACY_ALIASES["budgeting_concepts_and_types"] = SUBSKILLS[0]                               # 01_purpose_of_budgeting_management_aid
LEGACY_ALIASES["sole_trader_cash_receipts_and_payments_schedule"] = SUBSKILLS[10]           # 11_cash_budget_three_part_architecture
LEGACY_ALIASES["sole_trader_cash_budget_table"] = SUBSKILLS[49]                             # 50_comprehensive_cash_budget_master_case
LEGACY_ALIASES["debtors_collection_from_credit_sales_basic"] = SUBSKILLS[22]               # 23_debtors_collection_schedule_mechanics
LEGACY_ALIASES["budget_vs_actual_basic_comparison_table"] = SUBSKILLS[44]                  # 45_budget_vs_actual_variance_calculation

# Intuitive semantic aliases
LEGACY_ALIASES["budgeting_concepts"] = SUBSKILLS[0]
LEGACY_ALIASES["master_budget"] = SUBSKILLS[1]
LEGACY_ALIASES["operating_budgets"] = SUBSKILLS[2]
LEGACY_ALIASES["financial_budgets"] = SUBSKILLS[3]
LEGACY_ALIASES["sales_budget"] = SUBSKILLS[4]
LEGACY_ALIASES["capital_budget"] = SUBSKILLS[5]
LEGACY_ALIASES["financing_budget"] = SUBSKILLS[6]
LEGACY_ALIASES["budgeted_income_statement"] = SUBSKILLS[7]
LEGACY_ALIASES["budgeted_balance_sheet"] = SUBSKILLS[8]
LEGACY_ALIASES["cash_budget_vs_income_statement"] = SUBSKILLS[9]
LEGACY_ALIASES["cash_budget_structure"] = SUBSKILLS[10]
LEGACY_ALIASES["non_cash_depreciation"] = SUBSKILLS[11]
LEGACY_ALIASES["non_cash_bad_debts"] = SUBSKILLS[12]
LEGACY_ALIASES["non_cash_discounts"] = SUBSKILLS[13]
LEGACY_ALIASES["non_cash_stock_deficit"] = SUBSKILLS[14]
LEGACY_ALIASES["cash_transactions_classification"] = SUBSKILLS[15]
LEGACY_ALIASES["capital_transactions"] = SUBSKILLS[16]
LEGACY_ALIASES["financing_cash_budget"] = SUBSKILLS[17]
LEGACY_ALIASES["owner_cash_drawings"] = SUBSKILLS[18]
LEGACY_ALIASES["tax_payments"] = SUBSKILLS[19]
LEGACY_ALIASES["credit_sales_ratio"] = SUBSKILLS[20]
LEGACY_ALIASES["markup_sales_projection"] = SUBSKILLS[21]
LEGACY_ALIASES["debtors_collection"] = SUBSKILLS[22]
LEGACY_ALIASES["debtors_settlement_discount"] = SUBSKILLS[23]
LEGACY_ALIASES["bad_debts_allowance"] = SUBSKILLS[24]
LEGACY_ALIASES["debtors_collection_schedule"] = SUBSKILLS[25]
LEGACY_ALIASES["rent_income_escalation"] = SUBSKILLS[26]
LEGACY_ALIASES["interest_on_investment"] = SUBSKILLS[27]
LEGACY_ALIASES["maturing_fixed_deposit"] = SUBSKILLS[28]
LEGACY_ALIASES["proceeds_disposal_fixed_assets"] = SUBSKILLS[29]
LEGACY_ALIASES["stock_purchases_projection"] = SUBSKILLS[30]
LEGACY_ALIASES["cash_vs_credit_purchases"] = SUBSKILLS[31]
LEGACY_ALIASES["creditors_payment"] = SUBSKILLS[32]
LEGACY_ALIASES["creditors_payment_schedule"] = SUBSKILLS[32]
LEGACY_ALIASES["creditors_settlement_discount"] = SUBSKILLS[33]
LEGACY_ALIASES["salaries_budget"] = SUBSKILLS[34]
LEGACY_ALIASES["variable_expenses"] = SUBSKILLS[35]
LEGACY_ALIASES["semivariable_expenses"] = SUBSKILLS[36]
LEGACY_ALIASES["fixed_expenses"] = SUBSKILLS[37]
LEGACY_ALIASES["insurance_advance_payment"] = SUBSKILLS[38]
LEGACY_ALIASES["loan_repayment_installment"] = SUBSKILLS[39]
LEGACY_ALIASES["surplus_deficit"] = SUBSKILLS[40]
LEGACY_ALIASES["bank_opening_closing"] = SUBSKILLS[41]
LEGACY_ALIASES["tracing_bank_balance"] = SUBSKILLS[42]
LEGACY_ALIASES["bank_overdraft"] = SUBSKILLS[43]
LEGACY_ALIASES["budget_vs_actual"] = SUBSKILLS[44]
LEGACY_ALIASES["variance_analysis"] = SUBSKILLS[45]
LEGACY_ALIASES["investigating_variances"] = SUBSKILLS[46]
LEGACY_ALIASES["corrective_actions_deficits"] = SUBSKILLS[47]
LEGACY_ALIASES["investment_strategies_surpluses"] = SUBSKILLS[48]
LEGACY_ALIASES["comprehensive_cash_budget"] = SUBSKILLS[49]
LEGACY_ALIASES["cash_budget"] = SUBSKILLS[49]

# Elementary aliases
LEGACY_ALIASES["elementary_budgeting_concepts"] = SUBSKILLS[0]
LEGACY_ALIASES["elementary_master_budget"] = SUBSKILLS[1]
LEGACY_ALIASES["elementary_cash_budget"] = SUBSKILLS[10]
LEGACY_ALIASES["elementary_non_cash_items"] = SUBSKILLS[11]
LEGACY_ALIASES["elementary_debtors_collection"] = SUBSKILLS[22]
LEGACY_ALIASES["elementary_creditors_payment"] = SUBSKILLS[32]
LEGACY_ALIASES["elementary_salaries_wages"] = SUBSKILLS[34]
LEGACY_ALIASES["elementary_variance_analysis"] = SUBSKILLS[44]
LEGACY_ALIASES["elementary_comprehensive_budget"] = SUBSKILLS[49]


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
wrap_accounting_module_exports(globals(), grade=10, topic_family='budgets')

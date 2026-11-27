"""Grade 12 Accounting Term 1 Topic 4: The accounting equation.
Archetypes 26 through 50 (Pillars 2, 3 & 4: Borrowings, Working Capital, Inventory Adjustments & Master Synthesis).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.accounting_equation_common import (
    change_fmt,
    make_equation_question,
    num_fmt,
    rand_fmt,
)


def _b26_loan_capital_repayment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    repay_val = rng.randint(20, 60) * 1_000

    prompt = (
        f"Kempton Park Logistics Ltd made a monthly capital repayment of {rand_fmt(repay_val)} against its long-term loan "
        f"via debit order from its commercial bank account (excluding interest).\n\n"
        f"Analyze the effect of this capital repayment on the accounting equation (A = O + L)."
    )
    correct = f"Assets: -{rand_fmt(repay_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(repay_val)}"
    distractors = [
        f"Assets: -{rand_fmt(repay_val)} | Owners' Equity: -{rand_fmt(repay_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(repay_val)} | Liabilities: +{rand_fmt(repay_val)}",
        f"Assets: +{rand_fmt(repay_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(repay_val)}",
    ]
    sol = [
        f"Debit Account: Mortgage Loan / Long-Term Borrowings (Liability) decreases (-{rand_fmt(repay_val)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(repay_val)}).",
        f"Owners' Equity: 0 (principal repayments do not affect profit).",
        f"Equation: -{rand_fmt(repay_val)} (A) = 0 (O) + (-{rand_fmt(repay_val)}) (L).",
    ]
    hints = [
        "Loan principal repayments reduce the amount owed to the lender (reduces Liabilities).",
        "Money leaves the bank, reducing Assets.",
        f"Both Assets and Liabilities decrease by {rand_fmt(repay_val)}.",
    ]
    return make_equation_question(
        "26_mortgage_loan_monthly_capital_repayment",
        "Loan Capital Repayment Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Loan Capital Repayment", -repay_val, 0, -repay_val),
        misconception_tags=["loan_principal_expense_error", "liability_reduction_debit"],
    )


def _b27_capitalised_interest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interest_val = rng.randint(15, 45) * 1_000

    prompt = (
        f"The loan statement from First National Bank shows that interest on the mortgage loan of {rand_fmt(interest_val)} "
        f"for the year was capitalised (added directly to the loan principal balance).\n\n"
        f"State the double entry and the impact on the accounting equation."
    )
    correct = f"Debit: Interest on Loan, Credit: Loan | Equity: -{rand_fmt(interest_val)}, Liabilities: +{rand_fmt(interest_val)}"
    distractors = [
        f"Debit: Loan, Credit: Bank | Assets: -{rand_fmt(interest_val)}, Liabilities: -{rand_fmt(interest_val)}",
        f"Debit: Interest on Loan, Credit: Bank | Assets: -{rand_fmt(interest_val)}, Equity: -{rand_fmt(interest_val)}",
        f"Debit: Bank, Credit: Interest on Loan | Assets: +{rand_fmt(interest_val)}, Equity: +{rand_fmt(interest_val)}",
    ]
    sol = [
        f"Debit Account: Interest on Loan (Finance Cost Expense) reduces Owners' Equity (-{rand_fmt(interest_val)}).",
        f"Credit Account: Loan (Liability) increases because the interest is added to the debt (+{rand_fmt(interest_val)}).",
        f"Assets: 0 (no cash was paid from the bank account).",
        f"Equation: 0 (A) = -{rand_fmt(interest_val)} (O) + (+{rand_fmt(interest_val)}) (L).",
    ]
    hints = [
        "Capitalised interest is an expense debited to Interest on Loan (reduces Owners' Equity).",
        "Because it was added to the debt instead of paid, credit the Loan liability.",
        f"Equity decreases and Liabilities increase by {rand_fmt(interest_val)}.",
    ]
    return make_equation_question(
        "27_capitalised_interest_on_mortgage_loan",
        "Capitalised Loan Interest Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Capitalised Loan Interest", 0, -interest_val, interest_val),
        misconception_tags=["capitalised_interest_asset_reduction_error", "loan_liability_credit"],
    )


def _b28_loan_current_portion_split(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    current_portion = rng.randint(25, 60) * 10_000

    prompt = (
        f"At year-end, the directors of Richards Bay Bulk Ltd determined that {rand_fmt(current_portion)} of the mortgage loan "
        f"principal must be repaid during the next financial year and must be reclassified as a current liability.\n\n"
        f"Analyze the net effect of this year-end reclassification on the accounting equation (A = O + L)."
    )
    correct = f"Assets: 0 | Owners' Equity: 0 | Liabilities: -{rand_fmt(current_portion)} and +{rand_fmt(current_portion)} (Net: 0)"
    distractors = [
        f"Assets: -{rand_fmt(current_portion)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(current_portion)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(current_portion)} | Liabilities: +{rand_fmt(current_portion)}",
        f"Assets: +{rand_fmt(current_portion)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(current_portion)}",
    ]
    sol = [
        f"Non-Current Liabilities (Loan) decreases by {rand_fmt(current_portion)}.",
        f"Current Liabilities (Current portion of loan) increases by {rand_fmt(current_portion)}.",
        f"Net change in total Liabilities = -{rand_fmt(current_portion)} + {rand_fmt(current_portion)} = 0.",
        f"Assets and Owners' Equity: 0.",
    ]
    hints = [
        "This is an internal liability swap between Non-Current and Current Liabilities.",
        "Total liabilities remain completely unchanged.",
        "Total Assets, Owners' Equity, and Liabilities have 0 net change.",
    ]
    return make_equation_question(
        "28_reclassification_of_current_portion_of_loan",
        "Reclassification of Current Portion of Loan",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Current Portion of Loan Reclassification", 0, 0, 0),
        misconception_tags=["loan_reclassification_cash_payment_error", "liability_swap_zero_net"],
    )


def _b29_fixed_deposit_investment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    deposit_val = rng.randint(20, 50) * 10_000

    prompt = (
        f"Secunda Refineries Ltd transferred {rand_fmt(deposit_val)} from its commercial current account into a 24-month "
        f"fixed deposit account at Standard Bank earning 9% p.a. interest.\n\n"
        f"What is the impact of this investment on the accounting equation?"
    )
    correct = f"Assets: +{rand_fmt(deposit_val)} and -{rand_fmt(deposit_val)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(deposit_val)} | Owners' Equity: +{rand_fmt(deposit_val)} | Liabilities: 0",
        f"Assets: -{rand_fmt(deposit_val)} | Owners' Equity: -{rand_fmt(deposit_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: 0 | Liabilities: -{rand_fmt(deposit_val)}",
    ]
    sol = [
        f"Debit Account: Fixed Deposit (Financial Asset) increases (+{rand_fmt(deposit_val)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(deposit_val)}).",
        f"Net change in total Assets = +{rand_fmt(deposit_val)} - {rand_fmt(deposit_val)} = 0.",
        f"Owners' Equity and Liabilities: 0.",
    ]
    hints = [
        "Investing cash into a fixed deposit is an asset-swap transaction.",
        "One asset (Fixed Deposit) increases while another (Bank) decreases.",
        "Net change in Assets is zero.",
    ]
    return make_equation_question(
        "29_fixed_deposit_investment_initial",
        "Fixed Deposit Initial Investment Asset Swap",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Fixed Deposit Investment", 0, 0, 0),
        misconception_tags=["fixed_deposit_expense_error", "financial_asset_debit_bank_credit"],
    )


def _b30_fixed_deposit_interest_capitalised(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interest_val = rng.randint(8, 28) * 1_000

    prompt = (
        f"Investec Bank notified Bloemfontein Properties Ltd that interest of {rand_fmt(interest_val)} on its fixed deposit "
        f"was capitalised and added directly to the fixed deposit principal balance.\n\n"
        f"Analyze the effect on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(interest_val)} | Owners' Equity: +{rand_fmt(interest_val)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(interest_val)} and -{rand_fmt(interest_val)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(interest_val)} | Liabilities: -{rand_fmt(interest_val)}",
        f"Assets: -{rand_fmt(interest_val)} | Owners' Equity: +{rand_fmt(interest_val)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Fixed Deposit (Asset) increases by {rand_fmt(interest_val)} (+{rand_fmt(interest_val)}).",
        f"Credit Account: Interest on Fixed Deposit (Operating / Investment Income) increases Owners' Equity by {rand_fmt(interest_val)} (+{rand_fmt(interest_val)}).",
        f"Liabilities: No change (0).",
        f"Equation: +{rand_fmt(interest_val)} (A) = +{rand_fmt(interest_val)} (O) + 0 (L).",
    ]
    hints = [
        "Capitalised interest increases the value of the investment asset.",
        "Interest earned is operating/investment income, increasing Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(interest_val)}.",
    ]
    return make_equation_question(
        "30_fixed_deposit_interest_capitalised",
        "Capitalised Fixed Deposit Interest",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Capitalised Investment Interest", interest_val, interest_val, 0),
        misconception_tags=["capitalised_interest_income_liability_error", "fixed_deposit_asset_addition"],
    )


def _b31_merchandise_cash_purchase(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stock_val = rng.randint(30, 80) * 1_000

    prompt = (
        f"Under the perpetual inventory system, Rustenburg Traders Ltd purchased trading stock for {rand_fmt(stock_val)} "
        f"and paid immediately by electronic funds transfer (EFT).\n\n"
        f"State the impact on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(stock_val)} and -{rand_fmt(stock_val)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(stock_val)} | Owners' Equity: -{rand_fmt(stock_val)} | Liabilities: 0",
        f"Assets: +{rand_fmt(stock_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(stock_val)}",
        f"Assets: +{rand_fmt(stock_val)} | Owners' Equity: +{rand_fmt(stock_val)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Trading Stock (Asset) increases (+{rand_fmt(stock_val)}).",
        f"Credit Account: Bank (Asset) decreases (-{rand_fmt(stock_val)}).",
        f"Net change in total Assets = 0.",
        f"Owners' Equity and Liabilities: 0.",
    ]
    hints = [
        "In the perpetual system, inventory purchases are recorded directly into the Trading Stock asset account.",
        "Cash leaving the bank reduces Bank (Asset).",
        "Net change in Assets is zero.",
    ]
    return make_equation_question(
        "31_merchandise_cash_purchase_perpetual",
        "Perpetual Inventory Cash Purchase Asset Swap",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Cash Purchase of Inventory", 0, 0, 0),
        misconception_tags=["perpetual_stock_immediate_expense_error", "trading_stock_debit_bank_credit"],
    )


def _b32_merchandise_credit_purchase(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    credit_val = rng.randint(40, 95) * 1_000

    prompt = (
        f"Kimberley Wholesale Ltd purchased merchandise on credit from Manufacturer Ltd for {rand_fmt(credit_val)} "
        f"(perpetual inventory system).\n\n"
        f"Analyze the effect on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(credit_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(credit_val)}"
    distractors = [
        f"Assets: +{rand_fmt(credit_val)} | Owners' Equity: -{rand_fmt(credit_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(credit_val)} | Liabilities: +{rand_fmt(credit_val)}",
        f"Assets: +{rand_fmt(credit_val)} and -{rand_fmt(credit_val)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Trading Stock (Asset) increases (+{rand_fmt(credit_val)}).",
        f"Credit Account: Creditors Control (Liability) increases (+{rand_fmt(credit_val)}).",
        f"Owners' Equity: 0.",
        f"Equation: +{rand_fmt(credit_val)} (A) = 0 (O) + (+{rand_fmt(credit_val)}) (L).",
    ]
    hints = [
        "Trading stock increases (Asset increases).",
        "Credit purchases mean money is owed to suppliers (Liabilities increase).",
        f"Both Assets and Liabilities increase by {rand_fmt(credit_val)}.",
    ]
    return make_equation_question(
        "32_merchandise_credit_purchase_perpetual",
        "Perpetual Inventory Credit Purchase",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Credit Purchase of Stock", credit_val, 0, credit_val),
        misconception_tags=["credit_purchases_expense_error", "creditors_control_liability_credit"],
    )


def _b33_merchandise_cash_sale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = 40_000
    selling = 60_000  # 50% markup
    gp = selling - cost

    prompt = (
        f"Durban Distributors Ltd sold goods for {rand_fmt(selling)} cash. The cost price of the goods sold was "
        f"{rand_fmt(cost)} (perpetual inventory system).\n\n"
        f"Analyze the combined net impact of this sale transaction on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(gp)} (Bank +{rand_fmt(selling)}, Stock -{rand_fmt(cost)}) | Owners' Equity: +{rand_fmt(gp)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(selling)} | Owners' Equity: +{rand_fmt(selling)} | Liabilities: 0",
        f"Assets: +{rand_fmt(selling)} | Owners' Equity: +{rand_fmt(gp)} | Liabilities: +{rand_fmt(cost)}",
        f"Assets: +{rand_fmt(cost)} | Owners' Equity: +{rand_fmt(gp)} | Liabilities: 0",
    ]
    sol = [
        f"1. Sales entry: Bank increases by {rand_fmt(selling)} (+{rand_fmt(selling)} A); Sales increases Owners' Equity (+{rand_fmt(selling)} O).",
        f"2. Cost of sales entry: Trading Stock decreases by {rand_fmt(cost)} (-{rand_fmt(cost)} A); Cost of Sales decreases Owners' Equity (-{rand_fmt(cost)} O).",
        f"Combined Net Effect: Assets change by +{rand_fmt(selling)} - {rand_fmt(cost)} = +{rand_fmt(gp)}; Owners' Equity changes by +{rand_fmt(selling)} - {rand_fmt(cost)} = +{rand_fmt(gp)}.",
        f"Liabilities: 0.",
    ]
    hints = [
        "A sales transaction under perpetual inventory has two entries: selling price and cost price.",
        "Net Assets change = Cash received minus Stock cost = Gross Profit.",
        f"Both Net Assets and Owners' Equity increase by the gross profit of {rand_fmt(gp)}.",
    ]
    return make_equation_question(
        "33_merchandise_cash_sale_with_cost_of_sales",
        "Cash Sale of Merchandise Net Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Cash Sale with Cost of Sales", gp, gp, 0),
        misconception_tags=["sales_without_cost_of_sales_error", "net_asset_gross_profit_gain"],
    )


def _b34_merchandise_credit_sale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = 50_000
    selling = 80_000
    gp = selling - cost

    prompt = (
        f"Vanderbijl Retailers Ltd sold merchandise on credit to Debtor T. Mokoena for {rand_fmt(selling)}. "
        f"The cost of the merchandise was {rand_fmt(cost)}.\n\n"
        f"State the net impact of this credit sale on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(gp)} (Debtors +{rand_fmt(selling)}, Stock -{rand_fmt(cost)}) | Owners' Equity: +{rand_fmt(gp)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(selling)} | Owners' Equity: +{rand_fmt(selling)} | Liabilities: 0",
        f"Assets: +{rand_fmt(cost)} | Owners' Equity: +{rand_fmt(gp)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(gp)} | Liabilities: -{rand_fmt(gp)}",
    ]
    sol = [
        f"Debtors Control (Asset) increases by {rand_fmt(selling)} (+{rand_fmt(selling)}).",
        f"Trading Stock (Asset) decreases by cost: -{rand_fmt(cost)}.",
        f"Net change in Assets = +{rand_fmt(selling)} - {rand_fmt(cost)} = +{rand_fmt(gp)}.",
        f"Net change in Owners' Equity = Sales ({rand_fmt(selling)}) - Cost of Sales ({rand_fmt(cost)}) = +{rand_fmt(gp)}.",
        f"Liabilities: 0.",
    ]
    hints = [
        "Debtors increase by selling price; Trading Stock decreases by cost price.",
        "Net increase in Assets equals Gross Profit.",
        f"Both Net Assets and Owners' Equity increase by {rand_fmt(gp)}.",
    ]
    return make_equation_question(
        "34_merchandise_credit_sale_with_cost_of_sales",
        "Credit Sale of Merchandise Net Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Credit Sale with Cost of Sales", gp, gp, 0),
        misconception_tags=["credit_sale_debtors_vs_stock", "gross_profit_net_equity_addition"],
    )


def _b35_debtors_returns(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = 10_000
    selling = 15_000
    net_red = selling - cost

    prompt = (
        f"A debtor returned damaged goods sold on credit. A credit note for {rand_fmt(selling)} was issued. "
        f"The goods were returned to inventory at their original cost price of {rand_fmt(cost)}.\n\n"
        f"Analyze the combined net impact of this return on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(net_red)} (Debtors -{rand_fmt(selling)}, Stock +{rand_fmt(cost)}) | Owners' Equity: -{rand_fmt(net_red)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(selling)} | Owners' Equity: -{rand_fmt(selling)} | Liabilities: 0",
        f"Assets: +{rand_fmt(cost)} | Owners' Equity: -{rand_fmt(net_red)} | Liabilities: 0",
        f"Assets: -{rand_fmt(selling)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(selling)}",
    ]
    sol = [
        f"Debtors Control decreases by {rand_fmt(selling)} (-{rand_fmt(selling)} A); Debtors Allowances reduces Owners' Equity (-{rand_fmt(selling)} O).",
        f"Trading Stock increases by cost: +{rand_fmt(cost)} A; Cost of Sales credited, increasing Owners' Equity: +{rand_fmt(cost)} O.",
        f"Net change in Assets = -{rand_fmt(selling)} + {rand_fmt(cost)} = -{rand_fmt(net_red)}.",
        f"Net change in Owners' Equity = -{rand_fmt(selling)} + {rand_fmt(cost)} = -{rand_fmt(net_red)}.",
        f"Liabilities: 0.",
    ]
    hints = [
        "Debtors return reverses both selling price and cost price.",
        "Debtors decrease by selling price; Trading Stock increases by cost price.",
        f"Net Assets and Owners' Equity both decrease by {rand_fmt(net_red)}.",
    ]
    return make_equation_question(
        "35_debtors_allowances_credit_note_issued",
        "Debtors Returns and Allowances Net Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Debtors Allowances", -net_red, -net_red, 0),
        misconception_tags=["debtors_returns_cost_omission", "net_asset_reduction_on_returns"],
    )


def _b36_discount_allowed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    discount_val = rng.randint(2, 8) * 1_000

    prompt = (
        f"Debtor S. Khumalo paid his account early and was granted a prompt settlement discount of {rand_fmt(discount_val)}.\n\n"
        f"State the impact of granting this discount on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(discount_val)} | Owners' Equity: -{rand_fmt(discount_val)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(discount_val)} | Owners' Equity: +{rand_fmt(discount_val)} | Liabilities: 0",
        f"Assets: -{rand_fmt(discount_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(discount_val)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(discount_val)} | Liabilities: +{rand_fmt(discount_val)}",
    ]
    sol = [
        f"Debit Account: Discount Allowed (Operating Expense) reduces Owners' Equity (-{rand_fmt(discount_val)}).",
        f"Credit Account: Debtors Control (Asset) decreases (-{rand_fmt(discount_val)}).",
        f"Liabilities: 0.",
        f"Equation: -{rand_fmt(discount_val)} (A) = -{rand_fmt(discount_val)} (O) + 0 (L).",
    ]
    hints = [
        "Discount allowed is an expense to the business, reducing Owners' Equity.",
        "It cancels part of the debtor's balance, reducing Debtors (Assets).",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(discount_val)}.",
    ]
    return make_equation_question(
        "36_settlement_discount_granted_to_debtor",
        "Settlement Discount Allowed Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Discount Allowed", -discount_val, -discount_val, 0),
        misconception_tags=["discount_allowed_income_error", "debtors_control_credit_discount"],
    )


def _b37_discount_received(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    discount_val = rng.randint(3, 12) * 1_000

    prompt = (
        f"Uitenhage Motors Ltd settled its account with supplier Shell Lubricants and received a prompt payment discount "
        f"of {rand_fmt(discount_val)}.\n\n"
        f"Analyze the effect of the discount received on the accounting equation (A = O + L)."
    )
    correct = f"Assets: 0 | Owners' Equity: +{rand_fmt(discount_val)} | Liabilities: -{rand_fmt(discount_val)}"
    distractors = [
        f"Assets: +{rand_fmt(discount_val)} | Owners' Equity: +{rand_fmt(discount_val)} | Liabilities: 0",
        f"Assets: -{rand_fmt(discount_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(discount_val)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(discount_val)} | Liabilities: +{rand_fmt(discount_val)}",
    ]
    sol = [
        f"Debit Account: Creditors Control (Liability) decreases (-{rand_fmt(discount_val)}).",
        f"Credit Account: Discount Received (Operating Income) increases Owners' Equity (+{rand_fmt(discount_val)}).",
        f"Assets: 0 (the discount itself involves no cash flow).",
        f"Equation: 0 (A) = +{rand_fmt(discount_val)} (O) + (-{rand_fmt(discount_val)}) (L).",
    ]
    hints = [
        "Discount received reduces the liability owed to creditors.",
        "It is treated as operating income, increasing Owners' Equity.",
        "Assets are unaffected by the discount entry itself.",
    ]
    return make_equation_question(
        "37_settlement_discount_received_from_creditor",
        "Settlement Discount Received Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Discount Received", 0, discount_val, -discount_val),
        misconception_tags=["discount_received_asset_error", "creditors_control_debit_discount"],
    )


def _b38_bad_debts_written_off(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bad_debt = rng.randint(5, 18) * 1_000

    prompt = (
        f"Debtor P. Sithole was declared insolvent. His remaining balance of {rand_fmt(bad_debt)} was written off as irrecoverable.\n\n"
        f"Analyze the impact on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(bad_debt)} | Owners' Equity: -{rand_fmt(bad_debt)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(bad_debt)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(bad_debt)}",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(bad_debt)} | Liabilities: +{rand_fmt(bad_debt)}",
        f"Assets: +{rand_fmt(bad_debt)} | Owners' Equity: -{rand_fmt(bad_debt)} | Liabilities: 0",
    ]
    sol = [
        f"Debit Account: Bad Debts (Operating Expense) reduces Owners' Equity (-{rand_fmt(bad_debt)}).",
        f"Credit Account: Debtors Control (Asset) decreases (-{rand_fmt(bad_debt)}).",
        f"Liabilities: 0.",
        f"Equation: -{rand_fmt(bad_debt)} (A) = -{rand_fmt(bad_debt)} (O) + 0 (L).",
    ]
    hints = [
        "Bad debts is an operating expense, reducing Owners' Equity.",
        "Writing off an account removes the receivable, reducing Debtors (Assets).",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(bad_debt)}.",
    ]
    return make_equation_question(
        "38_bad_debts_written_off_uncollectable",
        "Bad Debts Written Off Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Bad Debts Written Off", -bad_debt, -bad_debt, 0),
        misconception_tags=["bad_debts_liability_error", "debtors_control_asset_credit"],
    )


def _b39_bad_debts_recovered(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    recovered = rng.randint(4, 15) * 1_000

    prompt = (
        f"An EFT of {rand_fmt(recovered)} was received from debtor M. Venter whose debt was written off as bad in the prior year.\n\n"
        f"State the double entry and impact on the accounting equation."
    )
    correct = f"Debit: Bank, Credit: Bad Debts Recovered | Assets: +{rand_fmt(recovered)}, Equity: +{rand_fmt(recovered)}"
    distractors = [
        f"Debit: Bank, Credit: Debtors Control | Assets: +{rand_fmt(recovered)} and -{rand_fmt(recovered)} (Net: 0), Equity: 0",
        f"Debit: Bad Debts Recovered, Credit: Bank | Assets: -{rand_fmt(recovered)}, Equity: -{rand_fmt(recovered)}",
        f"Debit: Debtors Control, Credit: Bad Debts Recovered | Assets: +{rand_fmt(recovered)}, Liabilities: +{rand_fmt(recovered)}",
    ]
    sol = [
        f"Debit Account: Bank (Asset) increases (+{rand_fmt(recovered)}).",
        f"Credit Account: Bad Debts Recovered (Operating Income) increases Owners' Equity (+{rand_fmt(recovered)}).",
        f"Liabilities: 0.",
        f"Impact: Assets +{rand_fmt(recovered)}, Owners' Equity +{rand_fmt(recovered)}, Liabilities 0.",
    ]
    hints = [
        "Cash received increases Bank (Assets).",
        "Debts written off previously are credited to Bad Debts Recovered (Income), increasing Owners' Equity.",
        f"Both Assets and Equity increase by {rand_fmt(recovered)}.",
    ]
    return make_equation_question(
        "39_bad_debts_recovered_previous_year",
        "Bad Debts Recovered Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Bad Debts Recovered", recovered, recovered, 0),
        misconception_tags=["bad_debts_recovered_debtors_credit_error", "operating_income_equity_credit"],
    )


def _b40_provision_bad_debts_increase(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    increase_val = rng.randint(3, 10) * 1_000

    prompt = (
        f"At financial year-end, the Provision for Bad Debts must be increased by {rand_fmt(increase_val)} based on aging analysis.\n\n"
        f"Analyze the effect on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(increase_val)} (Net Debtors) | Owners' Equity: -{rand_fmt(increase_val)} | Liabilities: 0"
    distractors = [
        f"Assets: 0 | Owners' Equity: -{rand_fmt(increase_val)} | Liabilities: +{rand_fmt(increase_val)}",
        f"Assets: +{rand_fmt(increase_val)} | Owners' Equity: +{rand_fmt(increase_val)} | Liabilities: 0",
        f"Assets: -{rand_fmt(increase_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(increase_val)}",
    ]
    sol = [
        f"Debit Account: Provision for Bad Debts Adjustment (Operating Expense) reduces Owners' Equity (-{rand_fmt(increase_val)}).",
        f"Credit Account: Provision for Bad Debts (Contra-asset) reduces Net Debtors / Total Assets (-{rand_fmt(increase_val)}).",
        f"Liabilities: 0.",
        f"Equation: -{rand_fmt(increase_val)} (A) = -{rand_fmt(increase_val)} (O) + 0 (L).",
    ]
    hints = [
        "An increase in provision is an operating expense, reducing Owners' Equity.",
        "Provision for bad debts is a contra-asset deducted from Debtors, reducing Assets.",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(increase_val)}.",
    ]
    return make_equation_question(
        "40_provision_for_bad_debts_adjustment_increase",
        "Provision for Bad Debts Increase",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Provision for Bad Debts Increase", -increase_val, -increase_val, 0),
        misconception_tags=["provision_liability_classification_error", "contra_asset_net_reduction"],
    )


def _b41_provision_bad_debts_decrease(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    decrease_val = rng.randint(2, 8) * 1_000

    prompt = (
        f"Improved debtor collections allowed Rustenburg Timber Ltd to decrease its Provision for Bad Debts by {rand_fmt(decrease_val)}.\n\n"
        f"Analyze the impact on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(decrease_val)} (Net Debtors) | Owners' Equity: +{rand_fmt(decrease_val)} | Liabilities: 0"
    distractors = [
        f"Assets: 0 | Owners' Equity: +{rand_fmt(decrease_val)} | Liabilities: -{rand_fmt(decrease_val)}",
        f"Assets: -{rand_fmt(decrease_val)} | Owners' Equity: -{rand_fmt(decrease_val)} | Liabilities: 0",
        f"Assets: +{rand_fmt(decrease_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(decrease_val)}",
    ]
    sol = [
        f"Debit Account: Provision for Bad Debts decreases (reducing negative asset, which increases Net Debtors / Assets by +{rand_fmt(decrease_val)}).",
        f"Credit Account: Provision for Bad Debts Adjustment (Operating Income) increases Owners' Equity (+{rand_fmt(decrease_val)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(decrease_val)} (A) = +{rand_fmt(decrease_val)} (O) + 0 (L).",
    ]
    hints = [
        "A decrease in provision is recognized as other operating income, increasing Owners' Equity.",
        "Reducing the negative contra-asset increases net receivables (Assets increase).",
        f"Both Assets and Owners' Equity increase by {rand_fmt(decrease_val)}.",
    ]
    return make_equation_question(
        "41_provision_for_bad_debts_adjustment_decrease",
        "Provision for Bad Debts Decrease",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Provision for Bad Debts Decrease", decrease_val, decrease_val, 0),
        misconception_tags=["provision_decrease_expense_error", "contra_asset_net_increase"],
    )


def _b42_accrued_operating_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    water_bill = rng.randint(8, 24) * 1_000

    prompt = (
        f"The municipal water and electricity statement for February 2024 amounting to {rand_fmt(water_bill)} was received "
        f"after year-end and remained unpaid on 28 February 2024.\n\n"
        f"State the impact on the accounting equation (A = O + L)."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(water_bill)} | Liabilities: +{rand_fmt(water_bill)}"
    distractors = [
        f"Assets: -{rand_fmt(water_bill)} | Owners' Equity: -{rand_fmt(water_bill)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(water_bill)} | Liabilities: -{rand_fmt(water_bill)}",
        f"Assets: +{rand_fmt(water_bill)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(water_bill)}",
    ]
    sol = [
        f"Debit Account: Water and Electricity (Operating Expense) reduces Owners' Equity (-{rand_fmt(water_bill)}).",
        f"Credit Account: Accrued Expenses (Current Liability) increases (+{rand_fmt(water_bill)}).",
        f"Assets: 0 (cash has not yet been paid).",
        f"Equation: 0 (A) = -{rand_fmt(water_bill)} (O) + (+{rand_fmt(water_bill)}) (L).",
    ]
    hints = [
        "Unpaid expenses are accrued expenses (Current Liabilities).",
        "The expense reduces net profit and therefore reduces Owners' Equity.",
        "Assets are unaffected until payment.",
    ]
    return make_equation_question(
        "42_accrued_expense_adjustment_operating",
        "Accrued Operating Expense Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Accrued Municipal Bill", 0, -water_bill, water_bill),
        misconception_tags=["accrued_expense_bank_credit_error", "accrued_expense_current_liability"],
    )


def _b43_prepaid_operating_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prepaid_ins = rng.randint(6, 18) * 1_000

    prompt = (
        f"The insurance expense account in the trial balance includes {rand_fmt(prepaid_ins)} paid for policy coverage "
        f"relating to the following financial year.\n\n"
        f"Analyze the effect of adjusting for this prepaid expense on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(prepaid_ins)} | Owners' Equity: +{rand_fmt(prepaid_ins)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(prepaid_ins)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(prepaid_ins)}",
        f"Assets: -{rand_fmt(prepaid_ins)} | Owners' Equity: -{rand_fmt(prepaid_ins)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(prepaid_ins)} | Liabilities: +{rand_fmt(prepaid_ins)}",
    ]
    sol = [
        f"Debit Account: Prepaid Expenses (Current Asset) increases (+{rand_fmt(prepaid_ins)}).",
        f"Credit Account: Insurance (Expense reduction increases net profit / Owners' Equity: +{rand_fmt(prepaid_ins)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(prepaid_ins)} (A) = +{rand_fmt(prepaid_ins)} (O) + 0 (L).",
    ]
    hints = [
        "Prepaid expenses represent an unused benefit, creating a Current Asset.",
        "Removing the unexpired cost reduces the expense, which increases Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(prepaid_ins)}.",
    ]
    return make_equation_question(
        "43_prepaid_expense_adjustment_operating",
        "Prepaid Expense Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Prepaid Insurance", prepaid_ins, prepaid_ins, 0),
        misconception_tags=["prepaid_expense_liability_error", "expense_reduction_equity_gain"],
    )


def _b44_accrued_income_adjustment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    accrued_rent = rng.randint(12, 35) * 1_000

    prompt = (
        f"Rent income of {rand_fmt(accrued_rent)} for February 2024 has been earned from tenant Apex Ltd but was not "
        f"yet received by financial year-end.\n\n"
        f"Analyze the impact of bringing this accrued income into account on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(accrued_rent)} | Owners' Equity: +{rand_fmt(accrued_rent)} | Liabilities: 0"
    distractors = [
        f"Assets: 0 | Owners' Equity: +{rand_fmt(accrued_rent)} | Liabilities: -{rand_fmt(accrued_rent)}",
        f"Assets: -{rand_fmt(accrued_rent)} | Owners' Equity: -{rand_fmt(accrued_rent)} | Liabilities: 0",
        f"Assets: +{rand_fmt(accrued_rent)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(accrued_rent)}",
    ]
    sol = [
        f"Debit Account: Accrued Income (Current Asset) increases (+{rand_fmt(accrued_rent)}).",
        f"Credit Account: Rent Income (Operating Income) increases Owners' Equity (+{rand_fmt(accrued_rent)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(accrued_rent)} (A) = +{rand_fmt(accrued_rent)} (O) + 0 (L).",
    ]
    hints = [
        "Accrued income is income earned but not yet received (Current Asset).",
        "Recognizing earned income increases profit and Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(accrued_rent)}.",
    ]
    return make_equation_question(
        "44_accrued_income_adjustment_operating",
        "Accrued Income Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Accrued Rent Income", accrued_rent, accrued_rent, 0),
        misconception_tags=["accrued_income_liability_error", "earned_income_equity_addition"],
    )


def _b45_deferred_income_adjustment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    deferred_rent = rng.randint(10, 25) * 1_000

    prompt = (
        f"The Rent Income account includes {rand_fmt(deferred_rent)} received in advance from a tenant covering "
        f"the first month of the following financial year.\n\n"
        f"State the impact of adjusting for this deferred income on the accounting equation."
    )
    correct = f"Assets: 0 | Owners' Equity: -{rand_fmt(deferred_rent)} | Liabilities: +{rand_fmt(deferred_rent)}"
    distractors = [
        f"Assets: -{rand_fmt(deferred_rent)} | Owners' Equity: -{rand_fmt(deferred_rent)} | Liabilities: 0",
        f"Assets: +{rand_fmt(deferred_rent)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(deferred_rent)}",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(deferred_rent)} | Liabilities: -{rand_fmt(deferred_rent)}",
    ]
    sol = [
        f"Debit Account: Rent Income (Income reduction reduces Owners' Equity: -{rand_fmt(deferred_rent)}).",
        f"Credit Account: Income Received in Advance (Current Liability) increases (+{rand_fmt(deferred_rent)}).",
        f"Assets: 0 (the cash was already banked in an earlier entry).",
        f"Equation: 0 (A) = -{rand_fmt(deferred_rent)} (O) + (+{rand_fmt(deferred_rent)}) (L).",
    ]
    hints = [
        "Income received in advance is unearned and represents a Current Liability.",
        "Removing unearned income reduces current period profit and Owners' Equity.",
        "Assets are unaffected by this year-end adjustment entry.",
    ]
    return make_equation_question(
        "45_deferred_income_adjustment_operating",
        "Deferred Income Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Income Received in Advance", 0, -deferred_rent, deferred_rent),
        misconception_tags=["deferred_income_asset_error", "unearned_revenue_liability"],
    )


def _b46_trading_stock_deficit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    deficit_val = rng.randint(8, 25) * 1_000

    prompt = (
        f"A physical inventory count on 28 February 2024 revealed that trading stock on hand was {rand_fmt(deficit_val)} "
        f"less than the balance in the perpetual stock ledger (trading stock deficit).\n\n"
        f"Analyze the effect on the accounting equation."
    )
    correct = f"Assets: -{rand_fmt(deficit_val)} | Owners' Equity: -{rand_fmt(deficit_val)} | Liabilities: 0"
    distractors = [
        f"Assets: -{rand_fmt(deficit_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(deficit_val)}",
        f"Assets: +{rand_fmt(deficit_val)} | Owners' Equity: -{rand_fmt(deficit_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: -{rand_fmt(deficit_val)} | Liabilities: -{rand_fmt(deficit_val)}",
    ]
    sol = [
        f"Debit Account: Trading Stock Deficit (Operating Expense) reduces Owners' Equity (-{rand_fmt(deficit_val)}).",
        f"Credit Account: Trading Stock (Asset) decreases to match physical count (-{rand_fmt(deficit_val)}).",
        f"Liabilities: 0.",
        f"Equation: -{rand_fmt(deficit_val)} (A) = -{rand_fmt(deficit_val)} (O) + 0 (L).",
    ]
    hints = [
        "Trading stock deficit is an operating loss/expense reducing Owners' Equity.",
        "The Trading Stock asset account is reduced to reflect the actual physical count.",
        f"Both Assets and Owners' Equity decrease by {rand_fmt(deficit_val)}.",
    ]
    return make_equation_question(
        "46_trading_stock_deficit_physical_count",
        "Trading Stock Deficit Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Trading Stock Deficit", -deficit_val, -deficit_val, 0),
        misconception_tags=["stock_deficit_liability_error", "inventory_asset_credit"],
    )


def _b47_trading_stock_surplus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    surplus_val = rng.randint(3, 12) * 1_000

    prompt = (
        f"A physical inventory count at year-end showed trading stock on hand of {rand_fmt(surplus_val)} more than the "
        f"balance shown in the perpetual inventory records (trading stock surplus).\n\n"
        f"Analyze the impact on the accounting equation."
    )
    correct = f"Assets: +{rand_fmt(surplus_val)} | Owners' Equity: +{rand_fmt(surplus_val)} | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(surplus_val)} | Owners' Equity: 0 | Liabilities: -{rand_fmt(surplus_val)}",
        f"Assets: -{rand_fmt(surplus_val)} | Owners' Equity: -{rand_fmt(surplus_val)} | Liabilities: 0",
        f"Assets: 0 | Owners' Equity: +{rand_fmt(surplus_val)} | Liabilities: +{rand_fmt(surplus_val)}",
    ]
    sol = [
        f"Debit Account: Trading Stock (Asset) increases to match physical count (+{rand_fmt(surplus_val)}).",
        f"Credit Account: Trading Stock Surplus (Other Operating Income) increases Owners' Equity (+{rand_fmt(surplus_val)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(surplus_val)} (A) = +{rand_fmt(surplus_val)} (O) + 0 (L).",
    ]
    hints = [
        "Trading stock surplus increases the recorded inventory asset.",
        "The surplus is credited as other operating income, increasing Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(surplus_val)}.",
    ]
    return make_equation_question(
        "47_trading_stock_surplus_physical_count",
        "Trading Stock Surplus Accounting Equation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Trading Stock Surplus", surplus_val, surplus_val, 0),
        misconception_tags=["trading_stock_surplus_liability_error", "stock_asset_debit"],
    )


def _b48_consumables_on_hand(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    consumables_val = rng.randint(4, 15) * 1_000

    prompt = (
        f"A physical count of stationery and packing materials on 28 February 2024 revealed consumable stores on hand "
        f"costing {rand_fmt(consumables_val)}.\n\n"
        f"State the double entry and impact on the accounting equation."
    )
    correct = f"Debit: Consumable Stores on Hand, Credit: Consumable Stores | Assets: +{rand_fmt(consumables_val)}, Equity: +{rand_fmt(consumables_val)}"
    distractors = [
        f"Debit: Consumable Stores, Credit: Bank | Assets: -{rand_fmt(consumables_val)}, Equity: -{rand_fmt(consumables_val)}",
        f"Debit: Consumable Stores, Credit: Consumable Stores on Hand | Assets: -{rand_fmt(consumables_val)}, Equity: -{rand_fmt(consumables_val)}",
        f"Debit: Consumable Stores on Hand, Credit: Creditors | Assets: +{rand_fmt(consumables_val)}, Liabilities: +{rand_fmt(consumables_val)}",
    ]
    sol = [
        f"Debit Account: Consumable Stores on Hand (Current Asset) increases (+{rand_fmt(consumables_val)}).",
        f"Credit Account: Consumable Stores (Expense reduction increases net profit / Owners' Equity: +{rand_fmt(consumables_val)}).",
        f"Liabilities: 0.",
        f"Impact: Assets +{rand_fmt(consumables_val)}, Owners' Equity +{rand_fmt(consumables_val)}, Liabilities 0.",
    ]
    hints = [
        "Unused consumable stores at year-end are an inventory asset (Consumable Stores on Hand).",
        "Removing unused stores from the expense account increases Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(consumables_val)}.",
    ]
    return make_equation_question(
        "48_consumable_stores_on_hand_adjustment",
        "Consumable Stores on Hand Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Consumables on Hand", consumables_val, consumables_val, 0),
        misconception_tags=["consumables_on_hand_liability_error", "expense_reversal_equity_addition"],
    )


def _b49_composite_error_reversal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    correction_val = rng.randint(15, 35) * 1_000

    prompt = (
        f"An invoice of {rand_fmt(correction_val)} for the installation of an air conditioning unit on a delivery truck "
        f"was mistakenly debited to Vehicle Repairs instead of Vehicles. The error is now corrected.\n\n"
        f"Analyze the impact of this correction entry on the accounting equation (A = O + L)."
    )
    correct = f"Assets: +{rand_fmt(correction_val)} (Vehicles) | Owners' Equity: +{rand_fmt(correction_val)} (Repairs reduced) | Liabilities: 0"
    distractors = [
        f"Assets: +{rand_fmt(correction_val)} and -{rand_fmt(correction_val)} (Net: 0) | Owners' Equity: 0 | Liabilities: 0",
        f"Assets: -{rand_fmt(correction_val)} | Owners' Equity: -{rand_fmt(correction_val)} | Liabilities: 0",
        f"Assets: +{rand_fmt(correction_val)} | Owners' Equity: 0 | Liabilities: +{rand_fmt(correction_val)}",
    ]
    sol = [
        f"Debit Account: Vehicles (Asset) increases (+{rand_fmt(correction_val)}).",
        f"Credit Account: Vehicle Repairs (Expense reduction increases net profit / Owners' Equity: +{rand_fmt(correction_val)}).",
        f"Liabilities: 0.",
        f"Equation: +{rand_fmt(correction_val)} (A) = +{rand_fmt(correction_val)} (O) + 0 (L).",
    ]
    hints = [
        "Debiting Vehicles capitalises the expenditure as an Asset.",
        "Crediting Vehicle Repairs removes an incorrect expense, increasing Owners' Equity.",
        f"Both Assets and Owners' Equity increase by {rand_fmt(correction_val)}.",
    ]
    return make_equation_question(
        "49_complex_composite_adjustment_dual_impact",
        "Capital vs Revenue Expenditure Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Capital vs Revenue Correction", correction_val, correction_val, 0),
        misconception_tags=["correction_of_error_asset_swap_error", "repairs_reversal_equity_gain"],
    )


def _b50_master_equation_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # 4 distinct transactions:
    # 1. Share issue: A +100 000, O +100 000
    # 2. Equipment on credit: A +50 000, L +50 000
    # 3. Bad debts: A -10 000, O -10 000
    # 4. Loan repayment: A -20 000, L -20 000
    t1_val = 100_000
    t2_val = 50_000
    t3_val = 10_000
    t4_val = 20_000

    net_a = t1_val + t2_val - t3_val - t4_val  # 120 000
    net_o = t1_val - t3_val                    # 90 000
    net_l = t2_val - t4_val                    # 30 000

    prompt = (
        f"Master Accounting Equation Synthesis: Consider the cumulative effect of the following 4 corporate transactions "
        f"occurring in Emalahleni Industrial Ltd during February 2024:\n\n"
        f"1. Issued new ordinary shares for cash: {rand_fmt(t1_val)}\n"
        f"2. Purchased machinery on credit: {rand_fmt(t2_val)}\n"
        f"3. Wrote off an irrecoverable debtor balance: {rand_fmt(t3_val)}\n"
        f"4. Paid a capital loan installment from the bank: {rand_fmt(t4_val)}\n\n"
        f"Refer to the accounting equation matrix diagram. Calculate the overall net change in Total Assets, Owners' Equity, "
        f"and Liabilities."
    )
    correct = f"Assets: +{rand_fmt(net_a)} | Owners' Equity: +{rand_fmt(net_o)} | Liabilities: +{rand_fmt(net_l)}"
    distractors = [
        f"Assets: +{rand_fmt(net_a)} | Owners' Equity: +{rand_fmt(t1_val)} | Liabilities: +{rand_fmt(t2_val)}",
        f"Assets: +{rand_fmt(net_a - 20_000)} | Owners' Equity: +{rand_fmt(net_o)} | Liabilities: +{rand_fmt(net_l - 10_000)}",
        f"Assets: +{rand_fmt(net_a)} | Owners' Equity: +{rand_fmt(net_o - 10_000)} | Liabilities: +{rand_fmt(net_l + 10_000)}",
    ]
    sol = [
        f"Transaction 1: Assets +{rand_fmt(t1_val)} | Owners' Equity +{rand_fmt(t1_val)} | Liabilities 0.",
        f"Transaction 2: Assets +{rand_fmt(t2_val)} | Owners' Equity 0 | Liabilities +{rand_fmt(t2_val)}.",
        f"Transaction 3: Assets -{rand_fmt(t3_val)} | Owners' Equity -{rand_fmt(t3_val)} | Liabilities 0.",
        f"Transaction 4: Assets -{rand_fmt(t4_val)} | Owners' Equity 0 | Liabilities -{rand_fmt(t4_val)}.",
        f"Cumulative Net Effect:\n"
        f"Assets: +{rand_fmt(t1_val)} + {rand_fmt(t2_val)} - {rand_fmt(t3_val)} - {rand_fmt(t4_val)} = +{rand_fmt(net_a)}.\n"
        f"Owners' Equity: +{rand_fmt(t1_val)} - {rand_fmt(t3_val)} = +{rand_fmt(net_o)}.\n"
        f"Liabilities: +{rand_fmt(t2_val)} - {rand_fmt(t4_val)} = +{rand_fmt(net_l)}.\n"
        f"Check: +{rand_fmt(net_a)} (A) = +{rand_fmt(net_o)} (O) + (+{rand_fmt(net_l)}) (L). Equilibrium holds!",
    ]
    hints = [
        "Sum the effect of all 4 transactions column by column for Assets, Owners' Equity, and Liabilities.",
        f"Assets: +{rand_fmt(t1_val)} + {rand_fmt(t2_val)} - {rand_fmt(t3_val)} - {rand_fmt(t4_val)} = +{rand_fmt(net_a)}.",
        f"Owners' Equity: +{rand_fmt(t1_val)} - {rand_fmt(t3_val)} = +{rand_fmt(net_o)}. Liabilities: +{rand_fmt(t2_val)} - {rand_fmt(t4_val)} = +{rand_fmt(net_l)}.",
    ]
    return make_equation_question(
        "50_master_accounting_equation_multi_transaction_synthesis",
        "Master Multi-Transaction Accounting Equation Synthesis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="table",
        table_vals=("Master Multi-Transaction Synthesis", net_a, net_o, net_l),
        misconception_tags=["multi_transaction_aggregation_error", "cumulative_equation_balance"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_mortgage_loan_monthly_capital_repayment": _b26_loan_capital_repayment,
    "27_capitalised_interest_on_mortgage_loan": _b27_capitalised_interest,
    "28_reclassification_of_current_portion_of_loan": _b28_loan_current_portion_split,
    "29_fixed_deposit_investment_initial": _b29_fixed_deposit_investment,
    "30_fixed_deposit_interest_capitalised": _b30_fixed_deposit_interest_capitalised,
    "31_merchandise_cash_purchase_perpetual": _b31_merchandise_cash_purchase,
    "32_merchandise_credit_purchase_perpetual": _b32_merchandise_credit_purchase,
    "33_merchandise_cash_sale_with_cost_of_sales": _b33_merchandise_cash_sale,
    "34_merchandise_credit_sale_with_cost_of_sales": _b34_merchandise_credit_sale,
    "35_debtors_allowances_credit_note_issued": _b35_debtors_returns,
    "36_settlement_discount_granted_to_debtor": _b36_discount_allowed,
    "37_settlement_discount_received_from_creditor": _b37_discount_received,
    "38_bad_debts_written_off_uncollectable": _b38_bad_debts_written_off,
    "39_bad_debts_recovered_previous_year": _b39_bad_debts_recovered,
    "40_provision_for_bad_debts_adjustment_increase": _b40_provision_bad_debts_increase,
    "41_provision_for_bad_debts_adjustment_decrease": _b41_provision_bad_debts_decrease,
    "42_accrued_expense_adjustment_operating": _b42_accrued_operating_expense,
    "43_prepaid_expense_adjustment_operating": _b43_prepaid_operating_expense,
    "44_accrued_income_adjustment_operating": _b44_accrued_income_adjustment,
    "45_deferred_income_adjustment_operating": _b45_deferred_income_adjustment,
    "46_trading_stock_deficit_physical_count": _b46_trading_stock_deficit,
    "47_trading_stock_surplus_physical_count": _b47_trading_stock_surplus,
    "48_consumable_stores_on_hand_adjustment": _b48_consumables_on_hand,
    "49_complex_composite_adjustment_dual_impact": _b49_composite_error_reversal,
    "50_master_accounting_equation_multi_transaction_synthesis": _b50_master_equation_synthesis,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

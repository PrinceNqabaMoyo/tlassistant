"""Grade 10 Accounting: Financial Accounting of a Sole Trader.
Archetypes 26 to 50.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 1/01. Financial accounting of a sole trader.md
(Pages 35-115, Via Afrika Grade 10 Accounting).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.sole_trader_common import (
    build_accounting_cycle_wheel_svg,
    build_dead_clic_svg,
    build_ledger_t_account_svg,
    build_sole_trader_context,
    build_trial_balance_structure_svg,
    format_rand,
)


def archetype_26_creditors_control_account_postings_summary(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    op_bal = rng.choice([22000, 28000, 35000])
    cj_purch = rng.choice([42000, 50000, 60000])
    cpj_pmts = rng.choice([38000, 45000, 52000])
    caj_returns = rng.choice([2500, 3200, 4000])

    question_text = (
        f"At the end of the monthly trading period, {biz} posts totals to the **Creditors Control** General Ledger account:\n"
        f"• Opening credit balance: {format_rand(op_bal)}\n"
        f"• Total credit purchases from Creditors Journal (CJ): {format_rand(cj_purch)}\n"
        f"• Total payments to creditors from Cash Payments Journal (CPJ): {format_rand(cpj_pmts)}\n"
        f"• Total returns and rebates from Creditors Allowances Journal (CAJ): {format_rand(caj_returns)}\n\n"
        f"How are these monthly totals posted to the **Creditors Control** account?"
    )
    correct = (
        f"**Credit side:** Opening Balance ({format_rand(op_bal)}) and Total Purchases from CJ ({format_rand(cj_purch)}), increasing the liability.\n"
        f"**Debit side:** Bank/Payments from CPJ ({format_rand(cpj_pmts)}) and Allowances from CAJ ({format_rand(caj_returns)}), reducing the liability."
    )
    distractors = [
        "Creditors Control is debited with CJ purchases and credited with CPJ payments, reversing the obligations.",
        "All four amounts are entered on the Credit side because Creditors Control is a liability.",
        "Payments to creditors are recorded only in the Bank account and never entered into Creditors Control."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_creditors_control_account_postings_summary",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Creditors Control",
            [("Mar 31", "Bank (CPJ)", format_rand(cpj_pmts)), ("Mar 31", "Creditors Allow (CAJ)", format_rand(caj_returns))],
            [("Mar 01", "Balance b/d", format_rand(op_bal)), ("Mar 31", "Sundry Accounts (CJ)", format_rand(cj_purch))]
        ),
        "table": {
            "columns": ["Journal Source", "Description", "Effect on Creditors", "Creditors Control Side"],
            "rows": [
                ["Creditors Journal (CJ)", "Credit purchases of stock and assets", "Liability increases (+)", "CREDIT"],
                ["Cash Payments Journal (CPJ)", "Payments made to suppliers", "Liability decreases (-)", "DEBIT"],
                ["Creditors Allowances Journal (CAJ)", "Damaged stock returned / Rebates", "Liability decreases (-)", "DEBIT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies CJ purchases as Credit increasing Creditors Control", "marks": 1},
            {"criterion": "Identifies CPJ payments and CAJ allowances as Debits decreasing Creditors Control", "marks": 1}
        ],
        "hints": [
            "Creditors Control is a liability account. Liabilities increase on the Credit side (CLIC).",
            "When we pay creditors or return goods to them, our debt decreases on the Debit side.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["creditors_control_side_inversion", "caj_posting_omission"]
    }


def archetype_27_bank_account_general_ledger_favourable_vs_overdrawn(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    op_bank = rng.choice([18000, 24000, 30000])
    crj_tot = rng.choice([65000, 75000, 85000])
    cpj_tot = rng.choice([52000, 60000, 68000])
    closing_bal = op_bank + crj_tot - cpj_tot

    question_text = (
        f"At month-end, the **Bank** account in the General Ledger of {biz} reflects:\n"
        f"• Opening favourable balance (1 March): {format_rand(op_bank)} on the Debit side\n"
        f"• Total cash receipts from the CRJ: {format_rand(crj_tot)}\n"
        f"• Total cash payments from the CPJ: {format_rand(cpj_tot)}\n\n"
        f"What is the closing balance of the Bank account, and how is it classified on the Balance Sheet?"
    )
    correct = (
        f"Closing balance is {format_rand(closing_bal)} (Debit balance brought down b/d). Because cash receipts exceed payments, "
        f"it represents a **favourable Bank balance** classified as a **Current Asset**."
    )
    distractors = [
        f"Closing balance is {format_rand(closing_bal)}, classified as a Current Liability (Bank Overdraft).",
        f"Closing balance is {format_rand(crj_tot + cpj_tot)}, classified as an Owner's Equity capital reserve.",
        "The Bank account cannot have a closing balance; all bank accounts are reset to zero at month-end."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_bank_account_general_ledger_favourable_vs_overdrawn",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Bank",
            [("Mar 01", "Balance b/d", format_rand(op_bank)), ("Mar 31", "Total Receipts (CRJ)", format_rand(crj_tot))],
            [("Mar 31", "Total Payments (CPJ)", format_rand(cpj_tot))]
        ),
        "table": {
            "columns": ["Bank Item", "Posting Side", "Calculation", "Amount"],
            "rows": [
                ["Opening Balance (Debit)", "DEBIT (+)", "Starting favourable bank funds", format_rand(op_bank)],
                ["CRJ Total Receipts", "DEBIT (+)", "All money banked during month", format_rand(crj_tot)],
                ["CPJ Total Payments", "CREDIT (-)", "All EFTs and cheques drawn", format_rand(cpj_tot)],
                ["Closing Balance b/d", "DEBIT (+)", f"{format_rand(op_bank)} + {format_rand(crj_tot)} - {format_rand(cpj_tot)}", format_rand(closing_bal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates closing bank balance {format_rand(closing_bal)}", "marks": 1},
            {"criterion": "Classifies favourable debit balance as Current Asset", "marks": 1}
        ],
        "hints": [
            "Add Debit opening balance + CRJ total receipts = Total funds available.",
            "Subtract Credit CPJ total payments = Net closing balance.",
            f"Result is {format_rand(closing_bal)} (favourable Debit balance, Current Asset)."
        ],
        "misconception_tags": ["bank_overdraft_confusion", "crj_cpj_side_inversion"]
    }


def archetype_28_cash_float_and_petty_cash_ledger_accounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    float_amt = rng.choice([1000, 1500, 2000])
    petty_amt = rng.choice([800, 1200, 1500])

    question_text = (
        f"{biz} keeps two physical cash funds on its business premises:\n"
        f"• **Cash Float** of {format_rand(float_amt)} in the cash register till to provide change to paying customers.\n"
        f"• **Petty Cash** of {format_rand(petty_amt)} in a secure tin for minor sundry business payments.\n\n"
        f"How are the Cash Float and Petty Cash accounts maintained in the General Ledger under standard bookkeeping rules?"
    )
    correct = (
        "Both Cash Float and Petty Cash are **Current Asset** accounts that retain their fixed debit balances in the General Ledger; "
        "they are not used for daily entries, which are handled in the CRJ, CPJ, and PCJ."
    )
    distractors = [
        "Both accounts are nominal expense accounts that must be closed off to the Profit and Loss account every month.",
        "Cash Float is an asset, but Petty Cash is an owner drawings account because employees use it.",
        "Both accounts must be increased by 50% every Friday and debited to Bank Overdraft."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_cash_float_and_petty_cash_ledger_accounts",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Assets"),
        "table": {
            "columns": ["Physical Cash Account", "Purpose", "Ledger Classification", "Normal Balance"],
            "rows": [
                ["Cash Float", "Change in till for cash customers", "Current Asset (B9)", "DEBIT"],
                ["Petty Cash", "Minor out-of-pocket sundry expenses", "Current Asset (B10)", "DEBIT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies Cash Float and Petty Cash as Current Assets", "marks": 1},
            {"criterion": "Explains fixed debit balance nature without daily ledger clutter", "marks": 1}
        ],
        "hints": [
            "Are Cash Float and Petty Cash money belonging to the business? Yes, Current Assets.",
            "Do they maintain their fixed float amount while reimbursements flow through CPJ/PCJ? Yes.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["petty_cash_as_expense_myth", "cash_float_drawings_confusion"]
    }


def archetype_29_operating_income_accounts_sales_fee_income_rent_income(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    sales_val = rng.choice([60000, 80000, 100000])
    rent_val = rng.choice([5000, 7500, 9000])

    question_text = (
        f"{biz} earns revenue during the month:\n"
        f"• Total merchandise sales (cash and credit): {format_rand(sales_val)}\n"
        f"• Rent income received from sub-letting a storeroom: {format_rand(rent_val)}\n\n"
        f"How are these operating income accounts categorized, and on which side of their General Ledger accounts are they posted?"
    )
    correct = (
        "Operating incomes are **Nominal Accounts** that are posted on the **Credit side (+)**; "
        "they increase net profit and ultimately increase Owner's Equity."
    )
    distractors = [
        "Operating incomes are Balance Sheet assets that are posted on the Debit side (+).",
        "Operating incomes are liabilities because the business owes goods or services to customers.",
        "Operating incomes are debited to Drawings and deducted from Owner's Capital."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_operating_income_accounts_sales_fee_income_rent_income",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Income"),
        "table": {
            "columns": ["Income Account", "Ledger Section", "Normal Posting Side", "Effect on Owner's Equity"],
            "rows": [
                ["Sales", "Nominal Accounts (N1)", "CREDIT (+)", "Increases Equity"],
                ["Rent Income", "Nominal Accounts (N2)", "CREDIT (+)", "Increases Equity"],
                ["Commission Income", "Nominal Accounts (N3)", "CREDIT (+)", "Increases Equity"]
            ]
        },
        "marking_schema": [
            {"criterion": "Categorizes operating incomes as Nominal Accounts", "marks": 1},
            {"criterion": "Identifies Credit posting side increasing Owner's Equity (CLIC)", "marks": 1}
        ],
        "hints": [
            "Remember CLIC: Credit increases Liabilities, Income, and Capital.",
            "All income accounts have credit balances in the Nominal Accounts section.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["income_debit_error", "income_asset_confusion"]
    }


def archetype_30_operating_expense_accounts_salaries_stationery_rent_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    salaries = rng.choice([25000, 32000, 40000])
    rent_exp = rng.choice([8000, 10000, 12000])

    question_text = (
        f"{biz} incurs monthly business operating expenses, paying {format_rand(salaries)} in staff salaries "
        f"and {format_rand(rent_exp)} in commercial premises rent via electronic bank transfers.\n\n"
        f"How are operating expenses categorized, and on which side of their General Ledger accounts are they posted?"
    )
    correct = (
        "Operating expenses are **Nominal Accounts** that are posted on the **Debit side (+)**; "
        "they reduce net profit and ultimately decrease Owner's Equity."
    )
    distractors = [
        "Operating expenses are Balance Sheet liabilities that are posted on the Credit side (+).",
        "Operating expenses are Non-Current Assets because they help generate turnover over time.",
        "Operating expenses are entered only on the bank statement and excluded from the General Ledger."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_operating_expense_accounts_salaries_stationery_rent_expense",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Expenses"),
        "table": {
            "columns": ["Expense Account", "Ledger Section", "Normal Posting Side", "Effect on Owner's Equity"],
            "rows": [
                ["Salaries", "Nominal Accounts Section", "DEBIT (+)", "Decreases Equity"],
                ["Rent Expense", "Nominal Accounts Section", "DEBIT (+)", "Decreases Equity"],
                ["Water & Electricity", "Nominal Accounts Section", "DEBIT (+)", "Decreases Equity"]
            ]
        },
        "marking_schema": [
            {"criterion": "Categorizes operating expenses as Nominal Accounts", "marks": 1},
            {"criterion": "Identifies Debit posting side decreasing Owner's Equity (DEAD)", "marks": 1}
        ],
        "hints": [
            "Remember DEAD: Debit increases Expenses, Assets, and Drawings.",
            "All expense accounts have debit balances in the Nominal Accounts section.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["expense_credit_error", "expense_liability_confusion"]
    }


def archetype_31_cost_of_sales_nominal_account_closing_and_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    sales_total = rng.choice([150000, 200000, 240000])
    cos_total = int(sales_total / 1.5)
    gross_profit = sales_total - cos_total

    question_text = (
        f"In the Nominal Accounts section of {biz}, Sales totals {format_rand(sales_total)} (credit balance) "
        f"and Cost of Sales totals {format_rand(cos_total)} (debit balance) at the end of the trading period.\n\n"
        f"What is the primary accounting role of the **Cost of Sales** account, and what gross figure does it determine?"
    )
    correct = (
        f"Cost of Sales represents the original purchase cost of merchandise sold; when matched against Sales "
        f"({format_rand(sales_total)} - {format_rand(cos_total)}), it determines the **Gross Profit** of {format_rand(gross_profit)}."
    )
    distractors = [
        f"Cost of Sales represents the cash left in the till and determines the Net Profit of {format_rand(sales_total + cos_total)}.",
        "Cost of Sales is an asset account that replaces Trading Stock on the Balance Sheet.",
        "Cost of Sales is used exclusively to record trade discounts given to creditors."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_cost_of_sales_nominal_account_closing_and_purpose",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Expenses"),
        "table": {
            "columns": ["Income Statement Component", "Account", "Calculation / Balance", "Result"],
            "rows": [
                ["Merchandise Turnover", "Sales (N1)", "Credit Balance", format_rand(sales_total)],
                ["Cost of Inventory Sold", "Cost of Sales (N2)", "Debit Balance", format_rand(cos_total)],
                ["Trading Gross Surplus", "Trading Account", f"Sales - Cost of Sales", format_rand(gross_profit)]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines Cost of Sales as original cost of inventory sold", "marks": 1},
            {"criterion": f"Calculates Gross Profit {format_rand(gross_profit)} from Sales minus Cost of Sales", "marks": 1}
        ],
        "hints": [
            "Gross Profit = Sales - Cost of Sales.",
            f"Subtract {format_rand(cos_total)} from {format_rand(sales_total)} to get Gross Profit.",
            f"The resulting Gross Profit is {format_rand(gross_profit)}."
        ],
        "misconception_tags": ["cos_asset_confusion", "gross_profit_net_profit_confusion"]
    }


def archetype_32_balancing_ledger_asset_accounts_at_month_end(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    dr_items = [rng.choice([15000, 20000]), rng.choice([25000, 30000])]
    cr_items = [rng.choice([12000, 18000])]
    dr_sum = sum(dr_items)
    cr_sum = sum(cr_items)
    bal_cd = dr_sum - cr_sum

    question_text = (
        f"At month-end, the bookkeeper of {biz} balances the **Trading Stock** General Ledger account. "
        f"The Debit side totals {format_rand(dr_sum)} and the Credit side totals {format_rand(cr_sum)}.\n\n"
        f"How is the account correctly balanced and brought down for the start of the next month?"
    )
    correct = (
        f"Enter **Balance c/d** of {format_rand(bal_cd)} on the lighter **Credit side** to equalize the column totals at {format_rand(dr_sum)}; "
        f"then bring down **Balance b/d** of {format_rand(bal_cd)} on the **Debit side** below the double total lines on day 1 of the new month."
    )
    distractors = [
        f"Enter Balance c/d of {format_rand(bal_cd)} on the Debit side and bring down Balance b/d on the Credit side.",
        f"Erase the Credit side entries so both sides equal {format_rand(dr_sum)} without writing any balances.",
        "Add both sides together to make a new balance of {format_rand(dr_sum + cr_sum)} on the Credit side."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_balancing_ledger_asset_accounts_at_month_end",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Trading Stock",
            [("Mar 01", "Debits total", format_rand(dr_sum))],
            [("Mar 31", "Credits total", format_rand(cr_sum)), ("Mar 31", "Balance c/d", format_rand(bal_cd))]
        ),
        "table": {
            "columns": ["Balancing Step", "General Ledger Side", "Account Details", "Amount"],
            "rows": [
                ["Step 1: Calculate Difference", "Lighter (Credit) side", "Balance c/d (carried down)", format_rand(bal_cd)],
                ["Step 2: Rule Single & Double Lines", "Both sides equalized", "Total lines", format_rand(dr_sum)],
                ["Step 3: Reopen Account", "Heavier (Debit) side", "Balance b/d (brought down)", format_rand(bal_cd)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies Balance c/d of {format_rand(bal_cd)} on lighter credit side", "marks": 1},
            {"criterion": f"Identifies Balance b/d of {format_rand(bal_cd)} on debit side for new month", "marks": 1}
        ],
        "hints": [
            "Balance carried down (c/d) always goes on the lighter side to make both sides balance.",
            "Balance brought down (b/d) always reopens the account on the heavier side (Debit for assets).",
            f"The balancing amount is {format_rand(bal_cd)}."
        ],
        "misconception_tags": ["cd_bd_inversion_error", "balancing_side_confusion"]
    }


def archetype_33_balancing_ledger_liability_and_capital_accounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    cr_sum = rng.choice([120000, 150000, 200000])
    dr_sum = rng.choice([25000, 35000, 45000])
    bal_cd = cr_sum - dr_sum

    question_text = (
        f"At month-end, the bookkeeper balances the **Capital** (or Loan) account of {biz}. "
        f"The Credit side totals {format_rand(cr_sum)} and the Debit side totals {format_rand(dr_sum)}.\n\n"
        f"How is this liability/capital account balanced and brought down for the following period?"
    )
    correct = (
        f"Enter **Balance c/d** of {format_rand(bal_cd)} on the lighter **Debit side** to equalize total lines at {format_rand(cr_sum)}; "
        f"then bring down **Balance b/d** of {format_rand(bal_cd)} on the **Credit side** below the double total lines on the first day of next month."
    )
    distractors = [
        f"Enter Balance c/d of {format_rand(bal_cd)} on the Credit side and bring down Balance b/d on the Debit side.",
        f"Cancel the Debit side entries by transferring them to Rent Expense.",
        "Capital accounts cannot be balanced under South African law."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_balancing_ledger_liability_and_capital_accounts",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_ledger_t_account_svg(
            seed, "Capital",
            [("Mar 31", "Debits total", format_rand(dr_sum)), ("Mar 31", "Balance c/d", format_rand(bal_cd))],
            [("Mar 01", "Credits total", format_rand(cr_sum))]
        ),
        "table": {
            "columns": ["Balancing Step", "General Ledger Side", "Account Details", "Amount"],
            "rows": [
                ["Step 1: Calculate Difference", "Lighter (Debit) side", "Balance c/d (carried down)", format_rand(bal_cd)],
                ["Step 2: Rule Single & Double Lines", "Both sides equalized", "Total lines", format_rand(cr_sum)],
                ["Step 3: Reopen Account", "Heavier (Credit) side", "Balance b/d (brought down)", format_rand(bal_cd)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies Balance c/d of {format_rand(bal_cd)} on lighter debit side", "marks": 1},
            {"criterion": f"Identifies Balance b/d of {format_rand(bal_cd)} on credit side for new month", "marks": 1}
        ],
        "hints": [
            "For Capital and Liabilities, the Credit side is heavier.",
            "Balance c/d goes on the lighter Debit side, and Balance b/d reopens on the Credit side.",
            f"The balancing amount is {format_rand(bal_cd)}."
        ],
        "misconception_tags": ["capital_balancing_inversion", "equity_cd_bd_error"]
    }


def archetype_34_ruling_off_nominal_accounts_cumulative_totals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"At the end of an interim month (e.g. 31 March), the bookkeeper of {biz} reviews nominal accounts "
        f"such as Stationery, Salaries, and Rent Income.\n\n"
        f"How are **Nominal Accounts** treated at the end of an interim month compared to Balance Sheet accounts?"
    )
    correct = (
        "Nominal accounts are **not balanced with c/d and b/d** at interim month-ends; instead, monthly totals are "
        "simply added cumulatively so that expenses and incomes accumulate across the 12 months until final year-end closing transfers."
    )
    distractors = [
        "Nominal accounts must be balanced with Balance c/d and Balance b/d at the close of every single trading week.",
        "Nominal accounts are erased completely at the end of every interim month and restarted from zero the next morning.",
        "Nominal accounts are reclassified and converted into current liabilities at the end of each interim month."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_ruling_off_nominal_accounts_cumulative_totals",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 4),
        "table": {
            "columns": ["Account Category", "Examples", "Interim Month-End Treatment", "Year-End Treatment"],
            "rows": [
                ["Balance Sheet Accounts", "Vehicles, Stock, Bank, Capital", "Balanced with c/d and b/d", "Carried forward to next year"],
                ["Nominal Accounts", "Sales, Salaries, Rent, Stationery", "Cumulative totals totaled (no c/d)", "Closed off to Trading / P&L Account"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains nominal accounts are not balanced with c/d and b/d at interim month-ends", "marks": 1},
            {"criterion": "States nominal accounts accumulate cumulatively until year-end closing transfers", "marks": 1}
        ],
        "hints": [
            "Do we carry down (c/d) salaries at the end of March? No, we accumulate salaries for the whole year.",
            "Only Balance Sheet accounts (Assets, Liabilities, Capital) carry forward balances with c/d and b/d.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["nominal_account_interim_cd_error", "monthly_reset_myth"]
    }


def archetype_35_debtors_ledger_individual_account_posting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor = ctx["debtor"]
    op_owed = rng.choice([3200, 4500, 5000])
    inv_amt = rng.choice([2400, 3100, 3800])
    pmt_amt = rng.choice([2000, 2500, 3000])
    new_bal = op_owed + inv_amt - pmt_amt

    question_text = (
        f"{debtor}'s account in the **Debtors Ledger** of {biz} shows:\n"
        f"• 1 March: Balance brought forward: {format_rand(op_owed)}\n"
        f"• 12 March: Invoice 301 for merchandise sold on credit: {format_rand(inv_amt)}\n"
        f"• 24 March: Receipt 155 for payment on account: {format_rand(pmt_amt)}\n\n"
        f"What is the final debit balance of {debtor} in the Debtors Ledger on 31 March?"
    )
    correct = (
        f"{format_rand(new_bal)}. The account begins with a debit of {format_rand(op_owed)}, is debited with Invoice 301 "
        f"(+{format_rand(inv_amt)}), and is credited with Receipt 155 (-{format_rand(pmt_amt)}), leaving {format_rand(new_bal)} owed."
    )
    distractors = [
        f"{format_rand(op_owed + inv_amt + pmt_amt)}. All entries increase the customer's balance regardless of payment.",
        f"{format_rand(inv_amt - pmt_amt)}. The opening balance is cancelled when an invoice is issued.",
        "R0. Debtors ledger personal accounts are legally cleared at the end of each calendar week."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_debtors_ledger_individual_account_posting",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 4),
        "table": {
            "columns": ["Date", "Details", "Folio", "Debit (+)", "Credit (-)", "Balance"],
            "rows": [
                ["Mar 01", "Account Balance", "b/f", "", "", format_rand(op_owed)],
                ["Mar 12", "Invoice 301", "DJ", format_rand(inv_amt), "", format_rand(op_owed + inv_amt)],
                ["Mar 24", "Receipt 155", "CRJ", "", format_rand(pmt_amt), format_rand(new_bal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates new debtor balance {format_rand(new_bal)}", "marks": 1},
            {"criterion": "Identifies invoice as debit (+) and receipt as credit (-)", "marks": 1}
        ],
        "hints": [
            "Debtor accounts have debit balances (they owe the business money).",
            "Invoices increase what they owe (Debit); Receipts decrease what they owe (Credit).",
            f"Calculate: {format_rand(op_owed)} + {format_rand(inv_amt)} - {format_rand(pmt_amt)} = {format_rand(new_bal)}."
        ],
        "misconception_tags": ["debtor_receipt_debit_error", "debtor_balance_inversion"]
    }


def archetype_36_debtors_list_extraction_and_aging(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    bals = [rng.choice([4200, 5100]), rng.choice([2800, 3400]), rng.choice([6500, 7200])]
    debtors = ["T. Khumalo", "S. Naidoo", "P. Van der Merwe"]
    total_list = sum(bals)

    question_text = (
        f"At the end of March, the bookkeeper of {biz} extracts the **Debtors List** from individual customer accounts:\n"
        f"• {debtors[0]}: {format_rand(bals[0])}\n"
        f"• {debtors[1]}: {format_rand(bals[1])}\n"
        f"• {debtors[2]}: {format_rand(bals[2])}\n\n"
        f"What is the total of the Debtors List, and with which General Ledger balance must this total agree?"
    )
    correct = (
        f"The Debtors List total is {format_rand(total_list)}; it must agree exactly with the closing debit balance "
        f"of the **Debtors Control** account in the General Ledger."
    )
    distractors = [
        f"The Debtors List total is {format_rand(total_list)}, and it must agree with the Creditors Control account.",
        f"The Debtors List total is {format_rand(total_list)}, and it must equal total cash sales in the CRJ.",
        "The Debtors List has no relation to the General Ledger and is only used for marketing."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_debtors_list_extraction_and_aging",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 4),
        "table": {
            "columns": ["Debtor Name", "Folio", "Account Debit Balance"],
            "rows": [
                [debtors[0], "DL1", format_rand(bals[0])],
                [debtors[1], "DL2", format_rand(bals[1])],
                [debtors[2], "DL3", format_rand(bals[2])],
                ["Total Debtors List", "Reconciliation Total", format_rand(total_list)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total Debtors List: {format_rand(total_list)}", "marks": 1},
            {"criterion": "Explains reconciliation agreement with Debtors Control account balance", "marks": 1}
        ],
        "hints": [
            "Sum the individual customer debit balances.",
            "The sum of all individual customer balances in the subsidiary ledger must equal the control account in the General Ledger.",
            f"Total = {format_rand(total_list)}, agreeing with Debtors Control."
        ],
        "misconception_tags": ["debtors_list_creditors_confusion", "control_account_mismatch_myth"]
    }


def archetype_37_creditors_ledger_individual_account_posting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    creditor = ctx["creditor"]
    op_owed = rng.choice([8000, 11000, 14000])
    inv_amt = rng.choice([6000, 7500, 9000])
    pmt_amt = rng.choice([7000, 8500, 10000])
    new_bal = op_owed + inv_amt - pmt_amt

    question_text = (
        f"{creditor}'s account in the **Creditors Ledger** of {biz} shows:\n"
        f"• 1 March: Balance brought forward: {format_rand(op_owed)} (credit balance)\n"
        f"• 8 March: Invoice 912 for stock bought on credit: {format_rand(inv_amt)}\n"
        f"• 22 March: Payment via EFT 140 on account: {format_rand(pmt_amt)}\n\n"
        f"What is the final credit balance of {creditor} in the Creditors Ledger on 31 March?"
    )
    correct = (
        f"{format_rand(new_bal)}. The supplier account begins with a credit balance of {format_rand(op_owed)}, "
        f"is credited with Invoice 912 (+{format_rand(inv_amt)}), and is debited with payment EFT 140 (-{format_rand(pmt_amt)}), leaving {format_rand(new_bal)} payable."
    )
    distractors = [
        f"{format_rand(op_owed + inv_amt + pmt_amt)}. Payments increase what is owed to suppliers.",
        f"{format_rand(inv_amt - pmt_amt)}. The opening credit balance is omitted once payments are made.",
        "R0. Creditors personal accounts must legally be settled to zero on the 25th of every month."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_creditors_ledger_individual_account_posting",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 4),
        "table": {
            "columns": ["Date", "Details", "Folio", "Debit (-)", "Credit (+)", "Balance"],
            "rows": [
                ["Mar 01", "Account Balance", "b/f", "", "", format_rand(op_owed)],
                ["Mar 08", "Invoice 912", "CJ", "", format_rand(inv_amt), format_rand(op_owed + inv_amt)],
                ["Mar 22", "EFT 140", "CPJ", format_rand(pmt_amt), "", format_rand(new_bal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates new creditor balance {format_rand(new_bal)}", "marks": 1},
            {"criterion": "Identifies purchase as credit (+) and payment as debit (-)", "marks": 1}
        ],
        "hints": [
            "Creditor personal accounts have credit balances (liabilities we owe).",
            "Invoices increase what we owe (Credit); Payments reduce what we owe (Debit).",
            f"Calculate: {format_rand(op_owed)} + {format_rand(inv_amt)} - {format_rand(pmt_amt)} = {format_rand(new_bal)}."
        ],
        "misconception_tags": ["creditor_payment_credit_error", "creditor_balance_inversion"]
    }


def archetype_38_creditors_list_extraction_at_month_end(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    bals = [rng.choice([9500, 11200]), rng.choice([6400, 7800]), rng.choice([14000, 16500])]
    creditors = ["Atlas Wholesalers", "Metro Stationers", "Crown Suppliers"]
    total_list = sum(bals)

    question_text = (
        f"At month-end, the bookkeeper of {biz} extracts the **Creditors List** from individual supplier accounts:\n"
        f"• {creditors[0]}: {format_rand(bals[0])}\n"
        f"• {creditors[1]}: {format_rand(bals[1])}\n"
        f"• {creditors[2]}: {format_rand(bals[2])}\n\n"
        f"What is the total of the Creditors List, and with which General Ledger balance must this total agree?"
    )
    correct = (
        f"The Creditors List total is {format_rand(total_list)}; it must agree exactly with the closing credit balance "
        f"of the **Creditors Control** account in the General Ledger."
    )
    distractors = [
        f"The Creditors List total is {format_rand(total_list)}, and it must agree with the Debtors Control account.",
        f"The Creditors List total is {format_rand(total_list)}, and it must equal the total bank overdraft.",
        "The Creditors List is strictly confidential and is not compared with the General Ledger."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_creditors_list_extraction_at_month_end",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 4),
        "table": {
            "columns": ["Creditor Name", "Folio", "Account Credit Balance"],
            "rows": [
                [creditors[0], "CL1", format_rand(bals[0])],
                [creditors[1], "CL2", format_rand(bals[1])],
                [creditors[2], "CL3", format_rand(bals[2])],
                ["Total Creditors List", "Reconciliation Total", format_rand(total_list)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total Creditors List: {format_rand(total_list)}", "marks": 1},
            {"criterion": "Explains reconciliation agreement with Creditors Control account balance", "marks": 1}
        ],
        "hints": [
            "Sum the individual supplier credit balances.",
            "The sum of all individual supplier accounts in the subsidiary ledger must equal Creditors Control.",
            f"Total = {format_rand(total_list)}, agreeing with Creditors Control."
        ],
        "misconception_tags": ["creditors_list_debtors_confusion", "control_account_neglect"]
    }


def archetype_39_reconciliation_debtors_list_to_debtors_control_account(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    control_bal = rng.choice([38500, 42000, 48000])
    omitted_inv = rng.choice([1200, 1500, 1800])
    list_bal = control_bal - omitted_inv

    question_text = (
        f"At month-end, the Debtors Control account of {biz} reflects a balance of {format_rand(control_bal)}, "
        f"but the Debtors List totals only {format_rand(list_bal)}. Investigation reveals that an invoice of "
        f"{format_rand(omitted_inv)} entered in the Debtors Journal was inadvertently omitted from the customer's personal account.\n\n"
        f"How is this discrepancy corrected to reconcile the two records?"
    )
    correct = (
        f"Debit the customer's individual account in the Debtors Ledger with {format_rand(omitted_inv)}; this increases "
        f"the Debtors List from {format_rand(list_bal)} to {format_rand(control_bal)}, bringing it into exact agreement with Debtors Control."
    )
    distractors = [
        f"Credit the Debtors Control account with {format_rand(omitted_inv)} to reduce it to {format_rand(list_bal)}.",
        "Rewrite the entire Debtors Journal from scratch and delete all previous entries.",
        "Deduct the difference from the owner's personal Capital account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_reconciliation_debtors_list_to_debtors_control_account",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 5),
        "table": {
            "columns": ["Reconciliation Record", "Preliminary Total", "Adjustment Required", "Reconciled Total"],
            "rows": [
                ["Debtors Control Account (GL)", format_rand(control_bal), "No adjustment (already correctly posted)", format_rand(control_bal)],
                ["Debtors List (Subsidiary Ledger)", format_rand(list_bal), f"Add omitted invoice: +{format_rand(omitted_inv)}", format_rand(control_bal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies omission in subsidiary ledger debtor account of {format_rand(omitted_inv)}", "marks": 1},
            {"criterion": f"Reconciles Debtors List total to match Debtors Control: {format_rand(control_bal)}", "marks": 1}
        ],
        "hints": [
            "Was the invoice already in the Debtors Journal? Yes, so Debtors Control is already correct.",
            "Where was it omitted? From the customer's individual personal ledger account.",
            f"Add {format_rand(omitted_inv)} to the customer's account so the Debtors List reaches {format_rand(control_bal)}."
        ],
        "misconception_tags": ["control_account_overadjustment_error", "reconciliation_direction_confusion"]
    }


def archetype_40_reconciliation_creditors_list_to_creditors_control_account(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    control_bal = rng.choice([52000, 58000, 64000])
    omitted_caj = rng.choice([2200, 2600, 3100])
    list_bal = control_bal + omitted_caj

    question_text = (
        f"At month-end, the Creditors Control account of {biz} reflects {format_rand(control_bal)}, while the Creditors List "
        f"totals {format_rand(list_bal)}. A Debit Note of {format_rand(omitted_caj)} entered in the Creditors Allowances Journal (CAJ) "
        f"was not posted to the supplier's personal account in the Creditors Ledger.\n\n"
        f"How is this discrepancy corrected to reconcile the two records?"
    )
    correct = (
        f"Debit the supplier's personal account in the Creditors Ledger with {format_rand(omitted_caj)}; this reduces "
        f"the Creditors List from {format_rand(list_bal)} to {format_rand(control_bal)}, bringing it into exact agreement with Creditors Control."
    )
    distractors = [
        f"Credit the Creditors Control account with {format_rand(omitted_caj)} to increase the General Ledger balance.",
        "Add the debit note amount to the Bank account in the Cash Payments Journal.",
        "Disregard the difference because minor supplier errors cancel out over time."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_reconciliation_creditors_list_to_creditors_control_account",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 5),
        "table": {
            "columns": ["Reconciliation Record", "Preliminary Total", "Adjustment Required", "Reconciled Total"],
            "rows": [
                ["Creditors Control Account (GL)", format_rand(control_bal), "No adjustment (already correctly posted)", format_rand(control_bal)],
                ["Creditors List (Subsidiary Ledger)", format_rand(list_bal), f"Debit omitted return: -{format_rand(omitted_caj)}", format_rand(control_bal)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies debit note omission in subsidiary ledger of {format_rand(omitted_caj)}", "marks": 1},
            {"criterion": f"Reconciles Creditors List total to match Creditors Control: {format_rand(control_bal)}", "marks": 1}
        ],
        "hints": [
            "Does returning goods reduce what we owe a supplier? Yes (Debit personal account).",
            "The CAJ was already posted to the General Ledger, so Creditors Control is correct.",
            f"Subtract {format_rand(omitted_caj)} from the supplier's account to bring the list to {format_rand(control_bal)}."
        ],
        "misconception_tags": ["creditors_reconciliation_inversion", "control_account_misadjustment"]
    }


def archetype_41_correcting_transposition_errors_in_subsidiary_ledger(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    debtor = ctx["debtor"]
    # Transposition pairs: 450 -> 540 (diff 90), 720 -> 270 (diff 450), 810 -> 180 (diff 630)
    correct_amt, wrong_amt = rng.choice([(450, 540), (270, 720), (360, 630)])
    diff = abs(wrong_amt - correct_amt)

    question_text = (
        f"An invoice of {format_rand(correct_amt)} for goods sold on credit was correctly entered in the Debtors Journal, "
        f"but was mistakenly posted to {debtor}'s personal account in the Debtors Ledger as {format_rand(wrong_amt)} (a transposition error).\n\n"
        f"What is the mathematical difference caused by this error, and how should it be corrected in the Debtors Ledger?"
    )
    correct = (
        f"The error overstates the debtor's account by {format_rand(diff)} (divisible by 9). It must be corrected by "
        f"crediting {debtor}'s individual account in the Debtors Ledger with {format_rand(diff)}."
    )
    distractors = [
        f"The error overstates the account by {format_rand(correct_amt + wrong_amt)}, corrected by debiting Bank.",
        f"The difference is {format_rand(diff)}, and it must be corrected by altering the Debtors Journal total.",
        "Transposition errors cannot be corrected; the customer must be refunded in cash."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_correcting_transposition_errors_in_subsidiary_ledger",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 5),
        "table": {
            "columns": ["Item", "Recorded Amount", "True Amount", "Error Discrepancy", "Divisible by 9?"],
            "rows": [
                ["Invoice Posting", format_rand(wrong_amt), format_rand(correct_amt), format_rand(diff), "Yes (Classic Transposition Rule)"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates transposition discrepancy of {format_rand(diff)}", "marks": 1},
            {"criterion": f"States correction: credit debtor's personal account with {format_rand(diff)}", "marks": 1}
        ],
        "hints": [
            "Transposition errors occur when digits are swapped (e.g. 540 instead of 450).",
            "The difference between transposed numbers is always a multiple of 9.",
            f"Subtract {format_rand(correct_amt)} from {format_rand(wrong_amt)} = {format_rand(diff)}; credit the debtor to fix it."
        ],
        "misconception_tags": ["transposition_rule_myth", "subsidiary_ledger_reversal_error"]
    }


def archetype_42_internal_control_over_credit_sales_and_collections(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} experiences an increase in slow-paying debtors and bad debt write-offs. The owner reviews the internal "
        f"control procedures governing credit sales and monthly collections.\n\n"
        f"Which internal control measures are most effective in safeguarding cash flow and preventing irrecoverable debts?"
    )
    correct = (
        "Perform credit checks and set credit limits before opening accounts, dispatch monthly statements promptly, "
        "enforce 30-day payment terms, follow up overdue accounts, and offer settlement discounts for early payment."
    )
    distractors = [
        "Allow customers unlimited credit without documentation and stop sending monthly statements to save paper.",
        "Refuse to sell on credit to any customer and conduct all retail business exclusively in foreign currency.",
        "Allow debtors to pay whenever they wish and write off all balances older than 5 days as bad debts."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_internal_control_over_credit_sales_and_collections",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_accounting_cycle_wheel_svg(seed, 5),
        "table": {
            "columns": ["Control Area", "Recommended Internal Control Measure", "Objective"],
            "rows": [
                ["Credit Approval", "Credit vetting & strict credit limits", "Prevents overextending credit to uncreditworthy clients"],
                ["Billing & Statements", "Prompt dispatch of monthly statements", "Informs customers of outstanding balances & due dates"],
                ["Collection Protocol", "30-day terms, telephone reminders, legal handover", "Maintains healthy liquidity & minimizes bad debt write-offs"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies credit vetting, credit limits, and prompt monthly statement dispatch", "marks": 1},
            {"criterion": "Emphasizes collection protocol and settlement discounts for liquidity protection", "marks": 1}
        ],
        "hints": [
            "How do you stop customers from running up debts they cannot pay? Set credit limits.",
            "How do you remind them to pay on time? Send regular monthly statements.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["credit_control_neglect_myth", "immediate_writeoff_fallacy"]
    }


def archetype_43_pre_adjustment_trial_balance_structure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The accountant of {biz} prepares the Pre-adjustment Trial Balance at the end of the financial period.\n\n"
        f"What are the two official sections of a standard South African Trial Balance, and what must be true "
        f"regarding the two money columns at the foot of the statement?"
    )
    correct = (
        "The two sections are the **Balance Sheet Accounts Section** and the **Nominal Accounts Section**; "
        "the **Total Debit balances** must equal the **Total Credit balances** at the foot of the Trial Balance."
    )
    distractors = [
        "The two sections are Current Assets and Current Liabilities; Debit totals must be double Credit totals.",
        "The two sections are Cash Accounts and Credit Accounts; Debit totals must always equal R0.",
        "The Trial Balance has only one column showing bank balances; no equality check is required."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_pre_adjustment_trial_balance_structure",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_trial_balance_structure_svg(seed, "Balance Sheet"),
        "table": {
            "columns": ["Trial Balance Section", "Account Categories Included", "Debit Balance Types", "Credit Balance Types"],
            "rows": [
                ["Balance Sheet Section", "Capital, Drawings, Assets, Liabilities", "Assets (Land, Vehicles, Stock), Drawings", "Capital, Loans, Creditors Control"],
                ["Nominal Accounts Section", "Operating Incomes and Expenses", "Expenses (Cost of Sales, Salaries, Rent)", "Incomes (Sales, Fee Income, Rent Income)"],
                ["Totals at Foot", "Full General Ledger Extraction", "Total Debits = R X", "Total Credits = R X"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Balance Sheet Accounts and Nominal Accounts sections", "marks": 1},
            {"criterion": "States Debit totals must equal Credit totals at the foot of the statement", "marks": 1}
        ],
        "hints": [
            "What are the two main sections in every South African Trial Balance?",
            "Balance Sheet Accounts section and Nominal Accounts section.",
            "Must Total Debits equal Total Credits? Yes, exactly."
        ],
        "misconception_tags": ["trial_balance_sections_confusion", "trial_balance_inequality_myth"]
    }


def archetype_44_trial_balance_debit_credit_balance_assignment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"A trainee bookkeeper is placing account balances from the General Ledger into the Trial Balance of {biz}:\n"
        f"1. Drawings\n"
        f"2. Mortgage Loan\n"
        f"3. Vehicles\n"
        f"4. Sales\n"
        f"5. Rent Expense\n"
        f"6. Creditors Control\n\n"
        f"Which classification correctly assigns each account to the **Debit** or **Credit** column of the Trial Balance?"
    )
    correct = (
        "**Debit column:** Drawings, Vehicles, Rent Expense (DEAD);\n"
        "**Credit column:** Mortgage Loan, Sales, Creditors Control (CLIC)."
    )
    distractors = [
        "Debit column: Mortgage Loan, Sales, Creditors Control; Credit column: Drawings, Vehicles, Rent Expense.",
        "Debit column: All accounts with words ending in 's'; Credit column: All other accounts.",
        "Debit column: Vehicles and Sales; Credit column: Drawings, Mortgage Loan, Rent Expense, Creditors Control."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_trial_balance_debit_credit_balance_assignment",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_trial_balance_structure_svg(seed, "Nominal"),
        "table": {
            "columns": ["Account Name", "General Ledger Type", "Normal Balance Rule", "Trial Balance Column"],
            "rows": [
                ["Drawings", "Owner's Equity Reduction", "DEAD Rule", "DEBIT"],
                ["Mortgage Loan", "Non-Current Liability", "CLIC Rule", "CREDIT"],
                ["Vehicles", "Non-Current Asset", "DEAD Rule", "DEBIT"],
                ["Sales", "Operating Income", "CLIC Rule", "CREDIT"],
                ["Rent Expense", "Operating Expense", "DEAD Rule", "DEBIT"],
                ["Creditors Control", "Current Liability", "CLIC Rule", "CREDIT"]
            ]
        },
        "marking_schema": [
            {"criterion": "Correctly assigns Drawings, Vehicles, Rent Expense to Debit column", "marks": 1},
            {"criterion": "Correctly assigns Mortgage Loan, Sales, Creditors Control to Credit column", "marks": 1}
        ],
        "hints": [
            "Use DEAD: Drawings, Expenses (Rent), Assets (Vehicles) are DEBIT balances.",
            "Use CLIC: Capital, Liabilities (Loan, Creditors), Income (Sales) are CREDIT balances.",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["drawings_credit_error", "sales_debit_error"]
    }


def archetype_45_missing_figure_calculation_in_trial_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    tot = rng.choice([280000, 320000, 360000])
    known_credits = rng.choice([180000, 200000, 220000])
    capital_missing = tot - known_credits

    question_text = (
        f"In the Trial Balance of {biz}, the Debit column correctly totals {format_rand(tot)}. "
        f"In the Credit column, all known liabilities and incomes (Mortgage Loan, Creditors Control, Sales) "
        f"sum to {format_rand(known_credits)}, while the **Capital** balance was omitted by the typist.\n\n"
        f"Applying double-entry Trial Balance equilibrium rules, what is the value of **Capital**?"
    )
    correct = (
        f"{format_rand(capital_missing)}. Since Total Debits must equal Total Credits ({format_rand(tot)}), "
        f"Capital = Total Credits - Known Credits = {format_rand(tot)} - {format_rand(known_credits)} = {format_rand(capital_missing)}."
    )
    distractors = [
        f"{format_rand(tot + known_credits)}. Capital is calculated by adding all debits and credits together.",
        f"{format_rand(known_credits)}. Capital must always equal the sum of all other credit accounts.",
        "R0. Capital cannot be calculated from a Trial Balance without an independent bank audit."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_missing_figure_calculation_in_trial_balance",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_trial_balance_structure_svg(seed, "Balance Sheet"),
        "table": {
            "columns": ["Trial Balance Component", "Debit Column", "Credit Column"],
            "rows": [
                ["Total Debit Balances (Assets, Expenses, Drawings)", format_rand(tot), ""],
                ["Known Credit Balances (Loan, Creditors, Sales)", "", format_rand(known_credits)],
                ["Missing Account: Capital", "", f"? = {format_rand(capital_missing)}"],
                ["Total Footings Equilibrium", format_rand(tot), format_rand(tot)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies Trial Balance equilibrium: Total Debits = Total Credits", "marks": 1},
            {"criterion": f"Calculates missing Capital: {format_rand(tot)} - {format_rand(known_credits)} = {format_rand(capital_missing)}", "marks": 1}
        ],
        "hints": [
            "Must Total Debits equal Total Credits? Yes.",
            f"If Debits = {format_rand(tot)}, Credits must also equal {format_rand(tot)}.",
            f"Subtract {format_rand(known_credits)} from {format_rand(tot)} = {format_rand(capital_missing)}."
        ],
        "misconception_tags": ["trial_balance_sum_addition_error", "missing_capital_calculation_myth"]
    }


def archetype_46_trial_balance_limitations_errors_not_revealed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The bookkeeper of {biz} extracts a Trial Balance where the Debit column total exactly equals the Credit column total. "
        f"The owner assumes this proves the books are 100% free of accounting errors.\n\n"
        f"Why is this assumption false, and which category of errors is **NOT revealed** by an equal Trial Balance?"
    )
    correct = (
        "An equal Trial Balance only proves that debits equal credits; it does not reveal errors where equal debits and credits "
        "were entered incorrectly, such as: **Error of Omission**, **Error of Commission**, **Error of Principle**, "
        "**Compensating Errors**, and **Complete Reversal of Entries**."
    )
    distractors = [
        "An equal Trial Balance is legal guarantee that every single transaction is recorded with 100% accuracy under SARS rules.",
        "The only error not revealed is when the bookkeeper forgets the name of the business bank.",
        "An equal Trial Balance reveals all errors except arithmetic addition mistakes in the bank statement."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_trial_balance_limitations_errors_not_revealed",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_trial_balance_structure_svg(seed, "Limitations"),
        "table": {
            "columns": ["Error Type", "Description", "Effect on Trial Balance Totals"],
            "rows": [
                ["Error of Omission", "Transaction completely omitted from journals & ledgers", "Both sides remain equal (neither debited nor credited)"],
                ["Error of Commission", "Posted to wrong account of same class (e.g. wrong debtor)", "Both sides remain equal"],
                ["Error of Principle", "Posted to wrong class of account (e.g. Asset vs Expense)", "Both sides remain equal"],
                ["Compensating Error", "One error of R100 cancels out another error of R100", "Both sides remain equal"],
                ["Complete Reversal", "Debit entered as credit and credit as debit for equal amount", "Both sides remain equal"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains equality only proves debit/credit parity, not absolute accuracy", "marks": 1},
            {"criterion": "Identifies errors not revealed: omission, commission, principle, compensating, reversal", "marks": 1}
        ],
        "hints": [
            "If an entire transaction was never written down at all, does the Trial Balance still balance? Yes (Error of Omission).",
            "If equipment was debited to repairs, do debits still equal credits? Yes (Error of Principle).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["trial_balance_infallibility_myth", "errors_not_affecting_tb_confusion"]
    }


def archetype_47_error_of_principle_vs_error_of_commission_diagnostic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    amt = rng.choice([4500, 6000, 7500])

    question_text = (
        f"{biz} identifies two separate posting mistakes in its General Ledger:\n"
        f"• Error A: An electronic payment of {format_rand(amt)} for a new computer was debited to the Repairs Expense account.\n"
        f"• Error B: A credit sale of {format_rand(amt)} to customer T. Khumalo was correctly debited to S. Naidoo's personal account.\n\n"
        f"How are Error A and Error B categorized under South African error classification conventions?"
    )
    correct = (
        "**Error A is an Error of Principle** (breaking fundamental accounting rules by debiting an Expense instead of an Asset); "
        "**Error B is an Error of Commission** (posting to the wrong individual account of the same correct class)."
    )
    distractors = [
        "Error A is an Error of Commission; Error B is an Error of Principle.",
        "Both Error A and Error B are Errors of Omission because neither transaction was entered properly.",
        "Both errors cause the Trial Balance columns to be completely out of balance by double the amount."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_error_of_principle_vs_error_of_commission_diagnostic",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_trial_balance_structure_svg(seed, "Limitations"),
        "table": {
            "columns": ["Error Scenario", "Classification", "Nature of Violation", "Trial Balance Impact"],
            "rows": [
                [f"New Computer debited to Repairs ({format_rand(amt)})", "Error of Principle", "Breaks Asset vs Expense rule", "Balances equal (both Dr)"],
                [f"Sale to Khumalo debited to Naidoo ({format_rand(amt)})", "Error of Commission", "Wrong account within same class", "Balances equal (both Dr)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Error A as Error of Principle (capital vs revenue expenditure)", "marks": 1},
            {"criterion": "Identifies Error B as Error of Commission (wrong personal account of same class)", "marks": 1}
        ],
        "hints": [
            "Principle error: confusing an Asset with an Expense (breaks fundamental GAAP principles).",
            "Commission error: confusing two accounts of the same type (e.g. Khumalo vs Naidoo).",
            "Check owner's capital, drawings, trading stock, and year-end adjustments for a sole proprietorship."
        ],
        "misconception_tags": ["principle_vs_commission_confusion", "error_classification_mismatch"]
    }


def archetype_48_accounting_equation_analysis_crj_transactions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    cap_amt = rng.choice([40000, 60000, 80000])

    question_text = (
        f"{owner} contributes {format_rand(cap_amt)} in cash directly into the business bank account of {biz}, "
        f"and Receipt 01 is issued.\n\n"
        f"How does this transaction affect the Fundamental Accounting Equation ($A = OE + L$)?"
    )
    correct = (
        f"Source Document: Receipt | Account Debited: Bank | Account Credited: Capital | "
        f"Assets: +{format_rand(cap_amt)} | Owner's Equity: +{format_rand(cap_amt)} | Liabilities: 0."
    )
    distractors = [
        f"Source Document: Invoice | Account Debited: Capital | Account Credited: Bank | "
        f"Assets: -{format_rand(cap_amt)} | Owner's Equity: -{format_rand(cap_amt)} | Liabilities: 0.",
        f"Source Document: Cheque Counterfoil | Assets: 0 | Owner's Equity: -{format_rand(cap_amt)} | Liabilities: +{format_rand(cap_amt)}.",
        f"Source Document: Bank Statement | Assets: +{format_rand(cap_amt)} | Owner's Equity: 0 | Liabilities: +{format_rand(cap_amt)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_accounting_equation_analysis_crj_transactions",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Framework"),
        "table": {
            "columns": ["Source Document", "Account Debited", "Account Credited", "Assets (A)", "Owner's Equity (OE)", "Liabilities (L)"],
            "rows": [
                ["Receipt", "Bank", "Capital", f"+{format_rand(cap_amt)}", f"+{format_rand(cap_amt)}", "0"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Receipt, Bank Dr, Capital Cr", "marks": 1},
            {"criterion": f"Calculates equation effect: A +{format_rand(cap_amt)}, OE +{format_rand(cap_amt)}, L 0", "marks": 1}
        ],
        "hints": [
            "Does money enter the business bank account? Yes, Assets increase (+A).",
            "Does the owner's investment in the business increase? Yes, Owner's Equity increases (+OE).",
            f"Equation impact: Assets +{format_rand(cap_amt)}, Owner's Equity +{format_rand(cap_amt)}, Liabilities 0."
        ],
        "misconception_tags": ["capital_liability_confusion", "equation_sign_inversion"]
    }


def archetype_49_accounting_equation_analysis_cpj_transactions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]
    draw_amt = rng.choice([3500, 5000, 6500])

    question_text = (
        f"{owner} withdraws {format_rand(draw_amt)} cash from the business bank account of {biz} via electronic transfer "
        f"for personal household expenses, confirmed by an EFT payment confirmation.\n\n"
        f"How does this transaction affect the Fundamental Accounting Equation ($A = OE + L$)?"
    )
    correct = (
        f"Source Document: EFT confirmation | Account Debited: Drawings | Account Credited: Bank | "
        f"Assets: -{format_rand(draw_amt)} | Owner's Equity: -{format_rand(draw_amt)} | Liabilities: 0."
    )
    distractors = [
        f"Source Document: Receipt | Account Debited: Bank | Account Credited: Drawings | "
        f"Assets: +{format_rand(draw_amt)} | Owner's Equity: +{format_rand(draw_amt)} | Liabilities: 0.",
        f"Source Document: Invoice | Account Debited: Salaries | Account Credited: Bank | "
        f"Assets: 0 | Owner's Equity: 0 | Liabilities: +{format_rand(draw_amt)}.",
        f"Source Document: Petty Cash Voucher | Assets: -{format_rand(draw_amt)} | Owner's Equity: 0 | Liabilities: -{format_rand(draw_amt)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_accounting_equation_analysis_cpj_transactions",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Drawings"),
        "table": {
            "columns": ["Source Document", "Account Debited", "Account Credited", "Assets (A)", "Owner's Equity (OE)", "Liabilities (L)"],
            "rows": [
                ["EFT Confirmation", "Drawings", "Bank", f"-{format_rand(draw_amt)}", f"-{format_rand(draw_amt)}", "0"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies EFT confirmation, Drawings Dr, Bank Cr", "marks": 1},
            {"criterion": f"Calculates equation effect: A -{format_rand(draw_amt)}, OE -{format_rand(draw_amt)}, L 0", "marks": 1}
        ],
        "hints": [
            "Does cash leave the business bank account? Yes, Assets decrease (-A).",
            "Do drawings reduce the owner's net equity in the business? Yes, Owner's Equity decreases (-OE).",
            f"Equation impact: Assets -{format_rand(draw_amt)}, Owner's Equity -{format_rand(draw_amt)}, Liabilities 0."
        ],
        "misconception_tags": ["drawings_as_asset_error", "drawings_increases_equity_myth"]
    }


def archetype_50_accounting_equation_analysis_dj_and_cj_credit_transactions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_sole_trader_context(rng)
    biz = ctx["business"]
    creditor = ctx["creditor"]
    stock_amt = rng.choice([14000, 18000, 22000])

    question_text = (
        f"{biz} purchases trading inventory of {format_rand(stock_amt)} on credit from {creditor}, receiving "
        f"original Invoice 711.\n\n"
        f"How does this credit purchase affect the Fundamental Accounting Equation ($A = OE + L$)?"
    )
    correct = (
        f"Source Document: Original Invoice | Account Debited: Trading Stock | Account Credited: Creditors Control | "
        f"Assets: +{format_rand(stock_amt)} | Owner's Equity: 0 | Liabilities: +{format_rand(stock_amt)}."
    )
    distractors = [
        f"Source Document: Duplicate Invoice | Account Debited: Creditors Control | Account Credited: Trading Stock | "
        f"Assets: -{format_rand(stock_amt)} | Owner's Equity: 0 | Liabilities: -{format_rand(stock_amt)}.",
        f"Source Document: EFT confirmation | Account Debited: Trading Stock | Account Credited: Bank | "
        f"Assets: 0 | Owner's Equity: -{format_rand(stock_amt)} | Liabilities: 0.",
        f"Source Document: Debit Note | Assets: +{format_rand(stock_amt)} | Owner's Equity: +{format_rand(stock_amt)} | Liabilities: 0."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_accounting_equation_analysis_dj_and_cj_credit_transactions",
        "term": 1,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_dead_clic_svg(seed, "Liabilities"),
        "table": {
            "columns": ["Source Document", "Account Debited", "Account Credited", "Assets (A)", "Owner's Equity (OE)", "Liabilities (L)"],
            "rows": [
                ["Original Invoice", "Trading Stock", "Creditors Control", f"+{format_rand(stock_amt)}", "0", f"+{format_rand(stock_amt)}"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Original Invoice, Trading Stock Dr, Creditors Control Cr", "marks": 1},
            {"criterion": f"Calculates equation effect: A +{format_rand(stock_amt)}, OE 0, L +{format_rand(stock_amt)}", "marks": 1}
        ],
        "hints": [
            "Does inventory on hand increase? Yes, Assets increase (+A).",
            "Do we owe the supplier money on credit? Yes, Liabilities increase (+L).",
            f"Equation impact: Assets +{format_rand(stock_amt)}, Owner's Equity 0, Liabilities +{format_rand(stock_amt)}."
        ],
        "misconception_tags": ["credit_purchase_cash_confusion", "credit_purchase_equity_myth"]
    }

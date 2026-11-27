"""Grade 10 Accounting: Final Accounts and Year-End Adjustments Archetypes 01 to 25.

Covers:
- 01–10: Year-End Accounting Cycle & Closing Transfers to Final Accounts
- 11–20: Accrual Principle & Expense/Income Adjustments
- 21–25: Depreciation Foundations & Fixed Asset Adjustments

Strictly aligned with South African CAPS Grade 10 Accounting Term 3 standards.
Zero synthetic shims. All subskills parameterized with seed variance.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.final_accounts_common import (
    BUSINESS_NAMES,
    DEPRECIABLE_ASSETS,
    NOMINAL_EXPENSES,
    NOMINAL_INCOMES,
    build_accounting_equation_adjustments_svg,
    build_accrual_adjustments_grid_svg,
    build_closing_transfers_waterfall_svg,
    build_depreciation_curves_svg,
    build_final_accounts_t_ledger_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Concept and purpose of financial period and temporary vs permanent accounts."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    months = 12

    q_text = (
        f"At the conclusion of the financial year for **{biz}** (owner: {owner}), the bookkeeper must perform year-end "
        f"closing procedures. Which statement accurately distinguishes between **temporary (nominal) accounts** and "
        f"**permanent (balance sheet) accounts** in South African Accounting?"
    )

    options = [
        "Nominal accounts (income and expenses) are temporary and must be closed off to reset balances to R0 for the new 12-month period, whereas Balance Sheet accounts carry forward their closing balances.",
        "Balance sheet accounts are temporary accounts closed off to the Trading Account, whereas nominal accounts carry forward their balances indefinitely.",
        "Both nominal and balance sheet accounts are reset to zero at the end of each 12-month financial period.",
        "Nominal accounts are closed directly into the Bank account, while drawings is closed into the Trading account.",
    ]
    ans_idx = 0

    worked = (
        f"**Financial Periods and Account Classification ({biz})**\n\n"
        f"- **Temporary (Nominal) Accounts**: Income accounts (e.g. Sales, Rent Income) and Expense accounts (e.g. Salaries, Rent Expense). "
        f"They measure performance over a specific {months}-month financial period and must be closed off at year-end to determine Net Profit. "
        f"Their balances reset to **R0** at the start of the new financial year.\n"
        f"- **Permanent (Balance Sheet) Accounts**: Assets, Liabilities, and Owner's Equity (Capital). Their balances represent cumulative "
        f"financial position and are carried forward into the subsequent year via balance b/d."
    )

    hints = make_hints(
        "Consider which accounts measure operational performance over a specific period versus cumulative financial standing.",
        "Income and expense accounts must be closed off at year-end so the new financial year begins with zero balances.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=1)
    return finish("01_financial_period_and_temporary_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: The 9-step closing transfer sequence."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The bookkeeper of **{biz}** is finalizing the General Ledger at year-end. "
        f"Which sequence correctly identifies the canonical closing transfer path from trading activities to the final Balance Sheet?"
    )

    options = [
        "Debtors Allowances -> Sales -> Trading Account -> Profit and Loss -> Capital -> Post-Closing Trial Balance",
        "Trading Account -> Sales -> Debtors Allowances -> Profit and Loss -> Drawings -> Capital",
        "Cost of Sales -> Profit and Loss -> Sales -> Trading Account -> Capital -> Drawings",
        "Drawings -> Trading Account -> Sales -> Profit and Loss -> Post-Closing Trial Balance",
    ]
    ans_idx = 0

    worked = (
        f"**The Canonical 9-Step Closing Transfer Sequence ({biz})**\n\n"
        f"1. **Debtors' Allowances**: Closed off into the **Sales Account** to arrive at Net Sales.\n"
        f"2. **Sales & Cost of Sales**: Closed off into the **Trading Account**.\n"
        f"3. **Trading Account**: Balanced to determine **Gross Profit**, which is transferred to the **Profit and Loss Account**.\n"
        f"4. **Operating Incomes & Expenses**: Closed off into the **Profit and Loss Account**.\n"
        f"5. **Profit and Loss Account**: Balanced to determine **Net Profit**, which is transferred to the **Capital Account**.\n"
        f"6. **Drawings Account**: Closed off directly into the **Capital Account**.\n"
        f"7. **Capital Account**: Balanced with balance c/d and b/d.\n"
        f"8. **Post-Closing Trial Balance**: Drawn up containing exclusively balance sheet accounts."
    )

    hints = make_hints(
        "Trace the path of revenue: from gross sales less returns to trading profit, operational profit, and finally owner's equity.",
        "Debtors Allowances must reduce Sales first; then Sales and Cost of Sales transfer to the Trading Account.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=2)
    return finish("02_nine_step_closing_transfer_sequence", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Closing Debtors' Allowances into Sales Account: General Journal entry to determine Net Sales."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    gross_sales = r.choice([600000, 750000, 840000, 920000])
    allowances = r.choice([12000, 15000, 18000, 24000])
    net_sales = gross_sales - allowances

    q_text = (
        f"On the final day of the financial year, **{biz}** has a total Sales balance of **{rand_fmt(gross_sales)}** "
        f"and a Debtors Allowances balance of **{rand_fmt(allowances)}** in the Pre-Adjustment Trial Balance. "
        f"What is the General Journal closing entry to close Debtors Allowances and what is the resulting Net Sales figure?"
    )

    options = [
        f"Debit Sales {rand_fmt(allowances)} and Credit Debtors Allowances {rand_fmt(allowances)}; Net Sales is {rand_fmt(net_sales)}",
        f"Debit Debtors Allowances {rand_fmt(allowances)} and Credit Sales {rand_fmt(allowances)}; Net Sales is {rand_fmt(gross_sales + allowances)}",
        f"Debit Trading Account {rand_fmt(allowances)} and Credit Debtors Allowances {rand_fmt(allowances)}; Net Sales is {rand_fmt(gross_sales)}",
        f"Debit Sales {rand_fmt(gross_sales)} and Credit Debtors Allowances {rand_fmt(allowances)}; Net Sales is {rand_fmt(net_sales)}",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Debtors Allowances into Sales ({biz})**\n\n"
        f"1. **Nature of Accounts**: Debtors Allowances is a debit nominal account (contra-revenue), while Sales is a credit nominal account.\n"
        f"2. **Closing Transfer**: To clear Debtors Allowances, credit Debtors Allowances with {rand_fmt(allowances)} and debit Sales with {rand_fmt(allowances)}.\n"
        f"   - **General Journal Entry**:\n"
        f"     * Debit: Sales = `{rand_fmt(allowances)}`\n"
        f"     * Credit: Debtors Allowances = `{rand_fmt(allowances)}`\n"
        f"3. **Net Sales Calculation**: `{rand_fmt(gross_sales)} - {rand_fmt(allowances)} = {rand_fmt(net_sales)}`."
    )

    hints = make_hints(
        "Debtors Allowances has a debit balance. How do you close off a debit balance account?",
        "Credit Debtors Allowances to make its balance zero and debit Sales to reduce gross revenue.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=1, sales_amt=net_sales)
    return finish("03_closing_debtors_allowances_into_sales", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Closing Sales into Trading Account: General Journal entry (Debit Sales, Credit Trading Account)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    net_sales = r.choice([520000, 680000, 750000, 830000])

    q_text = (
        f"After closing all sales returns, **{biz}** has a Net Sales balance of **{rand_fmt(net_sales)}**. "
        f"Which General Journal entry correctly records the closing transfer of Sales to the Trading Account at year-end?"
    )

    options = [
        f"Debit Sales {rand_fmt(net_sales)}, Credit Trading Account {rand_fmt(net_sales)} (Narration: Closing transfer of sales to trading account)",
        f"Debit Trading Account {rand_fmt(net_sales)}, Credit Sales {rand_fmt(net_sales)} (Narration: Transfer of sales to trading account)",
        f"Debit Sales {rand_fmt(net_sales)}, Credit Profit and Loss Account {rand_fmt(net_sales)} (Narration: Transfer to profit and loss)",
        f"Debit Bank {rand_fmt(net_sales)}, Credit Sales {rand_fmt(net_sales)} (Narration: Cash received from sales)",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Sales into Trading Account ({biz})**\n\n"
        f"- The Sales account has a normal **Credit balance** representing total net revenue earned.\n"
        f"- To close the Sales account at year-end, we must **Debit Sales** with the full balance of {rand_fmt(net_sales)} to reduce its balance to zero.\n"
        f"- The contra entry is to **Credit the Trading Account** with {rand_fmt(net_sales)}, recording the income side of gross trading operations."
    )

    hints = make_hints(
        "Sales has a credit balance. What entry will reduce the Sales balance to R0?",
        "Debit Sales to reset it and credit the Trading Account.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="trading_account", sales=net_sales)
    return finish("04_closing_sales_into_trading_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Closing Cost of Sales into Trading Account: General Journal entry (Debit Trading Account, Credit Cost of Sales)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cos = r.choice([320000, 415000, 480000, 560000])

    q_text = (
        f"At year-end, the Cost of Sales account in the General Ledger of **{biz}** reflects a debit balance of **{rand_fmt(cos)}**. "
        f"Which General Journal entry correctly closes the Cost of Sales account off to the final accounts?"
    )

    options = [
        f"Debit Trading Account {rand_fmt(cos)}, Credit Cost of Sales {rand_fmt(cos)} (Closing transfer to trading account)",
        f"Debit Cost of Sales {rand_fmt(cos)}, Credit Trading Account {rand_fmt(cos)} (Closing transfer to trading account)",
        f"Debit Profit and Loss Account {rand_fmt(cos)}, Credit Cost of Sales {rand_fmt(cos)} (Closing transfer to profit and loss)",
        f"Debit Trading Stock {rand_fmt(cos)}, Credit Cost of Sales {rand_fmt(cos)} (Transfer of inventory cost)",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Cost of Sales into Trading Account ({biz})**\n\n"
        f"- Cost of Sales has a normal **Debit balance** representing the cost price of all merchandise sold during the year.\n"
        f"- To close off Cost of Sales, we **Credit Cost of Sales** with `{rand_fmt(cos)}` to reset its balance to R0.\n"
        f"- The corresponding entry is to **Debit Trading Account** with `{rand_fmt(cos)}`."
    )

    hints = make_hints(
        "Cost of Sales is an expense account with a debit balance. How do you close off a debit account?",
        "Credit Cost of Sales and debit the Trading Account.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="trading_account", cos=cos)
    return finish("05_closing_cost_of_sales_into_trading_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Balancing the Trading Account: calculating Gross Profit and transferring to Profit and Loss Account."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cos = r.choice([380000, 420000, 450000, 500000])
    markup_pct = r.choice([50, 60, 75, 100])
    gross_profit = int(cos * (markup_pct / 100))
    sales = cos + gross_profit

    q_text = (
        f"The Trading Account of **{biz}** has been credited with Net Sales of **{rand_fmt(sales)}** "
        f"and debited with Cost of Sales of **{rand_fmt(cos)}**. "
        f"What is the Gross Profit for the year, and what is the closing journal entry to transfer it to the Profit and Loss Account?"
    )

    options = [
        f"Gross Profit is {rand_fmt(gross_profit)}; Debit Trading Account {rand_fmt(gross_profit)}, Credit Profit and Loss Account {rand_fmt(gross_profit)}",
        f"Gross Profit is {rand_fmt(gross_profit)}; Debit Profit and Loss Account {rand_fmt(gross_profit)}, Credit Trading Account {rand_fmt(gross_profit)}",
        f"Gross Profit is {rand_fmt(sales)}; Debit Trading Account {rand_fmt(sales)}, Credit Capital {rand_fmt(sales)}",
        f"Gross Profit is {rand_fmt(gross_profit)}; Debit Trading Account {rand_fmt(gross_profit)}, Credit Capital {rand_fmt(gross_profit)}",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing the Trading Account ({biz})**\n\n"
        f"1. **Gross Profit Calculation**: `Sales ({rand_fmt(sales)}) - Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gross_profit)}`.\n"
        f"2. **Balancing Entry in Trading Account**: Since the Credit side (Sales {rand_fmt(sales)}) exceeds the Debit side (Cost of Sales {rand_fmt(cos)}), "
        f"the balancing figure of {rand_fmt(gross_profit)} is debited to the Trading Account to balance it.\n"
        f"3. **Transfer to Profit & Loss**: The contra entry is credited to the **Profit and Loss Account** as Gross Profit earned."
    )

    hints = make_hints(
        "Subtract Cost of Sales from Net Sales to find Gross Profit.",
        "Trading Account is debited to transfer Gross Profit to the credit side of Profit and Loss.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="trading_account", sales=sales, cos=cos, gross_profit=gross_profit)
    return finish("06_balancing_trading_account_gross_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Closing all Operating Income accounts into Profit and Loss Account."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    inc_name = pick(r, NOMINAL_INCOMES)
    inc_val = r.choice([18000, 24000, 36000, 48000])

    q_text = (
        f"At financial year-end, the **{inc_name}** account of **{biz}** shows a credit balance of **{rand_fmt(inc_val)}**. "
        f"Which General Journal entry correctly records the closing transfer of this operating income account?"
    )

    options = [
        f"Debit {inc_name} {rand_fmt(inc_val)}, Credit Profit and Loss Account {rand_fmt(inc_val)} (Closing transfer of income)",
        f"Debit Profit and Loss Account {rand_fmt(inc_val)}, Credit {inc_name} {rand_fmt(inc_val)} (Closing transfer of income)",
        f"Debit {inc_name} {rand_fmt(inc_val)}, Credit Trading Account {rand_fmt(inc_val)} (Transfer to trading account)",
        f"Debit {inc_name} {rand_fmt(inc_val)}, Credit Capital {rand_fmt(inc_val)} (Direct transfer to capital)",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Operating Income into Profit and Loss ({biz})**\n\n"
        f"- Operating income accounts (like {inc_name}) have normal **Credit balances**.\n"
        f"- To close the account at year-end, we **Debit {inc_name}** with `{rand_fmt(inc_val)}` to bring its balance to zero.\n"
        f"- We **Credit the Profit and Loss Account** with `{rand_fmt(inc_val)}`, increasing total operational revenue."
    )

    hints = make_hints(
        "Income accounts carry credit balances. What action closes off a credit balance?",
        "Debit the specific income account and credit Profit and Loss.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="profit_and_loss", incomes_total=inc_val)
    return finish("07_closing_operating_incomes_into_profit_and_loss", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Closing all Operating Expense accounts into Profit and Loss Account."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    exp_name = pick(r, NOMINAL_EXPENSES)
    exp_val = r.choice([25000, 42000, 68000, 96000])

    q_text = (
        f"The General Ledger of **{biz}** reflects an adjusted balance of **{rand_fmt(exp_val)}** for **{exp_name}**. "
        f"What is the General Journal closing entry to transfer this operating expense to the final accounts?"
    )

    options = [
        f"Debit Profit and Loss Account {rand_fmt(exp_val)}, Credit {exp_name} {rand_fmt(exp_val)} (Closing transfer of expense)",
        f"Debit {exp_name} {rand_fmt(exp_val)}, Credit Profit and Loss Account {rand_fmt(exp_val)} (Closing transfer of expense)",
        f"Debit Trading Account {rand_fmt(exp_val)}, Credit {exp_name} {rand_fmt(exp_val)} (Transfer to trading account)",
        f"Debit Capital {rand_fmt(exp_val)}, Credit {exp_name} {rand_fmt(exp_val)} (Direct reduction of capital)",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Operating Expense into Profit and Loss ({biz})**\n\n"
        f"- All operating expense accounts (such as {exp_name}) carry a normal **Debit balance**.\n"
        f"- To close the expense account at financial year-end, we **Credit {exp_name}** with `{rand_fmt(exp_val)}` to reduce its balance to R0.\n"
        f"- The corresponding entry is to **Debit the Profit and Loss Account** with `{rand_fmt(exp_val)}`, accumulating total expenses against operating income."
    )

    hints = make_hints(
        "Expense accounts carry debit balances. How do you close off a debit balance to reset it to zero?",
        "Credit the expense account and debit the Profit and Loss Account.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="profit_and_loss", expenses_total=exp_val)
    return finish("08_closing_operating_expenses_into_profit_and_loss", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Balancing the Profit and Loss Account: calculating Net Profit and transferring to Capital Account."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    gp = r.choice([280000, 340000, 420000])
    incomes = r.choice([25000, 40000, 55000])
    expenses = r.choice([150000, 185000, 220000])
    total_rev = gp + incomes
    net_profit = total_rev - expenses

    q_text = (
        f"At financial year-end, the Profit and Loss Account of **{biz}** reflects:\n"
        f"- Gross Profit from Trading Account: **{rand_fmt(gp)}** (Credit)\n"
        f"- Total Operating Incomes: **{rand_fmt(incomes)}** (Credit)\n"
        f"- Total Operating Expenses: **{rand_fmt(expenses)}** (Debit)\n"
        f"Calculate the Net Profit for the year and determine the General Journal entry to transfer it to the owner's Capital account."
    )

    options = [
        f"Net Profit is {rand_fmt(net_profit)}; Debit Profit and Loss Account {rand_fmt(net_profit)}, Credit Capital {rand_fmt(net_profit)}",
        f"Net Profit is {rand_fmt(net_profit)}; Debit Capital {rand_fmt(net_profit)}, Credit Profit and Loss Account {rand_fmt(net_profit)}",
        f"Net Profit is {rand_fmt(total_rev)}; Debit Profit and Loss Account {rand_fmt(total_rev)}, Credit Bank {rand_fmt(total_rev)}",
        f"Net Profit is {rand_fmt(net_profit)}; Debit Profit and Loss Account {rand_fmt(net_profit)}, Credit Drawings {rand_fmt(net_profit)}",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing the Profit and Loss Account ({biz})**\n\n"
        f"1. **Total Operational Revenue**: `Gross Profit ({rand_fmt(gp)}) + Operating Incomes ({rand_fmt(incomes)}) = {rand_fmt(total_rev)}`.\n"
        f"2. **Net Profit Calculation**: `Total Revenue ({rand_fmt(total_rev)}) - Total Expenses ({rand_fmt(expenses)}) = {rand_fmt(net_profit)}`.\n"
        f"3. **Closing Entry**: Since Credit side exceeds Debit side, there is a Net Profit.\n"
        f"   - **Debit**: Profit and Loss Account `{rand_fmt(net_profit)}` (to balance the account to zero).\n"
        f"   - **Credit**: Capital Account `{rand_fmt(net_profit)}` (increasing owner's equity)."
    )

    hints = make_hints(
        "Calculate Total Revenue (Gross Profit + Incomes) and subtract Total Expenses.",
        "Net Profit increases Owner's Equity, which means Capital must be credited.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=5, gp_amt=gp, net_profit=net_profit)
    return finish("09_balancing_profit_and_loss_net_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Closing Drawings into Capital Account: General Journal entry (Debit Capital, Credit Drawings)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    drawings_val = r.choice([28000, 36000, 45000, 54000])

    q_text = (
        f"Throughout the financial year, the owner of **{biz}** ({owner}) withdrew cash and merchandise for personal use, "
        f"resulting in a Drawings balance of **{rand_fmt(drawings_val)}** in the Pre-Adjustment Trial Balance. "
        f"Which General Journal entry correctly records the closing transfer of the Drawings account at year-end?"
    )

    options = [
        f"Debit Capital {rand_fmt(drawings_val)}, Credit Drawings {rand_fmt(drawings_val)} (Closing transfer of drawings to capital)",
        f"Debit Drawings {rand_fmt(drawings_val)}, Credit Capital {rand_fmt(drawings_val)} (Closing transfer of drawings to capital)",
        f"Debit Profit and Loss Account {rand_fmt(drawings_val)}, Credit Drawings {rand_fmt(drawings_val)} (Transfer to profit and loss)",
        f"Debit Bank {rand_fmt(drawings_val)}, Credit Drawings {rand_fmt(drawings_val)} (Reimbursement of drawings)",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Drawings into Capital ({biz})**\n\n"
        f"- The Drawings account has a normal **Debit balance** representing the owner's total personal withdrawals of business resources during the year.\n"
        f"- Drawings is NOT an operating expense and therefore is NEVER closed to Profit and Loss.\n"
        f"- At financial year-end, Drawings is closed directly into the **Capital Account**:\n"
        f"  * **Debit**: Capital Account `{rand_fmt(drawings_val)}` (reducing owner's equity).\n"
        f"  * **Credit**: Drawings Account `{rand_fmt(drawings_val)}` (resetting the Drawings balance to R0)."
    )

    hints = make_hints(
        "Drawings reduces owner's equity. Capital has a credit balance, so how do you reduce it?",
        "Debit Capital to reduce equity and credit Drawings to close its debit balance.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=6)
    return finish("10_closing_drawings_into_capital_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: The Matching / Accrual concept: matching expenses incurred to revenues earned."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"During year-end audit preparations at **{biz}**, the accountant insists on adjusting for electricity consumed "
        f"in the final month that has not yet been invoiced or paid. Which fundamental accounting principle mandates this adjustment, "
        f"and what is its primary rationale?"
    )

    options = [
        "The Accrual (Matching) Principle, which requires that all expenses incurred to generate income must be recognized in the current financial period, regardless of when cash is actually paid.",
        "The Historical Cost Principle, which dictates that assets must always be recorded at their original acquisition price.",
        "The Prudence Principle, which mandates that the business must understate its revenues and overstate its bank balance.",
        "The Going Concern Principle, which assumes that the business will cease trading within the next financial year.",
    ]
    ans_idx = 0

    worked = (
        f"**The Accrual and Matching Principle ({biz})**\n\n"
        f"- Under the **Accrual Concept**, the financial effects of transactions are recognized when they occur (when goods/services are consumed or earned), "
        f"not when cash is received or paid.\n"
        f"- The **Matching Principle** mandates that expenses incurred during a specific 12-month period must be matched against the revenues "
        f"generated during that same period to present an accurate and fair Net Profit in the Income Statement."
    )

    hints = make_hints(
        "Which principle connects expenses directly with the time period or revenues in which they were incurred?",
        "The accrual concept ensures revenues and expenses are matched in the correct 12-month accounting period.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r)
    return finish("11_accrual_principle_and_matching_concept", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Accrued Expenses (Expenses Payable / Owed): adjusting for unpaid expense at year-end."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    exp = r.choice(["Telephone", "Water and electricity", "Audit fees", "Security services"])
    tb_val = r.choice([22000, 31000, 44000, 58000])
    unpaid_val = r.choice([2400, 3200, 4500, 5600])
    total_incurred = tb_val + unpaid_val

    q_text = (
        f"The Pre-Adjustment Trial Balance of **{biz}** shows **{exp}** as **{rand_fmt(tb_val)}**. "
        f"At year-end, an invoice for **{rand_fmt(unpaid_val)}** for services received during the final month has not yet been paid or recorded. "
        f"What is the year-end General Journal adjustment, and how is Accrued Expense disclosed on the Balance Sheet?"
    )

    options = [
        f"Debit {exp} {rand_fmt(unpaid_val)}, Credit Accrued Expense {rand_fmt(unpaid_val)}; disclosed as a Current Liability",
        f"Debit Accrued Expense {rand_fmt(unpaid_val)}, Credit {exp} {rand_fmt(unpaid_val)}; disclosed as a Current Asset",
        f"Debit {exp} {rand_fmt(unpaid_val)}, Credit Bank {rand_fmt(unpaid_val)}; disclosed as a reduction of Cash",
        f"Debit Profit and Loss {rand_fmt(total_incurred)}, Credit Accrued Expense {rand_fmt(total_incurred)}; disclosed as Non-Current Liability",
    ]
    ans_idx = 0

    worked = (
        f"**Accrued Expense Adjustment ({biz})**\n\n"
        f"1. **Expense Incurred**: Total expense for the year must reflect `{rand_fmt(tb_val)} + {rand_fmt(unpaid_val)} = {rand_fmt(total_incurred)}`.\n"
        f"2. **Journal Entry**:\n"
        f"   - **Debit**: {exp} `{rand_fmt(unpaid_val)}` (increases nominal expense in Income Statement).\n"
        f"   - **Credit**: Accrued Expense `{rand_fmt(unpaid_val)}` (creates a short-term liability payable to creditors).\n"
        f"3. **Balance Sheet Disclosure**: Accrued Expense is classified under **Trade and other payables** as a **Current Liability**."
    )

    hints = make_hints(
        "The business owes money for an expense consumed in the current period. Is this an asset or a liability?",
        "Debit the expense account to bring it up to the full 12 months, and credit Accrued Expense (Current Liability).",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, highlight_quadrant="accrued_exp", exp_name=exp, accrued_exp_val=unpaid_val)
    return finish("12_accrued_expenses_payable_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Prepaid Expenses (Expenses Paid in Advance): adjusting for expense paid into next period."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    exp = r.choice(["Insurance", "Rent expense", "Advertising"])
    tb_val = r.choice([28000, 36000, 48000])
    prepaid_val = r.choice([3200, 4500, 6000])
    curr_period_exp = tb_val - prepaid_val

    q_text = (
        f"The Insurance account in the Trial Balance of **{biz}** reflects total payments of **{rand_fmt(tb_val)}**. "
        f"An inspection reveals that **{rand_fmt(prepaid_val)}** of this amount relates to policy coverage for the first two months "
        f"of the next financial year. What is the General Journal adjustment entry and the correct Balance Sheet classification?"
    )

    options = [
        f"Debit Prepaid Expense {rand_fmt(prepaid_val)}, Credit Insurance {rand_fmt(prepaid_val)}; disclosed as a Current Asset",
        f"Debit Insurance {rand_fmt(prepaid_val)}, Credit Prepaid Expense {rand_fmt(prepaid_val)}; disclosed as a Current Liability",
        f"Debit Profit and Loss {rand_fmt(curr_period_exp)}, Credit Prepaid Expense {rand_fmt(prepaid_val)}; disclosed as Non-Current Asset",
        f"Debit Prepaid Expense {rand_fmt(prepaid_val)}, Credit Bank {rand_fmt(prepaid_val)}; disclosed as Owner's Equity",
    ]
    ans_idx = 0

    worked = (
        f"**Prepaid Expense Adjustment ({biz})**\n\n"
        f"1. **Current Year Expense**: Only `{rand_fmt(tb_val)} - {rand_fmt(prepaid_val)} = {rand_fmt(curr_period_exp)}` belongs to this period.\n"
        f"2. **Journal Entry**:\n"
        f"   - **Debit**: Prepaid Expense `{rand_fmt(prepaid_val)}` (recognizes a right to receive future coverage/service).\n"
        f"   - **Credit**: Insurance `{rand_fmt(prepaid_val)}` (removes the future portion from current expenses).\n"
        f"3. **Balance Sheet Disclosure**: Prepaid Expense is grouped under **Trade and other receivables** as a **Current Asset**."
    )

    hints = make_hints(
        "Money was paid for next year's benefit. Is this a resource owned (asset) or an obligation owed (liability)?",
        "Debit Prepaid Expense (Current Asset) and credit Insurance to reduce this year's expense.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, highlight_quadrant="prepaid_exp", exp_name=exp, prepaid_exp_val=prepaid_val)
    return finish("13_prepaid_expenses_paid_in_advance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Accrued Income (Income Receivable): adjusting for income earned but not yet received."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    inc = r.choice(["Rent income", "Commission income", "Interest on fixed deposit"])
    tb_val = r.choice([66000, 88000, 110000])
    accrued_val = r.choice([6000, 8000, 10000])
    total_earned = tb_val + accrued_val

    q_text = (
        f"The Pre-Adjustment Trial Balance of **{biz}** shows **{inc}** received as **{rand_fmt(tb_val)}**. "
        f"At year-end, the tenant/debtor still owes **{rand_fmt(accrued_val)}** for the final month of the year. "
        f"What is the General Journal adjustment entry, and how is Accrued Income disclosed on the Balance Sheet?"
    )

    options = [
        f"Debit Accrued Income {rand_fmt(accrued_val)}, Credit {inc} {rand_fmt(accrued_val)}; disclosed as a Current Asset",
        f"Debit {inc} {rand_fmt(accrued_val)}, Credit Accrued Income {rand_fmt(accrued_val)}; disclosed as a Current Liability",
        f"Debit Bank {rand_fmt(accrued_val)}, Credit {inc} {rand_fmt(accrued_val)}; disclosed as Cash and cash equivalents",
        f"Debit Accrued Income {rand_fmt(total_earned)}, Credit Profit and Loss {rand_fmt(total_earned)}; disclosed as Non-Current Asset",
    ]
    ans_idx = 0

    worked = (
        f"**Accrued Income Adjustment ({biz})**\n\n"
        f"1. **Total Income Earned**: Total revenue belonging to the 12-month period is `{rand_fmt(tb_val)} + {rand_fmt(accrued_val)} = {rand_fmt(total_earned)}`.\n"
        f"2. **Journal Entry**:\n"
        f"   - **Debit**: Accrued Income `{rand_fmt(accrued_val)}` (recognizes an asset/claim against the tenant/debtor).\n"
        f"   - **Credit**: {inc} `{rand_fmt(accrued_val)}` (increases nominal income in Income Statement).\n"
        f"3. **Balance Sheet Disclosure**: Accrued Income is classified under **Trade and other receivables** as a **Current Asset**."
    )

    hints = make_hints(
        "Income has been earned this year but not yet paid to us. Do we have a right to receive this cash?",
        "Debit Accrued Income (Current Asset) and credit the income account to increase revenue to 12 months.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, highlight_quadrant="accrued_inc", inc_name=inc, accrued_inc_val=accrued_val)
    return finish("14_accrued_income_receivable_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Deferred Income (Income Received in Advance): adjusting for income collected in advance."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    inc = "Rent income"
    tb_val = r.choice([91000, 104000, 117000])  # e.g. 13 months
    months_paid = 13
    monthly_rate = tb_val // months_paid
    deferred_val = monthly_rate
    earned_val = tb_val - deferred_val

    q_text = (
        f"The Rent Income account of **{biz}** has a credit balance of **{rand_fmt(tb_val)}** in the Pre-Adjustment Trial Balance. "
        f"Rent has been received for **13 months** up to the end of next month. "
        f"What is the General Journal adjustment entry to record Deferred Income, and how is it classified on the Balance Sheet?"
    )

    options = [
        f"Debit Rent Income {rand_fmt(deferred_val)}, Credit Deferred Income {rand_fmt(deferred_val)}; disclosed as a Current Liability",
        f"Debit Deferred Income {rand_fmt(deferred_val)}, Credit Rent Income {rand_fmt(deferred_val)}; disclosed as a Current Asset",
        f"Debit Rent Income {rand_fmt(deferred_val)}, Credit Bank {rand_fmt(deferred_val)}; disclosed as a Cash reduction",
        f"Debit Profit and Loss {rand_fmt(earned_val)}, Credit Deferred Income {rand_fmt(deferred_val)}; disclosed as Non-Current Liability",
    ]
    ans_idx = 0

    worked = (
        f"**Deferred Income Adjustment ({biz})**\n\n"
        f"1. **Monthly Rate Calculation**: `{rand_fmt(tb_val)} ÷ 13 months = {rand_fmt(monthly_rate)} per month`.\n"
        f"2. **Advance Portion (1 month)**: `{rand_fmt(deferred_val)}` relates to next year and cannot be recognized as current income.\n"
        f"3. **Journal Entry**:\n"
        f"   - **Debit**: Rent Income `{rand_fmt(deferred_val)}` (reduces revenue for the current financial year).\n"
        f"   - **Credit**: Deferred Income `{rand_fmt(deferred_val)}` (recognizes an obligation to provide accommodation in future).\n"
        f"4. **Balance Sheet Disclosure**: Deferred Income is classified under **Trade and other payables** as a **Current Liability**."
    )

    hints = make_hints(
        "The business accepted rent for next year. What type of obligation does collecting unearned money create?",
        "Debit Rent Income to decrease income to 12 months, and credit Deferred Income (Current Liability).",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, highlight_quadrant="deferred_inc", inc_name=inc, deferred_inc_val=deferred_val)
    return finish("15_deferred_income_received_in_advance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Calculating monthly rate from unadjusted trial balance figure and adjusting for 13 or 14 months paid."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    monthly = r.choice([4000, 5000, 6500, 8000])
    total_months = r.choice([13, 14])
    tb_total = monthly * total_months
    advance_months = total_months - 12
    advance_amt = monthly * advance_months
    annual_allowed = monthly * 12

    q_text = (
        f"The Rent Expense account in the Pre-Adjustment Trial Balance of **{biz}** stands at **{rand_fmt(tb_total)}**. "
        f"The lease agreement confirms rent was paid equally for **{total_months} months** including payments into the next financial year. "
        f"What is the monthly rental rate, the amount of prepaid rent to be adjusted, and the net Rent Expense reported in the Income Statement?"
    )

    options = [
        f"Monthly rate is {rand_fmt(monthly)}; Prepaid rent is {rand_fmt(advance_amt)}; Income Statement expense is {rand_fmt(annual_allowed)}",
        f"Monthly rate is {rand_fmt(monthly)}; Prepaid rent is {rand_fmt(annual_allowed)}; Income Statement expense is {rand_fmt(advance_amt)}",
        f"Monthly rate is {rand_fmt(tb_total // 12)}; Prepaid rent is R0; Income Statement expense is {rand_fmt(tb_total)}",
        f"Monthly rate is {rand_fmt(monthly)}; Prepaid rent is {rand_fmt(advance_amt)}; Income Statement expense is {rand_fmt(tb_total)}",
    ]
    ans_idx = 0

    worked = (
        f"**Multi-Month Accrual Deconstruction ({biz})**\n\n"
        f"1. **Monthly Rental Rate**: `{rand_fmt(tb_total)} ÷ {total_months} months = {rand_fmt(monthly)} per month`.\n"
        f"2. **Advance Months Paid**: `{total_months} months - 12 months = {advance_months} month(s) in advance`.\n"
        f"3. **Prepaid Expense Calculation**: `{advance_months} month(s) × {rand_fmt(monthly)} = {rand_fmt(advance_amt)}`.\n"
        f"4. **Income Statement Rent Expense**: `{rand_fmt(tb_total)} - {rand_fmt(advance_amt)} = {rand_fmt(annual_allowed)}` (exactly 12 months)."
    )

    hints = make_hints(
        "Divide the Trial Balance amount by the total number of months paid to find the monthly rate.",
        "Multiply the monthly rate by (total months - 12) to calculate the prepayment amount.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, exp_name="Rent expense", prepaid_exp_val=advance_amt)
    return finish("16_calculating_monthly_rate_from_unadjusted_tb", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Reversal entries on day 1 of the new financial year for accrued and prepaid items."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    accrued_amt = r.choice([3500, 4800, 6200])

    q_text = (
        f"On 28 February (year-end), **{biz}** created an adjustment entry:\n"
        f"`Debit Water and Electricity {rand_fmt(accrued_amt)} | Credit Accrued Expense {rand_fmt(accrued_amt)}`.\n"
        f"On 1 March (the first day of the new financial year), the bookkeeper prepares a **reversal entry**. "
        f"What is this reversal entry, and what is its accounting purpose?"
    )

    options = [
        f"Debit Accrued Expense {rand_fmt(accrued_amt)}, Credit Water and Electricity {rand_fmt(accrued_amt)}; to cancel the temporary liability so the subsequent bank payment is debited normally to the expense account without double-counting.",
        f"Debit Water and Electricity {rand_fmt(accrued_amt)}, Credit Bank {rand_fmt(accrued_amt)}; to immediately pay the municipality in cash.",
        f"Debit Capital {rand_fmt(accrued_amt)}, Credit Accrued Expense {rand_fmt(accrued_amt)}; to permanently clear the liability against owner's equity.",
        f"Debit Accrued Expense {rand_fmt(accrued_amt)}, Credit Profit and Loss {rand_fmt(accrued_amt)}; to reopen the closed profit and loss account.",
    ]
    ans_idx = 0

    worked = (
        f"**Reversal Entries on Day 1 of New Year ({biz})**\n\n"
        f"1. **Reversal General Journal Entry on 1 March**:\n"
        f"   - **Debit**: Accrued Expense `{rand_fmt(accrued_amt)}` (clearing the temporary current liability to R0).\n"
        f"   - **Credit**: Water and Electricity `{rand_fmt(accrued_amt)}` (creating a credit balance on the expense account).\n"
        f"2. **Accounting Rationale**: When the municipal bill is actually paid during March via CPJ (Bank Cr, Water & Electricity Dr {rand_fmt(accrued_amt)}), "
        f"the debit and credit in the expense account cancel each other out, ensuring R0 is charged against the new financial year's profits."
    )

    hints = make_hints(
        "A reversal entry exacts the exact mirror opposite of the year-end adjustment on day 1 of the new year.",
        "Reverse the year-end debit and credit to clear the temporary balance sheet account.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, highlight_quadrant="accrued_exp", exp_name="Water & Electricity", accrued_exp_val=accrued_amt)
    return finish("17_reversal_entries_day_one_new_year", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: The Accounting Equation impact of expense adjustments (Assets, Owner's Equity, Liabilities)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    adj_type = r.choice(["accrued", "prepaid"])
    amt = r.choice([2500, 3600, 4800, 6000])

    if adj_type == "accrued":
        desc = f"Accrued audit fees of {rand_fmt(amt)} not yet paid"
        delta_a = "0"
        delta_oe = f"-{rand_fmt(amt)}"
        delta_l = f"+{rand_fmt(amt)}"
        correct_txt = f"Assets: 0 | Owner's Equity: -{rand_fmt(amt)} (expense increases) | Liabilities: +{rand_fmt(amt)} (accrued expense increases)"
        distractor1 = f"Assets: -{rand_fmt(amt)} | Owner's Equity: -{rand_fmt(amt)} | Liabilities: 0"
        distractor2 = f"Assets: +{rand_fmt(amt)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amt)}"
        distractor3 = f"Assets: 0 | Owner's Equity: +{rand_fmt(amt)} | Liabilities: -{rand_fmt(amt)}"
    else:
        desc = f"Prepaid insurance of {rand_fmt(amt)} relating to next financial year"
        delta_a = f"+{rand_fmt(amt)}"
        delta_oe = f"+{rand_fmt(amt)}"
        delta_l = "0"
        correct_txt = f"Assets: +{rand_fmt(amt)} (prepaid expense increases) | Owner's Equity: +{rand_fmt(amt)} (expense decreases / profit increases) | Liabilities: 0"
        distractor1 = f"Assets: -{rand_fmt(amt)} | Owner's Equity: -{rand_fmt(amt)} | Liabilities: 0"
        distractor2 = f"Assets: 0 | Owner's Equity: -{rand_fmt(amt)} | Liabilities: +{rand_fmt(amt)}"
        distractor3 = f"Assets: +{rand_fmt(amt)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amt)}"

    q_text = (
        f"Analyse the impact of the following year-end adjustment on the Accounting Equation of **{biz}**:\n"
        f"**{desc}**.\n"
        f"Which row reflects the correct effect on **Assets (A)**, **Owner's Equity (OE)**, and **Liabilities (L)**?"
    )

    options = [correct_txt, distractor1, distractor2, distractor3]
    ans_idx = 0

    worked = (
        f"**Accounting Equation Analysis ({biz})**\n\n"
        f"- **Transaction**: {desc}.\n"
        f"- **Assets**: `{delta_a}`\n"
        f"- **Owner's Equity**: `{delta_oe}`\n"
        f"- **Liabilities**: `{delta_l}`\n"
        f"- **Equilibrium Verification**: `A ({delta_a}) = OE ({delta_oe}) + L ({delta_l})`."
    )

    hints = make_hints(
        "Identify whether the adjustment alters an asset, liability, or operating expense.",
        "Remember that increasing expenses decreases Owner's Equity, while decreasing expenses increases Owner's Equity.",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(r, transaction_desc=desc, delta_a=delta_a, delta_oe=delta_oe, delta_l=delta_l)
    return finish("18_accounting_equation_expense_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: The Accounting Equation impact of income adjustments (Assets, Owner's Equity, Liabilities)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    adj_type = r.choice(["accrued_inc", "deferred_inc"])
    amt = r.choice([3200, 4500, 5400, 7200])

    if adj_type == "accrued_inc":
        desc = f"Accrued rent income of {rand_fmt(amt)} earned but not yet received"
        delta_a = f"+{rand_fmt(amt)}"
        delta_oe = f"+{rand_fmt(amt)}"
        delta_l = "0"
        correct_txt = f"Assets: +{rand_fmt(amt)} (accrued income increases) | Owner's Equity: +{rand_fmt(amt)} (income increases / profit increases) | Liabilities: 0"
        distractor1 = f"Assets: +{rand_fmt(amt)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amt)}"
        distractor2 = f"Assets: 0 | Owner's Equity: +{rand_fmt(amt)} | Liabilities: -{rand_fmt(amt)}"
        distractor3 = f"Assets: -{rand_fmt(amt)} | Owner's Equity: -{rand_fmt(amt)} | Liabilities: 0"
    else:
        desc = f"Deferred rent income of {rand_fmt(amt)} received in advance for next year"
        delta_a = "0"
        delta_oe = f"-{rand_fmt(amt)}"
        delta_l = f"+{rand_fmt(amt)}"
        correct_txt = f"Assets: 0 | Owner's Equity: -{rand_fmt(amt)} (income decreases / profit decreases) | Liabilities: +{rand_fmt(amt)} (deferred income increases)"
        distractor1 = f"Assets: +{rand_fmt(amt)} | Owner's Equity: +{rand_fmt(amt)} | Liabilities: 0"
        distractor2 = f"Assets: -{rand_fmt(amt)} | Owner's Equity: -{rand_fmt(amt)} | Liabilities: 0"
        distractor3 = f"Assets: +{rand_fmt(amt)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amt)}"

    q_text = (
        f"Analyse the impact of the following year-end income adjustment on the Accounting Equation for **{biz}**:\n"
        f"**{desc}**.\n"
        f"Which option correctly states the effect on **Assets**, **Owner's Equity**, and **Liabilities**?"
    )

    options = [correct_txt, distractor1, distractor2, distractor3]
    ans_idx = 0

    worked = (
        f"**Accounting Equation Income Analysis ({biz})**\n\n"
        f"- **Transaction**: {desc}.\n"
        f"- **Assets**: `{delta_a}`\n"
        f"- **Owner's Equity**: `{delta_oe}`\n"
        f"- **Liabilities**: `{delta_l}`\n"
        f"- **Equilibrium Verification**: `A ({delta_a}) = OE ({delta_oe}) + L ({delta_l})`."
    )

    hints = make_hints(
        "Does this adjustment create an asset (claim to receive money) or a liability (obligation to deliver services)?",
        "Increasing income increases OE; reducing unearned income reduces OE.",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(r, transaction_desc=desc, delta_a=delta_a, delta_oe=delta_oe, delta_l=delta_l)
    return finish("19_accounting_equation_income_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Distinction between Current Assets and Current Liabilities in adjustments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The trainee bookkeeper at **{biz}** is compiling the year-end Balance Sheet notes. "
        f"Which classification correctly groups all four year-end accrual accounts into **Current Assets** versus **Current Liabilities**?"
    )

    options = [
        "Current Assets: Prepaid Expenses & Accrued Income; Current Liabilities: Accrued Expenses & Deferred Income",
        "Current Assets: Accrued Expenses & Prepaid Expenses; Current Liabilities: Accrued Income & Deferred Income",
        "Current Assets: Accrued Income & Accrued Expenses; Current Liabilities: Prepaid Expenses & Deferred Income",
        "Current Assets: Deferred Income & Prepaid Expenses; Current Liabilities: Accrued Income & Accrued Expenses",
    ]
    ans_idx = 0

    worked = (
        f"**Accrual Classification Matrix ({biz})**\n\n"
        f"- **Current Assets (Trade and other receivables)**:\n"
        f"  1. **Prepaid Expenses**: Cash paid in advance, representing a right to future services/goods.\n"
        f"  2. **Accrued Income**: Income earned but not yet collected, representing a debtor claim.\n"
        f"- **Current Liabilities (Trade and other payables)**:\n"
        f"  1. **Accrued Expenses**: Expenses incurred but not yet paid, representing an outstanding debt.\n"
        f"  2. **Deferred Income (Income Received in Advance)**: Cash received for which services have not yet been rendered, representing an unfulfilled obligation."
    )

    hints = make_hints(
        "Assets represent future economic benefits (rights to receive goods/services or cash).",
        "Liabilities represent present obligations to transfer economic resources (debts or unearned revenue).",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r)
    return finish("20_distinction_current_assets_vs_current_liabilities_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Concept of depreciation: systematic allocation of depreciable cost over estimated useful life."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, yrs = pick(r, DEPRECIABLE_ASSETS)

    q_text = (
        f"At financial year-end, **{biz}** must account for depreciation on its **{asset_name.lower()}**. "
        f"According to South African Accounting principles, what is the fundamental conceptual definition and purpose of **depreciation**?"
    )

    options = [
        "Depreciation is the systematic allocation of the depreciable cost of a tangible fixed asset over its estimated useful economic life to match the cost of asset consumption against revenues earned.",
        "Depreciation is a cash reserve fund deposited into a dedicated savings account to replace fixed assets when broken.",
        "Depreciation is the process of revaluing fixed assets upwards to reflect current market replacement prices.",
        "Depreciation is an optional tax deduction calculated only when the business records an operating loss.",
    ]
    ans_idx = 0

    worked = (
        f"**Concept of Depreciation ({biz})**\n\n"
        f"- **Definition**: Depreciation is the systematic write-off of the cost of a tangible non-current asset over its expected useful service life.\n"
        f"- **Causes**: Wear and tear from daily operations, physical deterioration, technological obsolescence, and the passage of time.\n"
        f"- **Accrual Alignment**: In accordance with the Matching Principle, the cost of using the asset is recognized as an operating expense in the same period "
        f"that the asset assists in generating operational revenue.\n"
        f"- **Non-Cash Expense**: Depreciation does NOT involve any cash outflow; it is an internal accounting adjustment."
    )

    hints = make_hints(
        "Does depreciation set aside cash in a bank account, or is it an accounting allocation of cost?",
        "Depreciation allocates the original cost of using an asset over its working lifespan.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, asset_name=asset_name)
    return finish("21_concept_of_depreciation_and_useful_life", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Straight-line (cost price / fixed installment) method of depreciation calculation."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cost = r.choice([120000, 180000, 240000, 300000])
    rate = r.choice([10, 15, 20])
    annual_dep = int(cost * (rate / 100))

    q_text = (
        f"**{biz}** owns store equipment with a cost price of **{rand_fmt(cost)}**. "
        f"Depreciation is written off at **{pct_fmt(rate)} per annum on the straight-line (cost price) method**. "
        f"What is the annual depreciation expense, and how much total depreciation will be accumulated after 3 full years?"
    )

    dep_3yr = annual_dep * 3
    options = [
        f"Annual depreciation is {rand_fmt(annual_dep)}; 3-year accumulated depreciation is {rand_fmt(dep_3yr)}",
        f"Annual depreciation is {rand_fmt(annual_dep)}; 3-year accumulated depreciation is {rand_fmt(annual_dep)}",
        f"Annual depreciation is {rand_fmt(int(annual_dep * 0.8))}; 3-year accumulated depreciation is {rand_fmt(dep_3yr)}",
        f"Annual depreciation is {rand_fmt(annual_dep * 2)}; 3-year accumulated depreciation is {rand_fmt(cost)}",
    ]
    ans_idx = 0

    worked = (
        f"**Straight-Line Depreciation Calculation ({biz})**\n\n"
        f"1. **Formula**: `Annual Depreciation = Cost Price × Depreciation Rate`.\n"
        f"2. **Annual Depreciation**: `{rand_fmt(cost)} × {rate}% = {rand_fmt(annual_dep)} per annum`.\n"
        f"3. **Characteristics**: Under the straight-line method, depreciation remains **constant and identical** each year.\n"
        f"4. **3-Year Accumulated Depreciation**: `{rand_fmt(annual_dep)} × 3 years = {rand_fmt(dep_3yr)}`."
    )

    hints = make_hints(
        "On the straight-line method, calculate the percentage directly on the original Cost Price.",
        "Annual depreciation remains the same fixed amount each year.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, dep_rate_pct=rate, asset_name="Equipment")
    return finish("22_straight_line_cost_price_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Diminishing balance (reducing balance / carrying value) method of depreciation calculation."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cost = r.choice([200000, 250000, 300000, 400000])
    acc_dep_prev = r.choice([50000, 60000, 80000, 100000])
    rate = r.choice([15, 20])
    carrying_val = cost - acc_dep_prev
    dep_curr = int(carrying_val * (rate / 100))
    new_carrying_val = carrying_val - dep_curr

    q_text = (
        f"The Fixed Asset Register of **{biz}** reveals the following data for Vehicles on the final day of the financial year:\n"
        f"- Cost price: **{rand_fmt(cost)}**\n"
        f"- Accumulated depreciation at start of year: **{rand_fmt(acc_dep_prev)}**\n"
        f"Depreciation is calculated at **{pct_fmt(rate)} per annum on the diminishing balance method**. "
        f"What is the depreciation expense for the current year, and what is the new carrying value at year-end?"
    )

    options = [
        f"Current depreciation is {rand_fmt(dep_curr)}; Year-end carrying value is {rand_fmt(new_carrying_val)}",
        f"Current depreciation is {rand_fmt(int(cost * (rate / 100)))}; Year-end carrying value is {rand_fmt(cost - int(cost * (rate / 100)))}",
        f"Current depreciation is {rand_fmt(dep_curr)}; Year-end carrying value is {rand_fmt(carrying_val)}",
        f"Current depreciation is {rand_fmt(int(cost * (rate / 100)))}; Year-end carrying value is {rand_fmt(new_carrying_val)}",
    ]
    ans_idx = 0

    worked = (
        f"**Diminishing Balance Depreciation Calculation ({biz})**\n\n"
        f"1. **Carrying Value at Start of Year**: `Cost ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(acc_dep_prev)}) = {rand_fmt(carrying_val)}`.\n"
        f"2. **Depreciation for Current Year**: `Carrying Value ({rand_fmt(carrying_val)}) × {rate}% = {rand_fmt(dep_curr)}`.\n"
        f"3. **Year-End Carrying Value**: `Previous Carrying Value ({rand_fmt(carrying_val)}) - Current Depreciation ({rand_fmt(dep_curr)}) = {rand_fmt(new_carrying_val)}`\n"
        f"   (or Cost {rand_fmt(cost)} - Total Accumulated Depreciation {rand_fmt(acc_dep_prev + dep_curr)} = {rand_fmt(new_carrying_val)})."
    )

    hints = make_hints(
        "Under the diminishing balance method, always subtract accumulated depreciation from cost before applying the percentage.",
        "Calculate rate on carrying value (book value), never on original cost.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, dep_rate_pct=rate, asset_name="Vehicles")
    return finish("23_diminishing_balance_carrying_value_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Pro-rata depreciation calculation for assets acquired during the financial year."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cost = r.choice([120000, 160000, 200000])
    rate = r.choice([15, 20])
    months = r.choice([3, 6, 9])
    pro_rata_dep = int(cost * (rate / 100) * (months / 12))
    annual_dep = int(cost * (rate / 100))

    q_text = (
        f"On 1 September (exactly **{months} months** before the financial year-end of 28 February), **{biz}** purchased "
        f"a new delivery vehicle for **{rand_fmt(cost)}**. "
        f"Depreciation is written off at **{pct_fmt(rate)} per annum on cost**. "
        f"What is the pro-rata depreciation expense for the current financial year?"
    )

    options = [
        f"Pro-rata depreciation is {rand_fmt(pro_rata_dep)} ({months}/12 of annual depreciation)",
        f"Pro-rata depreciation is {rand_fmt(annual_dep)} (full annual depreciation)",
        f"Pro-rata depreciation is {rand_fmt(pro_rata_dep * 2)} (half-year convention)",
        f"Pro-rata depreciation is {rand_fmt(int(cost * (months / 12)))} (amortized cost)",
    ]
    ans_idx = 0

    worked = (
        f"**Pro-Rata Depreciation Calculation ({biz})**\n\n"
        f"1. **Annual Depreciation Equivalent**: `{rand_fmt(cost)} × {rate}% = {rand_fmt(annual_dep)} per annum`.\n"
        f"2. **Period of Ownership**: The asset was owned and operated for **{months} months** during the financial year.\n"
        f"3. **Pro-Rata Depreciation**: `{rand_fmt(cost)} × {rate}% × ({months} ÷ 12) = {rand_fmt(pro_rata_dep)}`."
    )

    hints = make_hints(
        "When an asset is purchased during the financial year, only charge depreciation for the number of months it was used.",
        "Multiply annual depreciation by (months owned / 12).",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, dep_rate_pct=rate, asset_name="Delivery vehicle")
    return finish("24_pro_rata_depreciation_mid_year_acquisition", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Year-end General Journal entry for depreciation: Debit Depreciation, Credit Accumulated Depreciation on Asset."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, _ = pick(r, DEPRECIABLE_ASSETS)
    dep_amt = r.choice([18500, 24000, 32500, 45000])

    q_text = (
        f"The calculated depreciation for the financial year on {asset_name.lower()} of **{biz}** is **{rand_fmt(dep_amt)}**. "
        f"Which General Journal entry correctly records this year-end adjustment?"
    )

    options = [
        f"Debit Depreciation {rand_fmt(dep_amt)}, Credit Accumulated Depreciation on {cat} {rand_fmt(dep_amt)} (Depreciation provided for the year)",
        f"Debit Accumulated Depreciation on {cat} {rand_fmt(dep_amt)}, Credit Depreciation {rand_fmt(dep_amt)} (Depreciation provided for the year)",
        f"Debit {cat} {rand_fmt(dep_amt)}, Credit Depreciation {rand_fmt(dep_amt)} (Asset reduction)",
        f"Debit Depreciation {rand_fmt(dep_amt)}, Credit Bank {rand_fmt(dep_amt)} (Cash paid for depreciation)",
    ]
    ans_idx = 0

    worked = (
        f"**Depreciation General Journal Entry ({biz})**\n\n"
        f"1. **Debit Entry**: **Depreciation** `{rand_fmt(dep_amt)}`.\n"
        f"   - Depreciation is an operating expense account that is debited to reduce the reported Net Profit in the Income Statement.\n"
        f"2. **Credit Entry**: **Accumulated Depreciation on {cat}** `{rand_fmt(dep_amt)}`.\n"
        f"   - Accumulated Depreciation is a negative asset (contra-asset) account credited on the Balance Sheet to record the cumulative wear and tear, "
        f"preserving the original cost price intact in the {cat} asset account."
    )

    hints = make_hints(
        "Depreciation is an operating expense (debit). Where does the contra credit go?",
        "Credit Accumulated Depreciation on the asset to preserve the historical cost in the asset account.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=dep_amt * 5, dep_rate_pct=20, asset_name=cat)
    return finish("25_year_end_depreciation_journal_entry", q_text, options, ans_idx, worked, hints, d_spec)


BUILDERS_01_25: Dict[str, Any] = {
    "01_financial_period_and_temporary_accounts": arch_01,
    "02_nine_step_closing_transfer_sequence": arch_02,
    "03_closing_debtors_allowances_into_sales": arch_03,
    "04_closing_sales_into_trading_account": arch_04,
    "05_closing_cost_of_sales_into_trading_account": arch_05,
    "06_balancing_trading_account_gross_profit": arch_06,
    "07_closing_operating_incomes_into_profit_and_loss": arch_07,
    "08_closing_operating_expenses_into_profit_and_loss": arch_08,
    "09_balancing_profit_and_loss_net_profit": arch_09,
    "10_closing_drawings_into_capital_account": arch_10,
    "11_accrual_principle_and_matching_concept": arch_11,
    "12_accrued_expenses_payable_adjustments": arch_12,
    "13_prepaid_expenses_paid_in_advance": arch_13,
    "14_accrued_income_receivable_adjustments": arch_14,
    "15_deferred_income_received_in_advance": arch_15,
    "16_calculating_monthly_rate_from_unadjusted_tb": arch_16,
    "17_reversal_entries_day_one_new_year": arch_17,
    "18_accounting_equation_expense_adjustments": arch_18,
    "19_accounting_equation_income_adjustments": arch_19,
    "20_distinction_current_assets_vs_current_liabilities_adjustments": arch_20,
    "21_concept_of_depreciation_and_useful_life": arch_21,
    "22_straight_line_cost_price_depreciation": arch_22,
    "23_diminishing_balance_carrying_value_depreciation": arch_23,
    "24_pro_rata_depreciation_mid_year_acquisition": arch_24,
    "25_year_end_depreciation_journal_entry": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

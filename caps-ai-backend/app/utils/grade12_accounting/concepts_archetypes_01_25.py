"""Grade 12 Accounting Term 1 Topic 1: Basic concepts of accounting — Archetypes 01 to 25.

Subskills:
01: 01_accrued_expenses_definition_and_classification
02: 02_accrued_income_definition_and_classification
03: 03_prepaid_expenses_definition_and_classification
04: 04_deferred_income_definition_and_classification
05: 05_bad_debts_vs_bad_debts_recovered_distinction
06: 06_provision_for_bad_debts_adjustment_income_vs_expense
07: 07_cost_of_sales_and_markup_percentage_calculation
08: 08_margin_percentage_vs_markup_percentage_distinction
09: 09_gross_profit_vs_operating_profit_vs_net_profit
10: 10_trading_stock_deficit_vs_surplus_identification
11: 11_consumable_stores_on_hand_classification
12: 12_bank_overdraft_vs_favourable_bank_classification
13: 13_non_current_assets_tangible_and_financial_classification
14: 14_current_assets_three_pillars_inventories_receivables_cash
15: 15_non_current_liabilities_vs_current_liabilities_classification
16: 16_accounting_equation_fundamental_formula_balance
17: 17_rules_of_debit_and_credit_assets
18: 18_rules_of_debit_and_credit_liabilities
19: 19_rules_of_debit_and_credit_equity_and_drawings
20: 20_rules_of_debit_and_credit_nominal_income_and_expenses
21: 21_transaction_analysis_cash_purchase_merchandise
22: 22_transaction_analysis_credit_purchase_merchandise
23: 23_transaction_analysis_cash_sale_with_cost_of_sales
24: 24_transaction_analysis_credit_sale_with_cost_of_sales
25: 25_transaction_analysis_payment_to_creditor_with_discount
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade12_accounting.concepts_common import (
    COMPANY_NAMES,
    build_accounting_equation_scales_svg,
    build_debit_credit_matrix_svg,
    build_gaap_governance_pyramid_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    shuffle_options,
)

# =====================================================================
# ARCHETYPES 01–15: DEFINITIONS, CLASSIFICATIONS & ADJUSTMENTS
# =====================================================================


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


def arch_01(seed: int | None = None) -> Dict[str, Any]:
    """01_accrued_expenses_definition_and_classification."""
    r = random.Random(seed)
    sub = "01_accrued_expenses_definition_and_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amount = r.choice([4500, 6000, 7500, 9200])
    expense_name = r.choice(["Audit fees", "Water and electricity", "Telephone expense", "Interest on loan"])

    q = (
        f"At the financial year-end of {comp} ({city}), {expense_name} of {rand_fmt(amount)} was still owing "
        "and had not yet been recorded. "
        "Which of the following correctly defines an **Accrued Expense (Expense Payable)** and specifies its "
        "balance sheet classification and income statement adjustment?"
    )
    correct = (
        f"An expense incurred during the current financial year that remains unpaid at year-end; "
        f"classified as a Current Liability (Trade and other payables), and added to {expense_name} in the Income Statement."
    )
    wrongs = [
        f"An expense paid in advance for the following financial year; classified as a Current Asset, and deducted from {expense_name}.",
        "An irrecoverable loss written off directly against retained earnings; classified as an Equity reserve.",
        f"A non-current liability owing to SARS that will take longer than 12 months to settle; omitted from the Income Statement.",
        f"An operating income earned but not yet received; classified as a Current Asset (Trade and other receivables).",
        f"A financing cash inflow that is added to Bank and credited directly to {expense_name}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Statement Component", "Classification", "Accounting Treatment"],
        [
            ["Income Statement", f"{expense_name} (Operating Expense)", f"**Add {rand_fmt(amount)}** (Matching principle)"],
            ["Balance Sheet", "Trade and other payables (Note 9)", f"**Current Liability: {rand_fmt(amount)}**"],
        ],
    )
    worked = (
        f"**Accrued Expense Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Definition:** An expense belonging to the current financial year that has been incurred but not yet settled.\n"
        f"- **Matching Principle:** Expenses incurred must be matched against revenues of the same period. "
        f"Hence, {rand_fmt(amount)} is added to {expense_name}.\n"
        f"- **Balance Sheet Position:** It represents a short-term debt owing within 12 months -> **Current Liability**."
    )
    hints = make_hints(
        "Does owing money at year-end create an asset or a liability?",
        "An accrued expense is still owing, so it is a Current Liability (Payables).",
        f"Current Liability (Trade and other payables); added to {expense_name} in Income Statement.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_02(seed: int | None = None) -> Dict[str, Any]:
    """02_accrued_income_definition_and_classification."""
    r = random.Random(seed)
    sub = "02_accrued_income_definition_and_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amount = r.choice([3800, 5200, 6800, 8400])
    income_name = r.choice(["Rent income", "Interest on fixed deposit", "Commission income"])

    q = (
        f"At year-end, {comp} has earned {income_name} of {rand_fmt(amount)} that has not yet been received in cash. "
        "Which of the following correctly defines **Accrued Income (Income Receivable)** and states its "
        "classification in the Statement of Financial Position?"
    )
    correct = (
        f"Income earned in the current financial year that has not yet been received; "
        f"classified as a Current Asset under Trade and other receivables (Note 6), and added to {income_name} in the Income Statement."
    )
    wrongs = [
        f"Income received in advance for the next financial year; classified as a Current Liability under Trade and other payables.",
        f"A non-operating expense that is deducted from {income_name} in the Income Statement.",
        "A contingent asset that cannot be recognized in the ledger until physical cash is deposited.",
        "A non-current financial asset maturing in more than 12 months; classified under Financial Assets.",
        f"A direct deduction from Bank and Debtors Control of {rand_fmt(amount)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Financial Statement", "Category", "Effect"],
        [
            ["Income Statement", f"{income_name} (Operating Income)", f"**Add {rand_fmt(amount)}** (Accrual basis)"],
            ["Balance Sheet", "Trade and other receivables (Note 6)", f"**Current Asset: {rand_fmt(amount)}**"],
        ],
    )
    worked = (
        f"**Accrued Income Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Definition:** Revenue earned by providing goods or services during the current period, but not yet collected.\n"
        f"- **Balance Sheet:** The tenant/debtor owes this money to {comp}, creating a short-term economic resource -> **Current Asset**.\n"
        f"- **Income Statement:** Accrued income of {rand_fmt(amount)} is added to {income_name} to reflect total revenue earned."
    )
    hints = make_hints(
        "If someone owes your business money for rent earned, is that an asset or liability?",
        "Money owed to the business is a receivable (Current Asset).",
        "Current Asset (Trade and other receivables); added to Income.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_03(seed: int | None = None) -> Dict[str, Any]:
    """03_prepaid_expenses_definition_and_classification."""
    r = random.Random(seed)
    sub = "03_prepaid_expenses_definition_and_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amount = r.choice([3200, 4800, 6400, 7500])
    expense_name = r.choice(["Insurance premium", "Municipal rates", "Advertising campaign", "Office rent"])

    q = (
        f"{comp} paid {expense_name} during the year, but {rand_fmt(amount)} of this payment relates to the next financial year. "
        "Which statement correctly defines a **Prepaid Expense** and explains its year-end accounting treatment?"
    )
    correct = (
        f"An expense paid in advance during the current period that relates to a future financial year; "
        f"classified as a Current Asset (Trade and other receivables), and deducted from {expense_name} in the Income Statement."
    )
    wrongs = [
        f"An expense owing at year-end; classified as a Current Liability, and added to {expense_name}.",
        f"An irrecoverable loss that must be capitalized into Tangible Fixed Assets.",
        f"A cash inflow received from an insurance claim; credited directly to Bank.",
        f"A non-current liability that will take longer than 365 days to clear.",
        f"A direct addition to Retained Income of {rand_fmt(amount)} on the Balance Sheet.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Statement", "Line Item", "Year-End Treatment"],
        [
            ["Income Statement", f"{expense_name}", f"**Deduct {rand_fmt(amount)}** (Only current year expense recognized)"],
            ["Balance Sheet", "Trade and other receivables (Note 6)", f"**Current Asset: {rand_fmt(amount)}** (Future economic benefit)"],
        ],
    )
    worked = (
        f"**Prepaid Expense Accounting for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Matching Principle:** The Income Statement must only record expenses incurred for the 12 months under review.\n"
        f"- The advance payment of {rand_fmt(amount)} is **deducted from {expense_name}**.\n"
        f"- Because {comp} has already paid for a future service, it owns a valid claim/benefit -> **Current Asset**."
    )
    hints = make_hints(
        "If you have paid your rent ahead of time, do you have a right to occupy the premises?",
        "Paying ahead creates a benefit (Current Asset); deduct from current expenses.",
        f"Current Asset (Trade and other receivables); deducted from {expense_name}.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_04(seed: int | None = None) -> Dict[str, Any]:
    """04_deferred_income_definition_and_classification."""
    r = random.Random(seed)
    sub = "04_deferred_income_definition_and_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amount = r.choice([5000, 7500, 9000, 12000])
    income_name = r.choice(["Rent income", "Commission received", "Consulting fee income"])

    q = (
        f"During the year, {comp} received {rand_fmt(amount)} for {income_name} that applies to the first two months "
        "of the following financial year. "
        "Which statement correctly defines **Deferred Income (Income Received in Advance)** and specifies its "
        "balance sheet classification and income statement adjustment?"
    )
    correct = (
        f"Income collected in the current year that has not yet been earned; "
        f"classified as a Current Liability (Trade and other payables), and deducted from {income_name} in the Income Statement."
    )
    wrongs = [
        f"Income earned but uncollected; classified as a Current Asset, and added to {income_name}.",
        f"A permanent capital gain credited directly to Share Premium / Stated Capital.",
        f"A bad debt recovery that is debited to Debtors Control.",
        f"A non-current asset that is depreciated over its useful life.",
        f"A cash outflow paid to suppliers; deducted from Bank.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Financial Statement", "Account / Note", "Adjustment"],
        [
            ["Income Statement", f"{income_name}", f"**Deduct {rand_fmt(amount)}** (Not yet earned)"],
            ["Balance Sheet", "Trade and other payables (Note 9)", f"**Current Liability: {rand_fmt(amount)}** (Obligation to provide service)"],
        ],
    )
    worked = (
        f"**Deferred Income Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Definition:** Cash received before goods or services have been delivered to the customer.\n"
        f"- **Matching / Accrual Concept:** Only income earned in the current 12-month period belongs in the Income Statement. "
        f"Thus, {rand_fmt(amount)} is deducted from {income_name}.\n"
        f"- **Liability Rationale:** {comp} owes the customer the service or a refund -> **Current Liability**."
    )
    hints = make_hints(
        "If you receive money for work you haven't done yet, do you have an obligation to do it?",
        "An obligation to provide future service is a Current Liability (Payables).",
        "Current Liability (Trade and other payables); deducted from Income.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_05(seed: int | None = None) -> Dict[str, Any]:
    """05_bad_debts_vs_bad_debts_recovered_distinction."""
    r = random.Random(seed)
    sub = "05_bad_debts_vs_bad_debts_recovered_distinction"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    bad_debt = r.choice([3500, 4800, 6200])
    recovered = r.choice([1200, 1800, 2400])

    q = (
        f"During the audit of {comp}, the accountant wrote off an irrecoverable account of {rand_fmt(bad_debt)} as Bad Debts, "
        f"and received an unexpected cash payment of {rand_fmt(recovered)} from a former debtor whose debt was written off last year. "
        "How are **Bad Debts** and **Bad Debts Recovered** classified in the Income Statement?"
    )
    correct = (
        f"Bad Debts ({rand_fmt(bad_debt)}) is classified as an Operating Expense (reducing profit), "
        f"while Bad Debts Recovered ({rand_fmt(recovered)}) is classified as Other Operating Income (increasing profit)."
    )
    wrongs = [
        f"Both items are netted off against each other as a single net expense of {rand_fmt(bad_debt - recovered)} in Operating Expenses.",
        f"Bad Debts is a Current Asset, while Bad Debts Recovered is a Current Liability.",
        f"Bad Debts Recovered is credited directly to the debtor's personal ledger account to reopen it.",
        f"Both items are excluded from the Income Statement and adjusted directly in the Cash Flow Statement.",
        f"Bad Debts is an operating income, while Bad Debts Recovered is a finance cost.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account", "Nature", "Income Statement Section", "Effect on Profit"],
        [
            ["Bad Debts", "Irrecoverable debtor write-off", "Operating Expenses", f"−{rand_fmt(bad_debt)} (Reduces profit)"],
            ["Bad Debts Recovered", "Unexpected recovery of prior write-off", "Other Operating Income", f"+{rand_fmt(recovered)} (Increases profit)"],
        ],
    )
    worked = (
        f"**Bad Debts vs Bad Debts Recovered for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Bad Debts ({rand_fmt(bad_debt)}):** Debtors who cannot pay -> Operating Expense.\n"
        f"2. **Bad Debts Recovered ({rand_fmt(recovered)}):** Cash received on debts previously written off. "
        "Because the debtor's account was closed, this is recognized as **Other Operating Income**.\n"
        "- They must never be netted off; each must be disclosed separately."
    )
    hints = make_hints(
        "Is bad debt written off an expense or income?",
        "Bad debt written off is an Operating Expense; recovering it later is Other Operating Income.",
        "Bad Debts = Operating Expense; Bad Debts Recovered = Other Operating Income.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_06(seed: int | None = None) -> Dict[str, Any]:
    """06_provision_for_bad_debts_adjustment_income_vs_expense."""
    r = random.Random(seed)
    sub = "06_provision_for_bad_debts_adjustment_income_vs_expense"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    old_prov = r.choice([14000, 18000, 22000])
    is_increase = pick(r, [True, False])
    if is_increase:
        diff = r.choice([2000, 3500, 5000])
        new_prov = old_prov + diff
        status = "INCREASE"
        acct_type = "Operating Expense (reducing profit)"
    else:
        diff = r.choice([1500, 2500, 4000])
        new_prov = old_prov - diff
        status = "DECREASE"
        acct_type = "Other Operating Income (increasing profit)"

    q = (
        f"At {comp}, the Provision for Bad Debts account reflects a balance of {rand_fmt(old_prov)} on 1 March. "
        f"At year-end on 28 February, the required provision is recalculated at {rand_fmt(new_prov)}. "
        "How is the resulting Provision for Bad Debts Adjustment of "
        f"{rand_fmt(diff)} ({status}) treated in the Income Statement?"
    )
    ans_str = rand_fmt(diff)
    correct = f"{status} of {ans_str}: Treated as an {acct_type}."
    opp_type = "Other Operating Income" if is_increase else "Operating Expense"
    wrongs = [
        f"{status} of {ans_str}: Treated as an {opp_type}.",
        f"Treated as a direct deduction from Stated Capital of {ans_str}.",
        f"Recorded as a Non-Current Liability of {rand_fmt(new_prov)} on the Balance Sheet.",
        f"Subtracted directly from Bank in the Cash Receipts Journal.",
        f"Exempt from Income Statement disclosure under IFRS rules.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Provision Balance", "Amount", "Analysis"],
        [
            ["Existing Provision (Prior Year)", rand_fmt(old_prov), "Current credit balance in ledger"],
            ["New Required Provision (Current Year)", rand_fmt(new_prov), "Target provision based on aged debtors"],
            ["Adjustment Required", ans_str, f"**{status}** -> {acct_type}"],
        ],
    )
    worked = (
        f"**Provision for Bad Debts Adjustment for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Old provision: {rand_fmt(old_prov)} | New provision: {rand_fmt(new_prov)}.\n"
        f"- Change: {rand_fmt(diff)} ({status}).\n"
        "- **Rules:**\n"
        "  • **Increase in Provision:** The risk of defaults has risen -> **Operating Expense**.\n"
        "  • **Decrease in Provision:** The risk of defaults has fallen -> **Other Operating Income**."
    )
    hints = make_hints(
        f"Did the required provision increase or decrease from {rand_fmt(old_prov)} to {rand_fmt(new_prov)}?",
        "An increase in provision is an expense; a decrease in provision is an income.",
        f"{status} of {ans_str} -> {acct_type}.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_07(seed: int | None = None) -> Dict[str, Any]:
    """07_cost_of_sales_and_markup_percentage_calculation."""
    r = random.Random(seed)
    sub = "07_cost_of_sales_and_markup_percentage_calculation"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    cos = r.choice([200000, 300000, 400000, 500000])
    markup_pct = r.choice([25, 40, 50, 60, 75])
    gross_profit = int(cos * markup_pct / 100)
    sales = cos + gross_profit

    q = (
        f"{comp} recorded total Sales of {rand_fmt(sales)} during the financial year. "
        f"The business applies a fixed mark-up of {markup_pct}% on cost on all merchandise sold. "
        "Calculate the **Cost of Sales** for the year."
    )
    ans_str = rand_fmt(cos)
    wrongs = [
        rand_fmt(int(sales * (1 - markup_pct / 100))),
        rand_fmt(gross_profit),
        rand_fmt(sales - 50000),
        rand_fmt(int(sales * 0.8)),
        rand_fmt(cos + 40000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Component", "Percentage of Cost", "Calculation", "Amount"],
        [
            ["Cost of Sales", "100%", f"{rand_fmt(sales)} × 100 ÷ {100 + markup_pct}", ans_str],
            ["Gross Profit", f"{markup_pct}%", f"{ans_str} × {markup_pct}%", rand_fmt(gross_profit)],
            ["Total Sales", f"{100 + markup_pct}%", "--", rand_fmt(sales)],
        ],
    )
    worked = (
        f"**Cost of Sales Calculation for {comp}:**\n\n"
        f"{table}\n\n"
        f"Formula: Cost of Sales = Sales × 100 ÷ (100 + Markup %)\n"
        f"= {rand_fmt(sales)} × 100 ÷ {100 + markup_pct} = **{ans_str}**.\n"
        "- Note: Multiplying Sales by (100% − Markup %) is a common misconception and produces an incorrect answer."
    )
    hints = make_hints(
        f"If markup on cost is {markup_pct}%, then Sales represents {100 + markup_pct}%.",
        f"Evaluate Cost of Sales carefully and verify the Rand or percentage value.",
        f"Evaluate Cost of Sales carefully and verify the Rand or percentage value.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=sales, equity=cos, liabilities=gross_profit)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_08(seed: int | None = None) -> Dict[str, Any]:
    """08_margin_percentage_vs_markup_percentage_distinction."""
    r = random.Random(seed)
    sub = "08_margin_percentage_vs_markup_percentage_distinction"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    cos = 400000
    sales = 600000
    gp = sales - cos  # 200000

    markup_pct = (gp / cos) * 100  # 50%
    margin_pct = (gp / sales) * 100  # 33.33%

    q = (
        f"{comp} achieves Sales of {rand_fmt(sales)} with a Cost of Sales of {rand_fmt(cos)} (Gross Profit {rand_fmt(gp)}). "
        "Which of the following correctly distinguishes the **Mark-up Percentage** from the **Gross Margin Percentage** for this business?"
    )
    ans_str = (
        f"Mark-up on Cost: {markup_pct:.1f}% | Gross Margin on Sales: {margin_pct:.1f}%".replace(".", ",")
    )
    wrongs = [
        f"Mark-up on Cost: {margin_pct:.1f}% | Gross Margin on Sales: {markup_pct:.1f}%".replace(".", ","),
        f"Mark-up on Cost: 50,0% | Gross Margin on Sales: 50,0%",
        f"Mark-up on Cost: 25,0% | Gross Margin on Sales: 75,0%",
        f"Mark-up on Cost: {markup_pct + 10:.1f}% | Gross Margin on Sales: {margin_pct - 5:.1f}%".replace(".", ","),
        f"Mark-up on Cost: 100,0% | Gross Margin on Sales: 0,0%",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Ratio Metric", "Base / Denominator", "Formula", "Calculation", "Percentage"],
        [
            ["Mark-up %", "Cost of Sales", "(Gross Profit ÷ Cost of Sales) × 100", f"({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100", f"{markup_pct:.1f}%".replace(".", ",")],
            ["Gross Margin %", "Sales Turnover", "(Gross Profit ÷ Sales) × 100", f"({rand_fmt(gp)} ÷ {rand_fmt(sales)}) × 100", f"{margin_pct:.1f}%".replace(".", ",")],
        ],
    )
    worked = (
        f"**Markup vs Margin Distinction for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Mark-up on Cost:** Measures profit relative to purchase cost = {rand_fmt(gp)} ÷ {rand_fmt(cos)} × 100 = **{markup_pct:.1f}%**.\n"
        f"2. **Gross Margin:** Measures profit as a share of retail revenue = {rand_fmt(gp)} ÷ {rand_fmt(sales)} × 100 = **{margin_pct:.1f}%**."
    )
    hints = make_hints(
        "Markup is calculated on Cost of Sales; Margin is calculated on Sales.",
        f"Markup = Gross Profit / Cost of Sales; Margin = Gross Profit / Sales.",
        f"{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=sales, equity=cos, liabilities=gp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_09(seed: int | None = None) -> Dict[str, Any]:
    """09_gross_profit_vs_operating_profit_vs_net_profit."""
    r = random.Random(seed)
    sub = "09_gross_profit_vs_operating_profit_vs_net_profit"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    gp = 500000
    other_income = 40000
    op_expenses = 220000
    op_profit = gp + other_income - op_expenses  # 320000
    interest_inc = 15000
    interest_exp = 35000
    net_profit = op_profit + interest_inc - interest_exp  # 300000

    q = (
        f"The income statement figures for {comp} show:\n"
        f"• Gross Profit: {rand_fmt(gp)} | Other Operating Income: {rand_fmt(other_income)}\n"
        f"• Operating Expenses: {rand_fmt(op_expenses)}\n"
        f"• Interest Income: {rand_fmt(interest_inc)} | Interest Expense (Finance costs): {rand_fmt(interest_exp)}\n"
        "Calculate (1) the **Operating Profit** and (2) the **Net Profit before Tax**."
    )
    ans_str = f"Operating Profit: {rand_fmt(op_profit)} | Net Profit: {rand_fmt(net_profit)}"
    wrongs = [
        f"Operating Profit: {rand_fmt(gp - op_expenses)} | Net Profit: {rand_fmt(net_profit)}",
        f"Operating Profit: {rand_fmt(net_profit)} | Net Profit: {rand_fmt(op_profit)}",
        f"Operating Profit: {rand_fmt(op_profit + 20000)} | Net Profit: {rand_fmt(net_profit - 15000)}",
        f"Operating Profit: {rand_fmt(gp + other_income)} | Net Profit: {rand_fmt(gp - op_expenses)}",
        f"Operating Profit: {rand_fmt(op_profit)} | Net Profit: {rand_fmt(op_profit + interest_inc)}",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Profit Tier", "Calculation Steps", "Amount"],
        [
            ["Gross Profit", "Given trading margin", rand_fmt(gp)],
            ["Other Operating Income", "Add other revenue", f"+{rand_fmt(other_income)}"],
            ["Gross Operating Income", "Subtotal", rand_fmt(gp + other_income)],
            ["Operating Expenses", "Deduct trading overheads", f"({rand_fmt(op_expenses)})"],
            ["**Operating Profit**", "Trading performance from core operations", f"**{rand_fmt(op_profit)}**"],
            ["Interest Income", "Add finance income", f"+{rand_fmt(interest_inc)}"],
            ["Interest Expense", "Deduct finance costs", f"({rand_fmt(interest_exp)})"],
            ["**Net Profit before Tax**", "Final bottom line profit", f"**{rand_fmt(net_profit)}**"],
        ],
    )
    worked = (
        f"**Profit Tiers Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Operating Profit** = Gross Profit + Other Income − Operating Expenses = {rand_fmt(gp)} + {rand_fmt(other_income)} − {rand_fmt(op_expenses)} = **{rand_fmt(op_profit)}**.\n"
        f"2. **Net Profit before Tax** = Operating Profit + Interest Income − Interest Expense = {rand_fmt(op_profit)} + {rand_fmt(interest_inc)} − {rand_fmt(interest_exp)} = **{rand_fmt(net_profit)}**."
    )
    hints = make_hints(
        "Operating Profit = Gross Profit + Other Income − Operating Expenses.",
        "Net Profit = Operating Profit + Interest Income − Interest Expense.",
        f"{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=gp, equity=op_profit, liabilities=net_profit)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_10(seed: int | None = None) -> Dict[str, Any]:
    """10_trading_stock_deficit_vs_surplus_identification."""
    r = random.Random(seed)
    sub = "10_trading_stock_deficit_vs_surplus_identification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    book_val = r.choice([80000, 100000, 120000])
    diff = r.choice([3500, 4800, 6000])
    is_deficit = pick(r, [True, False])

    if is_deficit:
        count_val = book_val - diff
        term = "Trading Stock Deficit"
        cls = "Operating Expense in the Income Statement"
    else:
        count_val = book_val + diff
        term = "Trading Stock Surplus"
        cls = "Other Operating Income in the Income Statement"

    q = (
        f"In {comp}'s General Ledger, Trading Stock shows a balance of {rand_fmt(book_val)}. "
        f"The physical stock count conducted at year-end reflects actual stock on hand of {rand_fmt(count_val)}. "
        f"Identify the discrepancy ({rand_fmt(diff)}) as a Deficit or Surplus, and state its income statement classification."
    )
    ans_str = rand_fmt(diff)
    correct = f"{term} of {ans_str}; Classified as an {cls}."
    opp_term = "Trading Stock Surplus" if is_deficit else "Trading Stock Deficit"
    opp_cls = "Other Operating Income" if is_deficit else "Operating Expense"
    wrongs = [
        f"{opp_term} of {ans_str}; Classified as an {opp_cls}.",
        f"{term} of {ans_str}; Classified as a Current Liability under Trade Payables.",
        f"{opp_term} of {rand_fmt(count_val)}; Omitted from the Income Statement under GAAP.",
        f"{term} of {ans_str}; Deducted directly from Stated Capital in Equity.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory Record", "Amount", "Significance"],
        [
            ["General Ledger Book Value", rand_fmt(book_val), "Expected stock balance"],
            ["Physical Stock Count", rand_fmt(count_val), "Actual stock found on shelves"],
            ["Discrepancy", ans_str, f"**{term}** -> {cls}"],
        ],
    )
    worked = (
        f"**Stock Discrepancy Evaluation for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Book Balance: {rand_fmt(book_val)} | Physical Count: {rand_fmt(count_val)}.\n"
        f"- Difference: {ans_str}.\n"
        f"- **Verdict: {term}** because physical stock is {'less' if is_deficit else 'more'} than the ledger balance.\n"
        f"- Treated as an **{cls}**."
    )
    hints = make_hints(
        "Is the physical count higher or lower than the book balance?",
        "Count < Book is a Deficit (Expense); Count > Book is a Surplus (Income).",
        f"{correct}.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_11(seed: int | None = None) -> Dict[str, Any]:
    """11_consumable_stores_on_hand_classification."""
    r = random.Random(seed)
    sub = "11_consumable_stores_on_hand_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    total_bought = r.choice([25000, 32000, 40000])
    unused = r.choice([3500, 5000, 6500])
    consumed = total_bought - unused

    q = (
        f"During the year, {comp} purchased packing materials costing {rand_fmt(total_bought)}. "
        f"A count on the last day of the financial year revealed that {rand_fmt(unused)} of packing materials remained unused. "
        "How is **Consumable Stores on Hand** of "
        f"{rand_fmt(unused)} classified on the Balance Sheet, and what expense is recognized in the Income Statement?"
    )
    ans_str = rand_fmt(unused)
    correct = (
        f"Current Asset in Note 5 (Inventories) of {ans_str}; "
        f"Packing Materials expense in the Income Statement is reduced to {rand_fmt(consumed)}."
    )
    wrongs = [
        f"Current Liability in Note 9 (Trade Payables) of {ans_str}; Packing Materials expense is {rand_fmt(total_bought)}.",
        f"Non-Current Asset of {ans_str}; Packing Materials expense is increased to {rand_fmt(total_bought + unused)}.",
        f"Operating Expense in the Income Statement of {ans_str}; zero Balance Sheet impact.",
        f"Deducted directly from Debtors Control of {ans_str}; Packing Materials expense is {ans_str}.",
        f"Retained Income adjustment of {ans_str}; Packing materials are completely written off.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Statement / Note", "Item", "Calculation", "Amount"],
        [
            ["Income Statement", "Packing Materials Expense", f"{rand_fmt(total_bought)} − {ans_str}", rand_fmt(consumed)],
            ["Balance Sheet (Note 5)", "Consumable Stores on Hand", "Unused stock asset", ans_str],
        ],
    )
    worked = (
        f"**Consumable Stores on Hand Accounting for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Matching Principle:** The enterprise only consumed {rand_fmt(consumed)} worth of materials during the year.\n"
        f"- The unused stock of {ans_str} represents a store of future value owned by the business -> **Current Asset (Inventories Note 5)**.\n"
        f"- It must not be expensed until it is actually consumed."
    )
    hints = make_hints(
        "Does unused packing material represent an asset or an expense?",
        "Unused consumables are held as Current Assets under Note 5 (Inventories).",
        f"Current Asset (Inventories) of {ans_str}; expense is {rand_fmt(consumed)}.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_12(seed: int | None = None) -> Dict[str, Any]:
    """12_bank_overdraft_vs_favourable_bank_classification."""
    r = random.Random(seed)
    sub = "12_bank_overdraft_vs_favourable_bank_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    overdraft_amt = r.choice([45000, 65000, 85000, 120000])

    q = (
        f"At financial year-end, {comp}'s Bank account in the General Ledger reflects a **credit balance** of {rand_fmt(overdraft_amt)}. "
        "How is this balance classified in the financial statements?"
    )
    correct = (
        f"A Bank Overdraft classified as a **Current Liability** in the Statement of Financial Position (under Trade and other payables / cash overdraft)."
    )
    wrongs = [
        f"A favourable cash balance classified as a **Current Asset** under Cash and cash equivalents (Note 7).",
        f"A Non-Current Liability because the bank facility can be renewed indefinitely over several years.",
        f"An Operating Expense in the Income Statement that reduces gross profit by {rand_fmt(overdraft_amt)}.",
        f"A deduction from Trade and Other Receivables in Note 6.",
        f"A reduction of Stated Capital under Shareholders' Equity.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Bank Balance Status", "Ledger Side", "Accounting Meaning", "Balance Sheet Classification"],
        [
            ["Debit Balance", "Debit (Dr)", "Favourable bank balance (funds owned)", "**Current Asset** (Note 7 Cash equivalents)"],
            ["Credit Balance", "Credit (Cr)", "Overdrawn bank balance (funds owed)", "**Current Liability** (Short-term borrowing)"],
        ],
    )
    worked = (
        f"**Bank Overdraft Classification for {comp}:**\n\n"
        f"{table}\n\n"
        f"- The Bank account has a **credit balance of {rand_fmt(overdraft_amt)}**.\n"
        "- A credit balance means the business has withdrawn more money than deposited (negative cash balance).\n"
        "- This is a **Bank Overdraft**, which is a short-term debt repayable on demand -> **Current Liability**."
    )
    hints = make_hints(
        "Does a credit balance in the Bank account mean money in the bank or money owed to the bank?",
        "A credit balance in the Bank account is an overdraft (Current Liability).",
        "Current Liability (Bank Overdraft / Payables).",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_13(seed: int | None = None) -> Dict[str, Any]:
    """13_non_current_assets_tangible_and_financial_classification."""
    r = random.Random(seed)
    sub = "13_non_current_assets_tangible_and_financial_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"{comp} holds the following asset balances:\n"
        "• Commercial Land and Buildings\n"
        "• Delivery Fleet Vehicles\n"
        "• 24-Month Fixed Deposit with First National Bank\n"
        "• 30-Day Notice Deposit Account\n"
        "Which of these items are classified as **Non-Current Assets** in the Statement of Financial Position?"
    )
    correct = (
        "Land and Buildings, Vehicles (Tangible/Fixed Assets), and the 24-Month Fixed Deposit (Financial Asset), "
        "because their economic benefit spans longer than 12 months."
    )
    wrongs = [
        "Only Land and Buildings; all vehicles and fixed deposits are classified as Current Assets.",
        "All four items are classified as Non-Current Assets regardless of maturity dates.",
        "The 24-Month Fixed Deposit is an Operating Expense, while Land and Buildings are Current Assets.",
        "Only the 30-Day Notice Deposit is a Non-Current Asset because it earns daily compound interest.",
        "None of these; Non-Current Assets are restricted to goodwill and intellectual property.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Non-Current Assets Classification for {comp}:**\n\n"
        "- **Definition:** Assets intended for long-term use (longer than 12 months) that generate future earnings.\n"
        "- **Tangible Fixed Assets:** Land and Buildings, Delivery Vehicles, Equipment.\n"
        "- **Financial Assets:** Fixed Deposits maturing after more than 12 months.\n"
        "- **Excluded:** 30-Day Notice Account is highly liquid (< 12 months) -> **Current Asset (Cash & cash equivalents)**."
    )
    hints = make_hints(
        "Which assets will the business keep or hold for longer than one year?",
        "Tangible assets and deposits maturing > 12 months are Non-Current Assets.",
        "Land/Buildings, Vehicles, and 24-Month Fixed Deposit are Non-Current Assets.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_14(seed: int | None = None) -> Dict[str, Any]:
    """14_current_assets_three_pillars_inventories_receivables_cash."""
    r = random.Random(seed)
    sub = "14_current_assets_three_pillars_inventories_receivables_cash"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    inv = 180000
    rec = 145000
    cash = 45000
    total_ca = inv + rec + cash

    q = (
        f"In compiling the Balance Sheet for {comp}, the accountant calculates:\n"
        f"• Note 5 (Inventories): {rand_fmt(inv)}\n"
        f"• Note 6 (Trade and other receivables): {rand_fmt(rec)}\n"
        f"• Note 7 (Cash and cash equivalents): {rand_fmt(cash)}\n"
        "What is the total value of **Current Assets**, and what defines this section?"
    )
    ans_str = rand_fmt(total_ca)
    wrongs = [
        rand_fmt(inv + rec),
        rand_fmt(total_ca - cash),
        rand_fmt(total_ca + 25000),
        rand_fmt(total_ca - 30000),
        rand_fmt(inv + cash),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Note Number", "Current Asset Sub-Category", "Components", "Amount"],
        [
            ["Note 5", "Inventories", "Trading stock + Consumables on hand", rand_fmt(inv)],
            ["Note 6", "Trade & Other Receivables", "Debtors control + Accrued income + Prepaid expenses", rand_fmt(rec)],
            ["Note 7", "Cash & Cash Equivalents", "Bank + Petty cash + Cash float", rand_fmt(cash)],
            ["Total", "**Total Current Assets**", "Sum of Notes 5, 6 and 7", ans_str],
        ],
    )
    worked = (
        f"**Current Assets Three Pillars for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Total Current Assets = {rand_fmt(inv)} + {rand_fmt(rec)} + {rand_fmt(cash)} = **{ans_str}**.\n"
        "- **Definition:** Assets that are expected to be converted into cash, consumed, or settled within the normal "
        "operating cycle or within 12 months."
    )
    hints = make_hints(
        "Sum the three notes: Inventories + Receivables + Cash.",
        f"{rand_fmt(inv)} + {rand_fmt(rec)} + {rand_fmt(cash)}.",
        f"Evaluate Total Current Assets carefully and verify the Rand or percentage value.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=total_ca, equity=rec + cash, liabilities=inv)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_15(seed: int | None = None) -> Dict[str, Any]:
    """15_non_current_liabilities_vs_current_liabilities_classification."""
    r = random.Random(seed)
    sub = "15_non_current_liabilities_vs_current_liabilities_classification"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    total_loan = 300000
    short_term_portion = 60000
    long_term_portion = total_loan - short_term_portion

    q = (
        f"{comp} has an outstanding mortgage loan of {rand_fmt(total_loan)} from Standard Bank. "
        f"The loan agreement requires {rand_fmt(short_term_portion)} to be repaid over the next 12 months, "
        f"with the remaining balance of {rand_fmt(long_term_portion)} repayable in future years. "
        "How is this loan split on the Statement of Financial Position (Balance Sheet)?"
    )
    correct = (
        f"Non-Current Liabilities: {rand_fmt(long_term_portion)} (Long-term loan); "
        f"Current Liabilities: {rand_fmt(short_term_portion)} (Short-term portion of loan / Trade and other payables)."
    )
    wrongs = [
        f"The entire loan of {rand_fmt(total_loan)} is classified under Non-Current Liabilities.",
        f"The entire loan of {rand_fmt(total_loan)} is classified under Current Liabilities.",
        f"Non-Current Liabilities: {rand_fmt(short_term_portion)}; Current Liabilities: {rand_fmt(long_term_portion)}.",
        f"The {rand_fmt(short_term_portion)} is treated as an Operating Expense in the Income Statement.",
        f"The entire {rand_fmt(total_loan)} is deducted directly from Land and Buildings.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Loan Tranche", "Repayment Time Horizon", "Balance Sheet Section", "Amount"],
        [
            ["Long-Term Loan Balance", "Repayable after > 12 months", "**Non-Current Liabilities**", rand_fmt(long_term_portion)],
            ["Short-Term Loan Portion", "Repayable within the next 12 months", "**Current Liabilities**", rand_fmt(short_term_portion)],
            ["Total Loan Liability", "Full legal debt to Standard Bank", "--", rand_fmt(total_loan)],
        ],
    )
    worked = (
        f"**Loan Maturity Split for {comp}:**\n\n"
        f"{table}\n\n"
        f"- The portion payable within 12 months ({rand_fmt(short_term_portion)}) is a **Current Liability** "
        "(Short-term portion of loan).\n"
        f"- The portion payable after 12 months ({rand_fmt(long_term_portion)}) is a **Non-Current Liability**.\n"
        "- This split is mandatory to allow users to calculate true working capital and current liquidity ratios."
    )
    hints = make_hints(
        "Is debt due within 12 months current or non-current?",
        "Portion due within 12 months is Current; portion due after 12 months is Non-Current.",
        f"Non-Current: {rand_fmt(long_term_portion)}; Current: {rand_fmt(short_term_portion)}.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 16–25: ACCOUNTING EQUATION & TRANSACTION MECHANICS
# =====================================================================


def arch_16(seed: int | None = None) -> Dict[str, Any]:
    """16_accounting_equation_fundamental_formula_balance."""
    r = random.Random(seed)
    sub = "16_accounting_equation_fundamental_formula_balance"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    assets = r.choice([750000, 900000, 1200000, 1500000])
    liabilities = r.choice([250000, 320000, 450000, 550000])
    equity = assets - liabilities

    q = (
        f"At financial year-end, {comp}'s total assets are valued at {rand_fmt(assets)} and total liabilities "
        f"stand at {rand_fmt(liabilities)}. "
        "Calculate the **Owner's Equity / Net Worth** using the fundamental Accounting Equation ($A = O + L$)."
    )
    ans_str = rand_fmt(equity)
    wrongs = [
        rand_fmt(assets + liabilities),
        rand_fmt(liabilities),
        rand_fmt(equity + 50000),
        rand_fmt(equity - 40000),
        rand_fmt(assets),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Equation Term", "Variable", "Relationship Formula", "Amount"],
        [
            ["Total Assets", "A", "Given economic resources", rand_fmt(assets)],
            ["Total Liabilities", "L", "Given external claims", rand_fmt(liabilities)],
            ["Owner's Equity", "O", "O = A − L (Residual interest)", ans_str],
        ],
    )
    worked = (
        f"**Accounting Equation Solution for {comp}:**\n\n"
        f"{table}\n\n"
        "Formula: Assets (A) = Owner's Equity (O) + Liabilities (L)\n"
        f"Rearranging: Owner's Equity (O) = Assets (A) − Liabilities (L)\n"
        f"= {rand_fmt(assets)} − {rand_fmt(liabilities)} = **{ans_str}**."
    )
    hints = make_hints(
        "Subtract Total Liabilities from Total Assets.",
        f"{rand_fmt(assets)} − {rand_fmt(liabilities)}.",
        f"Evaluate Owner's Equity carefully and verify the Rand or percentage value.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=assets, equity=equity, liabilities=liabilities)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_17(seed: int | None = None) -> Dict[str, Any]:
    """17_rules_of_debit_and_credit_assets."""
    r = random.Random(seed)
    sub = "17_rules_of_debit_and_credit_assets"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"In the double-entry bookkeeping system of {comp}, which rule governs the debit and credit sides of **Asset** accounts?"
    )
    correct = (
        "Asset accounts INCREASE on the Debit (Dr) side and DECREASE on the Credit (Cr) side; "
        "their normal balance is a Debit balance."
    )
    wrongs = [
        "Asset accounts INCREASE on the Credit (Cr) side and DECREASE on the Debit (Dr) side; normal balance is Credit.",
        "Asset accounts increase and decrease exclusively on the Debit side without using the Credit side.",
        "Asset accounts have zero normal balance because they are closed off to Profit and Loss at year-end.",
        "Assets increase when expenses increase and decrease when revenue increases.",
        "Asset accounts follow the exact same debit/credit rules as Liability accounts.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Rules of Debit and Credit for Assets ({comp}):**\n\n"
        "- **General Ledger Rule for Assets:**\n"
        "  • **Debit (Dr):** + (Increases asset resources owned by the firm)\n"
        "  • **Credit (Cr):** − (Decreases asset resources, e.g. selling equipment or paying cash)\n"
        "- **Normal Balance:** Debit (Dr) balance."
    )
    hints = make_hints(
        "When money goes into your bank account, is Bank debited or credited?",
        "Bank (an asset) is debited when money comes in.",
        "Assets increase on Debit, decrease on Credit; normal balance is Debit.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_18(seed: int | None = None) -> Dict[str, Any]:
    """18_rules_of_debit_and_credit_liabilities."""
    r = random.Random(seed)
    sub = "18_rules_of_debit_and_credit_liabilities"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"How do the universal rules of Debit and Credit apply to **Liability** accounts at {comp}?"
    )
    correct = (
        "Liability accounts DECREASE on the Debit (Dr) side and INCREASE on the Credit (Cr) side; "
        "their normal balance is a Credit balance."
    )
    wrongs = [
        "Liability accounts increase on the Debit side and decrease on the Credit side; normal balance is Debit.",
        "Liabilities only have entries on the Debit side, while Assets only have entries on the Credit side.",
        "Liability accounts increase when the business pays off debts to creditors.",
        "Liabilities follow the exact same rules as Expenses and Drawings.",
        "Liability balances are credited to the Trading Account at month-end.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Rules of Debit and Credit for Liabilities ({comp}):**\n\n"
        "- **General Ledger Rule for Liabilities:**\n"
        "  • **Debit (Dr):** − (Decreases debt, e.g. paying a creditor or repaying a bank loan)\n"
        "  • **Credit (Cr):** + (Increases debt obligations, e.g. borrowing funds or buying stock on credit)\n"
        "- **Normal Balance:** Credit (Cr) balance."
    )
    hints = make_hints(
        "Does paying off a creditor debit or credit the creditor's account?",
        "Creditors Control is debited when you pay them (reducing the liability).",
        "Liabilities decrease on Debit, increase on Credit; normal balance is Credit.",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_19(seed: int | None = None) -> Dict[str, Any]:
    """19_rules_of_debit_and_credit_equity_and_drawings."""
    r = random.Random(seed)
    sub = "19_rules_of_debit_and_credit_equity_and_drawings"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"In recording transactions affecting Owner's Equity at {comp}, "
        "what are the debit and credit rules for **Capital Contributions** versus **Owner Drawings**?"
    )
    correct = (
        "Capital contributions INCREASE on the Credit (Cr) side (increasing equity), "
        "while Drawings INCREASE on the Debit (Dr) side (decreasing equity)."
    )
    wrongs = [
        "Both Capital and Drawings increase on the Credit side because both belong to equity.",
        "Capital increases on the Debit side, while Drawings increases on the Credit side.",
        "Drawings is credited to Sales, while Capital is debited to Trading Stock.",
        "Drawings has zero effect on owner equity until the business is liquidated.",
        "Capital is an operating expense, while Drawings is classified as operating income.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Equity and Drawings Mechanics for {comp}:**\n\n"
        "- **Capital (Equity Inflow):** Credit (Cr) side increases equity.\n"
        "- **Drawings (Equity Outflow):** Debit (Dr) side increases drawings, which reduces total owner equity.\n"
        "- Equation summary: $Equity = Capital + Profit − Drawings$."
    )
    hints = make_hints(
        "Does taking money out of the business (drawings) increase or decrease the owner's interest?",
        "Drawings decreases equity, so Drawings has a Debit balance.",
        "Capital increases on Credit; Drawings increases on Debit (reducing equity).",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_20(seed: int | None = None) -> Dict[str, Any]:
    """20_rules_of_debit_and_credit_nominal_income_and_expenses."""
    r = random.Random(seed)
    sub = "20_rules_of_debit_and_credit_nominal_income_and_expenses"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    q = (
        f"How do **Expenses** and **Income** affect profit and owner's equity in the General Ledger of {comp}?"
    )
    correct = (
        "Expenses increase on the Debit (Dr) side, reducing profit and owner equity; "
        "Income increases on the Credit (Cr) side, increasing profit and owner equity."
    )
    wrongs = [
        "Expenses increase on the Credit side, increasing profit; Income increases on the Debit side, decreasing profit.",
        "Both Expenses and Income increase on the Debit side because both are nominal accounts.",
        "Expenses increase on the Credit side, while Income is debited directly to the Bank account.",
        "Expenses increase owner equity, while Income decreases liabilities.",
        "Income accounts always have normal debit balances in the trial balance.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Nominal Accounts Debit & Credit Rules for {comp}:**\n\n"
        "- **Expenses (Costs incurred):** Debited (+), which decreases net profit -> decreases Owner's Equity.\n"
        "- **Income (Revenues earned):** Credited (+), which increases net profit -> increases Owner's Equity.\n"
        "- All nominal accounts are closed off at financial year-end to Trading Account and Profit and Loss Account."
    )
    hints = make_hints(
        "Do expenses increase or decrease profit?",
        "Expenses reduce profit (Debit); Income increases profit (Credit).",
        "Expenses increase on Debit (reduce equity); Income increases on Credit (increases equity).",
    )
    diag = build_debit_credit_matrix_svg(r, firm_name=comp)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_21(seed: int | None = None) -> Dict[str, Any]:
    """21_transaction_analysis_cash_purchase_merchandise."""
    r = random.Random(seed)
    sub = "21_transaction_analysis_cash_purchase_merchandise"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amt = r.choice([12000, 18500, 24000, 31500])

    q = (
        f"{comp} bought trading stock for {rand_fmt(amt)} cash and paid by EFT (assuming a favourable bank balance). "
        "Show the accounts debited and credited and the net effect on the Accounting Equation ($A = O + L$)."
    )
    correct = (
        f"Account Debited: Trading Stock | Account Credited: Bank | Assets: 0 | Equity: 0 | Liabilities: 0 "
        f"(Trading stock increases by {rand_fmt(amt)} and Bank decreases by {rand_fmt(amt)})."
    )
    wrongs = [
        f"Account Debited: Purchases | Account Credited: Bank | Assets: -{rand_fmt(amt)} | Equity: -{rand_fmt(amt)} | Liabilities: 0",
        f"Account Debited: Bank | Account Credited: Trading Stock | Assets: +{rand_fmt(amt)} | Equity: 0 | Liabilities: +{rand_fmt(amt)}",
        f"Account Debited: Cost of Sales | Account Credited: Bank | Assets: -{rand_fmt(amt)} | Equity: -{rand_fmt(amt)} | Liabilities: 0",
        f"Account Debited: Trading Stock | Account Credited: Creditors Control | Assets: +{rand_fmt(amt)} | Equity: 0 | Liabilities: +{rand_fmt(amt)}",
        f"Account Debited: Drawings | Account Credited: Bank | Assets: -{rand_fmt(amt)} | Equity: -{rand_fmt(amt)} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [["Trading Stock (+A)", "Bank (−A)", f"±{rand_fmt(amt)} (0)", "0", "0"]],
    )
    worked = (
        f"**Transaction Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Debit:** Trading Stock (Asset increases by {rand_fmt(amt)}).\n"
        f"2. **Credit:** Bank (Asset decreases by {rand_fmt(amt)}).\n"
        f"3. **Equation Effect:** One asset increases while another decreases by the exact same amount. "
        "Net effect on Total Assets = 0; Equity = 0; Liabilities = 0."
    )
    hints = make_hints(
        "What two asset accounts are involved when buying stock for cash?",
        "Trading stock increases and Bank decreases; net asset change is zero.",
        f"Trading Stock / Bank; A: 0, O: 0, L: 0.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=amt, equity=amt, liabilities=0)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_22(seed: int | None = None) -> Dict[str, Any]:
    """22_transaction_analysis_credit_purchase_merchandise."""
    r = random.Random(seed)
    sub = "22_transaction_analysis_credit_purchase_merchandise"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    amt = r.choice([25000, 36000, 48000, 55000])

    q = (
        f"{comp} purchased trading stock on credit from supplier Zion Ltd for {rand_fmt(amt)}. "
        "Show the accounts debited and credited and the effect on the Accounting Equation ($A = O + L$)."
    )
    ans_str = rand_fmt(amt)
    correct = (
        f"Account Debited: Trading Stock | Account Credited: Creditors Control | Assets: +{ans_str} | Equity: 0 | Liabilities: +{ans_str}"
    )
    wrongs = [
        f"Account Debited: Purchases | Account Credited: Bank | Assets: -{ans_str} | Equity: -{ans_str} | Liabilities: 0",
        f"Account Debited: Creditors Control | Account Credited: Trading Stock | Assets: -{ans_str} | Equity: 0 | Liabilities: -{ans_str}",
        f"Account Debited: Trading Stock | Account Credited: Bank | Assets: 0 | Equity: 0 | Liabilities: 0",
        f"Account Debited: Cost of Sales | Account Credited: Creditors Control | Assets: 0 | Equity: -{ans_str} | Liabilities: +{ans_str}",
        f"Account Debited: Trading Stock | Account Credited: Sales | Assets: +{ans_str} | Equity: +{ans_str} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [["Trading Stock (Asset +)", "Creditors Control (Liability +)", f"+{ans_str}", "0", f"+{ans_str}"]],
    )
    worked = (
        f"**Credit Purchase Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"1. **Debit:** Trading Stock (Asset increases by {ans_str}).\n"
        f"2. **Credit:** Creditors Control (Liability increases by {ans_str}).\n"
        f"3. **Accounting Equation:** $A (+{ans_str}) = O (0) + L (+{ans_str})$. Equation balances perfectly."
    )
    hints = make_hints(
        "Does buying stock on credit increase assets and increase liabilities?",
        "Trading Stock is debited (+A) and Creditors Control is credited (+L).",
        f"Trading Stock / Creditors Control; A: +{ans_str}, O: 0, L: +{ans_str}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=amt, equity=0, liabilities=amt)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_23(seed: int | None = None) -> Dict[str, Any]:
    """23_transaction_analysis_cash_sale_with_cost_of_sales."""
    r = random.Random(seed)
    sub = "23_transaction_analysis_cash_sale_with_cost_of_sales"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    sp = r.choice([30000, 45000, 60000])
    cp = int(sp * 100 / 150)  # 50% markup -> cp = sp * 2/3
    gp = sp - cp

    q = (
        f"{comp} sold merchandise for {rand_fmt(sp)} cash (cost price {rand_fmt(cp)}). "
        "Show the dual-entry effect of this cash sale on the Accounting Equation ($A = O + L$)."
    )
    correct = (
        f"Selling Leg: Bank / Sales | Assets: +{rand_fmt(sp)} | Equity: +{rand_fmt(sp)} | Liabilities: 0;\n"
        f"Cost Leg: Cost of Sales / Trading Stock | Assets: −{rand_fmt(cp)} | Equity: −{rand_fmt(cp)} | Liabilities: 0;\n"
        f"Net Effect: Assets: +{rand_fmt(gp)} | Equity: +{rand_fmt(gp)} | Liabilities: 0"
    )
    wrongs = [
        f"Single Entry: Bank / Sales | Assets: +{rand_fmt(sp)} | Equity: +{rand_fmt(sp)} | Liabilities: 0 (Cost of sales ignored)",
        f"Selling Leg: Bank / Trading Stock | Assets: 0 | Equity: +{rand_fmt(gp)} | Liabilities: 0",
        f"Cost Leg: Trading Stock / Cost of Sales | Assets: +{rand_fmt(cp)} | Equity: +{rand_fmt(cp)} | Liabilities: 0",
        f"Net Effect: Assets: +{rand_fmt(sp)} | Equity: 0 | Liabilities: −{rand_fmt(cp)}",
        f"Selling Leg: Debtors / Sales | Assets: 0 | Equity: +{rand_fmt(sp)} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Transaction Leg", "Debit Account", "Credit Account", "$A =$", "$O +$", "$L$"],
        [
            ["1. Selling Price", "Bank (+A)", "Sales (+O Income)", f"+{rand_fmt(sp)}", f"+{rand_fmt(sp)}", "0"],
            ["2. Cost Price", "Cost of Sales (−O Expense)", "Trading Stock (−A)", f"−{rand_fmt(cp)}", f"−{rand_fmt(cp)}", "0"],
            ["**Net Total**", "--", "--", f"**+{rand_fmt(gp)}**", f"**+{rand_fmt(gp)}**", "**0**"],
        ],
    )
    worked = (
        f"**Cash Sale Equation Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Selling Leg:** Bank is debited (+A of {rand_fmt(sp)}); Sales is credited (+O income of {rand_fmt(sp)}).\n"
        f"- **Cost Leg:** Cost of Sales is debited (−O expense of {rand_fmt(cp)}); Trading Stock is credited (−A of {rand_fmt(cp)}).\n"
        f"- **Net Combined Impact:** Assets increase by Gross Profit (+{rand_fmt(gp)}), matched by an increase in Equity (+{rand_fmt(gp)})."
    )
    hints = make_hints(
        "Remember that a sale under the perpetual system requires two entries: selling price and cost price.",
        "Selling price increases Bank and Equity; cost price decreases Stock and Equity.",
        f"Evaluate Net effect carefully and verify the Rand or percentage value.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=gp, equity=gp, liabilities=0)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_24(seed: int | None = None) -> Dict[str, Any]:
    """24_transaction_analysis_credit_sale_with_cost_of_sales."""
    r = random.Random(seed)
    sub = "24_transaction_analysis_credit_sale_with_cost_of_sales"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    sp = r.choice([20000, 28000, 35000])
    cp = int(sp * 100 / 125)  # 25% markup
    gp = sp - cp

    q = (
        f"{comp} sold goods on credit to customer K. Naidoo for {rand_fmt(sp)} (cost price {rand_fmt(cp)}). "
        "Which row correctly reflects the general journal analysis on the Accounting Equation ($A = O + L$)?"
    )
    correct = (
        f"Debtors Control / Sales: A: +{rand_fmt(sp)}, O: +{rand_fmt(sp)}, L: 0;\n"
        f"Cost of Sales / Trading Stock: A: −{rand_fmt(cp)}, O: −{rand_fmt(cp)}, L: 0"
    )
    wrongs = [
        f"Bank / Sales: A: +{rand_fmt(sp)}, O: +{rand_fmt(sp)}, L: 0; Cost of Sales / Trading Stock: A: 0, O: 0, L: 0",
        f"Debtors Control / Cost of Sales: A: +{rand_fmt(sp)}, O: 0, L: +{rand_fmt(cp)}",
        f"Sales / Debtors Control: A: −{rand_fmt(sp)}, O: −{rand_fmt(sp)}, L: 0",
        f"Trading Stock / Cost of Sales: A: +{rand_fmt(cp)}, O: +{rand_fmt(cp)}, L: 0",
        f"Creditors Control / Sales: A: 0, O: +{rand_fmt(sp)}, L: +{rand_fmt(sp)}",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Journal Entry", "Account Debited", "Account Credited", "$A =$", "$O +$", "$L$"],
        [
            ["DJ (Selling Leg)", "Debtors Control (Asset +)", "Sales (Income +)", f"+{rand_fmt(sp)}", f"+{rand_fmt(sp)}", "0"],
            ["DJ (Cost Leg)", "Cost of Sales (Expense +)", "Trading Stock (Asset −)", f"−{rand_fmt(cp)}", f"−{rand_fmt(cp)}", "0"],
        ],
    )
    worked = (
        f"**Credit Sale Equation Analysis for {comp}:**\n\n"
        f"{table}\n\n"
        f"- Selling Leg: Debtors Control debited (+{rand_fmt(sp)} Assets); Sales credited (+{rand_fmt(sp)} Equity).\n"
        f"- Cost Leg: Cost of Sales debited (−{rand_fmt(cp)} Equity); Trading Stock credited (−{rand_fmt(cp)} Assets).\n"
        f"- Net overall result: Assets +{rand_fmt(gp)} = Equity +{rand_fmt(gp)}."
    )
    hints = make_hints(
        "Who owes the money when merchandise is sold on credit?",
        "Debtors Control is debited; Cost of Sales is debited and Trading Stock is credited.",
        f"Debtors Control / Sales (+{rand_fmt(sp)}); Cost of Sales / Trading Stock (−{rand_fmt(cp)}).",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=gp, equity=gp, liabilities=0)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_25(seed: int | None = None) -> Dict[str, Any]:
    """25_transaction_analysis_payment_to_creditor_with_discount."""
    r = random.Random(seed)
    sub = "25_transaction_analysis_payment_to_creditor_with_discount"
    comp, exec_name, city = pick(r, COMPANY_NAMES)

    debt_cleared = r.choice([20000, 30000, 40000])
    disc_rate = 5  # 5% discount
    disc_amt = int(debt_cleared * disc_rate / 100)
    paid_amt = debt_cleared - disc_amt

    q = (
        f"{comp} settled a creditor's account of {rand_fmt(debt_cleared)} by EFT of {rand_fmt(paid_amt)}, "
        f"after receiving a {disc_rate}% prompt payment discount of {rand_fmt(disc_amt)}. "
        "Show the general ledger entries and the net impact on the Accounting Equation ($A = O + L$)."
    )
    correct = (
        f"Debit Creditors Control {rand_fmt(debt_cleared)}; Credit Bank {rand_fmt(paid_amt)} and Credit Discount Received {rand_fmt(disc_amt)};\n"
        f"Equation Effect: Assets: −{rand_fmt(paid_amt)} | Equity: +{rand_fmt(disc_amt)} | Liabilities: −{rand_fmt(debt_cleared)}"
    )
    wrongs = [
        f"Debit Bank {rand_fmt(paid_amt)}; Credit Creditors Control {rand_fmt(debt_cleared)}; Assets: +{rand_fmt(paid_amt)} | Equity: 0 | Liabilities: −{rand_fmt(debt_cleared)}",
        f"Debit Creditors Control {rand_fmt(paid_amt)}; Credit Bank {rand_fmt(paid_amt)}; Assets: −{rand_fmt(paid_amt)} | Equity: 0 | Liabilities: −{rand_fmt(paid_amt)}",
        f"Debit Discount Received {rand_fmt(disc_amt)}; Credit Creditors Control {rand_fmt(disc_amt)}; Assets: 0 | Equity: −{rand_fmt(disc_amt)} | Liabilities: +{rand_fmt(disc_amt)}",
        f"Debit Trading Stock {rand_fmt(paid_amt)}; Credit Bank {rand_fmt(paid_amt)}; Assets: 0 | Equity: 0 | Liabilities: 0",
        f"Equation Effect: Assets: −{rand_fmt(debt_cleared)} | Equity: −{rand_fmt(disc_amt)} | Liabilities: 0",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Ledger Account", "Debit / Credit", "Accounting Equation Element", "Amount"],
        [
            ["Creditors Control", "Debit (Dr)", "Liabilities decrease (−L)", f"−{rand_fmt(debt_cleared)}"],
            ["Bank", "Credit (Cr)", "Assets decrease (−A)", f"−{rand_fmt(paid_amt)}"],
            ["Discount Received", "Credit (Cr)", "Equity increases (+O income)", f"+{rand_fmt(disc_amt)}"],
        ],
    )
    worked = (
        f"**Creditor Settlement with Discount for {comp}:**\n\n"
        f"{table}\n\n"
        f"- **Debit:** Creditors Control {rand_fmt(debt_cleared)} (clears entire debt liability).\n"
        f"- **Credit:** Bank {rand_fmt(paid_amt)} (actual cash leaving the business).\n"
        f"- **Credit:** Discount Received {rand_fmt(disc_amt)} (operating income earned for prompt payment).\n"
        f"- **Verification:** $A (−{rand_fmt(paid_amt)}) = O (+{rand_fmt(disc_amt)}) + L (−{rand_fmt(debt_cleared)})$. Balanced!"
    )
    hints = make_hints(
        "Does receiving a discount increase income (equity)?",
        "Creditors Control decreases by full debt; Bank decreases by cash paid; Discount increases equity.",
        f"A: −{rand_fmt(paid_amt)}, O: +{rand_fmt(disc_amt)}, L: −{rand_fmt(debt_cleared)}.",
    )
    diag = build_accounting_equation_scales_svg(r, firm_name=comp, assets=paid_amt, equity=disc_amt, liabilities=debt_cleared)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_01_25: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "01_accrued_expenses_definition_and_classification": arch_01,
    "02_accrued_income_definition_and_classification": arch_02,
    "03_prepaid_expenses_definition_and_classification": arch_03,
    "04_deferred_income_definition_and_classification": arch_04,
    "05_bad_debts_vs_bad_debts_recovered_distinction": arch_05,
    "06_provision_for_bad_debts_adjustment_income_vs_expense": arch_06,
    "07_cost_of_sales_and_markup_percentage_calculation": arch_07,
    "08_margin_percentage_vs_markup_percentage_distinction": arch_08,
    "09_gross_profit_vs_operating_profit_vs_net_profit": arch_09,
    "10_trading_stock_deficit_vs_surplus_identification": arch_10,
    "11_consumable_stores_on_hand_classification": arch_11,
    "12_bank_overdraft_vs_favourable_bank_classification": arch_12,
    "13_non_current_assets_tangible_and_financial_classification": arch_13,
    "14_current_assets_three_pillars_inventories_receivables_cash": arch_14,
    "15_non_current_liabilities_vs_current_liabilities_classification": arch_15,
    "16_accounting_equation_fundamental_formula_balance": arch_16,
    "17_rules_of_debit_and_credit_assets": arch_17,
    "18_rules_of_debit_and_credit_liabilities": arch_18,
    "19_rules_of_debit_and_credit_equity_and_drawings": arch_19,
    "20_rules_of_debit_and_credit_nominal_income_and_expenses": arch_20,
    "21_transaction_analysis_cash_purchase_merchandise": arch_21,
    "22_transaction_analysis_credit_purchase_merchandise": arch_22,
    "23_transaction_analysis_cash_sale_with_cost_of_sales": arch_23,
    "24_transaction_analysis_credit_sale_with_cost_of_sales": arch_24,
    "25_transaction_analysis_payment_to_creditor_with_discount": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

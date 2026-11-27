"""Grade 12 Accounting Term 1 Topic 3: Companies: Financial Statements and Notes.
Archetypes 01 through 25 (Pillars 1 & 2: Income Statement & Notes 1–6).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.financial_statements_common import (
    make_financial_statements_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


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


def _b01_sales_turnover(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    gross_sales = rng.randint(25, 60) * 100_000
    allowances = rng.randint(12, 45) * 1_000
    trade_disc = rng.randint(5, 20) * 1_000
    net_sales = gross_sales - allowances - trade_disc

    prompt = (
        f"The records of Umhlanga Enterprises Ltd for the year ended 28 February 2024 reflect the following:\n\n"
        f"| Account / Adjustment | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Total Sales per Trial Balance | {rand_fmt(gross_sales)} |\n"
        f"| Debtors Allowances (returns and credit notes) | {rand_fmt(allowances)} |\n"
        f"| Omitted Year-End Trade Discount Allowance | {rand_fmt(trade_disc)} |\n\n"
        f"Refer to the accompanying Income Statement flow diagram. Calculate the final Net Turnover (Sales) to be disclosed "
        f"in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(net_sales)
    distractors = [
        rand_fmt(gross_sales - allowances),
        rand_fmt(gross_sales - trade_disc),
        rand_fmt(gross_sales + allowances),
    ]
    sol = [
        f"Gross sales recorded: {rand_fmt(gross_sales)}.",
        f"Deduct Debtors Allowances: -{rand_fmt(allowances)}.",
        f"Deduct trade discount allowance: -{rand_fmt(trade_disc)}.",
        f"Net Sales = {rand_fmt(gross_sales)} - {rand_fmt(allowances)} - {rand_fmt(trade_disc)} = {correct}.",
    ]
    hints = [
        "Debtors allowances reduce gross revenue on credit sales.",
        "Trade discounts and returns must be deducted from the total sales figure.",
        f"Subtract both {rand_fmt(allowances)} and {rand_fmt(trade_disc)} from {rand_fmt(gross_sales)}.",
    ]
    return make_financial_statements_question(
        "01_sales_and_debtors_allowances_net_turnover",
        "Net Turnover (Sales) Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(gross_sales, net_sales - int(net_sales * 0.6), int(net_sales * 0.25), int(net_sales * 0.18)),
        misconception_tags=["turnover_gross_vs_net_error", "debtors_allowances_treatment"],
    )


def _b02_cost_of_sales_markup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    markup = rng.choice([25, 50, 60, 75, 100])
    cost_of_sales = rng.randint(40, 90) * 50_000
    gross_profit = int(cost_of_sales * (markup / 100))
    sales = cost_of_sales + gross_profit

    prompt = (
        f"Bafokeng Retailers Ltd operates on a consistent markup of {pct_fmt(markup)} on cost. For the year ended "
        f"30 June 2024, the Cost of Sales was finalized at {rand_fmt(cost_of_sales)}.\n\n"
        f"Refer to the Income Statement flow diagram. Calculate the Gross Profit for the year."
    )
    correct = rand_fmt(gross_profit)
    distractors = [
        rand_fmt(sales),
        rand_fmt(int(cost_of_sales * (markup / (100 + markup)))),
        rand_fmt(gross_profit + 50_000),
    ]
    sol = [
        f"Markup is {pct_fmt(markup)} on Cost.",
        f"Gross Profit = Cost of Sales × (Markup / 100).",
        f"Gross Profit = {rand_fmt(cost_of_sales)} × ({markup} / 100) = {correct}.",
    ]
    hints = [
        "Markup is calculated directly on the Cost of Sales.",
        f"Multiply Cost of Sales by {markup}%.",
        f"{rand_fmt(cost_of_sales)} × {markup / 100:.2f} = {correct}.",
    ]
    return make_financial_statements_question(
        "02_cost_of_sales_and_gross_profit_with_markup",
        "Cost of Sales and Gross Profit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(sales, gross_profit, int(gross_profit * 0.55), int(gross_profit * 0.38)),
        misconception_tags=["markup_on_cost_vs_margin_on_sales", "gross_profit_calculation"],
    )


def _b03_fee_income_accrual(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    trial_fee = rng.randint(15, 35) * 10_000
    accrued = rng.randint(12, 36) * 1_000
    final_fee = trial_fee + accrued

    prompt = (
        f"Maluti Consulting Ltd earned consulting and management fee income during the year ended 31 December 2024. "
        f"The pre-adjustment trial balance shows Fee Income of {rand_fmt(trial_fee)}.\n\n"
        f"Adjustment: At year-end, management fees of {rand_fmt(accrued)} for December 2024 were earned but not yet received.\n\n"
        f"Refer to the financial flow chart. Calculate the total Fee Income to be credited to the Statement of Comprehensive Income."
    )
    correct = rand_fmt(final_fee)
    distractors = [
        rand_fmt(trial_fee - accrued),
        rand_fmt(trial_fee),
        rand_fmt(final_fee + accrued),
    ]
    sol = [
        f"Accrued income represents income earned in the current financial period that has not yet been received.",
        f"According to the matching principle, this must be added to fee income: {rand_fmt(trial_fee)} + {rand_fmt(accrued)}.",
        f"Final Fee Income = {correct}.",
    ]
    hints = [
        "Accrued income is income earned in the current period and must be added.",
        "Add the outstanding December fee to the trial balance amount.",
        f"{rand_fmt(trial_fee)} + {rand_fmt(accrued)} = {correct}.",
    ]
    return make_financial_statements_question(
        "03_operating_income_fee_income_accrual",
        "Fee Income Accrual Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(final_fee * 4, final_fee * 2, final_fee, int(final_fee * 0.7)),
        misconception_tags=["accrued_income_deduction_error", "matching_principle_income"],
    )


def _b04_rent_income_prepaid(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    monthly_rent = rng.randint(12, 30) * 1_000
    months_received = 13  # One month in advance
    total_received = monthly_rent * months_received
    advance_amount = monthly_rent
    earned_rent = total_received - advance_amount

    prompt = (
        f"Soweto Logistics Ltd lets office space. Rent has been received for 13 months covering the financial year "
        f"ended 28 February 2024 plus March 2024. The total rent received per trial balance was {rand_fmt(total_received)}.\n\n"
        f"Refer to the accompanying financial statements chart. Determine the Rent Income to be disclosed under Other Operating "
        f"Income in the Income Statement."
    )
    correct = rand_fmt(earned_rent)
    distractors = [
        rand_fmt(total_received),
        rand_fmt(total_received + advance_amount),
        rand_fmt(earned_rent - advance_amount),
    ]
    sol = [
        f"Total rent received for 13 months: {rand_fmt(total_received)}.",
        f"Monthly rent = {rand_fmt(total_received)} / 13 = {rand_fmt(monthly_rent)}.",
        f"March 2024 rent is received in advance (deferred income) and belongs to the next period.",
        f"Rent Income (earned) = 12 × {rand_fmt(monthly_rent)} = {correct}.",
    ]
    hints = [
        "Rent received in advance must be subtracted from current period income.",
        "Divide total rent by 13 to find the monthly rent, then take 12 months.",
        f"12 × ({rand_fmt(total_received)} / 13) = {correct}.",
    ]
    return make_financial_statements_question(
        "04_operating_income_rent_income_prepaid",
        "Rent Income Received in Advance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(earned_rent * 5, earned_rent * 2, earned_rent, int(earned_rent * 0.72)),
        misconception_tags=["deferred_income_treatment", "income_received_in_advance"],
    )


def _b05_bad_debts_recovered(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    trial_recovered = rng.randint(4, 18) * 1_000
    additional = rng.randint(2, 8) * 500
    total_recovered = trial_recovered + additional

    prompt = (
        f"During the audit of Zululand Distributors Ltd for the year ended 30 June 2024, it was discovered that an EFT payment "
        f"of {rand_fmt(additional)} was received from debtor S. Sithole whose debt had been written off in 2022. "
        f"The bookkeeper had credited the Debtors Control account instead of Bad Debts Recovered.\n\n"
        f"The pre-adjustment Bad Debts Recovered balance was {rand_fmt(trial_recovered)}.\n\n"
        f"Calculate the corrected Bad Debts Recovered figure for the Income Statement."
    )
    correct = rand_fmt(total_recovered)
    distractors = [
        rand_fmt(trial_recovered),
        rand_fmt(trial_recovered - additional),
        rand_fmt(additional),
    ]
    sol = [
        f"Debts previously written off and subsequently recovered are classified as Other Operating Income.",
        f"The omitted recovery must be credited to Bad Debts Recovered: {rand_fmt(trial_recovered)} + {rand_fmt(additional)}.",
        f"Corrected Bad Debts Recovered = {correct}.",
    ]
    hints = [
        "Bad debts recovered is operating income and increases when unrecorded recoveries are brought into account.",
        "Add the recovered amount to the existing trial balance balance.",
        f"{rand_fmt(trial_recovered)} + {rand_fmt(additional)} = {correct}.",
    ]
    return make_financial_statements_question(
        "05_operating_income_bad_debts_recovered",
        "Bad Debts Recovered Operating Income",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(total_recovered * 20, total_recovered * 8, total_recovered * 4, total_recovered * 2),
        misconception_tags=["bad_debts_recovered_misclassification", "debtors_control_posting_error"],
    )


def _b06_profit_on_asset_disposal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.randint(18, 35) * 10_000
    acc_dep = rng.randint(8, 15) * 10_000
    cv = cost - acc_dep
    selling_price = cv + rng.randint(4, 12) * 5_000
    profit = selling_price - cv

    prompt = (
        f"On 31 October 2024, Drakensberg Ltd sold redundant delivery vehicle for {rand_fmt(selling_price)} cash. "
        f"The original cost was {rand_fmt(cost)} and accumulated depreciation up to the date of sale was {rand_fmt(acc_dep)}.\n\n"
        f"Refer to the accompanying asset schedule. Calculate the Profit on Sale of Asset to be recognized under "
        f"Other Operating Income in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(profit)
    distractors = [
        rand_fmt(selling_price - cost),
        rand_fmt(selling_price),
        rand_fmt(cv),
    ]
    sol = [
        f"Carrying value on date of sale = Cost - Accumulated Depreciation.",
        f"Carrying value = {rand_fmt(cost)} - {rand_fmt(acc_dep)} = {rand_fmt(cv)}.",
        f"Profit on disposal = Selling Price - Carrying Value.",
        f"Profit on disposal = {rand_fmt(selling_price)} - {rand_fmt(cv)} = {correct}.",
    ]
    hints = [
        "Carrying value is cost minus accumulated depreciation to the date of sale.",
        "Profit on disposal is the selling price minus the carrying value.",
        f"{rand_fmt(selling_price)} - ({rand_fmt(cost)} - {rand_fmt(acc_dep)}) = {correct}.",
    ]
    return make_financial_statements_question(
        "06_operating_income_profit_on_asset_disposal",
        "Profit on Asset Disposal",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(cost, 0, cv, acc_dep, 0),
        misconception_tags=["profit_on_disposal_cost_error", "carrying_value_calculation"],
    )


def _b07_directors_fees_accrual(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    num_directors = rng.randint(3, 5)
    monthly_fee = rng.randint(35, 60) * 1_000
    months_paid = 11
    trial_fees = num_directors * monthly_fee * months_paid
    unpaid_month = num_directors * monthly_fee
    final_fees = trial_fees + unpaid_month

    prompt = (
        f"Cape Horizon Ltd has {num_directors} directors who each receive an equal fixed monthly director's fee. "
        f"The pre-adjustment trial balance on 28 February 2024 shows Directors' Fees of {rand_fmt(trial_fees)}.\n\n"
        f"Adjustment: Director's fees for all {num_directors} directors for February 2024 were unpaid at year-end.\n\n"
        f"Calculate the total Directors' Fees to be shown in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(final_fees)
    distractors = [
        rand_fmt(trial_fees),
        rand_fmt(trial_fees - unpaid_month),
        rand_fmt(trial_fees + monthly_fee),
    ]
    sol = [
        f"Fees were paid for {months_paid} months for {num_directors} directors.",
        f"Total monthly fee for all directors = {rand_fmt(trial_fees)} / {months_paid} = {rand_fmt(unpaid_month)}.",
        f"Accrued expense for February = {rand_fmt(unpaid_month)}.",
        f"Total expense for 12 months = {rand_fmt(trial_fees)} + {rand_fmt(unpaid_month)} = {correct}.",
    ]
    hints = [
        "Directors' fees must reflect the full 12-month expense of the financial year.",
        f"Add the unpaid February fees for all {num_directors} directors.",
        f"{rand_fmt(trial_fees)} + {rand_fmt(unpaid_month)} = {correct}.",
    ]
    return make_financial_statements_question(
        "07_operating_expenses_directors_fees_accrual",
        "Directors' Fees Accrual Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(final_fees * 10, final_fees * 4, final_fees * 2, final_fees),
        misconception_tags=["accrued_expense_omission", "directors_fees_calculation"],
    )


def _b08_audit_fees_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interim_fee = rng.randint(40, 75) * 1_000
    final_provision = rng.randint(25, 45) * 1_000
    total_audit_fees = interim_fee + final_provision

    prompt = (
        f"The accounting records of Gauteng Holdings Ltd on 31 December 2024 reflect the following regarding audit costs:\n\n"
        f"| Details | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Audit fees paid to external auditors during year | {rand_fmt(interim_fee)} |\n"
        f"| Accrued audit fees owing for completion of the annual audit | {rand_fmt(final_provision)} |\n\n"
        f"Calculate the total Audit Fees expense to be charged in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(total_audit_fees)
    distractors = [
        rand_fmt(interim_fee),
        rand_fmt(interim_fee - final_provision),
        rand_fmt(final_provision),
    ]
    sol = [
        f"Under the accrual basis of accounting, audit fees incurred for the financial year must be included.",
        f"Total audit fees = Interim paid ({rand_fmt(interim_fee)}) + Accrued ({rand_fmt(final_provision)}) = {correct}.",
    ]
    hints = [
        "Both the amount paid and the accrued audit fees for the year must be charged as an expense.",
        "Add the accrued fees to the paid fees.",
        f"{rand_fmt(interim_fee)} + {rand_fmt(final_provision)} = {correct}.",
    ]
    return make_financial_statements_question(
        "08_operating_expenses_audit_fees_allocation",
        "Audit Fees Accrual Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(total_audit_fees * 8, total_audit_fees * 3, total_audit_fees * 2, total_audit_fees),
        misconception_tags=["audit_fees_accrual_error", "external_audit_expense"],
    )


def _b09_salaries_adjustments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    gross_salaries = rng.randint(50, 95) * 10_000
    uif_contrib = int(gross_salaries * 0.01)
    pension_contrib = int(gross_salaries * 0.08)
    total_cost = gross_salaries + uif_contrib + pension_contrib

    prompt = (
        f"During the year ended 28 February 2024, Highveld Manufacturing Ltd paid gross salaries of {rand_fmt(gross_salaries)}. "
        f"The company contributes:\n"
        f"- 1% towards the Unemployment Insurance Fund (UIF)\n"
        f"- 8% towards the employee Pension Fund\n\n"
        f"Calculate the total Employment Cost (Salaries and contributions) to be recognized as an operating expense."
    )
    correct = rand_fmt(total_cost)
    distractors = [
        rand_fmt(gross_salaries),
        rand_fmt(gross_salaries - (uif_contrib + pension_contrib)),
        rand_fmt(total_cost + uif_contrib),
    ]
    sol = [
        f"Gross Salaries = {rand_fmt(gross_salaries)}.",
        f"UIF Contribution (1%) = {rand_fmt(uif_contrib)}.",
        f"Pension Contribution (8%) = {rand_fmt(pension_contrib)}.",
        f"Total Employment Cost = {rand_fmt(gross_salaries)} + {rand_fmt(uif_contrib)} + {rand_fmt(pension_contrib)} = {correct}.",
    ]
    hints = [
        "Employer contributions (UIF, Pension) increase the total employment expense of the business.",
        "Add 9% (1% UIF + 8% Pension) to gross salaries.",
        f"{rand_fmt(gross_salaries)} × 1,09 = {correct}.",
    ]
    return make_financial_statements_question(
        "09_operating_expenses_salaries_and_wages_adjustments",
        "Employment Cost and Contributions",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(total_cost * 4, total_cost * 2, total_cost, int(total_cost * 0.7)),
        misconception_tags=["employer_contributions_deduction_error", "gross_salaries_vs_cost_to_company"],
    )


def _b10_consumable_stores(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    purchased = rng.randint(35, 75) * 1_000
    on_hand = rng.randint(4, 12) * 1_000
    used = purchased - on_hand

    prompt = (
        f"The pre-adjustment trial balance of Atlantic Traders Ltd on 30 June 2024 shows Consumable Stores Purchased of {rand_fmt(purchased)}.\n\n"
        f"Adjustment: A physical stocktake on 30 June 2024 revealed consumable stores on hand valued at {rand_fmt(on_hand)}.\n\n"
        f"Determine the Consumable Stores Used expense to be entered in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(used)
    distractors = [
        rand_fmt(purchased),
        rand_fmt(purchased + on_hand),
        rand_fmt(on_hand),
    ]
    sol = [
        f"Consumable stores on hand represent an unused asset at year-end and must be deducted from the expense.",
        f"Consumable stores used = Purchased ({rand_fmt(purchased)}) - On Hand ({rand_fmt(on_hand)}) = {correct}.",
    ]
    hints = [
        "Consumables on hand at year-end must be deducted from purchases to find the amount used.",
        f"Subtract {rand_fmt(on_hand)} from {rand_fmt(purchased)}.",
        f"{rand_fmt(purchased)} - {rand_fmt(on_hand)} = {correct}.",
    ]
    return make_financial_statements_question(
        "10_operating_expenses_consumable_stores_used",
        "Consumable Stores Used Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(used * 20, used * 8, used * 4, used * 2),
        misconception_tags=["consumables_on_hand_addition_error", "unused_stores_asset_treatment"],
    )


def _b11_trading_stock_deficit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    perpetual_bal = rng.randint(45, 85) * 10_000
    physical_count = perpetual_bal - rng.randint(8, 25) * 1_000
    deficit = perpetual_bal - physical_count

    prompt = (
        f"The perpetual inventory records of Karoo Trading Ltd show Trading Stock of {rand_fmt(perpetual_bal)} on 28 February 2024.\n\n"
        f"Adjustment: A physical stock count on 28 February 2024 revealed stock on hand with a cost value of {rand_fmt(physical_count)}.\n\n"
        f"Calculate the Trading Stock Deficit to be recorded as an operating expense in the Statement of Comprehensive Income."
    )
    correct = rand_fmt(deficit)
    distractors = [
        rand_fmt(physical_count),
        rand_fmt(perpetual_bal),
        rand_fmt(deficit + 5_000),
    ]
    sol = [
        f"Book value of trading stock: {rand_fmt(perpetual_bal)}.",
        f"Physical count value: {rand_fmt(physical_count)}.",
        f"Trading Stock Deficit = {rand_fmt(perpetual_bal)} - {rand_fmt(physical_count)} = {correct}.",
    ]
    hints = [
        "Trading stock deficit occurs when the physical count is less than the perpetual ledger balance.",
        "Subtract the physical count from the ledger balance.",
        f"{rand_fmt(perpetual_bal)} - {rand_fmt(physical_count)} = {correct}.",
    ]
    return make_financial_statements_question(
        "11_operating_expenses_trading_stock_deficit_or_surplus",
        "Trading Stock Deficit Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(perpetual_bal * 2, perpetual_bal, deficit * 10, deficit * 5),
        misconception_tags=["trading_stock_deficit_vs_surplus", "inventory_shrinkage_calculation"],
    )


def _b12_bad_debts_and_provision(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtors_control = rng.randint(18, 35) * 10_000
    new_bad_debt = rng.randint(4, 12) * 1_000
    adj_debtors = debtors_control - new_bad_debt
    pct = 5
    old_prov = rng.randint(4, 8) * 1_000
    new_prov = int(adj_debtors * (pct / 100))
    prov_adj = new_prov - old_prov
    total_debit = new_bad_debt + prov_adj

    prompt = (
        f"The trial balance of Pinetown Ltd on 31 December 2024 reflects:\n"
        f"- Debtors Control: {rand_fmt(debtors_control)}\n"
        f"- Provision for Bad Debts: {rand_fmt(old_prov)}\n\n"
        f"Adjustments:\n"
        f"1. Debtor J. Ndlovu must be written off as irrecoverable: {rand_fmt(new_bad_debt)}.\n"
        f"2. The Provision for Bad Debts must be adjusted to {pct}% of remaining debtors.\n\n"
        f"Calculate the total expense to be debited in the Income Statement for bad debts and provision adjustment combined."
    )
    correct = rand_fmt(total_debit)
    distractors = [
        rand_fmt(new_bad_debt),
        rand_fmt(new_prov),
        rand_fmt(new_bad_debt + new_prov),
    ]
    sol = [
        f"Remaining Debtors = {rand_fmt(debtors_control)} - {rand_fmt(new_bad_debt)} = {rand_fmt(adj_debtors)}.",
        f"New Provision = {rand_fmt(adj_debtors)} × {pct}% = {rand_fmt(new_prov)}.",
        f"Provision Adjustment (Increase) = {rand_fmt(new_prov)} - {rand_fmt(old_prov)} = {rand_fmt(prov_adj)}.",
        f"Total Expense = Bad Debts ({rand_fmt(new_bad_debt)}) + Provision Adjustment ({rand_fmt(prov_adj)}) = {correct}.",
    ]
    hints = [
        "First write off the new bad debt from Debtors Control before applying the provision percentage.",
        "The provision adjustment is the difference between the new provision and the old provision.",
        f"Add the new bad debt of {rand_fmt(new_bad_debt)} to the provision increase.",
    ]
    return make_financial_statements_question(
        "12_operating_expenses_bad_debts_and_provision_adjustment",
        "Bad Debts and Provision Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(debtors_control * 3, debtors_control, total_debit * 4, total_debit * 2),
        misconception_tags=["provision_on_gross_debtors_error", "provision_adjustment_income_vs_expense"],
    )


def _b13_operating_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    gp = rng.randint(45, 80) * 10_000
    other_income = rng.randint(6, 18) * 10_000
    gross_operating_income = gp + other_income
    operating_expenses = rng.randint(25, 45) * 10_000
    op_profit = gross_operating_income - operating_expenses

    prompt = (
        f"Extract from the accounting records of Kalahari Ltd for the year ended 30 June 2024:\n\n"
        f"| Component | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Gross Profit | {rand_fmt(gp)} |\n"
        f"| Total Other Operating Income | {rand_fmt(other_income)} |\n"
        f"| Total Operating Expenses | {rand_fmt(operating_expenses)} |\n\n"
        f"Calculate the Operating Profit for the year."
    )
    correct = rand_fmt(op_profit)
    distractors = [
        rand_fmt(gp - operating_expenses),
        rand_fmt(gross_operating_income),
        rand_fmt(op_profit + 50_000),
    ]
    sol = [
        f"Gross Operating Income = Gross Profit ({rand_fmt(gp)}) + Other Operating Income ({rand_fmt(other_income)}) = {rand_fmt(gross_operating_income)}.",
        f"Operating Profit = Gross Operating Income - Operating Expenses ({rand_fmt(operating_expenses)}).",
        f"Operating Profit = {rand_fmt(gross_operating_income)} - {rand_fmt(operating_expenses)} = {correct}.",
    ]
    hints = [
        "Operating Profit = Gross Profit + Other Income - Operating Expenses.",
        f"Add {rand_fmt(gp)} and {rand_fmt(other_income)}, then subtract {rand_fmt(operating_expenses)}.",
        f"{rand_fmt(gross_operating_income)} - {rand_fmt(operating_expenses)} = {correct}.",
    ]
    return make_financial_statements_question(
        "13_operating_profit_calculation",
        "Operating Profit Determination",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(gp * 2, gp, op_profit, int(op_profit * 0.72)),
        misconception_tags=["gross_operating_income_omission", "operating_profit_structure"],
    )


def _b14_finance_costs_note_1(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    loan_interest = rng.randint(25, 60) * 1_000
    overdraft_interest = rng.randint(3, 12) * 1_000
    creditors_interest = rng.randint(1, 4) * 1_000
    total_finance_costs = loan_interest + overdraft_interest + creditors_interest

    prompt = (
        f"Financial records of Pretoria East Ltd reflect the following interest expenses for the year ended 28 February 2024:\n\n"
        f"- Interest on Mortgage Loan: {rand_fmt(loan_interest)}\n"
        f"- Interest on Bank Overdraft: {rand_fmt(overdraft_interest)}\n"
        f"- Interest charged by overdue Creditors: {rand_fmt(creditors_interest)}\n\n"
        f"Calculate the total Finance Costs to be presented in Note 1 and deducted in the Income Statement."
    )
    correct = rand_fmt(total_finance_costs)
    distractors = [
        rand_fmt(loan_interest),
        rand_fmt(loan_interest + overdraft_interest),
        rand_fmt(total_finance_costs + 5_000),
    ]
    sol = [
        f"Note 1 Finance Costs includes all interest expenses incurred on borrowings.",
        f"Total Finance Costs = {rand_fmt(loan_interest)} + {rand_fmt(overdraft_interest)} + {rand_fmt(creditors_interest)} = {correct}.",
    ]
    hints = [
        "Finance costs combine interest on loans, overdrafts, and overdue creditors.",
        "Sum all interest charges together.",
        f"{rand_fmt(loan_interest)} + {rand_fmt(overdraft_interest)} + {rand_fmt(creditors_interest)} = {correct}.",
    ]
    return make_financial_statements_question(
        "14_interest_income_and_finance_costs_note_1",
        "Finance Costs Note 1 Aggregation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(total_finance_costs * 15, total_finance_costs * 6, total_finance_costs * 3, total_finance_costs),
        misconception_tags=["finance_costs_omission", "note_1_interest_composition"],
    )


def _b15_income_tax_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    np_before_tax = rng.randint(40, 90) * 10_000
    tax_rate = 27  # Current South African corporate tax rate
    tax_expense = int(np_before_tax * (tax_rate / 100))
    np_after_tax = np_before_tax - tax_expense

    prompt = (
        f"Tshwane Commercial Ltd achieved a Net Profit Before Tax of {rand_fmt(np_before_tax)} for the year ended "
        f"31 December 2024. The South African corporate income tax rate is {tax_rate}%.\n\n"
        f"Calculate the Net Profit After Tax for the year."
    )
    correct = rand_fmt(np_after_tax)
    distractors = [
        rand_fmt(tax_expense),
        rand_fmt(np_before_tax),
        rand_fmt(int(np_before_tax * 0.70)),
    ]
    sol = [
        f"Net Profit Before Tax = {rand_fmt(np_before_tax)}.",
        f"Income Tax Expense ({tax_rate}%) = {rand_fmt(np_before_tax)} × {tax_rate}% = {rand_fmt(tax_expense)}.",
        f"Net Profit After Tax = {rand_fmt(np_before_tax)} - {rand_fmt(tax_expense)} = {correct}.",
    ]
    hints = [
        f"Calculate {tax_rate}% of the Net Profit Before Tax.",
        "Deduct the income tax expense from the profit before tax.",
        f"{rand_fmt(np_before_tax)} × (1 - {tax_rate / 100}) = {correct}.",
    ]
    return make_financial_statements_question(
        "15_income_tax_expense_and_net_profit_after_tax",
        "Income Tax and Net Profit After Tax",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(np_before_tax * 2, np_before_tax, int(np_before_tax * 0.9), np_after_tax),
        misconception_tags=["income_tax_percentage_error", "net_profit_after_tax_deduction"],
    )


def _b16_ordinary_dividends_note_2(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    shares = rng.randint(4, 9) * 100_000
    interim_cents = rng.choice([15, 20, 25, 30])
    final_cents = rng.choice([25, 35, 40, 50])
    interim_rand = shares * (interim_cents / 100)
    final_rand = shares * (final_cents / 100)
    total_dividends = int(interim_rand + final_rand)

    prompt = (
        f"Zambezi Holdings Ltd has {num_fmt(shares)} issued ordinary shares throughout the financial year. The directors declared:\n"
        f"- An interim dividend of {interim_cents} cents per share paid on 31 August 2024.\n"
        f"- A final dividend of {final_cents} cents per share declared on 28 February 2024.\n\n"
        f"Calculate the total Dividends on Ordinary Shares for Note 2."
    )
    correct = rand_fmt(total_dividends)
    distractors = [
        rand_fmt(int(interim_rand)),
        rand_fmt(int(final_rand)),
        rand_fmt(total_dividends + 50_000),
    ]
    sol = [
        f"Interim dividend: {num_fmt(shares)} shares × R{interim_cents / 100:.2f} = {rand_fmt(interim_rand)}.",
        f"Final dividend: {num_fmt(shares)} shares × R{final_cents / 100:.2f} = {rand_fmt(final_rand)}.",
        f"Total dividends (Note 2) = {rand_fmt(interim_rand)} + {rand_fmt(final_rand)} = {correct}.",
    ]
    hints = [
        "Note 2 includes both interim dividends paid and final dividends declared.",
        f"Evaluate Total dividend per share carefully and verify the Rand amount.",
        f"{num_fmt(shares)} × R{(interim_cents + final_cents) / 100:.2f} = {correct}.",
    ]
    return make_financial_statements_question(
        "16_ordinary_share_dividends_note_2",
        "Dividends on Ordinary Shares Note 2",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(total_dividends * 4, total_dividends * 2, total_dividends, int(total_dividends * 0.6)),
        misconception_tags=["interim_vs_final_dividend_omission", "note_2_dividends_per_share"],
    )


def _b17_land_and_buildings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    opening_cost = rng.randint(30, 60) * 100_000
    extension = rng.randint(4, 15) * 50_000
    closing_cost = opening_cost + extension

    prompt = (
        f"Note 3 Tangible Assets of Stellenbosch Vineyards Ltd on 1 March 2023 showed Land and Buildings at cost of {rand_fmt(opening_cost)}. "
        f"During the year, the company paid {rand_fmt(extension)} for an architect and building contractors to construct a new warehouse.\n\n"
        f"In accordance with South African GAAP/IFRS, land and buildings are not depreciated.\n\n"
        f"Refer to the fixed asset schedule diagram. Calculate the carrying value of Land and Buildings on 28 February 2024."
    )
    correct = rand_fmt(closing_cost)
    distractors = [
        rand_fmt(opening_cost),
        rand_fmt(opening_cost - extension),
        rand_fmt(closing_cost - 50_000),
    ]
    sol = [
        f"Land and buildings are recorded at cost plus capitalized improvements/extensions.",
        f"Because no depreciation is charged on land and buildings, Carrying Value = Cost.",
        f"Closing Carrying Value = {rand_fmt(opening_cost)} + {rand_fmt(extension)} = {correct}.",
    ]
    hints = [
        'Land and buildings are not depreciated under South African National Curriculum Standards.',
        "Add the cost of the new building extension to the opening cost.",
        f"{rand_fmt(opening_cost)} + {rand_fmt(extension)} = {correct}.",
    ]
    return make_financial_statements_question(
        "17_tangible_assets_note_3_land_and_buildings",
        "Land and Buildings Carrying Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(opening_cost, extension, 0, 0, closing_cost),
        misconception_tags=["depreciation_on_land_error", "capitalized_extensions_treatment"],
    )


def _b18_vehicles_diminishing_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.randint(40, 75) * 10_000
    acc_dep_beg = rng.randint(12, 28) * 10_000
    cv_beg = cost - acc_dep_beg
    dep_rate = 20
    dep_year = int(cv_beg * (dep_rate / 100))
    cv_end = cv_beg - dep_year

    prompt = (
        f"On 1 March 2023, the vehicle ledger accounts of Nelspruit Deliveries Ltd showed:\n"
        f"- Vehicles at cost: {rand_fmt(cost)}\n"
        f"- Accumulated depreciation on vehicles: {rand_fmt(acc_dep_beg)}\n\n"
        f"Depreciation is provided at {dep_rate}% per annum on the diminishing balance method. No vehicles were bought or sold during the year.\n\n"
        f"Calculate the depreciation for the year ended 28 February 2024."
    )
    correct = rand_fmt(dep_year)
    distractors = [
        rand_fmt(int(cost * (dep_rate / 100))),
        rand_fmt(cv_beg),
        rand_fmt(cv_end),
    ]
    sol = [
        f"Carrying value at beginning = Cost ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(acc_dep_beg)}) = {rand_fmt(cv_beg)}.",
        f"Depreciation = Carrying Value × {dep_rate}% = {rand_fmt(cv_beg)} × {dep_rate / 100:.2f} = {correct}.",
    ]
    hints = [
        "Diminishing balance method calculates depreciation on the carrying value, not the original cost.",
        f"Evaluate Carrying value = {rand_fmt(cost)} - {rand_fmt(acc_dep_beg)} carefully and verify the Rand amount.",
        f"Depreciation = {rand_fmt(cv_beg)} × 0,20 = {correct}.",
    ]
    return make_financial_statements_question(
        "18_tangible_assets_note_3_vehicles_depreciation_diminishing",
        "Vehicles Diminishing Balance Depreciation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(cv_beg, 0, 0, dep_year, cv_end),
        misconception_tags=["diminishing_balance_on_cost_error", "accumulated_depreciation_omission"],
    )


def _b19_equipment_straight_line(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    old_cost = rng.randint(25, 45) * 10_000
    dep_rate = 15
    months_new = 6
    new_cost = rng.randint(4, 10) * 10_000

    dep_old = int(old_cost * (dep_rate / 100))
    dep_new = int(new_cost * (dep_rate / 100) * (months_new / 12))
    total_dep = dep_old + dep_new

    prompt = (
        f"Polokwane Office Supplies Ltd depreciates equipment at {dep_rate}% per annum on the straight-line (cost) method.\n\n"
        f"- Equipment cost on 1 March 2023: {rand_fmt(old_cost)}\n"
        f"- New equipment purchased on 1 September 2023: {rand_fmt(new_cost)}\n"
        f"- Financial year-end: 28 February 2024\n\n"
        f"Calculate the total equipment depreciation for the year ended 28 February 2024."
    )
    correct = rand_fmt(total_dep)
    distractors = [
        rand_fmt(dep_old),
        rand_fmt(int((old_cost + new_cost) * (dep_rate / 100))),
        rand_fmt(total_dep + 5_000),
    ]
    sol = [
        f"Depreciation on existing equipment: {rand_fmt(old_cost)} × {dep_rate}% = {rand_fmt(dep_old)}.",
        f"New equipment owned for {months_new} months: {rand_fmt(new_cost)} × {dep_rate}% × ({months_new}/12) = {rand_fmt(dep_new)}.",
        f"Total depreciation = {rand_fmt(dep_old)} + {rand_fmt(dep_new)} = {correct}.",
    ]
    hints = [
        "Depreciate existing equipment for a full 12 months on cost.",
        f"Depreciate new equipment for {months_new} months ({months_new}/12).",
        f"{rand_fmt(dep_old)} + {rand_fmt(dep_new)} = {correct}.",
    ]
    return make_financial_statements_question(
        "19_tangible_assets_note_3_equipment_depreciation_cost",
        "Equipment Straight-Line Depreciation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(old_cost, new_cost, 0, total_dep, old_cost + new_cost - total_dep),
        misconception_tags=["time_pro_rata_depreciation_error", "straight_line_method_application"],
    )


def _b20_disposal_at_carrying_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.randint(15, 30) * 10_000
    acc_dep_start = rng.randint(5, 12) * 10_000
    current_dep = rng.randint(6, 18) * 1_000
    total_acc_dep = acc_dep_start + current_dep
    cv_disposal = cost - total_acc_dep

    prompt = (
        f"On 31 August 2024, Bloemfontein Logistics Ltd disposed of a delivery vehicle. The asset records reflect:\n"
        f"- Original cost: {rand_fmt(cost)}\n"
        f"- Accumulated depreciation on 1 March 2024 (beginning of year): {rand_fmt(acc_dep_start)}\n"
        f"- Depreciation calculated from 1 March 2024 to date of sale: {rand_fmt(current_dep)}\n\n"
        f"Refer to the fixed asset schedule. In Note 3 (Tangible Assets), disposals are recorded at carrying value.\n\n"
        f"Calculate the disposal value to be recorded in Note 3."
    )
    correct = rand_fmt(cv_disposal)
    distractors = [
        rand_fmt(cost),
        rand_fmt(cost - acc_dep_start),
        rand_fmt(total_acc_dep),
    ]
    sol = [
        f"Total accumulated depreciation on date of sale = {rand_fmt(acc_dep_start)} + {rand_fmt(current_dep)} = {rand_fmt(total_acc_dep)}.",
        f"Carrying value on date of sale = Cost ({rand_fmt(cost)}) - Total Accumulated Depreciation ({rand_fmt(total_acc_dep)}).",
        f"Disposal at carrying value = {rand_fmt(cost)} - {rand_fmt(total_acc_dep)} = {correct}.",
    ]
    hints = [
        "In Note 3, asset disposals are entered at carrying value on the date of sale.",
        "Add current year depreciation to opening accumulated depreciation before subtracting from cost.",
        f"{rand_fmt(cost)} - ({rand_fmt(acc_dep_start)} + {rand_fmt(current_dep)}) = {correct}.",
    ]
    return make_financial_statements_question(
        "20_tangible_assets_note_3_asset_disposal_at_carrying_value",
        "Asset Disposal at Carrying Value Note 3",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(cost - acc_dep_start, 0, cv_disposal, current_dep, 0),
        misconception_tags=["disposal_at_cost_error", "note_3_disposal_carrying_value"],
    )


def _b21_fixed_asset_schedule_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cv_beg = rng.randint(40, 80) * 50_000
    additions = rng.randint(10, 25) * 20_000
    disposals_cv = rng.randint(4, 12) * 10_000
    depreciation = rng.randint(8, 20) * 15_000
    cv_end = cv_beg + additions - disposals_cv - depreciation

    prompt = (
        f"The Tangible Assets schedule (Note 3) of Venda Holdings Ltd shows the following movements across all assets:\n\n"
        f"| Movement Item | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Carrying Value at beginning of year | {rand_fmt(cv_beg)} |\n"
        f"| Additions at cost | {rand_fmt(additions)} |\n"
        f"| Disposals at carrying value | {rand_fmt(disposals_cv)} |\n"
        f"| Depreciation for the year | {rand_fmt(depreciation)} |\n\n"
        f"Refer to the fixed asset schedule diagram. Calculate the total Carrying Value at the end of the year to be "
        f"disclosed on the Statement of Financial Position."
    )
    correct = rand_fmt(cv_end)
    distractors = [
        rand_fmt(cv_beg + additions),
        rand_fmt(cv_beg + additions - disposals_cv),
        rand_fmt(cv_end + disposals_cv),
    ]
    sol = [
        f"Formula: Closing C.V. = Opening C.V. + Additions at Cost - Disposals at C.V. - Depreciation.",
        f"Closing C.V. = {rand_fmt(cv_beg)} + {rand_fmt(additions)} - {rand_fmt(disposals_cv)} - {rand_fmt(depreciation)} = {correct}.",
    ]
    hints = [
        "Opening carrying value increases with additions and decreases with disposals and depreciation.",
        f"Evaluate {rand_fmt(cv_beg)} + {rand_fmt(additions)} - {rand_fmt(disposals_cv)} - {rand_fmt(depreciation)} carefully and verify the Rand amount.",
        "Make sure to subtract both disposals at carrying value and depreciation.",
    ]
    return make_financial_statements_question(
        "21_tangible_assets_note_3_full_schedule_reconciliation",
        "Tangible Assets Note 3 Schedule Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(cv_beg, additions, disposals_cv, depreciation, cv_end),
        misconception_tags=["note_3_reconciliation_sign_error", "closing_carrying_value_formula"],
    )


def _b22_fixed_deposit_split(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_fd = rng.randint(4, 9) * 100_000
    maturing_short = rng.randint(1, 3) * 100_000
    non_current_fd = total_fd - maturing_short

    prompt = (
        f"On 28 February 2024, Lowveld Investments Ltd holds a fixed deposit at Nedbank of {rand_fmt(total_fd)} at 8,5% p.a. interest.\n\n"
        f"Adjustment: An amount of {rand_fmt(maturing_short)} of this fixed deposit matures on 31 July 2024 (within 5 months of year-end).\n\n"
        f"Calculate the Non-Current Financial Asset amount to be shown under Non-Current Assets on the Balance Sheet."
    )
    correct = rand_fmt(non_current_fd)
    distractors = [
        rand_fmt(total_fd),
        rand_fmt(maturing_short),
        rand_fmt(total_fd + maturing_short),
    ]
    sol = [
        f"Fixed deposits maturing within 12 months of the balance sheet date are reclassified to Current Assets (Cash and cash equivalents).",
        f"Non-Current Financial Asset = Total Fixed Deposit ({rand_fmt(total_fd)}) - Maturing Portion ({rand_fmt(maturing_short)}) = {correct}.",
    ]
    hints = [
        "Any portion of a fixed deposit maturing within 12 months is a current asset.",
        f"Subtract the {rand_fmt(maturing_short)} maturing in July from the total {rand_fmt(total_fd)}.",
        f"{rand_fmt(total_fd)} - {rand_fmt(maturing_short)} = {correct}.",
    ]
    return make_financial_statements_question(
        "22_financial_assets_note_4_fixed_deposit_split",
        "Fixed Deposit Non-Current vs Current Split",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_fd * 4, total_fd * 3, total_fd),
        misconception_tags=["fixed_deposit_current_split_error", "note_4_financial_assets"],
    )


def _b23_inventories_note_5(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    trading_stock = rng.randint(40, 85) * 10_000
    consumables = rng.randint(8, 25) * 1_000
    total_inventories = trading_stock + consumables

    prompt = (
        f"Physical inventory counts for Kimberley Mining Supplies Ltd on 31 December 2024 revealed:\n\n"
        f"- Trading stock on hand: {rand_fmt(trading_stock)}\n"
        f"- Consumable stores on hand: {rand_fmt(consumables)}\n\n"
        f"Refer to the balance sheet structure. Calculate the total Inventories figure to be presented in Note 5 and on the Balance Sheet."
    )
    correct = rand_fmt(total_inventories)
    distractors = [
        rand_fmt(trading_stock),
        rand_fmt(trading_stock - consumables),
        rand_fmt(total_inventories + 20_000),
    ]
    sol = [
        f"Note 5 Inventories includes all stock assets on hand at year-end.",
        f"Total Inventories = Trading Stock ({rand_fmt(trading_stock)}) + Consumable Stores on hand ({rand_fmt(consumables)}) = {correct}.",
    ]
    hints = [
        "Note 5 Inventories combines trading stock and unused consumable stores on hand.",
        "Add both stock figures together.",
        f"{rand_fmt(trading_stock)} + {rand_fmt(consumables)} = {correct}.",
    ]
    return make_financial_statements_question(
        "23_inventories_note_5_trading_stock_and_consumables",
        "Inventories Note 5 Compilation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_inventories * 3, total_inventories * 2, total_inventories),
        misconception_tags=["consumables_on_hand_omission", "note_5_inventories_aggregation"],
    )


def _b24_net_debtors_note_6(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    gross_debtors = rng.randint(25, 55) * 10_000
    prov_pct = 5
    provision = int(gross_debtors * (prov_pct / 100))
    net_debtors = gross_debtors - provision

    prompt = (
        f"Extract from the accounting records of Limpopo Distributors Ltd on 28 February 2024:\n\n"
        f"- Debtors Control: {rand_fmt(gross_debtors)}\n"
        f"- Provision for Bad Debts: {prov_pct}% of debtors\n\n"
        f"Calculate the Net Debtors amount to be reported under Trade and Other Receivables in Note 6."
    )
    correct = rand_fmt(net_debtors)
    distractors = [
        rand_fmt(gross_debtors),
        rand_fmt(provision),
        rand_fmt(gross_debtors + provision),
    ]
    sol = [
        f"Provision for Bad Debts = {rand_fmt(gross_debtors)} × {prov_pct}% = {rand_fmt(provision)}.",
        f"Net Debtors = Gross Debtors - Provision for Bad Debts.",
        f"Net Debtors = {rand_fmt(gross_debtors)} - {rand_fmt(provision)} = {correct}.",
    ]
    hints = [
        "Net Debtors is gross debtors control minus the provision for bad debts.",
        f"Subtract {prov_pct}% of {rand_fmt(gross_debtors)}.",
        f"{rand_fmt(gross_debtors)} - {rand_fmt(provision)} = {correct}.",
    ]
    return make_financial_statements_question(
        "24_trade_and_other_receivables_note_6_trade_debtors",
        "Net Debtors Calculation Note 6",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(gross_debtors * 3, gross_debtors * 2, gross_debtors),
        misconception_tags=["provision_for_bad_debts_addition", "net_debtors_calculation"],
    )


def _b25_receivables_accruals_prepayments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    net_debtors = rng.randint(18, 40) * 10_000
    prepaid = rng.randint(6, 18) * 1_000
    accrued = rng.randint(8, 22) * 1_000
    total_receivables = net_debtors + prepaid + accrued

    prompt = (
        f"The year-end adjustments for Rustenburg Enterprises Ltd reveal the following current asset items on 30 June 2024:\n\n"
        f"- Net Trade Debtors: {rand_fmt(net_debtors)}\n"
        f"- Prepaid insurance for July 2024: {rand_fmt(prepaid)}\n"
        f"- Accrued interest on fixed deposit: {rand_fmt(accrued)}\n\n"
        f"Calculate the total Trade and Other Receivables for Note 6."
    )
    correct = rand_fmt(total_receivables)
    distractors = [
        rand_fmt(net_debtors),
        rand_fmt(net_debtors + prepaid - accrued),
        rand_fmt(net_debtors - prepaid + accrued),
    ]
    sol = [
        f"Trade and Other Receivables (Note 6) includes Net Debtors, Prepaid Expenses, and Accrued Income.",
        f"Total = Net Debtors ({rand_fmt(net_debtors)}) + Prepaid Expenses ({rand_fmt(prepaid)}) + Accrued Income ({rand_fmt(accrued)}) = {correct}.",
    ]
    hints = [
        "Both prepaid expenses and accrued income are receivables because they represent economic benefits owing to the business.",
        "Add all three receivable items together.",
        f"{rand_fmt(net_debtors)} + {rand_fmt(prepaid)} + {rand_fmt(accrued)} = {correct}.",
    ]
    return make_financial_statements_question(
        "25_trade_and_other_receivables_note_6_prepayments_and_accruals",
        "Trade and Other Receivables Prepayments and Accruals",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_receivables * 4, total_receivables * 3, total_receivables),
        misconception_tags=["prepaid_expense_liability_error", "note_6_receivables_composition"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_sales_and_debtors_allowances_net_turnover": _b01_sales_turnover,
    "02_cost_of_sales_and_gross_profit_with_markup": _b02_cost_of_sales_markup,
    "03_operating_income_fee_income_accrual": _b03_fee_income_accrual,
    "04_operating_income_rent_income_prepaid": _b04_rent_income_prepaid,
    "05_operating_income_bad_debts_recovered": _b05_bad_debts_recovered,
    "06_operating_income_profit_on_asset_disposal": _b06_profit_on_asset_disposal,
    "07_operating_expenses_directors_fees_accrual": _b07_directors_fees_accrual,
    "08_operating_expenses_audit_fees_allocation": _b08_audit_fees_allocation,
    "09_operating_expenses_salaries_and_wages_adjustments": _b09_salaries_adjustments,
    "10_operating_expenses_consumable_stores_used": _b10_consumable_stores,
    "11_operating_expenses_trading_stock_deficit_or_surplus": _b11_trading_stock_deficit,
    "12_operating_expenses_bad_debts_and_provision_adjustment": _b12_bad_debts_and_provision,
    "13_operating_profit_calculation": _b13_operating_profit,
    "14_interest_income_and_finance_costs_note_1": _b14_finance_costs_note_1,
    "15_income_tax_expense_and_net_profit_after_tax": _b15_income_tax_expense,
    "16_ordinary_share_dividends_note_2": _b16_ordinary_dividends_note_2,
    "17_tangible_assets_note_3_land_and_buildings": _b17_land_and_buildings,
    "18_tangible_assets_note_3_vehicles_depreciation_diminishing": _b18_vehicles_diminishing_balance,
    "19_tangible_assets_note_3_equipment_depreciation_cost": _b19_equipment_straight_line,
    "20_tangible_assets_note_3_asset_disposal_at_carrying_value": _b20_disposal_at_carrying_value,
    "21_tangible_assets_note_3_full_schedule_reconciliation": _b21_fixed_asset_schedule_reconciliation,
    "22_financial_assets_note_4_fixed_deposit_split": _b22_fixed_deposit_split,
    "23_inventories_note_5_trading_stock_and_consumables": _b23_inventories_note_5,
    "24_trade_and_other_receivables_note_6_trade_debtors": _b24_net_debtors_note_6,
    "25_trade_and_other_receivables_note_6_prepayments_and_accruals": _b25_receivables_accruals_prepayments,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

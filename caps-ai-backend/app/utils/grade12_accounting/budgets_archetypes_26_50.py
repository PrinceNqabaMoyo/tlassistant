"""Grade 12 Accounting: Budgets — Archetypes 26 to 50.

Covers:
- 26–30: Capital & Financing Cash Flows (Share issues, buy-backs, loan proceeds, capital repayments, interest).
- 31–38: Operating Overhead Expenses & Statutory Disbursements (Salaries, bonuses, capex, tax, dividends).
- 39–44: Cash Budget Synthesis & Liquidity Management (Receipts total, payments total, surplus/deficit, overdrafts).
- 45–46: Projected Income Statement (Gross profit, operating expenses, projected net profit).
- 47–50: Variance Analysis, Ethical Budgeting, Strategic Advisory & Comprehensive Master Cases.

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 3/01. Budgets.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .budgets_common import (
    COMPANIES,
    build_cash_budget_waterfall_svg,
    build_debtors_collection_schedule_svg,
    build_projected_bank_trajectory_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 26–30: CAPITAL & FINANCING CASH FLOWS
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


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Budgeting cash inflow from planned new ordinary share issues."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    shares = r.randint(40, 90) * 1000
    price = round(r.uniform(8.0, 15.0), 2)
    proceeds = int(round(shares * price))
    month = "August"

    q_text = (
        f"The board of **{company}** approves the issue of **{shares:,} new ordinary shares** in {month} 2026 "
        f"at an issue price of **R{price:.2f} per share** to fund capital expansion.\n\n"
        f"What amount must be recorded under **Cash Receipts** in the {month} Cash Budget?"
    )

    correct_str = rand_fmt(proceeds)
    dist_1 = rand_bracket_fmt(proceeds)
    dist_2 = rand_fmt(shares)
    dist_3 = rand_fmt(int(round(shares * 10.0)))

    options = [
        f"{correct_str} (Cash Receipt from new share capital)",
        f"{dist_1} (Entered under Cash Payments)",
        f"{dist_2} (Share count only)",
        f"R0 (Excluded from Cash Budget because shares affect equity only)",
    ]
    ans_idx = 0

    worked = (
        f"**New Share Issue Cash Inflow:**\n"
        f"• Number of shares issued = {shares:,}\n"
        f"• Issue price = R{price:.2f}\n"
        f"• **Proceeds from Shares Issued** = {shares:,} × R{price:.2f} = **{correct_str}**.\n"
        f"• Entered under **Cash Receipts** in the month of issue ({month})."
    )

    hints = make_hints(
        "Proceeds = Number of shares × Issue price.",
        "Share capital raised is a cash inflow (receipt).",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, receipts=proceeds + 800000)
    return finish("26_ordinary_shares_issued_cash_inflow", q_text, options, ans_idx, worked, hints, diag)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Budgeting total cash outflow for planned share repurchases from shareholders."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    shares = r.randint(25, 60) * 1000
    buyback_price = round(r.uniform(12.0, 18.0), 2)
    total_outflow = int(round(shares * buyback_price))
    month = "September"

    q_text = (
        f"**{company}** plans to repurchase **{shares:,} ordinary shares** from a deceased shareholder's estate "
        f"during {month} 2026 at an agreed price of **R{buyback_price:.2f} per share**.\n\n"
        f"What amount must be included under **Cash Payments** in the {month} Cash Budget?"
    )

    correct_str = rand_bracket_fmt(total_outflow)
    dist_1 = rand_fmt(total_outflow)
    dist_2 = rand_bracket_fmt(shares)
    dist_3 = rand_bracket_fmt(int(round(shares * 10.0)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Share Repurchase Cash Outflow:**\n"
        f"• Number of shares bought back = {shares:,}\n"
        f"• Repurchase price per share = R{buyback_price:.2f}\n"
        f"• **Total Cash Outflow** = {shares:,} × R{buyback_price:.2f} = **{correct_str}**.\n"
        f"• Entered under **Cash Payments** in {month}."
    )

    hints = make_hints(
        "Total cash paid = Shares repurchased × Buy-back price.",
        "Buying back shares uses cash, so show it as a cash payment in brackets.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, payments=total_outflow + 500000)
    return finish("27_share_buyback_capital_cash_outflow", q_text, options, ans_idx, worked, hints, diag)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Forecasting cash inflow from new long-term loan or mortgage bond proceeds."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    loan_val = r.randint(5, 12) * 100000
    month = "August"

    q_text = (
        f"To finance warehouse automation, **{company}** negotiates an additional mortgage loan of **{rand_fmt(loan_val)}** "
        f"with FNB, scheduled to be disbursed into the current account on 15 {month} 2026.\n\n"
        f"Where and how is this reflected in the Cash Budget?"
    )

    correct_str = rand_fmt(loan_val)

    options = [
        f"Under Cash Receipts in {month}: Loan proceeds of {correct_str}",
        f"Under Cash Payments in {month}: Loan liability of {rand_bracket_fmt(loan_val)}",
        f"Excluded from the Cash Budget because loans are long-term liabilities",
        f"Spread equally over 12 months as operating revenue",
    ]
    ans_idx = 0

    worked = (
        f"**Loan Inflow in Cash Budget:**\n"
        f"• When bank funds are disbursed, physical cash enters the bank account.\n"
        f"• Disclosed under **Cash Receipts** in the month of disbursement ({month}): **{correct_str}**."
    )

    hints = make_hints(
        "Receiving loan funds increases the bank balance.",
        "Record as a receipt in the month disbursed.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, receipts=loan_val + 500000)
    return finish("28_long_term_loan_receipts_inflow", q_text, options, ans_idx, worked, hints, diag)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Budgeting monthly capital repayments of long-term borrowings."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    monthly_repayment = r.randint(25, 55) * 1000

    q_text = (
        f"**{company}**'s loan agreement requires a fixed **capital repayment of {rand_fmt(monthly_repayment)} per month** "
        f"to reduce the principal loan balance. Interest is billed and paid separately.\n\n"
        f"How is this monthly capital repayment presented in the Cash Budget and Projected Income Statement respectively?"
    )

    correct_str = rand_bracket_fmt(monthly_repayment)

    options = [
        f"Cash Budget: Cash Payment of {correct_str} | Projected Income Statement: Excluded (capital liability reduction, not an expense).",
        f"Cash Budget: Excluded | Projected Income Statement: Operating Expense of {rand_fmt(monthly_repayment)}.",
        f"Cash Budget: Cash Payment of {correct_str} | Projected Income Statement: Operating Expense of {rand_fmt(monthly_repayment)}.",
        f"Cash Budget: Excluded | Projected Income Statement: Excluded entirely.",
    ]
    ans_idx = 0

    worked = (
        f"**Loan Capital Repayment Treatment:**\n"
        f"1. **Cash Budget:** Physical cash leaves the bank each month. Recorded under **Cash Payments** as **{correct_str}**.\n"
        f"2. **Projected Income Statement:** Capital repayments reduce a liability ($L-$), they are **not expenses** and do not affect profit."
    )

    hints = make_hints(
        "Paying off a loan principal uses cash, but is not an income statement expense.",
        "Cash Budget = payment; Income Statement = excluded.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("29_loan_repayment_capital_outflow", q_text, options, ans_idx, worked, hints, diag)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Calculating and budgeting monthly loan interest payments."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    loan_bal = r.randint(12, 24) * 100000
    annual_rate = 12  # 12% p.a.
    monthly_interest = int(round(loan_bal * (annual_rate / 100.0) / 12.0))

    q_text = (
        f"On 1 July 2026, **{company}**'s loan balance is **{rand_fmt(loan_bal)}**. "
        f"Interest is charged at **{annual_rate}% per annum** and paid at the end of each month.\n\n"
        f"Calculate the **monthly interest payment** to be included under Cash Payments in the Cash Budget."
    )

    correct_str = rand_bracket_fmt(monthly_interest)
    dist_1 = rand_bracket_fmt(int(round(loan_bal * 0.12)))
    dist_2 = rand_fmt(monthly_interest)
    dist_3 = rand_bracket_fmt(monthly_interest * 2)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Monthly Loan Interest Calculation:**\n"
        f"• Loan balance: {rand_fmt(loan_bal)}\n"
        f"• Interest rate: {annual_rate}% p.a.\n"
        f"• **Monthly Interest Paid** = {rand_fmt(loan_bal)} × 12% ÷ 12 = **{correct_str}**.\n"
        f"• Disclosed under **Cash Payments** in the Cash Budget and as Finance Costs in the Projected Income Statement."
    )

    hints = make_hints(
        "Monthly interest = Loan balance × 12% ÷ 12.",
        "Interest is a monthly cash payment.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("30_loan_interest_expense_cash_payment", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 31–38: OPERATING OVERHEAD EXPENSES & STATUTORY DISBURSEMENTS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Forecasting salaries and wages incorporating annual percentage salary increments."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    curr_salary = r.randint(18, 35) * 10000
    inc_pct = r.choice([6, 7, 8, 10])
    new_salary = int(round(curr_salary * (1.0 + inc_pct / 100.0)))

    q_text = (
        f"**{company}** pays total salaries and wages of **{rand_fmt(curr_salary)} per month**. "
        f"In terms of union negotiations, all employees receive an **annual salary increment of {inc_pct}% "
        f"effective from 1 August 2026**.\n\n"
        f"What amounts must be budgeted for Salaries and Wages in July and August respectively?"
    )

    options = [
        f"July: {rand_bracket_fmt(curr_salary)} | August: {rand_bracket_fmt(new_salary)}",
        f"July: {rand_bracket_fmt(new_salary)} | August: {rand_bracket_fmt(new_salary)}",
        f"July: {rand_bracket_fmt(curr_salary)} | August: {rand_bracket_fmt(curr_salary)}",
        f"July: {rand_bracket_fmt(curr_salary)} | August: {rand_bracket_fmt(curr_salary + inc_pct * 1000)}",
    ]
    ans_idx = 0

    worked = (
        f"**Salary Increment Calculation:**\n"
        f"• July Salaries (pre-increase): **{rand_bracket_fmt(curr_salary)}**\n"
        f"• August Salaries = {rand_fmt(curr_salary)} × (1 + {inc_pct}%) = {rand_fmt(curr_salary)} × {1.0 + inc_pct/100:.2f} = **{rand_bracket_fmt(new_salary)}**."
    )

    hints = make_hints(
        "July is at the old rate.",
        f"August increases by {inc_pct}%: Old salary × (1 + {inc_pct/100:.2f}).",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("31_salaries_and_wages_annual_increase", q_text, options, ans_idx, worked, hints, diag)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Budgeting 13th cheque / annual employee bonuses in a specific month."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    monthly_salaries = r.randint(25, 45) * 10000
    december_total = monthly_salaries * 2  # double salary in December

    q_text = (
        f"**{company}** pays regular monthly salaries of **{rand_fmt(monthly_salaries)}**. "
        f"In December, all employees receive a **13th cheque (annual bonus equal to one month's basic salary)**.\n\n"
        f"What is the total cash payment for Salaries and Bonuses to be budgeted in the **December Cash Budget**?"
    )

    correct_str = rand_bracket_fmt(december_total)
    dist_1 = rand_bracket_fmt(monthly_salaries)
    dist_2 = rand_bracket_fmt(int(round(monthly_salaries * 1.5)))
    dist_3 = rand_fmt(december_total)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**13th Cheque Bonus Calculation:**\n"
        f"• Regular December salary = {rand_fmt(monthly_salaries)}\n"
        f"• 13th cheque bonus = {rand_fmt(monthly_salaries)}\n"
        f"• **Total December Cash Payment** = {rand_fmt(monthly_salaries)} × 2 = **{correct_str}**."
    )

    hints = make_hints(
        "December payment = Regular salary + Bonus (one full extra month).",
        "Multiply regular monthly salary by 2.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, payments=december_total + 800000)
    return finish("32_salaries_bonus_thirteenth_cheque", q_text, options, ans_idx, worked, hints, diag)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Budgeting fixed monthly executive and non-executive directors' fees."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    fees = r.randint(35, 75) * 1000

    q_text = (
        f"The board of **{company}** comprises 4 non-executive directors whose fees are fixed at "
        f"**{rand_fmt(fees)} in total per month**, paid on the 28th of each month.\n\n"
        f"How is this recorded in the quarterly Cash Budget (July, August, September)?"
    )

    correct_str = rand_bracket_fmt(fees)

    options = [
        f"A fixed cash payment of {correct_str} under Payments in each of the three months (July, August, September).",
        f"A lump-sum cash payment of {rand_bracket_fmt(fees * 3)} in September only.",
        f"Excluded from the Cash Budget because directors' fees are paid from dividends.",
        f"Recorded under Cash Receipts as corporate governance contributions.",
    ]
    ans_idx = 0

    worked = (
        f"**Directors' Fees in Cash Budget:**\n"
        f"• Directors' fees are fixed operating cash disbursements paid each month: **{correct_str}** in July, **{correct_str}** in August, and **{correct_str}** in September."
    )

    hints = make_hints(
        "Directors' fees are a regular monthly cash outflow.",
        "Enter in each month's payments column.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("33_directors_fees_cash_payments", q_text, options, ans_idx, worked, hints, diag)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Forecasting variable operating expenses linked to turnover."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    sales = r.randint(15, 30) * 100000
    comm_pct = 4.0
    delivery_pct = 2.5
    tot_var_pct = comm_pct + delivery_pct
    var_exp = int(round(sales * (tot_var_pct / 100.0)))

    q_text = (
        f"**{company}** incurs variable operating expenses directly proportional to sales:\n"
        f"• Sales commission: 4,0% of total sales\n"
        f"• Delivery packaging & fuel: 2,5% of total sales\n"
        f"Projected sales for the month are **{rand_fmt(sales)}**.\n\n"
        f"Calculate the **total variable operating expenses** to be paid in cash during the month."
    )

    correct_str = rand_bracket_fmt(var_exp)
    dist_1 = rand_bracket_fmt(int(round(sales * 0.04)))
    dist_2 = rand_fmt(var_exp)
    dist_3 = rand_bracket_fmt(int(round(sales * 0.025)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Variable Expense Calculation:**\n"
        f"• Total variable percentage = 4,0% + 2,5% = 6,5%\n"
        f"• **Variable Expenses Paid** = {rand_fmt(sales)} × 6,5% = **{correct_str}**."
    )

    hints = make_hints(
        "Sum the variable percentages: 4.0% + 2.5% = 6.5%.",
        "Multiply total sales by 6.5%.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("34_operating_expenses_variable_ratio", q_text, options, ans_idx, worked, hints, diag)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Budgeting fixed overheads (rent, insurance, audit fees)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    rent = r.randint(25, 45) * 1000
    insurance = r.randint(8, 15) * 1000
    audit_fees = r.randint(10, 20) * 1000
    total_fixed = rent + insurance + audit_fees

    q_text = (
        f"The fixed monthly administrative overheads of **{company}** are:\n"
        f"• Rent expense: {rand_fmt(rent)}\n"
        f"• Insurance premiums: {rand_fmt(insurance)}\n"
        f"• Audit & accounting retainers: {rand_fmt(audit_fees)}\n\n"
        f"Calculate the **total monthly fixed overhead disbursements** for the Cash Budget."
    )

    correct_str = rand_bracket_fmt(total_fixed)
    dist_1 = rand_fmt(total_fixed)
    dist_2 = rand_bracket_fmt(rent + insurance)
    dist_3 = rand_bracket_fmt(total_fixed + 5000)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Overheads Total:**\n"
        f"• Total = {rand_fmt(rent)} + {rand_fmt(insurance)} + {rand_fmt(audit_fees)} = **{correct_str}**."
    )

    hints = make_hints(
        "Add rent + insurance + audit retainers.",
        "Show total outflow in brackets under Cash Payments.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("35_operating_expenses_fixed_escalation", q_text, options, ans_idx, worked, hints, diag)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Budgeting cash outflows for fixed asset additions (delivery vehicles, machinery)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    vehicle_cost = r.randint(35, 75) * 10000
    deposit_pct = 20
    deposit_paid = int(round(vehicle_cost * (deposit_pct / 100.0)))
    month = "August"

    q_text = (
        f"In {month} 2026, **{company}** will purchase a new refrigerated delivery truck costing **{rand_fmt(vehicle_cost)}**. "
        f"A **{deposit_pct}% cash deposit** is paid upon delivery in {month}, and the balance is financed via an installment sale.\n\n"
        f"What amount must be recorded under **Cash Payments** in the {month} Cash Budget?"
    )

    correct_str = rand_bracket_fmt(deposit_paid)
    dist_1 = rand_bracket_fmt(vehicle_cost)
    dist_2 = rand_fmt(deposit_paid)
    dist_3 = rand_bracket_fmt(vehicle_cost - deposit_paid)

    options = [
        f"{correct_str} (The actual cash deposit paid in {month})",
        f"{dist_1} (The full purchase price of the vehicle)",
        f"{dist_3} (The financed balance)",
        f"R0 (Capital expenditure is excluded from cash budgets)",
    ]
    ans_idx = 0

    worked = (
        f"**Capex Cash Outflow:**\n"
        f"• Vehicle cost = {rand_fmt(vehicle_cost)}\n"
        f"• Cash deposit ({deposit_pct}%) = {rand_fmt(vehicle_cost)} × {deposit_pct}% = **{correct_str}**.\n"
        f"• Only the physical cash paid in {month} ({correct_str}) enters the Cash Budget."
    )

    hints = make_hints(
        "Only the cash paid enters the Cash Budget.",
        "Calculate the 20% deposit.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("36_capital_expenditure_equipment_vehicle", q_text, options, ans_idx, worked, hints, diag)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Budgeting semi-annual provisional corporate tax payments to SARS."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    tax_payment = r.randint(45, 95) * 1000
    month = "August"

    q_text = (
        f"**{company}**'s financial year ends on 28 February. In terms of the Income Tax Act, the company "
        f"must pay its **first provisional tax payment of {rand_fmt(tax_payment)} to SARS in {month} 2026**.\n\n"
        f"How is this payment treated in the quarterly Cash Budget (July, August, September)?"
    )

    correct_str = rand_bracket_fmt(tax_payment)

    options = [
        f"Reflected as a cash payment of {correct_str} under Payments in {month} only; R0 in July and September.",
        f"Divided by 3 and reflected as a payment of {rand_bracket_fmt(tax_payment // 3)} in each of the three months.",
        f"Excluded from the Cash Budget because tax is calculated only at year-end.",
        f"Recorded under Cash Receipts as a SARS rebate.",
    ]
    ans_idx = 0

    worked = (
        f"**Provisional Tax Payment Timing:**\n"
        f"1. Provisional tax is payable semi-annually (first payment in Month 6 = August).\n"
        f"2. Cash budgets reflect cash when it actually moves. Therefore, the full payment of **{correct_str}** "
        f"appears under **Cash Payments in August only**."
    )

    hints = make_hints(
        "Cash budgets show payments in the exact month they are made.",
        "August has the full payment; July and September have R0.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("37_provisional_income_tax_payments", q_text, options, ans_idx, worked, hints, diag)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Budgeting cash payments for interim and final dividends to ordinary shareholders."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    shares = 300000
    dps_cents = 45  # 45 cents
    total_div = int(round(shares * (dps_cents / 100.0)))
    month = "September"

    q_text = (
        f"On 30 {month} 2026, **{company}** will pay an **interim dividend of {dps_cents} cents per share** "
        f"to holders of its **{shares:,} issued ordinary shares**.\n\n"
        f"What is the total cash outflow to be budgeted under **Dividends Paid** in the {month} Cash Budget?"
    )

    correct_str = rand_bracket_fmt(total_div)
    dist_1 = rand_fmt(total_div)
    dist_2 = rand_bracket_fmt(shares)
    dist_3 = rand_bracket_fmt(int(round(shares * 0.20)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Interim Dividends Cash Payment:**\n"
        f"• Number of issued shares = {shares:,}\n"
        f"• Dividend per share = {dps_cents} cents = R{dps_cents/100:.2f}\n"
        f"• **Dividends Paid** = {shares:,} × R{dps_cents/100:.2f} = **{correct_str}**.\n"
        f"• Recorded as a cash outflow under Payments in {month}."
    )

    hints = make_hints(
        "Total dividend = Shares × DPS (in rands).",
        "300 000 shares × R0.45.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, payments=total_div + 600000)
    return finish("38_dividends_paid_interim_final_budget", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 39–44: CASH BUDGET SYNTHESIS & LIQUIDITY MANAGEMENT
# =====================================================================

def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Calculating total projected cash receipts for each budget month."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    cash_sales = r.randint(6, 12) * 100000
    debtor_coll = r.randint(4, 9) * 100000
    rent_inc = r.randint(15, 30) * 1000
    tot_receipts = cash_sales + debtor_coll + rent_inc

    q_text = (
        f"For the month of July, **{company}** projects the following cash receipts:\n"
        f"• Cash sales: {rand_fmt(cash_sales)}\n"
        f"• Collections from debtors: {rand_fmt(debtor_coll)}\n"
        f"• Rent income: {rand_fmt(rent_inc)}\n\n"
        f"Calculate **Total Projected Cash Receipts** for July."
    )

    correct_str = rand_fmt(tot_receipts)
    dist_1 = rand_fmt(cash_sales + debtor_coll)
    dist_2 = rand_fmt(tot_receipts + 50000)
    dist_3 = rand_bracket_fmt(tot_receipts)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Total Receipts:**\n"
        f"• Cash sales ({rand_fmt(cash_sales)}) + Debtors collections ({rand_fmt(debtor_coll)}) + Rent ({rand_fmt(rent_inc)}) = **{correct_str}**."
    )

    hints = make_hints(
        "Sum all three receipts components.",
        "Total = Cash sales + Debtors collections + Rent.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, receipts=tot_receipts)
    return finish("39_monthly_cash_budget_receipts_total", q_text, options, ans_idx, worked, hints, diag)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Calculating total projected cash payments for each budget month."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    creditors = r.randint(4, 8) * 100000
    salaries = r.randint(3, 6) * 100000
    overheads = r.randint(8, 18) * 10000
    tot_payments = creditors + salaries + overheads

    q_text = (
        f"In the July Cash Budget of **{company}**, planned disbursements comprise:\n"
        f"• Payments to trade creditors: {rand_fmt(creditors)}\n"
        f"• Salaries and wages: {rand_fmt(salaries)}\n"
        f"• Operating overheads & interest: {rand_fmt(overheads)}\n\n"
        f"Calculate **Total Projected Cash Payments** for July."
    )

    correct_str = rand_bracket_fmt(tot_payments)
    dist_1 = rand_fmt(tot_payments)
    dist_2 = rand_bracket_fmt(creditors + salaries)
    dist_3 = rand_bracket_fmt(tot_payments + 40000)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Total Payments:**\n"
        f"• Creditors ({rand_fmt(creditors)}) + Salaries ({rand_fmt(salaries)}) + Overheads ({rand_fmt(overheads)}) = **{correct_str}**."
    )

    hints = make_hints(
        "Sum all payment outflows.",
        "Total payments are enclosed in brackets.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, payments=tot_payments)
    return finish("40_monthly_cash_budget_payments_total", q_text, options, ans_idx, worked, hints, diag)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Calculating net monthly cash surplus or deficit."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    receipts = r.randint(14, 24) * 100000
    payments = r.randint(12, 22) * 100000
    net_diff = receipts - payments

    is_surplus = net_diff >= 0
    correct_str = rand_fmt(net_diff) if is_surplus else rand_bracket_fmt(net_diff)
    label = "Net Cash Surplus" if is_surplus else "Net Cash Deficit"

    q_text = (
        f"The Cash Budget of **{company}** for August reflects:\n"
        f"• Total Projected Receipts: {rand_fmt(receipts)}\n"
        f"• Total Projected Payments: {rand_bracket_fmt(payments)}\n\n"
        f"Calculate the **Net Cash Surplus (or Deficit)** for August."
    )

    dist_1 = rand_bracket_fmt(abs(net_diff)) if is_surplus else rand_fmt(abs(net_diff))
    dist_2 = rand_fmt(receipts + payments)
    dist_3 = rand_fmt(receipts)

    options = [
        f"{correct_str} ({label})",
        f"{dist_1} (Inverted sign)",
        f"{dist_2} (Sum of receipts and payments)",
        f"{dist_3} (Receipts only)",
    ]
    ans_idx = 0

    worked = (
        f"**Net Cash Movement:**\n"
        f"• Total Receipts: {rand_fmt(receipts)}\n"
        f"• Less: Total Payments: ({rand_fmt(payments)})\n"
        f"• **{label}** = {rand_fmt(receipts)} - {rand_fmt(payments)} = **{correct_str}**."
    )

    hints = make_hints(
        "Net movement = Total Receipts minus Total Payments.",
        "Positive is a surplus; negative in brackets is a deficit.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, receipts=receipts, payments=payments)
    return finish("41_monthly_cash_surplus_or_deficit", q_text, options, ans_idx, worked, hints, diag)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Calculating closing bank balances: Opening balance + Net surplus/(deficit) = Closing balance."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    open_bank = r.randint(8, 25) * 10000
    surplus_deficit = r.choice([-1, 1]) * r.randint(4, 15) * 10000
    close_bank = open_bank + surplus_deficit

    q_text = (
        f"The Cash Budget of **{company}** for July shows:\n"
        f"• Bank balance on 1 July (Opening favourable balance): {rand_fmt(open_bank)}\n"
        f"• Net cash movement for July: {rand_fmt(surplus_deficit) if surplus_deficit >= 0 else rand_bracket_fmt(surplus_deficit)}\n\n"
        f"What is the projected **Closing Bank Balance on 31 July**?"
    )

    correct_str = rand_fmt(close_bank) if close_bank >= 0 else rand_bracket_fmt(close_bank)
    dist_1 = rand_fmt(open_bank - surplus_deficit)
    dist_2 = rand_fmt(open_bank)
    dist_3 = rand_bracket_fmt(abs(close_bank))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Closing Bank Calculation:**\n"
        f"• Opening Bank Balance = {rand_fmt(open_bank)}\n"
        f"• Plus: Net Cash Movement = {rand_fmt(surplus_deficit) if surplus_deficit >= 0 else rand_bracket_fmt(surplus_deficit)}\n"
        f"• **Closing Bank Balance** = {rand_fmt(open_bank)} + ({surplus_deficit}) = **{correct_str}**."
    )

    hints = make_hints(
        "Closing Bank = Opening Bank + Net Surplus / (Deficit).",
        "Add net inflow or subtract net outflow.",
        worked,
    )

    diag = build_projected_bank_trajectory_svg(r, company, open_bal=open_bank, m1_close=close_bank, m2_close=close_bank + 50000, m3_close=close_bank + 120000)
    return finish("42_bank_balance_trajectory_month_by_month", q_text, options, ans_idx, worked, hints, diag)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Identifying months of cash deficit and determining required bank overdraft limits."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    deficit = r.randint(18, 45) * 10000
    safe_limit = deficit + 50000

    q_text = (
        f"The Cash Budget of **{company}** projects that the bank balance will sink to a **net deficit "
        f"of {rand_bracket_fmt(deficit)} in September** due to bulk stock purchases and tax payments.\n\n"
        f"What proactive financial management measure must the Chief Financial Officer take?"
    )

    options = [
        f"Apply to the commercial bank in July for an authorized temporary overdraft facility of at least {rand_fmt(safe_limit)} to prevent cheques from bouncing.",
        f"Wait until the cheques bounce in September before contacting the bank manager.",
        f"Falsify sales forecasts in the budget to disguise the projected overdraft.",
        f"Immediately liquidate the company's productive assets at public auction.",
    ]
    ans_idx = 0

    worked = (
        f"**Overdraft Facility Management:**\n"
        f"1. A primary objective of the Cash Budget is to forecast liquidity deficits **before they occur**.\n"
        f"2. By identifying a {rand_bracket_fmt(deficit)} deficit months in advance, management can negotiate an authorized "
        f"overdraft facility of {rand_fmt(safe_limit)} at competitive prime rates, avoiding dishonoured payments and supplier disruption."
    )

    hints = make_hints(
        "A budget warns of future deficits in advance.",
        "Negotiate a bank overdraft facility before the deficit hits.",
        worked,
    )

    diag = build_projected_bank_trajectory_svg(r, company, open_bal=100000, m1_close=50000, m2_close=-deficit, m3_close=100000)
    return finish("43_bank_overdraft_facility_management", q_text, options, ans_idx, worked, hints, diag)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Formulating corrective measures to eliminate projected cash deficits."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"**{company}** forecasts a severe cash deficit for the next three months. "
        f"Which combination of corrective actions will effectively alleviate this cash deficit?"
    )

    options = [
        "Offer early settlement discounts to accelerate debtor collections, postpone non-essential capital asset purchases, and negotiate extended 60-day credit terms with suppliers.",
        "Increase executive and administrative staff salaries by 20% and double all interim dividend payments to shareholders.",
        "Discontinue all trade credit facilities to customers immediately and write off all unsold trading stock to zero.",
        "Refuse to pay municipal property rates, electricity tariffs, and SARS provisional tax assessments indefinitely.",
    ]
    ans_idx = 0

    worked = (
        f"**Corrective Measures for Cash Deficits:**\n"
        f"1. **Accelerate Inflows:** Offer discounts (5% in 10 days) to turn debtors into immediate cash.\n"
        f"2. **Defer Outflows:** Postpone capex (e.g. buying delivery vans) to a future period when cash recovers.\n"
        f"3. **Negotiate:** Request extended payment terms from major suppliers to delay cash disbursements."
    )

    hints = make_hints(
        "Speed up cash coming in, slow down cash going out.",
        "Incentivize debtors to pay early and defer capital expenditure.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("44_corrective_action_for_cash_shortfall", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 45–46: PROJECTED INCOME STATEMENT
# =====================================================================

def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Compiling Projected Income Statement: Projected Sales - Projected Cost of Sales = Gross Profit."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    sales = r.randint(18, 36) * 100000
    markup = 50
    cos = int(round(sales / 1.50))
    gp = sales - cos

    q_text = (
        f"In compiling the Projected Income Statement for **{company}**, budgeted sales are **{rand_fmt(sales)}** "
        f"at a uniform mark-up of **50% on cost**.\n\n"
        f"Calculate the **Projected Gross Profit** for the period."
    )

    correct_str = rand_fmt(gp)
    dist_1 = rand_fmt(cos)
    dist_2 = rand_fmt(sales // 2)
    dist_3 = rand_fmt(sales)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Projected Gross Profit Calculation:**\n"
        f"• Cost of Sales = {rand_fmt(sales)} ÷ 1.50 = {rand_fmt(cos)}\n"
        f"• **Gross Profit** = Sales ({rand_fmt(sales)}) - Cost of Sales ({rand_fmt(cos)}) = **{correct_str}**."
    )

    hints = make_hints(
        "Cost of Sales = Sales ÷ 1.50.",
        "Gross Profit = Sales minus Cost of Sales.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("45_projected_income_statement_gross_profit", q_text, options, ans_idx, worked, hints, diag)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Compiling Projected Income Statement: Gross Profit + Other Income - Operating Expenses = Net Profit."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    gp = r.randint(8, 16) * 100000
    other_income = r.randint(4, 9) * 10000
    op_expenses = r.randint(4, 9) * 100000  # includes non-cash depreciation and bad debts
    finance_costs = r.randint(3, 7) * 10000
    net_profit = gp + other_income - op_expenses - finance_costs

    q_text = (
        f"The Projected Income Statement of **{company}** for the quarter reflects:\n"
        f"• Gross Profit: {rand_fmt(gp)}\n"
        f"• Other Operating Income (Rent & commission): {rand_fmt(other_income)}\n"
        f"• Operating Expenses (including depreciation of R40 000 and bad debts of R25 000): {rand_bracket_fmt(op_expenses)}\n"
        f"• Finance costs: {rand_bracket_fmt(finance_costs)}\n\n"
        f"Calculate the **Projected Net Profit before tax** for the quarter."
    )

    correct_str = rand_fmt(net_profit)
    dist_1 = rand_fmt(gp - op_expenses)
    dist_2 = rand_fmt(gp + other_income - op_expenses)
    dist_3 = rand_bracket_fmt(abs(net_profit))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Projected Net Profit Calculation:**\n"
        f"• Gross Profit: {rand_fmt(gp)}\n"
        f"• Add: Other Income: +{rand_fmt(other_income)}\n"
        f"• Less: Operating Expenses: ({rand_fmt(op_expenses)})\n"
        f"• Less: Finance Costs: ({rand_fmt(finance_costs)})\n"
        f"• **Projected Net Profit before Tax** = {rand_fmt(gp)} + {rand_fmt(other_income)} - {rand_fmt(op_expenses)} - {rand_fmt(finance_costs)} = **{correct_str}**.\n\n"
        f"*(Notice: In the Projected Income Statement, non-cash expenses like depreciation and bad debts ARE included).* "
    )

    hints = make_hints(
        "Net Profit = Gross Profit + Other Income - Operating Expenses - Finance Costs.",
        "Operating expenses already include depreciation and bad debts.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("46_projected_income_statement_net_profit", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 47–50: VARIANCE ANALYSIS, ETHICAL BUDGETING & MASTER CASES
# =====================================================================

def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Calculating and analyzing variance between budgeted figures and actual financial results."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    budgeted_sales = 1000000
    actual_sales = 850000
    variance_sales = actual_sales - budgeted_sales  # -150 000 Unfavourable

    budgeted_adv = 20000
    actual_adv = 28000
    variance_adv = actual_adv - budgeted_adv  # +8 000 Unfavourable (overspent)

    q_text = (
        f"**{company}** compared budgeted and actual figures for August:\n"
        f"• Sales: Budgeted {rand_fmt(budgeted_sales)} | Actual {rand_fmt(actual_sales)}\n"
        f"• Advertising: Budgeted {rand_fmt(budgeted_adv)} | Actual {rand_fmt(actual_adv)}\n\n"
        f"Evaluate the **variances** and provide managerial feedback."
    )

    options = [
        "Both variances are Unfavourable: Sales fell short by R150 000 (15%), while Advertising overspent by R8 000 (40%); despite spending more on advertising, sales declined, indicating an ineffective marketing campaign.",
        "Both variances are Favourable overall because the company conserved stock inventory and expanded its marketing advertising reach.",
        "The Sales variance is Favourable (R150 000 above target) while the Advertising variance is Unfavourable (R8 000 overspent).",
        "Budget variances of less than 50% are automatically immaterial under IFRS and require zero managerial investigation.",
    ]
    ans_idx = 0

    worked = (
        f"**Variance Analysis:**\n"
        f"1. **Sales Variance:** Actual ({rand_fmt(actual_sales)}) < Budget ({rand_fmt(budgeted_sales)}) = **R150 000 Unfavourable (U)**.\n"
        f"2. **Advertising Variance:** Actual ({rand_fmt(actual_adv)}) > Budget ({rand_fmt(budgeted_adv)}) = **R8 000 Unfavourable (U)** (cost overrun).\n"
        f"3. **Managerial Evaluation:** Overspending on advertising failed to generate the targeted sales volume, highlighting poor campaign execution."
    )

    hints = make_hints(
        "Lower sales than budget is Unfavourable.",
        "Higher expense than budget is also Unfavourable.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("47_variance_analysis_budget_vs_actual", q_text, options, ans_idx, worked, hints, diag)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Ethical budgeting under King IV: identifying budget slack and expense padding."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"During the budget compilation of **{company}**, the branch manager deliberately inflated projected "
        f"travel and entertainment expenses by 30% ('budget slack' or 'padding') and understated expected sales targets "
        f"so that his branch would easily achieve performance bonuses.\n\n"
        f"How does this practice violate **King IV ethical governance principles**, and what is its negative impact?"
    )

    options = [
        "It violates Integrity and Transparency; budget padding misallocates scarce corporate capital, distorts financial forecasts, and rewards artificial performance rather than genuine value creation.",
        "It is standard, encouraged practice under King IV to build contingency reserves.",
        "It reduces the company's liability for South African corporate income tax legally.",
        "It provides external auditors with higher assurance during substantive testing.",
    ]
    ans_idx = 0

    worked = (
        f"**Ethical Budgeting & King IV:**\n"
        f"1. **Budget Slack (Padding):** Intentionally overstating expenses or understating revenues breaches the ethical duties of **Integrity, Transparency, and Accountability**.\n"
        f"2. **Corporate Damage:** Corporate resources are tied up in unnecessary allowances, realistic profit planning is sabotaged, and executive bonuses are paid for fictitious outperformance."
    )

    hints = make_hints(
        "King IV demands honesty, transparency, and ethical leadership.",
        "Padding budgets to earn easy bonuses is an unethical breach of integrity.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("48_budget_slack_and_ethical_forecasting", q_text, options, ans_idx, worked, hints, diag)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Drafting executive memo to the Board of Directors advising on expansion funding."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The Cash Budget of **{company}** reveals healthy projected closing cash surpluses of over R2 500 000 "
        f"across all quarters, while the bank overdraft facility sits idle at 0% utilization.\n\n"
        f"What strategic recommendation should the financial director submit in the executive board memo?"
    )

    options = [
        "Invest surplus cash in short-term interest-bearing money market instruments to earn revenue, or deploy the capital to fund high-ROI fixed asset expansion without borrowing.",
        "Leave all surplus cash in a zero-interest current checking account indefinitely.",
        "Immediately take out a R10 million bank loan to increase cash holdings.",
        "Distribute 100% of cash surpluses as cash gifts to executive directors.",
    ]
    ans_idx = 0

    worked = (
        f"**Strategic Cash Management Advisory:**\n"
        f"1. Idle cash in a current account loses purchasing power through inflation and earns zero return.\n"
        f"2. **Recommendation:** Place surplus operational cash into high-yield call accounts or short-term fixed deposits to earn interest income, or self-fund capital expenditure to avoid expensive bank debt."
    )

    hints = make_hints(
        "Large cash reserves should not sit idle in zero-interest accounts.",
        "Invest in money market accounts or fund productive expansion.",
        worked,
    )

    diag = build_projected_bank_trajectory_svg(r, company, open_bal=1500000, m1_close=2000000, m2_close=2500000, m3_close=3000000)
    return finish("49_strategic_cash_forecast_board_memo", q_text, options, ans_idx, worked, hints, diag)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: Complete debtors schedule, creditors schedule, 3-month cash budget."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    # Master calibrated numbers
    open_bank = 150000
    receipts_m1 = 1800000
    payments_m1 = 1600000
    surplus_m1 = receipts_m1 - payments_m1  # 200 000
    close_m1 = open_bank + surplus_m1       # 350 000

    receipts_m2 = 2100000
    payments_m2 = 1900000
    surplus_m2 = receipts_m2 - payments_m2  # 200 000
    close_m2 = close_m1 + surplus_m2       # 550 000

    receipts_m3 = 2400000
    payments_m3 = 2150000
    surplus_m3 = receipts_m3 - payments_m3  # 250 000
    close_m3 = close_m2 + surplus_m3       # 800 000

    q_text = (
        f"**Comprehensive Master Case — {company}**\n"
        f"You are presented with projected cash flow data for a 3-month budget period:\n"
        f"• 1 July Bank balance (Opening): {rand_fmt(open_bank)}\n"
        f"• July: Total Receipts {rand_fmt(receipts_m1)} | Total Payments {rand_bracket_fmt(payments_m1)}\n"
        f"• August: Total Receipts {rand_fmt(receipts_m2)} | Total Payments {rand_bracket_fmt(payments_m2)}\n"
        f"• September: Total Receipts {rand_fmt(receipts_m3)} | Total Payments {rand_bracket_fmt(payments_m3)}\n\n"
        f"Determine the **Closing Bank Balances for July, August, and September** respectively."
    )

    c1_str = rand_fmt(close_m1)
    c2_str = rand_fmt(close_m2)
    c3_str = rand_fmt(close_m3)

    options = [
        f"July: {c1_str} | August: {c2_str} | September: {c3_str}",
        f"July: {rand_fmt(surplus_m1)} | August: {rand_fmt(surplus_m2)} | September: {rand_fmt(surplus_m3)}",
        f"July: {c1_str} | August: {rand_fmt(surplus_m2)} | September: {c3_str}",
        f"July: {rand_bracket_fmt(close_m1)} | August: {rand_bracket_fmt(close_m2)} | September: {rand_bracket_fmt(close_m3)}",
    ]
    ans_idx = 0

    worked = (
        f"**Master Case Step-by-Step Trajectory:**\n"
        f"1. **July:**\n"
        f"   - Net Surplus = {rand_fmt(receipts_m1)} - {rand_fmt(payments_m1)} = {rand_fmt(surplus_m1)}\n"
        f"   - Closing Bank = Opening ({rand_fmt(open_bank)}) + Surplus ({rand_fmt(surplus_m1)}) = **{c1_str}**.\n"
        f"2. **August:**\n"
        f"   - Opening Bank = {c1_str}\n"
        f"   - Net Surplus = {rand_fmt(receipts_m2)} - {rand_fmt(payments_m2)} = {rand_fmt(surplus_m2)}\n"
        f"   - Closing Bank = {c1_str} + {rand_fmt(surplus_m2)} = **{c2_str}**.\n"
        f"3. **September:**\n"
        f"   - Opening Bank = {c2_str}\n"
        f"   - Net Surplus = {rand_fmt(receipts_m3)} - {rand_fmt(payments_m3)} = {rand_fmt(surplus_m3)}\n"
        f"   - Closing Bank = {c2_str} + {rand_fmt(surplus_m3)} = **{c3_str}**."
    )

    hints = make_hints(
        "Month 1 Closing Bank = Opening Bank + Month 1 Surplus.",
        "Month 1 Closing Bank becomes Month 2 Opening Bank.",
        worked,
    )

    diag = build_projected_bank_trajectory_svg(r, company, open_bal=open_bank, m1_close=close_m1, m2_close=close_m2, m3_close=close_m3)
    return finish("50_comprehensive_budgets_master_case", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_ordinary_shares_issued_cash_inflow": arch_26,
    "27_share_buyback_capital_cash_outflow": arch_27,
    "28_long_term_loan_receipts_inflow": arch_28,
    "29_loan_repayment_capital_outflow": arch_29,
    "30_loan_interest_expense_cash_payment": arch_30,
    "31_salaries_and_wages_annual_increase": arch_31,
    "32_salaries_bonus_thirteenth_cheque": arch_32,
    "33_directors_fees_cash_payments": arch_33,
    "34_operating_expenses_variable_ratio": arch_34,
    "35_operating_expenses_fixed_escalation": arch_35,
    "36_capital_expenditure_equipment_vehicle": arch_36,
    "37_provisional_income_tax_payments": arch_37,
    "38_dividends_paid_interim_final_budget": arch_38,
    "39_monthly_cash_budget_receipts_total": arch_39,
    "40_monthly_cash_budget_payments_total": arch_40,
    "41_monthly_cash_surplus_or_deficit": arch_41,
    "42_bank_balance_trajectory_month_by_month": arch_42,
    "43_bank_overdraft_facility_management": arch_43,
    "44_corrective_action_for_cash_shortfall": arch_44,
    "45_projected_income_statement_gross_profit": arch_45,
    "46_projected_income_statement_net_profit": arch_46,
    "47_variance_analysis_budget_vs_actual": arch_47,
    "48_budget_slack_and_ethical_forecasting": arch_48,
    "49_strategic_cash_forecast_board_memo": arch_49,
    "50_comprehensive_budgets_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

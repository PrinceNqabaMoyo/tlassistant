"""Grade 10 Accounting: Budgeting Archetypes 26 to 50.

Covers:
- 26–30: Cash Inflows Continued & Debtors' Collection Schedules
- 31–40: Cash Outflows & Creditors' Payment Schedules
- 41–50: Cash Budget Completion, Variance Analysis & Corrective Actions

Strictly aligned with South African CAPS Grade 10 Accounting Term 4 standards.
Zero synthetic shims. All subskills parameterized with seed variance.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.budgeting_common import (
    BUSINESS_NAMES,
    MONTHS_SEQUENCE,
    build_budget_variance_waterfall_svg,
    build_cash_budget_flow_svg,
    build_debtors_collection_schedule_svg,
    build_master_budget_hierarchy_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Multi-month Debtors' Collection Schedule compilation: calculating total expected collections for May."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    march_credit = r.choice([80000, 100000, 120000])
    april_credit = r.choice([90000, 110000, 130000])
    may_credit = r.choice([100000, 120000, 140000])

    # Pattern: 30% in month of sale (5% discount), 50% in month 1, 18% in month 2, 2% bad debts
    from_may = int(may_credit * 0.30 * 0.95)
    from_april = int(april_credit * 0.50)
    from_march = int(march_credit * 0.18)
    total_may_coll = from_may + from_april + from_march

    q_text = (
        f"**{biz}** records the following Credit Sales:\n"
        f"- March: **{rand_fmt(march_credit)}** | April: **{rand_fmt(april_credit)}** | May: **{rand_fmt(may_credit)}**\n"
        f"Debtors settle accounts as follows:\n"
        f"- 30% in the month of sale, subject to a 5% prompt settlement discount\n"
        f"- 50% in the first month following the sale (30 days)\n"
        f"- 18% in the second month following the sale (60 days)\n"
        f"- 2% written off as bad debts\n"
        f"Calculate the **total cash collections from debtors** to be entered in the **May Cash Budget**."
    )

    options = [
        f"Total May Collections: {rand_fmt(total_may_coll)}",
        f"Total May Collections: {rand_fmt(int(may_credit * 0.95))}",
        f"Total May Collections: {rand_fmt(from_april + from_may)}",
        f"Total May Collections: {rand_fmt(total_may_coll + 5000)}",
    ]
    ans_idx = 0

    worked = (
        f"**May Debtors' Collection Schedule Compilation ({biz})**\n\n"
        f"1. **Collections from May Credit Sales ({rand_fmt(may_credit)})**:\n"
        f"   - 30% paying in May: `{rand_fmt(may_credit)} × 30% = {rand_fmt(may_credit * 0.3)}`\n"
        f"   - Less 5% prompt discount: `-{rand_fmt(may_credit * 0.3 * 0.05)}`\n"
        f"   - Net Cash: `{rand_fmt(from_may)}`\n"
        f"2. **Collections from April Credit Sales ({rand_fmt(april_credit)})**:\n"
        f"   - 50% paying in month 1 (May): `{rand_fmt(april_credit)} × 50% = {rand_fmt(from_april)}`\n"
        f"3. **Collections from March Credit Sales ({rand_fmt(march_credit)})**:\n"
        f"   - 18% paying in month 2 (May): `{rand_fmt(march_credit)} × 18% = {rand_fmt(from_march)}`\n"
        f"4. **Total Expected Collections in May**: `{rand_fmt(from_may)} + {rand_fmt(from_april)} + {rand_fmt(from_march)} = {rand_fmt(total_may_coll)}`."
    )

    hints = make_hints(
        "May collections receive cash from three different credit sales months: May (30% less discount), April (50%), and March (18%).",
        "Add the collections from March, April, and May together.",
        worked,
    )

    d_spec = build_debtors_collection_schedule_svg(r, month_name="May", credit_sales=may_credit)
    return finish("26_multimonth_debtors_collection_schedule", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Cash receipts from rent income with annual escalation."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    base_rent = r.choice([6000, 8000, 10000, 12000])
    esc_pct = r.choice([8, 10, 12])
    new_rent = int(base_rent * (1 + esc_pct / 100))

    q_text = (
        f"**{biz}** sub-lets a portion of its storage warehouse for **{rand_fmt(base_rent)} per month**. "
        f"The lease agreement stipulates an annual rental escalation of **{pct_fmt(esc_pct)} effective from 1 November**. "
        f"How much will be entered as **Rent Income** under Cash Receipts in the **October** and **November** Cash Budgets?"
    )

    options = [
        f"October: {rand_fmt(base_rent)}; November: {rand_fmt(new_rent)} ({pct_fmt(esc_pct)} increase)",
        f"October: {rand_fmt(new_rent)}; November: {rand_fmt(new_rent)}",
        f"October: {rand_fmt(base_rent)}; November: {rand_fmt(base_rent + 500)}",
        f"October: {rand_fmt(base_rent * 12)}; November: {rand_fmt(new_rent * 12)}",
    ]
    ans_idx = 0

    worked = (
        f"**Rent Income Escalation Projection ({biz})**\n\n"
        f"1. **October Rent (Pre-Escalation)**: `{rand_fmt(base_rent)}`\n"
        f"2. **November Rent Escalation (+{pct_fmt(esc_pct)})**:\n"
        f"   - Escalation amount: `{rand_fmt(base_rent)} × {esc_pct}% = {rand_fmt(new_rent - base_rent)}`\n"
        f"   - November Budgeted Rent: `{rand_fmt(base_rent)} + {rand_fmt(new_rent - base_rent)} = {rand_fmt(new_rent)}`."
    )

    hints = make_hints(
        "October rent is paid at the old rate; November rent reflects the percentage increase.",
        "Multiply the old rent by (1 + escalation %) for November.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="Nov", receipts_amt=new_rent)
    return finish("27_cash_receipts_from_rent_income_escalation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Interest on investment / fixed deposit receipts: calculation and payment timing."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    principal = r.choice([100000, 150000, 200000])
    annual_rate = r.choice([6, 8, 9])
    annual_int = int(principal * (annual_rate / 100))
    monthly_int = annual_int // 12

    q_text = (
        f"**{biz}** holds a 12-month Fixed Deposit of **{rand_fmt(principal)}** at Absa Bank earning **{pct_fmt(annual_rate)} interest p.a.** "
        f"Interest is paid monthly into the current bank account. "
        f"What amount is entered under **Cash Receipts** each month for interest in the Cash Budget?"
    )

    options = [
        f"Monthly interest of {rand_fmt(monthly_int)} ({rand_fmt(annual_int)} annual interest ÷ 12)",
        f"Annual interest of {rand_fmt(annual_int)}",
        f"Total investment of {rand_fmt(principal)}",
        f"Quarterly interest of {rand_fmt(monthly_int * 3)}",
    ]
    ans_idx = 0

    worked = (
        f"**Monthly Interest Inflow Calculation ({biz})**\n\n"
        f"1. **Annual Interest Receivable**: `{rand_fmt(principal)} × {annual_rate}% = {rand_fmt(annual_int)}`.\n"
        f"2. **Monthly Cash Inflow**: `{rand_fmt(annual_int)} ÷ 12 months = {rand_fmt(monthly_int)} per month`.\n"
        f"3. **Cash Budget Entry**: Entered in each month's Cash Receipts column as `Interest on Fixed Deposit: {rand_fmt(monthly_int)}`."
    )

    hints = make_hints(
        "Calculate annual interest, then divide by 12 to find the monthly cash receipt.",
        "Monthly interest = (Principal × Interest Rate) ÷ 12.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, receipts_amt=monthly_int)
    return finish("28_interest_on_investment_receipts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Maturing fixed deposit receipt: inflow of principal amount."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    principal = r.choice([50000, 75000, 100000])
    month = "September"

    q_text = (
        f"A Fixed Deposit of **{rand_fmt(principal)}** held by **{biz}** matures on 15 {month} and will not be re-invested, "
        f"being transferred directly into the business trading bank account. "
        f"How is this transaction recorded in the Cash Budget?"
    )

    options = [
        f"As a Cash Receipt of {rand_fmt(principal)} in {month} under 'Maturing Fixed Deposit'.",
        f"As an Operating Income in the Budgeted Income Statement only.",
        f"As a Cash Payment in {month} because the investment is ending.",
        "Excluded completely because fixed deposits are Non-Current Assets.",
    ]
    ans_idx = 0

    worked = (
        f"**Maturing Investment Inflow ({biz})**\n\n"
        f"- When a fixed deposit matures and is paid into the current bank account, liquid cash flows directly into the business.\n"
        f"- In the {month} Cash Budget, this capital inflow is entered under **Cash Receipts** as `Maturing Fixed Deposit: {rand_fmt(principal)}`.\n"
        f"- It boosts liquid cash reserves, helping fund operations or avoid short-term bank overdrafts."
    )

    hints = make_hints(
        "When an investment matures and cash returns to the bank account, is it a cash receipt or payment?",
        "It is a cash inflow (receipt) that increases the bank balance in that specific month.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=principal)
    return finish("29_maturing_fixed_deposit_receipt", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Cash proceeds from disposal of redundant fixed assets: recording sale proceeds in Cash Budget."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    proceeds = r.choice([35000, 48000, 60000])
    cost = proceeds + 20000
    cv = proceeds - 5000  # profit on sale of 5000
    month = "August"

    q_text = (
        f"In {month}, **{biz}** plans to sell an old delivery vehicle (cost: **{rand_fmt(cost)}**; carrying value: **{rand_fmt(cv)}**) "
        f"for **{rand_fmt(proceeds)} cash**. "
        f"What amount is recorded in the {month} Cash Budget, and in which section?"
    )

    options = [
        f"Cash Receipt of {rand_fmt(proceeds)} (the actual cash proceeds received) under Cash Receipts",
        f"Cash Receipt of {rand_fmt(cv)} (the book carrying value)",
        f"Operating Income of {rand_fmt(proceeds - cv)} (the profit on sale) under Cash Receipts",
        f"Cash Payment of {rand_fmt(cost)} under Capital Budget",
    ]
    ans_idx = 0

    worked = (
        f"**Asset Disposal Proceeds in Cash Budget ({biz})**\n\n"
        f"- The Cash Budget is concerned strictly with **actual physical cash collected**, NOT accounting profits or book values.\n"
        f"- Selling the vehicle yields `{rand_fmt(proceeds)}` in liquid bank funds.\n"
        f"- Therefore, the full **cash proceeds of {rand_fmt(proceeds)}** are entered in {month} under **Cash Receipts** as `Proceeds from sale of vehicle`.\n"
        f"- The profit on sale ({rand_fmt(proceeds - cv)}) appears in the Budgeted Income Statement, not as a standalone line in the Cash Budget."
    )

    hints = make_hints(
        "How much actual cash does the buyer hand over to the business for the vehicle?",
        "Enter the full cash selling price (proceeds) under Cash Receipts.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=proceeds)
    return finish("30_proceeds_from_disposal_of_fixed_assets", q_text, options, ans_idx, worked, hints, d_spec)


def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Purchases of trading stock: calculating monthly purchase requirements based on projected sales."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    sales = r.choice([180000, 240000, 300000])
    markup_pct = 50
    cos = int(sales / 1.5)

    q_text = (
        f"**{biz}** expects Sales of **{rand_fmt(sales)}** in {month}. "
        f"Merchandise is priced at a constant mark-up of **50% on cost**. "
        f"Management policy requires purchasing exactly enough trading stock each month to replace goods sold (maintaining constant inventory). "
        f"What is the total value of stock that must be purchased in {month}?"
    )

    options = [
        f"Purchases of {rand_fmt(cos)}",
        f"Purchases of {rand_fmt(sales)}",
        f"Purchases of {rand_fmt(int(sales * 1.5))}",
        f"Purchases of {rand_fmt(cos // 2)}",
    ]
    ans_idx = 0

    worked = (
        f"**Purchases Budget Calculation ({biz} — {month})**\n\n"
        f"1. **Cost of Sales Formula**: `Sales ÷ (1 + Mark-up %) = Cost of Sales`.\n"
        f"2. **Calculation**: `{rand_fmt(sales)} ÷ 1,50 = {rand_fmt(cos)}`.\n"
        f"3. **Purchases Requirement**: To replace goods sold and maintain constant stock levels, "
        f"the business must purchase **{rand_fmt(cos)}** of merchandise at cost during {month}."
    )

    hints = make_hints(
        "Stock purchases are made at cost price, not at selling price.",
        "Cost of Sales = Sales ÷ (100 + Mark-up %) × 100.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, payments_amt=cos)
    return finish("31_purchases_of_trading_stock_projection", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Cash purchases vs Credit purchases ratio: calculating cash portion paid immediately."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    tot_purch = r.choice([80000, 120000, 160000])
    cash_pct = r.choice([20, 25, 30])
    credit_pct = 100 - cash_pct
    cash_amt = int(tot_purch * (cash_pct / 100))
    credit_amt = int(tot_purch * (credit_pct / 100))

    q_text = (
        f"**{biz}** plans total purchases of merchandise of **{rand_fmt(tot_purch)}** in {month}. "
        f"Suppliers require **{pct_fmt(cash_pct)} to be paid in cash immediately**, with the remaining **{pct_fmt(credit_pct)} bought on credit**. "
        f"What amount will be entered as **Cash purchases of stock** under Cash Payments in the {month} Cash Budget?"
    )

    options = [
        f"Cash purchases of {rand_fmt(cash_amt)} ({pct_fmt(cash_pct)} of {rand_fmt(tot_purch)})",
        f"Total purchases of {rand_fmt(tot_purch)}",
        f"Credit purchases of {rand_fmt(credit_amt)}",
        f"Cash purchases of {rand_fmt(cash_amt // 2)}",
    ]
    ans_idx = 0

    worked = (
        f"**Cash vs Credit Purchases Breakdown ({biz} — {month})**\n\n"
        f"1. **Total Stock Purchases**: `{rand_fmt(tot_purch)}`\n"
        f"2. **Cash Purchases ({pct_fmt(cash_pct)})**: `{rand_fmt(tot_purch)} × {cash_pct}% = {rand_fmt(cash_amt)}`.\n"
        f"   - This cash outflow occurs immediately in {month} under **Cash Payments**.\n"
        f"3. **Credit Purchases ({pct_fmt(credit_pct)})**: `{rand_fmt(tot_purch)} × {credit_pct}% = {rand_fmt(credit_amt)}`.\n"
        f"   - This portion is entered in the Creditors' Payment Schedule for settlement according to credit terms."
    )

    hints = make_hints(
        "Multiply total purchases by the cash purchases percentage.",
        "Cash purchases = Total purchases × Cash %.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, payments_amt=cash_amt)
    return finish("32_cash_purchases_vs_credit_purchases_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Creditors' Payment Schedule mechanics: payment terms (settled in month following purchase, 30 days)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    july_credit_purch = r.choice([75000, 90000, 110000])

    q_text = (
        f"**{biz}** made Credit Purchases of **{rand_fmt(july_credit_purch)}** in July. "
        f"Creditors grant credit terms of 30 days, meaning all credit purchases are settled in full in the **month following the purchase**. "
        f"In which month's Cash Budget will this payment be recorded, and for what amount?"
    )

    options = [
        f"In August under Cash Payments for {rand_fmt(july_credit_purch)} (Payment to Creditors)",
        f"In July under Cash Payments for {rand_fmt(july_credit_purch)}",
        f"In September under Cash Payments for {rand_fmt(july_credit_purch)}",
        f"Split equally between July and August ({rand_fmt(july_credit_purch // 2)} each)",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors' Payment Timing ({biz})**\n\n"
        f"- Credit purchases made in July on 30-day terms are paid in the subsequent month (**August**).\n"
        f"- In the August Cash Budget, the amount of `{rand_fmt(july_credit_purch)}` is recorded under **Cash Payments** as `Payment to Creditors`.\n"
        f"- Zero payment is recorded in July for these credit purchases."
    )

    hints = make_hints(
        "Goods bought on credit in July are paid for 30 days later, which is August.",
        "Enter the full credit purchases figure in the August Cash Payments section.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="August", payments_amt=july_credit_purch)
    return finish("33_creditors_payment_schedule_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Creditors' settlement discount: taking cash discounts for prompt settlement."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    gross_payable = r.choice([60000, 80000, 100000])
    disc_pct = 5
    disc_amt = int(gross_payable * (disc_pct / 100))
    net_paid = gross_payable - disc_amt

    q_text = (
        f"**{biz}** owes creditors **{rand_fmt(gross_payable)}** for merchandise bought on credit. "
        f"Suppliers offer a **{disc_pct}% cash discount** if the account is paid within 30 days, which the business takes advantage of. "
        f"What is the actual **cash payment** entered in the Cash Budget?"
    )

    options = [
        f"Net Cash Payment of {rand_fmt(net_paid)}",
        f"Full payment of {rand_fmt(gross_payable)}",
        f"Payment of {rand_fmt(disc_amt)}",
        f"Payment of {rand_fmt(gross_payable + disc_amt)}",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors' Discount Deduction ({biz})**\n\n"
        f"1. **Gross Debt to Creditors**: `{rand_fmt(gross_payable)}`\n"
        f"2. **Settlement Discount ({disc_pct}%)**: `{rand_fmt(gross_payable)} × {disc_pct}% = {rand_fmt(disc_amt)}`.\n"
        f"3. **Net Cash Paid Out**: `{rand_fmt(gross_payable)} - {rand_fmt(disc_amt)} = {rand_fmt(net_paid)}`.\n"
        f"4. **Cash Budget Recording**: The Cash Budget records only the actual net cash outflow of **{rand_fmt(net_paid)}**."
    )

    hints = make_hints(
        "Subtract the discount received from the gross invoice total.",
        "Evaluate Cash paid carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, payments_amt=net_paid)
    return finish("34_creditors_settlement_discount_deduction", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Operating expenses cash payments: budgeted monthly salaries & wages with bonus."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    reg_salaries = r.choice([25000, 32000, 40000])
    bonus_pct = 100  # full 13th cheque
    dec_salaries = reg_salaries * 2

    q_text = (
        f"**{biz}** pays monthly staff salaries of **{rand_fmt(reg_salaries)}**. "
        f"In December, all employees receive an annual bonus equal to **100% of their monthly salary (13th cheque)**. "
        f"What are the budgeted cash payments for salaries in **November** and **December**?"
    )

    options = [
        f"November: {rand_fmt(reg_salaries)}; December: {rand_fmt(dec_salaries)} ({rand_fmt(reg_salaries)} salary + {rand_fmt(reg_salaries)} bonus)",
        f"November: {rand_fmt(reg_salaries)}; December: {rand_fmt(reg_salaries)}",
        f"November: {rand_fmt(reg_salaries)}; December: {rand_fmt(reg_salaries + 5000)}",
        f"November: {rand_fmt(dec_salaries)}; December: {rand_fmt(dec_salaries)}",
    ]
    ans_idx = 0

    worked = (
        f"**Salaries and Bonus Budgeting ({biz})**\n\n"
        f"1. **November Salaries Outflow**: Standard monthly salaries of `{rand_fmt(reg_salaries)}`.\n"
        f"2. **December Salaries Outflow**: Regular monthly salaries `{rand_fmt(reg_salaries)}` plus 100% annual bonus `{rand_fmt(reg_salaries)}` "
        f"= `{rand_fmt(dec_salaries)}`.\n"
        f"3. **Cash Flow Planning**: Budgeting for the December bonus in advance ensures the business accumulates surplus cash in earlier months."
    )

    hints = make_hints(
        "November has normal salaries, while December adds a 100% bonus (double salary).",
        "December = Normal monthly salary + Bonus.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name="Salaries & Wages", budgeted_val=dec_salaries, actual_val=reg_salaries, is_revenue=False)
    return finish("35_budgeted_salaries_and_wages_with_bonuses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Variable expenses forecasting: packaging, commission, and delivery fuel tied to sales volume."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    sales = r.choice([160000, 220000, 300000])
    var_rate = r.choice([3, 4, 5])
    var_cost = int(sales * (var_rate / 100))

    q_text = (
        f"**{biz}** pays sales commission and packaging costs estimated at **{pct_fmt(var_rate)} of total monthly sales turnover**. "
        f"If budgeted sales for {month} are **{rand_fmt(sales)}**, what is the budgeted cash outflow for this variable expense?"
    )

    options = [
        f"Variable expense outflow is {rand_fmt(var_cost)} ({pct_fmt(var_rate)} of {rand_fmt(sales)})",
        f"Variable expense outflow is {rand_fmt(sales)}",
        f"Variable expense outflow is {rand_fmt(var_cost * 12)}",
        f"Variable expense outflow is {rand_fmt(var_cost // 2)}",
    ]
    ans_idx = 0

    worked = (
        f"**Variable Expense Budget Forecasting ({biz} — {month})**\n\n"
        f"1. **Variable Cost Behavior**: Variable costs fluctuate directly in proportion to sales turnover.\n"
        f"2. **Calculation**: `{rand_fmt(sales)} × {var_rate}% = {rand_fmt(var_cost)}`.\n"
        f"3. **Cash Budget Recording**: In the {month} Cash Budget under Cash Payments, enter `{rand_fmt(var_cost)}`."
    )

    hints = make_hints(
        "Multiply projected sales turnover by the variable expense percentage.",
        "Variable Cost = Sales × Variable Rate %.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, payments_amt=var_cost)
    return finish("36_variable_operating_expenses_forecasting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Semi-variable expenses forecasting: water & electricity with fixed charge plus consumption."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    fixed_charge = r.choice([1500, 2000, 2500])
    unit_rate = 2.50
    units_used = r.choice([1200, 1600, 2000])
    var_charge = int(units_used * unit_rate)
    tot_utility = fixed_charge + var_charge

    q_text = (
        f"The municipal water and electricity bill for **{biz}** comprises a **fixed basic service availability charge of {rand_fmt(fixed_charge)}** "
        f"plus **R{unit_rate:.2f} per unit of consumption**. Management forecasts consumption of **{units_used} units** in July. "
        f"What is the total budgeted payment for municipal utilities in the July Cash Budget?"
    )

    options = [
        f"Total payment is {rand_fmt(tot_utility)} (Fixed {rand_fmt(fixed_charge)} + Variable {rand_fmt(var_charge)})",
        f"Total payment is {rand_fmt(var_charge)}",
        f"Total payment is {rand_fmt(fixed_charge)}",
        f"Total payment is {rand_fmt(tot_utility + 1000)}",
    ]
    ans_idx = 0

    worked = (
        f"**Semi-Variable Utility Cost Calculation ({biz})**\n\n"
        f"1. **Fixed Availability Base**: `{rand_fmt(fixed_charge)}`\n"
        f"2. **Variable Consumption Charge**: `{units_used} units × R{unit_rate:.2f} = {rand_fmt(var_charge)}`.\n"
        f"3. **Total Budgeted Utility Payment**: `{rand_fmt(fixed_charge)} + {rand_fmt(var_charge)} = {rand_fmt(tot_utility)}`."
    )

    hints = make_hints(
        "Calculate the variable consumption cost and add the fixed basic charge.",
        "Total Cost = Fixed charge + (Units × Rate per unit).",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="July", payments_amt=tot_utility)
    return finish("37_semivariable_expenses_forecasting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Fixed expenses forecasting: shop rent paid monthly, insurance premiums."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    rent = r.choice([12000, 15000, 18000])
    insurance = r.choice([2500, 3200, 4000])
    fixed_tot = rent + insurance

    q_text = (
        f"**{biz}** incurs fixed monthly overheads consisting of **Shop Rent of {rand_fmt(rent)}** "
        f"and **Insurance premiums of {rand_fmt(insurance)}**. "
        f"How much cash will be budgeted each month for these two fixed overheads combined?"
    )

    options = [
        f"Monthly outflow of {rand_fmt(fixed_tot)} (Rent {rand_fmt(rent)} + Insurance {rand_fmt(insurance)})",
        f"Annual outflow of {rand_fmt(fixed_tot * 12)}",
        f"Monthly outflow of {rand_fmt(rent)}",
        f"Monthly outflow of {rand_fmt(insurance)}",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Overheads Budgeting ({biz})**\n\n"
        f"- Fixed costs remain constant in total each month regardless of sales activity within the budget period.\n"
        f"- Combined Monthly Outflow: `Shop Rent ({rand_fmt(rent)}) + Insurance ({rand_fmt(insurance)}) = {rand_fmt(fixed_tot)}`.\n"
        f"- Entered under Cash Payments each month as separate predictable line items."
    )

    hints = make_hints(
        "Fixed expenses do not change with sales volume; add the fixed monthly amounts together.",
        "Monthly outflow = Monthly Rent + Monthly Insurance.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, payments_amt=fixed_tot)
    return finish("38_fixed_expenses_forecasting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Annual insurance payment adjustment: paying annual premium in a specific single month."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    annual_prem = r.choice([24000, 36000, 48000])
    pay_month = "May"

    q_text = (
        f"**{biz}** holds a commercial business insurance policy. In terms of the contract, the **entire annual premium of {rand_fmt(annual_prem)}** "
        f"must be paid upfront in **{pay_month}**. How is this premium entered in the Cash Budget compared to the Budgeted Income Statement?"
    )

    options = [
        f"Cash Budget: Full payment of {rand_fmt(annual_prem)} in {pay_month} only (R0 in other months); Income Statement: {rand_fmt(annual_prem // 12)} per month (accrual basis)",
        f"Cash Budget: {rand_fmt(annual_prem // 12)} entered in all 12 months; Income Statement: {rand_fmt(annual_prem)} in {pay_month} only",
        f"Cash Budget: Excluded completely because insurance is an annual contract",
        f"Both statements record {rand_fmt(annual_prem)} in every month",
    ]
    ans_idx = 0

    worked = (
        f"**Annual Upfront Payments Treatment ({biz})**\n\n"
        f"- **Cash Budget**: Follows the **timing of actual cash disbursement**.\n"
        f"  * The full `{rand_fmt(annual_prem)}` cash leaves the bank in **{pay_month}**, so `{rand_fmt(annual_prem)}` is entered under Cash Payments in {pay_month}, "
        f"with **R0** entered in the other 11 months.\n"
        f"- **Budgeted Income Statement**: Follows the **accrual/matching principle**.\n"
        f"  * The cost is spread evenly across all 12 months at `{rand_fmt(annual_prem // 12)} per month`."
    )

    hints = make_hints(
        "When does the actual cash leave the bank account? In one lump sum or monthly?",
        "Cash Budget records the lump sum in the payment month; Income Statement spreads the cost monthly.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=pay_month, payments_amt=annual_prem)
    return finish("39_annual_insurance_payment_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Loan repayment schedule: monthly principal installment plus interest on reducing balance."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    loan_bal = r.choice([120000, 180000, 240000])
    annual_int_rate = 12  # 1% per month
    fixed_principal = 5000
    monthly_int = int(loan_bal * (annual_int_rate / 100) / 12)
    tot_payment = fixed_principal + monthly_int

    q_text = (
        f"**{biz}** has an outstanding loan balance of **{rand_fmt(loan_bal)}** at 12% interest p.a. (1% per month on balance). "
        f"The loan agreement requires a fixed principal repayment of **{rand_fmt(fixed_principal)} per month** plus monthly interest. "
        f"What is the total cash outflow for loan servicing to be entered in the upcoming month's Cash Budget?"
    )

    options = [
        f"Total payment is {rand_fmt(tot_payment)}",
        f"Payment is {rand_fmt(fixed_principal)}",
        f"Payment is {rand_fmt(monthly_int)}",
        f"Payment is {rand_fmt(loan_bal)}",
    ]
    ans_idx = 0

    worked = (
        f"**Loan Repayment Schedule Calculation ({biz})**\n\n"
        f"1. **Monthly Interest (1% of {rand_fmt(loan_bal)})**: `{rand_fmt(loan_bal)} × 12% ÷ 12 = {rand_fmt(monthly_int)}`.\n"
        f"2. **Principal Repayment**: `{rand_fmt(fixed_principal)}`.\n"
        f"3. **Total Cash Disbursement**: `{rand_fmt(fixed_principal)} + {rand_fmt(monthly_int)} = {rand_fmt(tot_payment)}`.\n"
        f"4. **Subsequent Month**: Because the principal drops by {rand_fmt(fixed_principal)}, next month's interest will be calculated on {rand_fmt(loan_bal - fixed_principal)}."
    )

    hints = make_hints(
        "Calculate the monthly interest on the outstanding loan balance, then add the fixed principal repayment.",
        "Total Cash Outflow = Principal repayment + Monthly interest.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, payments_amt=tot_payment)
    return finish("40_loan_repayment_installment_and_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Calculating Net Cash Surplus or Deficit for each budget month: Total Receipts - Total Payments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    receipts = r.choice([165000, 210000, 260000])
    payments = r.choice([140000, 185000, 230000])
    surplus = receipts - payments

    q_text = (
        f"The Cash Budget of **{biz}** for {month} projects:\n"
        f"- Total Cash Receipts: **{rand_fmt(receipts)}**\n"
        f"- Total Cash Payments: **{rand_fmt(payments)}**\n"
        f"What is the **Net Cash Surplus or Deficit** for {month}?"
    )

    options = [
        f"Net Cash Surplus of {rand_fmt(surplus)}",
        f"Net Cash Deficit of {rand_fmt(surplus)}",
        f"Net Cash Flow of {rand_fmt(receipts + payments)}",
        f"Net Cash Surplus of {rand_fmt(receipts)}",
    ]
    ans_idx = 0

    worked = (
        f"**Net Cash Flow Calculation ({biz} — {month})**\n\n"
        f"1. **Formula**: `Net Cash Surplus / (Deficit) = Total Cash Receipts - Total Cash Payments`.\n"
        f"2. **Calculation**: `{rand_fmt(receipts)} - {rand_fmt(payments)} = {rand_fmt(surplus)}`.\n"
        f"3. **Interpretation**: Since Receipts exceed Payments, there is a **Net Cash Surplus of {rand_fmt(surplus)}** for {month}."
    )

    hints = make_hints(
        "Subtract Total Cash Payments from Total Cash Receipts.",
        "Surplus = Receipts - Payments.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=receipts, payments_amt=payments)
    return finish("41_net_cash_surplus_or_deficit_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Calculating Bank Opening and Closing Balances: Opening Balance + Surplus/Deficit = Closing Balance."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    opening = r.choice([18000, 25000, 32000])
    surplus = r.choice([12000, 18000, 24000])
    closing = opening + surplus

    q_text = (
        f"At the start of {month}, **{biz}** has an opening bank balance of **{rand_fmt(opening)}** (favourable). "
        f"During the month, operations generate a **Net Cash Surplus of {rand_fmt(surplus)}**. "
        f"What is the projected **Closing Bank Balance** at the end of {month}?"
    )

    options = [
        f"Closing Bank Balance is {rand_fmt(closing)} ({rand_fmt(opening)} + {rand_fmt(surplus)})",
        f"Closing Bank Balance is {rand_fmt(surplus)}",
        f"Closing Bank Balance is {rand_fmt(opening - surplus)}",
        f"Closing Bank Balance is {rand_fmt(opening)}",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Bank Balance Calculation ({biz} — {month})**\n\n"
        f"1. **Formula**: `Closing Bank Balance = Opening Bank Balance + Net Cash Surplus (or - Net Cash Deficit)`.\n"
        f"2. **Calculation**: `{rand_fmt(opening)} + {rand_fmt(surplus)} = {rand_fmt(closing)}`.\n"
        f"3. **Result**: The business expects to have a healthy positive bank balance of **{rand_fmt(closing)}** at month-end."
    )

    hints = make_hints(
        "Add the net cash surplus to the opening bank balance.",
        "Closing Bank = Opening Bank + Net Surplus.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=surplus * 2, payments_amt=surplus, opening_bank=opening)
    return finish("42_bank_opening_and_closing_balance_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Tracing Closing Bank balance of one month to Opening Bank balance of next month."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    closing_oct = r.choice([28500, 34200, 42000])

    q_text = (
        f"The Cash Budget of **{biz}** indicates that the projected **Closing Bank Balance on 31 October** is **{rand_fmt(closing_oct)}**. "
        f"How is this figure utilized when compiling the Cash Budget for **November**?"
    )

    options = [
        f"It becomes the Opening Bank Balance on 1 November ({rand_fmt(closing_oct)}), carrying forward the cash reserves intact.",
        "It is entered under November Cash Receipts as additional revenue.",
        "It is entered under November Cash Payments as a bank expense.",
        "It is ignored because each month begins with a clean zero balance.",
    ]
    ans_idx = 0

    worked = (
        f"**Bank Balance Continuity ({biz})**\n\n"
        f"- The closing bank balance of one financial period **carries forward directly** to become the opening bank balance of the next period.\n"
        f"- Therefore, `Closing Bank on 31 October ({rand_fmt(closing_oct)}) = Opening Bank on 1 November ({rand_fmt(closing_oct)})`.\n"
        f"- This continuity connects monthly cash budgets into an unbroken rolling liquidity forecast."
    )

    hints = make_hints(
        "The money in the bank at the close of business on 31 October is still there on the morning of 1 November.",
        "Closing balance of Month 1 becomes the Opening balance of Month 2.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="Nov", opening_bank=closing_oct)
    return finish("43_tracing_closing_to_opening_bank_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Interpreting negative closing bank balance: identifying bank overdraft requirement."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    opening = 10000
    deficit = r.choice([35000, 45000, 60000])
    closing_overdraft = opening - deficit  # negative

    q_text = (
        f"The Cash Budget of **{biz}** for {month} projects an opening bank balance of **{rand_fmt(opening)}** "
        f"and a monthly **Net Cash Deficit of {rand_fmt(deficit)}**. "
        f"What is the projected closing bank balance, and what financing step must management take?"
    )

    options = [
        f"Closing Bank Balance is an Overdraft of -{rand_fmt(abs(closing_overdraft))}; management must ensure an approved bank overdraft facility of at least {rand_fmt(abs(closing_overdraft))} is in place with the bank.",
        f"Closing Bank Balance is +{rand_fmt(deficit - opening)}; no action required.",
        f"Closing Bank Balance is R0; the bank automatically writes off the deficit.",
        f"Closing Bank Balance is -{rand_fmt(abs(closing_overdraft))}; the business must immediately declare bankruptcy.",
    ]
    ans_idx = 0

    worked = (
        f"**Bank Overdraft Management ({biz} — {month})**\n\n"
        f"1. **Closing Balance Calculation**: `Opening ({rand_fmt(opening)}) - Net Deficit ({rand_fmt(deficit)}) = -{rand_fmt(abs(closing_overdraft))}`.\n"
        f"2. **Meaning**: A negative bank balance signifies a **Bank Overdraft** (the business has drawn more cash than it possesses).\n"
        f"3. **Managerial Action**: By identifying this `{rand_fmt(abs(closing_overdraft))}` overdraft requirement in advance, "
        f"management can arrange an approved overdraft limit with the bank to avoid dishonoured EFT payments and penalty charges."
    )

    hints = make_hints(
        "Subtract the deficit from the opening balance to find the negative closing balance.",
        "A negative bank balance requires an approved bank overdraft facility.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, opening_bank=opening, payments_amt=deficit * 2, receipts_amt=deficit)
    return finish("44_interpreting_negative_bank_balance_overdraft", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Budget vs Actual Variance Analysis: calculating variance amounts."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    item = "Advertising Expense"
    budgeted = r.choice([15000, 20000, 25000])
    actual = r.choice([18500, 24000, 29000])
    diff = actual - budgeted

    q_text = (
        f"At the end of the budget month, **{biz}** compares actual performance against budget:\n"
        f"- Budgeted {item}: **{rand_fmt(budgeted)}**\n"
        f"- Actual {item} incurred: **{rand_fmt(actual)}**\n"
        f"Calculate the **variance amount** for this expense."
    )

    options = [
        f"Variance is {rand_fmt(diff)} (Overspending of {rand_fmt(diff)})",
        f"Variance is {rand_fmt(budgeted)}",
        f"Variance is {rand_fmt(actual)}",
        f"Variance is {rand_fmt(budgeted + actual)}",
    ]
    ans_idx = 0

    worked = (
        f"**Variance Calculation ({biz})**\n\n"
        f"1. **Formula**: `Variance = Actual Amount - Budgeted Amount`.\n"
        f"2. **Calculation**: `{rand_fmt(actual)} - {rand_fmt(budgeted)} = {rand_fmt(diff)}`.\n"
        f"3. **Result**: The business overspent by **{rand_fmt(diff)}** relative to its budgeted allowance."
    )

    hints = make_hints(
        "Subtract the budgeted figure from the actual figure.",
        "Variance = Actual - Budget.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name=item, budgeted_val=budgeted, actual_val=actual, is_revenue=False)
    return finish("45_budget_vs_actual_variance_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Classifying variances: Favourable (F) vs Unfavourable (U) for revenue and expense items."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When performing variance analysis for **{biz}**, which rule correctly classifies variances as **Favourable (F)** versus **Unfavourable (U)**?"
    )

    options = [
        "Revenues: Actual > Budget is Favourable (F), Actual < Budget is Unfavourable (U); Expenses: Actual < Budget is Favourable (F), Actual > Budget is Unfavourable (U)",
        "Both revenues and expenses are Favourable whenever Actual exceeds Budget.",
        "Both revenues and expenses are Favourable whenever Budget exceeds Actual.",
        "Variances are classified Favourable only if they exceed 50% of the budget.",
    ]
    ans_idx = 0

    worked = (
        f"**Variance Classification Standards ({biz})**\n\n"
        f"- **Revenue & Income Items (e.g. Sales, Rent Income)**:\n"
        f"  * `Actual > Budget` -> **Favourable (F)** (more income earned than anticipated).\n"
        f"  * `Actual < Budget` -> **Unfavourable (U)** (revenue shortfall).\n"
        f"- **Expense & Cost Items (e.g. Wages, Telephone, Advertising)**:\n"
        f"  * `Actual < Budget` -> **Favourable (F)** (costs were controlled below budget).\n"
        f"  * `Actual > Budget` -> **Unfavourable (U)** (cost overrun / overspending)."
    )

    hints = make_hints(
        "Think of what helps the business: more revenue is good (favourable); more expenses are bad (unfavourable).",
        "Higher revenues = Favourable; Lower expenses = Favourable.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r)
    return finish("46_classifying_variances_favourable_vs_unfavourable", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Investigating significant budget variances: identifying root causes."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    budgeted_fuel = 10000
    actual_fuel = 18500
    overrun = actual_fuel - budgeted_fuel

    q_text = (
        f"The delivery vehicle fuel expense of **{biz}** was budgeted at **{rand_fmt(budgeted_fuel)}**, but actual costs reached **{rand_fmt(actual_fuel)}** "
        f"(an Unfavourable variance of **{rand_fmt(overrun)}**). "
        f"What is the management accountant's responsibility when an unfavourable variance of this magnitude is identified?"
    )

    options = [
        "Investigate the root causes (e.g. sharp municipal fuel price increases, unauthorized private trips by drivers, poorly planned delivery routes) and implement corrective controls.",
        "Change the budgeted fuel allowance retrospectively to R18 500 in the approved master budget to conceal the unfavourable variance.",
        "Dismiss all delivery vehicle drivers immediately without conducting an internal audit, logbook review, or disciplinary hearing.",
        "Ignore the unfavourable fuel variance completely because cash budgets are merely rough estimates and require no variance control.",
    ]
    ans_idx = 0

    worked = (
        f"**Variance Investigation Protocol ({biz})**\n\n"
        f"- **Principle of Management by Exception**: Significant variances must be investigated to determine whether causes are "
        f"external (uncontrollable) or internal (controllable).\n"
        f"- **Potential Causes for Fuel Variance ({rand_fmt(overrun)})**:\n"
        f"  * External: National fuel levy or petrol price increases.\n"
        f"  * Internal: Inefficient delivery route scheduling, vehicle mechanical faults, or driver misuse of vehicles for personal trips.\n"
        f"- **Corrective Action**: Install GPS vehicle tracking, enforce logbooks, and service delivery engines."
    )

    hints = make_hints(
        "Budgets act as control instruments to detect operational inefficiencies.",
        "Investigate controllable versus uncontrollable factors and enforce corrective measures.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name="Vehicle Fuel", budgeted_val=budgeted_fuel, actual_val=actual_fuel, is_revenue=False)
    return finish("47_investigating_significant_budget_variances", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Corrective actions for cash deficits: postponing capital expenditure, negotiating overdraft, incentivizing cash sales."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The 3-month Cash Budget of **{biz}** forecasts an acute cash deficit in month 3. "
        f"Which set of management decisions represents proactive, sound **remedial actions to alleviate the cash shortfall**?"
    )

    options = [
        "Postpone non-urgent capital asset purchases, offer prompt payment discounts to accelerate debtor collections, negotiate temporary extended payment terms with major suppliers, and arrange a bridging overdraft facility.",
        "Immediately pay all creditors in cash 60 days ahead of schedule.",
        "Increase owner's personal cash drawings to withdraw money before the bank balance runs out.",
        "Cease advertising and refuse to sell goods on credit.",
    ]
    ans_idx = 0

    worked = (
        f"**Remedial Strategies for Cash Shortfalls ({biz})**\n\n"
        f"- **Inflow Accelerators**: Offer 5% prompt settlement discounts to debtors; run cash-only promotions.\n"
        f"- **Outflow Postponers**: Defer non-critical vehicle or equipment purchases; negotiate 60-day terms with key suppliers.\n"
        f"- **Financing Buffers**: Pre-arrange an overdraft facility with the bank to cover unavoidable temporary dips.\n"
        f"- **Cost Restraint**: Freeze discretionary spending and reduce owner drawings."
    )

    hints = make_hints(
        "How can a business speed up cash coming in and slow down cash going out?",
        "Accelerate debtor receipts, postpone capital purchases, and negotiate supplier credit terms.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("48_corrective_actions_for_cash_deficits", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Investment strategies for cash surpluses: placing surplus funds in high-interest call account or fixed deposit."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    surplus_val = r.choice([80000, 120000, 150000])

    q_text = (
        f"The Cash Budget of **{biz}** projects a sustained **Cash Surplus of {rand_fmt(surplus_val)}** "
        f"lying idle in its current account over the next 4 months. What is the most financially sound management recommendation for these surplus funds?"
    )

    options = [
        f"Transfer {rand_fmt(surplus_val)} into a high-interest 32-day notice deposit or call account to earn interest income while preserving liquidity until needed.",
        "Withdraw the entire surplus as owner drawings immediately.",
        "Leave the money in the non-interest bearing current account indefinitely.",
        "Donate the entire surplus to charitable trusts to eliminate surplus balances.",
    ]
    ans_idx = 0

    worked = (
        f"**Surplus Cash Optimization ({biz})**\n\n"
        f"- Holding excessive idle cash in a low-interest current account incurs an **opportunity cost** (lost interest).\n"
        f"- Recommended Strategy: Transfer `{rand_fmt(surplus_val)}` into a short-term money market or **32-day notice deposit account** earning 7% to 9% interest p.a.\n"
        f"- This generates additional operating income while ensuring funds can be accessed if an unexpected emergency arises."
    )

    hints = make_hints(
        "Idle cash in a current account earns almost zero interest.",
        "Placing surplus cash into a notice or call deposit earns interest without tying up funds permanently.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, receipts_amt=surplus_val * 2, payments_amt=surplus_val)
    return finish("49_investment_strategies_for_cash_surpluses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Cash Budget Master Problem: compiling Debtors Schedule, Cash Budget, and Bank balances."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = "November"
    cash_sales = 60000
    debtor_coll = 52000
    rent_inc = 8000
    tot_rec = cash_sales + debtor_coll + rent_inc

    cred_pay = 48000
    wages = 28000
    rent_exp = 14000
    tot_pay = cred_pay + wages + rent_exp

    surplus = tot_rec - tot_pay
    open_bank = 15000
    close_bank = open_bank + surplus

    q_text = (
        f"**Comprehensive Cash Budget Master Assessment for {biz} (owner: {owner}) for {month}**:\n"
        f"- Cash Sales: **{rand_fmt(cash_sales)}** | Collections from Debtors: **{rand_fmt(debtor_coll)}** | Rent Income: **{rand_fmt(rent_inc)}**\n"
        f"- Payments to Creditors: **{rand_fmt(cred_pay)}** | Wages: **{rand_fmt(wages)}** | Rent Expense: **{rand_fmt(rent_exp)}**\n"
        f"- Opening Bank Balance on 1 {month}: **{rand_fmt(open_bank)}**\n"
        f"Calculate **Total Receipts**, **Total Payments**, and the **Closing Bank Balance on 30 {month}**."
    )

    options = [
        f"Total Receipts: {rand_fmt(tot_rec)}; Total Payments: {rand_fmt(tot_pay)}; Closing Bank Balance: {rand_fmt(close_bank)}",
        f"Total Receipts: {rand_fmt(tot_rec)}; Total Payments: {rand_fmt(tot_pay)}; Closing Bank Balance: {rand_fmt(surplus)}",
        f"Total Receipts: {rand_fmt(cash_sales + debtor_coll)}; Total Payments: {rand_fmt(tot_pay)}; Closing Bank Balance: {rand_fmt(close_bank)}",
        f"Total Receipts: {rand_fmt(tot_rec)}; Total Payments: {rand_fmt(cred_pay + wages)}; Closing Bank Balance: {rand_fmt(close_bank)}",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Cash Budget Solution ({biz} — {month})**\n\n"
        f"1. **Total Cash Receipts**:\n"
        f"   - Cash sales: `{rand_fmt(cash_sales)}`\n"
        f"   - Collections from debtors: `{rand_fmt(debtor_coll)}`\n"
        f"   - Rent income: `{rand_fmt(rent_inc)}`\n"
        f"   - **Total Receipts**: `{rand_fmt(tot_rec)}`.\n"
        f"2. **Total Cash Payments**:\n"
        f"   - Payments to creditors: `{rand_fmt(cred_pay)}`\n"
        f"   - Wages: `{rand_fmt(wages)}`\n"
        f"   - Rent expense: `{rand_fmt(rent_exp)}`\n"
        f"   - **Total Payments**: `{rand_fmt(tot_pay)}`.\n"
        f"3. **Net Cash Surplus**: `{rand_fmt(tot_rec)} - {rand_fmt(tot_pay)} = {rand_fmt(surplus)}`.\n"
        f"4. **Closing Bank Balance**: `Opening Bank ({rand_fmt(open_bank)}) + Net Surplus ({rand_fmt(surplus)}) = {rand_fmt(close_bank)}`."
    )

    hints = make_hints(
        "Sum all receipts to find Total Receipts; sum all payments to find Total Payments.",
        "Closing Bank Balance = Opening Bank Balance + (Total Receipts - Total Payments).",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=tot_rec, payments_amt=tot_pay, opening_bank=open_bank)
    return finish("50_comprehensive_cash_budget_master_case", q_text, options, ans_idx, worked, hints, d_spec)


BUILDERS_26_50: Dict[str, Any] = {
    "26_multimonth_debtors_collection_schedule": arch_26,
    "27_cash_receipts_from_rent_income_escalation": arch_27,
    "28_interest_on_investment_receipts": arch_28,
    "29_maturing_fixed_deposit_receipt": arch_29,
    "30_proceeds_from_disposal_of_fixed_assets": arch_30,
    "31_purchases_of_trading_stock_projection": arch_31,
    "32_cash_purchases_vs_credit_purchases_ratio": arch_32,
    "33_creditors_payment_schedule_mechanics": arch_33,
    "34_creditors_settlement_discount_deduction": arch_34,
    "35_budgeted_salaries_and_wages_with_bonuses": arch_35,
    "36_variable_operating_expenses_forecasting": arch_36,
    "37_semivariable_expenses_forecasting": arch_37,
    "38_fixed_expenses_forecasting": arch_38,
    "39_annual_insurance_payment_adjustment": arch_39,
    "40_loan_repayment_installment_and_interest": arch_40,
    "41_net_cash_surplus_or_deficit_calculation": arch_41,
    "42_bank_opening_and_closing_balance_calculation": arch_42,
    "43_tracing_closing_to_opening_bank_balance": arch_43,
    "44_interpreting_negative_bank_balance_overdraft": arch_44,
    "45_budget_vs_actual_variance_calculation": arch_45,
    "46_classifying_variances_favourable_vs_unfavourable": arch_46,
    "47_investigating_significant_budget_variances": arch_47,
    "48_corrective_actions_for_cash_deficits": arch_48,
    "49_investment_strategies_for_cash_surpluses": arch_49,
    "50_comprehensive_cash_budget_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

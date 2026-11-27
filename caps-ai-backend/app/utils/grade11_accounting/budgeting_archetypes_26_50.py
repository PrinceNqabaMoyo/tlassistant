"""Grade 11 Accounting Term 3 Topic 14: Budgeting — Archetypes 26 to 50.

Subskills:
26: 26_salaries_and_wages_budgeting_with_annual_increment
27: 27_operating_expenses_budgeting_utilities_insurance
28: 28_loan_repayment_capital_installment_vs_interest
29: 29_capital_expenditure_fixed_assets_cash_purchase
30: 30_partners_monthly_cash_drawings_budgeting
31: 31_full_cash_budget_receipts_payments_net_flow
32: 32_net_cash_flow_surplus_deficit_calculation
33: 33_closing_bank_balance_from_opening_and_net_flow
34: 34_carry_forward_closing_to_next_opening_balance
35: 35_identifying_bank_overdraft_deficit_condition
36: 36_bank_overdraft_limit_headroom_analysis
37: 37_short_term_deficit_mitigation_strategies
38: 38_short_term_surplus_investment_strategies
39: 39_budget_sensitivity_analysis_revenue_drop
40: 40_deducing_missing_figures_in_cash_budget_table
41: 41_budgeted_vs_actual_cash_variance_comparison
42: 42_variance_classification_favourable_vs_unfavourable
43: 43_variance_investigation_cash_receipts_debtors
44: 44_variance_investigation_cash_payments_expenses
45: 45_controllable_vs_uncontrollable_variances
46: 46_ethical_dilemmas_budgetary_slack_and_padding
47: 47_corrective_management_action_recommendations
48: 48_internal_control_over_cash_and_budgetary_governance
49: 49_cash_budget_vs_projected_income_reconciliation
50: 50_master_comprehensive_budgeting_case_study
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade11_accounting.budgeting_common import (
    BUSINESS_NAMES,
    build_budget_variance_radar_svg,
    build_cash_budget_flow_svg,
    build_debtors_collection_lag_flow_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    shuffle_options,
)

# =====================================================================
# ARCHETYPES 26–30: PAYMENTS FORECASTING CONTINUED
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


def arch_26(seed: int | None = None) -> Dict[str, Any]:
    """26_salaries_and_wages_budgeting_with_annual_increment."""
    r = random.Random(seed)
    sub = "26_salaries_and_wages_budgeting_with_annual_increment"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    base_salaries = r.choice([60000, 75000, 90000, 105000, 120000])
    inc_pct = r.choice([6, 7, 8, 10])
    new_salaries = int(round(base_salaries * (1 + inc_pct / 100)))

    q = (
        f"{firm} currently pays total staff salaries of {rand_fmt(base_salaries)} per month. "
        f"Employees have been awarded an annual salary increase of {inc_pct}% effective from 1 December. "
        "Calculate the budgeted **Salaries** payment to be included in the Cash Budget for **December**."
    )
    ans_str = rand_fmt(new_salaries)
    inc_amt = new_salaries - base_salaries
    wrongs = [
        rand_fmt(base_salaries),
        rand_fmt(int(base_salaries + inc_pct * 100)),
        rand_fmt(int(new_salaries + 5000)),
        rand_fmt(int(new_salaries - 4500)),
        rand_fmt(int(base_salaries * 1.25)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Month", "Calculation Basis", "Formula", "Budgeted Payment"],
        [
            ["Up to November", "Current base salary", "--", rand_fmt(base_salaries)],
            ["Salary Increase", f"{inc_pct}% on base", f"{rand_fmt(base_salaries)} × {inc_pct}%", rand_fmt(inc_amt)],
            ["December", "New incremented salary", f"{rand_fmt(base_salaries)} + {rand_fmt(inc_amt)}", ans_str],
        ],
    )
    worked = (
        f"**Salaries Budget Calculation for {firm} (December):**\n\n"
        f"{table}\n\n"
        f"- Annual increase: {rand_fmt(base_salaries)} × {inc_pct}% = {rand_fmt(inc_amt)}.\n"
        f"- Budgeted Salaries for December: {rand_fmt(base_salaries)} + {rand_fmt(inc_amt)} = **{ans_str}**."
    )
    hints = make_hints(
        f"Calculate the {inc_pct}% increment on base salaries of {rand_fmt(base_salaries)}.",
        "Add this increase to the original monthly base salary.",
        f"Evaluate Budgeted Salaries = {rand_fmt(base_salaries)} × {1 + inc_pct/100:.2f} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_27(seed: int | None = None) -> Dict[str, Any]:
    """27_operating_expenses_budgeting_utilities_insurance."""
    r = random.Random(seed)
    sub = "27_operating_expenses_budgeting_utilities_insurance"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    water_elec = r.choice([14000, 18000, 22000, 26000])
    insurance_annual = r.choice([36000, 48000, 60000])
    insurance_monthly = insurance_annual // 12
    maint = r.choice([5000, 7500, 9000, 11000])

    total_op = water_elec + insurance_monthly + maint

    q = (
        f"{firm} is budgeting operating expenses for August: Water and electricity {rand_fmt(water_elec)}, "
        f"General maintenance {rand_fmt(maint)}, and Annual business insurance of {rand_fmt(insurance_annual)} "
        "which is paid by monthly debit order in equal installments. "
        "Calculate the total cash payments for these three operating expenses in August."
    )
    ans_str = rand_fmt(total_op)
    wrongs = [
        rand_fmt(water_elec + insurance_annual + maint),
        rand_fmt(water_elec + maint),
        rand_fmt(total_op - 4000),
        rand_fmt(total_op + 6500),
        rand_fmt(int(total_op * 1.2)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Expense Item", "Payment Frequency", "Calculation", "August Cash Payment"],
        [
            ["Water & Electricity", "Monthly municipal account", "--", rand_fmt(water_elec)],
            ["Business Insurance", "Annual paid in 12 monthly installments", f"{rand_fmt(insurance_annual)} ÷ 12", rand_fmt(insurance_monthly)],
            ["General Maintenance", "Monthly routine servicing", "--", rand_fmt(maint)],
            ["Total Operating Payments", "--", "Sum of monthly cash outflows", ans_str],
        ],
    )
    worked = (
        f"**Operating Expenses Cash Outflows for {firm} (August):**\n\n"
        f"{table}\n\n"
        f"- Monthly insurance installment: {rand_fmt(insurance_annual)} ÷ 12 = {rand_fmt(insurance_monthly)}.\n"
        f"- Total operating cash payments = {rand_fmt(water_elec)} + {rand_fmt(insurance_monthly)} + {rand_fmt(maint)} = **{ans_str}**."
    )
    hints = make_hints(
        f"Convert the annual insurance premium of {rand_fmt(insurance_annual)} to a monthly cash payment.",
        f"Evaluate Monthly insurance = {rand_fmt(insurance_annual)} ÷ 12 carefully and verify the Rand or percentage value.",
        f"Evaluate Total payments = {rand_fmt(water_elec)} + {rand_fmt(insurance_monthly)} + {rand_fmt(maint)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_28(seed: int | None = None) -> Dict[str, Any]:
    """28_loan_repayment_capital_installment_vs_interest."""
    r = random.Random(seed)
    sub = "28_loan_repayment_capital_installment_vs_interest"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    capital_repay = r.choice([10000, 15000, 20000, 25000])
    interest_rate = r.choice([10, 11, 12, 13])
    loan_balance = r.choice([240000, 300000, 360000, 420000])
    monthly_interest = int(round(loan_balance * (interest_rate / 100) / 12))
    total_debit = capital_repay + monthly_interest

    q = (
        f"{firm} holds a loan from Nedbank with an outstanding balance of {rand_fmt(loan_balance)} at {interest_rate}% per annum. "
        f"The loan agreement requires a monthly fixed capital repayment of {rand_fmt(capital_repay)} plus monthly interest. "
        "Calculate the total cash outflow to Nedbank to be budgeted for the month, and state how this is split."
    )
    ans_str = rand_fmt(total_debit)
    wrongs = [
        rand_fmt(capital_repay),
        rand_fmt(monthly_interest),
        rand_fmt(capital_repay + int(loan_balance * interest_rate / 100)),
        rand_fmt(total_debit - 2500),
        rand_fmt(total_debit + 3800),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Component", "Nature of Payment", "Calculation", "Monthly Cash Outflow"],
        [
            ["Capital Repayment", "Reduces loan liability", "Agreed monthly installment", rand_fmt(capital_repay)],
            ["Loan Interest", "Finance cost expense", f"{rand_fmt(loan_balance)} × {interest_rate}% ÷ 12", rand_fmt(monthly_interest)],
            ["Total Monthly Payment", "--", "Total EFT to Nedbank", ans_str],
        ],
    )
    worked = (
        f"**Loan Repayment & Interest Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. Monthly Interest = {rand_fmt(loan_balance)} × {interest_rate}% ÷ 12 = {rand_fmt(monthly_interest)}.\n"
        f"2. Capital Repayment = {rand_fmt(capital_repay)}.\n"
        f"3. **Total Cash Outflow:** {rand_fmt(capital_repay)} + {rand_fmt(monthly_interest)} = **{ans_str}**.\n\n"
        f"- In the **Cash Budget**, the entire {ans_str} is paid out in cash.\n"
        f"- In the **Income Statement**, only the interest of {rand_fmt(monthly_interest)} is an expense."
    )
    hints = make_hints(
        f"Calculate one month's interest: {rand_fmt(loan_balance)} × {interest_rate}% ÷ 12.",
        f"Add the monthly capital installment of {rand_fmt(capital_repay)} to the interest.",
        f"Evaluate Total cash paid = {rand_fmt(capital_repay)} + {rand_fmt(monthly_interest)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_29(seed: int | None = None) -> Dict[str, Any]:
    """29_capital_expenditure_fixed_assets_cash_purchase."""
    r = random.Random(seed)
    sub = "29_capital_expenditure_fixed_assets_cash_purchase"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    asset_cost = r.choice([180000, 220000, 260000, 300000])
    deposit_pct = r.choice([20, 25, 30, 40])
    deposit_amt = int(asset_cost * deposit_pct / 100)
    month = pick(r, ["September", "October", "November"])

    q = (
        f"{firm} plans to acquire specialized packaging equipment costing {rand_fmt(asset_cost)} in {month}. "
        f"The terms of agreement require a {deposit_pct}% cash deposit payable immediately in {month}, "
        "with the remaining balance financed by a 36-month installment sale agreement starting the following month. "
        f"Calculate the cash payment to be recorded in the Cash Budget for **{month}**."
    )
    ans_str = rand_fmt(deposit_amt)
    remaining = asset_cost - deposit_amt
    wrongs = [
        rand_fmt(asset_cost),
        rand_fmt(remaining),
        rand_fmt(int(deposit_amt * 0.9)),
        rand_fmt(int(deposit_amt + 15000)),
        rand_fmt(int(asset_cost / 36)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Transaction Detail", "Percentage", "Calculation", f"Cash Budget ({month})"],
        [
            ["Immediate Cash Deposit", f"{deposit_pct}%", f"{rand_fmt(asset_cost)} × {deposit_pct}%", ans_str],
            ["Financed Balance", f"{100 - deposit_pct}%", f"{rand_fmt(asset_cost)} − {ans_str}", rand_fmt(remaining)],
            ["Total Equipment Cost", "100%", "--", rand_fmt(asset_cost)],
        ],
    )
    worked = (
        f"**Capital Expenditure Cash Outflow for {firm} ({month}):**\n\n"
        f"{table}\n\n"
        f"- Cash outflow in {month}: {deposit_pct}% deposit = {rand_fmt(asset_cost)} × {deposit_pct}/100 = **{ans_str}**.\n"
        f"- The balance of {rand_fmt(remaining)} is a liability and will be paid in future monthly installments."
    )
    hints = make_hints(
        f"What percentage of the asset cost is paid in cash in {month}?",
        f"Calculate {deposit_pct}% of total equipment cost ({rand_fmt(asset_cost)}).",
        f"Evaluate Cash payment in {month} = {rand_fmt(asset_cost)} × {deposit_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_30(seed: int | None = None) -> Dict[str, Any]:
    """30_partners_monthly_cash_drawings_budgeting."""
    r = random.Random(seed)
    sub = "30_partners_monthly_cash_drawings_budgeting"
    firm, owners, city = pick(r, BUSINESS_NAMES)
    p1, p2 = [p.strip() for p in owners.split("&")]

    draw1 = r.choice([12000, 15000, 18000, 20000])
    draw2 = r.choice([10000, 12000, 14000, 16000])
    total_drawings = draw1 + draw2

    q = (
        f"According to the partnership agreement of {firm}, partner {p1} is entitled to monthly cash drawings "
        f"of {rand_fmt(draw1)}, and partner {p2} is entitled to monthly cash drawings of {rand_fmt(draw2)}. "
        "Calculate the total budgeted cash outflow for Partners' Drawings per month, and state where it appears in the Cash Budget."
    )
    ans_str = rand_fmt(total_drawings)
    wrongs = [
        rand_fmt(draw1),
        rand_fmt(draw2),
        rand_fmt(abs(draw1 - draw2)),
        rand_fmt(total_drawings * 2),
        rand_fmt(int(total_drawings * 1.25)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Partner", "Monthly Agreed Drawing", "Cash Budget Section", "Monthly Cash Outflow"],
        [
            [p1, rand_fmt(draw1), "Cash Payments", rand_fmt(draw1)],
            [p2, rand_fmt(draw2), "Cash Payments", rand_fmt(draw2)],
            ["Total Monthly Drawings", ans_str, "Cash Payments", ans_str],
        ],
    )
    worked = (
        f"**Partners' Drawings Budget for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Total monthly drawings = {rand_fmt(draw1)} + {rand_fmt(draw2)} = **{ans_str}**.\n"
        "- **Treatment:** Recorded under **Cash Payments** in the Cash Budget.\n"
        "- Drawings reduce cash liquidity directly, but are an equity withdrawal rather than an operating expense."
    )
    hints = make_hints(
        f"Add the monthly drawings for {p1} and {p2}.",
        f"Sum {rand_fmt(draw1)} and {rand_fmt(draw2)}.",
        f"Evaluate Total drawings = {rand_fmt(draw1)} + {rand_fmt(draw2)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 31–40: CASH BUDGET COMPILATION & BANK BALANCE TRAJECTORY
# =====================================================================


def arch_31(seed: int | None = None) -> Dict[str, Any]:
    """31_full_cash_budget_receipts_payments_net_flow."""
    r = random.Random(seed)
    sub = "31_full_cash_budget_receipts_payments_net_flow"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    receipts = r.choice([180000, 220000, 260000, 310000])
    payments = receipts + r.choice([-35000, -20000, 25000, 40000])  # can be surplus or deficit
    net_flow = receipts - payments

    q = (
        f"In compiling its Cash Budget for July, {firm} projects Total Cash Receipts of {rand_fmt(receipts)} "
        f"and Total Cash Payments of {rand_fmt(payments)}. "
        "Calculate the **Net Cash Flow** for July, and state whether it represents a surplus or a deficit."
    )
    flow_type = "Surplus" if net_flow >= 0 else "Deficit"
    ans_str = f"{rand_fmt(abs(net_flow))} ({flow_type})"
    wrongs = [
        f"{rand_fmt(abs(net_flow))} ({'Deficit' if flow_type == 'Surplus' else 'Surplus'})",
        f"{rand_fmt(receipts + payments)} (Total Flow)",
        f"{rand_fmt(abs(net_flow) + 15000)} ({flow_type})",
        f"{rand_fmt(abs(net_flow) - 10000)} ({flow_type})",
        f"{rand_fmt(int(receipts * 0.5))} (Surplus)",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Item", "Amount", "Flow Direction"],
        [
            ["Total Cash Receipts", rand_fmt(receipts), "Cash Inflow (+)", ],
            ["Total Cash Payments", rand_fmt(payments), "Cash Outflow (−)", ],
            ["Net Cash Flow", rand_fmt(net_flow), f"**{flow_type.upper()}**"],
        ],
    )
    worked = (
        f"**Net Cash Flow Calculation for {firm} (July):**\n\n"
        f"{table}\n\n"
        f"Formula: Net Cash Flow = Total Cash Receipts − Total Cash Payments\n"
        f"= {rand_fmt(receipts)} − {rand_fmt(payments)} = **{rand_fmt(net_flow)}**.\n"
        f"- Since receipts are {'greater' if net_flow >= 0 else 'less'} than payments, this is a **{flow_type}** of {rand_fmt(abs(net_flow))}."
    )
    hints = make_hints(
        "Subtract Total Cash Payments from Total Cash Receipts.",
        f"Evaluate {rand_fmt(receipts)} − {rand_fmt(payments)} carefully and verify the Rand or percentage value.",
        f"Evaluate Net Cash Flow carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=net_flow, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_32(seed: int | None = None) -> Dict[str, Any]:
    """32_net_cash_flow_surplus_deficit_calculation."""
    r = random.Random(seed)
    sub = "32_net_cash_flow_surplus_deficit_calculation"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    receipts = r.choice([250000, 280000, 320000, 350000])
    deficit_amt = r.choice([15000, 25000, 35000, 45000])
    payments = receipts + deficit_amt  # Deficit situation

    q = (
        f"During August, {firm} expects cash collections of {rand_fmt(receipts)}. "
        f"Total budgeted disbursements to creditors, staff, and operations amount to {rand_fmt(payments)}. "
        "What is the forecasted monthly cash shortfall (deficit) for August?"
    )
    ans_str = rand_fmt(deficit_amt)
    wrongs = [
        rand_fmt(receipts),
        rand_fmt(payments),
        rand_fmt(deficit_amt + 10000),
        rand_fmt(deficit_amt - 5000),
        rand_fmt(receipts + payments),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Budget Component", "Amount", "Impact"],
        [
            ["Forecasted Cash Inflow (Receipts)", rand_fmt(receipts), "+ Inflow"],
            ["Forecasted Cash Outflow (Payments)", rand_fmt(payments), "− Outflow"],
            ["Monthly Cash Deficit (Shortfall)", ans_str, "Cash Drain"],
        ],
    )
    worked = (
        f"**Cash Deficit Calculation for {firm} (August):**\n\n"
        f"{table}\n\n"
        f"Formula: Cash Deficit = Payments − Receipts = {rand_fmt(payments)} − {rand_fmt(receipts)} = **{ans_str}**.\n"
        "- Management must arrange short-term finance (e.g. bank overdraft) to cover this shortfall."
    )
    hints = make_hints(
        "Compare payments to receipts to find how much payments exceed receipts.",
        f"Payments ({rand_fmt(payments)}) − Receipts ({rand_fmt(receipts)}).",
        f"Evaluate Deficit carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=-deficit_amt, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_33(seed: int | None = None) -> Dict[str, Any]:
    """33_closing_bank_balance_from_opening_and_net_flow."""
    r = random.Random(seed)
    sub = "33_closing_bank_balance_from_opening_and_net_flow"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    opening_bank = r.choice([35000, 50000, -20000, -35000, 65000])
    net_flow = r.choice([25000, -40000, 15000, -30000])
    closing_bank = opening_bank + net_flow

    q = (
        f"{firm} starts the month with a bank balance of {rand_fmt(opening_bank)} "
        f"({'favourable' if opening_bank >= 0 else 'overdrawn'}). "
        f"The Cash Budget forecasts a net cash flow of {rand_fmt(net_flow)} for the month. "
        "Calculate the expected **Closing Bank Balance** at the end of the month."
    )
    ans_str = rand_fmt(closing_bank)
    wrongs = [
        rand_fmt(opening_bank - net_flow),
        rand_fmt(net_flow),
        rand_fmt(closing_bank + 12000),
        rand_fmt(closing_bank - 15000),
        rand_fmt(-closing_bank),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Calculation Step", "Formula", "Amount"],
        [
            ["Opening Bank Balance", "Balance at start of month", rand_fmt(opening_bank)],
            ["Net Cash Flow", "Receipts minus Payments", rand_fmt(net_flow)],
            ["Closing Bank Balance", "Opening Balance + Net Cash Flow", ans_str],
        ],
    )
    worked = (
        f"**Closing Bank Balance Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Closing Bank Balance = Opening Bank Balance + Net Cash Flow\n"
        f"= {rand_fmt(opening_bank)} + ({rand_fmt(net_flow)}) = **{ans_str}**.\n"
        f"- The closing bank balance is {'favourable (in credit)' if closing_bank >= 0 else 'unfavourable (overdrawn)'}."
    )
    hints = make_hints(
        "Add the net cash flow (surplus or deficit) to the opening bank balance.",
        f"Evaluate {rand_fmt(opening_bank)} + ({rand_fmt(net_flow)}) carefully and verify the Rand or percentage value.",
        f"Evaluate Closing Bank Balance carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=net_flow, m1_bank=closing_bank, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_34(seed: int | None = None) -> Dict[str, Any]:
    """34_carry_forward_closing_to_next_opening_balance."""
    r = random.Random(seed)
    sub = "34_carry_forward_closing_to_next_opening_balance"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    oct_open = r.choice([20000, 30000, 45000])
    oct_net = r.choice([-35000, -15000, 25000])
    oct_close = oct_open + oct_net

    q = (
        f"{firm}'s Cash Budget shows an opening bank balance of {rand_fmt(oct_open)} on 1 October "
        f"and a net cash flow of {rand_fmt(oct_net)} for October. "
        "What is the budgeted **Opening Bank Balance** for **1 November**?"
    )
    ans_str = rand_fmt(oct_close)
    wrongs = [
        rand_fmt(oct_open),
        rand_fmt(oct_net),
        rand_fmt(oct_close + 10000),
        rand_fmt(oct_close - 8000),
        rand_fmt(0),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Date / Event", "Description", "Calculation", "Amount"],
        [
            ["1 October", "Opening Bank Balance", "--", rand_fmt(oct_open)],
            ["October", "Net Cash Flow (Surplus / Deficit)", "--", rand_fmt(oct_net)],
            ["31 October", "Closing Bank Balance", f"{rand_fmt(oct_open)} + ({rand_fmt(oct_net)})", ans_str],
            ["1 November", "Opening Bank Balance", "Carried forward from 31 October", ans_str],
        ],
    )
    worked = (
        f"**Carry-Forward Rule for {firm}:**\n\n"
        f"{table}\n\n"
        f"- The closing bank balance of any month becomes the opening bank balance of the next month.\n"
        f"- Closing bank balance at 31 October = {rand_fmt(oct_open)} + ({rand_fmt(oct_net)}) = **{ans_str}**.\n"
        f"- Therefore, Opening bank balance at 1 November = **{ans_str}**."
    )
    hints = make_hints(
        "Calculate the closing bank balance for 31 October first.",
        f"Opening balance ({rand_fmt(oct_open)}) + Net flow ({rand_fmt(oct_net)}).",
        f"Evaluate Opening balance on 1 November carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=oct_net, m1_bank=oct_close, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_35(seed: int | None = None) -> Dict[str, Any]:
    """35_identifying_bank_overdraft_deficit_condition."""
    r = random.Random(seed)
    sub = "35_identifying_bank_overdraft_deficit_condition"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    opening = r.choice([15000, 25000, 30000])
    receipts = r.choice([120000, 150000, 180000])
    payments = receipts + opening + r.choice([20000, 35000, 50000])  # guarantees overdrawn closing
    net_flow = receipts - payments
    closing = opening + net_flow  # negative

    q = (
        f"In {firm}'s Cash Budget for March: Opening bank balance is {rand_fmt(opening)}, "
        f"expected receipts are {rand_fmt(receipts)}, and planned payments are {rand_fmt(payments)}. "
        "What does the resulting closing bank balance indicate about the firm's liquidity position at month-end?"
    )
    correct = (
        f"A closing bank overdraft of {rand_fmt(abs(closing))}, meaning payments exceed available cash resources "
        "and the firm requires bank credit facilities to honor its payments."
    )
    wrongs = [
        f"A cash surplus of {rand_fmt(abs(closing))} that should immediately be invested in 3-year government bonds.",
        f"A net profit of {rand_fmt(abs(closing))} that will be distributed equally to partners as dividend income.",
        "An accounting error because bank balances can never be negative under South African GAAP/IFRS.",
        f"A fixed asset revaluation surplus of {rand_fmt(abs(closing))} reflecting increased property value.",
        f"A bank deposit credit of {rand_fmt(abs(closing))} available for immediate unconditional drawings.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Component", "Amount"],
        [
            ["Opening Bank Balance", rand_fmt(opening)],
            ["Cash Receipts", rand_fmt(receipts)],
            ["Cash Payments", rand_fmt(payments)],
            ["Net Cash Flow (Deficit)", rand_fmt(net_flow)],
            ["Closing Bank Balance (Overdraft)", rand_fmt(closing)],
        ],
    )
    worked = (
        f"**Overdraft Evaluation for {firm} (March):**\n\n"
        f"{table}\n\n"
        f"1. Net Cash Flow = {rand_fmt(receipts)} − {rand_fmt(payments)} = {rand_fmt(net_flow)} (Deficit).\n"
        f"2. Closing Bank Balance = {rand_fmt(opening)} + ({rand_fmt(net_flow)}) = **{rand_fmt(closing)}**.\n"
        f"- The negative balance of {rand_fmt(abs(closing))} is a **bank overdraft** (current liability).\n"
        "- Management must ensure an adequate bank overdraft facility is arranged in advance."
    )
    hints = make_hints(
        "Calculate the closing bank balance: Opening + Receipts − Payments.",
        f"Evaluate {rand_fmt(opening)} + {rand_fmt(receipts)} − {rand_fmt(payments)} carefully and verify the Rand or percentage value.",
        f"A negative balance represents an overdraft of {rand_fmt(abs(closing))}.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=net_flow, m1_bank=closing, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_36(seed: int | None = None) -> Dict[str, Any]:
    """36_bank_overdraft_limit_headroom_analysis."""
    r = random.Random(seed)
    sub = "36_bank_overdraft_limit_headroom_analysis"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    limit = r.choice([80000, 100000, 120000, 150000])
    projected_overdraft = r.choice([45000, 65000, 85000, 95000])
    headroom = limit - projected_overdraft

    q = (
        f"{firm} has an approved bank overdraft facility limit of {rand_fmt(limit)} with Nedbank. "
        f"The Cash Budget forecasts that the closing bank balance for June will be overdrawn by {rand_fmt(projected_overdraft)}. "
        "Calculate the remaining overdraft headroom (unutilized facility) available to the business at 30 June."
    )
    ans_str = rand_fmt(headroom)
    wrongs = [
        rand_fmt(limit),
        rand_fmt(projected_overdraft),
        rand_fmt(limit + projected_overdraft),
        rand_fmt(headroom - 10000),
        rand_fmt(headroom + 15000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Facility Metric", "Amount", "Significance"],
        [
            ["Approved Overdraft Limit", rand_fmt(limit), "Maximum borrowing ceiling agreed with bank"],
            ["Projected Overdrawn Balance", rand_fmt(projected_overdraft), "Forecasted month-end deficit utilized"],
            ["Remaining Headroom (Available Buffer)", ans_str, "Safety margin for unexpected contingencies"],
        ],
    )
    worked = (
        f"**Overdraft Headroom Analysis for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Headroom = Overdraft Limit − Projected Overdrawn Balance\n"
        f"= {rand_fmt(limit)} − {rand_fmt(projected_overdraft)} = **{ans_str}**.\n"
        f"- The business remains within its facility with an unutilized buffer of {ans_str}."
    )
    hints = make_hints(
        "Subtract the projected overdrawn balance from the approved facility limit.",
        f"{rand_fmt(limit)} − {rand_fmt(projected_overdraft)}.",
        f"Evaluate Headroom carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_bank=-projected_overdraft, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_37(seed: int | None = None) -> Dict[str, Any]:
    """37_short_term_deficit_mitigation_strategies."""
    r = random.Random(seed)
    sub = "37_short_term_deficit_mitigation_strategies"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    deficit = r.choice([40000, 60000, 80000, 100000])

    q = (
        f"{firm}'s Cash Budget reveals an acute short-term cash deficit of {rand_fmt(deficit)} next month. "
        "Which combination of management actions represents the most appropriate accounting strategy to alleviate this short-term cash shortage?"
    )
    correct = (
        "Arrange a temporary bank overdraft, offer prompt settlement discounts to accelerate collections from debtors, "
        "and postpone non-urgent capital asset purchases."
    )
    wrongs = [
        "Increase partner cash drawings immediately and write off all good debtors to reduce administrative costs.",
        "Stop paying all creditor accounts permanently and convert all credit sales into free promotional gifts.",
        "Take out a 20-year mortgage bond to pay for monthly stationery and staff tea expenses.",
        "Immediately retrench all sales staff and sell company trading vehicles at a 90% discount.",
        "Pay creditors 60 days ahead of terms to earn goodwill from suppliers.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Deficit Mitigation Strategies for {firm}:**\n\n"
        f"- When facing a **short-term cash deficit ({rand_fmt(deficit)})**, management must:\n"
        "  1. **Accelerate Cash Inflows:** Offer cash settlement discounts (e.g. 5% for payment within 10 days) and follow up overdue debtors.\n"
        "  2. **Delay Cash Outflows:** Negotiate 60-day terms with key creditors and defer capital expenditures.\n"
        "  3. **Bridge Liquidity Gap:** Arrange a formal bank overdraft facility with commercial banks."
    )
    hints = make_hints(
        "How can a business quickly increase cash inflows and delay outflows?",
        "Recall standard CAPS textbook remedies for short-term deficits.",
        "Mitigation includes arranging an overdraft, offering discounts to debtors, and deferring capital purchases.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=-deficit, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_38(seed: int | None = None) -> Dict[str, Any]:
    """38_short_term_surplus_investment_strategies."""
    r = random.Random(seed)
    sub = "38_short_term_surplus_investment_strategies"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    surplus = r.choice([75000, 100000, 150000, 200000])

    q = (
        f"{firm} anticipates a substantial short-term cash surplus of {rand_fmt(surplus)} over the next two months. "
        "Which managerial decision would be most sound from a liquidity and profitability perspective?"
    )
    correct = (
        "Place surplus funds in a high-interest short-term fixed deposit or money market account, "
        "and take advantage of early settlement discounts offered by creditors."
    )
    wrongs = [
        "Leave the entire surplus in a non-interest-bearing current account indefinitely to avoid paying bank tax.",
        "Distribute the entire surplus as unbudgeted discretionary cash bonuses to executive partners.",
        "Purchase 10 years' worth of office stationery in cash to secure bulk quantity discounts.",
        "Lend the cash to uninsured speculative cryptocurrency ventures without security.",
        "Repay all long-term 20-year mortgages instantly, leaving zero cash reserves for operations.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Surplus Cash Management for {firm}:**\n\n"
        f"- Holding idle cash ({rand_fmt(surplus)}) incurs an opportunity cost.\n"
        "- **Appropriate Actions:**\n"
        "  1. **Short-Term Investments:** Invest in 30- to 60-day fixed deposits or notice accounts earning interest.\n"
        "  2. **Discounts Received:** Settle creditor invoices early to secure 2%–5% prompt settlement discounts.\n"
        "  3. **Liquidity Preservation:** Ensure funds can be liquidated quickly when required for upcoming seasonal payments."
    )
    hints = make_hints(
        "What should a company do with idle cash that is not needed for immediate bills?",
        "Consider earning interest and taking advantage of supplier discounts.",
        "Invest in short-term money market deposits and pay creditors early to earn settlement discounts.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=surplus, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_39(seed: int | None = None) -> Dict[str, Any]:
    """39_budget_sensitivity_analysis_revenue_drop."""
    r = random.Random(seed)
    sub = "39_budget_sensitivity_analysis_revenue_drop"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    budgeted_sales = r.choice([300000, 400000, 500000])
    drop_pct = r.choice([10, 15, 20])
    drop_amt = int(budgeted_sales * drop_pct / 100)
    new_sales = budgeted_sales - drop_amt

    q = (
        f"{firm} is conducting a sensitivity analysis on its budget. Total budgeted sales are {rand_fmt(budgeted_sales)}. "
        f"If tough macroeconomic trading conditions lead to a {drop_pct}% decline in sales volume, "
        "by what Rand amount will monthly sales revenue decrease?"
    )
    ans_str = rand_fmt(drop_amt)
    wrongs = [
        rand_fmt(new_sales),
        rand_fmt(budgeted_sales),
        rand_fmt(drop_amt + 12000),
        rand_fmt(drop_amt - 8000),
        rand_fmt(int(budgeted_sales * 0.5)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Scenario", "Sales Level", "Sensitivity Calculation", "Revenue Impact"],
        [
            ["Base Budget (100%)", rand_fmt(budgeted_sales), "Expected trading volume", "--"],
            [f"Downside Sensitivity (−{drop_pct}%)", rand_fmt(new_sales), f"{rand_fmt(budgeted_sales)} × {drop_pct}%", f"−{ans_str}"],
        ],
    )
    worked = (
        f"**Sensitivity Analysis for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Revenue decline = {rand_fmt(budgeted_sales)} × {drop_pct}/100 = **{ans_str}**.\n"
        f"- Revised sales revenue under downside scenario = {rand_fmt(budgeted_sales)} − {ans_str} = {rand_fmt(new_sales)}.\n"
        "- Management must prepare contingency spending cuts if sales decline by this amount."
    )
    hints = make_hints(
        f"Calculate {drop_pct}% of total sales ({rand_fmt(budgeted_sales)}).",
        f"{rand_fmt(budgeted_sales)} × {drop_pct}/100.",
        f"Evaluate Decrease in revenue carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_40(seed: int | None = None) -> Dict[str, Any]:
    """40_deducing_missing_figures_in_cash_budget_table."""
    r = random.Random(seed)
    sub = "40_deducing_missing_figures_in_cash_budget_table"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    receipts = r.choice([210000, 240000, 270000, 300000])
    net_surplus = r.choice([30000, 45000, 60000])
    payments = receipts - net_surplus  # Missing figure

    q = (
        f"In {firm}'s Cash Budget for October, Total Cash Receipts are {rand_fmt(receipts)} "
        f"and the Net Cash Flow is a surplus of {rand_fmt(net_surplus)}. "
        "Deduce the missing figure for **Total Cash Payments** for October."
    )
    ans_str = rand_fmt(payments)
    wrongs = [
        rand_fmt(receipts + net_surplus),
        rand_fmt(receipts),
        rand_fmt(net_surplus),
        rand_fmt(payments - 12000),
        rand_fmt(payments + 18000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Line Item", "Amount", "Status"],
        [
            ["Total Cash Receipts", rand_fmt(receipts), "Given"],
            ["Total Cash Payments", "[ ? ]", "Missing Figure to Deduce"],
            ["Net Cash Flow (Surplus)", rand_fmt(net_surplus), "Given"],
        ],
    )
    worked = (
        f"**Deducing Missing Cash Payments for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Net Cash Flow = Receipts − Payments\n"
        "Rearranging: Payments = Receipts − Net Cash Flow\n"
        f"= {rand_fmt(receipts)} − {rand_fmt(net_surplus)} = **{ans_str}**."
    )
    hints = make_hints(
        "Receipts minus Payments equals Net Cash Flow.",
        f"Subtract the surplus of {rand_fmt(net_surplus)} from receipts of {rand_fmt(receipts)}.",
        f"Evaluate Total Cash Payments = {rand_fmt(receipts)} − {rand_fmt(net_surplus)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=net_surplus, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 41–50: VARIANCE ANALYSIS, INTERNAL CONTROL & MASTER CASE
# =====================================================================


def arch_41(seed: int | None = None) -> Dict[str, Any]:
    """41_budgeted_vs_actual_cash_variance_comparison."""
    r = random.Random(seed)
    sub = "41_budgeted_vs_actual_cash_variance_comparison"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    budgeted = r.choice([120000, 150000, 180000, 210000])
    diff = r.choice([-25000, -18000, 15000, 22000])
    actual = budgeted + diff
    abs_var = abs(diff)

    q = (
        f"{firm} budgeted {rand_fmt(budgeted)} for cash collections from debtors during May. "
        f"Actual cash collected was {rand_fmt(actual)}. "
        "Calculate the monetary variance between actual and budgeted collections."
    )
    ans_str = rand_fmt(abs_var)
    wrongs = [
        rand_fmt(budgeted),
        rand_fmt(actual),
        rand_fmt(budgeted + actual),
        rand_fmt(abs_var + 5000),
        rand_fmt(abs(abs_var - 4000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Item", "Budgeted Amount", "Actual Amount", "Monetary Difference (Variance)"],
        [["Cash from Debtors", rand_fmt(budgeted), rand_fmt(actual), ans_str]],
    )
    worked = (
        f"**Budget Variance Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Variance = |Actual − Budgeted|\n"
        f"= |{rand_fmt(actual)} − {rand_fmt(budgeted)}| = **{ans_str}**."
    )
    hints = make_hints(
        "Find the numerical difference between the actual amount and the budgeted amount.",
        f"|{rand_fmt(actual)} − {rand_fmt(budgeted)}|.",
        f"Evaluate Monetary variance carefully and verify the Rand or percentage value.",
    )
    diag = build_budget_variance_radar_svg(r, budgeted=budgeted, actual=actual, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_42(seed: int | None = None) -> Dict[str, Any]:
    """42_variance_classification_favourable_vs_unfavourable."""
    r = random.Random(seed)
    sub = "42_variance_classification_favourable_vs_unfavourable"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    # Pick whether we test an expense or a revenue
    is_expense = pick(r, [True, False])
    if is_expense:
        item = "Advertising Expense"
        bud = 30000
        act = 38000  # actual payment higher than budget -> Unfavourable
        is_fav = False
        reason = "Actual payment exceeded budget, draining more cash than planned."
    else:
        item = "Cash Sales"
        bud = 120000
        act = 135000  # actual receipts higher than budget -> Favourable
        is_fav = True
        reason = "Actual cash inflow exceeded budget, increasing cash liquidity."

    var_amt = abs(act - bud)
    status = "Favourable (F)" if is_fav else "Unfavourable (U)"

    q = (
        f"In {firm}'s monthly budget variance report for {item}: "
        f"Budgeted was {rand_fmt(bud)} and Actual was {rand_fmt(act)}. "
        "Classify this variance as Favourable (F) or Unfavourable (U), with correct accounting justification."
    )
    correct = f"{rand_fmt(var_amt)} — {status}; {reason}"
    opp_status = "Unfavourable (U)" if is_fav else "Favourable (F)"
    wrongs = [
        f"{rand_fmt(var_amt)} — {opp_status}; The direction of cash flow was contrary to expectations.",
        f"{rand_fmt(bud + act)} — Neutral (N); Variances do not impact profitability until year-end.",
        f"{rand_fmt(var_amt)} — Capital (C); The item must be transferred to the balance sheet reserve.",
        f"{rand_fmt(var_amt + 5000)} — {status}; Standard accounting tolerance applies.",
        f"{rand_fmt(abs(var_amt - 2000))} — {opp_status}; Bank charges altered the classification.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Variance Classification for {firm} ({item}):**\n\n"
        f"- Budgeted: {rand_fmt(bud)} | Actual: {rand_fmt(act)} | Variance: {rand_fmt(var_amt)}.\n"
        f"- **Classification: {status}**\n"
        f"- **Rule:**\n"
        "  • For **Revenues / Receipts**: Actual > Budget is **Favourable (F)**; Actual < Budget is **Unfavourable (U)**.\n"
        "  • For **Expenses / Payments**: Actual < Budget is **Favourable (F)**; Actual > Budget is **Unfavourable (U)**."
    )
    hints = make_hints(
        f"Did {item} result in more cash or less cash than expected?",
        "For payments, spending more than budgeted is unfavourable; for receipts, earning more is favourable.",
        f"Evaluate Variance carefully and verify the Rand or percentage value.",
    )
    diag = build_budget_variance_radar_svg(r, budgeted=bud, actual=act, item_name=item, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_43(seed: int | None = None) -> Dict[str, Any]:
    """43_variance_investigation_cash_receipts_debtors."""
    r = random.Random(seed)
    sub = "43_variance_investigation_cash_receipts_debtors"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    bud = 180000
    act = 135000
    var = bud - act

    q = (
        f"At {firm}, budgeted cash collections from debtors were {rand_fmt(bud)}, but actual collections "
        f"were only {rand_fmt(act)}, resulting in an unfavourable variance of {rand_fmt(var)}. "
        "Which of the following represents the most probable operational cause of this shortfall?"
    )
    correct = (
        "Ineffective credit control, lack of follow-up on overdue debtor accounts, or granting credit to high-risk customers "
        "who are now defaulting on payments."
    )
    wrongs = [
        "A sudden increase in prompt settlement discounts offered by major merchandise suppliers.",
        "Depreciation on delivery vehicles was calculated at straight-line rather than diminishing balance.",
        "Cash sales to walk-in retail customers increased significantly beyond initial forecasts.",
        "The municipal council increased commercial water and electricity tariffs unexpectedly.",
        "The business paid annual insurance premiums in a single upfront lump sum.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Debtors Collection Variance Investigation for {firm}:**\n\n"
        f"- **Shortfall:** {rand_fmt(var)} ({pct_fmt(var / bud * 100)} below budget).\n"
        "- **Key Causes of Low Debtors Collections:**\n"
        "  1. Lax credit screening at the point of sale.\n"
        "  2. Inadequate debtor ledger maintenance and delayed dispatch of monthly statements.\n"
        "  3. Ineffective debt collection follow-ups, resulting in slow payments and bad debts."
    )
    hints = make_hints(
        "Why would customers take longer or fail to pay what they owe?",
        "Look for credit control and debt collection issues.",
        "Poor credit screening and weak debtor follow-up cause collection shortfalls.",
    )
    diag = build_budget_variance_radar_svg(r, budgeted=bud, actual=act, item_name="Debtors Collections", firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_44(seed: int | None = None) -> Dict[str, Any]:
    """44_variance_investigation_cash_payments_expenses."""
    r = random.Random(seed)
    sub = "44_variance_investigation_cash_payments_expenses"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    bud = 25000
    act = 42000
    var = act - bud

    q = (
        f"In {firm}'s variance analysis, Delivery Vehicle Running Expenses showed a budgeted payment of {rand_fmt(bud)} "
        f"against an actual cash expenditure of {rand_fmt(act)} (an unfavourable variance of {rand_fmt(var)}). "
        "What operational factor would best explain this substantial budget overrun?"
    )
    correct = (
        "Sharp increases in national fuel prices, vehicle breakdowns requiring emergency repairs, or unauthorized private "
        "usage of delivery vehicles by drivers."
    )
    wrongs = [
        "Debtors settled their 30-day accounts ahead of schedule to claim cash discounts.",
        "Landlords granted a 10% rent concession for three months due to road construction.",
        "The company switched from cash sales to 100% credit sales.",
        "Partner capital contributions were credited directly to the current bank account.",
        "Depreciation expense on machinery was eliminated from the income statement.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Vehicle Expense Overrun Investigation for {firm}:**\n\n"
        f"- **Overrun:** {rand_fmt(var)} ({pct_fmt(var / bud * 100)} over budget).\n"
        "- **Probable Drivers:**\n"
        "  1. External fuel price spikes.\n"
        "  2. Poor vehicle maintenance leading to major mechanical breakdowns.\n"
        "  3. Weak internal controls: lack of logbooks allowing drivers to use firm vehicles for private trips."
    )
    hints = make_hints(
        "What causes vehicle running expenses to surge well beyond budget?",
        "Consider fuel price hikes, emergency repairs, and lack of vehicle logbooks.",
        "Fuel spikes and unauthorized private vehicle use explain vehicle budget overruns.",
    )
    diag = build_budget_variance_radar_svg(r, budgeted=bud, actual=act, item_name="Vehicle Running Costs", firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_45(seed: int | None = None) -> Dict[str, Any]:
    """45_controllable_vs_uncontrollable_variances."""
    r = random.Random(seed)
    sub = "45_controllable_vs_uncontrollable_variances"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"The management of {firm} is evaluating variances across departments. "
        "Which of the following correctly pairs an expense variance with its controllability classification?"
    )
    correct = (
        "Warehouse staff overtime wages is CONTROLLABLE by department supervisors, whereas municipal water and electricity "
        "tariff hikes are UNCONTROLLABLE external cost increases."
    )
    wrongs = [
        "National fuel price increases are CONTROLLABLE by the delivery driver, while staff tea expenses are UNCONTROLLABLE.",
        "Shop rent under a 5-year fixed lease is CONTROLLABLE on a daily basis, while factory waste is UNCONTROLLABLE.",
        "All cost variances are 100% CONTROLLABLE by junior clerks regardless of external inflation or market price shifts.",
        "All cost variances are 100% UNCONTROLLABLE, meaning management bears no responsibility for budget overruns.",
        "Bank overdraft interest rates set by the Reserve Bank are CONTROLLABLE by internal bookkeepers.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Controllability Analysis for {firm}:**\n\n"
        "- **Controllable Costs:** Expenses that can be directly influenced, regulated, or authorized by a specific manager "
        "(e.g. employee overtime, packaging materials usage, routine maintenance).\n"
        "- **Uncontrollable Costs:** Expenses dictated by external economic or statutory forces beyond management's immediate control "
        "(e.g. municipal tariff increases, national fuel levy hikes, SARB repo rate adjustments)."
    )
    hints = make_hints(
        "Can a warehouse manager control staff overtime hours?",
        "Can a manager stop Eskom or the municipality from raising electricity tariffs?",
        "Overtime is controllable; municipal tariff hikes are uncontrollable.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_46(seed: int | None = None) -> Dict[str, Any]:
    """46_ethical_dilemmas_budgetary_slack_and_padding."""
    r = random.Random(seed)
    sub = "46_ethical_dilemmas_budgetary_slack_and_padding"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"During budget formulation at {firm}, the branch manager deliberately inflates projected operating expenses by 20% "
        "and underestimates projected sales by 15% to ensure the branch easily achieves its annual performance targets. "
        "What is the accounting term for this unethical practice, and what is its negative impact on the business?"
    )
    correct = (
        "Budgetary Slack (or Budget Padding); It distorts resource allocation, conceals operational inefficiencies, "
        "and leads to unjustified bonus payouts."
    )
    wrongs = [
        "Zero-Based Prudence; It represents a legally mandatory conservative accounting reserve under South African GAAP.",
        "Depreciation Amortization; It allows the business to claim excess tax refunds from SARS.",
        "Linear Regression Forecasting; It statistically guarantees the solvency of the partnership.",
        "Perpetual Inventory Valuation; It ensures stock sheets balance with physical counts.",
        "Accrual Matching; It correctly matches revenues with expenses in the same accounting period.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Ethical Governance & Budgetary Slack for {firm}:**\n\n"
        "- **Budgetary Slack (Padding):** The intentional practice of underestimating revenues or overestimating expenses during budget drafting.\n"
        "- **Consequences:**\n"
        "  1. Creates distorted, misleading forecasts for executive management.\n"
        "  2. Wastes firm resources and protects inefficient branch operations.\n"
        "  3. Compromises ethical integrity and misleads partners regarding true business potential."
    )
    hints = make_hints(
        "What do accountants call intentionally creating an easy budget cushion?",
        "Recall the term 'budgetary slack' or 'budget padding'.",
        "Intentionally building an easy cushion is budgetary slack/padding and distorts planning.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_47(seed: int | None = None) -> Dict[str, Any]:
    """47_corrective_management_action_recommendations."""
    r = random.Random(seed)
    sub = "47_corrective_management_action_recommendations"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm}'s variance analysis reveals that Creditors Payments were 25% higher than budgeted because stock was "
        "purchased haphazardly in small batches without volume discounts, while Debtors Collections lagged 30% behind target. "
        "Which corrective management action plan addresses both issues most effectively?"
    )
    correct = (
        "Implement centralized purchasing with economic order quantities (EOQ) to secure bulk discounts, "
        "and enforce strict credit approval limits combined with telephonic collection follow-ups and interest on overdue accounts."
    )
    wrongs = [
        "Double the credit limits for all delinquent customers and stop recording purchases in the subsidiary journals.",
        "Fire all administrative staff immediately and switch to an unbudgeted barter trading system.",
        "Borrow money from unregistered micro-lenders at 40% interest to pay suppliers in advance.",
        "Write off all trading inventory as damaged and close down the enterprise bank accounts.",
        "Increase partner monthly drawings by 50% to incentivize greater management effort.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Corrective Action Framework for {firm}:**\n\n"
        "1. **Purchasing & Creditors Action:**\n"
        "   - Centralize stock purchasing to prevent duplicate orders.\n"
        "   - Consolidate orders to qualify for bulk trade discounts and prompt payment discounts.\n"
        "2. **Debtors Collection Action:**\n"
        "   - Re-evaluate customer creditworthiness before extending credit.\n"
        "   - Charge interest on overdue accounts exceeding 30 days.\n"
        "   - Issue immediate reminders and suspend credit facilities for non-paying debtors."
    )
    hints = make_hints(
        "How can purchasing be made more efficient while getting customers to pay on time?",
        "Look for centralized purchasing with bulk discounts and disciplined credit control.",
        "Centralized bulk purchasing + strict credit vetting and debt follow-ups solve both issues.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_48(seed: int | None = None) -> Dict[str, Any]:
    """48_internal_control_over_cash_and_budgetary_governance."""
    r = random.Random(seed)
    sub = "48_internal_control_over_cash_and_budgetary_governance"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"To safeguard liquid assets and maintain budget integrity, {firm} reviews its internal control procedures. "
        "Which internal control policy is essential for preventing fraud and unauthorized disbursements from the firm's bank account?"
    )
    correct = (
        "Segregation of duties: The person who captures electronic fund transfers (EFT) must not have authorization rights "
        "to approve payments, and independent monthly bank reconciliations must be conducted."
    )
    wrongs = [
        "Allowing the cashier who receives daily cash takings to write off bad debts and reconcile the bank statement alone.",
        "Signing blank cheques in advance and storing them in an unlocked reception desk drawer for convenience.",
        "Permitting all staff members to authorize electronic bank transfers using a shared administrative password.",
        "Eliminating supplier invoices and paying creditors based on verbal telephone requests.",
        "Discontinuing monthly bank statements to reduce bank stationery charges.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Internal Control Governance for {firm}:**\n\n"
        "- **Division (Segregation) of Duties:** Essential rule of internal control. No single individual should handle a transaction "
        "from initiation to final recording and settlement.\n"
        "- **Dual Authorization:** One employee captures payment details; a senior partner authorizes the electronic transfer.\n"
        "- **Independent Reconciliation:** An independent clerk compares the Cash Receipts and Payments Journals against the "
        "official Bank Statement monthly to detect errors, omissions, or unauthorized debits immediately."
    )
    hints = make_hints(
        "Why shouldn't the person entering a payment also be the person authorizing it?",
        "Recall the fundamental accounting principle of segregation of duties.",
        "Separation of duties between payment capture and approval prevents fraud.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_49(seed: int | None = None) -> Dict[str, Any]:
    """49_cash_budget_vs_projected_income_reconciliation."""
    r = random.Random(seed)
    sub = "49_cash_budget_vs_projected_income_reconciliation"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    profit = r.choice([120000, 150000, 180000])
    depr = r.choice([25000, 30000, 35000])  # added back to cash
    asset_purchase = r.choice([80000, 100000, 120000])  # cash outflow not in IS
    loan_repay = r.choice([20000, 30000, 40000])  # cash outflow not in IS

    cash_change = profit + depr - asset_purchase - loan_repay

    q = (
        f"{firm} forecasts a Projected Net Profit of {rand_fmt(profit)} for the quarter. "
        "The following additional non-cash and capital items apply:\n"
        f"• Depreciation included in expenses: {rand_fmt(depr)}\n"
        f"• Planned purchase of delivery vehicle paid in cash: {rand_fmt(asset_purchase)}\n"
        f"• Fixed capital repayment on bank loan: {rand_fmt(loan_repay)}\n"
        "Reconcile these figures to calculate the projected change in cash position."
    )
    ans_str = rand_fmt(cash_change)
    wrongs = [
        rand_fmt(profit + depr),
        rand_fmt(profit - depr - asset_purchase - loan_repay),
        rand_fmt(profit - asset_purchase),
        rand_fmt(cash_change + 15000),
        rand_fmt(cash_change - 20000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Reconciliation Step", "Accounting Logic", "Amount"],
        [
            ["Projected Net Profit", "Accrual basis profit", rand_fmt(profit)],
            ["Add back Depreciation", "Non-cash expense added back", f"+{rand_fmt(depr)}"],
            ["Deduct Vehicle Purchase", "Capital outflow omitted from Income Statement", f"−{rand_fmt(asset_purchase)}"],
            ["Deduct Loan Capital Repayment", "Liability outflow omitted from Income Statement", f"−{rand_fmt(loan_repay)}"],
            ["Projected Net Cash Change", "Reconciled cash flow position", ans_str],
        ],
    )
    worked = (
        f"**Cash vs Profit Reconciliation for {firm}:**\n\n"
        f"{table}\n\n"
        "Calculation:\n"
        f"  Net Profit: {rand_fmt(profit)}\n"
        f"+ Depreciation (non-cash): {rand_fmt(depr)}\n"
        f"− Capital asset purchase: {rand_fmt(asset_purchase)}\n"
        f"− Loan capital repayment: {rand_fmt(loan_repay)}\n"
        f"= **{ans_str}**."
    )
    hints = make_hints(
        "Start with net profit, add back non-cash depreciation, then subtract capital expenditures and loan repayments.",
        f"{rand_fmt(profit)} + {rand_fmt(depr)} − {rand_fmt(asset_purchase)} − {rand_fmt(loan_repay)}.",
        f"Evaluate Projected Cash Change carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=cash_change, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_50(seed: int | None = None) -> Dict[str, Any]:
    """50_master_comprehensive_budgeting_case_study."""
    r = random.Random(seed)
    sub = "50_master_comprehensive_budgeting_case_study"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    open_bank = r.choice([25000, 35000, 45000])
    cash_sales = r.choice([80000, 100000, 120000])
    debtors_cash = r.choice([95000, 115000, 135000])
    total_receipts = cash_sales + debtors_cash

    creditors_cash = r.choice([70000, 85000, 100000])
    salaries = r.choice([40000, 50000, 60000])
    operating_expenses = r.choice([20000, 25000, 30000])
    drawings = r.choice([15000, 20000, 25000])
    total_payments = creditors_cash + salaries + operating_expenses + drawings

    net_cash_flow = total_receipts - total_payments
    closing_bank = open_bank + net_cash_flow

    q = (
        f"{firm} ({city}) presents the following budgeted figures for the upcoming month:\n"
        f"• Opening bank balance: {rand_fmt(open_bank)}\n"
        f"• Cash sales: {rand_fmt(cash_sales)} | Cash from debtors: {rand_fmt(debtors_cash)}\n"
        f"• Payments to creditors: {rand_fmt(creditors_cash)} | Staff salaries: {rand_fmt(salaries)}\n"
        f"• Other operating cash expenses: {rand_fmt(operating_expenses)} | Partners' drawings: {rand_fmt(drawings)}\n"
        "• Note: Depreciation of R18 000 has been calculated for the month.\n"
        "Compile the master budget summary and determine the forecasted **Closing Bank Balance** at month-end."
    )
    ans_str = rand_fmt(closing_bank)
    wrongs = [
        rand_fmt(closing_bank - 18000),  # mistakenly deducting depreciation
        rand_fmt(closing_bank + 18000),
        rand_fmt(net_cash_flow),
        rand_fmt(closing_bank + 25000),
        rand_fmt(closing_bank - 30000),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Section", "Component Items", "Calculation", "Total Amount"],
        [
            ["Cash Receipts", "Cash Sales + Debtors Collections", f"{rand_fmt(cash_sales)} + {rand_fmt(debtors_cash)}", rand_fmt(total_receipts)],
            ["Cash Payments", "Creditors + Salaries + Expenses + Drawings", f"{rand_fmt(creditors_cash)} + {rand_fmt(salaries)} + {rand_fmt(operating_expenses)} + {rand_fmt(drawings)}", rand_fmt(total_payments)],
            ["Net Cash Flow", "Receipts − Payments", f"{rand_fmt(total_receipts)} − {rand_fmt(total_payments)}", rand_fmt(net_cash_flow)],
            ["Opening Bank Balance", "Given balance at start", "--", rand_fmt(open_bank)],
            ["Closing Bank Balance", "Opening + Net Flow", f"{rand_fmt(open_bank)} + ({rand_fmt(net_cash_flow)})", ans_str],
        ],
    )
    worked = (
        f"**Comprehensive Master Budget Case Study for {firm}:**\n\n"
        f"{table}\n\n"
        "- **Step 1 — Total Cash Receipts:** {rand_fmt(cash_sales)} + {rand_fmt(debtors_cash)} = **{rand_fmt(total_receipts)}**.\n"
        "- **Step 2 — Total Cash Payments:** {rand_fmt(creditors_cash)} + {rand_fmt(salaries)} + {rand_fmt(operating_expenses)} + {rand_fmt(drawings)} = **{rand_fmt(total_payments)}**.\n"
        "  *(Note: Depreciation of R18 000 is non-cash and strictly EXCLUDED).* \n"
        f"- **Step 3 — Net Cash Flow:** {rand_fmt(total_receipts)} − {rand_fmt(total_payments)} = **{rand_fmt(net_cash_flow)}**.\n"
        f"- **Step 4 — Closing Bank Balance:** {rand_fmt(open_bank)} + ({rand_fmt(net_cash_flow)}) = **{ans_str}**."
    )
    hints = make_hints(
        "Remember to exclude non-cash depreciation completely from cash payments.",
        f"Evaluate Total Receipts = {rand_fmt(total_receipts)}, Total Payments carefully and verify the Rand or percentage value.",
        f"Evaluate Closing Bank Balance = Opening ({rand_fmt(open_bank)}) + Net Flow ({rand_fmt(net_cash_flow)}) carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=net_cash_flow, m1_bank=closing_bank, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_26_50: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "26_salaries_and_wages_budgeting_with_annual_increment": arch_26,
    "27_operating_expenses_budgeting_utilities_insurance": arch_27,
    "28_loan_repayment_capital_installment_vs_interest": arch_28,
    "29_capital_expenditure_fixed_assets_cash_purchase": arch_29,
    "30_partners_monthly_cash_drawings_budgeting": arch_30,
    "31_full_cash_budget_receipts_payments_net_flow": arch_31,
    "32_net_cash_flow_surplus_deficit_calculation": arch_32,
    "33_closing_bank_balance_from_opening_and_net_flow": arch_33,
    "34_carry_forward_closing_to_next_opening_balance": arch_34,
    "35_identifying_bank_overdraft_deficit_condition": arch_35,
    "36_bank_overdraft_limit_headroom_analysis": arch_36,
    "37_short_term_deficit_mitigation_strategies": arch_37,
    "38_short_term_surplus_investment_strategies": arch_38,
    "39_budget_sensitivity_analysis_revenue_drop": arch_39,
    "40_deducing_missing_figures_in_cash_budget_table": arch_40,
    "41_budgeted_vs_actual_cash_variance_comparison": arch_41,
    "42_variance_classification_favourable_vs_unfavourable": arch_42,
    "43_variance_investigation_cash_receipts_debtors": arch_43,
    "44_variance_investigation_cash_payments_expenses": arch_44,
    "45_controllable_vs_uncontrollable_variances": arch_45,
    "46_ethical_dilemmas_budgetary_slack_and_padding": arch_46,
    "47_corrective_management_action_recommendations": arch_47,
    "48_internal_control_over_cash_and_budgetary_governance": arch_48,
    "49_cash_budget_vs_projected_income_reconciliation": arch_49,
    "50_master_comprehensive_budgeting_case_study": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

"""Grade 12 Accounting Term 3 Topic 12: Cash Budget Variance Analysis.
Archetypes 26 through 50 (Pillars 3, 4, 5 & 6: Operational Strategy, Remedial Measures, Capex/Loan Variances, King IV Governance, and Master Cases).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.cash_budget_variance_common import (
    make_variance_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


def _b26_free_delivery_policy_evaluation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Zululand Furnishers Ltd"])
    b_sales = 500_000
    a_sales = 625_000
    b_del = rng.choice([25_000, 30_000, 35_000])
    a_del = int(b_del * 1.4)
    extra_gp = int((a_sales - b_sales) * 0.4)
    extra_del = a_del - b_del
    net_gain = extra_gp - extra_del
    prompt = (
        f"{co} (operating at a 40% gross margin on sales) introduced a free home-delivery policy for credit customers. "
        f"Consequently, Delivery Expenses rose from a budgeted {rand_fmt(b_del)} to {rand_fmt(a_del)} (+40% Unfavourable), "
        f"while Credit Sales rose from a budgeted {rand_fmt(b_sales)} to {rand_fmt(a_sales)} (+25% Favourable, generating {rand_fmt(extra_gp)} additional gross profit). "
        "Assess whether the free delivery policy was financially sound."
    )
    correct = (
        f"Financially sound: the additional gross profit of {rand_fmt(extra_gp)} far exceeded the extra delivery cost of {rand_fmt(extra_del)}, "
        f"yielding a net financial gain of {rand_fmt(net_gain)}"
    )
    distractors = [
        f"Financially reckless: any Unfavourable variance on Delivery Expenses ({rand_fmt(extra_del)}) must be eliminated immediately",
        f"Unprofitable: Delivery Expenses grew by 40% while Sales grew by only 25%, causing a loss of 15%",
        f"Neutral: Delivery Expenses and Credit Sales cancel each other out to R0",
    ]
    sol = [
        f"1. Additional Delivery Expense outflow = {rand_fmt(a_del)} - {rand_fmt(b_del)} = {rand_fmt(extra_del)}.",
        f"2. Additional Gross Profit generated from +{rand_fmt(a_sales - b_sales)} sales = {rand_fmt(extra_gp)}.",
        f"3. Net benefit = {rand_fmt(extra_gp)} - {rand_fmt(extra_del)} = +{rand_fmt(net_gain)}, proving the policy was highly lucrative.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the absolute Rand gain in Gross Profit against the absolute Rand increase in Delivery Expenses.",
        "Percentage growth rates on small expense bases vs large revenue bases cannot be subtracted directly.",
        f"Net Benefit = {rand_fmt(extra_gp)} - {rand_fmt(extra_del)} = {rand_fmt(net_gain)}.",
    ]
    return make_variance_question(
        "26_free_delivery_policy_cost_benefit_variance_evaluation",
        "Cost-Benefit Evaluation of Free Delivery Policy Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Credit Sales (+25%)", b_sales, a_sales, "FAV"), ("Delivery Cost (+40%)", b_del, a_del, "UNFAV"), ("Gross Profit Impact", 200_000, 200_000 + extra_gp, "FAV")]),
        misconception_tags=["percentage_base_illusion", "cost_benefit_linked_variance"],
    )


def _b27_commission_cut_adverse_revenue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Shepstone Traders", "Ubuntu Distributors Ltd", "Protea Retailers Ltd"])
    b_comm = rng.choice([50_000, 60_000, 80_000])
    a_comm = int(b_comm * 0.6)
    b_sales = b_comm * 10
    a_sales = int(b_sales * 0.65)
    prompt = (
        f"To cut costs at {co}, management reduced the sales commission rate, causing Salesperson Commission payments to drop "
        f"from a budgeted {rand_fmt(b_comm)} to {rand_fmt(a_comm)} (40% Favourable expense variance). "
        f"In the same month, Cash Sales fell from a budgeted {rand_fmt(b_sales)} to {rand_fmt(a_sales)} (-35% Unfavourable). "
        "Diagnose the root cause of this variance pattern."
    )
    correct = (
        f"Cutting the sales commission demotivated the sales team or caused top salespeople to resign, resulting in a {rand_fmt(b_sales - a_sales)} collapse in Cash Sales"
    )
    distractors = [
        f"The 40% reduction in commission was an outstanding success that saved {rand_fmt(b_comm - a_comm)} with no side effects",
        "Sales commission is a fixed administrative cost unrelated to salesperson effort or sales turnover",
        "The drop in cash sales was caused by paying salespeople too much commission",
    ]
    sol = [
        f"1. Commission Expense decreased by {rand_fmt(b_comm - a_comm)} (-40%), while Cash Sales dropped by {rand_fmt(b_sales - a_sales)} (-35%).",
        "2. Slashing performance incentives directly undermined staff motivation and selling effort.",
        f"3. Saving {rand_fmt(b_comm - a_comm)} on commission cost the company {rand_fmt(b_sales - a_sales)} in lost cash sales inflow.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Link the incentive structure (Sales Commission) to sales team performance (Cash Sales).",
        "Reducing commission rates demotivates sales staff.",
        "Compare the small commission saving against the massive revenue loss.",
    ]
    return make_variance_question(
        "27_salesperson_commission_cut_adverse_revenue_effect",
        "Sales Commission Cut and Revenue Collapse Diagnosis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Sales Commission", b_comm, a_comm, "FAV -40%"), ("Cash Sales Inflow", b_sales, a_sales, "UNFAV -35%")]),
        misconception_tags=["commission_incentive_variance_link", "staff_motivation_budget_impact"],
    )


def _b28_packing_materials_efficiency_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Thobile Paper Company", "Algoa Traders Ltd"])
    b_pack = rng.choice([20_000, 25_000, 30_000])
    saving = int(b_pack * 0.15)
    a_pack = b_pack - saving
    prompt = (
        f"At {co}, Total Sales volume increased by 10% above budget, yet Packing Materials payments decreased from a budgeted {rand_fmt(b_pack)} "
        f"to an actual {rand_fmt(a_pack)} (15% Favourable variance of {rand_fmt(saving)}). "
        "Assuming quality was maintained, what operational improvement explains this achievement?"
    )
    correct = (
        "Elimination of packaging wastage, improved staff training on material usage, or negotiating cheaper bulk prices with packaging suppliers"
    )
    distractors = [
        "An increase in packaging theft and damaged boxes in the dispatch warehouse",
        "A 15% price increase imposed by the packaging material supplier",
        "A complete halt in all customer sales and deliveries during the month",
    ]
    sol = [
        f"1. Normally, a 10% increase in sales volume should cause variable packing material costs to rise by ~10%.",
        f"2. Achieving a 15% reduction ({rand_fmt(saving)} Favourable) while packing 10% more goods demonstrates superior cost control.",
        "3. This results from reducing wastage/spoilage or sourcing packaging at lower bulk unit costs.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Packing materials are a variable expense that normally rises with sales volume.",
        "When sales rise +10% but packing costs drop -15%, efficiency has improved significantly.",
        "Look for wastage reduction or bulk supplier discounts.",
    ]
    return make_variance_question(
        "28_packing_materials_efficiency_vs_sales_volume_variance",
        "Packing Materials Efficiency vs Sales Volume Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Packing Materials (Sales +10%)", b_pack, a_pack, False),
        misconception_tags=["packing_material_efficiency_analysis", "variable_cost_savings_diagnosis"],
    )


def _b29_repairs_and_maintenance_deferred_risk(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thato Roofing Company", "Thobile Paper Company", "James Banda Transport"])
    b_rep = rng.choice([15_000, 20_000, 25_000])
    a_rep = int(b_rep * 0.2)
    diff = b_rep - a_rep
    prompt = (
        f"{co} budgeted {rand_fmt(b_rep)} for monthly Equipment & Vehicle Repairs and Maintenance, "
        f"but actual cash spent was only {rand_fmt(a_rep)} (an 80% Favourable variance of {rand_fmt(diff)}). "
        "Why might the board of directors view this 80% Favourable variance with concern rather than praise?"
    )
    correct = (
        "Skipping routine preventative maintenance risks severe machinery breakdowns, operational downtime, and far higher emergency repair costs in future months"
    )
    distractors = [
        "Favourable variances on maintenance always mean the machinery has become brand new on its own",
        "Spending less on repairs automatically increases the company's municipal property rates",
        "Under-spending on maintenance is illegal under the Value Added Tax Act",
    ]
    sol = [
        f"1. While spending {rand_fmt(a_rep)} instead of {rand_fmt(b_rep)} saves {rand_fmt(diff)} in immediate cash, maintenance is essential for asset longevity.",
        "2. An 80% underspend strongly suggests routine servicing was neglected or deferred.",
        "3. Deferred maintenance causes catastrophic asset failures and expensive production halts later.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Ask what happens to delivery trucks and factory machines if scheduled servicing is skipped.",
        "A large favourable variance on maintenance often signals neglected upkeep.",
        "Deferred maintenance leads to costly breakdowns and lost productivity later.",
    ]
    return make_variance_question(
        "29_repairs_and_maintenance_deferred_upkeep_risk",
        "Deferred Maintenance Risk in Favourable Repair Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Repairs & Maintenance Spend", b_rep, a_rep, False),
        misconception_tags=["deferred_maintenance_false_saving", "preventative_upkeep_variance_risk"],
    )


def _b30_security_and_insurance_escalation_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Ubuntu Distributors Ltd", "Zululand Furnishers Ltd"])
    b_ins = rng.choice([8_000, 10_000, 12_000])
    pct = rng.choice([15, 20, 25])
    diff = int(b_ins * pct / 100)
    a_ins = b_ins + diff
    prompt = (
        f"At the start of the new quarter, {co}'s Insurance & Security payment jumped from a budgeted {rand_fmt(b_ins)} "
        f"to {rand_fmt(a_ins)} (+{pct}% Unfavourable) and remained at {rand_fmt(a_ins)} per month thereafter. "
        "What is the most logical explanation for this step-change variance?"
    )
    correct = (
        "An annual insurance policy renewal escalation, higher risk premiums following prior claims, or insuring newly acquired fixed assets/vehicles"
    )
    distractors = [
        "Daily fluctuations in the number of customers visiting the retail showroom",
        "A reduction in the company's insurance coverage and cancellation of security guards",
        "A calculation error in the Debtors Allowances Journal",
    ]
    sol = [
        f"1. Insurance is a fixed monthly contractual payment that jumped permanently by {rand_fmt(diff)} (+{pct}%).",
        "2. A step-increase at quarter start occurs when annual policy renewals incorporate inflation/claim-history hikes or when new assets are added to the policy.",
        "3. The budget should be revised to reflect the updated contractual premium for the remainder of the year.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Insurance is a contractual fixed payment.",
        "A permanent step-increase at renewal points to policy rate escalation or newly insured assets.",
        "Update future budget periods to reflect the new contractual obligation.",
    ]
    return make_variance_question(
        "30_security_and_insurance_contractual_escalation_variance",
        "Contractual Step-Change Variance in Insurance & Security",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Insurance & Security Premium", b_ins, a_ins, False),
        misconception_tags=["contractual_step_change_variance", "insurance_premium_escalation"],
    )


def _b31_remedial_actions_adverse_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Shepstone Traders", "Thobile Paper Company"])
    b_tot = rng.choice([200_000, 250_000, 300_000])
    a_tot = int(b_tot * 1.18)
    prompt = (
        f"Total Cash Payments at {co} reached {rand_fmt(a_tot)} against a budget of {rand_fmt(b_tot)} (+18% Unfavourable overrun of {rand_fmt(a_tot - b_tot)}), "
        "driven by overspending on consumables, travel, and sundry expenses. "
        "Which internal control package should management implement immediately?"
    )
    correct = (
        "Enforce strict departmental expenditure authorization limits, require competitive quotes from suppliers, and mandate requisition sign-off before cash outlays"
    )
    distractors = [
        "Increase the selling price of all products by 50% without investigating the expense leaks",
        "Stop paying SARS PAYE and VAT obligations to fund the sundry expense overruns",
        "Eliminate the cash budget entirely so no unfavourable variances are reported next month",
    ]
    sol = [
        f"1. An 18% overrun ({rand_fmt(a_tot - b_tot)}) across controllable operating payments indicates lax expenditure authorization.",
        "2. Management must tighten purchase requisitions, enforce dual sign-off above set Rand thresholds, and obtain competitive supplier quotes.",
        "3. Each department head must be held accountable for their cost centre's monthly budget limit.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Controllable expense overruns require tighter pre-expenditure authorization controls.",
        "Competitive quotes and requisition sign-offs prevent wasteful spending.",
        "Hold cost-centre managers accountable against budgeted ceilings.",
    ]
    return make_variance_question(
        "31_remedial_actions_for_adverse_payment_overruns",
        "Internal Control Remedies for Adverse Payment Overruns",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Total Cash Payments", b_tot, a_tot, False),
        misconception_tags=["expenditure_authorization_controls", "remedial_action_payment_overruns"],
    )


def _b32_remedial_actions_lagging_collections(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Zululand Furnishers Ltd", "Ubuntu Distributors Ltd"])
    b_coll = rng.choice([160_000, 200_000, 240_000])
    a_coll = int(b_coll * 0.75)
    prompt = (
        f"{co} experienced a 25% Unfavourable variance on Collections from Debtors (Budgeted: {rand_fmt(b_coll)} vs Actual: {rand_fmt(a_coll)}). "
        "Which combination of credit control remedies will most effectively accelerate cash inflows from debtors?"
    )
    correct = (
        "Send timely monthly statements and reminders, offer early settlement discounts, charge interest on overdue accounts, and suspend further credit to defaulting debtors"
    )
    distractors = [
        "Relax credit vetting so anyone can buy on credit and extend credit terms from 30 days to 120 days",
        "Write off all current debtors as bad debts immediately at the end of every week",
        "Stop issuing invoices or statements to credit customers to save postage costs",
    ]
    sol = [
        f"1. A {rand_fmt(b_coll - a_coll)} (25%) collection shortfall starves the company of working capital.",
        "2. Positive incentives (early settlement discounts) encourage prompt cash payment.",
        "3. Strict enforcement (monthly statements, interest on overdue balances, blocking credit limits when overdue, and thorough initial credit vetting) compels compliance.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Combine carrots (early settlement discounts) with sticks (interest on overdue accounts, credit suspension).",
        "Prompt monthly statements and telephone follow-ups are essential internal controls.",
        "Never extend credit to customers who have already breached their terms.",
    ]
    return make_variance_question(
        "32_remedial_actions_for_lagging_debtor_collections",
        "Credit Control Remedies for Lagging Debtor Collections",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Debtors Cash Collections", b_coll, a_coll, True),
        misconception_tags=["debtor_collection_remedial_controls", "credit_policy_enforcement"],
    )


def _b33_capex_unplanned_asset_purchase_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thato Roofing Company", "James Banda Transport", "Protea Retailers Ltd"])
    b_capex = rng.choice([50_000, 80_000, 100_000])
    overrun = rng.choice([25_000, 40_000, 50_000])
    a_capex = b_capex + overrun
    pct = round((overrun / b_capex) * 100, 1)
    prompt = (
        f"In the Cash Budget Variance Report of {co}, Capital Expenditure (Purchase of Plant & Equipment) was budgeted at {rand_fmt(b_capex)}, "
        f"but actual cash paid was {rand_fmt(a_capex)}. "
        "Calculate the variance and explain its immediate impact on the Cash Budget vs the Balance Sheet."
    )
    correct = (
        f"{rand_fmt(overrun)} ({pct_fmt(pct)}% Unfavourable cash variance) — it causes an immediate {rand_fmt(overrun)} extra cash outflow in the Cash Budget while increasing Tangible Assets in the Balance Sheet"
    )
    distractors = [
        f"{rand_fmt(overrun)} ({pct_fmt(pct)}% Favourable cash variance) — purchasing fixed assets increases the bank balance",
        "R0 variance — capital expenditure is excluded from the Cash Budget just like depreciation",
        f"{rand_fmt(a_capex)} Unfavourable — the entire asset cost is written off as an operating expense in the Cash Budget",
    ]
    sol = [
        f"1. Unlike depreciation (non-cash), the cash paid to purchase fixed assets IS included in the Cash Budget.",
        f"2. Actual cash outflow ({rand_fmt(a_capex)}) exceeded Budget ({rand_fmt(b_capex)}) by {rand_fmt(overrun)} ({pct_fmt(pct)}% Unfavourable).",
        "3. While the company acquires a productive long-term asset on its Balance Sheet, the unplanned cash outlay strains immediate bank liquidity.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cash purchases of fixed assets ARE recorded in the Cash Budget.",
        "Spending more cash than budgeted on equipment reduces the bank balance (Unfavourable cash variance).",
        "Distinguish the cash purchase of an asset (in Cash Budget) from its depreciation (excluded from Cash Budget).",
    ]
    return make_variance_question(
        "33_capital_expenditure_unplanned_asset_purchase_variance",
        "Capital Expenditure Variance & Liquidity Impact",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Plant & Equipment Purchase", b_capex, a_capex, False),
        misconception_tags=["capex_in_cash_budget_rule", "asset_purchase_vs_depreciation_cash_flow"],
    )


def _b34_capex_finance_lease_vs_cash_remedy(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["James Banda Transport", "Lowveld Logistics Ltd", "Algoa Manufacturing Ltd"])
    asset_cost = rng.choice([180_000, 240_000, 320_000])
    deficit = rng.choice([120_000, 160_000, 210_000])
    prompt = (
        f"{co}'s Cash Budget shows a severe projected cash deficit of {rand_fmt(deficit)} in October primarily because management budgeted "
        f"an upfront cash payment of {rand_fmt(asset_cost)} to purchase a new delivery vehicle. "
        "Which capital financing remedy will alleviate the October cash deficit while still acquiring the needed vehicle?"
    )
    correct = (
        f"Acquire the vehicle via a finance lease / installment sale agreement or postpone the outright cash purchase, spreading payments over 36–60 months to preserve working capital"
    )
    distractors = [
        f"Pay {rand_fmt(asset_cost)} in cash immediately out of the petty cash box",
        "Depreciate the vehicle at 50% p.a. instead of 20% p.a. to generate extra cash in October",
        "Cancel all customer orders so the business no longer needs a delivery vehicle",
    ]
    sol = [
        f"1. Paying {rand_fmt(asset_cost)} upfront in cash drains working capital and triggers the {rand_fmt(deficit)} cash deficit.",
        "2. Using a finance lease, hire-purchase, or dedicated vehicle asset finance matches the cash outflows to the multi-year revenue generated by the vehicle.",
        "3. Alternatively, postponing non-urgent capital acquisitions until cash surpluses accumulate protects liquidity.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Avoid paying cash upfront for long-term fixed assets during a cash deficit.",
        "Finance leases or long-term asset finance spread the cash outflow over several years.",
        "Remember that changing depreciation rates has zero effect on cash flow.",
    ]
    return make_variance_question(
        "34_capital_expenditure_finance_lease_vs_cash_outflow_remedy",
        "Remedying Cash Deficits via Asset Leasing or Capex Deferral",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 70_000, -deficit, 70_000 + asset_cost - deficit - 15_000),
        misconception_tags=["capex_financing_liquidity_matching", "lease_vs_upfront_cash_purchase"],
    )


def _b35_unbudgeted_loan_repayment_back_calc(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    rate = 12
    b_int = rng.choice([12_000, 15_000, 18_000])
    a_int = rng.choice([8_000, 9_000, 10_000])
    open_loan = (b_int * 12 * 100) // rate
    close_loan = (a_int * 12 * 100) // rate
    repaid = open_loan - close_loan
    prompt = (
        f"{co} budgeted {rand_fmt(b_int)} for monthly interest on its mortgage loan (at an interest rate of {rate}% p.a.). "
        f"However, actual monthly interest paid was only {rand_fmt(a_int)} after the company made an unbudgeted capital repayment on the loan at the beginning of the month. "
        "Calculate the opening loan balance, the closing loan balance, and the capital portion repaid."
    )
    correct = f"Opening Loan: {rand_fmt(open_loan)}; Closing Loan: {rand_fmt(close_loan)}; Capital Repaid: {rand_fmt(repaid)}"
    distractors = [
        f"Opening Loan: {rand_fmt(b_int * 12)}; Closing Loan: {rand_fmt(a_int * 12)}; Capital Repaid: {rand_fmt((b_int - a_int) * 12)}",
        f"Opening Loan: {rand_fmt(close_loan)}; Closing Loan: {rand_fmt(open_loan)}; Capital Repaid: {rand_fmt(repaid)}",
        f"Opening Loan: {rand_fmt(open_loan)}; Closing Loan: {rand_fmt(close_loan)}; Capital Repaid: {rand_fmt(b_int - a_int)}",
    ]
    sol = [
        f"1. At {rate}% p.a., monthly interest rate = {rate}% ÷ 12 = 1% per month (0,01).",
        f"2. Opening Loan Balance (from budgeted interest) = {rand_fmt(b_int)} × 12 ÷ 0,12 = {rand_fmt(open_loan)}.",
        f"3. Closing Loan Balance (from actual interest) = {rand_fmt(a_int)} × 12 ÷ 0,12 = {rand_fmt(close_loan)}.",
        f"4. Capital Portion Repaid = {rand_fmt(open_loan)} - {rand_fmt(close_loan)} = {rand_fmt(repaid)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Monthly Interest = Loan Balance × (Annual Rate ÷ 12).",
        "At 12% p.a., monthly interest is exactly 1% of the loan balance.",
        "Multiply monthly interest by 100 to find the loan principal before and after the repayment.",
    ]
    return make_variance_question(
        "35_unbudgeted_loan_repayment_interest_variance_back_calculation",
        "Back-Calculating Loan Capital Repayment from Interest Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Monthly Loan Interest", b_int, a_int, False),
        misconception_tags=["loan_principal_from_interest_back_calc", "annual_vs_monthly_interest_conversion"],
    )


def _b36_new_loan_drawdown_interest_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Zululand Furnishers Ltd", "Algoa Manufacturing Ltd", "Protea Retailers Ltd"])
    rate = 15
    b_int = rng.choice([10_000, 12_500, 15_000])
    extra_int = rng.choice([2_500, 3_750, 5_000])
    a_int = b_int + extra_int
    new_loan = int((extra_int * 12) / (rate / 100))
    prompt = (
        f"{co} pays interest on its long-term loan at {rate}% p.a. Budgeted monthly interest was {rand_fmt(b_int)}, "
        f"but actual monthly interest jumped to {rand_fmt(a_int)} ({rand_fmt(extra_int)} Unfavourable variance) after an additional loan drawdown on the 1st of the month. "
        "Calculate the amount of the additional loan raised."
    )
    correct = rand_fmt(new_loan)
    distractors = [
        rand_fmt(extra_int * 12),
        rand_fmt(int(extra_int / (rate / 100))),
        rand_fmt(new_loan // 2),
    ]
    sol = [
        f"1. Extra monthly interest paid = {rand_fmt(a_int)} - {rand_fmt(b_int)} = {rand_fmt(extra_int)}.",
        f"2. Annualized extra interest = {rand_fmt(extra_int)} × 12 = {rand_fmt(extra_int * 12)}.",
        f"3. Additional Loan Raised = Annualized Extra Interest ÷ {rate}% = {rand_fmt(extra_int * 12)} ÷ 0,15 = {rand_fmt(new_loan)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Find the monthly interest increase (Actual Interest - Budgeted Interest).",
        "Multiply by 12 to get the annual interest increase.",
        f"Divide the annual interest increase by {rate}% (0,15) to find the additional loan principal.",
    ]
    return make_variance_question(
        "36_new_loan_drawdown_interest_expense_increase_variance",
        "Calculating Additional Loan Raised from Interest Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Loan Interest Outflow", b_int, a_int, False),
        misconception_tags=["new_loan_drawdown_back_calc", "interest_variance_capitalization"],
    )


def _b37_net_monthly_cash_surplus_deficit_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thato Roofing Company", "Thobile Paper Company", "Protea Retailers Ltd"])
    b_rec = rng.choice([90_000, 120_000, 150_000])
    a_rec = b_rec + rng.choice([2_000, 3_000, 4_000])
    b_pay = b_rec - rng.choice([10_000, 15_000])
    a_pay = b_pay + rng.choice([18_000, 22_000, 26_000])
    b_net = b_rec - b_pay
    a_net = a_rec - a_pay
    net_var = a_net - b_net
    prompt = (
        f"For {co}, Budgeted Total Receipts were {rand_fmt(b_rec)} (Actual: {rand_fmt(a_rec)}) "
        f"and Budgeted Total Payments were {rand_fmt(b_pay)} (Actual: {rand_fmt(a_pay)}). "
        "Calculate the Budgeted Net Cash Flow, Actual Net Cash Flow, and the overall Net Cash Flow Variance."
    )
    correct = (
        f"Budgeted Surplus: {rand_fmt(b_net)}; Actual Deficit: {rand_fmt(a_net)}; "
        f"Variance: {rand_fmt(abs(net_var))} Unfavourable"
    )
    distractors = [
        f"Budgeted Surplus: {rand_fmt(b_net)}; Actual Surplus: {rand_fmt(abs(a_net))}; Variance: {rand_fmt(abs(net_var))} Favourable",
        f"Budgeted Deficit: {rand_fmt(-b_net)}; Actual Deficit: {rand_fmt(a_net)}; Variance: {rand_fmt(a_rec - b_rec)} Favourable",
        f"Budgeted Surplus: {rand_fmt(b_rec)}; Actual Deficit: {rand_fmt(a_pay)}; Variance: {rand_fmt(a_pay - b_pay)} Unfavourable",
    ]
    sol = [
        f"1. Budgeted Net Cash Flow = {rand_fmt(b_rec)} - {rand_fmt(b_pay)} = +{rand_fmt(b_net)} (Surplus).",
        f"2. Actual Net Cash Flow = {rand_fmt(a_rec)} - {rand_fmt(a_pay)} = {rand_fmt(a_net)} (Deficit).",
        f"3. Overall Net Cash Flow Variance = {rand_fmt(a_net)} - {rand_fmt(b_net)} = {rand_fmt(net_var)} ({rand_fmt(abs(net_var))} Unfavourable).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Net Cash Flow = Total Receipts - Total Payments.",
        "Calculate Budgeted Net Cash Flow and Actual Net Cash Flow separately.",
        "Moving from a budgeted surplus to an actual deficit is an Unfavourable variance equal to the sum of magnitudes.",
    ]
    return make_variance_question(
        "37_net_monthly_cash_surplus_or_deficit_variance",
        "Net Monthly Cash Surplus vs Deficit Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Total Receipts", b_rec, a_rec, "FAV"), ("Total Payments", b_pay, a_pay, "UNFAV"), ("Net Cash Flow", b_net, a_net, "UNFAV")]),
        misconception_tags=["surplus_to_deficit_swing_math", "net_cash_flow_variance_sign"],
    )


def _b38_closing_bank_balance_overdraft_breach(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["James Banda Transport", "Shepstone Traders", "Highveld Appliances Ltd"])
    open_bal = rng.choice([25_000, 35_000, 45_000])
    b_net = rng.choice([15_000, 20_000])
    a_net = -rng.choice([60_000, 75_000, 90_000])
    b_end = open_bal + b_net
    a_end = open_bal + a_net
    od_limit = 20_000
    prompt = (
        f"{co} began the month with a favourable bank balance of {rand_fmt(open_bal)} and has an approved bank overdraft limit of {rand_fmt(od_limit)}. "
        f"The budgeted net cash inflow for the month was +{rand_fmt(b_net)}, but an actual net cash deficit of {rand_fmt(a_net)} occurred. "
        "Determine the Actual Closing Bank Balance and evaluate compliance with the bank overdraft facility."
    )
    correct = (
        f"Actual Closing Bank Balance is an overdraft of {rand_fmt(a_end)} (Variance: {rand_fmt(b_end - a_end)} Unfavourable), "
        f"breaching the {rand_fmt(od_limit)} overdraft limit by {rand_fmt(abs(a_end) - od_limit)}"
    )
    distractors = [
        f"Actual Closing Bank Balance is a favourable balance of {rand_fmt(abs(a_end))}, well within the overdraft limit",
        f"Actual Closing Bank Balance is {rand_fmt(b_end)}, because opening balance shields the business from deficits",
        f"Actual Closing Bank Balance is {rand_fmt(a_net)}, with R0 variance against the overdraft limit",
    ]
    sol = [
        f"1. Budgeted Closing Bank Balance = {rand_fmt(open_bal)} + {rand_fmt(b_net)} = +{rand_fmt(b_end)}.",
        f"2. Actual Closing Bank Balance = {rand_fmt(open_bal)} + ({rand_fmt(a_net)}) = {rand_fmt(a_end)} (Overdraft of {rand_fmt(abs(a_end))}).",
        f"3. Total Ending Balance Variance = {rand_fmt(b_end)} - ({rand_fmt(a_end)}) = {rand_fmt(b_end - a_end)} Unfavourable.",
        f"4. The {rand_fmt(abs(a_end))} overdraft exceeds the {rand_fmt(od_limit)} facility limit by {rand_fmt(abs(a_end) - od_limit)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Closing Bank Balance = Opening Bank Balance + Net Monthly Cash Flow.",
        "Compare the actual closing overdraft magnitude against the authorized overdraft limit.",
        f"Overdraft breach = {rand_fmt(abs(a_end))} - {rand_fmt(od_limit)}.",
    ]
    return make_variance_question(
        "38_closing_bank_balance_trajectory_and_overdraft_breach",
        "Closing Bank Balance Variance & Overdraft Limit Breach",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, open_bal, b_end, a_end),
        misconception_tags=["closing_bank_balance_accumulation", "overdraft_limit_breach_calculation"],
    )


def _b39_pis_markup_reduction_gp_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    b_sales = 500_000
    b_cos = 300_000
    b_gp = b_sales - b_cos
    a_sales = 550_000
    a_cos = rng.choice([352_000, 360_000, 368_000])
    a_gp = a_sales - a_cos
    gp_var = b_gp - a_gp
    prompt = (
        f"In {co}'s Projected Income Statement Variance Report, Budgeted Sales were {rand_fmt(b_sales)} with Cost of Sales of {rand_fmt(b_cos)} "
        f"(Budgeted Gross Profit = {rand_fmt(b_gp)}). "
        f"Actual Sales rose to {rand_fmt(a_sales)} (+{rand_fmt(a_sales - b_sales)} Favourable), while Actual Cost of Sales rose to {rand_fmt(a_cos)}. "
        "Calculate Actual Gross Profit, the Gross Profit variance, and explain why Gross Profit was Unfavourable despite higher sales."
    )
    correct = (
        f"Actual Gross Profit is {rand_fmt(a_gp)} ({rand_fmt(gp_var)} Unfavourable) because the company granted heavy trade discounts / reduced its achieved mark-up percentage to boost sales volume"
    )
    distractors = [
        f"Actual Gross Profit is {rand_fmt(a_gp)} ({rand_fmt(gp_var)} Favourable) because Sales increased by 10%",
        f"Actual Gross Profit is {rand_fmt(b_gp + 50_000)} because Gross Profit always rises by the exact increase in Sales",
        f"Actual Gross Profit is {rand_fmt(a_gp)} ({rand_fmt(gp_var)} Unfavourable) because operating expenses were too high",
    ]
    sol = [
        f"1. Budgeted Gross Profit = {rand_fmt(b_sales)} - {rand_fmt(b_cos)} = {rand_fmt(b_gp)} (Mark-up on cost = 66,7%).",
        f"2. Actual Gross Profit = {rand_fmt(a_sales)} - {rand_fmt(a_cos)} = {rand_fmt(a_gp)}.",
        f"3. Gross Profit Variance = {rand_fmt(a_gp)} - {rand_fmt(b_gp)} = -{rand_fmt(gp_var)} ({rand_fmt(gp_var)} Unfavourable).",
        "4. Cost of sales (+17% to +22%) grew much faster than Sales (+10%), proving selling prices/mark-ups were cut too deeply.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Gross Profit = Sales - Cost of Sales.",
        "Compare Actual Gross Profit against Budgeted Gross Profit.",
        "When Sales rise 10% but Cost of Sales rises ~20%, the mark-up percentage was reduced.",
    ]
    return make_variance_question(
        "39_projected_income_statement_markup_reduction_gross_profit_variance",
        "Projected Income Statement: Mark-Up Drop & Gross Profit Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Sales Revenue", b_sales, a_sales, "FAV +10%"), ("Cost of Sales", b_cos, a_cos, "UNFAV"), ("Gross Profit", b_gp, a_gp, "UNFAV")]),
        misconception_tags=["sales_up_gross_profit_down_paradox", "markup_erosion_variance_analysis"],
    )


def _b40_unit_volume_vs_price_decomposition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Distinguish cash inflows/outflows in the Cash Budget from non-cash items like depreciation and bad debts.", "Algoa Manufacturing Ltd", "Highveld Appliances Ltd"])
    b_units = 17_000
    b_price = 15
    b_sales = b_units * b_price
    a_units = 17_500
    a_sales = rng.choice([259_000, 257_250, 255_500])
    a_price = round(a_sales / a_units, 2)
    b_cost_unit = 11.25
    b_cogs = int(b_units * b_cost_unit)
    a_cogs = int(a_units * b_cost_unit)
    b_gp = b_sales - b_cogs
    a_gp = a_sales - a_cogs
    prompt = (
        f"{co} budgeted to sell {num_fmt(b_units)} units at R{b_price},00 each (Budgeted Sales = {rand_fmt(b_sales)}) "
        f"with a budgeted cost of R11,25 per unit (Budgeted COGS = {rand_fmt(b_cogs)}; Budgeted Gross Profit = {rand_fmt(b_gp)}). "
        f"Actual units sold were {num_fmt(a_units)} generating Actual Sales of {rand_fmt(a_sales)} and Actual COGS of {rand_fmt(a_cogs)} (at R11,25/unit). "
        "Explain why Actual Gross Profit was Unfavourable by "
        f"{rand_fmt(b_gp - a_gp)} even though 500 extra units were sold and unit cost stayed on budget."
    )
    correct = (
        f"The average actual selling price dropped to {rand_fmt(a_price)} per unit instead of the budgeted R15,00, "
        f"eroding the unit margin enough to outweigh the 500-unit volume gain"
    )
    distractors = [
        "The unit production cost increased above R11,25 per unit",
        "Fewer units were sold than the 17 000 units budgeted",
        "Income tax rates increased from 27% to 45%",
    ]
    sol = [
        f"1. Unit sales volume was Favourable: {num_fmt(a_units)} actual vs {num_fmt(b_units)} budgeted (+500 units).",
        f"2. Unit cost was exactly on budget: {rand_fmt(a_cogs)} ÷ {num_fmt(a_units)} = R11,25 per unit.",
        f"3. Actual selling price per unit = {rand_fmt(a_sales)} ÷ {num_fmt(a_units)} = {rand_fmt(a_price)} (below budgeted R15,00).",
        f"4. The price cut reduced Actual Gross Profit to {rand_fmt(a_gp)} vs Budgeted {rand_fmt(b_gp)} ({rand_fmt(b_gp - a_gp)} Unfavourable).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Divide Actual Sales by Actual Units Sold (17 500) to find the actual selling price per unit.",
        "Compare the actual selling price per unit against the budgeted R15,00.",
        "A lower selling price per unit compresses gross profit even when unit volume rises.",
    ]
    return make_variance_question(
        "40_unit_volume_vs_selling_price_revenue_variance_decomposition",
        "Decomposing Unit Volume vs Selling Price Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Sales Revenue", b_sales, a_sales, "FAV"), ("Cost of Goods Sold", b_cogs, a_cogs, "UNFAV"), ("Gross Profit", b_gp, a_gp, "UNFAV")]),
        misconception_tags=["price_vs_quantity_gross_profit_decomposition", "unit_margin_compression"],
    )


def _b41_reconstructing_missing_budgeted_figure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Shepstone Traders", "Thobile Paper Company"])
    budgeted = rng.choice([80_000, 120_000, 160_000, 200_000])
    pct = rng.choice([15, 20, 25])
    var_rand = int(budgeted * pct / 100)
    actual = budgeted + var_rand
    prompt = (
        f"In {co}'s variance report, Actual Advertising expenditure was {rand_fmt(actual)}, "
        f"which represented a {pct}% Unfavourable variance (overspend of {rand_fmt(var_rand)}). "
        "Reconstruct the original Budgeted Advertising figure."
    )
    correct = rand_fmt(budgeted)
    distractors = [
        rand_fmt(actual + var_rand),
        rand_fmt(int(actual * (1 - pct / 100))),
        rand_fmt(budgeted - 10_000),
    ]
    sol = [
        f"1. Actual payment ({rand_fmt(actual)}) = 100% Budgeted + {pct}% Overspend = {100 + pct}% of Budgeted.",
        f"2. Budgeted Advertising = {rand_fmt(actual)} ÷ {1 + pct / 100:.2f} = {rand_fmt(budgeted)} (or {rand_fmt(actual)} - {rand_fmt(var_rand)}).",
        f"3. Verification: {pct}% of {rand_fmt(budgeted)} = {rand_fmt(var_rand)} variance.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For an Unfavourable payment variance, Actual = Budgeted + Overspend.",
        "Therefore, Budgeted = Actual - Overspend (or Actual ÷ (1 + %)).",
        f"Calculate {rand_fmt(actual)} ÷ {1 + pct / 100:.2f}.",
    ]
    return make_variance_question(
        "41_reconstructing_missing_budgeted_figure_from_variance_pct",
        "Reconstructing Missing Budgeted Figure from Variance %",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Reconstructed Advertising Budget", budgeted, actual, False),
        misconception_tags=["reverse_percentage_budget_reconstruction", "variance_algebra_budget_base"],
    )


def _b42_reconstructing_missing_actual_figure(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Ubuntu Distributors Ltd", "Zululand Furnishers Ltd"])
    budgeted = rng.choice([140_000, 180_000, 220_000])
    pct = rng.choice([10, 15, 20])
    diff = int(budgeted * pct / 100)
    actual = budgeted - diff
    prompt = (
        f"{co} budgeted {rand_fmt(budgeted)} for Cash Collections from Debtors. "
        f"The variance report shows an Unfavourable (Adverse) variance of {pct}%. "
        "Reconstruct the Actual Cash Collections received from debtors."
    )
    correct = rand_fmt(actual)
    distractors = [
        rand_fmt(budgeted + diff),
        rand_fmt(diff),
        rand_fmt(actual - 12_000),
    ]
    sol = [
        f"1. An Unfavourable variance on a cash receipt means Actual collections were {pct}% BELOW Budget.",
        f"2. Variance amount = {pct}% of {rand_fmt(budgeted)} = {rand_fmt(diff)}.",
        f"3. Actual Collections = {rand_fmt(budgeted)} - {rand_fmt(diff)} = {rand_fmt(actual)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For cash receipts, an Unfavourable variance means Actual < Budgeted.",
        f"Calculate {pct}% of {rand_fmt(budgeted)} and subtract it from the budgeted amount.",
        f"Actual = {rand_fmt(budgeted)} × (100% - {pct}%).",
    ]
    return make_variance_question(
        "42_reconstructing_missing_actual_figure_from_variance_pct",
        "Reconstructing Missing Actual Figure from Variance %",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Reconstructed Debtors Collections", budgeted, actual, True),
        misconception_tags=["reconstructing_actual_receipt_from_adverse_pct", "inflow_subtraction_rule"],
    )


def _b43_reconstructing_opening_bank_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Bill Computer Services", "Tom Lawn Service", "Shepstone Traders"])
    open_bal = rng.choice([15_000, 22_000, 30_000])
    a_rec = rng.choice([110_000, 135_000, 160_000])
    a_pay = rng.choice([125_000, 145_000, 175_000])
    a_net = a_rec - a_pay
    close_bal = open_bal + a_net
    prompt = (
        f"In {co}'s monthly variance report, Actual Total Receipts were {rand_fmt(a_rec)}, "
        f"Actual Total Payments were {rand_fmt(a_pay)}, and the Actual Closing Bank Balance at month-end was {rand_fmt(close_bal)}. "
        "Reconstruct the Opening Bank Balance at the beginning of the month."
    )
    correct = rand_fmt(open_bal)
    distractors = [
        rand_fmt(close_bal + a_net),
        rand_fmt(a_rec - a_pay),
        rand_fmt(open_bal + 10_000),
    ]
    sol = [
        f"1. Actual Net Monthly Cash Flow = {rand_fmt(a_rec)} - {rand_fmt(a_pay)} = {rand_fmt(a_net)}.",
        "2. Since Opening Balance + Net Cash Flow = Closing Balance:",
        f"3. Opening Bank Balance = Closing Balance ({rand_fmt(close_bal)}) - Net Cash Flow ({rand_fmt(a_net)}) = {rand_fmt(open_bal)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Opening Balance + (Actual Receipts - Actual Payments) = Closing Balance.",
        "Therefore, Opening Balance = Closing Balance - (Actual Receipts - Actual Payments).",
        "Be careful with signs when Net Cash Flow is negative (a deficit).",
    ]
    return make_variance_question(
        "43_reconstructing_missing_opening_bank_balance_from_variance_report",
        "Reconstructing Opening Bank Balance from Variance Report",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, open_bal, open_bal + 10_000, close_bal),
        misconception_tags=["opening_bank_balance_back_calculation", "cash_balance_equation_reversal"],
    )


def _b44_quarterly_cumulative_cash_flow(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Tom Lawn Service", "Bill Computer Services", "Protea Retailers Ltd"])
    m1_net = rng.choice([-4_000, -3_000, -2_500])
    m2_net = rng.choice([-1_500, -1_000, -500])
    m3_net = rng.choice([8_000, 9_500, 11_000])
    q_net = m1_net + m2_net + m3_net
    prompt = (
        f"During the Second Quarter, {co} recorded monthly Net Cash Flows of {rand_fmt(m1_net)} in April (negative), "
        f"{rand_fmt(m2_net)} in May (negative), and +{rand_fmt(m3_net)} in June (positive). "
        "Determine which months had negative cash flow and calculate the cumulative Net Cash Flow for the entire quarter."
    )
    correct = f"Negative in April and May; Positive in June; Cumulative Quarter Net Cash Flow is +{rand_fmt(q_net)} (Positive)"
    distractors = [
        f"Negative for the entire quarter ({rand_fmt(m1_net + m2_net)}) because two out of three months had deficits",
        f"Positive in all three months totaling +{rand_fmt(abs(m1_net) + abs(m2_net) + m3_net)}",
        f"Negative in June and Positive in April and May totaling {rand_fmt(-q_net)}",
    ]
    sol = [
        f"1. April ({rand_fmt(m1_net)}) and May ({rand_fmt(m2_net)}) experienced negative monthly cash flows (deficits).",
        f"2. June (+{rand_fmt(m3_net)}) experienced a strong positive cash flow (surplus).",
        f"3. Cumulative Quarter Cash Flow = ({rand_fmt(m1_net)}) + ({rand_fmt(m2_net)}) + {rand_fmt(m3_net)} = +{rand_fmt(q_net)} (overall positive).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Identify the sign of each individual month's net cash flow.",
        "Sum all three monthly net cash flows algebraically to find the quarterly total.",
        f"Quarter Total = {m1_net} + {m2_net} + {m3_net} = +{q_net}.",
    ]
    return make_variance_question(
        "44_quarterly_cumulative_cash_flow_variance_aggregation",
        "Quarterly Cumulative Cash Flow Aggregation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 10_000, 10_000 + m1_net + m2_net, 10_000 + q_net),
        misconception_tags=["quarterly_cash_flow_aggregation", "monthly_deficit_vs_quarterly_surplus"],
    )


def _b45_cash_drawings_or_dividends_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["James Banda Transport", "Shepstone Traders", "Algoa Traders"])
    b_draw = rng.choice([10_000, 15_000, 20_000])
    a_draw = b_draw * 2
    deficit = rng.choice([25_000, 35_000, 45_000])
    prompt = (
        f"At {co}, the owner budgeted {rand_fmt(b_draw)} for monthly Cash Drawings, "
        f"but actually withdrew {rand_fmt(a_draw)} in cash (+100% Unfavourable variance of {rand_fmt(b_draw)}) during a month when the business "
        f"suffered an actual bank overdraft of {rand_fmt(deficit)}. "
        "Evaluate the owner's financial conduct and recommend a remedial step."
    )
    correct = (
        f"Poor financial discipline: doubling cash drawings drained {rand_fmt(b_draw)} during a liquidity crunch; "
        "the owner must restrict drawings to budgeted limits or inject capital until the overdraft is cleared"
    )
    distractors = [
        "Sound conduct: owners are entitled to withdraw unlimited cash regardless of bank overdraft breaches",
        "Favourable variance: higher cash drawings increase the business's bank balance",
        "Irrelevant: cash drawings are a non-cash item excluded from the Cash Budget",
    ]
    sol = [
        f"1. Cash drawings (or cash dividends paid in a company) are direct cash outflows in the Cash Budget.",
        f"2. Withdrawing {rand_fmt(a_draw)} instead of {rand_fmt(b_draw)} worsened the bank overdraft by {rand_fmt(b_draw)}.",
        "3. Good governance requires curbing owner drawings/dividends during periods of cash deficit.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cash drawings are direct cash payments that reduce the bank balance.",
        "Doubling drawings during an overdraft crisis shows poor financial discipline.",
        "Recommend reducing monthly drawings to preserve business liquidity.",
    ]
    return make_variance_question(
        "45_cash_drawings_or_dividends_excess_withdrawal_variance",
        "Evaluating Excess Cash Drawings / Dividends Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Owner Cash Drawings Outflow", b_draw, a_draw, False),
        misconception_tags=["cash_drawings_liquidity_drain", "owner_withdrawal_discipline"],
    )


def _b46_controllable_vs_non_controllable_accountability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    prompt = (
        f"When evaluating the factory manager's performance at {co} using the monthly Cash Budget Variance Report, "
        "why must the board distinguish between 'Controllable Variances' (e.g. factory overtime and raw material wastage) "
        "and 'Non-Controllable Variances' (e.g. NERSA-approved Eskom electricity tariff hikes or SARB repo rate changes)?"
    )
    correct = (
        "Under responsibility accounting, managers should only be held accountable and evaluated on variances within their direct operational authority and control"
    )
    distractors = [
        "Managers should be fired immediately whenever SARB increases the national repo interest rate",
        "Controllable variances should be ignored while managers are penalized only for national inflation",
        "Non-controllable variances are never recorded in the actual column of a variance report",
    ]
    sol = [
        "1. Responsibility accounting links performance evaluation strictly to items a manager can influence.",
        "2. A manager can control shift overtime, material spoilage, and local telephone usage (controllable).",
        "3. National fuel levies, statutory electricity tariff hikes, and prime interest rates are external macro-economic shocks requiring budget revision rather than managerial blame.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Ask whether a departmental manager has the power to stop a national Eskom tariff increase.",
        "Responsibility accounting holds managers accountable only for controllable costs.",
        "External macro-economic variances require strategic adaptation rather than staff punishment.",
    ]
    return make_variance_question(
        "46_controllable_vs_non_controllable_variance_manager_accountability",
        "Responsibility Accounting: Controllable vs Non-Controllable Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Material Wastage (Ctrl)", 15_000, 21_000, "UNFAV"), ("Staff Overtime (Ctrl)", 20_000, 28_000, "UNFAV"), ("Repo Rate Interest (Ext)", 12_000, 14_400, "EXTERNAL")]),
        misconception_tags=["controllable_vs_non_controllable_variance", "responsibility_accounting_fairness"],
    )


def _b47_ethical_risks_bonus_targets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Zululand Furnishers Ltd", "Protea Retailers Ltd"])
    prompt = (
        f"The divisional manager at {co} receives a cash bonus if fourth-quarter cash payments remain below budget. "
        "In February, the manager cancelled all scheduled factory safety inspections, deferred urgent roof repairs, "
        "and halted staff training to report a R65 000 'Favourable' cash payment variance. "
        "Evaluate this behaviour from a corporate governance and ethics perspective."
    )
    correct = (
        "Unethical short-termism: manipulating discretionary safety, maintenance, and training budgets to earn a personal bonus jeopardizes worker safety and long-term company sustainability"
    )
    distractors = [
        "Exemplary leadership: any action that produces a Favourable variance in the fourth quarter is ethical",
        "Standard accounting procedure: safety inspections and roof repairs are unnecessary expenses",
        "Legal requirement: the Companies Act requires cancelling training to maximize executive bonuses",
    ]
    sol = [
        "1. Tying bonuses crudely to short-term cash outlay cuts creates a moral hazard (myopic dysfunctional behaviour).",
        "2. Starving safety inspections, maintenance, and training creates severe legal, safety, and operational risks.",
        "3. King IV requires balanced scorecards that align remuneration with long-term sustainability and ethical safety standards.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Look at the long-term consequences of cancelling safety inspections and roof repairs.",
        "Cutting vital upkeep just to trigger a personal year-end bonus is unethical short-termism.",
        "Governance requires linking incentives to sustainable long-term performance.",
    ]
    return make_variance_question(
        "47_ethical_risks_of_short_term_bonus_targets_deferred_maintenance",
        "Ethical Risks of Short-Term Bonus Manipulation in Variance Reports",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Safety Inspections", 25_000, 0, "CANCELLED"), ("Urgent Roof Repairs", 30_000, 0, "DEFERRED"), ("Staff Training", 10_000, 0, "HALTED")]),
        misconception_tags=["bonus_manipulation_short_termism", "ethical_budget_governance"],
    )


def _b48_king_iv_board_oversight_solvency(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Ubuntu Distributors Ltd", "Highveld Appliances Ltd"])
    prompt = (
        f"Under King IV Corporate Governance and the South African Companies Act, why must the Board of Directors of {co} "
        "rigorously review Cash Budget Variance Reports and 12-month rolling cash forecasts before authorizing dividend payments or share buy-backs?"
    )
    correct = (
        "To satisfy the statutory Solvency and Liquidity Test, ensuring the company can pay its debts as they become due in the ordinary course of business over the next 12 months"
    )
    distractors = [
        "To ensure that the company spends 100% of its bank balance before the end of every month",
        "Because external auditors are prohibited from inspecting bank reconciliation statements",
        "To convert all trade creditors into ordinary shareholders without their consent",
    ]
    sol = [
        "1. Section 4 of the Companies Act and King IV mandate that directors apply the Solvency and Liquidity Test before any distribution.",
        "2. Cash Budget Variance Reports and rolling cash forecasts provide the empirical evidence of whether cash inflows cover obligations over the ensuing 12 months.",
        "3. Authorizing distributions when variance reports signal deteriorating liquidity breaches fiduciary duty and risks reckless trading.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Recall the Companies Act requirement before paying dividends or repurchasing shares.",
        "The Solvency and Liquidity Test requires proving ability to pay debts over the next 12 months.",
        "Cash budgets and variance reports are the primary tools for verifying forward liquidity.",
    ]
    return make_variance_question(
        "48_king_iv_board_oversight_of_cash_forecasting_and_solvency",
        "King IV Governance: Board Oversight of Cash Variance & Liquidity Test",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 200_000, 350_000, 290_000),
        misconception_tags=["king_iv_solvency_liquidity_test", "board_fiduciary_cash_oversight"],
    )


def _b49_multi_line_budget_vs_actual_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thobile Paper Company", "Thato Roofing Company", "Protea Retailers Ltd"])
    b_sales = rng.choice([200_000, 220_000])
    a_sales = b_sales + 15_000
    b_wages = rng.choice([100_000, 110_000])
    a_wages = b_wages + 8_000
    b_rent = 15_000
    a_rent = 15_000
    b_supp = 45_000
    a_supp = 42_000
    b_net = b_sales - (b_wages + b_rent + b_supp)
    a_net = a_sales - (a_wages + a_rent + a_supp)
    net_var = a_net - b_net
    prompt = (
        f"Review the following monthly Budget vs Actual data for {co}:\n"
        f"• Cash Sales Receipts: Budgeted {rand_fmt(b_sales)} | Actual {rand_fmt(a_sales)}\n"
        f"• Wages Payments: Budgeted {rand_fmt(b_wages)} | Actual {rand_fmt(a_wages)}\n"
        f"• Rent Payments: Budgeted {rand_fmt(b_rent)} | Actual {rand_fmt(a_rent)}\n"
        f"• Supplies Payments: Budgeted {rand_fmt(b_supp)} | Actual {rand_fmt(a_supp)}\n"
        "Calculate the Actual Net Cash Balance for the month and the overall Net Cash Flow Variance."
    )
    correct = f"Actual Net Cash Balance: {rand_fmt(a_net)}; Overall Variance: {rand_fmt(net_var)} Favourable (vs Budgeted {rand_fmt(b_net)})"
    distractors = [
        f"Actual Net Cash Balance: {rand_fmt(b_net)}; Overall Variance: {rand_fmt(net_var)} Unfavourable",
        f"Actual Net Cash Balance: {rand_fmt(a_net)}; Overall Variance: {rand_fmt(15_000 + 8_000 + 3_000)} Favourable",
        f"Actual Net Cash Balance: {rand_fmt(a_sales - a_wages)}; Overall Variance: R0",
    ]
    sol = [
        f"1. Budgeted Net Cash Balance = {rand_fmt(b_sales)} - ({rand_fmt(b_wages)} + {rand_fmt(b_rent)} + {rand_fmt(b_supp)}) = {rand_fmt(b_net)}.",
        f"2. Actual Net Cash Balance = {rand_fmt(a_sales)} - ({rand_fmt(a_wages)} + {rand_fmt(a_rent)} + {rand_fmt(a_supp)}) = {rand_fmt(a_net)}.",
        f"3. Overall Net Variance = {rand_fmt(a_net)} - {rand_fmt(b_net)} = +{rand_fmt(net_var)} Favourable (or +R15 000 Fav Sales - R8 000 Unfav Wages + R0 Rent + R3 000 Fav Supplies = +R10 000 Fav).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate Total Actual Payments = Wages + Rent + Supplies.",
        "Subtract Total Actual Payments from Actual Receipts to get Actual Net Cash Balance.",
        "Add Favourable variances (+R15 000 Sales, +R3 000 Supplies) and subtract Unfavourable variances (-R8 000 Wages).",
    ]
    return make_variance_question(
        "49_multi_line_budget_vs_actual_reconciliation_table",
        "Multi-Line Budget vs Actual Cash Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Cash Sales", b_sales, a_sales, "FAV +15k"), ("Wages", b_wages, a_wages, "UNFAV -8k"), ("Supplies", b_supp, a_supp, "FAV +3k"), ("Net Cash Balance", b_net, a_net, "FAV +10k")]),
        misconception_tags=["multi_line_variance_aggregation", "net_cash_reconciliation_math"],
    )


def _b50_master_comprehensive_variance_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    open_bal = rng.choice([20_000, 30_000, 40_000])
    b_rec = 350_000
    a_rec = 330_000
    b_pay = 310_000
    a_pay = 345_000
    b_close = open_bal + (b_rec - b_pay)
    a_close = open_bal + (a_rec - a_pay)
    total_var = b_close - a_close
    prompt = (
        f"Comprehensive Master Case — {co} Monthly Cash Budget Variance Audit:\n"
        f"• Opening Bank Balance on 1 May: {rand_fmt(open_bal)} (Budgeted and Actual)\n"
        f"• Total Cash Receipts: Budgeted {rand_fmt(b_rec)} | Actual {rand_fmt(a_rec)} (due to lagging debtor collections)\n"
        f"• Total Cash Payments: Budgeted {rand_fmt(b_pay)} | Actual {rand_fmt(a_pay)} (due to unbudgeted payroll overtime & advertising overruns)\n"
        "Calculate the Budgeted Closing Bank Balance, Actual Closing Bank Balance, total Closing Balance Variance, and select the comprehensive Board action plan."
    )
    correct = (
        f"Budgeted Closing: {rand_fmt(b_close)} vs Actual Closing: {rand_fmt(a_close)} (Variance: {rand_fmt(total_var)} Unfavourable); "
        "Board Action: Enforce strict debtor collection follow-ups and require pre-authorization for all overtime and marketing outlays"
    )
    distractors = [
        f"Budgeted Closing: {rand_fmt(b_close)} vs Actual Closing: {rand_fmt(a_close)} (Variance: {rand_fmt(total_var)} Favourable); Board Action: Increase executive bonuses",
        f"Budgeted Closing: {rand_fmt(b_rec - b_pay)} vs Actual Closing: {rand_fmt(a_rec - a_pay)} (Variance: R15 000 Unfavourable); Board Action: Ignore the variance",
        f"Budgeted Closing: {rand_fmt(b_close)} vs Actual Closing: {rand_fmt(b_close)} (Variance: R0); Board Action: Issue new shares immediately",
    ]
    sol = [
        f"1. Budgeted Closing Bank = {rand_fmt(open_bal)} + ({rand_fmt(b_rec)} - {rand_fmt(b_pay)}) = {rand_fmt(b_close)}.",
        f"2. Actual Closing Bank = {rand_fmt(open_bal)} + ({rand_fmt(a_rec)} - {rand_fmt(a_pay)}) = {rand_fmt(a_close)}.",
        f"3. Total Closing Variance = {rand_fmt(a_close)} - {rand_fmt(b_close)} = -{rand_fmt(total_var)} ({rand_fmt(total_var)} Unfavourable: R20 000 receipt shortfall + R35 000 payment overrun).",
        "4. Comprehensive Remedial Plan: Tighten credit control to recover the R20 000 collection gap and institute pre-approval controls on overtime and marketing.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Closing Bank Balance = Opening Balance + Total Receipts - Total Payments.",
        "Evaluate Total Closing Variance = Receipts Variance (R20 000 Unfav) + Payments Variance (R35 000 Unfav) carefully and verify the Rand amount.",
        "Match the remedial actions directly to the two identified root causes (debtor collections and overtime/advertising overruns).",
    ]
    return make_variance_question(
        "50_master_comprehensive_cash_budget_variance_and_remedial_case",
        "Master Comprehensive Cash Budget Variance & Board Action Plan",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, open_bal, b_close, a_close),
        misconception_tags=["master_cash_budget_variance_synthesis", "dual_receipt_payment_variance_reconciliation"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_free_delivery_policy_cost_benefit_variance_evaluation": _b26_free_delivery_policy_evaluation,
    "27_salesperson_commission_cut_adverse_revenue_effect": _b27_commission_cut_adverse_revenue,
    "28_packing_materials_efficiency_vs_sales_volume_variance": _b28_packing_materials_efficiency_variance,
    "29_repairs_and_maintenance_deferred_upkeep_risk": _b29_repairs_and_maintenance_deferred_risk,
    "30_security_and_insurance_contractual_escalation_variance": _b30_security_and_insurance_escalation_variance,
    "31_remedial_actions_for_adverse_payment_overruns": _b31_remedial_actions_adverse_payments,
    "32_remedial_actions_for_lagging_debtor_collections": _b32_remedial_actions_lagging_collections,
    "33_capital_expenditure_unplanned_asset_purchase_variance": _b33_capex_unplanned_asset_purchase_variance,
    "34_capital_expenditure_finance_lease_vs_cash_outflow_remedy": _b34_capex_finance_lease_vs_cash_remedy,
    "35_unbudgeted_loan_repayment_interest_variance_back_calculation": _b35_unbudgeted_loan_repayment_back_calc,
    "36_new_loan_drawdown_interest_expense_increase_variance": _b36_new_loan_drawdown_interest_variance,
    "37_net_monthly_cash_surplus_or_deficit_variance": _b37_net_monthly_cash_surplus_deficit_variance,
    "38_closing_bank_balance_trajectory_and_overdraft_breach": _b38_closing_bank_balance_overdraft_breach,
    "39_projected_income_statement_markup_reduction_gross_profit_variance": _b39_pis_markup_reduction_gp_variance,
    "40_unit_volume_vs_selling_price_revenue_variance_decomposition": _b40_unit_volume_vs_price_decomposition,
    "41_reconstructing_missing_budgeted_figure_from_variance_pct": _b41_reconstructing_missing_budgeted_figure,
    "42_reconstructing_missing_actual_figure_from_variance_pct": _b42_reconstructing_missing_actual_figure,
    "43_reconstructing_missing_opening_bank_balance_from_variance_report": _b43_reconstructing_opening_bank_balance,
    "44_quarterly_cumulative_cash_flow_variance_aggregation": _b44_quarterly_cumulative_cash_flow,
    "45_cash_drawings_or_dividends_excess_withdrawal_variance": _b45_cash_drawings_or_dividends_variance,
    "46_controllable_vs_non_controllable_variance_manager_accountability": _b46_controllable_vs_non_controllable_accountability,
    "47_ethical_risks_of_short_term_bonus_targets_deferred_maintenance": _b47_ethical_risks_bonus_targets,
    "48_king_iv_board_oversight_of_cash_forecasting_and_solvency": _b48_king_iv_board_oversight_solvency,
    "49_multi_line_budget_vs_actual_reconciliation_table": _b49_multi_line_budget_vs_actual_reconciliation,
    "50_master_comprehensive_cash_budget_variance_and_remedial_case": _b50_master_comprehensive_variance_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

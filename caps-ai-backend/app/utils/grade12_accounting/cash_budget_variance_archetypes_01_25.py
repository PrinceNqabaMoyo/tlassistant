"""Grade 12 Accounting Term 3 Topic 12: Cash Budget Variance Analysis.
Archetypes 01 through 25 (Pillars 1 & 2: Variance Mechanics, 4 Cash Positions, and Line-Item Operational Investigation).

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


def _b01_objectives_of_variance_analysis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    b_val = rng.choice([180_000, 210_000, 250_000])
    a_val = b_val - rng.choice([18_000, 21_000, 25_000])
    prompt = (
        f"In corporate financial governance at {co}, why is monthly Cash Budget Variance Analysis "
        "(comparing budgeted cash flows against actual cash performance) an indispensable managerial control tool?"
    )
    correct = (
        "To detect operational inefficiencies, unbudgeted cash outflows, or collection shortfalls immediately "
        "so management can implement corrective measures before liquidity crises occur"
    )
    distractors = [
        "To replace the statutory Statement of Comprehensive Income required for annual SARS income tax assessments",
        "To guarantee that all budgeted figures remain permanently unchanged regardless of economic conditions",
        "To calculate the historical accumulated depreciation on tangible non-current assets",
    ]
    sol = [
        "1. Preparing a cash budget is only the planning phase; variance analysis is the control and monitoring phase.",
        "2. Monthly Budget vs Actual reports pinpoint exact inflows and outflows diverging from expectations.",
        "3. Prompt investigation allows management to curb overspending or accelerate collections before cash deficits escalate.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A budget without regular comparison against actual figures provides no operational control.",
        "Variance analysis identifies unexpected cash outflows and collection shortfalls early.",
        "It enables proactive corrective action to protect solvency and liquidity.",
    ]
    return make_variance_question(
        "01_objectives_of_cash_budget_variance_analysis",
        "Objectives of Cash Budget Variance Analysis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(f"{co} Cash Receipts", b_val, a_val, True),
        misconception_tags=["variance_control_purpose", "planning_vs_monitoring_distinction"],
    )


def _b02_short_term_cash_surplus_actions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Zululand Furnishers Ltd", "Karoo Agri-Supplies Ltd", "Lowveld Logistics Ltd"])
    surplus = rng.choice([95_000, 125_000, 160_000, 210_000])
    prompt = (
        f"The Cash Budget Variance Report for {co} reveals a temporary short-term cash surplus of {rand_fmt(surplus)} "
        "for the upcoming two months. What is the most appropriate managerial action to take in response to a short-term cash surplus?"
    )
    correct = (
        "Pay trade creditors early to secure prompt settlement discounts, invest in short-term money market call deposits, "
        "or temporarily expand inventory and credit sales"
    )
    distractors = [
        "Commit the entire temporary surplus to purchasing permanent land and factory buildings",
        "Arrange an expensive high-interest bank overdraft facility to absorb the excess funds",
        "Consider shutting down core trading divisions and liquidating company operations",
    ]
    sol = [
        f"1. A short-term cash surplus ({rand_fmt(surplus)}) represents temporary excess liquidity that will likely be needed in later months.",
        "2. Tying up temporary funds in illiquid long-term fixed assets would create a future cash shortage.",
        "3. Management should settle suppliers early to earn settlement discounts or place funds in liquid short-term call investments.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Match the time horizon of the action to the temporary (short-term) nature of the surplus.",
        "Early supplier payment earns high annualized returns via settlement discounts.",
        "Short-term investments keep cash accessible when working capital needs rise.",
    ]
    return make_variance_question(
        "02_short_term_cash_surplus_strategic_actions",
        "Managerial Action for Short-Term Cash Surplus",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 50_000, 80_000, 80_000 + surplus),
        misconception_tags=["short_term_surplus_management", "liquidity_horizon_matching"],
    )


def _b03_short_term_cash_deficit_actions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Algoa Manufacturing Ltd", "Tugela Wholesalers Ltd", "Drakensberg Traders Ltd"])
    deficit = rng.choice([65_000, 88_000, 115_000, 145_000])
    prompt = (
        f"{co} projects a temporary short-term cash deficit of {rand_fmt(deficit)} during November due to seasonal inventory build-up. "
        "Which remedial strategy is most appropriate for managing a short-term cash deficit?"
    )
    correct = (
        "Negotiate longer credit payment terms with trade creditors, accelerate collections from debtors, "
        "and arrange a temporary bank overdraft facility"
    )
    distractors = [
        "Issue new ordinary shares on the Johannesburg Stock Exchange to permanently dilute existing shareholders",
        "Pay all trade creditors 30 days ahead of schedule in cash",
        "Immediately sell the company's primary delivery fleet and factory premises",
    ]
    sol = [
        f"1. A short-term cash deficit ({rand_fmt(deficit)}) is a temporary working capital timing gap.",
        "2. Issuing permanent share capital or selling core operational assets is inappropriate for a 30-day seasonal dip.",
        "3. Extending supplier credit terms, tightening debtor collections, and utilizing a bank overdraft bridge the gap efficiently.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Short-term deficits require working capital adjustments or short-term bridging finance.",
        "Slow down cash outflows (extend creditor terms) and speed up inflows (collect from debtors).",
        "A bank overdraft is specifically designed for short-term cash deficits.",
    ]
    return make_variance_question(
        "03_short_term_cash_deficit_strategic_actions",
        "Managerial Action for Short-Term Cash Deficit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 40_000, 15_000, -deficit),
        misconception_tags=["short_term_deficit_remedies", "working_capital_bridging"],
    )


def _b04_long_term_cash_surplus_actions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Magaliesberg Enterprises Ltd", "Kalahari Retail Group Ltd", "Limpopo Distributors Ltd"])
    surplus = rng.choice([1_200_000, 1_800_000, 2_500_000])
    prompt = (
        f"Multi-quarter cash flow variance reports confirm that {co} has generated a structural, long-term cash surplus of {rand_fmt(surplus)}. "
        "Which strategic capital allocation decision is appropriate for a permanent long-term cash surplus?"
    )
    correct = (
        "Make long-term investments, expand and diversify business operations, or replace and upgrade ageing fixed assets"
    )
    distractors = [
        "Leave the entire jutaan Rand balance idle in a non-interest-bearing petty cash float",
        "Apply for an emergency short-term bank overdraft at prime plus 4%",
        "Shut down profitable branches and retrench productive sales staff",
    ]
    sol = [
        f"1. A sustained long-term surplus ({rand_fmt(surplus)}) exceeds routine monthly working capital fluctuations.",
        "2. Leaving substantial capital idle erodes shareholder returns through inflation.",
        "3. Management should deploy long-term surpluses into capital expansion, diversification, fixed asset modernization, or long-term investments.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Long-term surpluses can safely be committed to multi-year capital growth projects.",
        "Upgrading fixed assets, expanding operations, and diversifying create sustainable value.",
        "Avoid leaving structural surpluses idle in low-yield cash accounts.",
    ]
    return make_variance_question(
        "04_long_term_cash_surplus_strategic_actions",
        "Strategic Action for Long-Term Cash Surplus",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 400_000, 900_000, surplus),
        misconception_tags=["long_term_surplus_allocation", "capital_expansion_strategy"],
    )


def _b05_long_term_cash_deficit_actions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Vhembe Industrial Ltd", "Boland Textiles Ltd", "Gauteng Heavy Metals Ltd"])
    deficit = rng.choice([950_000, 1_400_000, 2_100_000])
    prompt = (
        f"{co} faces a persistent, structural long-term cash deficit reaching {rand_fmt(deficit)} over six consecutive quarters. "
        "What structural corporate action is required to address a long-term cash deficit?"
    )
    correct = (
        "Raise long-term finance such as issuing new ordinary shares or long-term loans, or consider disinvestment and shutting down loss-making divisions"
    )
    distractors = [
        "Rely exclusively on a 7-day petty cash voucher to fund multi-year capital losses",
        "Pay trade creditors early in cash and expand unsecured credit to high-risk debtors",
        "Increase executive directors' cash bonuses and double monthly cash drawings",
    ]
    sol = [
        f"1. A structural long-term deficit ({rand_fmt(deficit)}) cannot be solved by minor working capital delays.",
        "2. The company requires permanent capital injection (issuing shares or long-term debt).",
        "3. Alternatively, management must restructure by disinvesting from unviable assets or closing chronic loss-making units.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Long-term structural deficits require permanent capital restructuring.",
        "Issuing shares raises permanent equity without interest burden.",
        "Disinvestment removes cash-draining operations.",
    ]
    return make_variance_question(
        "05_long_term_cash_deficit_strategic_actions",
        "Strategic Action for Long-Term Cash Deficit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="traj",
        traj_vals=(co, 100_000, -300_000, -deficit),
        misconception_tags=["long_term_deficit_restructuring", "permanent_finance_vs_overdraft"],
    )


def _b06_calculating_variance_rand_and_pct(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Highveld Appliances Ltd", "Ubuntu Distributors Ltd"])
    budgeted = rng.choice([120_000, 150_000, 200_000, 250_000])
    pct_change = rng.choice([12, 15, 18, 20, 25])
    diff = int(budgeted * pct_change / 100)
    actual = budgeted + diff
    prompt = (
        f"In the monthly Cash Budget Variance Report of {co}, Cash Sales were budgeted at {rand_fmt(budgeted)}, "
        f"while actual Cash Sales achieved were {rand_fmt(actual)}. "
        "Calculate the variance in Rand terms and as a percentage of the budgeted figure."
    )
    correct = f"{rand_fmt(diff)} ({pct_change}%)"
    wrong_pct_actual = round((diff / actual) * 100, 1)
    distractors = [
        f"{rand_fmt(diff)} ({pct_fmt(wrong_pct_actual)})",
        f"{rand_fmt(actual + budgeted)} ({pct_change}%)",
        f"{rand_fmt(diff // 2)} ({pct_change // 2}%)",
    ]
    sol = [
        f"1. Rand Variance = Actual - Budgeted = {rand_fmt(actual)} - {rand_fmt(budgeted)} = {rand_fmt(diff)}.",
        f"2. Percentage Variance = (Rand Variance ÷ Budgeted Figure) × 100.",
        f"3. Calculation: ({rand_fmt(diff)} ÷ {rand_fmt(budgeted)}) × 100 = {pct_change}%.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Always use the Budgeted figure as the denominator when calculating percentage variance.",
        "Rand Variance = Actual - Budgeted.",
        "Percentage Variance = (Variance ÷ Budgeted) × 100.",
    ]
    return make_variance_question(
        "06_calculating_variance_in_rand_and_percentage_terms",
        "Calculating Rand and Percentage Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Cash Sales Variance", budgeted, actual, True),
        misconception_tags=["percentage_variance_denominator_error", "actual_vs_budget_base_confusion"],
    )


def _b07_classifying_receipts_variances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Shepstone Traders", "Thato Roofing Ltd", "Thobile Paper Ltd"])
    b_rec = rng.choice([80_000, 100_000, 140_000])
    shortfall = rng.choice([8_000, 10_000, 14_000])
    a_rec = b_rec - shortfall
    pct = round((shortfall / b_rec) * 100, 1)
    prompt = (
        f"{co} budgeted to receive {rand_fmt(b_rec)} from Collections from Debtors during May, "
        f"but actual collections amounted to {rand_fmt(a_rec)}. "
        "How must this variance be classified and interpreted?"
    )
    correct = f"Unfavourable (Adverse) by {rand_fmt(shortfall)} ({pct_fmt(pct)}) because actual cash inflows were lower than budgeted"
    distractors = [
        f"Favourable by {rand_fmt(shortfall)} ({pct_fmt(pct)}) because actual figure was lower than budgeted",
        f"Favourable by {rand_fmt(a_rec)} because debtors still owe the remaining balance",
        f"Neutral (0% variance) because debtors collections do not affect the cash budget",
    ]
    sol = [
        f"1. For cash receipts (inflows), actual receipts HIGHER than budgeted are Favourable, while actual receipts LOWER than budgeted are Unfavourable (Adverse).",
        f"2. Actual collections ({rand_fmt(a_rec)}) fell short of Budget ({rand_fmt(b_rec)}) by {rand_fmt(shortfall)} ({pct_fmt(pct)}).",
        f"3. This reduces available liquidity and is classified as Unfavourable (Adverse).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For cash inflows/receipts, receiving less cash than planned hurts liquidity.",
        "Actual < Budgeted for a receipt is always Unfavourable (Adverse).",
        "Contrast this with payments, where Actual < Budgeted is Favourable.",
    ]
    return make_variance_question(
        "07_classifying_receipts_variances_favourable_vs_adverse",
        "Classifying Cash Receipts Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Collections from Debtors", b_rec, a_rec, True),
        misconception_tags=["receipt_vs_payment_variance_sign_reversal", "inflow_shortfall_classification"],
    )


def _b08_classifying_payments_variances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Bill Computer Services", "Tom Lawn Service", "Protea Retailers Ltd"])
    b_pay = rng.choice([40_000, 50_000, 60_000])
    overrun = rng.choice([6_000, 8_000, 12_000])
    a_pay = b_pay + overrun
    pct = round((overrun / b_pay) * 100, 1)
    prompt = (
        f"{co} budgeted {rand_fmt(b_pay)} for monthly Sundry Operating Expenses, "
        f"but actual cash payments reached {rand_fmt(a_pay)}. "
        "Classify this cash payment variance."
    )
    correct = f"Unfavourable (Adverse) by {rand_fmt(overrun)} ({pct_fmt(pct)}) because actual cash outflows exceeded the budgeted limit"
    distractors = [
        f"Favourable by {rand_fmt(overrun)} ({pct_fmt(pct)}) because actual payments were higher than budgeted",
        f"Favourable by {rand_fmt(a_pay)} because higher expenses increase net cash reserves",
        f"Unfavourable by {rand_fmt(b_pay)} (100%)",
    ]
    sol = [
        f"1. For cash payments (outflows), spending LESS than budgeted is Favourable, while spending MORE than budgeted is Unfavourable (Adverse).",
        f"2. Actual payments ({rand_fmt(a_pay)}) exceeded Budget ({rand_fmt(b_pay)}) by {rand_fmt(overrun)} ({pct_fmt(pct)}).",
        f"3. Overspending drains cash reserves and is classified as Unfavourable (Adverse).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For cash outflows/payments, spending more than planned drains cash.",
        "Actual > Budgeted for an expense payment is Unfavourable (Adverse).",
        "Calculate percentage overrun against the budgeted figure.",
    ]
    return make_variance_question(
        "08_classifying_payments_variances_favourable_vs_adverse",
        "Classifying Cash Payments Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Sundry Operating Expenses", b_pay, a_pay, False),
        misconception_tags=["payment_overrun_classification", "outflow_variance_direction"],
    )


def _b09_cash_sales_receipts_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Ubuntu Distributors Ltd", "Zululand Furnishers Ltd"])
    b_sales = rng.choice([200_000, 240_000, 300_000])
    gain_pct = rng.choice([10, 15, 20])
    diff = int(b_sales * gain_pct / 100)
    a_sales = b_sales + diff
    prompt = (
        f"In {co}'s monthly variance report, Budgeted Cash Sales were {rand_fmt(b_sales)} and Actual Cash Sales were {rand_fmt(a_sales)}. "
        "Determine the variance amount, percentage, and classification."
    )
    correct = f"{rand_fmt(diff)} ({gain_pct}% Favourable)"
    distractors = [
        f"{rand_fmt(diff)} ({gain_pct}% Unfavourable)",
        f"{rand_fmt(a_sales)} ({100 + gain_pct}% Unfavourable)",
        f"{rand_fmt(b_sales - diff)} ({gain_pct}% Favourable)",
    ]
    sol = [
        f"1. Difference = Actual ({rand_fmt(a_sales)}) - Budgeted ({rand_fmt(b_sales)}) = +{rand_fmt(diff)}.",
        f"2. Percentage = ({rand_fmt(diff)} ÷ {rand_fmt(b_sales)}) × 100 = {gain_pct}%.",
        f"3. Since actual cash sales receipts exceeded budget, the variance is Favourable.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Subtract Budgeted Cash Sales from Actual Cash Sales.",
        "Divide the increase by Budgeted Cash Sales and multiply by 100.",
        "Higher cash sales inflow is Favourable.",
    ]
    return make_variance_question(
        "09_cash_sales_receipts_variance_calculation",
        "Cash Sales Receipts Variance Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Cash Sales Inflow", b_sales, a_sales, True),
        misconception_tags=["cash_sales_variance_math", "favourable_receipt_identification"],
    )


def _b10_debtors_collections_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Shepstone Traders", "Protea Retailers Ltd", "Algoa Traders Ltd"])
    b_coll = rng.choice([150_000, 180_000, 220_000])
    drop_pct = rng.choice([15, 20, 25])
    diff = int(b_coll * drop_pct / 100)
    a_coll = b_coll - diff
    prompt = (
        f"{co} budgeted {rand_fmt(b_coll)} for Cash Collections from Debtors, but only {rand_fmt(a_coll)} was collected. "
        "Calculate the variance and state its operational implication."
    )
    correct = (
        f"{rand_fmt(diff)} ({drop_pct}% Unfavourable) — credit control is lagging and intensive follow-up on overdue debtors is required"
    )
    distractors = [
        f"{rand_fmt(diff)} ({drop_pct}% Favourable) — debtors saved the company cash collection costs",
        f"{rand_fmt(a_coll)} ({100 - drop_pct}% Favourable) — majority of debtors paid on time",
        f"{rand_fmt(diff)} ({drop_pct}% Unfavourable) — the company must immediately stop all cash sales",
    ]
    sol = [
        f"1. Collection Shortfall = {rand_fmt(b_coll)} - {rand_fmt(a_coll)} = {rand_fmt(diff)}.",
        f"2. Percentage Shortfall = ({rand_fmt(diff)} ÷ {rand_fmt(b_coll)}) × 100 = {drop_pct}%.",
        "3. Lower actual collections are Unfavourable and signal weak debtor credit control requiring immediate collection follow-up.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Actual collections are lower than budgeted.",
        "Percentage shortfall = (Shortfall ÷ Budgeted Collections) × 100.",
        "Poor collections require stricter credit control and follow-up.",
    ]
    return make_variance_question(
        "10_debtors_collections_receipts_variance_calculation",
        "Debtors Collections Variance and Credit Control",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Collections from Debtors", b_coll, a_coll, True),
        misconception_tags=["debtors_collection_shortfall_diagnosis", "credit_control_variance_link"],
    )


def _b11_rent_income_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Ubuntu Properties Ltd", "Highveld Centres Ltd", "Protea Holdings Ltd"])
    monthly_rent = rng.choice([12_000, 15_000, 18_000])
    b_rent = monthly_rent * 2
    a_rent = monthly_rent
    diff = b_rent - a_rent
    prompt = (
        f"{co} sublets two storerooms at {rand_fmt(monthly_rent)} per storeroom per month (Total budgeted Rent Income = {rand_fmt(b_rent)}). "
        f"Actual Rent Income received for the month was {rand_fmt(a_rent)}. "
        "Identify the variance and the most plausible cause."
    )
    correct = f"{rand_fmt(diff)} (50% Unfavourable) — one tenant defaulted or vacated a storeroom without paying this month's rent"
    distractors = [
        f"{rand_fmt(diff)} (50% Favourable) — the company saved 50% on rental expenditure",
        f"{rand_fmt(b_rent)} (100% Favourable) — both tenants paid a month in advance",
        f"{rand_fmt(diff)} (50% Unfavourable) — municipal water tariffs increased by 50%",
    ]
    sol = [
        f"1. Budgeted Rent Income for 2 storerooms = {rand_fmt(b_rent)}.",
        f"2. Actual Rent Income received = {rand_fmt(a_rent)}, creating an Unfavourable inflow variance of {rand_fmt(diff)} (50%).",
        f"3. Since each storeroom rents for {rand_fmt(monthly_rent)}, one tenant failed to pay or one unit was vacant.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Rent Income is a cash receipt; receiving less than budgeted is Unfavourable.",
        "Compare the shortfall against the monthly rent per storeroom.",
        "A 50% shortfall on two identical units indicates one tenant did not pay.",
    ]
    return make_variance_question(
        "11_rent_income_receipts_variance_analysis",
        "Rent Income Receipts Variance Analysis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Rent Income Inflow", b_rent, a_rent, True),
        misconception_tags=["rent_income_vs_expense_confusion", "tenant_default_variance_diagnosis"],
    )


def _b12_fixed_vs_variable_cash_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Tom Lawn Service", "Bill Computer Services", "Thato Roofing Company"])
    rent = rng.choice([12_000, 15_800, 18_000])
    ins = rng.choice([2_300, 3_750, 5_760])
    prompt = (
        f"In {co}'s quarterly Cash Budget Variance Report, monthly payments for Rent ({rand_fmt(rent)}) and Insurance ({rand_fmt(ins)}) "
        "showed R0 (0%) variance across all three months, whereas Supplies and Fuel showed monthly variances. "
        "Why do Rent and Insurance typically exhibit zero monthly variance?"
    )
    correct = (
        "They are fixed contractual cash payments agreed in advance, whereas supplies and fuel are variable payments that fluctuate with sales and activity volume"
    )
    distractors = [
        "They are non-cash accounting adjustments like depreciation that never involve bank transfers",
        "They are variable expenses that automatically adjust to cancel out inflation every day",
        "South African tax law prohibits landlords and insurers from issuing monthly invoices",
    ]
    sol = [
        "1. Fixed cash payments (e.g. rent, insurance premiums, fixed mortgage installments) are governed by monthly contracts.",
        "2. Unless a contract escalates or is renegotiated, actual monthly payments equal budgeted amounts (0% variance).",
        "3. Variable payments (e.g. raw materials, supplies, fuel, delivery costs) fluctuate directly with trading volume.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Distinguish between fixed contractual obligations and volume-driven variable costs.",
        "Rent and insurance are fixed monthly amounts set by contract.",
        "Supplies and fuel vary with production and delivery activity.",
    ]
    return make_variance_question(
        "12_fixed_vs_variable_cash_payments_identification",
        "Fixed vs Variable Cash Payments in Variance Reports",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Rent Expense", rent, rent, "ON TARGET"), ("Insurance", ins, ins, "ON TARGET"), ("Operating Supplies", 12_500, 14_200, "UNFAV")]),
        misconception_tags=["fixed_vs_variable_cash_outflows", "contractual_zero_variance_explanation"],
    )


def _b13_non_cash_items_exclusion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["James Banda Transport", "Shepstone Traders", "Protea Retailers Ltd"])
    cost = rng.choice([80_000, 120_000, 150_000])
    depr = cost // 5
    bad_debts = rng.choice([4_500, 6_000, 7_500])
    prompt = (
        f"{co} owns fixed assets costing {rand_fmt(cost)} depreciated over 5 years ({rand_fmt(depr)} p.a.) and wrote off bad debts of {rand_fmt(bad_debts)}. "
        "A junior clerk flagged a 100% 'Favourable variance' on Depreciation and Bad Debts because R0 cash was paid for them in the Cash Budget. "
        "Evaluate the clerk's analysis."
    )
    correct = (
        "The clerk is incorrect: Depreciation and Bad Debts are non-cash expenses that belong only in the Projected Income Statement and must be excluded entirely from a Cash Budget"
    )
    distractors = [
        "The clerk is correct: R0 cash paid for depreciation proves excellent cash conservation by management",
        "The clerk is incorrect: Depreciation and Bad Debts must be entered as cash inflows under Cash Receipts",
        "The clerk is correct: Bad Debts written off represent an immediate cash payment to SARS",
    ]
    sol = [
        "1. A Cash Budget records strictly actual cash inflows (receipts) and cash outflows (payments).",
        f"2. Depreciation ({rand_fmt(depr)}) and Bad Debts ({rand_fmt(bad_debts)}) are imputed non-cash accounting expenses.",
        "3. They belong in the Projected Income Statement, never in the Cash Budget or Cash Budget Variance Report.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Ask whether depreciation or writing off bad debts involves a bank payment.",
        "Non-cash expenses are excluded from the Cash Budget.",
        "They appear only in the Projected Income Statement.",
    ]
    return make_variance_question(
        "13_non_cash_items_exclusion_depreciation_and_bad_debts",
        "Exclusion of Non-Cash Items from Cash Budget Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Cash Payments (Excl. Non-Cash)", 46_000, 46_000, False),
        misconception_tags=["non_cash_depreciation_in_cash_budget", "cash_budget_vs_income_statement"],
    )


def _b14_total_cash_receipts_composite_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thato Roofing Company", "Thobile Paper Company", "Protea Retailers Ltd"])
    b_cash = rng.choice([60_000, 80_000, 100_000])
    a_cash = b_cash + rng.choice([6_000, 8_000, 10_000])
    b_debt = rng.choice([40_000, 50_000, 60_000])
    a_debt = b_debt - rng.choice([3_000, 4_000, 5_000])
    b_tot = b_cash + b_debt
    a_tot = a_cash + a_debt
    net_var = a_tot - b_tot
    prompt = (
        f"For {co}, Cash Sales were budgeted at {rand_fmt(b_cash)} (Actual: {rand_fmt(a_cash)}) "
        f"and Debtors Collections were budgeted at {rand_fmt(b_debt)} (Actual: {rand_fmt(a_debt)}). "
        "Calculate the net variance on Total Cash Receipts and state whether it is Favourable or Unfavourable."
    )
    correct = f"{rand_fmt(net_var)} Favourable (Total Budgeted: {rand_fmt(b_tot)} vs Total Actual: {rand_fmt(a_tot)})"
    distractors = [
        f"{rand_fmt(net_var)} Unfavourable (Total Budgeted: {rand_fmt(b_tot)} vs Total Actual: {rand_fmt(a_tot)})",
        f"{rand_fmt((a_cash - b_cash) + (b_debt - a_debt))} Favourable",
        f"{rand_fmt(b_debt - a_debt)} Unfavourable",
    ]
    sol = [
        f"1. Total Budgeted Receipts = {rand_fmt(b_cash)} + {rand_fmt(b_debt)} = {rand_fmt(b_tot)}.",
        f"2. Total Actual Receipts = {rand_fmt(a_cash)} + {rand_fmt(a_debt)} = {rand_fmt(a_tot)}.",
        f"3. Net Variance = {rand_fmt(a_tot)} - {rand_fmt(b_tot)} = +{rand_fmt(net_var)} (Favourable, as total actual inflow exceeded budget).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Sum the budgeted receipts and sum the actual receipts.",
        "Compare Total Actual Receipts with Total Budgeted Receipts.",
        "Because Total Actual > Total Budgeted, the net receipt variance is Favourable.",
    ]
    return make_variance_question(
        "14_total_cash_receipts_composite_variance_schedule",
        "Composite Total Cash Receipts Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Cash Sales", b_cash, a_cash, "FAV"), ("Debtors Collections", b_debt, a_debt, "UNFAV"), ("Total Receipts", b_tot, a_tot, "FAV")]),
        misconception_tags=["composite_receipts_netting", "offsetting_inflow_variances"],
    )


def _b15_significance_threshold_investigation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Ubuntu Distributors Ltd", "Zululand Furnishers Ltd"])
    prompt = (
        f"At {co}, management applies 'Management by Exception' when reviewing monthly Cash Budget Variance Reports. "
        "How should management treat minor variances (e.g. 0,5% on office stationery) versus significant variances (e.g. +45% on payroll or +100% on advertising), "
        "and should large FAVOURABLE variances also be investigated?"
    )
    correct = (
        "Minor variances with negligible cash flow impact can be tolerated, whereas all significant variances—both Unfavourable AND Favourable—must be investigated immediately"
    )
    distractors = [
        "Only Unfavourable variances should ever be examined; Favourable variances must be ignored regardless of size",
        "Only minor variances under 1% should be investigated because large variances correct themselves automatically",
        "All variances must be ignored until the external auditors arrive three years later",
    ]
    sol = [
        "1. Management by Exception focuses executive time on material deviations that impact liquidity or profitability.",
        "2. Significant Unfavourable variances require immediate remedial action to stop cash leakage.",
        "3. Significant Favourable variances must ALSO be investigated: they may reflect deferred essential maintenance, under-spending on vital marketing, or positive strategies that can be replicated.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Small routine fluctuations are normal in any budget.",
        "Large adverse variances threaten liquidity and require urgent action.",
        "Large favourable variances must also be checked to ensure they aren't caused by cutting vital operations or errors.",
    ]
    return make_variance_question(
        "15_significance_threshold_for_variance_investigation",
        "Management by Exception and Investigating Favourable Variances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Stationery (0,5%)", 2_000, 2_010, "MINOR"), ("Payroll (+35%)", 80_000, 108_000, "UNFAV"), ("Repairs (-60%)", 25_000, 10_000, "FAV-CHECK")]),
        misconception_tags=["ignoring_favourable_variances_fallacy", "management_by_exception_principle"],
    )


def _b16_payments_to_creditors_stock_inflation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Shepstone Traders", "Thobile Paper Company"])
    b_cred = rng.choice([120_000, 150_000, 180_000])
    overrun = int(b_cred * 0.15)
    a_cred = b_cred + overrun
    prompt = (
        f"{co} budgeted {rand_fmt(b_cred)} for Payments to Creditors, but actual payments were {rand_fmt(a_cred)} (15% Unfavourable), "
        "even though the physical quantity of inventory units purchased matched the budget exactly. "
        "Identify the primary root cause of this variance."
    )
    correct = "Supplier unit cost inflation, fuel surcharges on freight, or failure to negotiate bulk trade discounts on stock purchases"
    distractors = [
        "A decrease in the number of units purchased during the month",
        "An increase in prompt settlement discounts received from suppliers",
        "A reduction in the Value Added Tax rate from 15% to 0%",
    ]
    sol = [
        f"1. Actual payments to creditors exceeded budget by {rand_fmt(overrun)} (15% Unfavourable).",
        "2. Because physical unit purchase volume was unchanged, the variance is purely a price/cost variance.",
        "3. Higher supplier prices, freight surcharges, or lost trade discounts caused the higher cash outflow.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Total cost = Quantity × Unit Price.",
        "If Quantity remained constant while Total Cost rose 15%, Unit Price must have risen.",
        "Supplier price inflation or lost discounts explain the increase.",
    ]
    return make_variance_question(
        "16_payments_to_creditors_stock_inflation_variance",
        "Payments to Creditors: Stock Price Inflation Diagnosis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Payments to Creditors", b_cred, a_cred, False),
        misconception_tags=["price_vs_volume_variance_creditors", "supplier_inflation_impact"],
    )


def _b17_payments_to_creditors_lost_discount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Ubuntu Distributors Ltd", "Zululand Furnishers Ltd", "Highveld Appliances Ltd"])
    gross_inv = rng.choice([100_000, 140_000, 160_000])
    disc_pct = 5
    disc_amt = int(gross_inv * disc_pct / 100)
    b_pay = gross_inv - disc_amt
    a_pay = gross_inv
    prompt = (
        f"{co} budgeted to pay {rand_fmt(b_pay)} to settle supplier invoices of {rand_fmt(gross_inv)} net of a {disc_pct}% early settlement discount. "
        f"However, due to a delay in EFT authorization, the actual payment was {rand_fmt(a_pay)}. "
        "Calculate the variance and explain the internal control lapse."
    )
    correct = (
        f"{rand_fmt(disc_amt)} Unfavourable — poor payment scheduling forfeited the {disc_pct}% prompt settlement discount"
    )
    distractors = [
        f"{rand_fmt(disc_amt)} Favourable — the company held onto its cash for a few extra days",
        f"{rand_fmt(b_pay)} Unfavourable — the company paid the invoice twice",
        f"R0 variance — discounts do not affect cash payments to creditors",
    ]
    sol = [
        f"1. Budgeted net payment (within discount window) = {rand_fmt(b_pay)}.",
        f"2. Actual gross payment (after discount window expired) = {rand_fmt(a_pay)}.",
        f"3. Variance = {rand_fmt(a_pay)} - {rand_fmt(b_pay)} = {rand_fmt(disc_amt)} Unfavourable due to forfeited discount.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the budgeted net payment against the actual gross payment.",
        "Forfeiting an early settlement discount increases the cash outflow.",
        "This is an avoidable Unfavourable payment variance.",
    ]
    return make_variance_question(
        "17_payments_to_creditors_lost_settlement_discount_variance",
        "Payments to Creditors: Forfeited Settlement Discount",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Creditors Settlement Outflow", b_pay, a_pay, False),
        misconception_tags=["forfeited_discount_variance", "payment_scheduling_control"],
    )


def _b18_salaries_and_wages_overtime_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thobile Paper Company", "Algoa Manufacturing Ltd", "Protea Retailers Ltd"])
    b_wages = rng.choice([110_000, 140_000, 160_000])
    overtime = rng.choice([11_000, 14_000, 20_000])
    a_wages = b_wages + overtime
    pct = round((overtime / b_wages) * 100, 1)
    prompt = (
        f"In {co}'s variance report, Wages were budgeted at {rand_fmt(b_wages)}, while Actual Wages paid were {rand_fmt(a_wages)}. "
        "Calculate the variance and identify two valid operational causes for an adverse wages variance."
    )
    correct = (
        f"{rand_fmt(overtime)} ({pct_fmt(pct)}% Unfavourable) — caused by unbudgeted overtime hours worked or higher-than-expected union wage settlement increases"
    )
    distractors = [
        f"{rand_fmt(overtime)} ({pct_fmt(pct)}% Favourable) — caused by staff resignations and unfilled vacancies",
        f"{rand_fmt(overtime)} ({pct_fmt(pct)}% Unfavourable) — caused by a decrease in the PAYE tax rate",
        f"{rand_fmt(a_wages)} (100% Favourable) — wages are an asset investment",
    ]
    sol = [
        f"1. Rand Variance = {rand_fmt(a_wages)} - {rand_fmt(b_wages)} = {rand_fmt(overtime)} Unfavourable.",
        f"2. Percentage Variance = ({rand_fmt(overtime)} ÷ {rand_fmt(b_wages)}) × 100 = {pct_fmt(pct)}%.",
        "3. Adverse payroll variances typically stem from unbudgeted overtime, emergency temporary staff, or higher wage negotiations.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Actual wages exceed budgeted wages, so the variance is Unfavourable.",
        "Calculate percentage overrun on the budgeted wages base.",
        "Unplanned overtime and wage rate hikes drive payroll overruns.",
    ]
    return make_variance_question(
        "18_salaries_and_wages_overtime_and_increment_variance",
        "Salaries and Wages Overtime Variance Analysis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Salaries & Wages Outflow", b_wages, a_wages, False),
        misconception_tags=["payroll_overrun_causes", "wages_variance_percentage"],
    )


def _b19_payroll_ghost_employees_fraud(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Ubuntu Distributors Ltd", "Zululand Furnishers Ltd"])
    b_pay = rng.choice([72_000, 90_000, 105_000])
    a_pay = b_pay + rng.choice([18_000, 22_500, 27_000])
    diff = a_pay - b_pay
    prompt = (
        f"{co} recorded an unexplained Unfavourable Payroll variance of {rand_fmt(diff)} (Budget: {rand_fmt(b_pay)} vs Actual: {rand_fmt(a_pay)}), "
        "even though no overtime was authorized and no wage increases were granted. "
        "What internal fraud risk must internal audit investigate, and what control prevents it?"
    )
    correct = (
        "Risk of 'ghost employees' added to the payroll; prevented by segregating HR hiring from payroll processing and conducting biometric/physical headcount audits"
    )
    distractors = [
        "Risk of customers returning damaged goods; prevented by issuing credit notes",
        "Risk of depreciation overstatement; prevented by revaluing land and buildings",
        "Risk of supplier price inflation; prevented by ordering smaller quantities",
    ]
    sol = [
        f"1. An unexplained payroll overrun of {rand_fmt(diff)} with zero authorized overtime or rate changes is a major red flag for payroll fraud.",
        "2. Dishonest payroll clerks may create fictitious ('ghost') employees or keep terminated staff on the payroll to divert wages.",
        "3. Segregation of duties between HR (employee master file) and Payroll (payment execution), plus periodic physical headcount/ID audits, eliminates this fraud.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "If wage rates and hours worked did not increase, check the number of payees on the payroll.",
        "Fictitious workers on a payroll are known as 'ghost employees'.",
        "Segregation of HR and Payroll duties plus physical headcount verification prevents ghost workers.",
    ]
    return make_variance_question(
        "19_payroll_variance_ghost_employees_fraud_detection",
        "Payroll Variance: Ghost Employees Fraud & Controls",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Payroll Audit Investigation", b_pay, a_pay, False),
        misconception_tags=["payroll_fraud_ghost_employees", "hr_payroll_segregation_of_duties"],
    )


def _b20_advertising_overrun_vs_sales_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Protea Retailers Ltd", "Shepstone Traders", "Highveld Appliances Ltd"])
    b_adv = rng.choice([20_000, 30_000, 40_000])
    a_adv = int(b_adv * 1.5)
    b_sales = rng.choice([400_000, 500_000, 600_000])
    a_sales = b_sales - int(b_sales * 0.05)
    prompt = (
        f"In {co}'s variance report, Advertising payments were budgeted at {rand_fmt(b_adv)} but actual spend was {rand_fmt(a_adv)} (+50% Unfavourable). "
        f"Over the same period, Total Sales were budgeted at {rand_fmt(b_sales)} but actual sales dropped to {rand_fmt(a_sales)} (-5% Unfavourable). "
        "Evaluate the effectiveness of the advertising expenditure."
    )
    correct = (
        f"The {rand_fmt(a_adv - b_adv)} advertising overrun was ineffective and poorly targeted, as spending 50% more failed to generate sales growth and sales actually declined by 5%"
    )
    distractors = [
        "The advertising campaign was highly successful because spending 50% more on marketing is always beneficial",
        "The advertising variance is Favourable because actual spend exceeded budget by 50%",
        "Sales and advertising should never be compared because they appear in different sections of the budget",
    ]
    sol = [
        f"1. Advertising overspent by {rand_fmt(a_adv - b_adv)} (+50% Unfavourable).",
        f"2. In Grade 12 variance analysis, discretionary marketing spend must be evaluated against the revenue it generates.",
        f"3. Since sales fell by {rand_fmt(b_sales - a_sales)} (-5%), the extra marketing outlay failed to stimulate demand and requires urgent review.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Always link Advertising variance to Sales performance.",
        "Spending 50% more on advertising should ideally boost sales.",
        "Since sales dropped by 5%, the extra advertising spend was ineffective.",
    ]
    return make_variance_question(
        "20_advertising_expense_overrun_vs_sales_impact",
        "Evaluating Advertising Overrun Against Sales Performance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Advertising Spend", b_adv, a_adv, "UNFAV +50%"), ("Total Sales", b_sales, a_sales, "UNFAV -5%")]),
        misconception_tags=["linked_variance_advertising_sales", "marketing_roi_variance_evaluation"],
    )


def _b21_advertising_underspend_sales_consequence(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Ubuntu Distributors Ltd", "Zululand Furnishers Ltd", "Algoa Traders Ltd"])
    b_adv = rng.choice([40_000, 50_000, 60_000])
    a_adv = int(b_adv * 0.5)
    b_sales = rng.choice([500_000, 600_000, 800_000])
    a_sales = int(b_sales * 0.75)
    prompt = (
        f"The marketing manager at {co} boasts of achieving a '50% Favourable variance' on Advertising by spending only {rand_fmt(a_adv)} "
        f"instead of the budgeted {rand_fmt(b_adv)}. However, Actual Sales were {rand_fmt(a_sales)} compared to Budgeted Sales of {rand_fmt(b_sales)} (-25% Unfavourable). "
        "Critique the marketing manager's claim."
    )
    correct = (
        f"The {rand_fmt(b_adv - a_adv)} saving on advertising was counterproductive (false economy), as slashing promotional visibility contributed to a massive {rand_fmt(b_sales - a_sales)} (-25%) loss in sales revenue"
    )
    distractors = [
        "The marketing manager deserves a bonus because any Favourable expense variance improves company profitability",
        "Cutting advertising by 50% had no connection to the 25% drop in customer demand",
        "The sales variance of -25% is actually Favourable because fewer goods had to be packaged",
    ]
    sol = [
        f"1. While cutting advertising from {rand_fmt(b_adv)} to {rand_fmt(a_adv)} saved {rand_fmt(b_adv - a_adv)} in cash outflows, it starved the business of market visibility.",
        f"2. Sales revenue collapsed by {rand_fmt(b_sales - a_sales)} (-25% Unfavourable), dwarfing the minor advertising saving.",
        "3. This illustrates why Favourable expense variances on revenue-driving items must be critically investigated.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the R-value saved on advertising against the R-value lost in sales.",
        "Cutting essential marketing often causes a much larger drop in revenue.",
        "This is a classic 'false economy' where a favourable expense variance causes an adverse overall cash flow.",
    ]
    return make_variance_question(
        "21_advertising_underspend_negative_sales_consequence",
        "Critique of Counterproductive Advertising Underspend",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Advertising Outflow", b_adv, a_adv, "FAV -50%"), ("Sales Inflow", b_sales, a_sales, "UNFAV -25%")]),
        misconception_tags=["false_economy_favourable_expense", "advertising_cut_revenue_loss"],
    )


def _b22_vehicle_running_expenses_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["James Banda Transport", "Lowveld Logistics Ltd", "Shepstone Traders"])
    b_veh = rng.choice([25_000, 32_000, 40_000])
    overrun = rng.choice([5_000, 6_400, 8_000])
    a_veh = b_veh + overrun
    pct = round((overrun / b_veh) * 100, 1)
    prompt = (
        f"{co} budgeted {rand_fmt(b_veh)} for Vehicle Running Expenses (fuel, tyres, servicing), "
        f"but actual payments reached {rand_fmt(a_veh)} ({pct_fmt(pct)}% Unfavourable). "
        "Which combination of external and internal factors explains this variance?"
    )
    correct = (
        "External statutory petrol/diesel price hikes (non-controllable) combined with poor delivery route planning or ageing high-consumption vehicles (controllable)"
    )
    distractors = [
        "A decrease in fuel prices combined with shorter delivery distances",
        "An increase in the straight-line depreciation rate on delivery vehicles",
        "Early settlement discounts received from the local fuel station",
    ]
    sol = [
        f"1. Vehicle running expenses exceeded budget by {rand_fmt(overrun)} ({pct_fmt(pct)}% Unfavourable).",
        "2. External causes include national fuel price increases and toll tariff hikes.",
        "3. Internal controllable causes include inefficient delivery routing, lack of preventative servicing, or private use of company vans.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Consider both external economic factors (fuel prices) and internal operational efficiency (routing, maintenance).",
        "Note that depreciation is non-cash and excluded from cash vehicle running payments.",
        "Rising fuel tariffs and poor route planning drive higher cash running costs.",
    ]
    return make_variance_question(
        "22_vehicle_running_expenses_fuel_and_maintenance_variance",
        "Vehicle Running Expenses Variance Diagnosis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Vehicle Running Expenses", b_veh, a_veh, False),
        misconception_tags=["vehicle_expense_variance_drivers", "controllable_vs_external_fuel_costs"],
    )


def _b23_vehicle_misuse_private_trips_control(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Shepstone Traders", "Protea Retailers Ltd", "Ubuntu Distributors Ltd"])
    b_fuel = rng.choice([18_000, 24_000, 30_000])
    a_fuel = int(b_fuel * 1.4)
    prompt = (
        f"At {co}, Fuel & Vehicle Expenses were {rand_fmt(a_fuel)} against a budget of {rand_fmt(b_fuel)} (+40% Unfavourable), "
        "even though fuel prices were stable and customer deliveries dropped by 10%. "
        "What internal control breach is indicated, and what corrective control must be installed?"
    )
    correct = (
        "Unauthorised private use of company vehicles or fuel card theft by drivers; controlled by installing GPS vehicle tracking, enforcing trip logbooks, and reconciling fuel slips to odometer readings"
    )
    distractors = [
        "Excessive customer deliveries; controlled by refusing to deliver goods to paying customers",
        "Over-depreciation of vehicles; controlled by changing from diminishing-balance to cost method",
        "High bad debts; controlled by charging 2% interest on overdue debtors",
    ]
    sol = [
        f"1. When deliveries decrease (-10%) and fuel prices are stable, fuel costs should fall, not jump +40% (+{rand_fmt(a_fuel - b_fuel)}).",
        "2. This discrepancy points directly to unauthorized after-hours trips or siphoning/fuel card abuse.",
        "3. Installing GPS trackers, mandatory signed logbooks, and reconciling litres purchased against kilometres travelled per odometer fixes the leak.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Deliveries dropped 10% and fuel prices were unchanged, yet fuel spend rose 40%.",
        "This mismatch signals unauthorized vehicle trips or fuel theft.",
        "GPS tracking, logbooks, and fuel-to-odometer reconciliations are the standard internal controls.",
    ]
    return make_variance_question(
        "23_vehicle_misuse_unauthorised_private_trips_control",
        "Internal Control over Vehicle Misuse & Fuel Variance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Fuel Spend (Deliveries -10%)", b_fuel, a_fuel, False),
        misconception_tags=["vehicle_fuel_fraud_detection", "logbook_gps_internal_control"],
    )


def _b24_telephone_and_utilities_variance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Thobile Paper Company", "Bill Computer Services", "Protea Retailers Ltd"])
    b_util = rng.choice([15_000, 18_000, 22_000])
    overrun = int(b_util * 0.22)
    a_util = b_util + overrun
    prompt = (
        f"In {co}'s variance report, Water and Electricity payments were budgeted at {rand_fmt(b_util)} but actual payments were {rand_fmt(a_util)} (+22% Unfavourable), "
        "while Telephone expenses also exceeded budget by 18%. "
        "Identify the primary causes and internal control remedies for these two utility variances."
    )
    correct = (
        "Causes: Unplanned municipal electricity tariff hikes, winter heating/wastage, and private staff phone calls; "
        "Remedies: Install energy-efficient LED/solar systems, enforce switch-off policies, and use PIN codes/call-barring on office telephones"
    )
    distractors = [
        "Causes: Early settlement discounts from Eskom; Remedies: Leave factory lights and machinery running 24 hours a day",
        "Causes: Depreciation on office telephones; Remedies: Write off telephone handsets as bad debts",
        "Causes: Increase in cash sales; Remedies: Disconnect all customer order telephone lines permanently",
    ]
    sol = [
        f"1. Utilities overspent by {rand_fmt(overrun)} (+22% Unfavourable) due to municipal tariff hikes and operational wastage.",
        "2. Telephone overruns (+18%) typically stem from unmonitored private calls or peak-hour mobile calls.",
        "3. Remedies include energy-saving controls, leak checks, and staff PIN codes / call logs on telephone extensions.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Separate tariff increases from internal wastage on water, electricity, and telephone.",
        "Telephone abuse is curbed via staff PIN codes and call monitoring.",
        "Electricity overruns are mitigated via energy-efficient lighting and switch-off protocols.",
    ]
    return make_variance_question(
        "24_telephone_and_utilities_seasonal_tariff_variance",
        "Telephone and Utilities Variance Causes & Controls",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Water & Electricity Outflow", b_util, a_util, False),
        misconception_tags=["utilities_tariff_vs_wastage_variance", "telephone_pin_control"],
    )


def _b25_delivery_expenses_linked_to_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    co = rng.choice(["Highveld Appliances Ltd", "Zululand Furnishers Ltd", "Protea Retailers Ltd"])
    b_sales = 400_000
    a_sales = 500_000
    b_del = rng.choice([20_000, 24_000, 30_000])
    a_del = int(b_del * 1.25)
    prompt = (
        f"At {co}, Credit Sales were budgeted at {rand_fmt(b_sales)} and Actual Credit Sales reached {rand_fmt(a_sales)} (+25% Favourable). "
        f"Customer Delivery Expenses were budgeted at {rand_fmt(b_del)} and Actual Delivery Expenses were {rand_fmt(a_del)} (+25% Unfavourable). "
        "How should the financial director interpret the +25% overrun on Delivery Expenses?"
    )
    correct = (
        f"The {rand_fmt(a_del - b_del)} (+25%) increase in Delivery Expenses is well-controlled and justified because it scaled in exact proportion (+25%) to the {rand_fmt(a_sales - b_sales)} surge in Credit Sales volume"
    )
    distractors = [
        "The delivery department must be reprimanded and delivery services halted immediately due to the 25% overspend",
        "Delivery Expenses are a fixed cost that should never change when sales volume increases",
        "The +25% sales increase is Unfavourable because it forced the company to deliver more appliances",
    ]
    sol = [
        f"1. Credit Sales increased by 25% ({rand_fmt(b_sales)} to {rand_fmt(a_sales)}).",
        f"2. Delivery Expenses are a variable selling cost driven directly by sales deliveries, rising 25% ({rand_fmt(b_del)} to {rand_fmt(a_del)}).",
        "3. Because delivery cost per Rand of sales remained constant (no inefficiency), the expense increase is completely justified by higher turnover.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Delivery expenses are a variable cost linked to sales volume.",
        "Compare the percentage increase in Delivery Expenses (+25%) with the percentage increase in Sales (+25%).",
        "Proportional growth proves cost efficiency was maintained while supporting higher revenue.",
    ]
    return make_variance_question(
        "25_delivery_expenses_linked_to_credit_sales_volume",
        "Linked Variance Analysis: Delivery Expenses vs Sales Volume",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(co, [("Credit Sales", b_sales, a_sales, "FAV +25%"), ("Delivery Expenses", b_del, a_del, "LINKED +25%")]),
        misconception_tags=["variable_cost_proportional_scaling", "isolated_vs_linked_variance_interpretation"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_objectives_of_cash_budget_variance_analysis": _b01_objectives_of_variance_analysis,
    "02_short_term_cash_surplus_strategic_actions": _b02_short_term_cash_surplus_actions,
    "03_short_term_cash_deficit_strategic_actions": _b03_short_term_cash_deficit_actions,
    "04_long_term_cash_surplus_strategic_actions": _b04_long_term_cash_surplus_actions,
    "05_long_term_cash_deficit_strategic_actions": _b05_long_term_cash_deficit_actions,
    "06_calculating_variance_in_rand_and_percentage_terms": _b06_calculating_variance_rand_and_pct,
    "07_classifying_receipts_variances_favourable_vs_adverse": _b07_classifying_receipts_variances,
    "08_classifying_payments_variances_favourable_vs_adverse": _b08_classifying_payments_variances,
    "09_cash_sales_receipts_variance_calculation": _b09_cash_sales_receipts_variance,
    "10_debtors_collections_receipts_variance_calculation": _b10_debtors_collections_variance,
    "11_rent_income_receipts_variance_analysis": _b11_rent_income_variance,
    "12_fixed_vs_variable_cash_payments_identification": _b12_fixed_vs_variable_cash_payments,
    "13_non_cash_items_exclusion_depreciation_and_bad_debts": _b13_non_cash_items_exclusion,
    "14_total_cash_receipts_composite_variance_schedule": _b14_total_cash_receipts_composite_variance,
    "15_significance_threshold_for_variance_investigation": _b15_significance_threshold_investigation,
    "16_payments_to_creditors_stock_inflation_variance": _b16_payments_to_creditors_stock_inflation,
    "17_payments_to_creditors_lost_settlement_discount_variance": _b17_payments_to_creditors_lost_discount,
    "18_salaries_and_wages_overtime_and_increment_variance": _b18_salaries_and_wages_overtime_variance,
    "19_payroll_variance_ghost_employees_fraud_detection": _b19_payroll_ghost_employees_fraud,
    "20_advertising_expense_overrun_vs_sales_impact": _b20_advertising_overrun_vs_sales_impact,
    "21_advertising_underspend_negative_sales_consequence": _b21_advertising_underspend_sales_consequence,
    "22_vehicle_running_expenses_fuel_and_maintenance_variance": _b22_vehicle_running_expenses_variance,
    "23_vehicle_misuse_unauthorised_private_trips_control": _b23_vehicle_misuse_private_trips_control,
    "24_telephone_and_utilities_seasonal_tariff_variance": _b24_telephone_and_utilities_variance,
    "25_delivery_expenses_linked_to_credit_sales_volume": _b25_delivery_expenses_linked_to_sales,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

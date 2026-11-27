"""Grade 11 Accounting Term 3 Topic 14: Budgeting — Archetypes 01 to 25.

Subskills:
01: 01_budget_definition_and_managerial_objectives
02: 02_operating_vs_capital_vs_cash_budget_classification
03: 03_cash_flow_vs_accounting_profit_concept
04: 04_non_cash_expenses_exclusion_depreciation
05: 05_non_cash_revenue_and_bad_debts_exclusion
06: 06_non_operating_cash_flows_inclusion
07: 07_fixed_vs_variable_budgeted_expenses
08: 08_budget_time_horizons_short_vs_long_term
09: 09_zero_based_vs_incremental_budgeting
10: 10_participative_vs_top_down_budgeting_governance
11: 11_cash_vs_credit_sales_split_forecasting
12: 12_debtors_collection_month_of_sale_discount
13: 13_debtors_collection_month_following_sale
14: 14_debtors_collection_second_month_following_sale
15: 15_debtors_bad_debt_write_off_allowance
16: 16_total_cash_from_debtors_3_month_schedule
17: 17_rent_income_budgeting_with_escalation
18: 18_asset_disposal_cash_proceeds_budgeting
19: 19_loan_receipt_and_capital_injection_budgeting
20: 20_reconstructing_credit_sales_from_collections
21: 21_purchases_budget_from_cost_of_sales_and_inventory
22: 22_cash_vs_credit_purchases_split_forecasting
23: 23_creditors_payment_month_of_purchase_discount
24: 24_creditors_payment_month_following_purchase
25: 25_total_cash_to_creditors_3_month_schedule
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade11_accounting.budgeting_common import (
    BUSINESS_NAMES,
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
# ARCHETYPES 01–10: PRINCIPLES, CLASSIFICATIONS & NON-CASH ITEMS
# =====================================================================


def arch_01(seed: int | None = None) -> Dict[str, Any]:
    """01_budget_definition_and_managerial_objectives."""
    r = random.Random(seed)
    sub = "01_budget_definition_and_managerial_objectives"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} ({city}), owned by {owners}, is preparing its annual financial plans. "
        "Which of the following best defines a Cash Budget and states its primary managerial purpose?"
    )
    correct = (
        "A quantified financial forecast of future cash inflows and outflows over a specific period, "
        "used by management to ensure sufficient liquidity to meet operational obligations."
    )
    wrongs = [
        "A historical report of past financial profits and losses prepared for South African Revenue Service tax audits.",
        "A statement reflecting total non-cash assets and liabilities compiled to calculate net owner equity at year-end.",
        "A legal contract between partners that determines profit-sharing ratios and guarantees salary payments.",
        "A sales catalog specifying maximum credit limits allowed to individual retail debtors.",
        "An administrative checklist showing employee working hours and overtime wage rates.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Conceptual Explanation for {firm}:**\n\n"
        "- A **Cash Budget** is a future-oriented managerial accounting planning tool.\n"
        "- It forecasts expected **cash inflows (receipts)** and **cash outflows (payments)** month-by-month.\n"
        "- **Primary Purpose:** To anticipate cash shortages (deficits) or surpluses in advance, allowing management to "
        "arrange short-term finance (e.g. bank overdraft) or invest excess liquidity profitably."
    )
    hints = make_hints(
        "Is a cash budget focused on past history or future financial planning?",
        "Recall that a budget deals with cash liquidity rather than historical net profit.",
        f"A cash budget forecasts expected cash inflows and outflows to manage future liquidity for {firm}.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_02(seed: int | None = None) -> Dict[str, Any]:
    """02_operating_vs_capital_vs_cash_budget_classification."""
    r = random.Random(seed)
    sub = "02_operating_vs_capital_vs_cash_budget_classification"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    asset_cost = r.choice([120000, 150000, 180000, 220000, 250000])
    asset_name = r.choice(["delivery vehicle", "computer network server", "warehouse forklift", "packaging machinery"])

    q = (
        f"{firm} plans to purchase a new {asset_name} costing {rand_fmt(asset_cost)} in August. "
        "Under which primary budget category is the long-term acquisition of tangible fixed assets planned, "
        "and how is the actual cash settlement reflected?"
    )
    correct = (
        "The acquisition is planned in the Capital Budget, while the physical cash payment is recorded as a "
        "cash outflow in the Cash Budget for August."
    )
    wrongs = [
        "The acquisition is planned in the Operating Budget, while the depreciation is recorded as a cash outflow in the Cash Budget.",
        "The acquisition is planned exclusively in the Cash Budget, and completely excluded from the Capital Budget.",
        "The acquisition is planned in the Debtors Collection Budget, with no cash impact until year-end.",
        "The acquisition is recorded as a variable operating expense in the Projected Income Statement only.",
        "The acquisition is treated as a partner drawings transaction in the Financing Budget.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Budget Classification for {firm}:**\n\n"
        f"1. **Capital Budget:** Plans long-term capital investments, such as purchasing tangible fixed assets "
        f"({asset_name} for {rand_fmt(asset_cost)}).\n"
        f"2. **Cash Budget:** Records the actual cash flows resulting from these decisions. The cash outflow of "
        f"{rand_fmt(asset_cost)} will appear under Cash Payments in August when the cheque or electronic transfer occurs."
    )
    hints = make_hints(
        "Which budget deals with fixed asset acquisitions over multiple years?",
        "Distinguish between planning the capital investment and tracking the cash payment.",
        "Tangible asset investments belong to the Capital Budget; the cash payment appears in the Cash Budget.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_03(seed: int | None = None) -> Dict[str, Any]:
    """03_cash_flow_vs_accounting_profit_concept."""
    r = random.Random(seed)
    sub = "03_cash_flow_vs_accounting_profit_concept"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    profit = r.choice([85000, 95000, 110000, 125000, 140000])
    bank_bal = -r.choice([15000, 22000, 30000, 38000, 45000])

    q = (
        f"For May, {firm} reported a projected net profit of {rand_fmt(profit)} on its Projected Income Statement, "
        f"yet its Cash Budget shows an overdrawn closing bank balance of {rand_fmt(bank_bal)}. "
        "Which statement provides the most accurate accounting explanation for this disparity?"
    )
    correct = (
        "Profit is calculated on the accrual basis (including credit sales not yet collected), "
        "whereas cash flow reflects only actual cash movements and is depleted by capital outflows and debt repayments."
    )
    wrongs = [
        "A business with an overdrawn bank balance has inevitably committed bookkeeping fraud and must restate its sales.",
        "Net profit and cash balance must always be identical; any discrepancy indicates an unrecorded bank charge.",
        "Cash flow includes non-cash expenses like depreciation, which artificially increases the bank balance.",
        "The Projected Income Statement only records cash sales, while the Cash Budget includes credit sales.",
        "Depreciation was paid directly in cash to suppliers, creating a bank overdraft.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Cash vs Profit Analysis for {firm}:**\n\n"
        f"- **Projected Net Profit ({rand_fmt(profit)}):** Prepared using the **accrual concept**, recognizing revenue "
        "when earned (even if on credit) and expenses when incurred.\n"
        f"- **Cash Budget ({rand_fmt(bank_bal)} overdraft):** Prepared on a pure **cash basis**.\n"
        "- Disparities arise because: (a) customers have not yet paid for credit sales, (b) cash was used for loan repayments "
        "or asset purchases (not reflected in the income statement), and (c) non-cash items (e.g. depreciation) do not affect cash."
    )
    hints = make_hints(
        "Does net profit equal cash in the bank?",
        "Recall the difference between the accrual accounting basis and the cash receipts/payments basis.",
        "Accrual accounting recognizes revenue when earned; cash budgeting records only realized cash flows.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=-20000, m1_bank=bank_bal, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_04(seed: int | None = None) -> Dict[str, Any]:
    """04_non_cash_expenses_exclusion_depreciation."""
    r = random.Random(seed)
    sub = "04_non_cash_expenses_exclusion_depreciation"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    depr = r.choice([14000, 18000, 22000, 26000, 32000])
    rent = r.choice([25000, 30000, 35000, 40000])
    salaries = r.choice([55000, 65000, 75000, 85000])

    q = (
        f"{firm} is preparing its Cash Budget for July. The accountant notes the following planned expenses: "
        f"Salaries {rand_fmt(salaries)}, Rent expense {rand_fmt(rent)}, and Depreciation on vehicles {rand_fmt(depr)}. "
        "How should Depreciation be treated in the Cash Budget?"
    )
    correct = (
        "Depreciation must be completely excluded from the Cash Budget because it is a non-cash expense "
        "involving no physical outflow of funds."
    )
    wrongs = [
        f"Depreciation of {rand_fmt(depr)} must be entered as a cash payment under operating expenses.",
        f"Depreciation of {rand_fmt(depr)} must be added to cash receipts because it saves tax.",
        "Depreciation must be deducted from opening bank balance on the first day of the month.",
        "Depreciation must be split 50/50 between cash payments and debtors collections.",
        f"Depreciation of {rand_fmt(depr)} must be credited directly to the partners' current accounts.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Treatment of Depreciation in {firm}'s Cash Budget:**\n\n"
        f"- **Depreciation ({rand_fmt(depr)}):** Represents the allocation of the historical cost of a fixed asset "
        "over its useful life. It does **not** involve an exchange of money or cheque payment.\n"
        "- Therefore, **Depreciation is EXCLUDED from the Cash Budget**.\n"
        f"- Cash payments for July include only physical cash outflows: Salaries ({rand_fmt(salaries)}) + "
        f"Rent ({rand_fmt(rent)}) = {rand_fmt(salaries + rent)}."
    )
    hints = make_hints(
        "Does a company write a cheque to pay for depreciation?",
        "Remember that a Cash Budget only records transactions that affect the bank account.",
        "Depreciation is a non-cash accounting adjustment and is strictly excluded from cash budgets.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_05(seed: int | None = None) -> Dict[str, Any]:
    """05_non_cash_revenue_and_bad_debts_exclusion."""
    r = random.Random(seed)
    sub = "05_non_cash_revenue_and_bad_debts_exclusion"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    bad_debts = r.choice([3500, 4800, 6200, 7500, 9000])
    disc_allow = r.choice([2200, 3100, 4400, 5200])

    q = (
        f"During budget preparation for {firm}, the credit controller estimates that bad debts will be {rand_fmt(bad_debts)} "
        f"and discount allowed to debtors will be {rand_fmt(disc_allow)}. "
        "How are Bad Debts and Discount Allowed treated when compiling the Cash Budget?"
    )
    correct = (
        "Bad Debts are omitted as non-cash write-offs, while Discount Allowed is not a separate cash outflow "
        "but simply reduces the net cash inflow collected from debtors."
    )
    wrongs = [
        f"Bad debts of {rand_fmt(bad_debts)} must be listed as a cash payment to the debt collection agency.",
        f"Discount allowed of {rand_fmt(disc_allow)} must be entered as a cash payment under administrative expenses.",
        "Both Bad Debts and Discount Allowed must be added together and listed under Cash Receipts.",
        "Bad Debts are treated as a capital investment in the financing section of the cash budget.",
        "Both items are listed as cash outflows because they reduce net profit in the Income Statement.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Analysis of Non-Cash and Net Items for {firm}:**\n\n"
        f"1. **Bad Debts ({rand_fmt(bad_debts)}):** An accounting write-off of an irrecoverable debt. No cash is paid out; "
        "it represents cash that will *never* be received. Hence, it is completely excluded from the Cash Budget.\n"
        f"2. **Discount Allowed ({rand_fmt(disc_allow)}):** A reduction in the amount payable by a debtor for prompt payment. "
        "It is not paid out in cash; rather, the debtor pays less, so the net cash receipt collected is lower."
    )
    hints = make_hints(
        "Does writing off a bad debt cause money to leave the bank account?",
        "Consider whether discount allowed is paid to the debtor or deducted before payment.",
        "Bad debts involve no cash movement; discount allowed reduces the cash received from debtors.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_06(seed: int | None = None) -> Dict[str, Any]:
    """06_non_operating_cash_flows_inclusion."""
    r = random.Random(seed)
    sub = "06_non_operating_cash_flows_inclusion"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    loan_receipt = r.choice([100000, 150000, 200000, 250000])
    cap_invest = r.choice([50000, 80000, 100000, 120000])

    q = (
        f"In September, {firm} will receive a long-term bank loan of {rand_fmt(loan_receipt)} from First National Bank, "
        f"and partner {owners.split('&')[0].strip()} will contribute {rand_fmt(cap_invest)} additional capital in cash. "
        "Are these non-operating capital receipts included in the Cash Budget, and why?"
    )
    correct = (
        "Yes, both must be included under Cash Receipts because the Cash Budget tracks all physical cash inflows, "
        "regardless of whether they arise from trading operations or financing activities."
    )
    wrongs = [
        "No, neither is included because only sales revenue from normal trading operations is permitted in a Cash Budget.",
        "Only the bank loan is included; partner capital is excluded because it belongs to equity.",
        "Only the partner capital is included; bank loans are excluded because they create liabilities.",
        "Both are excluded from the Cash Budget and recorded exclusively in the Projected Income Statement.",
        "Both are entered as cash payments because they must eventually be repaid.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Inclusion of Financing Cash Inflows for {firm}:**\n\n"
        "- The **Cash Budget** records **ALL** cash inflows and outflows regardless of their source.\n"
        f"- **Bank Loan Received ({rand_fmt(loan_receipt)}):** Cash flows into the bank account -> Recorded as Cash Receipt.\n"
        f"- **Capital Contribution ({rand_fmt(cap_invest)}):** Cash deposited by partner -> Recorded as Cash Receipt.\n"
        "- Neither item is revenue in the Income Statement, but both provide essential liquidity in the Cash Budget."
    )
    hints = make_hints(
        "Does receiving a loan deposit money into the firm's bank account?",
        "Remember the cash budget records all cash movements, not just trading income.",
        "All genuine cash receipts—operational, investing, or financing—are included in the Cash Budget.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=loan_receipt + cap_invest - 50000, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_07(seed: int | None = None) -> Dict[str, Any]:
    """07_fixed_vs_variable_budgeted_expenses."""
    r = random.Random(seed)
    sub = "07_fixed_vs_variable_budgeted_expenses"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    rent_amt = r.choice([20000, 24000, 28000, 32000])
    comm_pct = r.choice([4, 5, 6, 8])

    q = (
        f"{firm} pays a fixed monthly shop rent of {rand_fmt(rent_amt)} and pays sales staff a commission of {comm_pct}% "
        "on total turnover. How should management forecast these two cash payments across months with fluctuating sales volume?"
    )
    correct = (
        f"Rent remains constant at {rand_fmt(rent_amt)} each month regardless of sales volume (fixed cost), "
        f"while sales commission varies in direct proportion to budgeted monthly turnover (variable cost)."
    )
    wrongs = [
        f"Both rent and commission should remain constant at {rand_fmt(rent_amt)} each month.",
        "Rent will increase automatically whenever sales increase, while commission remains constant.",
        "Rent should be budgeted as a variable payment, while commission is budgeted as a fixed payment.",
        f"Commission must be omitted from the Cash Budget and deducted from rent of {rand_fmt(rent_amt)}.",
        "Both rent and commission should be excluded because they depend on sales volume.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Fixed vs Variable Cost Behavior for {firm}:**\n\n"
        f"1. **Fixed Expenses (Rent = {rand_fmt(rent_amt)}):** Do not change with changes in sales volume within the relevant range. "
        "The same amount is budgeted each month.\n"
        f"2. **Variable Expenses (Commission = {comm_pct}% of sales):** Change in direct proportion to sales activity. "
        "When sales rise, the budgeted cash outflow for commission increases accordingly."
    )
    hints = make_hints(
        "Does the landlord change rent when shop sales go up or down?",
        "Recall the definition of fixed costs vs variable costs.",
        "Rent is fixed and stays constant; commission is variable and fluctuates with sales volume.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_08(seed: int | None = None) -> Dict[str, Any]:
    """08_budget_time_horizons_short_vs_long_term."""
    r = random.Random(seed)
    sub = "08_budget_time_horizons_short_vs_long_term"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    months = r.choice([3, 6, 12])
    q = (
        f"{firm} is deciding whether to prepare a rolling monthly Cash Budget for the next {months} months "
        "versus a 5-year strategic capital expenditure plan. "
        "Which statement correctly distinguishes the purpose and time horizon of a Cash Budget from long-term capital planning?"
    )
    correct = (
        "A Cash Budget is a short- to medium-term operational tool (usually monthly up to 1 year) focusing on day-to-day liquidity, "
        "whereas capital planning spans multiple years focusing on strategic fixed asset investments and solvency."
    )
    wrongs = [
        "A Cash Budget must strictly cover a minimum of 10 years to satisfy South African Company Act requirements.",
        "A Cash Budget is updated only once every decade, while capital budgets are redrafted daily.",
        "Short-term cash budgets focus on long-term debentures, while capital planning deals with monthly stationery payments.",
        "Both tools have identical 1-month time horizons and cannot be distinguished in managerial accounting.",
        "A Cash Budget deals exclusively with historical cash flows over the preceding 5 years.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Budget Time Horizons for {firm}:**\n\n"
        f"- **Cash Budget ({months} months to 1 year):** Focuses on **operational liquidity**, ensuring sufficient cash to pay "
        "creditors, wages, and operating expenses month-by-month.\n"
        "- **Strategic Capital Budget (3 to 5+ years):** Focuses on **long-term solvency and expansion**, evaluating major "
        "tangible asset purchases, technological upgrades, and financing structures."
    )
    hints = make_hints(
        "Is a cash budget meant for immediate monthly survival or 10-year strategy?",
        "Consider how frequently cash balances are checked and managed.",
        "Cash budgets operate on short/medium horizons for liquidity; capital planning spans multiple years.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_09(seed: int | None = None) -> Dict[str, Any]:
    """09_zero_based_vs_incremental_budgeting."""
    r = random.Random(seed)
    sub = "09_zero_based_vs_incremental_budgeting"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"The partners of {firm} are debating budgeting methods. Partner {owners.split('&')[0].strip()} recommends "
        "Zero-Based Budgeting (ZBB), while the co-partner recommends Incremental Budgeting. "
        "What is the key principle of Zero-Based Budgeting compared to Incremental Budgeting?"
    )
    correct = (
        "ZBB requires every budgeted expense to be justified from a zero base for the new period, "
        "whereas Incremental Budgeting simply takes the prior year's actual figures and adds a percentage increment."
    )
    wrongs = [
        "ZBB forces the business to maintain a zero bank balance at all times to eliminate idle cash.",
        "Incremental Budgeting requires all departments to submit zero expense requests until approved by auditors.",
        "ZBB only applies to zero-rated VAT merchandise, while incremental budgeting applies to standard-rated goods.",
        "Incremental Budgeting requires immediate retrenchment of redundant staff before budget drafting.",
        "ZBB ignores future cash flows and records only historical zero-balance reconciliations.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**ZBB vs Incremental Budgeting for {firm}:**\n\n"
        "- **Incremental Budgeting:** Starting with the current year's budget/actual expenses and adding a standard percentage "
        "(e.g. inflation adjustment of 6%). Quick, but risks perpetuating past inefficiencies and unnecessary costs.\n"
        "- **Zero-Based Budgeting (ZBB):** Starting each budget cycle with a clean slate (zero base). Every activity and "
        "expense must be fully justified in terms of costs and benefits before receiving budget allocation."
    )
    hints = make_hints(
        "What does 'zero-based' imply about starting from scratch?",
        "Contrast justifying every rand from zero against adding a percentage to last year's figures.",
        "ZBB justifies every item from zero base; incremental budgeting adds an inflation percentage to prior figures.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_10(seed: int | None = None) -> Dict[str, Any]:
    """10_participative_vs_top_down_budgeting_governance."""
    r = random.Random(seed)
    sub = "10_participative_vs_top_down_budgeting_governance"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"In drafting the Cash Budget for {firm}, the managing partner decides to involve branch managers and departmental "
        "supervisors rather than imposing top-down budget targets from executive management alone. "
        "What is a primary advantage of this participative (bottom-up) budgeting approach?"
    )
    correct = (
        "It enhances employee commitment and motivation to achieve realistic targets, "
        "as frontline managers possess superior operational insights into customer and supplier dynamics."
    )
    wrongs = [
        "It completely eliminates the need for any internal control or variance audits at month-end.",
        "It guarantees that actual cash receipts will always exceed budgeted figures by at least 25%.",
        "It legally transfers all financial liability for bank overdrafts to junior departmental employees.",
        "It prevents employees from ever requesting salary increments or bonus compensation.",
        "It allows branch managers to write off company bank debts without executive approval.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Participative Budgeting Governance for {firm}:**\n\n"
        "- **Participative (Bottom-Up) Budgeting:** Involves departmental heads and operational staff in drafting budget targets.\n"
        "- **Key Benefits:**\n"
        "  1. Realistic targets grounded in direct operational conditions.\n"
        "  2. Increased staff ownership, accountability, and motivation to achieve agreed benchmarks.\n"
        "- **Potential Risk to Manage:** Departmental heads may introduce *budgetary slack* (underestimating revenues or "
        "overestimating expenses) to make targets easier to hit."
    )
    hints = make_hints(
        "How do employees respond when they help set their own performance targets?",
        "Consider motivation and operational realism versus top-down command.",
        "Participative budgeting improves motivation and target realism through operational manager involvement.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 11–20: CASH RECEIPTS & DEBTORS COLLECTION SCHEDULE
# =====================================================================


def arch_11(seed: int | None = None) -> Dict[str, Any]:
    """11_cash_vs_credit_sales_split_forecasting."""
    r = random.Random(seed)
    sub = "11_cash_vs_credit_sales_split_forecasting"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    total_sales = r.choice([240000, 300000, 360000, 420000, 480000])
    cash_pct = r.choice([30, 40, 60, 70])
    credit_pct = 100 - cash_pct
    month = pick(r, ["October", "November", "December", "January"])

    cash_sales = int(total_sales * cash_pct / 100)
    credit_sales = total_sales - cash_sales

    q = (
        f"{firm} forecasts total sales of {rand_fmt(total_sales)} for {month}. "
        f"Past experience indicates that {cash_pct}% of sales are for cash and the balance is on credit. "
        f"Calculate the budgeted **Cash Sales** figure to be included directly in the Cash Receipts section for {month}."
    )
    ans_str = rand_fmt(cash_sales)
    wrongs = [
        rand_fmt(credit_sales),
        rand_fmt(total_sales),
        rand_fmt(int(cash_sales * 0.95)),
        rand_fmt(int(cash_sales + 20000)),
        rand_fmt(int(credit_sales * 0.5)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Sales Category", "Percentage", "Calculation", "Budgeted Amount"],
        [
            ["Cash Sales (Immediate Inflow)", f"{cash_pct}%", f"{rand_fmt(total_sales)} × {cash_pct}%", rand_fmt(cash_sales)],
            ["Credit Sales (Debtors Schedule)", f"{credit_pct}%", f"{rand_fmt(total_sales)} × {credit_pct}%", rand_fmt(credit_sales)],
            ["Total Forecasted Sales", "100%", "--", rand_fmt(total_sales)],
        ],
    )
    worked = (
        f"**Cash Sales Calculation for {firm} ({month}):**\n\n"
        f"{table}\n\n"
        f"- **Budgeted Cash Sales:** {rand_fmt(total_sales)} × {cash_pct}/100 = **{ans_str}**.\n"
        f"- Cash sales are received immediately in {month} and recorded directly under Cash Receipts.\n"
        f"- Credit sales ({rand_fmt(credit_sales)}) will enter the Debtors Collection Schedule."
    )
    hints = make_hints(
        f"What percentage of total sales is paid in cash in {month}?",
        f"Multiply total forecasted sales ({rand_fmt(total_sales)}) by {cash_pct}%.",
        f"Evaluate Cash sales = {rand_fmt(total_sales)} × {cash_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_12(seed: int | None = None) -> Dict[str, Any]:
    """12_debtors_collection_month_of_sale_discount."""
    r = random.Random(seed)
    sub = "12_debtors_collection_month_of_sale_discount"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_sales = r.choice([160000, 200000, 240000, 280000, 320000])
    coll_pct = r.choice([20, 25, 30])
    disc_pct = r.choice([2, 5])
    month = pick(r, ["March", "April", "May", "June"])

    gross_coll = credit_sales * coll_pct / 100
    discount = gross_coll * disc_pct / 100
    net_cash = int(round(gross_coll - discount))

    q = (
        f"{firm} projects credit sales of {rand_fmt(credit_sales)} for {month}. "
        f"Debtors collection policy indicates that {coll_pct}% of debtors settle their accounts in the month of sale "
        f"to qualify for a {disc_pct}% cash settlement discount. "
        f"Calculate the net cash expected to be received from these debtors in {month}."
    )
    ans_str = rand_fmt(net_cash)
    wrongs = [
        rand_fmt(int(gross_coll)),
        rand_fmt(int(gross_coll + discount)),
        rand_fmt(int(credit_sales * (1 - disc_pct / 100))),
        rand_fmt(int(net_cash - 3000)),
        rand_fmt(int(gross_coll * 0.9)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Step", "Description", "Calculation", "Amount"],
        [
            ["1", f"Gross collection ({coll_pct}% of credit sales)", f"{rand_fmt(credit_sales)} × {coll_pct}%", rand_fmt(gross_coll)],
            ["2", f"Prompt payment discount ({disc_pct}%)", f"{rand_fmt(gross_coll)} × {disc_pct}%", rand_fmt(discount)],
            ["3", "Net cash collected in month of sale", f"{rand_fmt(gross_coll)} − {rand_fmt(discount)}", ans_str],
        ],
    )
    worked = (
        f"**Month of Sale Collection for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Net Cash = Credit Sales × {coll_pct}% × (100% − {disc_pct}%)\n"
        f"= {rand_fmt(credit_sales)} × {coll_pct/100} × {(100 - disc_pct)/100:.2f} = **{ans_str}**."
    )
    hints = make_hints(
        f"Calculate {coll_pct}% of credit sales ({rand_fmt(credit_sales)}) first.",
        f"Deduct the {disc_pct}% prompt cash discount from that collected portion.",
        f"Evaluate Gross = {rand_fmt(gross_coll)}, Discount = {rand_fmt(discount)}, Net carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, m0_pct=coll_pct, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_13(seed: int | None = None) -> Dict[str, Any]:
    """13_debtors_collection_month_following_sale."""
    r = random.Random(seed)
    sub = "13_debtors_collection_month_following_sale"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_sales_aug = r.choice([180000, 220000, 260000, 300000, 340000])
    m1_pct = r.choice([50, 55, 60, 65])

    collected = int(round(credit_sales_aug * m1_pct / 100))

    q = (
        f"{firm} had credit sales of {rand_fmt(credit_sales_aug)} in August. "
        f"According to the firm's debtors collection schedule, {m1_pct}% of credit sales are collected in the "
        "month following the sale (30 days credit, with no settlement discount). "
        "Calculate the cash to be received in September from August credit sales."
    )
    ans_str = rand_fmt(collected)
    wrongs = [
        rand_fmt(int(credit_sales_aug * (100 - m1_pct) / 100)),
        rand_fmt(int(credit_sales_aug)),
        rand_fmt(int(collected * 0.95)),
        rand_fmt(int(collected + 15000)),
        rand_fmt(int(collected - 10000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Credit Sales (August)", "Collection % in Sept (M+1)", "Calculation", "Cash Received (September)"],
        [[rand_fmt(credit_sales_aug), f"{m1_pct}%", f"{rand_fmt(credit_sales_aug)} × {m1_pct}%", ans_str]],
    )
    worked = (
        f"**Month Following Sale Collection for {firm}:**\n\n"
        f"{table}\n\n"
        f"- August credit sales collected in September (the first month following the sale): {m1_pct}%.\n"
        f"- Cash received in September = {rand_fmt(credit_sales_aug)} × {m1_pct}/100 = **{ans_str}**.\n"
        "- Note: Normal 30-day collections do not qualify for prompt settlement discount."
    )
    hints = make_hints(
        "Identify the credit sales figure for August.",
        f"Apply the {m1_pct}% collection rate for the month following sale.",
        f"Evaluate Cash in September = {rand_fmt(credit_sales_aug)} × {m1_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, m1_pct=m1_pct, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_14(seed: int | None = None) -> Dict[str, Any]:
    """14_debtors_collection_second_month_following_sale."""
    r = random.Random(seed)
    sub = "14_debtors_collection_second_month_following_sale"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_sales_may = r.choice([200000, 250000, 300000, 350000])
    m2_pct = r.choice([15, 18, 20, 22, 25])

    collected = int(round(credit_sales_may * m2_pct / 100))

    q = (
        f"{firm} recorded credit sales of {rand_fmt(credit_sales_may)} in May. "
        f"The credit manager forecasts that {m2_pct}% of credit sales will be collected in the second month following "
        "the sale (60 days credit terms). "
        "Calculate the cash inflow expected in July resulting from May credit sales."
    )
    ans_str = rand_fmt(collected)
    wrongs = [
        rand_fmt(int(credit_sales_may * 0.5)),
        rand_fmt(int(credit_sales_may)),
        rand_fmt(int(collected * 1.1)),
        rand_fmt(int(collected - 6000)),
        rand_fmt(int(collected + 12000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Sale Month", "Collection Month", "Terms", "Percentage", "Amount Collected"],
        [["May", "July", "60 Days (M+2)", f"{m2_pct}%", ans_str]],
    )
    worked = (
        f"**Second Month Following Sale Collection for {firm}:**\n\n"
        f"{table}\n\n"
        "- May credit sales: Month of sale = May (M0), First month after = June (M1), Second month after = July (M2).\n"
        f"- Cash collected in July = {rand_fmt(credit_sales_may)} × {m2_pct}% = **{ans_str}**."
    )
    hints = make_hints(
        "How many months elapse between May and July?",
        f"May sales collected in July represents the second month following the sale ({m2_pct}%).",
        f"Evaluate Cash in July = {rand_fmt(credit_sales_may)} × {m2_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, m2_pct=m2_pct, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_15(seed: int | None = None) -> Dict[str, Any]:
    """15_debtors_bad_debt_write_off_allowance."""
    r = random.Random(seed)
    sub = "15_debtors_bad_debt_write_off_allowance"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_sales = r.choice([250000, 300000, 350000, 400000])
    m0_pct = 20
    m1_pct = 50
    m2_pct = 26
    bad_debt_pct = 100 - (m0_pct + m1_pct + m2_pct)  # 4%
    bad_debt_amt = int(credit_sales * bad_debt_pct / 100)

    q = (
        f"{firm} analyzes its debtors collection history for credit sales of {rand_fmt(credit_sales)}: "
        f"{m0_pct}% collected in month of sale, {m1_pct}% in the month after, {m2_pct}% in the second month after, "
        "and the remaining balance is written off as irrecoverable bad debts. "
        "Calculate the Rand amount of bad debts written off, and state whether it appears as a cash outflow in the Cash Budget."
    )
    correct = (
        f"{rand_fmt(bad_debt_amt)} ({bad_debt_pct}%); It is NOT included in the Cash Budget because bad debts are a "
        "non-cash expense."
    )
    wrongs = [
        f"{rand_fmt(bad_debt_amt)} ({bad_debt_pct}%); It must be entered as a cash payment under administrative expenses.",
        f"{rand_fmt(bad_debt_amt * 2)} ({bad_debt_pct * 2}%); It is deducted from cash sales under receipts.",
        f"{rand_fmt(int(credit_sales * 0.1))} (10%); It is paid directly to credit insurance brokers.",
        f"{rand_fmt(bad_debt_amt)} ({bad_debt_pct}%); It is added to cash receipts as recovered cash flow.",
        f"{rand_fmt(int(bad_debt_amt * 1.5))}; It is treated as partner drawings in the financing section.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Component", "Percentage", "Calculation", "Amount", "Cash Budget Impact"],
        [
            ["Month 0 Collection", f"{m0_pct}%", f"{rand_fmt(credit_sales)} × {m0_pct}%", rand_fmt(credit_sales * m0_pct / 100), "Cash Receipt"],
            ["Month 1 Collection", f"{m1_pct}%", f"{rand_fmt(credit_sales)} × {m1_pct}%", rand_fmt(credit_sales * m1_pct / 100), "Cash Receipt"],
            ["Month 2 Collection", f"{m2_pct}%", f"{rand_fmt(credit_sales)} × {m2_pct}%", rand_fmt(credit_sales * m2_pct / 100), "Cash Receipt"],
            ["Bad Debts Written Off", f"{bad_debt_pct}%", f"{rand_fmt(credit_sales)} × {bad_debt_pct}%", rand_fmt(bad_debt_amt), "EXCLUDED (Non-cash)"],
        ],
    )
    worked = (
        f"**Bad Debt Allowance for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Bad Debt % = 100% − ({m0_pct}% + {m1_pct}% + {m2_pct}%) = **{bad_debt_pct}%**.\n"
        f"- Amount written off = {rand_fmt(credit_sales)} × {bad_debt_pct}% = **{rand_fmt(bad_debt_amt)}**.\n"
        "- **Cash Budget Impact:** Nil cash flow. Bad debts are non-cash write-offs and must not be listed as payments."
    )
    hints = make_hints(
        "What percentage remains when you subtract collections from 100%?",
        f"Calculate {bad_debt_pct}% of credit sales ({rand_fmt(credit_sales)}).",
        f"Evaluate Bad debts carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, m0_pct=m0_pct, m1_pct=m1_pct, m2_pct=m2_pct, bad_debt_pct=bad_debt_pct, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_16(seed: int | None = None) -> Dict[str, Any]:
    """16_total_cash_from_debtors_3_month_schedule."""
    r = random.Random(seed)
    sub = "16_total_cash_from_debtors_3_month_schedule"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    # Monthly credit sales
    cs_oct = 180000 + r.randint(0, 4) * 20000
    cs_nov = 220000 + r.randint(0, 4) * 20000
    cs_dec = 260000 + r.randint(0, 4) * 20000

    # Terms: M0: 20% (less 5% disc = 19% net), M1: 50%, M2: 28%
    # Cash collected in December comes from:
    # 1. Dec sales (M0): 20% less 5% discount = 19%
    # 2. Nov sales (M1): 50%
    # 3. Oct sales (M2): 28%
    from_dec = int(round(cs_dec * 0.20 * 0.95))
    from_nov = int(round(cs_nov * 0.50))
    from_oct = int(round(cs_oct * 0.28))
    total_dec = from_dec + from_nov + from_oct

    q = (
        f"{firm} had credit sales: October {rand_fmt(cs_oct)}, November {rand_fmt(cs_nov)}, and December {rand_fmt(cs_dec)}. "
        "Debtors pay according to the following schedule:\n"
        "• 20% in the month of sale (subject to a 5% prompt payment discount)\n"
        "• 50% in the month following the sale\n"
        "• 28% in the second month following the sale\n"
        "Calculate the total cash to be received from debtors in **December**."
    )
    ans_str = rand_fmt(total_dec)
    wrongs = [
        rand_fmt(int(total_dec + cs_dec * 0.05)),
        rand_fmt(int(total_dec - from_oct)),
        rand_fmt(int(cs_dec * 0.98)),
        rand_fmt(int(total_dec - 15000)),
        rand_fmt(int(total_dec + 22000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Credit Sale Origin", "Credit Sales", "Collection Policy for December", "Calculation", "Amount Collected"],
        [
            ["October Sales (M2)", rand_fmt(cs_oct), "28% collected in Dec", f"{rand_fmt(cs_oct)} × 28%", rand_fmt(from_oct)],
            ["November Sales (M1)", rand_fmt(cs_nov), "50% collected in Dec", f"{rand_fmt(cs_nov)} × 50%", rand_fmt(from_nov)],
            ["December Sales (M0)", rand_fmt(cs_dec), "20% less 5% discount", f"{rand_fmt(cs_dec)} × 20% × 95%", rand_fmt(from_dec)],
            ["Total Cash from Debtors", "--", "Sum of collections", "--", ans_str],
        ],
    )
    worked = (
        f"**December Debtors Collection Schedule for {firm}:**\n\n"
        f"{table}\n\n"
        f"- From October (2 months prior): {rand_fmt(from_oct)}\n"
        f"- From November (1 month prior): {rand_fmt(from_nov)}\n"
        f"- From December (current month): {rand_fmt(from_dec)}\n"
        f"- **Total Cash from Debtors in December:** {rand_fmt(from_oct)} + {rand_fmt(from_nov)} + {rand_fmt(from_dec)} = **{ans_str}**."
    )
    hints = make_hints(
        "December collections receive cash from three sales months: Oct, Nov, and Dec.",
        "Calculate each month's contribution according to its lag percentage and discount.",
        f"Evaluate Total collected in Dec = {rand_fmt(from_oct)} + {rand_fmt(from_nov)} + {rand_fmt(from_dec)} carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_17(seed: int | None = None) -> Dict[str, Any]:
    """17_rent_income_budgeting_with_escalation."""
    r = random.Random(seed)
    sub = "17_rent_income_budgeting_with_escalation"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    base_rent = r.choice([12000, 15000, 18000, 20000, 24000])
    esc_pct = r.choice([8, 10, 12, 15])
    new_rent = int(round(base_rent * (1 + esc_pct / 100)))

    q = (
        f"{firm} sub-lets surplus office space for a monthly rent of {rand_fmt(base_rent)}. "
        f"The lease agreement stipulates an annual rent escalation of {esc_pct}% effective from 1 November. "
        "Calculate the budgeted **Rent Income** to be received in November."
    )
    ans_str = rand_fmt(new_rent)
    wrongs = [
        rand_fmt(base_rent),
        rand_fmt(int(base_rent + esc_pct * 100)),
        rand_fmt(int(new_rent + 2000)),
        rand_fmt(int(new_rent - 1500)),
        rand_fmt(int(base_rent * 1.25)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Period", "Monthly Rent", "Escalation Calculation", "Budgeted Cash Receipt"],
        [
            ["Up to 31 October", rand_fmt(base_rent), "Base rate", rand_fmt(base_rent)],
            ["From 1 November", ans_str, f"{rand_fmt(base_rent)} × (1 + {esc_pct}%)", ans_str],
        ],
    )
    worked = (
        f"**Rent Income Escalation for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Escalation amount: {rand_fmt(base_rent)} × {esc_pct}% = {rand_fmt(new_rent - base_rent)}.\n"
        f"- New monthly rent from November: {rand_fmt(base_rent)} + {rand_fmt(new_rent - base_rent)} = **{ans_str}**."
    )
    hints = make_hints(
        f"Identify the base rent ({rand_fmt(base_rent)}) and escalation percentage ({esc_pct}%).",
        f"Calculate the increase: {rand_fmt(base_rent)} × {esc_pct}%, then add to base rent.",
        f"Evaluate New rent = {rand_fmt(base_rent)} × {1 + esc_pct/100:.2f} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_18(seed: int | None = None) -> Dict[str, Any]:
    """18_asset_disposal_cash_proceeds_budgeting."""
    r = random.Random(seed)
    sub = "18_asset_disposal_cash_proceeds_budgeting"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    cost = r.choice([160000, 200000, 240000])
    accum_depr = r.choice([90000, 110000, 130000])
    book_val = cost - accum_depr
    selling_price = book_val + r.choice([8000, 12000, 16000, 20000])  # Sold at a profit

    q = (
        f"{firm} plans to sell an old delivery van in June. The vehicle originally cost {rand_fmt(cost)} "
        f"and will have accumulated depreciation of {rand_fmt(accum_depr)} at the disposal date. "
        f"The vehicle is expected to be sold for cash at {rand_fmt(selling_price)}. "
        "Which figure must be entered under Cash Receipts in the Cash Budget for June?"
    )
    ans_str = rand_fmt(selling_price)
    profit = selling_price - book_val
    wrongs = [
        rand_fmt(cost),
        rand_fmt(book_val),
        rand_fmt(profit),
        rand_fmt(cost - selling_price),
        rand_fmt(selling_price + profit),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Item", "Amount", "Accounting Significance", "Cash Budget Entry"],
        [
            ["Original Cost", rand_fmt(cost), "Historical asset cost", "None (historical)"],
            ["Accumulated Depreciation", rand_fmt(accum_depr), "Non-cash total depreciation", "None (non-cash)"],
            ["Carrying / Book Value", rand_fmt(book_val), "Net book value", "None"],
            ["Profit on Sale of Asset", rand_fmt(profit), "Income Statement gain", "None (non-cash profit)"],
            ["Cash Proceeds from Sale", ans_str, "Actual cash deposited into bank", "**CASH RECEIPT**"],
        ],
    )
    worked = (
        f"**Asset Disposal Cash Flow Analysis for {firm}:**\n\n"
        f"{table}\n\n"
        f"- The **Cash Budget** records the actual cash received from the buyer: **{ans_str}**.\n"
        f"- The carrying value ({rand_fmt(book_val)}) and profit on sale ({rand_fmt(profit)}) are accounting measures "
        "for the Income Statement and Balance Sheet, not cash inflows."
    )
    hints = make_hints(
        "Does the buyer pay the cost, the book value, or the agreed selling price?",
        "Remember the Cash Budget only tracks actual physical cash flowing into the bank.",
        f"The cash inflow is the full selling price received: {ans_str}.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_19(seed: int | None = None) -> Dict[str, Any]:
    """19_loan_receipt_and_capital_injection_budgeting."""
    r = random.Random(seed)
    sub = "19_loan_receipt_and_capital_injection_budgeting"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    loan_amt = r.choice([150000, 180000, 220000, 250000])
    cap_amt = r.choice([60000, 80000, 100000, 120000])
    total_inflow = loan_amt + cap_amt

    q = (
        f"In April, {firm} finalises arrangements for a bank loan of {rand_fmt(loan_amt)} from Standard Bank, "
        f"and partner {owners.split('&')[1].strip()} deposits {rand_fmt(cap_amt)} in cash as an additional capital contribution. "
        "What is the total financing cash receipt to be entered in the Cash Budget for April?"
    )
    ans_str = rand_fmt(total_inflow)
    wrongs = [
        rand_fmt(loan_amt),
        rand_fmt(cap_amt),
        rand_fmt(total_inflow - 30000),
        rand_fmt(int(loan_amt * 1.1)),
        rand_fmt(int(total_inflow + 25000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Financing Source", "Transaction Type", "Cash Budget Section", "Amount"],
        [
            ["Standard Bank Loan", "Non-current liability inflow", "Cash Receipts", rand_fmt(loan_amt)],
            ["Partner Capital Injection", "Owners' equity inflow", "Cash Receipts", rand_fmt(cap_amt)],
            ["Total Financing Receipts", "--", "April Cash Inflows", ans_str],
        ],
    )
    worked = (
        f"**Financing Receipts for {firm} (April):**\n\n"
        f"{table}\n\n"
        f"- Total financing cash inflow = {rand_fmt(loan_amt)} + {rand_fmt(cap_amt)} = **{ans_str}**.\n"
        "- Both amounts represent genuine cash deposits into the business bank account and provide necessary liquidity."
    )
    hints = make_hints(
        "Add together all cash deposits arriving in April.",
        f"Sum the bank loan ({rand_fmt(loan_amt)}) and the capital deposit ({rand_fmt(cap_amt)}).",
        f"Evaluate Total financing receipts = {rand_fmt(loan_amt)} + {rand_fmt(cap_amt)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, m1_net=total_inflow - 80000, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_20(seed: int | None = None) -> Dict[str, Any]:
    """20_reconstructing_credit_sales_from_collections."""
    r = random.Random(seed)
    sub = "20_reconstructing_credit_sales_from_collections"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_sales = r.choice([200000, 240000, 300000, 360000, 400000])
    coll_pct = r.choice([40, 50, 60])
    collected = int(credit_sales * coll_pct / 100)

    q = (
        f"In {firm}'s Cash Budget for October, the cash expected from September credit sales is budgeted at {rand_fmt(collected)}. "
        f"The firm collects {coll_pct}% of credit sales in the month following the sale. "
        "Reconstruct the total **Credit Sales** of the business for September."
    )
    ans_str = rand_fmt(credit_sales)
    wrongs = [
        rand_fmt(int(collected * coll_pct / 100)),
        rand_fmt(int(credit_sales * 1.25)),
        rand_fmt(int(credit_sales - 40000)),
        rand_fmt(int(credit_sales + 60000)),
        rand_fmt(int(collected * 2.5)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Known Variable", "Value", "Relationship Formula"],
        [
            ["October Collections from Sept", rand_fmt(collected), f"Credit Sales × {coll_pct}%"],
            ["Collection Percentage", f"{coll_pct}%", f"{coll_pct}/100"],
            ["September Credit Sales (100%)", ans_str, f"{rand_fmt(collected)} ÷ {coll_pct}%"],
        ],
    )
    worked = (
        f"**Reconstructing Credit Sales for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Credit Sales = Cash Collected ÷ Collection Rate\n"
        f"= {rand_fmt(collected)} ÷ {coll_pct/100} = **{ans_str}**."
    )
    hints = make_hints(
        f"If {coll_pct}% equals {rand_fmt(collected)}, what does 100% equal?",
        f"Divide {rand_fmt(collected)} by {coll_pct/100}.",
        f"Evaluate Credit Sales = {rand_fmt(collected)} ÷ {coll_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_debtors_collection_lag_flow_svg(r, m1_pct=coll_pct, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 21–25: CASH PAYMENTS & CREDITORS PAYMENT SCHEDULE
# =====================================================================


def arch_21(seed: int | None = None) -> Dict[str, Any]:
    """21_purchases_budget_from_cost_of_sales_and_inventory."""
    r = random.Random(seed)
    sub = "21_purchases_budget_from_cost_of_sales_and_inventory"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    cos = r.choice([140000, 180000, 220000, 260000])
    inv_change = r.choice([0, 20000, -15000, 25000])  # 0 = replace sales exactly
    purchases = cos + inv_change

    if inv_change == 0:
        desc = "The firm maintains a constant inventory level (purchases replace monthly sales exactly)."
    elif inv_change > 0:
        desc = f"The firm plans to increase its inventory by {rand_fmt(inv_change)} to meet seasonal holiday demand."
    else:
        desc = f"The firm plans to reduce its inventory holdings by {rand_fmt(abs(inv_change))} through improved inventory control."

    q = (
        f"For July, {firm} forecasts Cost of Sales of {rand_fmt(cos)}. {desc} "
        "Calculate the total budgeted **Merchandise Purchases** for July."
    )
    ans_str = rand_fmt(purchases)
    wrongs = [
        rand_fmt(cos),
        rand_fmt(cos - inv_change) if inv_change != 0 else rand_fmt(int(cos * 1.2)),
        rand_fmt(int(purchases + 30000)),
        rand_fmt(int(purchases - 25000)),
        rand_fmt(int(cos * 1.5)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Component", "Calculation Step", "Amount"],
        [
            ["Forecasted Cost of Sales", "Goods sold to replace", rand_fmt(cos)],
            ["Inventory Adjustment", "Planned change in stock level", f"{'+' if inv_change >= 0 else '-'}{rand_fmt(abs(inv_change))}"],
            ["Total Budgeted Purchases", "Cost of Sales + Desired Stock Change", ans_str],
        ],
    )
    worked = (
        f"**Purchases Budget Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Purchases = Cost of Sales + Ending Inventory − Beginning Inventory\n"
        f"= {rand_fmt(cos)} + ({inv_change:+}) = **{ans_str}**."
    )
    hints = make_hints(
        "Does the business plan to increase, decrease, or keep inventory constant?",
        "Purchases = Cost of Sales + Desired increase in stock (or minus decrease).",
        f"Evaluate Purchases = {rand_fmt(cos)} + ({inv_change:+}) carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_22(seed: int | None = None) -> Dict[str, Any]:
    """22_cash_vs_credit_purchases_split_forecasting."""
    r = random.Random(seed)
    sub = "22_cash_vs_credit_purchases_split_forecasting"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    total_purchases = r.choice([150000, 200000, 250000, 300000])
    cash_pct = r.choice([20, 25, 30, 40])
    credit_pct = 100 - cash_pct

    cash_purchases = int(total_purchases * cash_pct / 100)
    credit_purchases = total_purchases - cash_purchases

    q = (
        f"{firm} budgets total merchandise purchases of {rand_fmt(total_purchases)} for November. "
        f"Policy dictates that {cash_pct}% of purchases are paid in cash to obtain bulk trade discounts, "
        "and the remaining balance is purchased on 30-day credit from suppliers. "
        "Calculate the budgeted **Cash Purchases of Stock** to be included under Cash Payments for November."
    )
    ans_str = rand_fmt(cash_purchases)
    wrongs = [
        rand_fmt(credit_purchases),
        rand_fmt(total_purchases),
        rand_fmt(int(cash_purchases * 0.9)),
        rand_fmt(int(cash_purchases + 15000)),
        rand_fmt(int(credit_purchases * 0.5)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Purchases Category", "Percentage", "Calculation", "Budgeted Payment"],
        [
            ["Cash Purchases (Immediate Outflow)", f"{cash_pct}%", f"{rand_fmt(total_purchases)} × {cash_pct}%", ans_str],
            ["Credit Purchases (Creditors Schedule)", f"{credit_pct}%", f"{rand_fmt(total_purchases)} × {credit_pct}%", rand_fmt(credit_purchases)],
            ["Total Purchases", "100%", "--", rand_fmt(total_purchases)],
        ],
    )
    worked = (
        f"**Cash Purchases Split for {firm} (November):**\n\n"
        f"{table}\n\n"
        f"- Cash Purchases for November = {rand_fmt(total_purchases)} × {cash_pct}/100 = **{ans_str}**.\n"
        f"- Credit purchases of {rand_fmt(credit_purchases)} will be paid in subsequent months under the Creditors Payment Schedule."
    )
    hints = make_hints(
        f"What percentage of purchases is paid in cash in November?",
        f"Multiply total purchases ({rand_fmt(total_purchases)}) by {cash_pct}%.",
        f"Evaluate Cash purchases = {rand_fmt(total_purchases)} × {cash_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_23(seed: int | None = None) -> Dict[str, Any]:
    """23_creditors_payment_month_of_purchase_discount."""
    r = random.Random(seed)
    sub = "23_creditors_payment_month_of_purchase_discount"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_purchases = r.choice([120000, 160000, 200000, 240000])
    pay_pct = r.choice([30, 40, 50])
    disc_pct = r.choice([3, 5])

    gross_pay = credit_purchases * pay_pct / 100
    discount = gross_pay * disc_pct / 100
    net_payment = int(round(gross_pay - discount))

    q = (
        f"{firm} has credit purchases of {rand_fmt(credit_purchases)} in August. "
        f"The firm settles {pay_pct}% of credit purchases in the month of purchase to take advantage of a "
        f"{disc_pct}% cash discount received from suppliers. "
        "Calculate the net cash paid to creditors in August for these purchases."
    )
    ans_str = rand_fmt(net_payment)
    wrongs = [
        rand_fmt(int(gross_pay)),
        rand_fmt(int(gross_pay + discount)),
        rand_fmt(int(credit_purchases * (1 - disc_pct / 100))),
        rand_fmt(int(net_payment - 4000)),
        rand_fmt(int(net_payment + 7500)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Step", "Calculation", "Amount"],
        [
            ["Gross Payment Due", f"{rand_fmt(credit_purchases)} × {pay_pct}%", rand_fmt(gross_pay)],
            [f"Discount Received ({disc_pct}%)", f"{rand_fmt(gross_pay)} × {disc_pct}%", rand_fmt(discount)],
            ["Net Cash Paid to Creditors", f"{rand_fmt(gross_pay)} − {rand_fmt(discount)}", ans_str],
        ],
    )
    worked = (
        f"**Creditors Payment with Discount for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Net Payment = Credit Purchases × {pay_pct}% × (100% − {disc_pct}%)\n"
        f"= {rand_fmt(credit_purchases)} × {pay_pct/100} × {(100 - disc_pct)/100:.2f} = **{ans_str}**."
    )
    hints = make_hints(
        f"Calculate {pay_pct}% of credit purchases ({rand_fmt(credit_purchases)}).",
        f"Deduct the {disc_pct}% discount received from the payment.",
        f"Evaluate Net Cash Paid = {rand_fmt(gross_pay)} − {rand_fmt(discount)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_24(seed: int | None = None) -> Dict[str, Any]:
    """24_creditors_payment_month_following_purchase."""
    r = random.Random(seed)
    sub = "24_creditors_payment_month_following_purchase"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    credit_purch_sept = r.choice([140000, 180000, 220000, 260000])
    m1_pay_pct = r.choice([60, 70, 80, 100])
    paid = int(credit_purch_sept * m1_pay_pct / 100)

    q = (
        f"{firm} bought merchandise on credit totaling {rand_fmt(credit_purch_sept)} during September. "
        f"The creditors payment policy stipulates that {m1_pay_pct}% of credit purchases are paid in the month "
        "following the purchase (30 days credit terms). "
        "Calculate the cash payment to creditors in **October** resulting from September purchases."
    )
    ans_str = rand_fmt(paid)
    wrongs = [
        rand_fmt(int(credit_purch_sept * (100 - m1_pay_pct) / 100)) if m1_pay_pct != 100 else rand_fmt(int(paid * 0.8)),
        rand_fmt(credit_purch_sept),
        rand_fmt(int(paid * 0.95)),
        rand_fmt(int(paid + 12000)),
        rand_fmt(int(paid - 8000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Month of Purchase", "Payment Month", "Credit Terms", "Payment Rate", "Cash Outflow"],
        [["September", "October", "30 Days", f"{m1_pay_pct}%", ans_str]],
    )
    worked = (
        f"**Creditors Payment (Month Following Purchase) for {firm}:**\n\n"
        f"{table}\n\n"
        f"- September purchases paid in October: {m1_pay_pct}%.\n"
        f"- Cash Payment in October = {rand_fmt(credit_purch_sept)} × {m1_pay_pct}% = **{ans_str}**."
    )
    hints = make_hints(
        "Identify the September credit purchases.",
        f"Apply the {m1_pay_pct}% payment rate for the month following purchase.",
        f"Evaluate October payment = {rand_fmt(credit_purch_sept)} × {m1_pay_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_25(seed: int | None = None) -> Dict[str, Any]:
    """25_total_cash_to_creditors_3_month_schedule."""
    r = random.Random(seed)
    sub = "25_total_cash_to_creditors_3_month_schedule"
    firm, owners, city = pick(r, BUSINESS_NAMES)

    cp_jan = 120000 + r.randint(0, 3) * 20000
    cp_feb = 150000 + r.randint(0, 3) * 20000

    # Policy: 30% in month of purchase less 4% discount, 70% in month following purchase
    # Payments in February:
    # 1. From Feb purchases: 30% less 4% discount
    # 2. From Jan purchases: 70%
    from_feb = int(round(cp_feb * 0.30 * 0.96))
    from_jan = int(round(cp_jan * 0.70))
    total_feb = from_feb + from_jan

    q = (
        f"{firm} had credit purchases: January {rand_fmt(cp_jan)} and February {rand_fmt(cp_feb)}. "
        "Creditors are paid according to the following schedule:\n"
        "• 30% in the month of purchase to take advantage of a 4% discount\n"
        "• 70% in the month following the purchase (no discount)\n"
        "Calculate the total cash to be paid to creditors in **February**."
    )
    ans_str = rand_fmt(total_feb)
    wrongs = [
        rand_fmt(int(total_feb + cp_feb * 0.04)),
        rand_fmt(int(total_feb - from_jan)),
        rand_fmt(int(cp_feb * 0.96)),
        rand_fmt(int(total_feb - 18000)),
        rand_fmt(int(total_feb + 15000)),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Origin Month", "Credit Purchases", "February Payment Terms", "Calculation", "Amount Paid"],
        [
            ["January Purchases", rand_fmt(cp_jan), "70% paid in Feb (M+1)", f"{rand_fmt(cp_jan)} × 70%", rand_fmt(from_jan)],
            ["February Purchases", rand_fmt(cp_feb), "30% less 4% discount (M0)", f"{rand_fmt(cp_feb)} × 30% × 96%", rand_fmt(from_feb)],
            ["Total Paid to Creditors", "--", "Sum of February payments", "--", ans_str],
        ],
    )
    worked = (
        f"**Creditors Payment Schedule for {firm} (February):**\n\n"
        f"{table}\n\n"
        f"- From January credit purchases: {rand_fmt(from_jan)}\n"
        f"- From February credit purchases: {rand_fmt(from_feb)}\n"
        f"- **Total Cash Paid to Creditors in February:** {rand_fmt(from_jan)} + {rand_fmt(from_feb)} = **{ans_str}**."
    )
    hints = make_hints(
        "February payments come from two months: January (70%) and February (30% less 4% discount).",
        "Compute both components separately and add them together.",
        f"Evaluate Total Paid in Feb = {rand_fmt(from_jan)} + {rand_fmt(from_feb)} carefully and verify the Rand or percentage value.",
    )
    diag = build_cash_budget_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_01_25: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "01_budget_definition_and_managerial_objectives": arch_01,
    "02_operating_vs_capital_vs_cash_budget_classification": arch_02,
    "03_cash_flow_vs_accounting_profit_concept": arch_03,
    "04_non_cash_expenses_exclusion_depreciation": arch_04,
    "05_non_cash_revenue_and_bad_debts_exclusion": arch_05,
    "06_non_operating_cash_flows_inclusion": arch_06,
    "07_fixed_vs_variable_budgeted_expenses": arch_07,
    "08_budget_time_horizons_short_vs_long_term": arch_08,
    "09_zero_based_vs_incremental_budgeting": arch_09,
    "10_participative_vs_top_down_budgeting_governance": arch_10,
    "11_cash_vs_credit_sales_split_forecasting": arch_11,
    "12_debtors_collection_month_of_sale_discount": arch_12,
    "13_debtors_collection_month_following_sale": arch_13,
    "14_debtors_collection_second_month_following_sale": arch_14,
    "15_debtors_bad_debt_write_off_allowance": arch_15,
    "16_total_cash_from_debtors_3_month_schedule": arch_16,
    "17_rent_income_budgeting_with_escalation": arch_17,
    "18_asset_disposal_cash_proceeds_budgeting": arch_18,
    "19_loan_receipt_and_capital_injection_budgeting": arch_19,
    "20_reconstructing_credit_sales_from_collections": arch_20,
    "21_purchases_budget_from_cost_of_sales_and_inventory": arch_21,
    "22_cash_vs_credit_purchases_split_forecasting": arch_22,
    "23_creditors_payment_month_of_purchase_discount": arch_23,
    "24_creditors_payment_month_following_purchase": arch_24,
    "25_total_cash_to_creditors_3_month_schedule": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 10 Accounting: Budgeting Archetypes 01 to 25.

Covers:
- 01–10: Fundamental Budgeting Concepts & Master Budget Structure
- 11–20: Cash Budget Structure & Non-Cash Filter
- 21–25: Cash Inflows & Debtors' Collection Foundations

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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Purpose of budgeting: managerial tool for planning, coordinating, motivating, and controlling."""
    r = random.Random(seed)
    biz, owner, line = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The sole proprietor of **{biz}** ({owner}) is considering formalizing annual financial planning. "
        f"According to South African business management principles, what is the primary purpose and benefit of **budgeting**?"
    )

    options = [
        "Budgeting is an essential managerial tool used for forward planning, coordinating departmental activities, motivating staff toward achievable financial targets, and controlling actual performance against expectations.",
        "Budgeting is a mandatory legal filing submitted annually to the Companies and Intellectual Property Commission (CIPC) for sole traders.",
        "Budgeting guarantees that an enterprise will never experience a seasonal decline in consumer demand or cash deficits.",
        "Budgeting is an accounting technique used exclusively to calculate historical depreciation on shop fittings.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose and Benefits of Budgeting ({biz})**\n\n"
        f"- **Planning**: Forces management to anticipate future economic opportunities, costs, and cash constraints in quantitative terms.\n"
        f"- **Coordination**: Harmonizes individual departmental operations (e.g. sales targets match inventory purchasing capacity).\n"
        f"- **Motivation**: Establishes realistic, measurable financial benchmarks for employees and managers.\n"
        f"- **Control**: Enables variance analysis by systematically comparing actual outcomes against predetermined budgeted figures to implement corrective actions."
    )

    hints = make_hints(
        "A budget looks forward into the future rather than recording historical transactions.",
        "It serves multiple management functions: planning future goals, coordinating operations, and controlling deviations.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("01_purpose_of_budgeting_management_aid", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: The Master Budget concept: consolidation of operational and financial budgets."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When compiling the annual financial plan for **{biz}**, the accountant refers to the **Master Budget**. "
        f"Which statement correctly defines the Master Budget and its structural components?"
    )

    options = [
        "The Master Budget is a comprehensive consolidated financial blueprint that integrates all individual functional budgets, divided into Operating Budgets and Financial Budgets.",
        "The Master Budget consists solely of the bank statements from the previous financial year.",
        "The Master Budget is another name for the Cash Receipts Journal in a sole trader.",
        "The Master Budget includes only the capital budget for fixed asset acquisitions.",
    ]
    ans_idx = 0

    worked = (
        f"**The Master Budget Architecture ({biz})**\n\n"
        f"- **Definition**: The Master Budget is the overarching financial plan consolidating all sub-budgets of the enterprise for an upcoming period.\n"
        f"- **Division 1 — Operating Budgets**: Functional operational plans including the Sales Budget, Purchases/Production Budget, "
        f"and Operating Expenses Budget, culminating in the **Budgeted Income Statement**.\n"
        f"- **Division 2 — Financial Budgets**: Cash and capital plans including the Capital Budget, Financing Budget, and **Cash Budget**, "
        f"culminating in the **Budgeted Balance Sheet**."
    )

    hints = make_hints(
        "The Master Budget brings together all operational and financial sub-budgets into one master plan.",
        "It splits into two main pillars: Operating Budgets and Financial Budgets.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("02_master_budget_consolidation_concept", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Operating budgets: Sales budget, Purchases budget, Operating expenses budget."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Which combination of functional budgets belongs strictly under the category of **Operating Budgets** for **{biz}**?"
    )

    options = [
        "Sales Budget, Purchases Budget, and Operating Expenses Budget (culminating in the Budgeted Income Statement)",
        "Capital Budget, Cash Budget, and Budgeted Balance Sheet",
        "Bank Overdraft Budget, Debtors Collection Schedule, and Mortgage Repayment Budget",
        "Fixed Asset Register, Creditors Payment Schedule, and Owner's Drawings Budget",
    ]
    ans_idx = 0

    worked = (
        f"**Operating Budgets Classification ({biz})**\n\n"
        f"- **Operating Budgets** focus on daily trading and revenue-generating activities:\n"
        f"  1. **Sales Budget**: Forecast of sales volumes and turnover.\n"
        f"  2. **Purchases Budget**: Planned merchandise procurement to meet sales and inventory levels.\n"
        f"  3. **Operating Expenses Budget**: Planned overhead costs (salaries, rent, advertising, delivery costs).\n"
        f"- Together, these operating plans determine the operational trading profitability presented in the **Budgeted Income Statement**."
    )

    hints = make_hints(
        "Operating budgets relate to everyday revenue generation and operating overheads.",
        "Sales, purchases, and operating expenses form the core operating budgets.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("03_operating_budgets_sales_purchases_expenses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Financial budgets: Capital budget, Cash budget, Budgeted Balance Sheet."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The management of **{biz}** needs to assess its long-term solvency, liquidity reserves, and capital investments. "
        f"Which group of plans constitutes the **Financial Budgets**?"
    )

    options = [
        "Capital Budget, Financing Budget, Cash Budget, and Budgeted Balance Sheet",
        "Sales Budget, Operating Expenses Budget, and Cost of Sales Budget",
        "Trading Account Budget, Consumable Stores Budget, and Bad Debts Budget",
        "Wages Journal, Creditors Journal, and Petty Cash Budget",
    ]
    ans_idx = 0

    worked = (
        f"**Financial Budgets Framework ({biz})**\n\n"
        f"- **Financial Budgets** address the capital structure, cash flow timing, and financial position of the enterprise:\n"
        f"  1. **Capital Budget**: Long-term asset acquisitions (vehicles, premises, equipment).\n"
        f"  2. **Financing Budget**: Debt and equity sources to fund capital requirements.\n"
        f"  3. **Cash Budget**: Monthly projected cash inflows, outflows, and bank balances.\n"
        f"  4. **Budgeted Balance Sheet**: Projected financial position and solvency status at the end of the budget horizon."
    )

    hints = make_hints(
        "Financial budgets focus on cash liquidity, capital asset funding, and overall financial standing.",
        "Capital budget, Cash budget, and Budgeted Balance Sheet are financial budgets.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("04_financial_budgets_capital_cash_balance_sheet", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: The Sales Budget: projecting sales volume and revenue based on seasonal trends."""
    r = random.Random(seed)
    biz, owner, line = pick(r, BUSINESS_NAMES)
    base_sales = r.choice([150000, 200000, 250000])
    nov_inc = 20
    dec_inc = 50
    nov_sales = int(base_sales * (1 + nov_inc / 100))
    dec_sales = int(base_sales * (1 + dec_inc / 100))

    q_text = (
        f"**{biz}** ({line}) has average monthly sales of **{rand_fmt(base_sales)}**. "
        f"In its Sales Budget, management projects sales will increase by **{nov_inc}% in November** (Black Friday promotional campaigns) "
        f"and by **{dec_inc}% in December** (festive holiday peak season) compared to the base monthly sales. "
        f"What are the projected budgeted sales figures for November and December?"
    )

    options = [
        f"November: {rand_fmt(nov_sales)}; December: {rand_fmt(dec_sales)}",
        f"November: {rand_fmt(base_sales + 20000)}; December: {rand_fmt(base_sales + 50000)}",
        f"November: {rand_fmt(dec_sales)}; December: {rand_fmt(nov_sales)}",
        f"November: {rand_fmt(int(base_sales * 1.2))}; December: {rand_fmt(int(nov_sales * 1.5))}",
    ]
    ans_idx = 0

    worked = (
        f"**Sales Budget Projection ({biz})**\n\n"
        f"1. **Base Monthly Sales**: `{rand_fmt(base_sales)}`\n"
        f"2. **November Projection (+{nov_inc}%)**: `{rand_fmt(base_sales)} × 1,20 = {rand_fmt(nov_sales)}`.\n"
        f"3. **December Projection (+{dec_inc}%)**: `{rand_fmt(base_sales)} × 1,50 = {rand_fmt(dec_sales)}`.\n"
        f"4. **Managerial Implication**: Projecting seasonal sales peaks ensures the business orders adequate stock and schedules additional seasonal staff in advance."
    )

    hints = make_hints(
        "Apply the percentage increase to the base sales figure for each month separately.",
        "November is base × 1,20 and December is base × 1,50.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name="Projected Sales", budgeted_val=dec_sales, actual_val=nov_sales, is_revenue=True)
    return finish("05_sales_budget_projecting_revenue", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: The Capital Budget: planning long-term investments in fixed assets."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_cost = r.choice([180000, 240000, 320000])

    q_text = (
        f"The owner of **{biz}** plans to purchase a new delivery vehicle costing **{rand_fmt(asset_cost)}** during the upcoming financial year. "
        f"In which specific budget must this capital outlay be planned and evaluated prior to execution?"
    )

    options = [
        "The Capital Budget, which evaluates the acquisition, replacement, and financing of long-term tangible fixed assets.",
        "The Operating Expenses Budget, alongside stationery and cleaning supplies.",
        "The Purchases Budget, because it involves buying something for the business.",
        "The Sales Budget, because vehicles assist in delivering merchandise.",
    ]
    ans_idx = 0

    worked = (
        f"**The Capital Budget Function ({biz})**\n\n"
        f"- The **Capital Budget** governs long-term capital expenditure (fixed assets) requiring substantial capital commitments.\n"
        f"- Purchasing a delivery vehicle costing `{rand_fmt(asset_cost)}` represents an investment in a Non-Current Asset, not an everyday operational expense.\n"
        f"- Evaluating it in the Capital Budget ensures the business plans the timing of cash outflows and secures appropriate long-term financing."
    )

    hints = make_hints(
        "Long-term physical assets like vehicles and machinery are fixed capital items.",
        "Major fixed asset purchases are planned in the Capital Budget.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("06_capital_budget_fixed_asset_investments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: The Financing Budget: planning short-term overdrafts and long-term loans."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    deficit_val = r.choice([35000, 50000, 75000])

    q_text = (
        f"The draft Cash Budget of **{biz}** reveals an expected cash shortfall of **{rand_fmt(deficit_val)}** during the winter months. "
        f"How does management use the **Financing Budget** to address this projected shortfall in advance?"
    )

    options = [
        f"By pre-negotiating an approved temporary bank overdraft facility or arranging short-term credit lines with commercial banks to bridge the {rand_fmt(deficit_val)} shortfall without dishonouring payments.",
        f"By writing off the deficit as an irrecoverable bad debt in the General Ledger.",
        f"By instructing suppliers that their invoices will not be paid for 12 months.",
        f"By falsifying the sales budget figures to artificially remove the shortfall.",
    ]
    ans_idx = 0

    worked = (
        f"**Role of the Financing Budget ({biz})**\n\n"
        f"- The **Financing Budget** identifies when external funding is needed to support business liquidity.\n"
        f"- When a seasonal cash deficit of `{rand_fmt(deficit_val)}` is identified in advance, management can negotiate a temporary bank overdraft "
        f"or arrange a short-term bank facility at competitive interest rates, avoiding penalties and damaged credit reputations."
    )

    hints = make_hints(
        "When cash outflows exceed cash inflows, where does the business turn for short-term bridging finance?",
        "A pre-negotiated bank overdraft facility covers projected temporary cash shortfalls.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="July", payments_amt=150000, receipts_amt=150000 - deficit_val)
    return finish("07_financing_budget_funding_shortfalls", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Budgeted Income Statement: projecting gross and net profit over upcoming budget periods."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    proj_sales = r.choice([600000, 750000, 900000])
    proj_cos = int(proj_sales * 0.6)
    proj_gp = proj_sales - proj_cos
    proj_exp = r.choice([140000, 160000, 180000])
    proj_net_profit = proj_gp - proj_exp

    q_text = (
        f"**{biz}** is compiling its **Budgeted Income Statement** for the first half of the year:\n"
        f"- Budgeted Sales: **{rand_fmt(proj_sales)}**\n"
        f"- Budgeted Cost of Sales: **{rand_fmt(proj_cos)}**\n"
        f"- Budgeted Operating Expenses: **{rand_fmt(proj_exp)}**\n"
        f"Calculate the **Budgeted Gross Profit** and the **Budgeted Net Profit** for this period."
    )

    options = [
        f"Budgeted Gross Profit is {rand_fmt(proj_gp)}; Budgeted Net Profit is {rand_fmt(proj_net_profit)}",
        f"Budgeted Gross Profit is {rand_fmt(proj_sales)}; Budgeted Net Profit is {rand_fmt(proj_net_profit)}",
        f"Budgeted Gross Profit is {rand_fmt(proj_gp)}; Budgeted Net Profit is {rand_fmt(proj_gp)}",
        f"Budgeted Gross Profit is {rand_fmt(proj_cos)}; Budgeted Net Profit is {rand_fmt(proj_sales - proj_exp)}",
    ]
    ans_idx = 0

    worked = (
        f"**Budgeted Income Statement Compilation ({biz})**\n\n"
        f"1. **Budgeted Gross Profit**: `Budgeted Sales ({rand_fmt(proj_sales)}) - Budgeted Cost of Sales ({rand_fmt(proj_cos)}) = {rand_fmt(proj_gp)}`.\n"
        f"2. **Budgeted Net Profit**: `Gross Profit ({rand_fmt(proj_gp)}) - Operating Expenses ({rand_fmt(proj_exp)}) = {rand_fmt(proj_net_profit)}`.\n"
        f"3. **Accrual Basis**: The Budgeted Income Statement operates on the **accrual principle**, including credit sales and expenses incurred regardless of cash settlement."
    )

    hints = make_hints(
        "Subtract Cost of Sales from Sales to find Gross Profit, then subtract Operating Expenses to find Net Profit.",
        "Gross Profit = Sales - Cost of Sales; Net Profit = Gross Profit - Operating Expenses.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name="Net Profit", budgeted_val=proj_net_profit, actual_val=int(proj_net_profit * 0.9), is_revenue=True)
    return finish("08_budgeted_income_statement_profit_projection", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Budgeted Balance Sheet: projecting financial position, solvency, and liquidity at end of budget period."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"What is the strategic purpose of drafting a **Budgeted Balance Sheet** at the end of the budget planning process for **{biz}**?"
    )

    options = [
        "To project the financial standing, capital structure, solvency, and working capital of the enterprise at the end of the budget period if all operational and cash plans materialize as expected.",
        "To determine how much cash the owner can withdraw immediately from the bank account today.",
        "To record actual source documents from past credit transactions.",
        "To replace the need for maintaining a General Ledger during the year.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of the Budgeted Balance Sheet ({biz})**\n\n"
        f"- The **Budgeted Balance Sheet** synthesizes the outcomes of all functional budgets into an end-of-period financial picture.\n"
        f"- It enables management to evaluate:\n"
        f"  * **Solvency**: Will Total Assets comfortably exceed Total Liabilities?\n"
        f"  * **Liquidity**: Will Net Working Capital (Current Assets - Current Liabilities) remain healthy?\n"
        f"  * **Gearing**: Will long-term debt levels remain prudent relative to Owner's Equity?"
    )

    hints = make_hints(
        "The Balance Sheet shows assets, liabilities, and owner's equity at a point in time.",
        "A Budgeted Balance Sheet projects this financial health into the future.",
        worked,
    )

    d_spec = build_master_budget_hierarchy_svg(r)
    return finish("09_budgeted_balance_sheet_projected_position", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Distinguishing Cash Budget from Budgeted Income Statement."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The bookkeeper of **{biz}** must explain the difference between the **Cash Budget** and the **Budgeted Income Statement** "
        f"to the owner. Which statement provides the precise accounting distinction?"
    )

    options = [
        "The Cash Budget records only projected physical cash inflows and outflows on a cash flow basis, whereas the Budgeted Income Statement records projected income earned and expenses incurred on the accrual basis (including credit transactions and non-cash items).",
        "The Cash Budget includes depreciation and bad debts, while the Budgeted Income Statement excludes them.",
        "The Cash Budget projects annual gross profit, while the Budgeted Income Statement tracks the bank overdraft.",
        "There is no difference; they are two terms for the same accounting statement.",
    ]
    ans_idx = 0

    worked = (
        f"**Cash Budget vs Budgeted Income Statement Comparison ({biz})**\n\n"
        f"| Feature | Cash Budget | Budgeted Income Statement |\n"
        f"| :--- | :--- | :--- |\n"
        f"| **Accounting Basis** | **Cash Flow Basis** (Cash movements only) | **Accrual Basis** (Incurred & earned) |\n"
        f"| **Non-Cash Items** | **STRICTLY EXCLUDED** (Depreciation, Bad Debts) | **INCLUDED** (Matched against revenues) |\n"
        f"| **Credit Sales** | Only recorded when cash is collected from debtors | Full credit sales included immediately |\n"
        f"| **Capital Items** | Cash purchase of fixed assets included | Only depreciation of fixed assets included |\n"
        f"| **Final Output** | **Expected Closing Bank Balance** | **Budgeted Net Profit or Loss** |"
    )

    hints = make_hints(
        "Cash Budget = actual cash movements; Income Statement = profitability on accrual basis.",
        "Non-cash expenses like depreciation appear in the Income Statement, but NEVER in the Cash Budget.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("10_cash_budget_vs_budgeted_income_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: The Cash Budget 3-part structure: Expected Cash Receipts, Expected Cash Payments, Cash Surplus/Deficit & Bank Balances."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"Which sequence correctly identifies the **three sequential sections** in the standard architecture of a monthly **Cash Budget** for **{biz}**?"
    )

    options = [
        "1. Expected Cash Receipts -> 2. Expected Cash Payments -> 3. Cash Surplus/Deficit and Bank Balances (Opening + Surplus/Deficit = Closing)",
        "1. Sales Revenue -> 2. Cost of Sales -> 3. Gross Profit",
        "1. Non-Current Assets -> 2. Current Assets -> 3. Owner's Equity and Liabilities",
        "1. Debtors Ledger -> 2. Creditors Ledger -> 3. General Ledger",
    ]
    ans_idx = 0

    worked = (
        f"**Standard 3-Part Cash Budget Architecture ({biz} — {month})**\n\n"
        f"1. **Section 1: Expected Cash Receipts**: Itemizes all anticipated cash inflows (cash sales, collections from debtors, rent income, capital contributions).\n"
        f"2. **Section 2: Expected Cash Payments**: Itemizes all anticipated cash disbursements (payments to creditors, cash purchases, wages, rent, loan installments, drawings).\n"
        f"3. **Section 3: Net Cash Position & Bank Balances**:\n"
        f"   - `Net Cash Surplus or Deficit = Total Receipts - Total Payments`\n"
        f"   - `Closing Bank Balance = Opening Bank Balance + Net Cash Surplus (or - Deficit)`."
    )

    hints = make_hints(
        "Think of the structure: cash in, cash out, and net cash plus bank balance.",
        "1. Receipts, 2. Payments, 3. Surplus/Deficit and Bank balance.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month)
    return finish("11_cash_budget_three_part_architecture", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Non-cash expenses filter: why Depreciation is strictly excluded from the Cash Budget."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    dep_val = r.choice([15000, 22000, 30000])

    q_text = (
        f"In preparing the monthly Cash Budget for **{biz}**, the bookkeeper notices that annual depreciation on delivery vehicles "
        f"is estimated at **{rand_fmt(dep_val)}**. Why must depreciation be **strictly excluded** from the Cash Budget?"
    )

    options = [
        "Depreciation is an internal non-cash accounting allocation of asset cost that does not involve any actual inflow or outflow of physical or electronic cash.",
        "Depreciation is only excluded if the business makes an operating loss.",
        "Depreciation is excluded because it is paid directly by SARS.",
        "Depreciation is included under cash receipts because it increases capital.",
    ]
    ans_idx = 0

    worked = (
        f"**Non-Cash Filter: Depreciation Exclusion ({biz})**\n\n"
        f"- The Cash Budget tracks strictly the **movement of liquid funds** through the business bank account and cash float.\n"
        f"- **Depreciation** `{rand_fmt(dep_val)}` is a book-entry expense debiting Depreciation and crediting Accumulated Depreciation.\n"
        f"- Because no cash cheque, EFT, or bank transfer is paid to anyone when depreciation is recorded, "
        f"including it in the Cash Budget would artificially distort cash outflows and lead to inaccurate bank overdraft predictions."
    )

    hints = make_hints(
        "Does writing off depreciation involve writing a cheque or making an EFT payment to a bank?",
        "No money leaves the business when depreciation is recorded, so it is completely excluded from Cash Budgets.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("12_non_cash_filter_depreciation_exclusion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Non-cash expenses filter: why Bad Debts written off are strictly excluded from the Cash Budget."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    bad_val = r.choice([3500, 4800, 6000])

    q_text = (
        f"**{biz}** anticipates that approximately **{rand_fmt(bad_val)}** of credit sales will become uncollectible "
        f"and will be written off as Bad Debts during the budget period. "
        f"How must this estimated bad debt expense be treated in the **Cash Budget**?"
    )

    options = [
        "It is excluded from cash payments because writing off a debt is a non-cash accounting entry; its effect is recognized only by reducing the cash collected from debtors in the Debtors' Collection Schedule.",
        f"It is entered under Cash Payments as an operating cash disbursement of {rand_fmt(bad_val)} paid to settle customer arrears.",
        f"It is entered under Cash Receipts as a bank loan repayment of {rand_fmt(bad_val)} received from defaulting credit customers.",
        "It is added directly to the commercial bank overdraft facility limit in the monthly financing section of the Cash Budget.",
    ]
    ans_idx = 0

    worked = (
        f"**Non-Cash Filter: Bad Debts Exclusion ({biz})**\n\n"
        f"- Writing off bad debts (`{rand_fmt(bad_val)}`) represents an accounting loss, NOT a cash payment.\n"
        f"- The business does not pay out any cash when an account is deemed uncollectible.\n"
        f"- **How it affects budgeting**: Bad debts are accounted for in the **Debtors' Collection Schedule** by simply NOT collecting that percentage (e.g. 2% or 3%) "
        f"as cash inflows. It is NEVER recorded as an outflow in the Cash Payments section."
    )

    hints = make_hints(
        "Does a business pay money when a customer defaults on their account?",
        "Bad debt write-offs involve no cash payout; they simply reduce expected debtor collections.",
        worked,
    )

    d_spec = build_debtors_collection_schedule_svg(r, month_name="Credit Sales", credit_sales=bad_val * 25)
    return finish("13_non_cash_filter_bad_debts_exclusion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Non-cash expenses filter: why Discount Allowed and Discount Received are excluded from Cash Budgets."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    disc_val = r.choice([1200, 2400, 3500])

    q_text = (
        f"Why are **Discount Allowed** (granted to early-paying debtors) and **Discount Received** (granted by early-paid creditors) "
        f"**excluded as separate line items** in the Cash Budget of **{biz}**?"
    )

    options = [
        "They are non-cash price reductions; cash budgets reflect only the actual net cash received from debtors or net cash paid to creditors.",
        "They are only included if the discount exceeds 10%.",
        "They are classified as balance sheet items and therefore transferred directly to Capital.",
        "They are excluded because the South African Reserve Bank prohibits discounts in budgeting.",
    ]
    ans_idx = 0

    worked = (
        f"**Discount Filter in Cash Budgets ({biz})**\n\n"
        f"- A discount is an incentive deduction, not a separate cash flow.\n"
        f"- For example, if a debtor owes R1 000 and is granted a 5% discount (R50), the business receives **R950 cash**.\n"
        f"- In the Cash Budget, only the **net cash of R950** is entered under Cash Receipts from Debtors.\n"
        f"- The R50 discount allowed is an accounting expense in the Income Statement, but is NEVER shown as a cash outflow in the Cash Budget."
    )

    hints = make_hints(
        "Does cash change hands for the discount portion itself?",
        "Only the actual net cash collected or paid is recorded in the Cash Budget.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("14_non_cash_filter_discount_allowed_received_exclusion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Non-cash adjustments filter: why trading stock deficit and book write-downs are excluded from Cash Budgets."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    loss_val = r.choice([4000, 6500, 8000])

    q_text = (
        f"At financial year-end, **{biz}** estimates a potential inventory shrinkage/deficit of **{rand_fmt(loss_val)}**. "
        f"Should this estimated stock shrinkage be included in the Cash Budget for the upcoming period?"
    )

    options = [
        "No, because stock shrinkage/deficit is an internal physical loss and book-value adjustment that involves zero cash movement.",
        f"Yes, as a cash payment under Operating Expenses of {rand_fmt(loss_val)}.",
        f"Yes, as a cash receipt under Other Incomes of {rand_fmt(loss_val)}.",
        "Yes, as a financing item under bank overdraft repayments.",
    ]
    ans_idx = 0

    worked = (
        f"**Inventory Deficit and Cash Filter ({biz})**\n\n"
        f"- Trading stock deficits and inventory write-downs are non-cash accounting adjustments.\n"
        f"- The cash was already disbursed when the stock was originally purchased.\n"
        f"- Recognizing a shrinkage loss of `{rand_fmt(loss_val)}` does not require paying cash to anyone, so it must be **omitted from the Cash Budget**."
    )

    hints = make_hints(
        "Is cash paid out when stock is found to be missing during a count?",
        "Internal inventory losses do not trigger cash movements, so they are excluded from Cash Budgets.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("15_non_cash_filter_stock_deficit_writedown_exclusion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Identifying cash transactions: cash sales, debtors collections, cash stock purchases, cash expenses."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Review the following transactions contemplated by **{biz}**:\n"
        f"1. Cash sales of merchandise\n"
        f"2. Depreciation provided on machinery\n"
        f"3. Cash collected from credit customers (debtors)\n"
        f"4. Writing off an irrecoverable debt\n"
        f"5. Monthly rent paid by electronic funds transfer (EFT)\n"
        f"Which transactions must be **included** in the Cash Budget?"
    )

    options = [
        "Transactions 1, 3, and 5 only (actual cash inflows and outflows)",
        "Transactions 1, 2, 3, 4, and 5 (all transactions)",
        "Transactions 2 and 4 only (non-cash accounting adjustments)",
        "Transaction 1 only (cash sales)",
    ]
    ans_idx = 0

    worked = (
        f"**Cash Budget Transactions Filter ({biz})**\n\n"
        f"- **1. Cash sales**: **INCLUDED** (Cash Receipt / Inflow)\n"
        f"- **2. Depreciation**: **EXCLUDED** (Non-cash accounting entry)\n"
        f"- **3. Cash from debtors**: **INCLUDED** (Cash Receipt / Inflow)\n"
        f"- **4. Bad debts written off**: **EXCLUDED** (Non-cash accounting entry)\n"
        f"- **5. Rent paid by EFT**: **INCLUDED** (Cash Payment / Outflow)\n"
        f"- Therefore, only transactions **1, 3, and 5** involve actual cash movement."
    )

    hints = make_hints(
        "Identify which transactions cause money to enter or leave the business bank account or cash float.",
        "Cash sales, debtor collections, and rent payments involve cash; depreciation and bad debts do not.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r)
    return finish("16_cash_transactions_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Capital transactions in Cash Budget: owner capital injection, purchase of fixed assets, loans received."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cap_inj = r.choice([50000, 80000, 100000])
    veh_cost = r.choice([120000, 160000, 200000])

    q_text = (
        f"In May, the owner of **{biz}** ({owner}) will deposit **{rand_fmt(cap_inj)}** cash into the business bank account "
        f"as an additional capital contribution. In June, the business will pay **{rand_fmt(veh_cost)}** by EFT to purchase a delivery van. "
        f"How are these two capital transactions disclosed in the Cash Budget?"
    )

    options = [
        f"May: Cash Receipt (Inflow) of {rand_fmt(cap_inj)} under Capital; June: Cash Payment (Outflow) of {rand_fmt(veh_cost)} under Purchase of Vehicle",
        f"Both transactions are excluded from the Cash Budget because they are Balance Sheet capital items.",
        f"May: Cash Payment of {rand_fmt(cap_inj)}; June: Cash Receipt of {rand_fmt(veh_cost)}.",
        f"May: Cash Receipt of {rand_fmt(cap_inj)}; June: Only the monthly depreciation on the vehicle is entered.",
    ]
    ans_idx = 0

    worked = (
        f"**Capital Transactions in Cash Budgets ({biz})**\n\n"
        f"- Unlike the Income Statement (which excludes capital transactions), the **Cash Budget records ALL cash movements**, including capital transactions.\n"
        f"  * **May**: Owner depositing `{rand_fmt(cap_inj)}` is an actual liquid inflow -> **Cash Receipts**.\n"
        f"  * **June**: Paying `{rand_fmt(veh_cost)}` for a vehicle is an actual liquid disbursement -> **Cash Payments**."
    )

    hints = make_hints(
        "Even though these are balance sheet capital items, does actual cash move in and out of the bank account?",
        "Yes, cash received for capital is a receipt; cash paid for vehicles is a payment.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name="May/June", receipts_amt=cap_inj, payments_amt=veh_cost)
    return finish("17_capital_transactions_in_cash_budget", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Financing items in Cash Budget: loan repayment installments vs interest paid."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    principal_rep = r.choice([4000, 6000, 8000])
    interest_pay = r.choice([1500, 2200, 3100])
    tot_outflow = principal_rep + interest_pay

    q_text = (
        f"**{biz}** pays a monthly commercial loan installment to Standard Bank comprising **{rand_fmt(principal_rep)}** "
        f"principal reduction and **{rand_fmt(interest_pay)}** interest on loan. "
        f"What is the total cash outflow recorded in the monthly Cash Payments section of the Cash Budget for this loan?"
    )

    options = [
        f"Total cash payment of {rand_fmt(tot_outflow)} (Repayment of Loan {rand_fmt(principal_rep)} + Interest on Loan {rand_fmt(interest_pay)})",
        f"Only the interest of {rand_fmt(interest_pay)} is included, because principal is a liability reduction.",
        f"Only the principal repayment of {rand_fmt(principal_rep)} is included.",
        f"Neither is included, because loans are classified under financing budgets.",
    ]
    ans_idx = 0

    worked = (
        f"**Loan Servicing in the Cash Budget ({biz})**\n\n"
        f"- The Cash Budget measures the total actual cash disbursed to the lender each month.\n"
        f"- Both the **capital repayment** (`{rand_fmt(principal_rep)}`) and the **finance interest** (`{rand_fmt(interest_pay)}`) "
        f"require physical cash outflow from the business bank account.\n"
        f"- Total Cash Outflow: `{rand_fmt(principal_rep)} + {rand_fmt(interest_pay)} = {rand_fmt(tot_outflow)}`."
    )

    hints = make_hints(
        "How much total money actually leaves the bank account to pay the bank each month?",
        "Add the principal reduction and the interest payment together.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, payments_amt=tot_outflow)
    return finish("18_financing_cash_budget_principal_vs_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Owner cash drawings: included as cash payment in Cash Budget."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cash_drawings = r.choice([5000, 7500, 10000, 12000])

    q_text = (
        f"The sole proprietor of **{biz}** ({owner}) plans to withdraw **{rand_fmt(cash_drawings)}** cash each month "
        f"for personal household living expenses. How is this planned transaction treated in the **Cash Budget** versus the **Income Statement**?"
    )

    options = [
        f"Included as a Cash Payment of {rand_fmt(cash_drawings)} in the Cash Budget; completely excluded from the Income Statement (as drawings is not an operating business expense).",
        f"Included as an operating expense in both the Cash Budget and the Income Statement.",
        f"Excluded from both statements because owners cannot trade with themselves.",
        f"Included as a cash receipt in the Cash Budget because it reduces capital.",
    ]
    ans_idx = 0

    worked = (
        f"**Drawings Treatment: Cash Budget vs Income Statement ({biz})**\n\n"
        f"- **Cash Budget**: Withdrawing cash causes an actual outflow of funds from the business bank account. "
        f"Therefore, it MUST be recorded under **Cash Payments** as `Drawings: {rand_fmt(cash_drawings)}`.\n"
        f"- **Income Statement**: Drawings is an equity withdrawal by the owner and NOT an operating business expense incurred to generate revenue. "
        f"Therefore, it is NEVER shown in the Income Statement."
    )

    hints = make_hints(
        "Does cash leave the business bank account when the owner withdraws living expenses?",
        "Yes, so it is a cash payment in the Cash Budget, but not an operating expense in the Income Statement.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, payments_amt=cash_drawings)
    return finish("19_owner_cash_drawings_in_cash_budget", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Tax payments in Cash Budget: monthly/bi-monthly VAT settlement paid to SARS, annual income tax."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    vat_amt = r.choice([14500, 18200, 24600, 31000])
    month = pick(r, ["April", "June", "August", "October"])

    q_text = (
        f"**{biz}** is a registered VAT vendor submitting returns on the bi-monthly Category B cycle. "
        f"In **{month}**, the business must settle its net VAT liability of **{rand_fmt(vat_amt)}** to SARS via eFiling. "
        f"How is this payment recorded in the Cash Budget?"
    )

    options = [
        f"As a Cash Payment of {rand_fmt(vat_amt)} in {month} under the line item 'Payment to SARS (VAT)'.",
        f"As a reduction of Sales Revenue in the {month} sales budget.",
        f"As a non-cash adjustment excluded from the cash budget.",
        f"As a Cash Receipt from SARS of {rand_fmt(vat_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT Settlement in the Cash Budget ({biz})**\n\n"
        f"- Paying SARS represents an actual cash outflow from the business bank account via electronic funds transfer (EFT).\n"
        f"- In the Cash Budget, it appears in the specific payment month ({month}) under **Cash Payments** as `Payment to SARS (VAT): {rand_fmt(vat_amt)}`.\n"
        f"- Timely budgeting for tax prevents costly 10% statutory late-payment penalties from SARS."
    )

    hints = make_hints(
        "When VAT is settled with SARS, does money leave the business bank account?",
        "Yes, it is entered as a cash payment in the month it is due to be paid.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, payments_amt=vat_amt)
    return finish("20_tax_payments_in_cash_budget", q_text, options, ans_idx, worked, hints, d_spec)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Credit sales vs Cash sales ratio: calculating cash sales portion (e.g. 40% cash, 60% credit)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    total_sales = r.choice([120000, 180000, 240000, 300000])
    cash_pct = r.choice([30, 40, 50])
    credit_pct = 100 - cash_pct
    cash_sales = int(total_sales * (cash_pct / 100))
    credit_sales = int(total_sales * (credit_pct / 100))

    q_text = (
        f"**{biz}** projects total sales of **{rand_fmt(total_sales)}** for {month}. "
        f"Past trading history indicates that **{pct_fmt(cash_pct)} of sales are for cash** and the remaining **{pct_fmt(credit_pct)} are on credit**. "
        f"How much will be entered directly as **Cash Sales** under Cash Receipts in the {month} Cash Budget?"
    )

    options = [
        f"Cash Sales of {rand_fmt(cash_sales)} ({pct_fmt(cash_pct)} of {rand_fmt(total_sales)})",
        f"Total sales of {rand_fmt(total_sales)}",
        f"Credit sales of {rand_fmt(credit_sales)}",
        f"Cash Sales of {rand_fmt(cash_sales // 2)}",
    ]
    ans_idx = 0

    worked = (
        f"**Cash vs Credit Sales Split ({biz} — {month})**\n\n"
        f"1. **Total Projected Sales**: `{rand_fmt(total_sales)}`\n"
        f"2. **Cash Sales Ratio ({pct_fmt(cash_pct)})**: `{rand_fmt(total_sales)} × {cash_pct}% = {rand_fmt(cash_sales)}`.\n"
        f"   - This amount is received immediately in cash during {month} and is entered under **Cash Receipts**.\n"
        f"3. **Credit Sales Ratio ({pct_fmt(credit_pct)})**: `{rand_fmt(total_sales)} × {credit_pct}% = {rand_fmt(credit_sales)}`.\n"
        f"   - This amount will be collected over subsequent months according to the Debtors' Collection Schedule."
    )

    hints = make_hints(
        "Multiply the total sales by the cash percentage to find the cash sales received in the current month.",
        "Cash sales = Total sales × Cash sales %.",
        worked,
    )

    d_spec = build_cash_budget_flow_svg(r, month_name=month, receipts_amt=cash_sales)
    return finish("21_credit_sales_vs_cash_sales_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Markup calculation to determine sales from cost of sales in budget projections."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = pick(r, MONTHS_SEQUENCE)
    cos = r.choice([100000, 150000, 200000, 250000])
    markup = r.choice([50, 60, 75, 100])
    gp = int(cos * (markup / 100))
    sales = cos + gp

    q_text = (
        f"In preparing the operating budgets for {month}, the manager of **{biz}** projects Cost of Sales of **{rand_fmt(cos)}**. "
        f"The business maintains a constant profit mark-up of **{pct_fmt(markup)} on cost**. "
        f"What is the projected **Total Sales** figure for {month} in the Sales Budget?"
    )

    options = [
        f"Total Sales is {rand_fmt(sales)}",
        f"Total Sales is {rand_fmt(cos + markup * 1000)}",
        f"Total Sales is {rand_fmt(cos)}",
        f"Total Sales is {rand_fmt(sales + cos)}",
    ]
    ans_idx = 0

    worked = (
        f"**Mark-up Sales Projection ({biz} — {month})**\n\n"
        f"1. **Cost of Sales**: `{rand_fmt(cos)}`\n"
        f"2. **Gross Profit Mark-up ({pct_fmt(markup)})**: `{rand_fmt(cos)} × {markup}% = {rand_fmt(gp)}`.\n"
        f"3. **Projected Sales**: `Cost of Sales ({rand_fmt(cos)}) + Mark-up ({rand_fmt(gp)}) = {rand_fmt(sales)}`\n"
        f"   (or `{rand_fmt(cos)} × {(100 + markup)}/100 = {rand_fmt(sales)}`)."
    )

    hints = make_hints(
        "Mark-up is calculated on Cost of Sales: Gross Profit = Cost of Sales × Mark-up %.",
        "Sales = Cost of Sales + Gross Profit.",
        worked,
    )

    d_spec = build_budget_variance_waterfall_svg(r, item_name="Projected Turnover", budgeted_val=sales, actual_val=int(sales * 0.95), is_revenue=True)
    return finish("22_markup_percentage_sales_projection", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Debtors' Collection Schedule mechanics: collection percentages over 30, 60, and 90 days."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    month = "September"
    credit_sales = r.choice([80000, 100000, 120000])
    pct_m0 = 40
    pct_m1 = 50
    pct_m2 = 8
    pct_bad = 2

    m1_collected = int(credit_sales * (pct_m1 / 100))

    q_text = (
        f"**{biz}** had Credit Sales of **{rand_fmt(credit_sales)}** in {month}. "
        f"Debtors settle their accounts according to the following trend:\n"
        f"- {pct_m0}% collected in the month of sale (September)\n"
        f"- {pct_m1}% collected in the month following the sale (October, 30 days)\n"
        f"- {pct_m2}% collected in the second month following the sale (November, 60 days)\n"
        f"- {pct_bad}% written off as irrecoverable bad debts\n"
        f"How much cash will be collected in **October** from September credit sales?"
    )

    options = [
        f"October collections: {rand_fmt(m1_collected)} ({pct_m1}% of {rand_fmt(credit_sales)})",
        f"October collections: {rand_fmt(credit_sales)}",
        f"October collections: {rand_fmt(int(credit_sales * (pct_m0 / 100)))}",
        f"October collections: {rand_fmt(int(credit_sales * 0.98))}",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors' Collection Timing ({biz})**\n\n"
        f"1. **Credit Sales in September**: `{rand_fmt(credit_sales)}`\n"
        f"2. **Collection in October (Month following sale = 30 days)**:\n"
        f"   - Percentage due: `{pct_m1}%`\n"
        f"   - October Cash Receipt: `{rand_fmt(credit_sales)} × {pct_m1}% = {rand_fmt(m1_collected)}`."
    )

    hints = make_hints(
        "Look at the percentage collected in the month following the sale (October).",
        "Multiply September credit sales by the October collection percentage.",
        worked,
    )

    d_spec = build_debtors_collection_schedule_svg(r, month_name=month, credit_sales=credit_sales)
    return finish("23_debtors_collection_schedule_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Debtors' settlement discount: calculating discount allowed for prompt payment."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    credit_sales = r.choice([100000, 150000, 200000])
    pct_m0 = 30
    disc_pct = 5

    m0_gross = int(credit_sales * (pct_m0 / 100))
    disc_amt = int(m0_gross * (disc_pct / 100))
    net_cash = m0_gross - disc_amt

    q_text = (
        f"Credit Sales for **{biz}** in March total **{rand_fmt(credit_sales)}**. "
        f"According to the Debtors' Collection Policy, **{pct_m0}% of debtors pay in the month of sale (March)** "
        f"to qualify for a **{disc_pct}% prompt settlement discount**. "
        f"What is the actual **net cash collected** from these debtors in March?"
    )

    options = [
        f"Net cash collected is {rand_fmt(net_cash)} (Gross {rand_fmt(m0_gross)} less {disc_pct}% discount {rand_fmt(disc_amt)})",
        f"Net cash collected is {rand_fmt(m0_gross)} (no discount deduction in cash budgets)",
        f"Net cash collected is {rand_fmt(credit_sales - disc_amt)}",
        f"Net cash collected is {rand_fmt(disc_amt)}",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors' Settlement Discount Calculation ({biz})**\n\n"
        f"1. **Gross Debtors Due in March ({pct_m0}%)**: `{rand_fmt(credit_sales)} × {pct_m0}% = {rand_fmt(m0_gross)}`.\n"
        f"2. **Settlement Discount ({disc_pct}%)**: `{rand_fmt(m0_gross)} × {disc_pct}% = {rand_fmt(disc_amt)}`.\n"
        f"3. **Net Cash Inflow in Cash Budget**: `{rand_fmt(m0_gross)} - {rand_fmt(disc_amt)} = {rand_fmt(net_cash)}`\n"
        f"   (or `{rand_fmt(m0_gross)} × 95% = {rand_fmt(net_cash)}`)."
    )

    hints = make_hints(
        "Calculate the gross amount paying in the current month, then subtract the 5% settlement discount.",
        "Evaluate Net cash received carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_debtors_collection_schedule_svg(r, month_name="March", credit_sales=credit_sales, pct_m0=pct_m0, discount_pct=disc_pct)
    return finish("24_debtors_settlement_discount_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Factoring in uncollectible credit sales (bad debts percentage allowance)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    credit_sales = r.choice([150000, 200000, 250000])
    bad_pct = r.choice([2, 3, 4])
    bad_val = int(credit_sales * (bad_pct / 100))
    collectible_sales = credit_sales - bad_val

    q_text = (
        f"**{biz}** projects total Credit Sales of **{rand_fmt(credit_sales)}**. "
        f"Management estimates from historical loss patterns that **{pct_fmt(bad_pct)} of credit sales will become bad debts** "
        f"and will never be collected. What is the maximum total cash that can be collected across all future collection months?"
    )

    options = [
        f"Maximum collectible cash is {rand_fmt(collectible_sales)} (Total {rand_fmt(credit_sales)} less bad debts {rand_fmt(bad_val)})",
        f"Maximum collectible cash is {rand_fmt(credit_sales)}",
        f"Maximum collectible cash is {rand_fmt(bad_val)}",
        f"Maximum collectible cash is {rand_fmt(credit_sales + bad_val)}",
    ]
    ans_idx = 0

    worked = (
        f"**Uncollectible Credit Sales Allowance ({biz})**\n\n"
        f"1. **Total Credit Sales**: `{rand_fmt(credit_sales)}`\n"
        f"2. **Bad Debts Allowance ({pct_fmt(bad_pct)})**: `{rand_fmt(credit_sales)} × {bad_pct}% = {rand_fmt(bad_val)}`.\n"
        f"3. **Maximum Collectible Cash**: `{rand_fmt(credit_sales)} - {rand_fmt(bad_val)} = {rand_fmt(collectible_sales)}`.\n"
        f"4. **Budgeting Rule**: Uncollectible debts are never received as cash and are therefore excluded from total expected cash collections."
    )

    hints = make_hints(
        "Subtract the bad debts percentage from 100% to find the percentage of sales that will actually yield cash.",
        "Collectible cash = Credit sales - Bad debts allowance.",
        worked,
    )

    d_spec = build_debtors_collection_schedule_svg(r, month_name="Credit Sales", credit_sales=credit_sales, pct_bad=bad_pct)
    return finish("25_bad_debts_allowance_in_debtors_budget", q_text, options, ans_idx, worked, hints, d_spec)


BUILDERS_01_25: Dict[str, Any] = {
    "01_purpose_of_budgeting_management_aid": arch_01,
    "02_master_budget_consolidation_concept": arch_02,
    "03_operating_budgets_sales_purchases_expenses": arch_03,
    "04_financial_budgets_capital_cash_balance_sheet": arch_04,
    "05_sales_budget_projecting_revenue": arch_05,
    "06_capital_budget_fixed_asset_investments": arch_06,
    "07_financing_budget_funding_shortfalls": arch_07,
    "08_budgeted_income_statement_profit_projection": arch_08,
    "09_budgeted_balance_sheet_projected_position": arch_09,
    "10_cash_budget_vs_budgeted_income_statement": arch_10,
    "11_cash_budget_three_part_architecture": arch_11,
    "12_non_cash_filter_depreciation_exclusion": arch_12,
    "13_non_cash_filter_bad_debts_exclusion": arch_13,
    "14_non_cash_filter_discount_allowed_received_exclusion": arch_14,
    "15_non_cash_filter_stock_deficit_writedown_exclusion": arch_15,
    "16_cash_transactions_classification": arch_16,
    "17_capital_transactions_in_cash_budget": arch_17,
    "18_financing_cash_budget_principal_vs_interest": arch_18,
    "19_owner_cash_drawings_in_cash_budget": arch_19,
    "20_tax_payments_in_cash_budget": arch_20,
    "21_credit_sales_vs_cash_sales_ratio": arch_21,
    "22_markup_percentage_sales_projection": arch_22,
    "23_debtors_collection_schedule_mechanics": arch_23,
    "24_debtors_settlement_discount_calculation": arch_24,
    "25_bad_debts_allowance_in_debtors_budget": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

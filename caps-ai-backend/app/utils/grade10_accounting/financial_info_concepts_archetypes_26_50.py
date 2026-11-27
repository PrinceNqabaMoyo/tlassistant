"""Financial Information and GAAP - Grade 10 Accounting Term 1
Archetypes 26 to 50:
26-35: Classification of Accounting Elements (Assets, Liabilities, OE, Capital vs Operating)
36-42: Users of Financial Information and Specific Informational Needs
43-50: Qualitative Characteristics and GAAP Synthesis

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R380 000)
- Detailed scenario analyses and qualitative frameworks
- Zero synthetic shims.
"""

from __future__ import annotations
import random
from typing import Dict, Any, List, Callable

from app.utils.grade10_accounting.financial_info_concepts_common import (
    T,
    pick,
    finish,
    rand_fmt,
    BUSINESS_NAMES,
    OWNER_NAMES,
    liquidity_ladder_svg,
    financial_stakeholders_svg,
    qualitative_characteristics_pyramid_svg,
    accounting_equation_scale_svg,
)


# ----------------------------------------------------------------------------
# 26. Classification: Non-Current vs Current Assets
# ----------------------------------------------------------------------------
S26 = "26_classification_non_current_vs_current_assets"


def builder_26(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    asset_pair = pick(r, [
        ("Delivery vehicle used for transporting merchandise", "Non-current Asset", "Trading stock held in the storeroom for immediate resale", "Current Asset"),
        ("Store shelving and display counters", "Non-current Asset", "Cash float in the cash register drawers", "Current Asset"),
        ("Commercial land and shop buildings", "Non-current Asset", "Debtors Control (amounts owed by 30-day credit customers)", "Current Asset"),
    ])
    
    spec = liquidity_ladder_svg(r)
    
    q_text = (
        f"In the financial statements of **{biz}**, two assets are listed:\n"
        f"1. **{asset_pair[0]}**\n"
        f"2. **{asset_pair[2]}**\n\n"
        f"Classify these assets as either **Non-current Assets** or **Current Assets**, stating the definitive accounting criterion."
    )
    correct = (
        f"1 is a Non-current Asset (operating lifespan > 12 months, intended for productive use); "
        f"2 is a Current Asset (intended to be converted into cash or consumed within 12 months)."
    )
    distractors = [
        "Both items are Current Assets because they are physically present inside the retail premises.",
        "Both items are Non-current Assets because they both belong exclusively to the owner's personal estate.",
        "1 is a Current Asset (can be sold immediately); 2 is a Non-current Asset (inventory remains forever).",
    ]
    expl = (
        f"Classification Criteria (GAAP):\n"
        f"- **Non-current Assets:** Tangible resources acquired for long-term operational use (> 12 months) and not intended for immediate resale (e.g. Land & Buildings, Vehicles, Equipment).\n"
        f"- **Current Assets:** Highly liquid resources that will be converted into cash, sold, or consumed within the normal 12-month operating cycle (e.g. Trading Stock, Debtors Control, Bank, Cash Float, Petty Cash)."
    )
    hint = f"Non-current assets have a useful lifespan > 12 months and produce revenue; current assets convert to cash <= 12 months."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 26, S26, pick(seed, v), "classification_theory", ["non_current_vs_current_assets", "balance_sheet_classification"])


# ----------------------------------------------------------------------------
# 27. Classification: Liquidity Ladder of Current Assets
# ----------------------------------------------------------------------------
S27 = "27_classification_liquidity_ladder_current_assets"


def builder_27(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = liquidity_ladder_svg(r)
    
    q_text = (
        f"In South African accounting practice, Current Assets are arranged in the Balance Sheet / Statement of Financial Position "
        f"in a strict hierarchical sequence known as the **order of liquidity** (from least liquid to most liquid).\n\n"
        f"Which sequence correctly arranges the current assets of **{biz}** in order of increasing liquidity?"
    )
    correct = "Trading Stock → Debtors Control → Bank (favourable) → Cash Float → Petty Cash"
    distractors = [
        "Petty Cash → Cash Float → Bank → Debtors Control → Trading Stock (Reverse order: most liquid to least liquid)",
        "Bank → Trading Stock → Petty Cash → Debtors Control → Cash Float",
        "Debtors Control → Trading Stock → Bank → Petty Cash → Cash Float",
    ]
    expl = (
        f"Order of Liquidity (Least Liquid to Most Liquid):\n"
        f"1. **Trading Stock:** Must first be advertised and sold to a customer.\n"
        f"2. **Debtors Control:** Credit customers must be invoiced and given 30 days to pay.\n"
        f"3. **Bank:** Cash is readily available in the cheque account on demand via EFT.\n"
        f"4. **Cash Float:** Physical coins and banknotes held in till drawers for customer change.\n"
        f"5. **Petty Cash:** Immediate physical notes and coins in the petty cash box."
    )
    hint = f"Trading stock must be sold first (least liquid); physical cash in till and petty cash box are already cash (most liquid)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 27, S27, pick(seed, v), "classification_theory", ["order_of_liquidity", "current_assets_hierarchy"])


# ----------------------------------------------------------------------------
# 28. Classification: Non-Current vs Current Liabilities
# ----------------------------------------------------------------------------
S28 = "28_classification_non_current_vs_current_liabilities"


def builder_28(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    items = pick(r, [
        ("Mortgage bond on commercial building (repayable over 20 years)", "Creditors Control (30-day trade suppliers)", 450000, 68000),
        ("Nedbank 5-year business expansion loan", "Bank overdraft facility used for monthly cash flow", 280000, 35000),
        ("10-year secured capital loan from ABSA", "Accrued municipal electricity expense due next week", 350000, 14000),
    ])
    
    amt1_str = rand_fmt(items[2])
    amt2_str = rand_fmt(items[3])
    
    q_text = (
        f"**{biz}** has two liabilities on its trial balance on 28 February 2026:\n"
        f"1. **{items[0]}**: {amt1_str}\n"
        f"2. **{items[1]}**: {amt2_str}\n\n"
        f"Classify each liability as Non-current or Current, citing the 12-month maturity rule."
    )
    correct = (
        f"1 is a Non-current Liability (repayable after > 12 months); "
        f"2 is a Current Liability (repayable within <= 12 months)."
    )
    distractors = [
        "Both items are Non-current Liabilities because they represent financial debts owed to external parties.",
        "Both items are Current Liabilities because the business pays monthly interest on both.",
        "1 is a Current Liability (immediate mortgage); 2 is a Non-current Liability (overdraft remains open indefinitely).",
    ]
    expl = (
        f"Classification Rule for Liabilities:\n"
        f"- **Non-current Liabilities (Long-term):** Debts that are repayable over a period exceeding 12 months from the balance sheet date (e.g. Mortgage bonds, long-term bank loans).\n"
        f"- **Current Liabilities (Short-term):** Obligations that must be settled within 12 months (e.g. Creditors Control, Bank overdraft, SARS, short-term loan portions)."
    )
    hint = f"The dividing line is 12 months: debts due after 1 year are Non-current; debts due within 1 year are Current."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 28, S28, pick(seed, v), "classification_theory", ["non_current_vs_current_liabilities", "debt_maturity_classification"])


# ----------------------------------------------------------------------------
# 29. Classification: Owner's Equity Elements
# ----------------------------------------------------------------------------
S29 = "29_classification_owners_equity_elements"


def builder_29(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = liquidity_ladder_svg(r)
    item_analysis = pick(r, [
        ("Capital contribution by owner", "Increases Owner's Equity directly (+OE)"),
        ("Cash drawings taken by owner for personal groceries", "Decreases Owner's Equity directly (-OE)"),
        ("Sales of merchandise (Operating revenue)", "Increases Net Profit, thereby increasing Owner's Equity (+OE)"),
        ("Salaries and wages paid to employees (Operating expense)", "Decreases Net Profit, thereby reducing Owner's Equity (-OE)"),
    ])
    
    q_text = (
        f"In sole trader accounting, Owner's Equity reflects the residual financial interest of the owner in the business assets.\n\n"
        f"Which statement accurately classifies the effect of **{item_analysis[0]}** on Owner's Equity?"
    )
    correct = f"{item_analysis[0]} → {item_analysis[1]}."
    distractors = [
        f"{item_analysis[0]} → Increases Liabilities because the business owes this amount to the bank.",
        f"{item_analysis[0]} → Has zero effect on Owner's Equity because it only affects Current Assets.",
        f"{item_analysis[0]} → Decreases Assets while leaving Owner's Equity completely unchanged.",
    ]
    expl = (
        f"Owner's Equity Dynamics:\n"
        f"$$Closing\\ OE = Capital\\ Contributions + Incomes - Expenses - Drawings$$\n"
        f"- Capital contributions and operating incomes (revenues) increase Owner's Equity.\n"
        f"- Drawings and operating expenses decrease Owner's Equity."
    )
    hint = f"Remember: Capital and Income increase OE (+); Drawings and Expenses reduce OE (-)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 29, S29, pick(seed, v), "classification_theory", ["owners_equity_elements", "equity_components_analysis"])


# ----------------------------------------------------------------------------
# 30. Classification: Capital vs Operating Expenditure
# ----------------------------------------------------------------------------
S30 = "30_classification_capital_vs_operating_expenditure"


def builder_30(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    scenarios = pick(r, [
        ("Paid R45 000 to purchase and install a hydraulic tail-lift on a delivery truck, increasing vehicle capacity and lifespan", "Capital Expenditure",
         "Paid R3 500 for routine engine servicing, oil change, and replacement of brake pads on the same delivery truck", "Operating Expenditure"),
        ("Paid R120 000 to construct an additional storeroom at the back of the business premises", "Capital Expenditure",
         "Paid R6 200 to repaint the existing storefront walls following seasonal weather wear", "Operating Expenditure"),
        ("Paid R28 000 to acquire and install a specialized commercial POS computerized checkout system", "Capital Expenditure",
         "Paid R450 to purchase till roll paper tapes for the cash registers", "Operating Expenditure"),
    ])
    
    q_text = (
        f"**{biz}** incurred two expenses this month:\n"
        f"1. **{scenarios[0]}**\n"
        f"2. **{scenarios[2]}**\n\n"
        f"Classify each payment as **Capital Expenditure** or **Operating Expenditure**, and state the financial reporting treatment."
    )
    correct = (
        f"1 is Capital Expenditure (capitalized to the asset account and depreciated over its useful life); "
        f"2 is Operating Expenditure (expensed immediately in the Income Statement against current year profit)."
    )
    distractors = [
        "Both payments are Capital Expenditure because they both involve the business's physical property.",
        "Both payments are Operating Expenditure because both were paid via the business current bank account.",
        "1 is Operating Expenditure (immediate repair); 2 is Capital Expenditure (adds permanent value to the building).",
    ]
    expl = (
        f"Capital vs Operating Expenditure Rules:\n"
        f"- **Capital Expenditure:** Spending incurred to acquire, install, or significantly improve a fixed asset, increasing its revenue-generating capacity or lifespan. It is capitalized (debited to the Asset account) and disclosed in the Balance Sheet.\n"
        f"- **Operating Expenditure:** Spending incurred to maintain day-to-day operations or keep existing assets in working order (repairs, fuel, maintenance). It is expensed immediately in the Income Statement."
    )
    hint = f"Capital expenditure improves or acquires an asset (Balance Sheet); operating expenditure maintains existing operations (Income Statement)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 30, S30, pick(seed, v), "classification_theory", ["capital_vs_operating_expenditure", "asset_capitalization_rules"])


# ----------------------------------------------------------------------------
# 31. Classification: Trading Stock vs Consumable Stores
# ----------------------------------------------------------------------------
S31 = "31_classification_trading_stock_vs_consumable_stores"


def builder_31(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"At the financial year-end of **{biz}**, the audit stocktake revealed:\n"
        f"- Unsold merchandise held for resale to customers: **R145 000**\n"
        f"- Unused cleaning detergents, packaging boxes, and office stationery: **R4 800**\n\n"
        f"How should these two stock categories be classified in the final accounts?"
    )
    correct = (
        "Merchandise is Trading Stock (Current Asset in the Balance Sheet); "
        "unused stationery/cleaning goods are Consumable Stores on Hand (Current Asset adjusting the operating expense)."
    )
    distractors = [
        "Both items must be combined together under Cost of Sales in the Income Statement.",
        "Merchandise is an Operating Expense; cleaning materials are Non-current Fixed Assets.",
        "Both items must be written off as Bad Debts under the Prudence principle.",
    ]
    expl = (
        f"Classification Difference:\n"
        f"- **Trading Stock (Merchandise):** Goods purchased specifically for the primary business purpose of resale at a profit. Disclosed as an inventory asset under Current Assets.\n"
        f"- **Consumable Stores:** Goods purchased for internal consumption in running the business (packing materials, stationery, cleaning chemicals). At year-end, any unused portion is credited to the expense account and disclosed as **Consumable Stores on Hand** under Current Assets (GAAP Matching Principle)."
    )
    hint = f"Goods for resale are Trading Stock; supplies for internal use are Consumables (with unused portions recorded as Consumable Stores on Hand)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 31, S31, pick(seed, v), "classification_theory", ["trading_stock_vs_consumable_stores", "inventory_vs_supplies"])


# ----------------------------------------------------------------------------
# 32. Classification: Debtors Control vs Creditors Control
# ----------------------------------------------------------------------------
S32 = "32_classification_debtors_control_vs_creditors_control"


def builder_32(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"When comparing **Debtors Control** and **Creditors Control** in the general ledger of **{biz}**, "
        f"which statement correctly defines their nature, normal balance, and balance sheet classification?"
    )
    correct = (
        "Debtors Control is a Current Asset (amounts owed to the business by credit customers, debit balance); "
        "Creditors Control is a Current Liability (debts owed by the business to suppliers, credit balance)."
    )
    distractors = [
        "Debtors Control is a Current Liability (credit balance); Creditors Control is a Current Asset (debit balance).",
        "Both accounts are Owner's Equity accounts representing internal capital drawings.",
        "Debtors Control is an Income account in the Income Statement; Creditors Control is an Expense account.",
    ]
    expl = (
        f"Distinction between Debtors and Creditors:\n"
        f"- **Debtors Control (Trade Receivables):** Customers who bought goods/services on credit. It represents a legal claim to receive cash in the future -> **Current Asset (Debit balance)**.\n"
        f"- **Creditors Control (Trade Payables):** Suppliers from whom the business bought goods on credit. It represents an obligation to pay cash in the future -> **Current Liability (Credit balance)**."
    )
    hint = f"Debtors owe money to us (Asset, Debit); we owe money to Creditors (Liability, Credit)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 32, S32, pick(seed, v), "classification_theory", ["debtors_vs_creditors_control", "receivables_vs_payables"])


# ----------------------------------------------------------------------------
# 33. Classification: Fixed Asset Register Concepts
# ----------------------------------------------------------------------------
S33 = "33_classification_fixed_asset_register_concepts"


def builder_33(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost = r.choice([180000, 240000, 300000, 360000])
    acc_dep = r.choice([45000, 60000, 75000, 90000])
    carrying = cost - acc_dep
    spec = liquidity_ladder_svg(r)
    
    c_str = rand_fmt(cost)
    ad_str = rand_fmt(acc_dep)
    cv_str = rand_fmt(carrying)
    
    q_text = (
        f"The fixed asset register of **{biz}** shows a delivery bakkie purchased on 1 March 2023:\n"
        f"- Original Historical Cost: **{c_str}**\n"
        f"- Accumulated Depreciation to date: **{ad_str}**\n\n"
        f"Calculate the **Carrying Value (Book Value)** of the bakkie and explain what this value represents."
    )
    correct = (
        f"Carrying Value = {cv_str}; it represents the unamortized historical cost price of the asset "
        f"after deducting cumulative wear, tear, and obsolescence ($Cost - Accumulated\\ Depreciation$)."
    )
    distractors = [
        f"Carrying Value = {rand_fmt(cost + acc_dep)}; it represents the expected second-hand selling price of the bakkie.",
        f"Carrying Value = {ad_str}; it represents the cash insurance replacement value of the vehicle.",
        f"Carrying Value = {c_str}; accumulated depreciation does not reduce asset carrying amounts under GAAP.",
    ]
    expl = (
        f"Fixed Asset Valuation Formula:\n"
        f"$$Carrying\\ Value = Historical\\ Cost - Accumulated\\ Depreciation$$\n"
        f"$$Carrying\\ Value = {c_str} - {ad_str} = {cv_str}$$\n\n"
        f"Carrying value is NOT market or resale value; it is the proportion of historical cost that has not yet been allocated as an operating expense."
    )
    hint = f"Carrying Value = Historical Cost minus Accumulated Depreciation."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 33, S33, pick(seed, v), "classification_theory", ["carrying_value_calculation", "fixed_asset_register_concepts"])


# ----------------------------------------------------------------------------
# 34. Classification: Income vs Capital Contribution
# ----------------------------------------------------------------------------
S34 = "34_classification_income_vs_capital_contribution"


def builder_34(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    amt = r.choice([50000, 80000, 100000])
    amt_str = rand_fmt(amt)
    
    q_text = (
        f"In August 2025, two separate bank deposits of **{amt_str}** each occurred in **{biz}**'s account:\n"
        f"1. Cash received from clients for professional consulting services rendered during the month.\n"
        f"2. Cash deposited by **{owner}** from his private inheritance into the business bank account.\n\n"
        f"Differentiate the accounting classification of these two inflows."
    )
    correct = (
        "1 is Operating Income (earned through business trading operations, recorded in the Income Statement); "
        "2 is a Capital Contribution (an equity investment by the owner, recorded directly in the Balance Sheet/Capital account)."
    )
    distractors = [
        "Both bank deposits are classified as Operating Income and must be taxed in full as business trading revenue on the Income Statement.",
        "Both bank deposits are Capital Contributions from the owner and must be excluded from all business financial performance accounts.",
        "Deposit 1 is a Current Liability because consulting clients might demand a refund; Deposit 2 is Operating Income earned by the firm.",
    ]
    expl = (
        f"Income vs Capital Contribution:\n"
        f"- **Operating Income:** Inflows generated from the primary trading activities of the enterprise (Sales, Service Fees, Rent Income). It is recognized in the Income Statement to determine Net Profit.\n"
        f"- **Capital Contribution:** Additional personal funds invested by the owner to finance the business. It is NOT income generated by operations and must not be included in the calculation of operating profit."
    )
    hint = f"Income is earned from trading operations (Income Statement); capital is money invested by the owner (Equity)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 34, S34, pick(seed, v), "classification_theory", ["income_vs_capital_contribution", "equity_investment_vs_revenue"])


# ----------------------------------------------------------------------------
# 35. Classification: Financial Structure (Debt vs Equity)
# ----------------------------------------------------------------------------
S35 = "35_classification_financial_structure_debt_vs_equity"


def builder_35(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    oe = r.choice([300000, 400000, 500000])
    debt = r.choice([300000, 450000, 600000])
    total_funding = oe + debt
    debt_pct = round((debt / total_funding) * 100, 1)
    
    oe_str = rand_fmt(oe)
    debt_str = rand_fmt(debt)
    
    q_text = (
        f"The capital structure of **{biz}** shows Owner's Equity of **{oe_str}** "
        f"and Total Debt (Liabilities) of **{debt_str}**.\n\n"
        f"What is the fundamental difference between debt financing and equity financing regarding financial risk and repayment obligation?"
    )
    correct = (
        f"Debt financing ({debt_str}) carries legal obligation to pay fixed interest and repay capital regardless of profit; "
        f"equity financing ({oe_str}) does not require mandatory fixed repayment and carries no risk of creditor insolvency."
    )
    distractors = [
        "Debt financing belongs to the owner permanently, whereas equity financing must be repaid to the bank within 30 days.",
        "Both debt and equity carry identical interest rates and identical claims on liquidation assets.",
        "Equity financing creates immediate insolvency if the business makes a loss, whereas debt financing never has to be paid back.",
    ]
    expl = (
        f"Debt vs Equity Financing:\n"
        f"- **Liabilities (Debt):** Borrowed capital from external lenders. Must be serviced with regular interest and principal repayments regardless of whether the business is profitable. High debt increases financial gearing and insolvency risk.\n"
        f"- **Owner's Equity:** Capital provided by the proprietor. There is no legal obligation to pay fixed returns, and funds remain permanently in the business until liquidation."
    )
    hint = f"Debt has a fixed legal obligation to repay interest and principal; equity represents owner's residual risk capital."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 35, S35, pick(seed, v), "classification_theory", ["debt_vs_equity_financing", "financial_structure_gearing"])


# ----------------------------------------------------------------------------
# 36. Users: The Sole Proprietor (Owner)
# ----------------------------------------------------------------------------
S36 = "36_users_financial_information_sole_proprietor_owner"


def builder_36(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"**{owner}**, sole owner of **{biz}**, studies the annual financial statements prepared by the accountant.\n\n"
        f"Which primary informational questions does the **owner** seek to answer from these financial statements?"
    )
    correct = (
        "Is the business generating sufficient Net Profit to justify the investment (ROE), "
        "is the business solvent, and are current drawings sustainable without depleting working capital?"
    )
    distractors = [
        "How much income tax does the government need to collect from municipal rates?",
        "What are the precise wholesale prices charged by competing retail businesses in other provinces?",
        "Can the bank overdraft interest rate be legally reduced to zero by presidential decree?",
    ]
    expl = (
        f"Owner's Informational Needs (Internal User):\n"
        f"- **Profitability:** Net profit earned relative to capital invested (Return on Equity).\n"
        f"- **Solvency & Wealth:** Growth in net asset value (Total Assets > Total Liabilities).\n"
        f"- **Drawings Policy:** Ensuring personal withdrawals do not strangle working capital or cause cash flow insolvency."
    )
    hint = f"The owner cares most about profitability, return on invested capital, solvency, and personal drawings sustainability."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 36, S36, pick(seed, v), "users_of_financial_information", ["internal_users_owner_needs", "financial_statement_objectives"])


# ----------------------------------------------------------------------------
# 37. Users: Business Managers
# ----------------------------------------------------------------------------
S37 = "37_users_financial_information_business_managers"


def builder_37(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"The operational managers of **{biz}** review the monthly management accounts.\n\n"
        f"Why do **business managers** require detailed financial information?"
    )
    correct = (
        "To plan and budget operations, monitor actual performance against budgets, "
        "control operating expenses, set optimal selling prices, and manage daily cash flow."
    )
    distractors = [
        "To determine how much personal income tax the owner must pay on private residential property.",
        "To decide whether to liquidate the business and surrender commercial assets to the high court.",
        "To calculate personal dividend payouts for non-existent stock exchange shareholders.",
    ]
    expl = (
        f"Managers' Informational Needs (Internal User):\n"
        f"- **Operational Control:** Variance analysis (comparing actual revenue/expenses to budget).\n"
        f"- **Pricing & Costing:** Determining profit markup percentages and managing cost of sales.\n"
        f"- **Working Capital Management:** Ensuring adequate cash to meet weekly wages and inventory orders."
    )
    hint = f"Managers use accounting data for day-to-day decision-making, budget control, and operational efficiency."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 37, S37, pick(seed, v), "users_of_financial_information", ["internal_users_managers_needs", "management_accounting_decision_making"])


# ----------------------------------------------------------------------------
# 38. Users: Employees and Trade Unions
# ----------------------------------------------------------------------------
S38 = "38_users_financial_information_employees_and_trade_unions"


def builder_38(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"During annual collective bargaining, the shop stewards representing the workforce of **{biz}** request financial reports.\n\n"
        f"What is the key informational objective of **employees and trade unions** when analyzing financial statements?"
    )
    correct = (
        "To assess the business's profitability and solvency in order to negotiate fair wage increases, "
        "evaluate job security, and verify that the enterprise can sustain employment without retrenchments."
    )
    distractors = [
        "To calculate how much company tax the enterprise must pay to the South African Reserve Bank.",
        "To register a commercial mortgage bond over the company's motor vehicles.",
        "To take personal drawings of trading stock directly from store shelves without paying.",
    ]
    expl = (
        f"Employees' and Trade Unions' Needs (Internal/External User):\n"
        f"- **Job Security:** Evaluating whether the business is commercially viable and solvent.\n"
        f"- **Remuneration Negotiations:** Verifying operating profit margins to support requests for salary increases, bonuses, and retirement fund contributions."
    )
    hint = f"Employees and trade unions look at financial health to evaluate wage demands and job security."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 38, S38, pick(seed, v), "users_of_financial_information", ["employees_unions_informational_needs", "stakeholder_wage_bargaining"])


# ----------------------------------------------------------------------------
# 39. Users: South African Revenue Service (SARS)
# ----------------------------------------------------------------------------
S39 = "39_users_financial_information_sars_tax_authority"


def builder_39(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"At the close of the financial year, the audited financial statements of **{biz}** are submitted to the **South African Revenue Service (SARS)**.\n\n"
        f"For what specific purpose does **SARS** utilize these financial statements?"
    )
    correct = (
        "To verify reported trading revenue, assess allowable business deductions and depreciation, "
        "calculate taxable income accurately, and ensure compliance with Income Tax and VAT legislation."
    )
    distractors = [
        "To determine whether the business should merge with another competing sole proprietorship.",
        "To decide whether the owner should be awarded a commercial bank overdraft facility.",
        "To instruct store managers on which retail inventory items to discount during Black Friday sales.",
    ]
    expl = (
        f"SARS's Informational Needs (External User):\n"
        f"- **Tax Assessment:** Calculating correct taxable net profit under the Income Tax Act.\n"
        f"- **Compliance Audit:** Verifying that allowable business expenses are legitimate, capital expenditures are not expensed illegally, and VAT collected on sales is accurately remitted."
    )
    hint = f"SARS uses financial accounts to calculate taxable income and enforce tax compliance."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 39, S39, pick(seed, v), "users_of_financial_information", ["external_users_sars_taxation", "statutory_tax_compliance"])


# ----------------------------------------------------------------------------
# 40. Users: Commercial Banks and Financial Lenders
# ----------------------------------------------------------------------------
S40 = "40_users_financial_information_commercial_banks_and_lenders"


def builder_40(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    loan_amt = rand_fmt(r.choice([250000, 400000, 500000, 750000]))
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"**{biz}** applies to Standard Bank for a long-term business expansion loan of **{loan_amt}**.\n\n"
        f"Which key financial ratios and indicators will the **bank's credit risk analysts** examine to determine loan approval?"
    )
    correct = (
        "The Solvency Ratio (Assets : Liabilities) to ensure collateral coverage, "
        "the Current and Acid-Test Ratios to verify liquidity, and operating cash flow to ensure debt-service ability."
    )
    distractors = [
        "The historical cost of the cash float drawer and the colour of the retail shop signage.",
        "The personal university degree qualifications of the junior sales cashiers.",
        "The total quantity of till roll paper tapes consumed over the last five years.",
    ]
    expl = (
        f"Banks' and Lenders' Needs (External User):\n"
        f"- **Solvency & Collateral:** Total Assets must comfortably exceed Total Liabilities to provide security in case of liquidation.\n"
        f"- **Liquidity:** The Current Ratio (norm 2:1) and Acid-Test Ratio (norm 1:1) prove short-term cash flow viability.\n"
        f"- **Debt-Servicing Capacity:** The business must generate consistent operating profits to pay monthly interest and principal installments."
    )
    hint = f"Banks scrutinize solvency (collateral security) and liquidity ratios (ability to pay monthly loan installments)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 40, S40, pick(seed, v), "users_of_financial_information", ["external_users_banks_creditworthiness", "lending_risk_assessment"])


# ----------------------------------------------------------------------------
# 41. Users: Trade Creditors and Suppliers
# ----------------------------------------------------------------------------
S41 = "41_users_financial_information_trade_creditors_and_suppliers"


def builder_41(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"A wholesale distributor considers granting **{biz}** a 30-day credit facility of **R80 000** for inventory purchases.\n\n"
        f"What financial information will this **trade creditor** analyze before extending credit?"
    )
    correct = (
        "Short-term liquidity ratios (Current Ratio and Acid-Test Ratio) and past payment history, "
        "to ensure the business can settle its trade debts promptly within 30 days."
    )
    distractors = [
        "The 20-year depreciation rate applied to the commercial building bricks.",
        "The owner's personal holiday travel itineraries and private grocery bills.",
        "The national inflation rate projected over the next half-century.",
    ]
    expl = (
        f"Trade Creditors' Informational Needs (External User):\n"
        f"- Trade creditors provide goods on short-term credit (30–60 days).\n"
        f"- They focus specifically on **working capital liquidity** (Acid-Test ratio) to confirm that cash flow is sufficient to pay trade accounts without defaulting."
    )
    hint = f"Trade suppliers focus on short-term liquidity (Acid-Test and Current ratios) to ensure 30-day invoices get paid."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 41, S41, pick(seed, v), "users_of_financial_information", ["trade_creditors_liquidity_analysis", "trade_credit_assessment"])


# ----------------------------------------------------------------------------
# 42. Users: Prospective Investors and Buyers
# ----------------------------------------------------------------------------
S42 = "42_users_financial_information_prospective_investors_and_buyers"


def builder_42(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = financial_stakeholders_svg(r)
    
    q_text = (
        f"An outside entrepreneur is negotiating to purchase **{biz}** as a going concern.\n\n"
        f"Why does a **prospective buyer/investor** require audited financial statements for the past 3 to 5 years?"
    )
    correct = (
        "To evaluate historical earnings trends and future profit potential, verify genuine asset values, "
        "assess outstanding liabilities, and calculate an accurate, fair purchase price (valuation)."
    )
    distractors = [
        "To verify that all previous employees voted in local municipal elections.",
        "To ensure that the business has never paid any income tax to SARS.",
        "To change the currency of the trial balance from South African Rand into Roman denarii.",
    ]
    expl = (
        f"Prospective Investors' Needs (External User):\n"
        f"- **Sustainable Profitability:** Examining multi-year income trends to assess future cash-generating power.\n"
        f"- **Net Asset Valuation:** Verifying that balance sheet assets exist and liabilities are not understated.\n"
        f"- **Return on Investment:** Comparing anticipated profits against the purchase price."
    )
    hint = f"Prospective buyers examine past profit trends, asset values, and liabilities to determine a fair purchase price."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 42, S42, pick(seed, v), "users_of_financial_information", ["prospective_investors_valuation", "business_acquisition_due_diligence"])


# ----------------------------------------------------------------------------
# 43. Qualitative Characteristics: Relevance and Materiality
# ----------------------------------------------------------------------------
S43 = "43_qualitative_characteristics_relevance_and_materiality"


def builder_43(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = qualitative_characteristics_pyramid_svg(r)
    
    q_text = (
        f"Under the GAAP conceptual framework, financial information must possess the fundamental characteristic of **Relevance**.\n\n"
        f"Which statement precisely defines the attributes of relevant financial information and its link to **Materiality**?"
    )
    correct = (
        "Information is relevant if it has predictive value, confirmatory value, or both; "
        "it is material if omitting or misstating it could influence the economic decisions of users."
    )
    distractors = [
        "Information is relevant only if it is printed in glossy colour booklets with photographic illustrations.",
        "Information is relevant if it records only future hypothetical profits while omitting current expenses.",
        "Materiality requires every single paperclip and rubber band to be listed as a separate fixed asset.",
    ]
    expl = (
        f"Relevance and Materiality (GAAP Conceptual Framework):\n"
        f"- **Relevance:** Information capable of making a difference in user decisions by helping them evaluate past, present, or future events (predictive/confirmatory value).\n"
        f"- **Materiality:** An entity-specific threshold of relevance. An item is material if its omission or misstatement would alter a user's financial decision."
    )
    hint = f"Relevance means having predictive or confirmatory value; materiality means size or nature that influences decisions."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 43, S43, pick(seed, v), "qualitative_characteristics", ["relevance_and_materiality", "fundamental_qualitative_characteristics"])


# ----------------------------------------------------------------------------
# 44. Qualitative Characteristics: Faithful Representation
# ----------------------------------------------------------------------------
S44 = "44_qualitative_characteristics_faithful_representation"


def builder_44(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    spec = qualitative_characteristics_pyramid_svg(r)
    
    q_text = (
        f"To be useful in decision-making, financial reports must not only represent relevant phenomena, "
        f"they must also achieve **Faithful Representation**.\n\n"
        f"What three essential conditions must financial information satisfy to be a faithful representation?"
    )
    correct = "It must be Complete, Neutral (unbiased / free from slant), and Free from material error."
    distractors = [
        "It must be Approved by commercial banks, Printed on watermark paper, and Signed by all employees.",
        "It must be Optimistic, Anticipate future sales, and Omit all past liabilities.",
        "It must be Written in pencil, Highly confidential, and Destroyed after six months.",
    ]
    expl = (
        f"Faithful Representation (Fundamental Qualitative Characteristic):\n"
        f"1. **Complete:** Includes all information necessary for a user to understand the transaction, including descriptions and explanations.\n"
        f"2. **Neutral:** Supported by prudence; reporting is free from bias or deliberate manipulation to achieve a predetermined outcome.\n"
        f"3. **Free from Error:** There are no material errors or omissions in the numbers or the process used to produce reported figures."
    )
    hint = f"The three legs of faithful representation are: Complete, Neutral, and Free from error."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 44, S44, pick(seed, v), "qualitative_characteristics", ["faithful_representation", "complete_neutral_free_from_error"])


# ----------------------------------------------------------------------------
# 45. Qualitative Characteristics: Comparability Over Time
# ----------------------------------------------------------------------------
S45 = "45_qualitative_characteristics_comparability_over_time"


def builder_45(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = qualitative_characteristics_pyramid_svg(r)
    
    q_text = (
        f"The accountant of **{biz}** insists on maintaining the straight-line depreciation method on vehicles "
        f"across consecutive financial years rather than switching methods arbitrarily every six months.\n\n"
        f"Which enhancing qualitative characteristic is upheld by this consistent accounting practice?"
    )
    correct = (
        "**Comparability**, enabling users to identify real economic trends and performance changes "
        "across consecutive financial periods without distortions from changing accounting methods."
    )
    distractors = [
        "**Timeliness**, ensuring that vehicles are driven faster on delivery routes.",
        "**Materiality**, because delivery vehicles are considered low-value trivial consumables.",
        "**Business Entity Rule**, ensuring that the accountant does not own the vehicles.",
    ]
    expl = (
        f"Comparability (Enhancing Characteristic):\n"
        f"- Enables users to identify and understand similarities in, and differences among, items.\n"
        f"- Consistency in the application of accounting policies over time is essential so that financial statements of different periods can be meaningfully compared."
    )
    hint = f"Applying consistent accounting policies across years enables meaningful comparison over time."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 45, S45, pick(seed, v), "qualitative_characteristics", ["comparability_over_time", "accounting_policy_consistency"])


# ----------------------------------------------------------------------------
# 46. Qualitative Characteristics: Verifiability via Source Documents
# ----------------------------------------------------------------------------
S46 = "46_qualitative_characteristics_verifiability_source_documents"


def builder_46(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = qualitative_characteristics_pyramid_svg(r)
    
    q_text = (
        f"During an external financial audit of **{biz}**, the auditor verifies recorded equipment purchases "
        f"by inspecting supplier tax invoices, proof of EFT bank payments, and physical delivery notes.\n\n"
        f"Which enhancing qualitative characteristic is satisfied by having objective source documents for transactions?"
    )
    correct = (
        "**Verifiability**, ensuring that knowledgeable and independent observers can reach consensus "
        "that the transaction occurred and is faithfully represented."
    )
    distractors = [
        "**Understandability**, ensuring that financial terms are translated into Latin.",
        "**Going Concern**, assuming that the business will liquidate immediately.",
        "**Historical Cost**, meaning all equipment must be given away for free after five years.",
    ]
    expl = (
        f"Verifiability (Enhancing Characteristic):\n"
        f"- Helps assure users that information faithfully represents the economic phenomena it purports to represent.\n"
        f"- Independent auditors can verify figures directly against authentic source documentation (invoices, receipts, contracts, bank statements)."
    )
    hint = f"Verifiability means independent observers can confirm the facts using objective source documents."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 46, S46, pick(seed, v), "qualitative_characteristics", ["verifiability_source_documents", "auditable_evidence"])


# ----------------------------------------------------------------------------
# 47. Qualitative Characteristics: Timeliness and Understandability
# ----------------------------------------------------------------------------
S47 = "47_qualitative_characteristics_timeliness_and_understandability"


def builder_47(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = qualitative_characteristics_pyramid_svg(r)
    
    q_text = (
        f"**{biz}** completes and publishes its financial statements within 30 days of year-end, "
        f"presenting data in standard clear formats with explanatory notes for business laypersons.\n\n"
        f"Which two enhancing qualitative characteristics are exemplified here?"
    )
    correct = (
        "**Timeliness** (providing information to decision-makers in time to influence their choices) "
        "and **Understandability** (classifying, characterizing, and presenting information clearly and concisely)."
    )
    distractors = [
        "Relevance and Materiality, because reports are printed on recycled paper.",
        "Solvency and Liquidity, because financial statements are written in ink.",
        "Prudence and Business Entity, because all financial data is kept secret from the public.",
    ]
    expl = (
        f"Timeliness & Understandability:\n"
        f"- **Timeliness:** Having information available to decision-makers before it loses its capacity to influence decisions.\n"
        f"- **Understandability:** Presenting information clearly and concisely so that users with a reasonable knowledge of business can comprehend its meaning."
    )
    hint = f"Timeliness is prompt reporting; Understandability is clear and structured presentation."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 47, S47, pick(seed, v), "qualitative_characteristics", ["timeliness_and_understandability", "enhancing_characteristics"])


# ----------------------------------------------------------------------------
# 48. GAAP Synthesis: Historical Cost Principle
# ----------------------------------------------------------------------------
S48 = "48_gaap_synthesis_historical_cost_principle"


def builder_48(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost = r.choice([400000, 600000, 800000])
    market = int(cost * r.choice([1.5, 1.8, 2.0]))
    
    c_str = rand_fmt(cost)
    m_str = rand_fmt(market)
    
    q_text = (
        f"**{biz}** purchased commercial land and buildings in 2018 for **{c_str}**.\n"
        f"In 2026, an estate agent evaluates the current market value of the property at **{m_str}**.\n"
        f"The owner wishes to adjust the land and buildings value in the Balance Sheet to **{m_str}**.\n\n"
        f"Explain why GAAP prohibits this adjustment under the **Historical Cost Principle**."
    )
    correct = (
        f"The Historical Cost Principle mandates that assets be recorded at their original purchase price ({c_str}) "
        f"because historical cost is objective and verifiable by source documents, whereas market valuation ({m_str}) is subjective and unrealized."
    )
    distractors = [
        f"Land and buildings must be adjusted to {m_str} because accounting requires all assets to show maximum possible selling prices.",
        f"GAAP requires land and buildings to be recorded at zero because real estate is not an asset.",
        f"The business must pay {m_str} cash to the municipality before the balance sheet can be prepared.",
    ]
    expl = (
        f"Historical Cost Principle (GAAP):\n"
        f"- Assets are recorded and reported at their original cost of acquisition.\n"
        f"- Revaluing to subjective market estimates ({m_str}) would violate objectivity and verifiability, and would artificially inflate Owner's Equity with unrealized paper gains."
    )
    hint = f"Assets are kept at original purchase price (historical cost) because cost is verifiable and objective."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 48, S48, pick(seed, v), "gaap_principles", ["historical_cost_principle", "asset_valuation_rules"])


# ----------------------------------------------------------------------------
# 49. GAAP Synthesis: Prudence Concept (Conservative Valuation)
# ----------------------------------------------------------------------------
S49 = "49_gaap_synthesis_prudence_concept_conservative_valuation"


def builder_49(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost = 60000
    nrv = 42000
    c_str = rand_fmt(cost)
    nrv_str = rand_fmt(nrv)
    loss = cost - nrv
    l_str = rand_fmt(loss)
    spec = accounting_equation_scale_svg(r, 450000, 300000, 150000)
    
    q_text = (
        f"At year-end stocktake, **{biz}** holds damaged merchandise that originally cost **{c_str}**.\n"
        f"Due to water damage, estimated realizable value (selling price less repair costs) is only **{nrv_str}**.\n\n"
        f"Under the GAAP **Prudence (Conservatism) Concept**, at what value should this inventory be disclosed, "
        f"and what is the effect on the financial statements?"
    )
    correct = (
        f"Trading stock must be valued at the lower of cost or realizable value ({nrv_str}); "
        f"the loss of {l_str} must be recognized immediately as an expense, reducing Owner's Equity."
    )
    distractors = [
        f"Stock must remain valued at {c_str} because historical cost prohibits any downward write-down.",
        f"Stock must be valued at {rand_fmt(cost + nrv)} to boost balance sheet assets for bank loans.",
        f"No loss is recognized until the goods are physically thrown into the garbage dump next year.",
    ]
    expl = (
        f"Prudence Concept (GAAP):\n"
        f"- Rule: Anticipate no profits, but provide for all anticipated losses.\n"
        f"- Trading stock is valued at the **lower of cost or net realizable value (NRV)**.\n"
        f"- Since NRV ({nrv_str}) < Cost ({c_str}), the stock must be written down by {l_str}, reducing Trading Stock on the Balance Sheet and increasing expenses in the Income Statement."
    )
    hint = f"Prudence requires valuing stock at the LOWER of cost or net realizable value, recognizing potential losses immediately."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 49, S49, pick(seed, v), "gaap_principles", ["prudence_concept", "lower_of_cost_or_net_realizable_value"])


# ----------------------------------------------------------------------------
# 50. GAAP Synthesis: Comprehensive Equation Simulation
# ----------------------------------------------------------------------------
S50 = "50_gaap_synthesis_comprehensive_equation_simulation"


def builder_50(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = accounting_equation_scale_svg(r, 620000, 420000, 200000)
    
    q_text = (
        f"Examine the following transaction of **{biz}**:\n"
        f"*Settled a trade debt of R15 000 owed to Creditor Alpha by paying R13 500 via EFT, having earned a 10% discount of R1 500 for early payment.*\n\n"
        f"Synthesize the complete GAAP accounting entries and equation verification:\n"
        f"| Source Document | Account Debited | Account Credited | Assets (A) | Owner's Equity (OE) | Liabilities (L) |"
    )
    correct = (
        "Source: Remittance Advice / Bank Statement | "
        "Debit: Creditors Control (R15 000) | "
        "Credit: Bank (R13 500) & Discount Received (R1 500) | "
        "A: -R13 500 | OE: +R1 500 | L: -R15 000 [Check: ΔA (-R13 500) = ΔOE (+R1 500) + ΔL (-R15 000)]"
    )
    distractors = [
        "Source: Invoice | Debit: Bank (R13 500) | Credit: Creditors Control (R13 500) | A: +R13 500 | OE: 0 | L: +R13 500",
        "Source: Receipt | Debit: Creditors Control (R15 000) | Credit: Bank (R15 000) | A: -R15 000 | OE: 0 | L: -R15 000",
        "Source: Cheque Counterfoil | Debit: Discount Received (R1 500) | Credit: Bank (R1 500) | A: -R1 500 | OE: -R1 500 | L: 0",
    ]
    expl = (
        f"Comprehensive Equation Reconciliation:\n"
        f"1. Bank payment reduces liquid Assets by R13 500 (ΔA = -R13 500).\n"
        f"2. Creditors Control liability is discharged in full by R15 000 (ΔL = -R15 000).\n"
        f"3. Discount received is an earned revenue, increasing Net Profit and Owner's Equity by R1 500 (ΔOE = +R1 500).\n\n"
        f"**Equilibrium Check:**\n"
        f"$$\\Delta Assets = \\Delta Owner's\\ Equity + \\Delta Liabilities$$\n"
        f"$$-R13\\ 500 = +R1\\ 500 + (-R15\\ 000) = -R13\\ 500$$ (Perfect GAAP equilibrium)."
    )
    hint = f"Creditor debt cancelled: -L R15 000; Cash paid: -A R13 500; Discount earned: +OE R1 500."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 50, S50, pick(seed, v), "comprehensive_synthesis", ["comprehensive_equation_simulation", "compound_creditor_settlement"])


# ============================================================================
# ARCHETYPES 26-50 REGISTRY MAPPING
# ============================================================================

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = {
    S26: builder_26,
    S27: builder_27,
    S28: builder_28,
    S29: builder_29,
    S30: builder_30,
    S31: builder_31,
    S32: builder_32,
    S33: builder_33,
    S34: builder_34,
    S35: builder_35,
    S36: builder_36,
    S37: builder_37,
    S38: builder_38,
    S39: builder_39,
    S40: builder_40,
    S41: builder_41,
    S42: builder_42,
    S43: builder_43,
    S44: builder_44,
    S45: builder_45,
    S46: builder_46,
    S47: builder_47,
    S48: builder_48,
    S49: builder_49,
    S50: builder_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

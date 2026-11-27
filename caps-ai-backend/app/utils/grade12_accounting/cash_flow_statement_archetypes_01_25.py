"""Grade 12 Accounting: Cash Flow Statement — Subskills 01 to 25.

Covers:
- 01–15: Operating Activities & Working Capital Reconciliation (Cash vs Accrual, Purpose of CFS,
         Reconciliation of Net Profit to Cash Generated, Non-Cash Adjustments, Working Capital Movements).
- 16–25: Operating Outflows & Investing Activities (Interest Paid, Taxation Paid, Dividends Paid,
         Net Cash from Operating Activities, Fixed Asset Additions, Disposal Proceeds, Financial Assets).
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .cash_flow_statement_common import (
    COMPANIES,
    build_cash_flow_waterfall_svg,
    build_cash_position_trajectory_svg,
    build_operating_reconciliation_flow_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# SUBSKILLS 01 TO 15: OPERATING ACTIVITIES & WORKING CAPITAL RECONCILIATION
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


def subskill_01_cash_vs_accrual_purpose(r: random.Random) -> Dict[str, Any]:
    """Subskill 01: Purpose of Cash Flow Statement & Accrual vs Cash accounting distinction."""
    company, sector, city = pick(r, COMPANIES)
    net_profit = r.randint(450, 950) * 1000
    operating_cf = -r.randint(120, 380) * 1000

    q_text = (
        f"**{company}**, an enterprise based in {city} operating in {sector}, reported an audited "
        f"Net Profit after Tax of {rand_fmt(net_profit)} for the financial year. However, its Cash Flow "
        f"Statement reflects Net Cash from Operating Activities of {rand_bracket_fmt(operating_cf)}.\n\n"
        f"Which statement best explains why a company can report strong net profits while experiencing "
        f"negative cash flow from operating activities, and highlights the primary purpose of the Cash Flow Statement?"
    )

    options = [
        "The Income Statement uses accrual accounting (recognising revenues when earned and expenses when incurred), "
        "meaning profits may be tied up in uncollected debtors or unsold stock; the Cash Flow Statement reveals actual cash movements.",
        "The Cash Flow Statement uses historical cost accounting, whereas the Income Statement is adjusted for inflation and exchange rate gains.",
        "Cash generated from operations includes proceeds from bank loans and share issues, which artificially distort operating liquidity.",
        "An enterprise is legally prohibited from recording credit sales in the Income Statement until the cash is banked in the current account.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. **Accrual Basis vs Cash Basis:** Under GAAP, the Income Statement recognises income when earned (including credit sales) "
        f"and expenses when incurred (including unpaid supplier invoices). Net Profit ({rand_fmt(net_profit)}) does not equate to cash.\n"
        f"2. If credit customers have not yet paid (large increase in trade debtors) or surplus cash was tied up in unsold inventory, "
        f"operating cash flow can be negative ({rand_bracket_fmt(operating_cf)}).\n"
        f"3. The **primary purpose** of the Cash Flow Statement is to reconcile accrual profit to actual cash inflows and outflows, "
        f"evaluating the entity's ability to generate cash to settle liabilities and fund future operations."
    )

    hints = make_hints(
        "Differentiate between when revenue is recorded under accrual rules vs when cash is physically received.",
        "Consider what happens to cash if customers buy on credit and have not yet paid at year-end.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=operating_cf, investing_cf=-250000, financing_cf=500000)
    return finish("01_cash_vs_accrual_purpose", q_text, options, ans_idx, worked, hints, diag)


def subskill_02_operating_activities_concept(r: random.Random) -> Dict[str, Any]:
    """Subskill 02: Scope and classification of Operating Activities."""
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The financial accountant of **{company}** is classifying items for inclusion in the "
        f"annual published Cash Flow Statement.\n\n"
        f"Which of the following items is correctly classified strictly under **Cash Flow from Operating Activities**?"
    )

    options = [
        "Cash paid to SARS for company income tax and cash paid to suppliers for merchandise purchases.",
        "Cash paid to acquire additional delivery vehicles and equipment for warehouse expansion.",
        "Cash proceeds received from issuing 200 000 new ordinary shares to institutional investors.",
        "Cash repayments made towards the capital balance of a long-term mortgage bond with Nedbank.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. **Operating Activities** encompass the primary revenue-producing activities of the business and related operational payments: "
        f"cash received from customers, cash paid to suppliers and employees, interest paid, taxation paid, and dividends paid.\n"
        f"2. Vehicle acquisitions belong under **Investing Activities** (capital expenditure).\n"
        f"3. Share issuance and loan repayments belong under **Financing Activities** (equity and debt capital structure)."
    )

    hints = make_hints(
        "Operating activities relate directly to day-to-day trading, working capital, and statutory trading commitments.",
        "Asset purchases are investing activities, while capital repayments and share issues are financing.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("02_operating_activities_concept", q_text, options, ans_idx, worked, hints, diag)


def subskill_03_net_profit_before_tax_deduction(r: random.Random) -> Dict[str, Any]:
    """Subskill 03: Deriving Net Profit Before Tax from Net Profit After Tax and Tax Expense."""
    company, sector, city = pick(r, COMPANIES)
    tax_rate = 27
    net_profit_after_tax = r.randint(365, 876) * 1000
    # Net profit before tax = after tax / (1 - 0.27) = after tax / 0.73
    # Let's calibrate clean integers:
    net_profit_before_tax = int(round(net_profit_after_tax / (1 - tax_rate / 100.0)))
    tax_expense = net_profit_before_tax - net_profit_after_tax

    q_text = (
        f"**{company}** reported a Net Profit after Tax of **{rand_fmt(net_profit_after_tax)}** in its "
        f"Income Statement for the year ended 28 February 2026. The standard corporate income tax rate is **{tax_rate}%** "
        f"and the tax expense for the year was **{rand_fmt(tax_expense)}**.\n\n"
        f"What is the starting figure for **Net profit before taxation** that must be entered on the first line "
        f"of **Note 1 (Cash generated from operations)**?"
    )

    correct_val = net_profit_before_tax
    distractor_1 = net_profit_after_tax - tax_expense
    distractor_2 = int(round(net_profit_after_tax * 1.27))
    distractor_3 = net_profit_after_tax

    options = [
        rand_fmt(correct_val),
        rand_fmt(distractor_1),
        rand_fmt(distractor_2),
        rand_fmt(distractor_3),
    ]
    ans_idx = 0

    worked = (
        f"**Calculation:**\n"
        f"• Net Profit after Tax: {rand_fmt(net_profit_after_tax)}\n"
        f"• Income Tax Expense: {rand_fmt(tax_expense)}\n"
        f"• **Net Profit before Tax** = Net Profit after Tax + Income Tax Expense\n"
        f"  = {rand_fmt(net_profit_after_tax)} + {rand_fmt(tax_expense)} = **{rand_fmt(net_profit_before_tax)}**\n\n"
        f"Alternatively: {rand_fmt(net_profit_after_tax)} ÷ (1 - 0.27) = {rand_fmt(net_profit_after_tax)} ÷ 0.73 = **{rand_fmt(net_profit_before_tax)}**."
    )

    hints = make_hints(
        "Note 1 begins with Net Profit BEFORE taxation, because taxation paid is deducted separately below.",
        "Add back the income tax expense to net profit after tax.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company, net_profit_before_tax=net_profit_before_tax)
    return finish("03_net_profit_before_tax_deduction", q_text, options, ans_idx, worked, hints, diag)


def subskill_04_depreciation_addback_principle(r: random.Random) -> Dict[str, Any]:
    """Subskill 04: Depreciation non-cash adjustment in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    deprec_buildings = r.randint(40, 95) * 1000
    deprec_vehicles = r.randint(65, 130) * 1000
    deprec_equipment = r.randint(30, 75) * 1000
    total_deprec = deprec_buildings + deprec_vehicles + deprec_equipment

    q_text = (
        f"The Fixed Asset Note of **{company}** for the financial year reflects the following depreciation amounts:\n"
        f"• Depreciation on Buildings: {rand_fmt(deprec_buildings)}\n"
        f"• Depreciation on Vehicles: {rand_fmt(deprec_vehicles)}\n"
        f"• Depreciation on Equipment: {rand_fmt(deprec_equipment)}\n\n"
        f"Why is the total depreciation of **{rand_fmt(total_deprec)}** added back to Net Profit in Note 1 "
        f"(Cash generated from operations)?"
    )

    options = [
        f"Depreciation is a non-cash expense that reduced accounting profit without causing any physical outflow of cash during the financial period.",
        f"Depreciation represents cash accumulated in a reserve account specifically designated for buying replacement vehicles.",
        f"Depreciation is an investing cash inflow generated through the wear and tear of productive assets.",
        f"Depreciation increases the net asset value of property, plant, and equipment on the balance sheet.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. Total depreciation for the year = {rand_fmt(deprec_buildings)} + {rand_fmt(deprec_vehicles)} + {rand_fmt(deprec_equipment)} = **{rand_fmt(total_deprec)}**.\n"
        f"2. Depreciation is an accounting allocation of asset cost over its useful life (Debit Depreciation, Credit Accumulated Depreciation). "
        f"**Zero cash leaves the bank** when this entry is processed.\n"
        f"3. Because depreciation reduced Net Profit in the Income Statement, it must be **added back** to convert accrual profit to operating cash."
    )

    hints = make_hints(
        "Does writing a cheque or EFT occur when an asset depreciates?",
        "Non-cash expenses deducted in the Income Statement must be added back to reconcile to cash.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company, depreciation=total_deprec)
    return finish("04_depreciation_addback_principle", q_text, options, ans_idx, worked, hints, diag)


def subskill_05_finance_cost_interest_addback(r: random.Random) -> Dict[str, Any]:
    """Subskill 05: Interest expense add-back in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    interest_expense = r.randint(45, 120) * 1000

    q_text = (
        f"In compiling Note 1 of the Cash Flow Statement for **{company}**, the interest expense "
        f"per Income Statement of **{rand_fmt(interest_expense)}** is added back to Net Profit before tax.\n\n"
        f"What is the accounting justification for adding back interest expense under Note 1?"
    )

    options = [
        f"Interest expense is added back so that operating profit is shown before finance costs; actual interest paid in cash is deducted as a separate line item on the face of the Cash Flow Statement.",
        f"Interest expense is a non-cash transaction that never involves cash payments to commercial banks.",
        f"Interest expense is classified under financing activities, so it must be added back to cancel operating cash entirely.",
        f"Interest expense increases the company's gross profit margin and must be credited to retained income.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. Operating activities represent the cash generated by core commercial trading before servicing debt.\n"
        f"2. In the Income Statement, interest expense was deducted as finance costs. To show **Operating profit before finance costs and working capital changes**, "
        f"interest expense ({rand_fmt(interest_expense)}) is added back in Note 1.\n"
        f"3. The actual cash amount paid to lenders (**Interest paid**) is then disclosed and deducted as a separate, transparent line item on the face of the Cash Flow Statement under Operating Activities."
    )

    hints = make_hints(
        "Where does 'Interest paid' appear on the face of the Cash Flow Statement?",
        "If it is deducted on the face, it must be added back in Note 1 to avoid double deduction.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company, interest_expense=interest_expense)
    return finish("05_finance_cost_interest_addback", q_text, options, ans_idx, worked, hints, diag)


def subskill_06_interest_income_adjustment(r: random.Random) -> Dict[str, Any]:
    """Subskill 06: Interest received non-operating deduction in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    interest_income = r.randint(18, 55) * 1000

    q_text = (
        f"**{company}** earned interest on a fixed deposit and call account totalling **{rand_fmt(interest_income)}**, "
        f"which was credited to the Income Statement.\n\n"
        f"How must interest income be treated in Note 1 (Reconciliation between profit before tax and cash generated from operations)?"
    )

    options = [
        f"It is deducted from profit before tax in Note 1 because it represents an investment return rather than cash from core trading operations.",
        f"It is added back to profit before tax because it increases total bank deposits.",
        f"It is ignored in Note 1 and added directly to financing activities on the Cash Flow Statement.",
        f"It is added to working capital changes as an increase in trade payables.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. Interest income is an investing return, not generated from core operational activities.\n"
        f"2. Since it was already included as revenue in calculating Net Profit before tax, it is **deducted** in Note 1 to isolate operating profit.\n"
        f"3. In the published Cash Flow Statement, interest received is either disclosed under Investing Activities or as a separate operational cash inflow."
    )

    hints = make_hints(
        "Is interest earned on a fixed deposit part of core trading operations or an investment return?",
        "Non-operating income included in net profit must be deducted in Note 1.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("06_interest_income_adjustment", q_text, options, ans_idx, worked, hints, diag)


def subskill_07_asset_disposal_loss_addback(r: random.Random) -> Dict[str, Any]:
    """Subskill 07: Loss on sale of fixed assets non-cash add-back in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    cost = r.randint(80, 160) * 1000
    accum_deprec = r.randint(35, cost // 1000 - 15) * 1000
    carrying_val = cost - accum_deprec
    selling_price = carrying_val - r.randint(8, 25) * 1000
    loss_on_sale = carrying_val - selling_price

    q_text = (
        f"During the year, **{company}** disposed of obsolete office equipment. The equipment had a cost price "
        f"of {rand_fmt(cost)} and accumulated depreciation of {rand_fmt(accum_deprec)} on the date of sale. "
        f"It was sold for cash for **{rand_fmt(selling_price)}**, resulting in a loss of **{rand_fmt(loss_on_sale)}** "
        f"recorded in the Income Statement.\n\n"
        f"What is the correct adjustment in Note 1 for the **loss on sale of equipment**, and where does the cash "
        f"selling price appear?"
    )

    options = [
        f"Add back the loss of {rand_fmt(loss_on_sale)} in Note 1 (non-cash book loss); disclose the selling price of {rand_fmt(selling_price)} under Investing Activities as proceeds from disposal.",
        f"Deduct the loss of {rand_fmt(loss_on_sale)} in Note 1; disclose the cost price of {rand_fmt(cost)} under Financing Activities.",
        f"Deduct the selling price of {rand_fmt(selling_price)} in Note 1; ignore the book loss completely.",
        f"Add the cost price of {rand_fmt(cost)} to working capital changes; record the loss under Operating Outflows.",
    ]
    ans_idx = 0

    worked = (
        f"**Calculation & Accounting Rules:**\n"
        f"1. Carrying Value = Cost ({rand_fmt(cost)}) - Accum Deprec ({rand_fmt(accum_deprec)}) = **{rand_fmt(carrying_val)}**.\n"
        f"2. Selling Price = {rand_fmt(selling_price)} -> Loss on Sale = {rand_fmt(carrying_val)} - {rand_fmt(selling_price)} = **{rand_fmt(loss_on_sale)}**.\n"
        f"3. The loss is an accounting book entry that reduced Net Profit without requiring a cash outflow. Therefore, **add back {rand_fmt(loss_on_sale)}** in Note 1.\n"
        f"4. The actual cash received ({rand_fmt(selling_price)}) is an investing cash inflow reported under **Cash Flow from Investing Activities**."
    )

    hints = make_hints(
        "Does incurring a book loss on sale mean you paid cash out of the bank?",
        "Add back the non-cash loss in Note 1, and report the actual proceeds in Investing Activities.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("07_asset_disposal_loss_addback", q_text, options, ans_idx, worked, hints, diag)


def subskill_08_asset_disposal_profit_deduction(r: random.Random) -> Dict[str, Any]:
    """Subskill 08: Profit on sale of fixed assets non-operating deduction in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    cost = r.randint(120, 240) * 1000
    accum_deprec = r.randint(60, cost // 1000 - 20) * 1000
    carrying_val = cost - accum_deprec
    profit_on_sale = r.randint(15, 45) * 1000
    selling_price = carrying_val + profit_on_sale

    q_text = (
        f"**{company}** sold an unneeded delivery bakkie with a carrying value of {rand_fmt(carrying_val)} "
        f"for {rand_fmt(selling_price)} in cash, earning a **profit on sale of {rand_fmt(profit_on_sale)}**.\n\n"
        f"How must this profit on sale of asset be adjusted in Note 1 of the Cash Flow Statement?"
    )

    options = [
        f"Deduct {rand_fmt(profit_on_sale)} in Note 1 to remove the non-operating gain from profit, because the full cash inflow of {rand_fmt(selling_price)} is reported under Investing Activities.",
        f"Add back {rand_fmt(profit_on_sale)} in Note 1 as an operating cash inflow from vehicle trading.",
        f"Transfer {rand_fmt(profit_on_sale)} directly to Financing Activities as additional share capital.",
        f"Deduct the full selling price of {rand_fmt(selling_price)} from Net Profit before tax in Note 1.",
    ]
    ans_idx = 0

    worked = (
        f"**Explanation:**\n"
        f"1. Profit on sale = {rand_fmt(selling_price)} - {rand_fmt(carrying_val)} = **{rand_fmt(profit_on_sale)}**.\n"
        f"2. Profit on sale increased Net Profit in the Income Statement. However, it is an investing activity gain, not operating income.\n"
        f"3. Furthermore, the **entire cash inflow** ({rand_fmt(selling_price)}) will be recognized under **Cash Flow from Investing Activities** (Proceeds from disposal of fixed assets).\n"
        f"4. Leaving the profit in Note 1 would double-count that cash. Hence, **deduct {rand_fmt(profit_on_sale)}** in Note 1."
    )

    hints = make_hints(
        "Where does the full selling price go on the Cash Flow Statement?",
        "To avoid double-counting the gain in both operating profit and investing proceeds, deduct it from Note 1.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("08_asset_disposal_profit_deduction", q_text, options, ans_idx, worked, hints, diag)


def subskill_09_operating_profit_before_working_capital(r: random.Random) -> Dict[str, Any]:
    """Subskill 09: Note 1 Operating Profit before Working Capital compilation."""
    company, sector, city = pick(r, COMPANIES)
    net_profit_before_tax = r.randint(650, 1400) * 1000
    deprec = r.randint(120, 280) * 1000
    interest_exp = r.randint(40, 95) * 1000

    op_profit_before_wc = net_profit_before_tax + deprec + interest_exp

    q_text = (
        f"The following figures were extracted from the Income Statement of **{company}**:\n"
        f"• Net Profit before taxation: {rand_fmt(net_profit_before_tax)}\n"
        f"• Depreciation on tangible assets: {rand_fmt(deprec)}\n"
        f"• Interest expense (finance costs): {rand_fmt(interest_exp)}\n\n"
        f"Calculate the **Operating profit before changes in working capital** to be presented in Note 1."
    )

    correct_val = op_profit_before_wc
    dist_1 = net_profit_before_tax + deprec - interest_exp
    dist_2 = net_profit_before_tax - deprec + interest_exp
    dist_3 = net_profit_before_tax

    options = [
        rand_fmt(correct_val),
        rand_fmt(dist_1),
        rand_fmt(dist_2),
        rand_fmt(dist_3),
    ]
    ans_idx = 0

    worked = (
        f"**Calculation:**\n"
        f"• Net profit before taxation: {rand_fmt(net_profit_before_tax)}\n"
        f"• Add: Depreciation: +{rand_fmt(deprec)}\n"
        f"• Add: Interest expense: +{rand_fmt(interest_exp)}\n"
        f"• **Operating profit before changes in working capital** = {rand_fmt(net_profit_before_tax)} + {rand_fmt(deprec)} + {rand_fmt(interest_exp)} = **{rand_fmt(op_profit_before_wc)}**."
    )

    hints = make_hints(
        "Both depreciation (non-cash) and interest expense (operating outflow to be disclosed separately) must be added back.",
        "Operating profit before WC = Net profit before tax + Depreciation + Interest expense.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(
        r, company,
        net_profit_before_tax=net_profit_before_tax,
        depreciation=deprec,
        interest_expense=interest_exp,
    )
    return finish("09_operating_profit_before_working_capital", q_text, options, ans_idx, worked, hints, diag)


def subskill_10_inventory_change_cash_flow_effect(r: random.Random) -> Dict[str, Any]:
    """Subskill 10: Inventory net change cash flow direction & calculation."""
    company, sector, city = pick(r, COMPANIES)
    stock_open = r.randint(280, 550) * 1000
    is_increase = r.choice([True, False])
    stock_diff = r.randint(35, 95) * 1000
    stock_close = stock_open + stock_diff if is_increase else stock_open - stock_diff

    diff_val = stock_close - stock_open
    if is_increase:
        correct_ans = rand_bracket_fmt(stock_diff)
        action_word = "Increase in inventory (cash outflow)"
    else:
        correct_ans = rand_fmt(stock_diff)
        action_word = "Decrease in inventory (cash inflow)"

    q_text = (
        f"The comparative Balance Sheets of **{company}** reflect the following Inventories (trading stock):\n"
        f"• 28 February 2025 (Previous year): {rand_fmt(stock_open)}\n"
        f"• 28 February 2026 (Current year): {rand_fmt(stock_close)}\n\n"
        f"What is the net change in inventory to be included in the **Changes in working capital** section of Note 1?"
    )

    dist_1 = rand_fmt(stock_diff) if is_increase else rand_bracket_fmt(stock_diff)
    dist_2 = rand_fmt(stock_close)
    dist_3 = rand_bracket_fmt(stock_open)

    options = [
        f"{correct_ans} — {action_word}",
        f"{dist_1} — Inverted cash direction",
        f"{dist_2} — Closing inventory level",
        f"{dist_3} — Opening inventory level",
    ]
    ans_idx = 0

    worked = (
        f"**Working Capital Rule for Current Assets:**\n"
        f"• Previous inventory: {rand_fmt(stock_open)}\n"
        f"• Current inventory: {rand_fmt(stock_close)}\n"
        f"• Net movement: {rand_fmt(stock_close)} - {rand_fmt(stock_open)} = {'+' if is_increase else '-'}{rand_fmt(stock_diff)}.\n\n"
        f"**Economic Rationale:**\n"
        f"{'An INCREASE in inventory means cash was spent to buy extra merchandise, representing a CASH OUTFLOW: ' + rand_bracket_fmt(stock_diff) if is_increase else 'A DECREASE in inventory means stock was sold and converted to cash, representing a CASH INFLOW: ' + rand_fmt(stock_diff)}."
    )

    hints = make_hints(
        "Current asset changes have an INVERSE relationship with cash: asset increase = cash outflow.",
        "Compare closing stock to opening stock. Did the company spend cash or release cash?",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("10_inventory_change_cash_flow_effect", q_text, options, ans_idx, worked, hints, diag)


def subskill_11_receivables_change_cash_flow_effect(r: random.Random) -> Dict[str, Any]:
    """Subskill 11: Trade & other receivables change cash flow direction & calculation."""
    company, sector, city = pick(r, COMPANIES)
    rec_open = r.randint(180, 420) * 1000
    is_increase = r.choice([True, False])
    rec_diff = r.randint(25, 75) * 1000
    rec_close = rec_open + rec_diff if is_increase else rec_open - rec_diff

    if is_increase:
        correct_str = rand_bracket_fmt(rec_diff)
        desc = "Increase in receivables: cash outflow (uncollected credit sales)"
    else:
        correct_str = rand_fmt(rec_diff)
        desc = "Decrease in receivables: cash inflow (cash collected from debtors)"

    q_text = (
        f"The comparative Balance Sheets of **{company}** disclose Trade and other receivables:\n"
        f"• Previous Year: {rand_fmt(rec_open)}\n"
        f"• Current Year: {rand_fmt(rec_close)}\n\n"
        f"*(Note: Assume there are no prepaid expenses or accrued income included).*\n\n"
        f"What is the amount and cash flow effect of the change in Trade and other receivables in Note 1?"
    )

    wrong_str = rand_fmt(rec_diff) if is_increase else rand_bracket_fmt(rec_diff)

    options = [
        f"{correct_str} ({desc})",
        f"{wrong_str} (Opposite cash flow direction)",
        f"{rand_fmt(rec_close)} (Closing debtors balance)",
        f"{rand_bracket_fmt(rec_open)} (Opening debtors balance)",
    ]
    ans_idx = 0

    worked = (
        f"**Receivables Analysis:**\n"
        f"• Previous balance: {rand_fmt(rec_open)}\n"
        f"• Current balance: {rand_fmt(rec_close)}\n"
        f"• Difference: {rand_fmt(abs(rec_close - rec_open))}.\n"
        f"{'Receivables INCREASED: More sales were made on credit than cash collected from customers. Cash tied up = OUTFLOW in brackets: ' + rand_bracket_fmt(rec_diff) if is_increase else 'Receivables DECREASED: Cash collected from debtors exceeded credit sales made. Cash released = INFLOW: ' + rand_fmt(rec_diff)}."
    )

    hints = make_hints(
        "If trade debtors go up, did customers pay you more cash, or do they owe you more?",
        "More money owed by customers means less cash in the bank (outflow).",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("11_receivables_change_cash_flow_effect", q_text, options, ans_idx, worked, hints, diag)


def subskill_12_payables_change_cash_flow_effect(r: random.Random) -> Dict[str, Any]:
    """Subskill 12: Trade & other payables change cash flow direction & calculation."""
    company, sector, city = pick(r, COMPANIES)
    pay_open = r.randint(150, 360) * 1000
    is_increase = r.choice([True, False])
    pay_diff = r.randint(20, 65) * 1000
    pay_close = pay_open + pay_diff if is_increase else pay_open - pay_diff

    if is_increase:
        correct_str = rand_fmt(pay_diff)
        desc = "Increase in payables: cash inflow (suppliers extended credit, conserving cash)"
    else:
        correct_str = rand_bracket_fmt(pay_diff)
        desc = "Decrease in payables: cash outflow (settled amounts owing to suppliers)"

    q_text = (
        f"Trade and other payables for **{company}** moved as follows:\n"
        f"• Previous Year: {rand_fmt(pay_open)}\n"
        f"• Current Year: {rand_fmt(pay_close)}\n\n"
        f"*(Exclude SARS: Income Tax and Shareholders for Dividends).*\n\n"
        f"How is the change in Trade and other payables recorded under Changes in working capital in Note 1?"
    )

    wrong_str = rand_bracket_fmt(pay_diff) if is_increase else rand_fmt(pay_diff)

    options = [
        f"{correct_str} — {desc}",
        f"{wrong_str} — Inverted liability relationship",
        f"{rand_fmt(pay_close)} — Balance Sheet trade payables note",
        f"{rand_bracket_fmt(pay_open)} — Prior year trade payables",
    ]
    ans_idx = 0

    worked = (
        f"**Working Capital Rule for Current Liabilities:**\n"
        f"• Current liabilities have a DIRECT relationship with cash movement.\n"
        f"• Previous payables: {rand_fmt(pay_open)} | Current payables: {rand_fmt(pay_close)}\n"
        f"• Net change: {rand_fmt(pay_diff)}.\n"
        f"{'Payables INCREASED: The business delayed payments to suppliers, thereby conserving cash within the business: CASH INFLOW (+): ' + rand_fmt(pay_diff) if is_increase else 'Payables DECREASED: The company paid off supplier accounts, resulting in a CASH OUTFLOW (-): ' + rand_bracket_fmt(pay_diff)}."
    )

    hints = make_hints(
        "Current liabilities move in the SAME direction as cash: liability increase = cash inflow (+).",
        "If you pay off suppliers, does cash leave the bank account?",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("12_payables_change_cash_flow_effect", q_text, options, ans_idx, worked, hints, diag)


def subskill_13_working_capital_net_change_synthesis(r: random.Random) -> Dict[str, Any]:
    """Subskill 13: Net Changes in Working Capital total calculation."""
    company, sector, city = pick(r, COMPANIES)
    # Inventory change: e.g. increase (outflow)
    inv_change = -r.randint(30, 80) * 1000
    # Receivables change: e.g. decrease (inflow)
    rec_change = r.randint(20, 60) * 1000
    # Payables change: e.g. increase (inflow)
    pay_change = r.randint(25, 70) * 1000

    net_wc = inv_change + rec_change + pay_change
    net_wc_str = rand_fmt(net_wc) if net_wc >= 0 else rand_bracket_fmt(net_wc)

    q_text = (
        f"**{company}** calculated the following movements in working capital components for Note 1:\n"
        f"• Increase in inventory: {rand_bracket_fmt(abs(inv_change))}\n"
        f"• Decrease in trade and other receivables: {rand_fmt(rec_change)}\n"
        f"• Increase in trade and other payables: {rand_fmt(pay_change)}\n\n"
        f"What is the **Net change in working capital** to be reported in Note 1?"
    )

    correct_val = net_wc_str
    dist_1 = rand_fmt(abs(inv_change) + rec_change + pay_change)
    dist_2 = rand_bracket_fmt(abs(inv_change) + rec_change - pay_change)
    dist_3 = rand_fmt(net_wc) if net_wc < 0 else rand_bracket_fmt(net_wc)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Calculation of Net Working Capital Changes:**\n"
        f"• Increase in inventory (cash outflow): {rand_bracket_fmt(abs(inv_change))} = {inv_change}\n"
        f"• Decrease in receivables (cash inflow): +{rand_fmt(rec_change)} = +{rec_change}\n"
        f"• Increase in payables (cash inflow): +{rand_fmt(pay_change)} = +{pay_change}\n"
        f"• **Net Change in Working Capital** = ({inv_change}) + {rec_change} + {pay_change} = **{net_wc_str}**."
    )

    hints = make_hints(
        "Remember that outflows are negative (brackets) and inflows are positive.",
        "Sum the three components: -Inventory + Receivables + Payables.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company, wc_changes=net_wc)
    return finish("13_working_capital_net_change_synthesis", q_text, options, ans_idx, worked, hints, diag)


def subskill_14_cash_generated_from_operations_note1(r: random.Random) -> Dict[str, Any]:
    """Subskill 14: Note 1 Cash Generated from Operations Full Compilation."""
    company, sector, city = pick(r, COMPANIES)
    op_profit_before_wc = r.randint(750, 1600) * 1000
    wc_change = r.choice([-1, 1]) * r.randint(40, 150) * 1000
    cash_generated = op_profit_before_wc + wc_change

    q_text = (
        f"In Note 1 of the Cash Flow Statement for **{company}**, the Operating profit before "
        f"working capital changes was determined to be **{rand_fmt(op_profit_before_wc)}**.\n\n"
        f"The net change in working capital was **{rand_fmt(wc_change) if wc_change >= 0 else rand_bracket_fmt(wc_change)}**.\n\n"
        f"Calculate the final **Cash generated from operations** for Note 1 to be transferred to "
        f"the face of the Cash Flow Statement."
    )

    correct_str = rand_fmt(cash_generated)
    dist_1 = rand_fmt(op_profit_before_wc - wc_change)
    dist_2 = rand_fmt(op_profit_before_wc)
    dist_3 = rand_bracket_fmt(abs(cash_generated))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Note 1 Compilation:**\n"
        f"• Operating profit before working capital changes: {rand_fmt(op_profit_before_wc)}\n"
        f"• Changes in working capital: {rand_fmt(wc_change) if wc_change >= 0 else rand_bracket_fmt(wc_change)}\n"
        f"• **Cash generated from operations** = {rand_fmt(op_profit_before_wc)} + ({wc_change}) = **{rand_fmt(cash_generated)}**."
    )

    hints = make_hints(
        "Cash generated from operations = Operating profit before WC changes + Changes in working capital.",
        "Add positive working capital changes, or subtract negative working capital changes in brackets.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(
        r, company,
        wc_changes=wc_change,
    )
    return finish("14_cash_generated_from_operations_note1", q_text, options, ans_idx, worked, hints, diag)


def subskill_15_reconstructing_missing_note1_figures(r: random.Random) -> Dict[str, Any]:
    """Subskill 15: Deducing missing figures in Note 1."""
    company, sector, city = pick(r, COMPANIES)
    cash_generated = r.randint(900, 1800) * 1000
    wc_changes = -r.randint(50, 160) * 1000
    # cash_generated = op_profit_before_wc + wc_changes
    # => op_profit_before_wc = cash_generated - wc_changes
    op_profit_before_wc = cash_generated - wc_changes

    q_text = (
        f"An extract from Note 1 (Cash generated from operations) of **{company}** is partially incomplete:\n\n"
        f"• Operating profit before changes in working capital: **[  ?  ]**\n"
        f"• Net change in working capital: {rand_bracket_fmt(abs(wc_changes))}\n"
        f"• **Cash generated from operations**: {rand_fmt(cash_generated)}\n\n"
        f"Reconstruct and calculate the missing **Operating profit before changes in working capital**."
    )

    correct_val = rand_fmt(op_profit_before_wc)
    dist_1 = rand_fmt(cash_generated + wc_changes)
    dist_2 = rand_fmt(cash_generated)
    dist_3 = rand_bracket_fmt(abs(op_profit_before_wc))

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Mathematical Reconstruction:**\n"
        f"• Cash generated from operations = Operating profit before WC + Changes in working capital\n"
        f"• {rand_fmt(cash_generated)} = Operating profit before WC + ({rand_bracket_fmt(abs(wc_changes))})\n"
        f"• Operating profit before WC = {rand_fmt(cash_generated)} - ({wc_changes})\n"
        f"  = {rand_fmt(cash_generated)} + {rand_fmt(abs(wc_changes))} = **{rand_fmt(op_profit_before_wc)}**."
    )

    hints = make_hints(
        "Set up the standard equation: Cash Generated = Operating Profit Before WC + Working Capital Change.",
        "Rearrange to solve for Operating Profit Before WC.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company)
    return finish("15_reconstructing_missing_note1_figures", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# SUBSKILLS 16 TO 25: OPERATING OUTFLOWS & INVESTING ACTIVITIES
# =====================================================================

def subskill_16_interest_paid_calculation(r: random.Random) -> Dict[str, Any]:
    """Subskill 16: Interest paid cash outflow calculation and presentation."""
    company, sector, city = pick(r, COMPANIES)
    interest_income_stmt = r.randint(48, 110) * 1000
    accrued_open = r.randint(6, 18) * 1000
    accrued_close = r.randint(5, 20) * 1000

    # Interest paid = Accrued open + Interest expense - Accrued close
    interest_paid = accrued_open + interest_income_stmt - accrued_close

    q_text = (
        f"**{company}**'s records show the following details regarding loan finance costs:\n"
        f"• Interest expense per Income Statement: {rand_fmt(interest_income_stmt)}\n"
        f"• Accrued interest on loan owing on 1 March 2025 (Opening): {rand_fmt(accrued_open)}\n"
        f"• Accrued interest on loan owing on 28 February 2026 (Closing): {rand_fmt(accrued_close)}\n\n"
        f"Calculate the actual **Interest paid** to be presented in brackets under Cash Flow from Operating Activities."
    )

    correct_str = rand_bracket_fmt(interest_paid)
    dist_1 = rand_bracket_fmt(interest_income_stmt)
    dist_2 = rand_bracket_fmt(interest_income_stmt + accrued_close - accrued_open)
    dist_3 = rand_fmt(interest_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Interest Paid Calculation:**\n"
        f"• Opening accrued interest owing: {rand_fmt(accrued_open)}\n"
        f"• Add: Interest expense incurred in current year: +{rand_fmt(interest_income_stmt)}\n"
        f"• Less: Closing accrued interest still unpaid: -{rand_fmt(accrued_close)}\n"
        f"• **Interest paid in cash** = {rand_fmt(accrued_open)} + {rand_fmt(interest_income_stmt)} - {rand_fmt(accrued_close)} = **{rand_bracket_fmt(interest_paid)}**."
    )

    hints = make_hints(
        "Pay last year's unpaid interest, pay current year's interest, but subtract what remains unpaid at year-end.",
        "Opening accrual + Income statement expense - Closing accrual = Cash paid.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("16_interest_paid_calculation", q_text, options, ans_idx, worked, hints, diag)


def subskill_17_taxation_paid_opening_closing_sars(r: random.Random) -> Dict[str, Any]:
    """Subskill 17: Taxation Paid note calculation with SARS opening and closing credit balances."""
    company, sector, city = pick(r, COMPANIES)
    sars_open = r.randint(35, 95) * 1000
    tax_expense = r.randint(180, 480) * 1000
    sars_close = r.randint(30, 85) * 1000

    # Tax paid = Opening owing + Tax expense - Closing owing
    tax_paid = sars_open + tax_expense - sars_close

    q_text = (
        f"The records of **{company}** reflect the following figures for company income tax:\n"
        f"• SARS: Income tax owing on 1 March 2025 (Credit balance): {rand_fmt(sars_open)}\n"
        f"• Income tax expense per Income Statement for 2026: {rand_fmt(tax_expense)}\n"
        f"• SARS: Income tax owing on 28 February 2026 (Credit balance): {rand_fmt(sars_close)}\n\n"
        f"Calculate the **Taxation paid** to be entered under Operating Activities on the Cash Flow Statement."
    )

    correct_str = rand_bracket_fmt(tax_paid)
    dist_1 = rand_bracket_fmt(tax_expense)
    dist_2 = rand_bracket_fmt(tax_expense + sars_close - sars_open)
    dist_3 = rand_fmt(tax_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Taxation Paid Note 4 Format:**\n"
        f"• Amount owing at beginning of year (Opening Cr): {rand_fmt(sars_open)}\n"
        f"• Amount in Income Statement (Tax expense): {rand_fmt(tax_expense)}\n"
        f"• Amount owing at end of year (Closing Cr): ({rand_fmt(sars_close)})\n"
        f"• **Taxation paid** = {rand_fmt(sars_open)} + {rand_fmt(tax_expense)} - {rand_fmt(sars_close)} = **{rand_bracket_fmt(tax_paid)}**.\n\n"
        f"Always shown in brackets as a cash outflow under Operating Activities."
    )

    hints = make_hints(
        "Use the standard Taxation Paid note: Opening owing + Current tax - Closing owing.",
        "Taxation paid is a cash outflow, so present it in brackets.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("17_taxation_paid_opening_closing_sars", q_text, options, ans_idx, worked, hints, diag)


def subskill_18_taxation_paid_ledger_reconstruction(r: random.Random) -> Dict[str, Any]:
    """Subskill 18: Deducing tax paid with debit (prepaid/refundable) balances in SARS account."""
    company, sector, city = pick(r, COMPANIES)
    # Opening balance is a Debit (SARS owes company / refund due)
    sars_open_dr = r.randint(15, 45) * 1000
    tax_expense = r.randint(220, 520) * 1000
    # Closing balance is a Credit (Company owes SARS)
    sars_close_cr = r.randint(25, 65) * 1000

    # In SARS account:
    # Debit side: Opening balance (Dr) + Bank (Tax paid)
    # Credit side: Income tax expense + Closing balance (if Dr, else Dr side has opening)
    # Dr: Opening Dr + Bank = Cr: Tax Expense + Closing Cr
    # => Bank = Tax Expense + Closing Cr - Opening Dr? Wait!
    # Let's inspect T-account:
    # SARS: Income Tax (Liability):
    # Debit: Bank (provisional tax payments)
    # Credit: Income Tax (assessed tax expense)
    # If opening is Dr (asset): opening Dr is on Debit side: Dr b/d = sars_open_dr
    # At end, Cr b/d = sars_close_cr => c/d is on Debit side: Dr c/d = sars_close_cr
    # Total on Credit side = tax_expense
    # Total on Debit side = sars_open_dr + Bank (Tax paid) - sars_close_cr = tax_expense
    # => Bank = tax_expense + sars_close_cr... wait!
    # Let's verify ledger equation:
    # Balance b/d (Dr): sars_open_dr
    # Plus Bank paid: B
    # Total Debit = sars_open_dr + B
    # Credit: Income Tax expense: tax_expense
    # Balance c/d (to give Closing Cr): closing Cr must be on Debit side of T-account!
    # Wait, if closing balance is Credit, balance b/d on 1 March next year is Credit, so c/d is on DEBIT side!
    # That means: Debit = sars_open_dr + B + sars_close_cr ? No!
    # Debit side of SARS:
    # 1. Opening balance Dr: sars_open_dr
    # 2. Bank payments: B
    # Credit side of SARS:
    # 1. Income tax expense: tax_expense
    # 2. Closing balance Dr (if debit) or on Debit side (if credit).
    # Since closing is Credit balance, Credit side has balance b/d for next year.
    # Therefore, Debit side has balance c/d: sars_close_cr.
    # So Debit = sars_open_dr + B. Credit = tax_expense + closing... wait!
    # Let's check with concrete numbers:
    # Suppose opening we had overpaid R10 000 (Dr R10 000).
    # Current tax expense is R100 000.
    # If we paid R80 000: Debit has 10 000 (open) + 80 000 (paid) = 90 000.
    # Credit has 100 000 (tax expense).
    # We still owe R10 000 (Credit balance R10 000).
    # So: Paid = Tax expense - Opening Dr - Closing Cr?
    # 100 000 - 10 000 - 10 000 = 80 000! Exactly!
    # Paid = tax_expense - sars_open_dr - sars_close_cr.
    # Let's ensure tax_paid > 0:
    tax_paid = tax_expense - sars_open_dr - sars_close_cr

    q_text = (
        f"On 1 March 2025, **{company}** had a **debit balance** of {rand_fmt(sars_open_dr)} in its "
        f"SARS: Income Tax account (an amount refundable by SARS).\n"
        f"The Income tax expense for the year ended 28 February 2026 was **{rand_fmt(tax_expense)}**.\n"
        f"On 28 February 2026, the SARS: Income Tax account reflected a **credit balance** of **{rand_fmt(sars_close_cr)}**.\n\n"
        f"What was the actual cash amount paid to SARS for income tax during the year?"
    )

    correct_str = rand_bracket_fmt(tax_paid)
    dist_1 = rand_bracket_fmt(tax_expense + sars_open_dr + sars_close_cr)
    dist_2 = rand_bracket_fmt(tax_expense)
    dist_3 = rand_fmt(tax_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**T-Account Reconstruction for SARS (Income Tax):**\n"
        f"• Opening debit balance (SARS owed company): {rand_fmt(sars_open_dr)}\n"
        f"• Income Tax Expense (Credit SARS): {rand_fmt(tax_expense)}\n"
        f"• Closing credit balance (Company owes SARS): {rand_fmt(sars_close_cr)}\n\n"
        f"**Equation:**\n"
        f"Tax Paid = Tax Expense ({rand_fmt(tax_expense)}) - Opening Debit ({rand_fmt(sars_open_dr)}) - Closing Credit ({rand_fmt(sars_close_cr)})\n"
        f"= **{rand_bracket_fmt(tax_paid)}**."
    )

    hints = make_hints(
        "A debit opening balance means the company had overpaid SARS previously (prepayment), reducing the cash needed this year.",
        "A credit closing balance means part of this year's tax remains unpaid at year-end.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("18_taxation_paid_ledger_reconstruction", q_text, options, ans_idx, worked, hints, diag)


def subskill_19_dividends_paid_ordinary_shares(r: random.Random) -> Dict[str, Any]:
    """Subskill 19: Dividends Paid Note compilation."""
    company, sector, city = pick(r, COMPANIES)
    div_open = r.randint(60, 150) * 1000
    interim_div = r.randint(80, 180) * 1000
    final_div = r.randint(90, 220) * 1000
    div_close = final_div  # The recommended final dividend declared at year end is unpaid

    # Dividends paid = Opening unpaid + Interim dividends paid in cash
    # Using formula: Opening owing + Total declared - Closing owing = div_open + (interim_div + final_div) - final_div = div_open + interim_div
    div_paid = div_open + interim_div
    total_declared = interim_div + final_div

    q_text = (
        f"The financial records of **{company}** show:\n"
        f"• Shareholders for dividends owing on 1 March 2025: {rand_fmt(div_open)}\n"
        f"• Total dividends declared during the 2026 year: {rand_fmt(total_declared)} (comprising interim dividend of {rand_fmt(interim_div)} and final dividend of {rand_fmt(final_div)})\n"
        f"• Shareholders for dividends owing on 28 February 2026: {rand_fmt(div_close)}\n\n"
        f"Calculate the **Dividends paid** figure to be shown in the Cash Flow Statement for the year."
    )

    correct_str = rand_bracket_fmt(div_paid)
    dist_1 = rand_bracket_fmt(total_declared)
    dist_2 = rand_bracket_fmt(div_open + total_declared)
    dist_3 = rand_fmt(div_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Dividends Paid Calculation (Note 3):**\n"
        f"• Amount owing at beginning of year: {rand_fmt(div_open)}\n"
        f"• Add: Total dividends declared during year: +{rand_fmt(total_declared)}\n"
        f"• Less: Amount owing at end of year: -{rand_fmt(div_close)}\n"
        f"• **Dividends paid** = {rand_fmt(div_open)} + {rand_fmt(total_declared)} - {rand_fmt(div_close)} = **{rand_bracket_fmt(div_paid)}**.\n\n"
        f"*(Notice that the amount paid equals last year's final dividend of {rand_fmt(div_open)} settled during the year plus the interim dividend of {rand_fmt(interim_div)} paid immediately).* "
    )

    hints = make_hints(
        "Use the standard Dividends Paid note: Opening owing + Total declared - Closing owing.",
        "Cash paid is always shown in brackets under Operating Activities.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("19_dividends_paid_ordinary_shares", q_text, options, ans_idx, worked, hints, diag)


def subskill_20_dividends_paid_interim_final_split(r: random.Random) -> Dict[str, Any]:
    """Subskill 20: Deducing prior year final vs interim dividends paid."""
    company, sector, city = pick(r, COMPANIES)
    prior_final_unpaid = r.randint(50, 120) * 1000
    interim_paid = r.randint(70, 160) * 1000
    total_paid = prior_final_unpaid + interim_paid

    q_text = (
        f"During the annual audit of **{company}**, the external auditor noted that the total cash outflow "
        f"for **Dividends paid** was **{rand_bracket_fmt(total_paid)}**.\n"
        f"The Balance Sheet shows Shareholders for Dividends on 1 March 2025 was **{rand_fmt(prior_final_unpaid)}**.\n\n"
        f"Assuming the prior year's declared final dividend was settled in full in April 2025, what was the "
        f"amount of the **interim dividend paid in cash** during the financial year?"
    )

    correct_val = rand_fmt(interim_paid)
    dist_1 = rand_fmt(total_paid)
    dist_2 = rand_fmt(total_paid + prior_final_unpaid)
    dist_3 = rand_bracket_fmt(interim_paid)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Deduction:**\n"
        f"• Total dividends paid in cash = {rand_fmt(total_paid)}\n"
        f"• Portion settling previous year's final dividend = {rand_fmt(prior_final_unpaid)}\n"
        f"• **Interim dividend paid** = {rand_fmt(total_paid)} - {rand_fmt(prior_final_unpaid)} = **{rand_fmt(interim_paid)}**."
    )

    hints = make_hints(
        "Total dividends paid = Prior year final dividend paid + Current year interim dividend paid.",
        "Subtract the opening liability settled from the total cash outflow.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("20_dividends_paid_interim_final_split", q_text, options, ans_idx, worked, hints, diag)


def subskill_21_net_cash_operating_activities_total(r: random.Random) -> Dict[str, Any]:
    """Subskill 21: Net Cash Flow from Operating Activities total compilation."""
    company, sector, city = pick(r, COMPANIES)
    cash_gen_ops = r.randint(1200, 2400) * 1000
    interest_paid = r.randint(40, 95) * 1000
    tax_paid = r.randint(150, 380) * 1000
    div_paid = r.randint(120, 320) * 1000

    net_operating_cf = cash_gen_ops - interest_paid - tax_paid - div_paid

    q_text = (
        f"**{company}** completed the operating section of its Cash Flow Statement:\n"
        f"• Cash generated from operations: {rand_fmt(cash_gen_ops)}\n"
        f"• Interest paid: {rand_bracket_fmt(interest_paid)}\n"
        f"• Dividends paid: {rand_bracket_fmt(div_paid)}\n"
        f"• Taxation paid: {rand_bracket_fmt(tax_paid)}\n\n"
        f"Calculate the **Net cash flow from operating activities**."
    )

    correct_str = rand_fmt(net_operating_cf) if net_operating_cf >= 0 else rand_bracket_fmt(net_operating_cf)
    dist_1 = rand_fmt(cash_gen_ops + interest_paid + tax_paid + div_paid)
    dist_2 = rand_bracket_fmt(abs(net_operating_cf))
    dist_3 = rand_fmt(cash_gen_ops - interest_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Operating Activities Net Total:**\n"
        f"• Cash generated from operations: {rand_fmt(cash_gen_ops)}\n"
        f"• Interest paid: {rand_bracket_fmt(interest_paid)}\n"
        f"• Dividends paid: {rand_bracket_fmt(div_paid)}\n"
        f"• Taxation paid: {rand_bracket_fmt(tax_paid)}\n"
        f"• **Net cash from operating activities** = {rand_fmt(cash_gen_ops)} - {rand_fmt(interest_paid)} - {rand_fmt(div_paid)} - {rand_fmt(tax_paid)} = **{correct_str}**."
    )

    hints = make_hints(
        "Subtract all three cash outflows (interest, dividends, taxation) from cash generated from operations.",
        "Net Operating Cash = Cash generated - Interest paid - Dividends paid - Tax paid.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=net_operating_cf)
    return finish("21_net_cash_operating_activities_total", q_text, options, ans_idx, worked, hints, diag)


def subskill_22_fixed_assets_purchases_additions(r: random.Random) -> Dict[str, Any]:
    """Subskill 22: Purchase of Tangible Assets outflow from Note 3."""
    company, sector, city = pick(r, COMPANIES)
    land_addition = r.randint(250, 600) * 1000
    vehicles_addition = r.randint(180, 450) * 1000
    equip_addition = r.randint(80, 220) * 1000
    total_purchases = land_addition + vehicles_addition + equip_addition

    q_text = (
        f"Note 3 (Property, Plant and Equipment) of **{company}** indicates the following additions at cost:\n"
        f"• Land and buildings purchased for cash: {rand_fmt(land_addition)}\n"
        f"• Delivery vehicles acquired for cash: {rand_fmt(vehicles_addition)}\n"
        f"• Specialized machinery purchased for cash: {rand_fmt(equip_addition)}\n\n"
        f"How is this information presented in the **Cash Flow from Investing Activities** section of the Cash Flow Statement?"
    )

    correct_str = rand_bracket_fmt(total_purchases)

    options = [
        f"Purchase of fixed assets: {correct_str} (bracketed cash outflow under Investing Activities)",
        f"Purchase of fixed assets: {rand_fmt(total_purchases)} (positive inflow under Financing Activities)",
        f"Purchase of fixed assets: {correct_str} (bracketed cash outflow under Operating Activities)",
        f"Additions to assets: {rand_fmt(land_addition)} (Land only, ignoring vehicles and machinery)",
    ]
    ans_idx = 0

    worked = (
        f"**Investing Activities Rule:**\n"
        f"1. Total capital expenditure additions = {rand_fmt(land_addition)} + {rand_fmt(vehicles_addition)} + {rand_fmt(equip_addition)} = **{rand_fmt(total_purchases)}**.\n"
        f"2. Buying non-current assets is an investing cash outflow.\n"
        f"3. Presented as **Purchase of fixed assets: {rand_bracket_fmt(total_purchases)}** under Cash Flow from Investing Activities."
    )

    hints = make_hints(
        "Capital expenditure on property, vehicles, and equipment is an investing outflow.",
        "Sum all cash additions and present in brackets under Investing Activities.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, investing_cf=-total_purchases)
    return finish("22_fixed_assets_purchases_additions", q_text, options, ans_idx, worked, hints, diag)


def subskill_23_fixed_assets_disposal_proceeds(r: random.Random) -> Dict[str, Any]:
    """Subskill 23: Proceeds from sale/disposal of fixed assets inflow."""
    company, sector, city = pick(r, COMPANIES)
    cv = r.randint(60, 180) * 1000
    profit = r.randint(12, 40) * 1000
    proceeds = cv + profit

    q_text = (
        f"**{company}** disposed of surplus manufacturing equipment. The equipment had a carrying value "
        f"of {rand_fmt(cv)} on the date of sale and was sold at a profit of {rand_fmt(profit)}.\n\n"
        f"What amount must be reported under **Cash Flow from Investing Activities** as **Proceeds from sale of fixed assets**?"
    )

    correct_str = rand_fmt(proceeds)
    dist_1 = rand_fmt(cv)
    dist_2 = rand_fmt(profit)
    dist_3 = rand_bracket_fmt(proceeds)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Proceeds from Disposal Calculation:**\n"
        f"• Carrying Value of asset sold: {rand_fmt(cv)}\n"
        f"• Add: Profit on sale: +{rand_fmt(profit)}\n"
        f"• **Proceeds from sale (Cash received)** = Carrying Value + Profit on sale\n"
        f"  = {rand_fmt(cv)} + {rand_fmt(profit)} = **{rand_fmt(proceeds)}**.\n\n"
        f"*(This cash inflow is reported as a positive figure under Investing Activities).* "
    )

    hints = make_hints(
        "Cash received = Carrying value + Profit on sale (or Carrying value - Loss on sale).",
        "Disposal proceeds are an investing cash inflow (positive, no brackets).",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("23_fixed_assets_disposal_proceeds", q_text, options, ans_idx, worked, hints, diag)


def subskill_24_fixed_deposit_investment_change(r: random.Random) -> Dict[str, Any]:
    """Subskill 24: Net change in financial assets / fixed deposit."""
    company, sector, city = pick(r, COMPANIES)
    fd_open = r.randint(150, 350) * 1000
    is_increase = r.choice([True, False])
    fd_diff = r.randint(40, 100) * 1000
    fd_close = fd_open + fd_diff if is_increase else fd_open - fd_diff

    if is_increase:
        correct_str = rand_bracket_fmt(fd_diff)
        desc = "Increase in fixed deposit (cash outflow into long-term investment)"
    else:
        correct_str = rand_fmt(fd_diff)
        desc = "Decrease / maturity of fixed deposit (cash inflow released to bank)"

    q_text = (
        f"The comparative Balance Sheets of **{company}** disclose Financial Assets (Fixed Deposit at Standard Bank):\n"
        f"• 28 February 2025: {rand_fmt(fd_open)}\n"
        f"• 28 February 2026: {rand_fmt(fd_close)}\n\n"
        f"How is this change reported in the **Cash Flow from Investing Activities** section?"
    )

    wrong_str = rand_fmt(fd_diff) if is_increase else rand_bracket_fmt(fd_diff)

    options = [
        f"{correct_str} — {desc}",
        f"{wrong_str} — Inverted cash direction",
        f"{rand_fmt(fd_close)} — Balance Sheet fixed deposit",
        f"{rand_bracket_fmt(fd_open)} — Prior year balance",
    ]
    ans_idx = 0

    worked = (
        f"**Financial Asset Analysis:**\n"
        f"• Previous investment: {rand_fmt(fd_open)} | Current investment: {rand_fmt(fd_close)}\n"
        f"• Difference: {rand_fmt(fd_diff)}.\n"
        f"{'An INCREASE in fixed deposit means the company transferred cash from current account into a long-term investment: CASH OUTFLOW under Investing: ' + rand_bracket_fmt(fd_diff) if is_increase else 'A DECREASE in fixed deposit means investment matured and cash was returned to the bank account: CASH INFLOW under Investing: ' + rand_fmt(fd_diff)}."
    )

    hints = make_hints(
        "A fixed deposit is an investment. If you invest more money, cash leaves your current account.",
        "Increase = Outflow (brackets); Decrease = Inflow (positive).",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("24_fixed_deposit_investment_change", q_text, options, ans_idx, worked, hints, diag)


def subskill_25_net_cash_investing_activities_total(r: random.Random) -> Dict[str, Any]:
    """Subskill 25: Total Cash Flow from Investing Activities."""
    company, sector, city = pick(r, COMPANIES)
    purchases = r.randint(500, 1100) * 1000
    proceeds = r.randint(80, 220) * 1000
    fd_change = -r.randint(50, 120) * 1000  # additional fixed deposit investment (outflow)

    net_investing = -purchases + proceeds + fd_change

    q_text = (
        f"**{company}** recorded the following investing activities for the financial year:\n"
        f"• Purchase of tangible non-current assets: {rand_bracket_fmt(purchases)}\n"
        f"• Proceeds from disposal of fixed assets: {rand_fmt(proceeds)}\n"
        f"• Increase in Fixed Deposit: {rand_bracket_fmt(abs(fd_change))}\n\n"
        f"Calculate the **Net cash flow from investing activities**."
    )

    correct_str = rand_bracket_fmt(abs(net_investing))
    dist_1 = rand_fmt(abs(net_investing))
    dist_2 = rand_bracket_fmt(purchases + proceeds + abs(fd_change))
    dist_3 = rand_bracket_fmt(purchases - proceeds)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Investing Activities Total Calculation:**\n"
        f"• Purchase of fixed assets: -{rand_fmt(purchases)}\n"
        f"• Proceeds from sale of fixed assets: +{rand_fmt(proceeds)}\n"
        f"• Increase in fixed deposit: -{rand_fmt(abs(fd_change))}\n"
        f"• **Net cash from investing activities** = (-{rand_fmt(purchases)}) + {rand_fmt(proceeds)} + (-{rand_fmt(abs(fd_change))})\n"
        f"  = **{correct_str}**."
    )

    hints = make_hints(
        "Net Investing Cash = -Purchases + Disposal Proceeds - Fixed Deposit Increase.",
        "Investing net cash is typically negative for an expanding company investing in capital assets.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, investing_cf=net_investing)
    return finish("25_net_cash_investing_activities_total", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_cash_vs_accrual_purpose": lambda seed, **kw: subskill_01_cash_vs_accrual_purpose(random.Random(seed)),
    "02_operating_activities_concept": lambda seed, **kw: subskill_02_operating_activities_concept(random.Random(seed)),
    "03_net_profit_before_tax_deduction": lambda seed, **kw: subskill_03_net_profit_before_tax_deduction(random.Random(seed)),
    "04_depreciation_addback_principle": lambda seed, **kw: subskill_04_depreciation_addback_principle(random.Random(seed)),
    "05_finance_cost_interest_addback": lambda seed, **kw: subskill_05_finance_cost_interest_addback(random.Random(seed)),
    "06_interest_income_adjustment": lambda seed, **kw: subskill_06_interest_income_adjustment(random.Random(seed)),
    "07_asset_disposal_loss_addback": lambda seed, **kw: subskill_07_asset_disposal_loss_addback(random.Random(seed)),
    "08_asset_disposal_profit_deduction": lambda seed, **kw: subskill_08_asset_disposal_profit_deduction(random.Random(seed)),
    "09_operating_profit_before_working_capital": lambda seed, **kw: subskill_09_operating_profit_before_working_capital(random.Random(seed)),
    "10_inventory_change_cash_flow_effect": lambda seed, **kw: subskill_10_inventory_change_cash_flow_effect(random.Random(seed)),
    "11_receivables_change_cash_flow_effect": lambda seed, **kw: subskill_11_receivables_change_cash_flow_effect(random.Random(seed)),
    "12_payables_change_cash_flow_effect": lambda seed, **kw: subskill_12_payables_change_cash_flow_effect(random.Random(seed)),
    "13_working_capital_net_change_synthesis": lambda seed, **kw: subskill_13_working_capital_net_change_synthesis(random.Random(seed)),
    "14_cash_generated_from_operations_note1": lambda seed, **kw: subskill_14_cash_generated_from_operations_note1(random.Random(seed)),
    "15_reconstructing_missing_note1_figures": lambda seed, **kw: subskill_15_reconstructing_missing_note1_figures(random.Random(seed)),
    "16_interest_paid_calculation": lambda seed, **kw: subskill_16_interest_paid_calculation(random.Random(seed)),
    "17_taxation_paid_opening_closing_sars": lambda seed, **kw: subskill_17_taxation_paid_opening_closing_sars(random.Random(seed)),
    "18_taxation_paid_ledger_reconstruction": lambda seed, **kw: subskill_18_taxation_paid_ledger_reconstruction(random.Random(seed)),
    "19_dividends_paid_ordinary_shares": lambda seed, **kw: subskill_19_dividends_paid_ordinary_shares(random.Random(seed)),
    "20_dividends_paid_interim_final_split": lambda seed, **kw: subskill_20_dividends_paid_interim_final_split(random.Random(seed)),
    "21_net_cash_operating_activities_total": lambda seed, **kw: subskill_21_net_cash_operating_activities_total(random.Random(seed)),
    "22_fixed_assets_purchases_additions": lambda seed, **kw: subskill_22_fixed_assets_purchases_additions(random.Random(seed)),
    "23_fixed_assets_disposal_proceeds": lambda seed, **kw: subskill_23_fixed_assets_disposal_proceeds(random.Random(seed)),
    "24_fixed_deposit_investment_change": lambda seed, **kw: subskill_24_fixed_deposit_investment_change(random.Random(seed)),
    "25_net_cash_investing_activities_total": lambda seed, **kw: subskill_25_net_cash_investing_activities_total(random.Random(seed)),
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

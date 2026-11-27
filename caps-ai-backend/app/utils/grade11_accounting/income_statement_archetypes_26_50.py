"""Grade 11 Accounting: Partnerships Income Statement — Archetypes 26 to 50.

Covers:
- Operating Expenses & Year-End Adjustments Part 2 (26–30)
- Depreciation, Financing & Net Profit Determination (31–40)
- Partnership Appropriation Section & Master Case (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Partnerships.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.income_statement_common import (
    PARTNERSHIP_BUSINESSES,
    bracket_fmt,
    build_accruals_prepayments_adjustment_scale_svg,
    build_partnership_income_statement_structure_svg,
    build_profit_appropriation_pie_chart_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: OPERATING EXPENSES & YEAR-END ADJUSTMENTS (PART 2)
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
    """26: Bad debts: recording additional debtors written off at year-end."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_bad = r.choice([4000, 6000, 8000, 10000])
    additional_writeoff = r.choice([2500, 3200, 4100, 5000])
    final_bad = tb_bad + additional_writeoff

    q_text = (
        f"The Trial Balance of **{biz}** shows Bad Debts of **{rand_fmt(tb_bad)}** on 28 February. "
        f"At year-end, the partners decide to write off the outstanding account of debtor M. Ndaba (**{rand_fmt(additional_writeoff)}**) as totally irrecoverable. "
        f"Calculate the total **Bad debts** expense to be presented under Operating Expenses in the Income Statement."
    )

    wrong1 = tb_bad
    wrong2 = additional_writeoff
    wrong3 = final_bad + additional_writeoff

    options = [rand_fmt(final_bad), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_bad + 2000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_bad))

    worked = (
        f"**Additional Bad Debts Write-off at Year-End**\n\n"
        f"- **Trial Balance Bad Debts**: {rand_fmt(tb_bad)}\n"
        f"- **Add Year-End Additional Write-off**: +{rand_fmt(additional_writeoff)}\n"
        f"- $\\text{{Total Bad Debts Expense}} = {rand_fmt(tb_bad)} + {rand_fmt(additional_writeoff)} = \\mathbf{{{rand_fmt(final_bad)}}}$\n"
        f"- **Balance Sheet Effect**: Debtors Control is reduced by {rand_fmt(additional_writeoff)} before calculating closing provision for bad debts."
    )

    hints = make_hints(
        "Does writing off an additional debtor increase the bad debts expense for the year?",
        f"Evaluate Yes, add the additional write-off to the trial balance figure: {rand_fmt(tb_bad)} + {rand_fmt(additional_writeoff)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Bad Debts", trial_balance_amt=tb_bad, adjustment_amt=additional_writeoff, adjustment_type="accrued")
    return finish("26_bad_debts_year_end_additional_writeoff", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Provision for bad debts adjustment: increase in provision."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    old_prov = r.choice([12000, 15000, 18000, 20000])
    increase = r.choice([3000, 4200, 5000, 6500])
    new_prov = old_prov + increase

    q_text = (
        f"The Trial Balance of **{biz}** shows Provision for Bad Debts of **{rand_fmt(old_prov)}** on 1 March 20.7. "
        f"On 28 February 20.8, the provision is adjusted to **{rand_fmt(new_prov)}** based on 5% of net debtors. "
        f"How is the adjustment of **{rand_fmt(increase)}** reported in the Statement of Comprehensive Income?"
    )

    options = [
        f"Disclosed under Operating expenses as Provision for bad debts adjustment (increase) of {rand_fmt(increase)}.",
        f"Disclosed under Other operating income as a provision adjustment of {rand_fmt(increase)}.",
        f"Deducted directly from Net Sales as {rand_fmt(increase)}.",
        f"The full new provision of {rand_fmt(new_prov)} is charged as an Operating expense.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Disclosed under Operating expenses as Provision for bad debts adjustment (increase) of {rand_fmt(increase)}.")

    worked = (
        f"**Increase in Provision for Bad Debts**\n\n"
        f"- **Opening Provision**: {rand_fmt(old_prov)}\n"
        f"- **New Required Provision**: {rand_fmt(new_prov)}\n"
        f"- **Net Adjustment**: ${rand_fmt(new_prov)} - {rand_fmt(old_prov)} = \\mathbf{{{rand_fmt(increase)}}}$ (Increase)\n"
        f"- **Accounting Treatment**: An increase in provision anticipates higher potential defaults and is debited as an **Operating Expense**.\n"
        f"- **Balance Sheet Disclosure**: The new balance of {rand_fmt(new_prov)} is deducted from Trade debtors under Trade and other receivables (Note 5)."
    )

    hints = make_hints(
        "Does an increase in provision for bad debts count as an expense or an income?",
        f"An increase is an added cost, so {rand_fmt(increase)} is an Operating expense.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("27_provision_for_bad_debts_increase_operating_expense", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Consumable stores used calculation."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_stores = r.choice([22000, 28000, 34000, 40000])
    stores_on_hand = r.choice([2500, 3500, 4500, 5500])
    stores_used = tb_stores - stores_on_hand

    q_text = (
        f"**{biz}** purchased packing material and stationery totaling **{rand_fmt(tb_stores)}** during the financial year. "
        f"A stock count on 28 February reveals consumable stores on hand valued at **{rand_fmt(stores_on_hand)}**. "
        f"What is the amount to be disclosed under Operating Expenses for **Packing materials / Consumable stores used**?"
    )

    wrong1 = tb_stores
    wrong2 = tb_stores + stores_on_hand
    wrong3 = stores_on_hand

    options = [rand_fmt(stores_used), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(stores_used + 3000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(stores_used))

    worked = (
        f"**Consumable Stores Used Calculation**\n\n"
        f"- $\\text{{Consumable Stores Used}} = \\text{{Purchases during year}} - \\text{{Stock on hand at year-end}}$\n"
        f"- $\\text{{Stores Used}} = {rand_fmt(tb_stores)} - {rand_fmt(stores_on_hand)} = \\mathbf{{{rand_fmt(stores_used)}}}$\n"
        f"- **Balance Sheet Effect**: Consumable stores on hand ({rand_fmt(stores_on_hand)}) is an inventory asset shown under Inventories (Note 4)."
    )

    hints = make_hints(
        "Do you include the unused supplies in this year's expense?",
        f"Evaluate No; subtract supplies on hand at year-end: {rand_fmt(tb_stores)} - {rand_fmt(stores_on_hand)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Consumable Stores Used", trial_balance_amt=tb_stores, adjustment_amt=stores_on_hand, adjustment_type="prepaid")
    return finish("28_consumable_stores_used_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Audit fees and accounting professional fees."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_fees = r.choice([18000, 24000, 30000, 36000])
    accrued = r.choice([6000, 8000, 10000])
    final_fees = tb_fees + accrued

    q_text = (
        f"The Trial Balance of **{biz}** shows Audit Fees paid of **{rand_fmt(tb_fees)}**. "
        f"The independent auditor's invoice for the year-end financial audit of **{rand_fmt(accrued)}** has been received but not yet recorded or paid. "
        f"What is the total **Audit fees** expense for the Income Statement?"
    )

    wrong1 = tb_fees
    wrong2 = tb_fees - accrued
    wrong3 = final_fees + accrued

    options = [rand_fmt(final_fees), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_fees + 4000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_fees))

    worked = (
        f"**Audit Fees Accrual Adjustment**\n\n"
        f"- $\\text{{Adjusted Audit Fees}} = \\text{{Fees Paid}} + \\text{{Accrued Auditor Invoice}}$\n"
        f"- $\\text{{Adjusted Audit Fees}} = {rand_fmt(tb_fees)} + {rand_fmt(accrued)} = \\mathbf{{{rand_fmt(final_fees)}}}$\n"
        f"- **Balance Sheet Effect**: Accrued expenses of {rand_fmt(accrued)} are classified as a Current Liability under Trade and other payables."
    )

    hints = make_hints(
        "Is the unpaid audit invoice for the current year added to audit fees?",
        f"Evaluate Yes, add the accrued fee: {rand_fmt(tb_fees)} + {rand_fmt(accrued)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Audit Fees", trial_balance_amt=tb_fees, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("29_audit_fees_accrual_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Loss on sale of asset disclosed under Operating Expenses."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cost = r.choice([80000, 100000, 120000])
    acc_depr = r.choice([45000, 55000, 65000])
    carrying_val = cost - acc_depr
    proceeds = r.choice([15000, 20000, 25000])
    loss = carrying_val - proceeds

    q_text = (
        f"**{biz}** disposed of obsolete office equipment. The equipment had an original cost of **{rand_fmt(cost)}** "
        f"and accumulated depreciation of **{rand_fmt(acc_depr)}** on the date of disposal. "
        f"The asset was sold for **{rand_fmt(proceeds)}** in cash. "
        f"How is the outcome of this transaction presented in the Income Statement?"
    )

    options = [
        f"Loss on sale of asset of {rand_fmt(loss)} is disclosed under Operating expenses.",
        f"Profit on sale of asset of {rand_fmt(loss)} is disclosed under Other operating income.",
        f"The proceeds of {rand_fmt(proceeds)} are shown under Other operating income.",
        f"Loss on sale of asset of {rand_fmt(loss)} is deducted from Cost of Sales.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Loss on sale of asset of {rand_fmt(loss)} is disclosed under Operating expenses.")

    worked = (
        f"**Loss on Sale of Asset Calculation**\n\n"
        f"1. **Carrying Value** = Cost ({rand_fmt(cost)}) − Accum. Depr. ({rand_fmt(acc_depr)}) = **{rand_fmt(carrying_val)}**\n"
        f"2. $\\text{{Loss on Sale}} = \\text{{Carrying Value}} - \\text{{Proceeds}}$\n"
        f"   - $\\text{{Loss on Sale}} = {rand_fmt(carrying_val)} - {rand_fmt(proceeds)} = \\mathbf{{{rand_fmt(loss)}}}$\n"
        f"3. **Presentation**: Disclosed under **Operating expenses** in the Statement of Comprehensive Income."
    )

    hints = make_hints(
        "Subtract proceeds from the carrying value on date of sale.",
        f"Carrying value is {rand_fmt(carrying_val)}. Proceeds is {rand_fmt(proceeds)}. Loss is {rand_fmt(loss)}.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("30_loss_on_sale_of_asset_operating_expense_presentation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: DEPRECIATION, FINANCING & NET PROFIT DETERMINATION
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Straight-line depreciation on vehicles/equipment."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cost = r.choice([200000, 250000, 300000, 400000])
    depr_rate = r.choice([10, 15, 20])
    depr_amt = int(cost * depr_rate / 100)

    q_text = (
        f"**{biz}** owns delivery vehicles with a cost price of **{rand_fmt(cost)}**. "
        f"Depreciation is written off at **{depr_rate}% per annum on the straight-line (cost price) method**. "
        f"Calculate the **Depreciation on vehicles** for the current financial year."
    )

    wrong1 = int(cost * (depr_rate / 100) * 0.8)
    wrong2 = int(cost * (depr_rate - 5) / 100)
    wrong3 = depr_amt + 5000

    options = [rand_fmt(depr_amt), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(depr_amt + 6000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(depr_amt))

    worked = (
        f"**Straight-Line Depreciation Calculation**\n\n"
        f"- **Method**: Fixed percentage on original cost price.\n"
        f"- $\\text{{Depreciation}} = \\text{{Cost Price}} \\times \\text{{Rate}}$\n"
        f"- $\\text{{Depreciation}} = {rand_fmt(cost)} \\times {depr_rate}\\% = \\mathbf{{{rand_fmt(depr_amt)}}}$\n"
        f"- **Income Statement**: Included under Operating expenses as part of Depreciation."
    )

    hints = make_hints(
        "Multiply the original cost price by the depreciation percentage.",
        f"Evaluate {rand_fmt(cost)} x {depr_rate}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("31_straight_line_depreciation_cost_price_method", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Diminishing balance depreciation on equipment."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cost = r.choice([150000, 180000, 200000])
    acc_depr = r.choice([40000, 50000, 60000])
    carrying_val = cost - acc_depr
    depr_rate = r.choice([10, 15, 20])
    depr_amt = int(carrying_val * depr_rate / 100)

    q_text = (
        f"The Fixed Asset Register of **{biz}** shows Equipment at cost of **{rand_fmt(cost)}** "
        f"with Accumulated Depreciation on 1 March 20.7 of **{rand_fmt(acc_depr)}**. "
        f"Depreciation is provided at **{depr_rate}% per annum on the diminishing balance (carrying value) method**. "
        f"Calculate the **Depreciation on equipment** for the year ended 28 February 20.8."
    )

    wrong_straight_line = int(cost * depr_rate / 100)  # Common error: applied on cost
    wrong2 = int(carrying_val * (depr_rate - 5) / 100)
    wrong3 = depr_amt + 3000

    options = [rand_fmt(depr_amt), rand_fmt(wrong_straight_line), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(depr_amt + 4000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(depr_amt))

    worked = (
        f"**Diminishing Balance Depreciation Calculation**\n\n"
        f"1. $\\text{{Beginning Carrying Value}} = \\text{{Cost}} - \\text{{Accumulated Depreciation}}$\n"
        f"   - $\\text{{Carrying Value}} = {rand_fmt(cost)} - {rand_fmt(acc_depr)} = {rand_fmt(carrying_val)}$\n"
        f"2. $\\text{{Depreciation}} = \\text{{Carrying Value}} \\times \\text{{Rate}}$\n"
        f"   - $\\text{{Depreciation}} = {rand_fmt(carrying_val)} \\times {depr_rate}\\% = \\mathbf{{{rand_fmt(depr_amt)}}}$\n"
        f"- *(Common Trap: Calculating on cost gives {rand_fmt(wrong_straight_line)}, which is incorrect for diminishing balance!)*"
    )

    hints = make_hints(
        "Subtract accumulated depreciation from cost before applying the percentage.",
        f"Compute Carrying Value = Cost - Accumulated Depreciation, then multiply by {depr_rate}%.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("32_diminishing_balance_carrying_value_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Pro-rata depreciation on new assets bought partway through the year."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    new_asset_cost = r.choice([60000, 80000, 100000, 120000])
    depr_rate = 20
    months = r.choice([3, 6, 9])
    month_name = {3: "1 December", 6: "1 September", 9: "1 June"}[months]

    depr_amt = int(new_asset_cost * (depr_rate / 100) * (months / 12))

    q_text = (
        f"On {month_name} 20.7, **{biz}** purchased new store equipment for **{rand_fmt(new_asset_cost)}**. "
        f"The financial year ends on 28 February 20.8. "
        f"Depreciation is written off at {depr_rate}% per annum on cost. "
        f"Calculate the **pro-rata depreciation** on this new equipment for the current financial year."
    )

    full_year = int(new_asset_cost * depr_rate / 100)
    w1 = full_year
    w2 = int(new_asset_cost * (depr_rate / 100) * ((12 - months) / 12))
    w3 = depr_amt + 2000

    options = [rand_fmt(depr_amt), rand_fmt(w1), rand_fmt(w2), rand_fmt(w3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(depr_amt + 1500 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(depr_amt))

    worked = (
        f"**Pro-Rata Depreciation on New Asset Addition**\n\n"
        f"- **Purchase Date**: {month_name} 20.7\n"
        f"- **Financial Year-End**: 28 February 20.8\n"
        f"- **Period Owned**: {months} months ({months}/12)\n"
        f"- **Pro-Rata Depreciation Formula**:\n"
        f"  $$\\text{{Depreciation}} = \\text{{Cost}} \\times \\text{{Rate}} \\times \\frac{{\\text{{Months}}}}{{12}}$$\n"
        f"  $$\\text{{Depreciation}} = {rand_fmt(new_asset_cost)} \\times {depr_rate}\\% \\times \\frac{{{months}}}{{12}} = \\mathbf{{{rand_fmt(depr_amt)}}}$$"
    )

    hints = make_hints(
        "Count the number of months the asset was owned in this financial year.",
        f"Evaluate From {month_name} to 28 Feb is {months} months. Multiply {rand_fmt(new_asset_cost)} x {depr_rate}% x {months}/12 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("33_pro_rata_depreciation_mid_year_addition", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Total depreciation calculation across multiple asset categories."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    veh_depr = r.choice([35000, 42000, 50000])
    equip_depr = r.choice([18000, 22000, 26000])
    total_depr = veh_depr + equip_depr

    q_text = (
        f"At financial year-end, the accountant for **{biz}** calculates:\n"
        f"- Depreciation on Delivery Vehicles: **{rand_fmt(veh_depr)}**\n"
        f"- Depreciation on Office Equipment: **{rand_fmt(equip_depr)}**\n\n"
        f"What is the single combined **Depreciation** expense to be entered in the Operating Expenses section of the Income Statement?"
    )

    wrong1 = veh_depr
    wrong2 = equip_depr
    wrong3 = total_depr + 10000

    options = [rand_fmt(total_depr), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(total_depr + 5000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(total_depr))

    worked = (
        f"**Combined Depreciation Line Item**\n\n"
        f"- In the published Statement of Comprehensive Income, all depreciation from various asset classes is combined into a single line item:\n"
        f"- $\\text{{Total Depreciation}} = \\text{{Vehicles}} ({rand_fmt(veh_depr)}) + \\text{{Equipment}} ({rand_fmt(equip_depr)}) = \\mathbf{{{rand_fmt(total_depr)}}}$\n"
        f"- Detailed breakdown per asset class is disclosed in the **Fixed Assets Note (Note 3)**."
    )

    hints = make_hints(
        "Add together the depreciation on vehicles and equipment.",
        f"Evaluate {rand_fmt(veh_depr)} + {rand_fmt(equip_depr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("34_total_depreciation_line_item_aggregation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Operating Profit determination (Operating Income - Operating Expenses)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    gross_operating_income = r.choice([480000, 560000, 640000, 720000])
    operating_expenses = r.choice([250000, 290000, 330000, 380000])
    operating_profit = gross_operating_income - operating_expenses

    q_text = (
        f"The Statement of Comprehensive Income of **{biz}** shows:\n"
        f"- Gross Operating Income: **{rand_fmt(gross_operating_income)}**\n"
        f"- Total Operating Expenses: **{rand_fmt(operating_expenses)}**\n\n"
        f"Calculate the **Operating Profit**."
    )

    wrong1 = gross_operating_income + operating_expenses
    wrong2 = operating_expenses
    wrong3 = operating_profit + 25000

    options = [rand_fmt(operating_profit), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(operating_profit + 20000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(operating_profit))

    worked = (
        f"**Operating Profit Calculation**\n\n"
        f"- $\\text{{Operating Profit}} = \\text{{Gross Operating Income}} - \\text{{Total Operating Expenses}}$\n"
        f"- $\\text{{Operating Profit}} = {rand_fmt(gross_operating_income)} - {rand_fmt(operating_expenses)} = \\mathbf{{{rand_fmt(operating_profit)}}}$\n"
        f"- **Significance**: Reflects pure trading performance before considering interest received or interest paid."
    )

    hints = make_hints(
        "Subtract total operating expenses from gross operating income.",
        f"Evaluate {rand_fmt(gross_operating_income)} - {rand_fmt(operating_expenses)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, operating_expenses=operating_expenses, operating_profit=operating_profit)
    return finish("35_operating_profit_calculation_from_operating_income_and_expenses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Interest Income: bank account and fixed deposit."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_interest = r.choice([6000, 8000, 10000])
    accrued_fd = r.choice([2000, 3000, 4000])
    total_int_income = tb_interest + accrued_fd

    q_text = (
        f"Interest Income in the Trial Balance of **{biz}** is **{rand_fmt(tb_interest)}**. "
        f"Interest on a fixed deposit at Nedbank of **{rand_fmt(accrued_fd)}** has matured but is not yet credited to the bank statement. "
        f"Where and at what amount is **Interest income** presented in the Statement of Comprehensive Income?"
    )

    options = [
        f"Disclosed separately after Operating profit as Interest income of {rand_fmt(total_int_income)}.",
        f"Disclosed under Other operating income as {rand_fmt(total_int_income)}.",
        f"Deducted from Interest expense under Operating expenses.",
        f"Added directly to Sales Revenue.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Disclosed separately after Operating profit as Interest income of {rand_fmt(total_int_income)}.")

    worked = (
        f"**Interest Income Presentation & Accrual Adjustment**\n\n"
        f"- $\\text{{Total Interest Income}} = \\text{{Trial Balance}} ({rand_fmt(tb_interest)}) + \\text{{Accrued Interest}} ({rand_fmt(accrued_fd)}) = \\mathbf{{{rand_fmt(total_int_income)}}}$\n"
        f"- **Presentation Rule**: Interest income is **not** part of operating profit; it is added immediately below Operating Profit in the financing section."
    )

    hints = make_hints(
        "Is interest income included in Operating profit or added below it?",
        f"Evaluate It is added after Operating profit: {rand_fmt(tb_interest)} + {rand_fmt(accrued_fd)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, interest_income=total_int_income)
    return finish("36_interest_income_separate_financing_presentation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Financing Costs / Interest Expense: interest on loan."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loan_principal = r.choice([200000, 300000, 400000])
    interest_rate = r.choice([10, 12, 14])
    annual_interest = int(loan_principal * interest_rate / 100)
    tb_interest_paid = int(annual_interest * 0.75)  # 9 months paid
    accrued = annual_interest - tb_interest_paid  # 3 months accrued

    q_text = (
        f"**{biz}** has a Mortgage Loan of **{rand_fmt(loan_principal)}** from Standard Bank at **{interest_rate}% per annum**. "
        f"The Trial Balance shows Interest on Loan paid of **{rand_fmt(tb_interest_paid)}**. "
        f"Calculate the total **Interest expense (Financing costs)** to be deducted in the Income Statement."
    )

    wrong1 = tb_interest_paid
    wrong2 = accrued
    wrong3 = annual_interest + accrued

    options = [rand_fmt(annual_interest), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(annual_interest + 4000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(annual_interest))

    worked = (
        f"**Financing Costs / Interest Expense Calculation**\n\n"
        f"- **Full 12-Month Interest Obligation**: ${rand_fmt(loan_principal)} \\times {interest_rate}\\% = \\mathbf{{{rand_fmt(annual_interest)}}}$\n"
        f"- **Interest Paid (Trial Balance)**: {rand_fmt(tb_interest_paid)}\n"
        f"- **Accrued Interest Owing**: ${rand_fmt(annual_interest)} - {rand_fmt(tb_interest_paid)} = {rand_fmt(accrued)}$\n"
        f"- **Income Statement Presentation**: The full 12-month expense of **{rand_fmt(annual_interest)}** is shown in brackets as Interest expense / Financing costs."
    )

    hints = make_hints(
        "Calculate the full 12 months' interest on the loan.",
        f"Evaluate {rand_fmt(loan_principal)} x {interest_rate}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Interest Expense", trial_balance_amt=tb_interest_paid, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("37_interest_expense_financing_costs_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Net profit for the year calculation."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    operating_profit = r.choice([280000, 340000, 420000])
    interest_income = r.choice([12000, 16000, 20000])
    interest_expense = r.choice([25000, 32000, 40000])

    net_profit = operating_profit + interest_income - interest_expense

    q_text = (
        f"The lower section of the Income Statement of **{biz}** reveals:\n"
        f"- Operating Profit: **{rand_fmt(operating_profit)}**\n"
        f"- Interest Income: **{rand_fmt(interest_income)}**\n"
        f"- Interest Expense: **{bracket_fmt(interest_expense)}**\n\n"
        f"Calculate the **Net Profit for the year** to be transferred to the Appropriation Account."
    )

    wrong1 = operating_profit - interest_income - interest_expense
    wrong2 = operating_profit + interest_income + interest_expense
    wrong3 = net_profit + 15000

    options = [rand_fmt(net_profit), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(net_profit + 12000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(net_profit))

    worked = (
        f"**Net Profit for the Year Calculation**\n\n"
        f"- **Formula**: $\\text{{Net Profit}} = \\text{{Operating Profit}} + \\text{{Interest Income}} - \\text{{Interest Expense}}$\n"
        f"- $\\text{{Net Profit}} = {rand_fmt(operating_profit)} + {rand_fmt(interest_income)} - {rand_fmt(interest_expense)} = \\mathbf{{{rand_fmt(net_profit)}}}$\n"
        f"- **Next Step**: This Net Profit of {rand_fmt(net_profit)} is transferred to the Partnership Appropriation Account."
    )

    hints = make_hints(
        "Add interest income to operating profit, then subtract interest expense.",
        f"Evaluate {rand_fmt(operating_profit)} + {rand_fmt(interest_income)} - {rand_fmt(interest_expense)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, operating_profit=operating_profit, interest_income=interest_income, interest_expense=interest_expense, net_profit=net_profit)
    return finish("38_net_profit_calculation_operating_financing_integration", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Distinguishing operating vs financing activities in partnership results."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In analyzing the financial performance of **{biz}**, why does CAPS require **Operating Profit** "
        f"to be calculated and disclosed separately before adding Interest Income and subtracting Interest Expense?"
    )

    options = [
        "To allow stakeholders to evaluate the profitability of core trading operations independently of how the business is funded or financed.",
        "Because interest paid to banks is not a real business expense.",
        "Because SARS exempts financing income from partnership taxation.",
        "To ensure that interest paid to partners is deducted before calculating Gross Profit.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("To allow stakeholders to evaluate the profitability of core trading operations independently of how the business is funded or financed.")

    worked = (
        f"**Operating vs Financing Activities Rationale**\n\n"
        f"- **Operating Profit**: Evaluates how effectively management converts trading stock and operational resources into operating earnings.\n"
        f"- **Financing Costs**: Depend on the capital structure and debt gearing chosen by the partners. Separating them allows meaningful comparison with competitor businesses regardless of debt levels."
    )

    hints = make_hints(
        "Why is trading profit separated from loan interest?",
        "It separates operational trading efficiency from financing decisions.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("39_distinguishing_operating_vs_financing_activities", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Multi-adjustment scenario: 6 simultaneous year-end adjustments."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_expenses = r.choice([220000, 260000, 300000])

    # 6 Adjustments:
    # 1. Accrued salary: +R10 000
    # 2. Prepaid insurance: -R4 000
    # 3. Accrued water: +R3 000
    # 4. Consumable stores on hand: -R2 500
    # 5. Additional bad debts: +R3 500
    # 6. Depreciation: +R25 000
    net_adj = 10000 - 4000 + 3000 - 2500 + 3500 + 25000  # = +35000
    final_expenses = tb_expenses + net_adj

    q_text = (
        f"The accountant of **{biz}** reviews total pre-adjustment Operating Expenses of **{rand_fmt(tb_expenses)}** and processes 6 year-end adjustments:\n"
        f"1. Accrued salaries: +R10 000\n"
        f"2. Prepaid insurance: −R4 000\n"
        f"3. Accrued water and electricity: +R3 000\n"
        f"4. Packing material on hand: −R2 500\n"
        f"5. Additional bad debts written off: +R3 500\n"
        f"6. Depreciation for the year: +R25 000\n\n"
        f"Calculate the final **Total Operating Expenses** for the Income Statement."
    )

    w1 = tb_expenses + 10000 + 4000 + 3000 + 2500 + 3500 + 25000  # Added all
    w2 = tb_expenses + net_adj - 10000
    w3 = final_expenses + 5000

    options = [rand_fmt(final_expenses), rand_fmt(w1), rand_fmt(w2), rand_fmt(w3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_expenses + 8000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_expenses))

    worked = (
        f"**Multi-Adjustment Expense Consolidation**\n\n"
        f"- **Pre-adjustment Expenses**: {rand_fmt(tb_expenses)}\n"
        f"- **Net Adjustments**:\n"
        f"  - Salaries (+10 000) − Insurance (−4 000) + Water (+3 000) − Stores (−2 500) + Bad debts (+3 500) + Depreciation (+25 000) = **+{rand_fmt(net_adj)}**\n"
        f"- $\\text{{Total Operating Expenses}} = {rand_fmt(tb_expenses)} + {rand_fmt(net_adj)} = \\mathbf{{{rand_fmt(final_expenses)}}}$"
    )

    hints = make_hints(
        "Add accruals and depreciation; deduct prepayments and stock on hand.",
        f"Evaluate Net adjustment is +R35 000: {rand_fmt(tb_expenses)} + R35 000 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, operating_expenses=final_expenses)
    return finish("40_multi_adjustment_expense_consolidation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: PARTNERSHIP APPROPRIATION SECTION & COMPREHENSIVE MASTER CASE
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Purpose and structure of the Partnership Appropriation Account."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In partnership accounting, what is the specific role and function of the **Appropriation Account** "
        f"in the Statement of Comprehensive Income?"
    )

    options = [
        "It distributes the Net Profit among partners according to the partnership agreement (interest on capital, partner salaries, bonuses, and remaining profit share).",
        "It calculates the taxable income owed to the South African Revenue Service (SARS) by the partnership as a company.",
        "It records operational expenses incurred during ordinary daily sales transactions.",
        "It is used exclusively to record capital contributions when a new partner joins the firm.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("It distributes the Net Profit among partners according to the partnership agreement (interest on capital, partner salaries, bonuses, and remaining profit share).")

    worked = (
        f"**Partnership Appropriation Account Principles**\n\n"
        f"- **Purpose**: To divide and allocate Net Profit among the partners based on their contractual agreement.\n"
        f"- **Order of Distribution**:\n"
        f"  1. Interest on Capital (compensates for capital invested).\n"
        f"  2. Partners' Salaries / Allowances (compensates for time and management effort).\n"
        f"  3. Partners' Bonuses (incentivizes performance).\n"
        f"  4. Remaining Profit/Loss (shared in the agreed profit-sharing ratio)."
    )

    hints = make_hints(
        "Does the business keep the profit, or is it divided among the partners?",
        "The Appropriation account divides Net Profit among partners via interest, salaries, and profit share.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2)
    return finish("41_partnership_appropriation_account_purpose_and_structure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Primary distribution: Interest on partners' capital balances."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap_p1 = r.choice([300000, 400000, 500000])
    cap_p2 = r.choice([200000, 250000, 300000])
    int_rate = r.choice([8, 10, 12])

    int_p1 = int(cap_p1 * int_rate / 100)
    int_p2 = int(cap_p2 * int_rate / 100)
    tot_int = int_p1 + int_p2

    q_text = (
        f"The partnership agreement of **{biz}** stipulates that partners are entitled to **{int_rate}% interest per annum on capital balances**. "
        f"On 1 March 20.7, Capital accounts were: **{p1}: {rand_fmt(cap_p1)}** and **{p2}: {rand_fmt(cap_p2)}**. "
        f"Neither partner changed their capital during the year. "
        f"Calculate the **Total Interest on Capital** to be appropriated from Net Profit."
    )

    wrong1 = int_p1
    wrong2 = int_p2
    wrong3 = tot_int + 5000

    options = [rand_fmt(tot_int), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(tot_int + 4000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(tot_int))

    worked = (
        f"**Interest on Capital Distribution**\n\n"
        f"- **{p1}**: ${rand_fmt(cap_p1)} \\times {int_rate}\\% = {rand_fmt(int_p1)}$\n"
        f"- **{p2}**: ${rand_fmt(cap_p2)} \\times {int_rate}\\% = {rand_fmt(int_p2)}$\n"
        f"- $\\text{{Total Interest on Capital}} = {rand_fmt(int_p1)} + {rand_fmt(int_p2)} = \\mathbf{{{rand_fmt(tot_int)}}}$\n"
        f"- **Accounting Impact**: Appropriated from Net Profit and credited to each partner's Current Account."
    )

    hints = make_hints(
        "Calculate interest separately for each partner and add them together.",
        f"Evaluate {rand_fmt(cap_p1)} x {int_rate}% = {rand_fmt(int_p1)}. {rand_fmt(cap_p2)} x {int_rate}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2, interest_p1=int_p1, interest_p2=int_p2)
    return finish("42_primary_distribution_interest_on_partners_capital", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Primary distribution: Partners' annual salary allowances."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    monthly_sal_p1 = r.choice([10000, 12000, 15000])
    annual_sal_p2 = r.choice([80000, 100000, 120000])
    annual_sal_p1 = monthly_sal_p1 * 12
    tot_salaries = annual_sal_p1 + annual_sal_p2

    q_text = (
        f"In **{biz}**, partner **{p1}** manages day-to-day operations and is entitled to a salary of **{rand_fmt(monthly_sal_p1)} per month**. "
        f"Partner **{p2}** is entitled to an annual salary allowance of **{rand_fmt(annual_sal_p2)}**. "
        f"What is the **Total Partners' Salaries** allocation in the Appropriation section for the year?"
    )

    wrong1 = monthly_sal_p1 + annual_sal_p2  # Forgot to multiply p1 by 12
    wrong2 = annual_sal_p1
    wrong3 = tot_salaries + 20000

    options = [rand_fmt(tot_salaries), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(tot_salaries + 15000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(tot_salaries))

    worked = (
        f"**Partners' Salaries Appropriation**\n\n"
        f"- **{p1} Annual Salary**: ${rand_fmt(monthly_sal_p1)} \\times 12 = {rand_fmt(annual_sal_p1)}$\n"
        f"- **{p2} Annual Salary**: {rand_fmt(annual_sal_p2)}\n"
        f"- $\\text{{Total Partners' Salaries}} = {rand_fmt(annual_sal_p1)} + {rand_fmt(annual_sal_p2)} = \\mathbf{{{rand_fmt(tot_salaries)}}}$\n"
        f"- **Crucial Examination Rule**: Partners' salaries are **NOT** operating expenses of the business; they are an appropriation (distribution) of profit!"
    )

    hints = make_hints(
        "Make sure to convert monthly salaries to full annual figures.",
        f"Evaluate {p1} gets {rand_fmt(monthly_sal_p1)} x 12 = {rand_fmt(annual_sal_p1)}. Add {p2}'s {rand_fmt(annual_sal_p2)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2, salary_p1=annual_sal_p1, salary_p2=annual_sal_p2)
    return finish("43_primary_distribution_partners_salary_allowances", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Primary distribution: Partners' bonuses based on performance."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    operating_profit = r.choice([300000, 400000, 500000])
    bonus_rate = r.choice([5, 10])
    bonus_amt = int(operating_profit * bonus_rate / 100)

    q_text = (
        f"Partner **{p1}** is entitled to an incentive bonus of **{bonus_rate}% of Operating Profit** for exceeding annual sales targets. "
        f"Operating Profit for the year is **{rand_fmt(operating_profit)}**. "
        f"How much bonus is allocated to {p1} in the Appropriation Account?"
    )

    wrong1 = int(operating_profit * (bonus_rate - 2) / 100)
    wrong2 = int(round(operating_profit * bonus_rate / 115))
    wrong3 = bonus_amt + 5000

    options = [rand_fmt(bonus_amt), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(bonus_amt + 3000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(bonus_amt))

    worked = (
        f"**Partner Bonus Allocation**\n\n"
        f"- $\\text{{Partner Bonus}} = \\text{{Operating Profit}} \\times \\text{{Bonus Rate}}$\n"
        f"- $\\text{{Partner Bonus}} = {rand_fmt(operating_profit)} \\times {bonus_rate}\\% = \\mathbf{{{rand_fmt(bonus_amt)}}}$\n"
        f"- **Accounting Treatment**: Allocated in the Appropriation Account and credited to {p1}'s Current Account."
    )

    hints = make_hints(
        "Multiply Operating Profit by the bonus percentage.",
        f"Evaluate {rand_fmt(operating_profit)} x {bonus_rate}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2)
    return finish("44_primary_distribution_partners_performance_bonus", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Final distribution: Remaining profit shared in agreed ratio."""
    r = random.Random(seed)
    biz, p1, p2, _, r1, r2 = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = r.choice([320000, 360000, 400000, 450000])
    total_primary = int(net_profit * 0.6)
    remaining_profit = net_profit - total_primary

    share_p1 = int(remaining_profit * r1)
    share_p2 = remaining_profit - share_p1

    ratio_str = f"{int(r1*10)}:{int(r2*10)}"

    q_text = (
        f"**{biz}** earned a Net Profit of **{rand_fmt(net_profit)}** for the year. "
        f"Primary allocations (Interest on capital and Partners' salaries) totaled **{rand_fmt(total_primary)}**. "
        f"The remaining profit is shared between **{p1}** and **{p2}** in the ratio of **{ratio_str}**. "
        f"Calculate the **remaining profit share for {p1}**."
    )

    wrong1 = share_p2
    wrong2 = remaining_profit // 2
    wrong3 = share_p1 + 10000

    options = [rand_fmt(share_p1), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(share_p1 + 8000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(share_p1))

    worked = (
        f"**Remaining Profit Sharing Calculation**\n\n"
        f"1. $\\text{{Remaining Profit}} = \\text{{Net Profit}} - \\text{{Primary Allocations}}$\n"
        f"   - $\\text{{Remaining Profit}} = {rand_fmt(net_profit)} - {rand_fmt(total_primary)} = {rand_fmt(remaining_profit)}$\n"
        f"2. **{p1}'s Share ({ratio_str} ratio)**:\n"
        f"   - $\\text{{Share}} = {rand_fmt(remaining_profit)} \\times {r1} = \\mathbf{{{rand_fmt(share_p1)}}}$\n"
        f"- *(Note: {p2}'s share is {rand_fmt(share_p2)})*."
    )

    hints = make_hints(
        "Subtract primary allocations from Net Profit, then apply the ratio.",
        "Subtract primary salary/interest allocations from Net Profit, then multiply the remaining profit by the partner share ratio.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2, net_profit=net_profit, share_p1=share_p1, share_p2=share_p2)
    return finish("45_final_distribution_remaining_profit_shared_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Final distribution: Handling a remaining loss when primary allocations exceed Net Profit."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = r.choice([160000, 180000, 200000])
    primary_allocations = net_profit + r.choice([30000, 40000, 50000])  # exceeds profit
    remaining_loss = primary_allocations - net_profit
    loss_share_each = remaining_loss // 2  # equal sharing

    q_text = (
        f"**{biz}** earned a Net Profit of **{rand_fmt(net_profit)}**. "
        f"However, the partnership agreement's primary allowances (salaries and interest on capital) total **{rand_fmt(primary_allocations)}**. "
        f"The partners share profits and losses equally. "
        f"How is this deficit handled in the Appropriation Account?"
    )

    options = [
        f"The resulting remaining deficit of {rand_fmt(remaining_loss)} is shared equally as a deduction of {rand_fmt(loss_share_each)} from each partner's Current Account.",
        f"The primary allowances are cancelled and the net profit of {rand_fmt(net_profit)} is shared equally.",
        f"The business borrows {rand_fmt(remaining_loss)} from the bank to fund the difference.",
        f"The deficit is carried forward as a trade loss to the next financial year.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The resulting remaining deficit of {rand_fmt(remaining_loss)} is shared equally as a deduction of {rand_fmt(loss_share_each)} from each partner's Current Account.")

    worked = (
        f"**Appropriation Deficit / Remaining Loss Rule**\n\n"
        f"- **CAPS & GAAP Principle**: Primary entitlements (interest and salaries) must be credited in full per the partnership agreement, even if they exceed Net Profit.\n"
        f"- **Deficit**: $\\text{{Net Profit}} ({rand_fmt(net_profit)}) - \\text{{Primary Allowances}} ({rand_fmt(primary_allocations)}) = \\mathbf{{{bracket_fmt(remaining_loss)}}}$\n"
        f"- **Sharing the Loss**: The deficit of {rand_fmt(remaining_loss)} is distributed in the agreed profit/loss sharing ratio ({rand_fmt(loss_share_each)} each), reducing the partners' final current account credits."
    )

    hints = make_hints(
        "Do partners still receive their agreed salaries and interest if profit is low?",
        f"Yes, full allowances are credited, and the remaining deficit ({rand_fmt(remaining_loss)}) is shared as a loss.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2, net_profit=net_profit)
    return finish("46_appropriation_remaining_deficit_distribution", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Handling an overall Net Loss for the financial year."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_loss = r.choice([40000, 60000, 80000, 100000])
    loss_each = net_loss // 2

    q_text = (
        f"Due to difficult trading conditions, **{biz}** suffered a **Net Loss of {rand_fmt(net_loss)}** for the year ended 28 February. "
        f"The partnership agreement contains no provision for salaries or interest during loss-making years. "
        f"The partners share profits and losses equally. "
        f"How is this Net Loss recorded in the Appropriation Account and posted to the General Ledger?"
    )

    options = [
        f"The Appropriation Account is debited with the net loss of {rand_fmt(net_loss)}, and {rand_fmt(loss_each)} is debited to each partner's Current Account.",
        f"The net loss of {rand_fmt(net_loss)} is credited to the Capital accounts of the partners.",
        f"The net loss is transferred to Bad Debts expense under Operating expenses.",
        f"The net loss is paid immediately by SARS as a tax refund.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The Appropriation Account is debited with the net loss of {rand_fmt(net_loss)}, and {rand_fmt(loss_each)} is debited to each partner's Current Account.")

    worked = (
        f"**Partnership Net Loss Appropriation**\n\n"
        f"- **Debit**: Appropriation Account ({rand_fmt(net_loss)})\n"
        f"- **Credit**: Profit and Loss Account ({rand_fmt(net_loss)})\n"
        f"- **Distribution**: Debited to each partner's Current Account in the agreed profit/loss ratio:\n"
        f"  - Dr Current Account: {p1} ({rand_fmt(loss_each)})\n"
        f"  - Dr Current Account: {p2} ({rand_fmt(loss_each)})\n"
        f"  - Cr Appropriation Account ({rand_fmt(net_loss)})"
    )

    hints = make_hints(
        "Does a net loss increase or reduce a partner's Current Account balance?",
        f"A net loss reduces equity, so each partner's Current Account is debited for {rand_fmt(loss_each)}.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, net_profit=-net_loss)
    return finish("47_partnership_appropriation_with_net_loss", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Tracing Appropriation line items into Partners' Current Accounts Note (Note 8)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"How do the items from the Partnership Appropriation Account flow into **Note 8 (Current Accounts of Partners)** "
        f"in the Balance Sheet Notes?"
    )

    options = [
        "Salaries, Interest on Capital, Bonuses, and Primary Share of Profit are all credited to the Current Account, while Drawings during the year are debited.",
        "Salaries and Interest are debited to Current Accounts, while Drawings are credited.",
        "Appropriation items flow into Note 3 (Fixed Assets) rather than Note 8.",
        "Drawings are added to Net Profit in Note 8 to increase retained equity.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Salaries, Interest on Capital, Bonuses, and Primary Share of Profit are all credited to the Current Account, while Drawings during the year are debited.")

    worked = (
        f"**Tracing Appropriation into Note 8 (Current Accounts)**\n\n"
        f"- **Structure of Note 8**:\n"
        f"  - Opening balance on 1 March\n"
        f"  - **+ Profit per Income Statement (Appropriation)**:\n"
        f"    - Salaries\n"
        f"    - Interest on capital\n"
        f"    - Bonus\n"
        f"    - Remaining share of profit\n"
        f"  - **− Drawings during the year**\n"
        f"  - **= Closing balance on 28 February**"
    )

    hints = make_hints(
        "Do partnership earnings increase (credit) or decrease (debit) the Current Account?",
        "All earnings credit the Current Account; drawings debit it.",
        worked,
    )

    d_spec = build_profit_appropriation_pie_chart_svg(r, business_name=biz, p1_name=p1, p2_name=p2)
    return finish("48_tracing_appropriation_into_partners_current_accounts_note", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Tracing Net Profit into Statement of Changes in Equity."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = r.choice([250000, 320000, 410000])

    q_text = (
        f"In **{biz}**, the Statement of Comprehensive Income yields a Net Profit of **{rand_fmt(net_profit)}**. "
        f"Where is this total figure directly entered in the financial statements hierarchy?"
    )

    options = [
        f"It is transferred directly into the Partnership Appropriation Account, and the resulting distributed earnings are reflected in the Statement of Changes in Equity under Partners' Current Accounts.",
        f"It is entered directly as Cash and cash equivalents under Current Assets in the Balance Sheet without passing through equity.",
        f"It is added directly to Creditors Control under Current Liabilities as an undistributed debt owed to trade suppliers.",
        f"It is credited directly to the Vehicles tangible fixed asset account to offset annual diminishing-balance depreciation.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"It is transferred directly into the Partnership Appropriation Account, and the resulting distributed earnings are reflected in the Statement of Changes in Equity under Partners' Current Accounts.")

    worked = (
        f"**Financial Statement Integration Sequence**\n\n"
        f"1. **Statement of Comprehensive Income**: Calculates Net Profit for the year ({rand_fmt(net_profit)}).\n"
        f"2. **Appropriation Section**: Distributes the Net Profit between {p1} and {p2}.\n"
        f"3. **Statement of Changes in Equity & Note 8**: Adjusts the partners' Current Account balances (Equity).\n"
        f"4. **Statement of Financial Position (Balance Sheet)**: Combines Capital and Current Accounts into Total Owner's Equity."
    )

    hints = make_hints(
        "Does Net Profit go to the Appropriation Account first before reaching the Balance Sheet equity?",
        "Yes, Net Profit flows into Appropriation, then into Note 8 and Owner's Equity.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, net_profit=net_profit)
    return finish("49_tracing_net_profit_into_statement_of_changes_in_equity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: pre-adjustment trial balance to Appropriation."""
    r = random.Random(seed)
    biz, p1, p2, city, r1, r2 = pick(r, PARTNERSHIP_BUSINESSES)

    sales = r.choice([1200000, 1500000, 1800000])
    cost_of_sales = int(sales * 0.6)  # 60% COS
    gross_profit = sales - cost_of_sales

    rent_inc = 72000
    disc_rec = 12000
    other_income = rent_inc + disc_rec
    gross_op_income = gross_profit + other_income

    operating_expenses = int(gross_op_income * 0.5)
    operating_profit = gross_op_income - operating_expenses

    interest_income = 14000
    interest_expense = 28000
    net_profit = operating_profit + interest_income - interest_expense

    # Appropriation
    cap_int = 36000
    salaries = 120000
    primary_tot = cap_int + salaries
    remaining = net_profit - primary_tot

    q_text = (
        f"**{biz}** ({p1} & {p2}) in {city} presents complete year-end figures on 28 February:\n"
        f"- Sales: **{rand_fmt(sales)}** | Cost of sales: **{bracket_fmt(cost_of_sales)}**\n"
        f"- Other operating income: **{rand_fmt(other_income)}**\n"
        f"- Total operating expenses: **{bracket_fmt(operating_expenses)}**\n"
        f"- Interest income: **{rand_fmt(interest_income)}** | Interest expense: **{bracket_fmt(interest_expense)}**\n"
        f"- Total primary partner allocations (Salaries & Interest): **{rand_fmt(primary_tot)}**\n\n"
        f"Calculate the **Final Net Profit** and the **Remaining Shared Profit** to be split between the partners."
    )

    correct_str = f"Net Profit: {rand_fmt(net_profit)} | Remaining Shared Profit: {rand_fmt(remaining)}"
    w1_str = f"Net Profit: {rand_fmt(operating_profit)} | Remaining Shared Profit: {rand_fmt(operating_profit - primary_tot)}"
    w2_str = f"Net Profit: {rand_fmt(net_profit)} | Remaining Shared Profit: {rand_fmt(net_profit)}"
    w3_str = f"Net Profit: {rand_fmt(gross_op_income)} | Remaining Shared Profit: {rand_fmt(remaining)}"

    options = [correct_str, w1_str, w2_str, w3_str]
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Comprehensive Master Case Calculation ({biz})**\n\n"
        f"1. **Gross Profit** = {rand_fmt(sales)} − {rand_fmt(cost_of_sales)} = {rand_fmt(gross_profit)}\n"
        f"2. **Gross Operating Income** = {rand_fmt(gross_profit)} + {rand_fmt(other_income)} = {rand_fmt(gross_op_income)}\n"
        f"3. **Operating Profit** = {rand_fmt(gross_op_income)} − {rand_fmt(operating_expenses)} = {rand_fmt(operating_profit)}\n"
        f"4. **Net Profit for the Year** = {rand_fmt(operating_profit)} + {rand_fmt(interest_income)} − {rand_fmt(interest_expense)} = **{rand_fmt(net_profit)}**\n"
        f"5. **Remaining Shared Profit** = {rand_fmt(net_profit)} − Primary Allocations ({rand_fmt(primary_tot)}) = **{rand_fmt(remaining)}**"
    )

    hints = make_hints(
        "Follow the multi-step income statement flow down to Net Profit, then subtract primary allocations.",
        f"Evaluate Net Profit is {rand_fmt(net_profit)}. Deduct {rand_fmt(primary_tot)} primary allocations carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=sales, cost_of_sales=cost_of_sales, gross_profit=gross_profit, other_income=other_income, operating_expenses=operating_expenses, operating_profit=operating_profit, interest_income=interest_income, interest_expense=interest_expense, net_profit=net_profit)
    return finish("50_comprehensive_partnership_income_statement_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_bad_debts_year_end_additional_writeoff": arch_26,
    "27_provision_for_bad_debts_increase_operating_expense": arch_27,
    "28_consumable_stores_used_adjustment": arch_28,
    "29_audit_fees_accrual_adjustment": arch_29,
    "30_loss_on_sale_of_asset_operating_expense_presentation": arch_30,
    "31_straight_line_depreciation_cost_price_method": arch_31,
    "32_diminishing_balance_carrying_value_depreciation": arch_32,
    "33_pro_rata_depreciation_mid_year_addition": arch_33,
    "34_total_depreciation_line_item_aggregation": arch_34,
    "35_operating_profit_calculation_from_operating_income_and_expenses": arch_35,
    "36_interest_income_separate_financing_presentation": arch_36,
    "37_interest_expense_financing_costs_calculation": arch_37,
    "38_net_profit_calculation_operating_financing_integration": arch_38,
    "39_distinguishing_operating_vs_financing_activities": arch_39,
    "40_multi_adjustment_expense_consolidation": arch_40,
    "41_partnership_appropriation_account_purpose_and_structure": arch_41,
    "42_primary_distribution_interest_on_partners_capital": arch_42,
    "43_primary_distribution_partners_salary_allowances": arch_43,
    "44_primary_distribution_partners_performance_bonus": arch_44,
    "45_final_distribution_remaining_profit_shared_ratio": arch_45,
    "46_appropriation_remaining_deficit_distribution": arch_46,
    "47_partnership_appropriation_with_net_loss": arch_47,
    "48_tracing_appropriation_into_partners_current_accounts_note": arch_48,
    "49_tracing_net_profit_into_statement_of_changes_in_equity": arch_49,
    "50_comprehensive_partnership_income_statement_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

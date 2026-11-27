"""Grade 11 Accounting: Value Added Tax (VAT) — Archetypes 26 to 50.

Covers:
- Allowable Deductions, Bad Debts & Fringe Benefits (26–30)
- Recording VAT in Subsidiary Journals & General Ledger (31–40)
- VAT Control Account, SARS Settlement, Internal Control & Master Case (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Value added tax.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.vat_common import (
    BUSINESS_NAMES,
    CUSTOMER_NAMES,
    SUPPLIER_NAMES,
    build_vat_100_15_115_triangle_svg,
    build_vat_control_t_account_svg,
    build_vat_tax_flow_mechanism_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: ALLOWABLE DEDUCTIONS, BAD DEBTS & FRINGE BENEFITS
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
    """26: Allowable Input VAT on commercial delivery vehicles."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supp = pick(r, SUPPLIER_NAMES)
    vehicle_cost_excl = r.choice([200000, 240000, 280000, 320000])
    vat = int(vehicle_cost_excl * 0.15)
    total_cost = vehicle_cost_excl + vat

    q_text = (
        f"**{biz}** purchases a single-cab delivery bakkie from **{supp}** for **{rand_fmt(total_cost)}** (including {rand_fmt(vat)} VAT) "
        f"to transport trading inventory to retail customers. "
        f"How much Input VAT may the business claim from SARS on this purchase?"
    )

    options = [
        f"{rand_fmt(vat)} (The full 15% Input VAT can be claimed because commercial delivery vehicles and goods bakkies qualify as allowable capital assets under VAT legislation).",
        "R0 (Motor vehicles of any kind are strictly barred from input tax deductions).",
        f"{rand_fmt(vat // 2)} (Only 50% of the VAT is claimable on commercial delivery bakkies).",
        f"{rand_fmt(int(vat * 0.15))} (Only an additional 15% surcharge can be claimed).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(vat)} (The full 15% Input VAT can be claimed because commercial delivery vehicles and goods bakkies qualify as allowable capital assets under VAT legislation).")

    worked = (
        f"**Commercial Vehicles vs Passenger Vehicles for VAT**\n\n"
        f"- **SARS Statutory Distinction**: Goods vehicles (single-cab bakkies, panel vans, trucks, delivery scooters) are **allowable** because they are constructed solely or mainly for the carriage of goods.\n"
        f"- **Input VAT Claim**: The full **{rand_fmt(vat)}** ({rand_fmt(total_cost)} × 15/115) is claimed back as Input VAT in the month of purchase.\n"
        f"- **Asset Cost Capitalized**: The vehicle is recorded in the Vehicles asset account at the exclusive cost of **{rand_fmt(vehicle_cost_excl)}**."
    )

    hints = make_hints(
        "Is a single-cab delivery bakkie considered a passenger car or a goods vehicle?",
        "It is a commercial goods vehicle, so 100% of the input VAT can be claimed.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz, purchases_excl=vehicle_cost_excl, sales_excl=vehicle_cost_excl * 2)
    return finish("26_allowable_input_vat_commercial_delivery_vehicles", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Prohibited Input VAT: club membership fees and staff recreation."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    club_fee = r.choice([4600, 6900, 9200, 11500])  # inclusive
    vat = int(club_fee * 15 / 115)
    excl = club_fee - vat

    q_text = (
        f"**{biz}** pays an annual corporate golf club membership fee of **{rand_fmt(club_fee)}** (including {rand_fmt(vat)} VAT) "
        f"to facilitate informal networking for the business partners. "
        f"What is the allowable Input VAT deduction that may be claimed from SARS?"
    )

    options = [
        "R0 (Section 17(2)(b) of the VAT Act expressly prohibits any Input VAT deduction on club fees, subscriptions, or recreational sporting facilities).",
        f"{rand_fmt(vat)} (The full 15% VAT can be claimed because it promotes corporate networking).",
        f"{rand_fmt(vat // 2)} (A standard 50% recreational apportionment is allowed).",
        f"{rand_fmt(excl)} (The exclusive fee portion is claimed as input tax).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("R0 (Section 17(2)(b) of the VAT Act expressly prohibits any Input VAT deduction on club fees, subscriptions, or recreational sporting facilities).")

    worked = (
        f"**Prohibited Input VAT: Club Fees & Recreation**\n\n"
        f"- **SARS Legal Rule**: Section 17(2)(b) denies input tax deduction for membership fees or subscriptions of any club, society, or association of a sporting, social, or recreational nature.\n"
        f"- **Accounting Impact**: The entire payment of **{rand_fmt(club_fee)}** is debited to General Expenses / Subscriptions as an operational cost."
    )

    hints = make_hints(
        "Does SARS permit input VAT on golf or social club memberships?",
        "No; club and recreational fees are prohibited from input VAT deductions.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=excl)
    return finish("27_prohibited_input_vat_club_fees_and_recreation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Input VAT relief on bad debts written off."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cust = pick(r, CUSTOMER_NAMES)
    debt_amt = r.choice([4600, 6900, 9200, 11500, 13800])  # inclusive of 15% VAT
    vat_relief = int(debt_amt * 15 / 115)
    bad_debt_net = debt_amt - vat_relief

    q_text = (
        f"Debtor **{cust}** owes **{biz}** an amount of **{rand_fmt(debt_amt)}** (including 15% VAT). "
        f"The debtor has been declared insolvent and the business writes off the entire account as irrecoverable. "
        f"How much VAT relief can the business claim back from SARS as Input VAT in the General Journal?"
    )

    wrong1 = int(round(debt_amt * 0.15))
    wrong2 = debt_amt
    wrong3 = 0

    options = [rand_fmt(vat_relief), rand_fmt(wrong1), rand_fmt(wrong2), "R0"]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(vat_relief + 200 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(vat_relief))

    worked = (
        f"**Input VAT Relief on Bad Debts Written Off**\n\n"
        f"- **Rationale**: When the sale was originally made, the business accounted for Output VAT on the full credit amount. Since the debtor never paid, the business is entitled to recover that VAT from SARS.\n"
        f"- **VAT Relief Formula**: $\\text{{VAT Relief}} = \\text{{Debt Written Off}} \\times \\frac{{15}}{{115}}$\n"
        f"- $\\text{{VAT Relief}} = {rand_fmt(debt_amt)} \\times \\frac{{15}}{{115}} = \\mathbf{{{rand_fmt(vat_relief)}}}$\n"
        f"- **General Journal Entry**:\n"
        f"  - Debit: Bad Debts ({rand_fmt(bad_debt_net)})\n"
        f"  - Debit: VAT Control ({rand_fmt(vat_relief)})\n"
        f"  - Credit: Debtors Control / {cust} ({rand_fmt(debt_amt)})"
    )

    hints = make_hints(
        "Does the business get back the VAT it paid when writing off a bad debt?",
        f"Yes; calculate the VAT component using 15/115: {rand_fmt(debt_amt)} x 15 / 115.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=bad_debt_net)
    return finish("28_input_vat_relief_on_bad_debts_written_off", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Reversal of VAT relief on recovered bad debts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cust = pick(r, CUSTOMER_NAMES)
    recovered_cash = r.choice([2300, 4600, 6900, 9200])  # inclusive
    vat_output = int(recovered_cash * 15 / 115)
    net_income = recovered_cash - vat_output

    q_text = (
        f"**{cust}**, whose outstanding debt was previously written off as bad, unexpectedly pays **{rand_fmt(recovered_cash)}** in cash to **{biz}**. "
        f"How must the VAT portion of this bad debt recovery be recorded in the Cash Receipts Journal?"
    )

    options = [
        f"The VAT portion of {rand_fmt(vat_output)} must be credited to the VAT Control Account as Output VAT payable to SARS, and {rand_fmt(net_income)} is credited to Bad Debts Recovered.",
        f"The full {rand_fmt(recovered_cash)} is credited to Bad Debts Recovered; no VAT is accounted for since it was already written off.",
        f"VAT Control is debited for {rand_fmt(vat_output)} to reduce future tax payments.",
        f"The full {rand_fmt(recovered_cash)} is credited directly to the customer's personal loan account.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The VAT portion of {rand_fmt(vat_output)} must be credited to the VAT Control Account as Output VAT payable to SARS, and {rand_fmt(net_income)} is credited to Bad Debts Recovered.")

    worked = (
        f"**Bad Debts Recovered VAT Mechanism**\n\n"
        f"- When previously written-off debt is recovered, the VAT relief previously claimed must now be paid back to SARS as **Output VAT**.\n"
        f"- **Output VAT Component**: ${rand_fmt(recovered_cash)} \\times \\frac{{15}}{{115}} = \\mathbf{{{rand_fmt(vat_output)}}}$\n"
        f"- **Cash Receipts Journal Posting**:\n"
        f"  - Debit: Bank ({rand_fmt(recovered_cash)})\n"
        f"  - Credit: Bad Debts Recovered ({rand_fmt(net_income)})\n"
        f"  - Credit: VAT Control ({rand_fmt(vat_output)})"
    )

    hints = make_hints(
        "When cash is recovered from a written-off debtor, does SARS require the VAT back?",
        f"Yes, the VAT component ({rand_fmt(vat_output)}) must be credited as Output VAT.",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=net_income)
    return finish("29_reversal_of_vat_relief_on_recovered_bad_debts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Output VAT on fringe benefits provided to employees."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    fringe_val = r.choice([6000, 8000, 10000, 12000])  # determined value of private vehicle use
    vat_on_fringe = int(round(fringe_val * 15 / 115))

    q_text = (
        f"**{biz}** grants an employee the private use of a company-owned motor vehicle. "
        f"The monthly taxable fringe benefit value determined under the Income Tax Act is **{rand_fmt(fringe_val)}**. "
        f"Under South African VAT regulations, how must the business account for VAT on this fringe benefit?"
    )

    options = [
        f"The business must account for Output VAT of {rand_fmt(vat_on_fringe)} ({rand_fmt(fringe_val)} × 15/115) payable to SARS, credited to the VAT Control Account.",
        f"The business claims Input VAT of {rand_fmt(vat_on_fringe)} from SARS as an employee incentive.",
        f"Fringe benefits are completely exempt from Value Added Tax under all circumstances.",
        f"Output VAT is charged at 15% on the original purchase price of the vehicle every month.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"The business must account for Output VAT of {rand_fmt(vat_on_fringe)} ({rand_fmt(fringe_val)} × 15/115) payable to SARS, credited to the VAT Control Account.")

    worked = (
        f"**Fringe Benefit VAT Principles (SARS)**\n\n"
        f"- **Deemed Supply**: The provision of an employee fringe benefit (such as private use of a business vehicle or asset) is deemed to be a taxable supply of services by the employer.\n"
        f"- **VAT Treatment**: The employer must pay **Output VAT** to SARS based on the taxable fringe benefit value.\n"
        f"- **Output VAT**: ${rand_fmt(fringe_val)} \\times \\frac{{15}}{{115}} = \\mathbf{{{rand_fmt(vat_on_fringe)}}}$\n"
        f"- **General Journal Entry**: Dr Salaries / Fringe Benefit Expense, Cr VAT Control."
    )

    hints = make_hints(
        "Does a company pay Output VAT or claim Input VAT on employee fringe benefits?",
        "Providing private benefits is deemed a taxable supply, so the employer pays Output VAT.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("30_output_vat_on_fringe_benefits_motor_vehicles", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: RECORDING VAT IN SUBSIDIARY JOURNALS & GENERAL LEDGER
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Cash Receipts Journal (CRJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    sales_excl = r.choice([20000, 40000, 60000, 80000])
    vat_output = int(sales_excl * 0.15)
    bank_incl = sales_excl + vat_output

    q_text = (
        f"**{biz}** sells merchandise for cash. The cash register tape at the end of the day totals **{rand_fmt(bank_incl)}** (inclusive of 15% VAT). "
        f"How is this transaction entered in the columns of the **Cash Receipts Journal (CRJ)**?"
    )

    options = [
        f"Bank column: {rand_fmt(bank_incl)} | Sales column: {rand_fmt(sales_excl)} | Output VAT column: {rand_fmt(vat_output)}",
        f"Bank column: {rand_fmt(sales_excl)} | Sales column: {rand_fmt(bank_incl)} | Input VAT column: {rand_fmt(vat_output)}",
        f"Bank column: {rand_fmt(bank_incl)} | Sales column: {rand_fmt(bank_incl)} | Output VAT column: R0",
        f"Bank column: {rand_fmt(vat_output)} | Sales column: {rand_fmt(sales_excl)} | Debtors Control column: {rand_fmt(bank_incl)}",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Bank column: {rand_fmt(bank_incl)} | Sales column: {rand_fmt(sales_excl)} | Output VAT column: {rand_fmt(vat_output)}")

    worked = (
        f"**Cash Receipts Journal Column Entries**\n\n"
        f"- **Bank (Total Cash Received)**: **{rand_fmt(bank_incl)}** (Debit Bank in General Ledger)\n"
        f"- **Sales (Exclusive Selling Price)**: **{rand_fmt(sales_excl)}** (Credit Sales in General Ledger)\n"
        f"- **Output VAT (Tax Portion)**: **{rand_fmt(vat_output)}** (Credit VAT Control in General Ledger)\n"
        f"- **Check**: Bank ({rand_fmt(bank_incl)}) = Sales ({rand_fmt(sales_excl)}) + Output VAT ({rand_fmt(vat_output)})"
    )

    hints = make_hints(
        "Does Bank receive the inclusive or exclusive amount?",
        f"Bank receives the full inclusive amount ({rand_fmt(bank_incl)}), while Sales is credited with exclusive ({rand_fmt(sales_excl)}).",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=30000, output_vat=vat_output)
    return finish("31_crj_vat_recording_cash_and_services_rendered", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Cash Payments Journal (CPJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supp = pick(r, SUPPLIER_NAMES)
    stock_excl = r.choice([15000, 30000, 45000, 60000])
    vat_input = int(stock_excl * 0.15)
    bank_payment = stock_excl + vat_input

    q_text = (
        f"**{biz}** pays **{supp}** via electronic funds transfer (EFT) **{rand_fmt(bank_payment)}** (including 15% VAT) for new trading stock. "
        f"What are the corresponding column entries in the **Cash Payments Journal (CPJ)**?"
    )

    options = [
        f"Bank: {rand_fmt(bank_payment)} | Trading Stock: {rand_fmt(stock_excl)} | Input VAT: {rand_fmt(vat_input)}",
        f"Bank: {rand_fmt(stock_excl)} | Trading Stock: {rand_fmt(bank_payment)} | Output VAT: {rand_fmt(vat_input)}",
        f"Bank: {rand_fmt(bank_payment)} | Trading Stock: {rand_fmt(bank_payment)} | Input VAT: R0",
        f"Bank: {rand_fmt(vat_input)} | Trading Stock: {rand_fmt(stock_excl)} | Creditors Control: {rand_fmt(bank_payment)}",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Bank: {rand_fmt(bank_payment)} | Trading Stock: {rand_fmt(stock_excl)} | Input VAT: {rand_fmt(vat_input)}")

    worked = (
        f"**Cash Payments Journal (CPJ) Column Breakdown**\n\n"
        f"- **Bank (Total EFT Outflow)**: **{rand_fmt(bank_payment)}** (Credit Bank in General Ledger)\n"
        f"- **Trading Stock (Exclusive Asset Cost)**: **{rand_fmt(stock_excl)}** (Debit Trading Stock)\n"
        f"- **Input VAT (Claimable Tax)**: **{rand_fmt(vat_input)}** (Debit VAT Control)\n"
        f"- **Dual Balancing**: Debit ({rand_fmt(stock_excl)} + {rand_fmt(vat_input)}) = Credit ({rand_fmt(bank_payment)})"
    )

    hints = make_hints(
        "How is the payment split between trading stock and input tax?",
        f"Trading stock gets the exclusive cost ({rand_fmt(stock_excl)}) and Input VAT gets the tax ({rand_fmt(vat_input)}).",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=vat_input, output_vat=40000)
    return finish("32_cpj_vat_recording_inventory_and_operational_expenses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Debtors Journal (DJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cust = pick(r, CUSTOMER_NAMES)
    sales_excl = r.choice([10000, 18000, 26000, 34000])
    vat_output = int(sales_excl * 0.15)
    debtor_total = sales_excl + vat_output

    q_text = (
        f"**{biz}** sells merchandise on credit to **{cust}** for **{rand_fmt(debtor_total)}** (including 15% VAT). "
        f"Which entry correctly reflects this transaction in the **Debtors Journal (DJ)** and General Ledger posting?"
    )

    options = [
        f"Debtors Control column is debited for {rand_fmt(debtor_total)}, Sales column is credited for {rand_fmt(sales_excl)}, and Output VAT column is credited for {rand_fmt(vat_output)}.",
        f"Debtors Control column is debited for {rand_fmt(sales_excl)}, Sales is credited for {rand_fmt(debtor_total)}, and Input VAT is debited for {rand_fmt(vat_output)}.",
        f"Sales column is debited for {rand_fmt(debtor_total)}, Debtors Control is credited for {rand_fmt(debtor_total)}, with zero VAT.",
        f"Bank is debited for {rand_fmt(debtor_total)} and VAT Control is credited for {rand_fmt(vat_output)}.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Debtors Control column is debited for {rand_fmt(debtor_total)}, Sales column is credited for {rand_fmt(sales_excl)}, and Output VAT column is credited for {rand_fmt(vat_output)}.")

    worked = (
        f"**Debtors Journal (DJ) Recording Principles**\n\n"
        f"- **Debtors Control (Asset increase)**: **{rand_fmt(debtor_total)}** (The debtor owes the full gross inclusive amount).\n"
        f"- **Sales (Income increase)**: **{rand_fmt(sales_excl)}** (Exclusive selling price credited to Sales).\n"
        f"- **Output VAT (Liability increase)**: **{rand_fmt(vat_output)}** (Tax collected on behalf of SARS credited to VAT Control)."
    )

    hints = make_hints(
        "Does the debtor owe the inclusive or exclusive amount?",
        f"The debtor owes the full inclusive total ({rand_fmt(debtor_total)}). Sales gets exclusive ({rand_fmt(sales_excl)}).",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=25000, output_vat=vat_output)
    return finish("33_dj_vat_recording_credit_sales_to_debtors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Debtors Allowances Journal (DAJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cust = pick(r, CUSTOMER_NAMES)
    allow_incl = r.choice([2300, 3450, 4600, 5750])  # inclusive
    vat_reversal = int(allow_incl * 15 / 115)
    allow_excl = allow_incl - vat_reversal

    q_text = (
        f"**{cust}** returns damaged merchandise to **{biz}**. "
        f"A credit note is issued for **{rand_fmt(allow_incl)}** (including 15% VAT). "
        f"How is this recorded in the **Debtors Allowances Journal (DAJ)** and posted to the General Ledger?"
    )

    options = [
        f"Debit Debtors Allowances ({rand_fmt(allow_excl)}), Debit VAT Control ({rand_fmt(vat_reversal)} to reverse Output VAT), and Credit Debtors Control ({rand_fmt(allow_incl)}).",
        f"Debit Debtors Control ({rand_fmt(allow_incl)}), Credit Debtors Allowances ({rand_fmt(allow_excl)}), and Credit VAT Control ({rand_fmt(vat_reversal)}).",
        f"Debit Bank ({rand_fmt(allow_incl)}) and Credit Trading Stock ({rand_fmt(allow_excl)}).",
        f"Debit Debtors Allowances ({rand_fmt(allow_incl)}) and Credit Debtors Control ({rand_fmt(allow_incl)}) with no VAT adjustment.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Debit Debtors Allowances ({rand_fmt(allow_excl)}), Debit VAT Control ({rand_fmt(vat_reversal)} to reverse Output VAT), and Credit Debtors Control ({rand_fmt(allow_incl)}).")

    worked = (
        f"**Debtors Allowances Journal (DAJ) VAT Reversal**\n\n"
        f"- When goods are returned or price reductions granted, the Output VAT previously recognized must be reduced (reversed).\n"
        f"- **Debit Debtors Allowances (Expense/Contra-income)**: **{rand_fmt(allow_excl)}**\n"
        f"- **Debit VAT Control (Reduces Output VAT Liability)**: **{rand_fmt(vat_reversal)}**\n"
        f"- **Credit Debtors Control (Reduces Asset)**: **{rand_fmt(allow_incl)}**"
    )

    hints = make_hints(
        "Does returning goods reduce the Output VAT the business owes to SARS?",
        f"Yes, VAT Control is debited for {rand_fmt(vat_reversal)} to reverse the previously recorded Output VAT.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=vat_reversal, output_vat=30000)
    return finish("34_daj_vat_recording_returns_and_price_reductions", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Creditors Journal (CJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supp = pick(r, SUPPLIER_NAMES)
    cost_excl = r.choice([24000, 36000, 48000, 60000])
    vat_input = int(cost_excl * 0.15)
    creditor_total = cost_excl + vat_input

    q_text = (
        f"**{biz}** buys trading stock on credit from **{supp}** for an invoice total of **{rand_fmt(creditor_total)}** (inclusive of 15% VAT). "
        f"How is this entered in the **Creditors Journal (CJ)**?"
    )

    options = [
        f"Creditors Control is credited for {rand_fmt(creditor_total)}, Trading Stock is debited for {rand_fmt(cost_excl)}, and Input VAT is debited for {rand_fmt(vat_input)}.",
        f"Creditors Control is credited for {rand_fmt(cost_excl)}, Trading Stock is debited for {rand_fmt(creditor_total)}, and Output VAT is credited for {rand_fmt(vat_input)}.",
        f"Bank is credited for {rand_fmt(creditor_total)} and Trading Stock is debited for {rand_fmt(creditor_total)}.",
        f"Trading Stock is credited for {rand_fmt(cost_excl)} and Creditors Control is debited for {rand_fmt(creditor_total)}.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Creditors Control is credited for {rand_fmt(creditor_total)}, Trading Stock is debited for {rand_fmt(cost_excl)}, and Input VAT is debited for {rand_fmt(vat_input)}.")

    worked = (
        f"**Creditors Journal (CJ) Recording Breakdown**\n\n"
        f"- **Creditors Control (Liability increase)**: **{rand_fmt(creditor_total)}** (We owe the supplier the full inclusive total).\n"
        f"- **Trading Stock (Asset increase)**: **{rand_fmt(cost_excl)}** (Net purchase cost).\n"
        f"- **Input VAT (Tax claimable)**: **{rand_fmt(vat_input)}** (Debited to VAT Control).\n"
        f"- **Balancing Invariant**: Total Debits ({rand_fmt(cost_excl)} + {rand_fmt(vat_input)}) = Total Credit ({rand_fmt(creditor_total)})."
    )

    hints = make_hints(
        "Does the creditor account include or exclude VAT?",
        f"Creditors Control includes the full invoice amount ({rand_fmt(creditor_total)}). Input VAT is debited for {rand_fmt(vat_input)}.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=vat_input, output_vat=50000)
    return finish("35_cj_vat_recording_credit_purchases_from_creditors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Creditors Allowances Journal (CAJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supp = pick(r, SUPPLIER_NAMES)
    return_incl = r.choice([2300, 3450, 4600, 6900])  # inclusive
    vat_reversal = int(return_incl * 15 / 115)
    return_excl = return_incl - vat_reversal

    q_text = (
        f"**{biz}** returns unsuitable trading stock to creditor **{supp}**, receiving a debit note for **{rand_fmt(return_incl)}** (including 15% VAT). "
        f"How is this recorded in the **Creditors Allowances Journal (CAJ)**?"
    )

    options = [
        f"Creditors Control is debited for {rand_fmt(return_incl)}, Trading Stock is credited for {rand_fmt(return_excl)}, and VAT Control is credited for {rand_fmt(vat_reversal)} (reversing Input VAT).",
        f"Creditors Control is credited for {rand_fmt(return_incl)}, Trading Stock is debited for {rand_fmt(return_excl)}, and Input VAT is debited for {rand_fmt(vat_reversal)}.",
        f"Bank is debited for {rand_fmt(return_incl)} and Trading Stock is credited for {rand_fmt(return_incl)}.",
        f"Trading Stock is credited for {rand_fmt(return_incl)} and Creditors Control is debited for {rand_fmt(return_incl)} with no VAT entry.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Creditors Control is debited for {rand_fmt(return_incl)}, Trading Stock is credited for {rand_fmt(return_excl)}, and VAT Control is credited for {rand_fmt(vat_reversal)} (reversing Input VAT).")

    worked = (
        f"**Creditors Allowances Journal (CAJ) Posting Logic**\n\n"
        f"- When goods are returned to a supplier, the Input VAT previously claimed must be reversed (credited).\n"
        f"- **Debit Creditors Control (Reduces Liability)**: **{rand_fmt(return_incl)}**\n"
        f"- **Credit Trading Stock (Reduces Inventory Asset)**: **{rand_fmt(return_excl)}**\n"
        f"- **Credit VAT Control (Reduces Input VAT / Reversal)**: **{rand_fmt(vat_reversal)}**"
    )

    hints = make_hints(
        "Does returning purchases to a supplier increase or reduce claimable input VAT?",
        f"It reduces claimable input VAT, so VAT Control is credited for {rand_fmt(vat_reversal)}.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=35000, output_vat=vat_reversal)
    return finish("36_caj_vat_recording_returns_to_creditors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Petty Cash Journal (PCJ) VAT recording."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    voucher_incl = r.choice([230, 345, 460, 575, 690])  # inclusive
    vat = int(voucher_incl * 15 / 115)
    tea_excl = voucher_incl - vat

    q_text = (
        f"The petty cashier at **{biz}** pays **{rand_fmt(voucher_incl)}** (cash till slip including 15% VAT) for office tea and coffee supplies for staff. "
        f"How is this entered in the **Petty Cash Journal (PCJ)**?"
    )

    options = [
        f"Petty Cash column is credited for {rand_fmt(voucher_incl)}, Staff Refreshments is debited for {rand_fmt(tea_excl)}, and Input VAT is debited for {rand_fmt(vat)}.",
        f"Petty Cash column is credited for {rand_fmt(tea_excl)}, Staff Refreshments is debited for {rand_fmt(voucher_incl)}, and Output VAT is credited for {rand_fmt(vat)}.",
        f"Petty Cash is credited for {rand_fmt(voucher_incl)} and Staff Refreshments is debited for {rand_fmt(voucher_incl)} with no VAT claimed.",
        f"Bank is credited for {rand_fmt(voucher_incl)} and Drawings is debited for {rand_fmt(voucher_incl)}.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Petty Cash column is credited for {rand_fmt(voucher_incl)}, Staff Refreshments is debited for {rand_fmt(tea_excl)}, and Input VAT is debited for {rand_fmt(vat)}.")

    worked = (
        f"**Petty Cash Journal (PCJ) VAT Recording**\n\n"
        f"- Minor operational supplies (tea, coffee, cleaning soap for staff) are ordinary business expenses with a valid tax invoice/till slip.\n"
        f"- **Credit Petty Cash**: **{rand_fmt(voucher_incl)}**\n"
        f"- **Debit Staff Refreshments (Exclusive)**: **{rand_fmt(tea_excl)}**\n"
        f"- **Debit Input VAT (Claimable)**: **{rand_fmt(vat)}**"
    )

    hints = make_hints(
        "Can a business claim input VAT on petty cash purchases supported by tax slips?",
        f"Yes, split the payment into the exclusive expense ({rand_fmt(tea_excl)}) and claimable Input VAT ({rand_fmt(vat)}).",
        worked,
    )

    d_spec = build_vat_100_15_115_triangle_svg(r, exclusive_amt=tea_excl)
    return finish("37_pcj_vat_recording_petty_cash_payments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: General Journal (GJ) VAT recording: owner drawings of trading stock."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    partner_name = partners.split("&")[0].strip()
    cost_price = r.choice([2000, 3000, 4000, 5000, 6000])
    vat_output = int(cost_price * 0.15)
    drawings_total = cost_price + vat_output

    q_text = (
        f"Partner **{partner_name}** takes trading stock with a cost price of **{rand_fmt(cost_price)}** from **{biz}** for personal family use. "
        f"How must this transaction be recorded in the **General Journal** under South African VAT requirements?"
    )

    options = [
        f"Debit Drawings ({rand_fmt(drawings_total)}), Credit Trading Stock ({rand_fmt(cost_price)}), and Credit VAT Control ({rand_fmt(vat_output)} as Output VAT on cost price).",
        f"Debit Drawings ({rand_fmt(cost_price)}), Credit Trading Stock ({rand_fmt(cost_price)}), with zero VAT entry.",
        f"Debit Trading Stock ({rand_fmt(cost_price)}), Credit Drawings ({rand_fmt(drawings_total)}), and Credit Input VAT ({rand_fmt(vat_output)}).",
        f"Debit Bank ({rand_fmt(drawings_total)}) and Credit Sales ({rand_fmt(cost_price)}).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Debit Drawings ({rand_fmt(drawings_total)}), Credit Trading Stock ({rand_fmt(cost_price)}), and Credit VAT Control ({rand_fmt(vat_output)} as Output VAT on cost price).")

    worked = (
        f"**Owner Drawings of Stock VAT Requirement (SARS)**\n\n"
        f"- When goods are purchased for the business, Input VAT was originally claimed. "
        f"If the owner withdraws stock for personal consumption, that input tax must be neutralized by accounting for **Output VAT** on the cost price.\n"
        f"- **Credit Trading Stock (Cost)**: **{rand_fmt(cost_price)}**\n"
        f"- **Credit VAT Control (Output VAT)**: {rand_fmt(cost_price)} × 0.15 = **{rand_fmt(vat_output)}**\n"
        f"- **Debit Drawings (Total Equity Reduction)**: {rand_fmt(cost_price)} + {rand_fmt(vat_output)} = **{rand_fmt(drawings_total)}**"
    )

    hints = make_hints(
        "Does the business have to pay Output VAT when an owner takes stock for personal use?",
        f"Yes, Output VAT is calculated on the cost price ({rand_fmt(vat_output)}), and Drawings is debited for {rand_fmt(drawings_total)}.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=20000, output_vat=vat_output)
    return finish("38_gj_vat_recording_owner_drawings_of_trading_stock", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: General Journal (GJ) VAT recording: donations of stock to charity."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cost_price = r.choice([3000, 4000, 5000, 8000])
    vat_output = int(cost_price * 0.15)
    donation_total = cost_price + vat_output

    q_text = (
        f"**{biz}** donates trading stock costing **{rand_fmt(cost_price)}** to a local community orphanage. "
        f"Under the VAT Act, how must this donation be accounted for in the General Journal?"
    )

    options = [
        f"Debit Donations ({rand_fmt(donation_total)}), Credit Trading Stock ({rand_fmt(cost_price)}), and Credit VAT Control ({rand_fmt(vat_output)} as Output VAT on cost price).",
        f"Debit Donations ({rand_fmt(cost_price)}) and Credit Trading Stock ({rand_fmt(cost_price)}) with no VAT entry.",
        f"Debit VAT Control ({rand_fmt(vat_output)}) and Credit Donations ({rand_fmt(cost_price)}).",
        f"Debit Bank ({rand_fmt(donation_total)}) and Credit Trading Stock ({rand_fmt(cost_price)}).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Debit Donations ({rand_fmt(donation_total)}), Credit Trading Stock ({rand_fmt(cost_price)}), and Credit VAT Control ({rand_fmt(vat_output)} as Output VAT on cost price).")

    worked = (
        f"**Donations of Stock VAT Accounting**\n\n"
        f"- SARS considers the donation of trading goods to be a deemed supply for VAT purposes. "
        f"Because Input VAT was claimed upon purchase, Output VAT must be paid over on the cost price.\n"
        f"- **Credit Trading Stock**: **{rand_fmt(cost_price)}**\n"
        f"- **Credit VAT Control (Output VAT)**: {rand_fmt(cost_price)} × 0.15 = **{rand_fmt(vat_output)}**\n"
        f"- **Debit Donations Expense**: {rand_fmt(cost_price)} + {rand_fmt(vat_output)} = **{rand_fmt(donation_total)}**"
    )

    hints = make_hints(
        "Does donating stock require Output VAT to be accounted for?",
        f"Yes, Output VAT ({rand_fmt(vat_output)}) is accounted for on the cost price.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=25000, output_vat=vat_output)
    return finish("39_gj_vat_recording_donations_and_promotional_samples", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: General Journal (GJ) VAT recording: write-off of damaged or stolen inventory."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    stolen_cost = r.choice([4000, 6000, 8000, 10000])

    q_text = (
        f"A store burglary at **{biz}** results in trading stock costing **{rand_fmt(stolen_cost)}** being stolen. "
        f"A formal police case docket is opened and the loss is verified. "
        f"What is the correct VAT treatment and General Journal entry for this inventory write-off?"
    )

    options = [
        f"Debit Trading Stock Deficit / Loss ({rand_fmt(stolen_cost)}) and Credit Trading Stock ({rand_fmt(stolen_cost)}); no Output VAT is payable on genuine stolen or destroyed goods verified by police reporting.",
        f"Debit Trading Stock Deficit ({rand_fmt(stolen_cost + int(stolen_cost * 0.15))}), Credit Trading Stock ({rand_fmt(stolen_cost)}), and Credit VAT Control ({rand_fmt(int(stolen_cost * 0.15))}).",
        f"Debit VAT Control ({rand_fmt(int(stolen_cost * 0.15))}) and Credit Trading Stock ({rand_fmt(stolen_cost)}).",
        f"Debit Bank ({rand_fmt(stolen_cost)}) and Credit Sales ({rand_fmt(stolen_cost)}).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Debit Trading Stock Deficit / Loss ({rand_fmt(stolen_cost)}) and Credit Trading Stock ({rand_fmt(stolen_cost)}); no Output VAT is payable on genuine stolen or destroyed goods verified by police reporting.")

    worked = (
        f"**Inventory Loss / Theft VAT Treatment**\n\n"
        f"- **SARS Rule**: If trading stock is destroyed by natural disaster, accidentally damaged, or stolen (and supported by proper objective proof like a police docket), "
        f"there is **NO deemed supply**. The vendor is **not** required to pay Output VAT or refund previously claimed Input VAT.\n"
        f"- **Journal Entry**: Dr Trading Stock Deficit ({rand_fmt(stolen_cost)}), Cr Trading Stock ({rand_fmt(stolen_cost)})."
    )

    hints = make_hints(
        "Must a business pay Output VAT on stock stolen during a break-in?",
        "No; genuine verified inventory losses do not trigger Output VAT.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("40_gj_vat_recording_inventory_losses_theft_and_damage", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: VAT CONTROL ACCOUNT, SARS SETTLEMENT, INTERNAL CONTROL & MASTER CASE
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Posting to VAT Control Account in General Ledger."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    input_vat = r.choice([25000, 32000, 41000, 48000])
    output_vat = r.choice([45000, 56000, 68000, 75000])

    q_text = (
        f"At the end of the two-month tax period, **{biz}** posts totals from subsidiary journals to the General Ledger. "
        f"Which side of the **VAT Control Account** is debited with Input VAT and credited with Output VAT?"
    )

    options = [
        "Debited with Input VAT (CJ, CPJ, DAJ) and Credited with Output VAT (CRJ, DJ, CAJ, Drawings).",
        "Credited with Input VAT (CRJ, DJ) and Debited with Output VAT (CPJ, CJ).",
        "Debited with both Input VAT and Output VAT simultaneously.",
        "Credited with both Input VAT and Output VAT simultaneously.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Debited with Input VAT (CJ, CPJ, DAJ) and Credited with Output VAT (CRJ, DJ, CAJ, Drawings).")

    worked = (
        f"**General Ledger VAT Control Posting Invariant**\n\n"
        f"- **DEBIT SIDE (Input VAT)**: Goods/services purchased (CPJ), credit purchases (CJ), returns by debtors reducing output tax (DAJ), and cash paid to SARS.\n"
        f"- **CREDIT SIDE (Output VAT)**: Cash sales (CRJ), credit sales (DJ), returns to creditors reducing input tax (CAJ), drawings of stock (GJ), and refunds received from SARS.\n"
        f"- **Account Type**: Clearance / Balance Sheet account (Current Liability or Current Asset)."
    )

    hints = make_hints(
        "Is Input VAT a debit or credit in the VAT Control Account?",
        "Input VAT is debited; Output VAT is credited.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=input_vat, output_vat=output_vat)
    return finish("41_posting_to_vat_control_account_in_general_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Determining net VAT liability: payable to SARS."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    input_vat = r.choice([30000, 38000, 45000, 52000])
    output_vat = input_vat + r.choice([12000, 16000, 22000, 28000])
    payable = output_vat - input_vat

    q_text = (
        f"For the month of October, the VAT Control Account of **{biz}** reflects:\n"
        f"- Total Output VAT collected: **{rand_fmt(output_vat)}**\n"
        f"- Total Input VAT claimed: **{rand_fmt(input_vat)}**\n\n"
        f"Determine the net amount and financial status of the business's obligation to SARS at month-end."
    )

    correct_str = f"{rand_fmt(payable)} payable to SARS (Current Liability)"
    w1_str = f"{rand_fmt(payable)} refundable from SARS (Current Asset)"
    w2_str = f"{rand_fmt(output_vat + input_vat)} payable to SARS (Current Liability)"
    w3_str = f"{rand_fmt(output_vat)} payable to SARS (Non-Current Liability)"

    options = [correct_str, w1_str, w2_str, w3_str]
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Net VAT Payable Calculation**\n\n"
        f"- **Output VAT (Collected on sales)**: {rand_fmt(output_vat)}\n"
        f"- **Less Input VAT (Paid on purchases)**: -{rand_fmt(input_vat)}\n"
        f"- **Net VAT Position**: {rand_fmt(output_vat)} − {rand_fmt(input_vat)} = \\mathbf{{{rand_fmt(payable)}}}\n"
        f"- **Conclusion**: Because Output VAT > Input VAT, the credit side exceeds the debit side. "
        f"The resulting credit balance of **{rand_fmt(payable)}** is an amount **payable to SARS**, disclosed as a **Current Liability**."
    )

    hints = make_hints(
        "If Output VAT is larger than Input VAT, does the business owe SARS or is SARS refunding the business?",
        f"Evaluate The business owes SARS the difference: {rand_fmt(output_vat)} - {rand_fmt(input_vat)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=input_vat, output_vat=output_vat)
    return finish("42_determining_net_vat_liability_payable_to_sars", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Determining net VAT refund: receivable from SARS."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    output_vat = r.choice([25000, 32000, 40000, 48000])
    refund_amt = r.choice([8000, 11000, 15000, 19000])
    input_vat = output_vat + refund_amt

    q_text = (
        f"During a major capital retooling period, **{biz}** recorded:\n"
        f"- Total Input VAT on equipment and supplies: **{rand_fmt(input_vat)}**\n"
        f"- Total Output VAT on sales: **{rand_fmt(output_vat)}**\n\n"
        f"What is the net position of the VAT Control Account and how is it disclosed in the financial statements?"
    )

    correct_str = f"{rand_fmt(refund_amt)} refundable from SARS (Current Asset under Trade and other receivables)"
    w1_str = f"{rand_fmt(refund_amt)} payable to SARS (Current Liability under Trade and other payables)"
    w2_str = f"{rand_fmt(input_vat)} refundable from SARS (Non-Current Asset)"
    w3_str = f"{rand_fmt(input_vat + output_vat)} payable to SARS (Current Liability)"

    options = [correct_str, w1_str, w2_str, w3_str]
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Net VAT Refund Calculation**\n\n"
        f"- **Input VAT (Paid on purchases)**: {rand_fmt(input_vat)}\n"
        f"- **Less Output VAT (Collected on sales)**: -{rand_fmt(output_vat)}\n"
        f"- **Net VAT Position**: {rand_fmt(input_vat)} − {rand_fmt(output_vat)} = \\mathbf{{{rand_fmt(refund_amt)}}}\n"
        f"- **Conclusion**: Because Input VAT > Output VAT, the debit side exceeds the credit side. "
        f"The resulting debit balance of **{rand_fmt(refund_amt)}** is **refundable from SARS**, classified as a **Current Asset**."
    )

    hints = make_hints(
        "If Input VAT exceeds Output VAT, does SARS owe the business a refund?",
        f"Yes, SARS owes the business {rand_fmt(refund_amt)}, which is a Current Asset.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=input_vat, output_vat=output_vat)
    return finish("43_determining_net_vat_refund_receivable_from_sars", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Recording settlement payment to SARS in CPJ."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    settlement_amt = r.choice([14500, 18200, 23400, 29000, 35600])

    q_text = (
        f"**{biz}** makes an electronic funds payment of **{rand_fmt(settlement_amt)}** to the South African Revenue Service (SARS) "
        f"to clear the outstanding VAT balance for the tax period. "
        f"How is this payment recorded in the Cash Payments Journal (CPJ) and posted to the General Ledger?"
    )

    options = [
        f"Bank column is credited for {rand_fmt(settlement_amt)} and VAT Control is debited for {rand_fmt(settlement_amt)} (under Sundry Accounts).",
        f"Bank column is debited for {rand_fmt(settlement_amt)} and VAT Control is credited for {rand_fmt(settlement_amt)}.",
        f"Bank column is credited for {rand_fmt(settlement_amt)} and SARS Income Tax is debited for {rand_fmt(settlement_amt)}.",
        f"Trading Stock is debited for {rand_fmt(settlement_amt)} and Bank is credited for {rand_fmt(settlement_amt)}.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Bank column is credited for {rand_fmt(settlement_amt)} and VAT Control is debited for {rand_fmt(settlement_amt)} (under Sundry Accounts).")

    worked = (
        f"**Recording Payment to SARS**\n\n"
        f"- **Cash Payments Journal (CPJ)**: An outflow of cash from the bank account to SARS.\n"
        f"- **Debit**: **VAT Control Account** ({rand_fmt(settlement_amt)}) — clears the liability owed to SARS.\n"
        f"- **Credit**: **Bank Account** ({rand_fmt(settlement_amt)}) — records the reduction in bank funds."
    )

    hints = make_hints(
        "Does paying SARS clear the credit liability in the VAT Control Account?",
        f"Yes, debit VAT Control for {rand_fmt(settlement_amt)} and credit Bank.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=settlement_amt, output_vat=settlement_amt)
    return finish("44_recording_settlement_payment_to_sars_in_cpj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Recording receipt of SARS refund in CRJ."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    refund_amt = r.choice([9500, 13200, 17800, 24600])

    q_text = (
        f"**{biz}** receives an electronic bank deposit of **{rand_fmt(refund_amt)}** directly from SARS, representing a VAT refund for the prior tax period. "
        f"What is the correct entry in the Cash Receipts Journal (CRJ) and General Ledger?"
    )

    options = [
        f"Bank column is debited for {rand_fmt(refund_amt)} and VAT Control is credited for {rand_fmt(refund_amt)} (under Sundry Accounts).",
        f"Bank column is credited for {rand_fmt(refund_amt)} and VAT Control is debited for {rand_fmt(refund_amt)}.",
        f"Bank column is debited for {rand_fmt(refund_amt)} and Sales is credited for {rand_fmt(refund_amt)}.",
        f"Bank column is debited for {rand_fmt(refund_amt)} and Other Operating Income is credited for {rand_fmt(refund_amt)}.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Bank column is debited for {rand_fmt(refund_amt)} and VAT Control is credited for {rand_fmt(refund_amt)} (under Sundry Accounts).")

    worked = (
        f"**Recording Receipt of SARS Refund**\n\n"
        f"- **Cash Receipts Journal (CRJ)**: Inflow of cash into the business bank account from SARS.\n"
        f"- **Debit**: **Bank Account** ({rand_fmt(refund_amt)}) — increases cash asset.\n"
        f"- **Credit**: **VAT Control Account** ({rand_fmt(refund_amt)}) — clears the debit balance (asset receivable) previously owed by SARS."
    )

    hints = make_hints(
        "Does receiving a refund increase bank and clear the VAT receivable?",
        f"Yes, debit Bank for {rand_fmt(refund_amt)} and credit VAT Control.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=refund_amt, output_vat=refund_amt)
    return finish("45_recording_receipt_of_sars_refund_in_crj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Balance sheet disclosure in Trade and other payables / receivables note."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cred_bal = r.choice([16500, 24000, 31500, 42000])

    q_text = (
        f"On the final day of the financial year (28 February), the VAT Control Account of **{biz}** has a **credit balance of {rand_fmt(cred_bal)}**. "
        f"Where and how must this balance be disclosed in the Year-End Balance Sheet (Statement of Financial Position) and Notes?"
    )

    options = [
        f"Disclosed as 'SARS: VAT' under Trade and other payables (Note 9) as part of Current Liabilities.",
        f"Disclosed as 'SARS: VAT' under Trade and other receivables (Note 5) as part of Current Assets.",
        f"Disclosed as a deduction from Cash and cash equivalents in the Balance Sheet.",
        f"Disclosed as an Operating Expense in the Income Statement (Statement of Comprehensive Income).",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index(f"Disclosed as 'SARS: VAT' under Trade and other payables (Note 9) as part of Current Liabilities.")

    worked = (
        f"**Year-End Financial Statement Disclosure of VAT**\n\n"
        f"- **Credit Balance in VAT Control**: Indicates that Output VAT > Input VAT. The business owes money to SARS.\n"
        f"- **Note Disclosure**: Included in **Trade and other payables (Note 9)** as 'SARS: VAT' = **{rand_fmt(cred_bal)}**.\n"
        f"- **Statement of Financial Position**: Reported under **Current Liabilities**.\n"
        f"- *(Note: A debit balance would be disclosed in Trade and other receivables under Current Assets)*."
    )

    hints = make_hints(
        "Does a credit balance represent an amount owed to SARS or owed by SARS?",
        f"A credit balance means money is owed to SARS, so it belongs under Trade and other payables (Note 9).",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=30000, output_vat=30000 + cred_bal)
    return finish("46_balance_sheet_disclosure_trade_and_other_payables_note", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Solving missing figures in VAT records."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    output_vat = r.choice([60000, 75000, 90000])
    sars_payable = r.choice([15000, 22000, 28000])
    input_vat = output_vat - sars_payable

    q_text = (
        f"An accountant auditing **{biz}** finds the following summary figures for the two-month VAT period:\n"
        f"- Output VAT on sales: **{rand_fmt(output_vat)}**\n"
        f"- Net amount payable to SARS: **{rand_fmt(sars_payable)}**\n\n"
        f"Calculate the **missing Input VAT** that was claimed on purchases and expenses during this period."
    )

    wrong1 = output_vat + sars_payable
    wrong2 = int(round(output_vat * 0.15))
    wrong3 = int(round(sars_payable * 1.15))

    options = [rand_fmt(input_vat), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(input_vat + 1000 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(input_vat))

    worked = (
        f"**Solving for Missing Input VAT**\n\n"
        f"- **SARS Settlement Equation**: $\\text{{Net Payable}} = \\text{{Output VAT}} - \\text{{Input VAT}}$\n"
        f"- Rearranging for Input VAT:\n"
        f"  - $\\text{{Input VAT}} = \\text{{Output VAT}} - \\text{{Net Payable}}$\n"
        f"  - $\\text{{Input VAT}} = {rand_fmt(output_vat)} - {rand_fmt(sars_payable)} = \\mathbf{{{rand_fmt(input_vat)}}}$"
    )

    hints = make_hints(
        "Subtract the net payable from the total Output VAT.",
        f"Evaluate {rand_fmt(output_vat)} - {rand_fmt(sars_payable)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=input_vat, output_vat=output_vat)
    return finish("47_solving_missing_figures_in_vat_records", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: SARS compliance: penalties and interest for late submission."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    vat_owed = r.choice([40000, 60000, 80000, 100000])
    penalty = int(vat_owed * 0.10)  # Statutory 10% penalty for late payment
    total_penalty_due = vat_owed + penalty

    q_text = (
        f"**{biz}** failed to submit its VAT201 return and failed to pay over its VAT liability of **{rand_fmt(vat_owed)}** "
        f"by the statutory due date (25th of the month for manual submission / last business day for eFiling). "
        f"Under Section 39 of the VAT Act, SARS imposes an **automatic statutory late payment penalty of 10%** plus prescribed interest. "
        f"Calculate the **statutory 10% penalty amount** charged to the business."
    )

    w1 = int(vat_owed * 0.15)
    w2 = int(vat_owed * 0.05)
    w3 = int(vat_owed * 0.20)

    options = [rand_fmt(penalty), rand_fmt(w1), rand_fmt(w2), rand_fmt(w3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(penalty + 1500 * len(options)))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(penalty))

    worked = (
        f"**SARS Non-Compliance Penalties & Interest**\n\n"
        f"- **Late Submission / Payment Penalty**: SARS automatically levies a flat **10% penalty** on any unpaid VAT liability.\n"
        f"- **Penalty Calculation**: ${rand_fmt(vat_owed)} \\times 10\\% = \\mathbf{{{rand_fmt(penalty)}}}$\n"
        f"- **Prescribed Interest**: In addition to the 10% penalty, interest is compounded monthly at the official repo-linked rate until full settlement.\n"
        f"- **Accounting Impact**: Penalties and interest are non-deductible operational expenses debited to SARS Penalties & Interest Expense."
    )

    hints = make_hints(
        "What is the standard SARS penalty percentage for late VAT payment?",
        f"Evaluate SARS charges a 10% penalty: {rand_fmt(vat_owed)} x 10% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("48_sars_compliance_penalties_and_interest_charges", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Internal controls and VAT fraud prevention."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The internal auditor at **{biz}** recommends strengthening internal controls surrounding VAT processing. "
        f"Which measure is essential to ensure that the business does not claim fraudulent or invalid Input VAT from SARS?"
    )

    options = [
        "Verifying that every supplier tax invoice contains a valid 10-digit SARS VAT registration number, supplier name, serial invoice number, and correct VAT rate breakdown before processing payments.",
        "Allowing employees to claim Input VAT on handwritten cash slips without requiring a tax invoice.",
        "Instructing the bookkeeper to claim Input VAT on all restaurant meals and personal grocery receipts.",
        "Omitting credit sales from the Debtors Journal to minimize the business's Output VAT liability.",
    ]
    ans_idx = 0
    r.shuffle(options)
    ans_idx = options.index("Verifying that every supplier tax invoice contains a valid 10-digit SARS VAT registration number, supplier name, serial invoice number, and correct VAT rate breakdown before processing payments.")

    worked = (
        f"**Internal Controls to Prevent VAT Fraud & Non-Compliance**\n\n"
        f"1. **Valid Tax Invoice Verification**: Section 20(4) of the VAT Act requires full tax invoices for supplies > R5 000 containing: words 'Tax Invoice', supplier name, address, VAT number (10 digits starting with 4), recipient name/address/VAT number, invoice number, date, quantity, and VAT amount.\n"
        f"2. **Segregation of Duties**: Separation between the purchasing officer, invoice approval manager, and payment authorizer.\n"
        f"3. **Regular Reconciliation**: Monthly reconciliation between subsidiary journals and the VAT Control Account."
    )

    hints = make_hints(
        "What must a business verify on a supplier invoice before claiming input VAT?",
        "A valid 10-digit VAT registration number, supplier details, and accurate tax breakdown.",
        worked,
    )

    d_spec = build_vat_tax_flow_mechanism_svg(r, business_name=biz)
    return finish("49_internal_controls_and_vat_fraud_prevention", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive VAT Master Case: subsidiary journals to VAT201 return settlement."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)

    # Multi-journal data
    crj_sales_excl = r.choice([60000, 80000, 100000])
    crj_vat = int(crj_sales_excl * 0.15)

    dj_sales_excl = r.choice([40000, 50000, 60000])
    dj_vat = int(dj_sales_excl * 0.15)

    daj_allow_incl = r.choice([2300, 4600])
    daj_vat_reversal = int(daj_allow_incl * 15 / 115)

    cpj_purch_excl = r.choice([50000, 60000, 70000])
    cpj_vat = int(cpj_purch_excl * 0.15)

    cj_purch_excl = r.choice([30000, 40000, 50000])
    cj_vat = int(cj_purch_excl * 0.15)

    total_output = crj_vat + dj_vat
    total_input = cpj_vat + cj_vat + daj_vat_reversal  # DAJ debit reduces liability / acts as input debit
    net_position = total_output - total_input
    is_payable = net_position >= 0

    q_text = (
        f"**{biz}** ({partners}) in {city} compiles its monthly VAT figures for the VAT201 return:\n"
        f"- **CRJ Output VAT (Cash Sales)**: {rand_fmt(crj_vat)}\n"
        f"- **DJ Output VAT (Credit Sales)**: {rand_fmt(dj_vat)}\n"
        f"- **CPJ Input VAT (Cash Purchases)**: {rand_fmt(cpj_vat)}\n"
        f"- **CJ Input VAT (Credit Purchases)**: {rand_fmt(cj_vat)}\n"
        f"- **DAJ Output VAT Adjustment (Returns by Debtors)**: {rand_fmt(daj_vat_reversal)}\n\n"
        f"Calculate the **Net VAT Amount** and state whether it is payable to SARS or refundable from SARS."
    )

    correct_str = f"{rand_fmt(abs(net_position))} {'Payable to SARS' if is_payable else 'Refundable from SARS'}"
    wrong1_str = f"{rand_fmt(abs(net_position))} {'Refundable from SARS' if is_payable else 'Payable to SARS'}"
    wrong2_str = f"{rand_fmt(total_output + total_input)} Payable to SARS"
    wrong3_str = f"{rand_fmt(total_output)} Payable to SARS"

    options = [correct_str, wrong1_str, wrong2_str, wrong3_str]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(f"{rand_fmt(abs(net_position) + 2000 * len(options))} Payable to SARS")
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Comprehensive VAT Master Case Settlement ({biz})**\n\n"
        f"1. **Total Output VAT (Credit VAT Control)**:\n"
        f"   - Cash Sales (CRJ): {rand_fmt(crj_vat)}\n"
        f"   - Credit Sales (DJ): {rand_fmt(dj_vat)}\n"
        f"   - Total Output VAT = {rand_fmt(crj_vat)} + {rand_fmt(dj_vat)} = **{rand_fmt(total_output)}**\n\n"
        f"2. **Total Input VAT / Debits (Debit VAT Control)**:\n"
        f"   - Cash Purchases (CPJ): {rand_fmt(cpj_vat)}\n"
        f"   - Credit Purchases (CJ): {rand_fmt(cj_vat)}\n"
        f"   - Debtors Returns (DAJ): {rand_fmt(daj_vat_reversal)}\n"
        f"   - Total Debits = {rand_fmt(cpj_vat)} + {rand_fmt(cj_vat)} + {rand_fmt(daj_vat_reversal)} = **{rand_fmt(total_input)}**\n\n"
        f"3. **Net Position on VAT201 Return**:\n"
        f"   - Net Settlement = Total Output ({rand_fmt(total_output)}) − Total Debits ({rand_fmt(total_input)}) = **{rand_fmt(net_position)}**\n"
        f"   - **Status**: **{correct_str}**"
    )

    hints = make_hints(
        "Add together all Output VAT items and all Input VAT items, then find the difference.",
        f"Total Output is {rand_fmt(total_output)}, Total Debits is {rand_fmt(total_input)}. Difference is {rand_fmt(abs(net_position))}.",
        worked,
    )

    d_spec = build_vat_control_t_account_svg(r, business_name=biz, input_vat=total_input, output_vat=total_output)
    return finish("50_comprehensive_vat_master_case_ledger_and_vat201", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_allowable_input_vat_commercial_delivery_vehicles": arch_26,
    "27_prohibited_input_vat_club_fees_and_recreation": arch_27,
    "28_input_vat_relief_on_bad_debts_written_off": arch_28,
    "29_reversal_of_vat_relief_on_recovered_bad_debts": arch_29,
    "30_output_vat_on_fringe_benefits_motor_vehicles": arch_30,
    "31_crj_vat_recording_cash_and_services_rendered": arch_31,
    "32_cpj_vat_recording_inventory_and_operational_expenses": arch_32,
    "33_dj_vat_recording_credit_sales_to_debtors": arch_33,
    "34_daj_vat_recording_returns_and_price_reductions": arch_34,
    "35_cj_vat_recording_credit_purchases_from_creditors": arch_35,
    "36_caj_vat_recording_returns_to_creditors": arch_36,
    "37_pcj_vat_recording_petty_cash_payments": arch_37,
    "38_gj_vat_recording_owner_drawings_of_trading_stock": arch_38,
    "39_gj_vat_recording_donations_and_promotional_samples": arch_39,
    "40_gj_vat_recording_inventory_losses_theft_and_damage": arch_40,
    "41_posting_to_vat_control_account_in_general_ledger": arch_41,
    "42_determining_net_vat_liability_payable_to_sars": arch_42,
    "43_determining_net_vat_refund_receivable_from_sars": arch_43,
    "44_recording_settlement_payment_to_sars_in_cpj": arch_44,
    "45_recording_receipt_of_sars_refund_in_crj": arch_45,
    "46_balance_sheet_disclosure_trade_and_other_payables_note": arch_46,
    "47_solving_missing_figures_in_vat_records": arch_47,
    "48_sars_compliance_penalties_and_interest_charges": arch_48,
    "49_internal_controls_and_vat_fraud_prevention": arch_49,
    "50_comprehensive_vat_master_case_ledger_and_vat201": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

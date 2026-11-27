"""Grade 11 Accounting: Disposal of Tangible Assets — Archetypes 26 to 50.

Covers:
- General Ledger Postings & Accounting Equation (26–30)
- Trade-in Transactions & Simultaneous Acquisition of New Assets (31–40)
- Fixed Assets Note Disclosure (Note 3) & Financial Statement Presentation (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Disposal of tangible assets.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.asset_disposal_common import (
    BUSINESS_NAMES,
    BUYER_NAMES,
    SUPPLIER_NAMES,
    build_asset_disposal_4step_flow_svg,
    build_asset_disposal_t_account_svg,
    build_carrying_value_decay_svg,
    build_tangible_assets_note_movements_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: GENERAL LEDGER POSTINGS & ACCOUNTING EQUATION
# =====================================================================

def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors in-place so all 4 MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        # Perturb the first integer/decimal token in the colliding distractor
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            # Prefer matching larger Rand/decimal numbers cleanly
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            # Flip sign or prefix qualifier if text-only
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Posting to Fixed Asset Account: recording opening balance, additions, and disposal cost."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_account = "Vehicles"

    open_cost = r.randint(300, 500) * 1000
    additions = r.randint(100, 180) * 1000
    disposed_cost = r.randint(60, 120) * 1000
    closing_cost = open_cost + additions - disposed_cost

    q_text = (
        f"In the General Ledger of **{biz}**, the **{asset_account}** account reflects an opening balance "
        f"(1 March 20.8) of **{rand_fmt(open_cost)}**. "
        f"During the year, a new vehicle was bought for **{rand_fmt(additions)}**, and an old vehicle with an "
        f"original cost price of **{rand_fmt(disposed_cost)}** was sold.\n\n"
        f"How should the disposal of the old vehicle be posted to the {asset_account} account, and what is the "
        f"closing balance on 28 February 20.9?"
    )

    options = [
        f"Credit {asset_account} with {rand_fmt(disposed_cost)} (Details: 'Asset disposal', Fol: GJ); Closing balance is {rand_fmt(closing_cost)} on the debit side.",
        f"Debit {asset_account} with {rand_fmt(disposed_cost)} (Details: 'Asset disposal'); Closing balance is {rand_fmt(open_cost + additions + disposed_cost)}.",
        f"Credit {asset_account} with the selling price of the vehicle; Closing balance is {rand_fmt(open_cost)}.",
        f"Credit {asset_account} with the carrying value of the vehicle; Closing balance is {rand_fmt(closing_cost - 20000)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Posting Disposal to the {asset_account} Account ({biz})**\n\n"
        f"1. **Debit Side**:\n"
        f"   - Balance b/d: {rand_fmt(open_cost)}\n"
        f"   - Additions (Bank / Creditors Control): {rand_fmt(additions)}\n"
        f"   - Total Debits: {rand_fmt(open_cost + additions)}\n"
        f"2. **Credit Side (Disposal)**:\n"
        f"   - Entry: **Asset Disposal** ({rand_fmt(disposed_cost)}) [Step 2 removes original cost]\n"
        f"   - Balance c/d: **{rand_fmt(closing_cost)}**\n\n"
        f"**Crucial Rule**: The asset account is credited strictly with the **original cost price** of the disposed asset, NEVER its carrying value or selling price."
    )

    hints = make_hints(
        "Is the asset account credited with cost price, carrying value, or selling price when an asset is sold?",
        "Strictly with original cost price: Credit the asset account, Debit Asset Disposal.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=open_cost, open_acc_depr=int(open_cost * 0.4), additions=additions, disposal_cv=int(disposed_cost * 0.45), depr_year=int(open_cost * 0.15))
    return finish("26_posting_to_fixed_asset_account_cost_removal", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Posting to Accumulated Depreciation Account: disposal transfer and year-end depr."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_acc = "Vehicles"

    open_acc = r.randint(120, 200) * 1000
    disposed_acc = r.randint(40, 70) * 1000  # Total acc depr on disposed asset
    year_end_depr = r.randint(30, 60) * 1000  # Remaining + new assets depr
    closing_acc = open_acc + year_end_depr - disposed_acc

    q_text = (
        f"The **Accumulated Depreciation on {asset_acc}** account of **{biz}** had an opening credit balance of "
        f"**{rand_fmt(open_acc)}** on 1 March 20.8. Total accumulated depreciation on a vehicle sold during the year "
        f"amounted to **{rand_fmt(disposed_acc)}**. Year-end depreciation on the remaining and newly acquired vehicles "
        f"was **{rand_fmt(year_end_depr)}**.\n\n"
        f"How is the disposal transfer posted to the Accumulated Depreciation account, and what is the closing balance "
        f"on 28 February 20.9?"
    )

    options = [
        f"Debit Accumulated Depreciation with {rand_fmt(disposed_acc)} (Details: 'Asset disposal'); Closing credit balance is {rand_fmt(closing_acc)}.",
        f"Credit Accumulated Depreciation with {rand_fmt(disposed_acc)} (Details: 'Asset disposal'); Closing credit balance is {rand_fmt(open_acc + year_end_depr + disposed_acc)}.",
        f"Debit Accumulated Depreciation with {rand_fmt(year_end_depr)}; Closing credit balance is {rand_fmt(open_acc - disposed_acc)}.",
        f"Credit Accumulated Depreciation with the vehicle's selling price; Closing credit balance is {rand_fmt(closing_acc)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Posting Disposal to Accumulated Depreciation ({asset_acc})**\n\n"
        f"1. **Credit Side**:\n"
        f"   - Opening Balance b/d: {rand_fmt(open_acc)}\n"
        f"   - Depreciation for the year (GJ): {rand_fmt(year_end_depr)}\n"
        f"   - Total Credits: {rand_fmt(open_acc + year_end_depr)}\n"
        f"2. **Debit Side (Disposal)**:\n"
        f"   - Entry: **Asset Disposal** ({rand_fmt(disposed_acc)}) [Step 3 clears accumulated depreciation on the sold asset]\n"
        f"   - Balance c/d: **{rand_fmt(closing_acc)}**\n\n"
        f"**Result**: Accumulated depreciation relating to the sold vehicle is removed from the business's records."
    )

    hints = make_hints(
        "Does transferring accumulated depreciation of a sold asset go on the debit or credit side of Accumulated Depreciation?",
        "On the debit side (clearing the liability/contra): Debit Accumulated Depreciation, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=open_acc * 2, open_acc_depr=open_acc, additions=100000, disposal_cv=30000, depr_year=year_end_depr)
    return finish("27_posting_accumulated_depreciation_account_disposal_clearing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: The Accounting Equation impact of asset disposal (cash sale with profit)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Bakkie", "Computer Equipment"])

    cv = r.randint(30, 70) * 1000
    profit = r.randint(5, 15) * 1000
    proceeds = cv + profit

    q_text = (
        f"**{biz}** sells an item of **{asset}** (Carrying value: **{rand_fmt(cv)}**) for **{rand_fmt(proceeds)} cash**, "
        f"realizing a **Profit on Sale of Asset of {rand_fmt(profit)}**.\n\n"
        f"What is the net effect of this transaction on the **Accounting Equation ($A = O + L$)**?"
    )

    options = [
        f"Assets: +{rand_fmt(profit)} (Bank +{rand_fmt(proceeds)}, Asset Net Carrying Value -{rand_fmt(cv)}); Owner's Equity: +{rand_fmt(profit)} (Profit on sale increases income); Liabilities: 0.",
        f"Assets: +{rand_fmt(proceeds)}; Owner's Equity: 0; Liabilities: +{rand_fmt(cv)}.",
        f"Assets: -{rand_fmt(cv)}; Owner's Equity: -{rand_fmt(profit)}; Liabilities: 0.",
        f"Assets: +{rand_fmt(proceeds)}; Owner's Equity: +{rand_fmt(proceeds)}; Liabilities: 0.",
    ]
    ans_idx = 0

    worked = (
        f"**Accounting Equation Analysis: Cash Disposal with Profit ({asset})**\n\n"
        f"1. **Assets ($A$)**:\n"
        f"   - Bank increases (cash received): **+{rand_fmt(proceeds)}**\n"
        f"   - Fixed Assets decrease (carrying value removed): **−{rand_fmt(cv)}**\n"
        f"   - **Net Change in Assets**: +{rand_fmt(proceeds)} − {rand_fmt(cv)} = **+{rand_fmt(profit)}**\n"
        f"2. **Owner's Equity ($O$)**:\n"
        f"   - Profit on Sale of Asset (Operating Income) increases net profit: **+{rand_fmt(profit)}**\n"
        f"3. **Liabilities ($L$)**:\n"
        f"   - No liability is created or settled: **0**\n\n"
        f"**Equation Balances**: $+{rand_fmt(profit)} (A) = +{rand_fmt(profit)} (O) + 0 (L)$."
    )

    hints = make_hints(
        "How do cash received and carrying value removed affect Assets, and how does the profit affect Owner's Equity?",
        f"Evaluate Assets change by (+{rand_fmt(proceeds)} - {rand_fmt(cv)}) carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cv + 40000, acc_depr=40000, proceeds=proceeds)
    return finish("28_accounting_equation_impact_cash_sale_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: VAT implications of asset disposal: charging 15% Output VAT on commercial assets."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = "Commercial Delivery Truck"

    excl_price = r.randint(60, 140) * 1000
    vat_amt = int(excl_price * 0.15)
    incl_price = excl_price + vat_amt

    q_text = (
        f"**{biz}** is a registered VAT vendor operating on the invoice basis (15% VAT). "
        f"The business sells a **{asset}** for **{rand_fmt(excl_price)} (excluding VAT)** for cash. "
        f"The buyer pays the full VAT-inclusive amount of **{rand_fmt(incl_price)}** via electronic transfer.\n\n"
        f"How should the cash received and VAT be recorded in the Cash Receipts Journal?"
    )

    options = [
        f"Debit Bank {rand_fmt(incl_price)}; Credit Asset Disposal {rand_fmt(excl_price)} (proceeds); Credit VAT Output {rand_fmt(vat_amt)}.",
        f"Debit Bank {rand_fmt(incl_price)}; Credit Asset Disposal {rand_fmt(incl_price)} (VAT is not applicable to fixed assets).",
        f"Debit Bank {rand_fmt(excl_price)}; Credit Asset Disposal {rand_fmt(excl_price)}.",
        f"Debit Asset Disposal {rand_fmt(vat_amt)}; Credit VAT Input {rand_fmt(vat_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT on Disposal of Commercial Assets ({asset})**\n\n"
        f"1. **Disposal Selling Price (VAT Exclusive)**: **{rand_fmt(excl_price)}** (Credited to Asset Disposal)\n"
        f"2. **Output VAT Charged (15%)**: {rand_fmt(excl_price)} × 15% = **{rand_fmt(vat_amt)}** (Credited to VAT Output)\n"
        f"3. **Total Cash Inflow (Bank)**: {rand_fmt(excl_price)} + {rand_fmt(vat_amt)} = **{rand_fmt(incl_price)}**\n\n"
        f"**Statutory Rule**: When a VAT vendor sells a commercial vehicle or equipment on which input tax was claimed (or allowable), it must levy and collect 15% Output VAT on behalf of SARS."
    )

    hints = make_hints(
        "Does the Asset Disposal account receive the VAT-inclusive or VAT-exclusive proceeds?",
        "Asset Disposal receives the VAT-exclusive amount; the 15% VAT is credited to VAT Output.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=excl_price + 30000, acc_depr=50000, proceeds=excl_price, contra_proceeds_acc="Bank (excl VAT)")
    return finish("29_vat_implications_asset_disposal_output_tax", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Insufficient insurance coverage / Average clause on destroyed asset."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = "Distribution Van"

    cost = r.randint(200, 350) * 1000
    acc_depr = int(cost * 0.40)
    cv = cost - acc_depr

    # Under-insurance: payout only 70% of CV
    payout = int(cv * 0.70)
    net_loss = cv - payout

    q_text = (
        f"A **{asset}** owned by **{biz}** is written off in a flood. "
        f"On the date of the loss, the asset had a cost price of **{rand_fmt(cost)}** and accumulated depreciation "
        f"of **{rand_fmt(acc_depr)}** (Carrying value: **{rand_fmt(cv)}**). "
        f"Due to an under-insurance policy clause, the insurance payout received is only **{rand_fmt(payout)}**.\n\n"
        f"What is the net loss on disposal that will be transferred to the Statement of Comprehensive Income?"
    )

    options = [
        f"Loss on Disposal of {rand_fmt(net_loss)} (Carrying value {rand_fmt(cv)} − Insurance payout {rand_fmt(payout)}); debited to Loss on Sale/Disposal of Asset.",
        f"Loss on Disposal of {rand_fmt(cv)} (The full carrying value is lost regardless of insurance payout).",
        f"Loss on Disposal of {rand_fmt(cost - payout)} (Calculated against original cost price).",
        f"Zero loss because the insurance company paid an indemnity.",
    ]
    ans_idx = 0

    worked = (
        f"**Insurance Under-Coverage Loss Calculation ({asset})**\n\n"
        f"1. **Carrying Value at Date of Loss**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n"
        f"2. **Insurance Payout Received**: **{rand_fmt(payout)}**\n"
        f"3. **Net Loss on Disposal**:\n"
        f"   $$\\text{{Loss on Disposal}} = \\text{{Carrying Value}} - \\text{{Insurance Payout}}$$\n"
        f"   $$= {rand_fmt(cv)} - {rand_fmt(payout)} = \\mathbf{{{rand_fmt(net_loss)}}}\\$$\n\n"
        f"**Journal Entry**: Debit Loss on Sale of Asset {rand_fmt(net_loss)}; Credit Asset Disposal {rand_fmt(net_loss)}."
    )

    hints = make_hints(
        "Subtract the insurance payout from the carrying value.",
        f"Evaluate {rand_fmt(cv)} - {rand_fmt(payout)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=acc_depr, proceeds=payout)
    return finish("30_insufficient_insurance_coverage_disposal_loss", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: TRADE-IN TRANSACTIONS & SIMULTANEOUS ACQUISITION OF NEW ASSETS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Compound trade-in transaction: purchasing new vehicle while trading in old."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)

    new_cost = r.randint(280, 450) * 1000
    trade_in_allowance = r.randint(50, 110) * 1000
    balance_payable = new_cost - trade_in_allowance

    q_text = (
        f"**{biz}** buys a new delivery truck from **{supplier}** for **{rand_fmt(new_cost)}**. "
        f"{supplier} agrees to accept {biz}'s old truck as a **trade-in for {rand_fmt(trade_in_allowance)}**, "
        f"with the remaining balance of **{rand_fmt(balance_payable)}** payable on credit.\n\n"
        f"Which two primary source documents are involved in verifying and recording this compound transaction?"
    )

    options = [
        f"Tax Invoice from {supplier} for {rand_fmt(new_cost)} (crediting Creditors Control) and a General Journal Voucher / Trade-in Agreement for {rand_fmt(trade_in_allowance)} (reducing the creditor liability).",
        f"Cash Receipts Journal daily summary and Bank Deposit slip for {rand_fmt(new_cost)} confirming full upfront cash settlement.",
        f"Credit Note issued to a trade debtor in the Debtors Allowances Journal and a Petty Cash Voucher for minor fuel expenses.",
        f"Bi-monthly SARS VAT 201 return declaration and a cancelled Cheque Counterfoil for the remaining balance payable.",
    ]
    ans_idx = 0

    worked = (
        f"**Compound Trade-In Documentation ({supplier})**\n\n"
        f"1. **Purchase of New Asset ({rand_fmt(new_cost)})**:\n"
        f"   - Document: **Tax Invoice** received from {supplier}.\n"
        f"   - Recorded in: **Creditors Journal (CJ)**.\n"
        f"2. **Trade-In Allowance ({rand_fmt(trade_in_allowance)})**:\n"
        f"   - Document: **Trade-In Agreement / General Journal Voucher**.\n"
        f"   - Recorded in: **General Journal (GJ)**, debiting Creditors Control and crediting Asset Disposal.\n"
        f"3. **Net Liability Created**: {rand_fmt(balance_payable)}."
    )

    hints = make_hints(
        "What document does the supplier send when you buy a new truck, and what document supports trading in the old one?",
        "Tax invoice for the new purchase, and trade-in agreement / journal voucher for the allowance.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name="Delivery Truck", cost_price=trade_in_allowance + 30000, curr_depr=8000, tot_acc_depr=45000, proceeds=trade_in_allowance)
    return finish("31_compound_trade_in_transaction_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Calculating net cash payout or liability to supplier in trade-in."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)

    new_cost = r.randint(220, 380) * 1000
    trade_in = r.randint(45, 95) * 1000
    cash_dep = r.randint(20, 40) * 1000
    net_payable = new_cost - trade_in - cash_dep

    q_text = (
        f"**{biz}** purchases new equipment from **{supplier}** for **{rand_fmt(new_cost)}**. "
        f"The terms include a trade-in allowance of **{rand_fmt(trade_in)}** for old equipment, "
        f"an immediate cash deposit paid by EFT of **{rand_fmt(cash_dep)}**, and the remaining balance on 60-day credit.\n\n"
        f"What is the final net liability owed to {supplier} recorded in the Creditors Ledger?"
    )

    options = [
        f"{rand_fmt(net_payable)} (Cost {rand_fmt(new_cost)} − Trade-in {rand_fmt(trade_in)} − Cash deposit {rand_fmt(cash_dep)}).",
        f"{rand_fmt(new_cost - trade_in)} (Cash deposit is an operating expense, not deducted from the purchase).",
        f"{rand_fmt(new_cost + trade_in)} (Trade-in allowance is added to the liability).",
        f"{rand_fmt(trade_in + cash_dep)} (Only the paid portion counts as a liability).",
    ]
    ans_idx = 0

    worked = (
        f"**Net Supplier Liability Calculation ({supplier})**\n\n"
        f"1. **Gross Purchase Price (New Equipment)**: {rand_fmt(new_cost)}\n"
        f"2. **Less Trade-In Allowance**: ({rand_fmt(trade_in)})\n"
        f"3. **Less Cash Deposit (CPJ)**: ({rand_fmt(cash_dep)})\n"
        f"4. **Remaining Balance Payable (Creditors Ledger)**:\n"
        f"   $${rand_fmt(new_cost)} - {rand_fmt(trade_in)} - {rand_fmt(cash_dep)} = \\mathbf{{{rand_fmt(net_payable)}}}\\$$"
    )

    hints = make_hints(
        "Subtract both the trade-in allowance and the cash deposit from the cost of the new equipment.",
        f"Evaluate {rand_fmt(new_cost)} - {rand_fmt(trade_in)} - {rand_fmt(cash_dep)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name="Equipment", cost_price=trade_in + 25000, curr_depr=5000, tot_acc_depr=35000, proceeds=trade_in)
    return finish("32_calculating_net_liability_after_trade_in", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Recording new asset purchase on credit in the Creditors Journal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)
    asset_acc = "Vehicles"
    cost = r.randint(250, 480) * 1000

    q_text = (
        f"**{biz}** buys a new commercial vehicle from **{supplier}** for **{rand_fmt(cost)}** on credit.\n\n"
        f"How is this acquisition transaction entered in the **Creditors Journal (CJ)**?"
    )

    options = [
        f"Credit Creditors Control / {supplier} {rand_fmt(cost)}; Debit {asset_acc} {rand_fmt(cost)} (Sundry Accounts column).",
        f"Debit Creditors Control / {supplier} {rand_fmt(cost)}; Credit {asset_acc} {rand_fmt(cost)}.",
        f"Debit Asset Disposal {rand_fmt(cost)}; Credit Creditors Control {rand_fmt(cost)}.",
        f"Debit Purchases {rand_fmt(cost)}; Credit Creditors Control {rand_fmt(cost)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording New Asset Purchase on Credit ({supplier})**\n\n"
        f"- **Subsidiary Book**: **Creditors Journal (CJ)**\n"
        f"- **Creditors Control column**: Credited with **{rand_fmt(cost)}** (increases liability owed to {supplier})\n"
        f"- **Sundry Accounts column**: Debited to **{asset_acc}** ({rand_fmt(cost)}) [increases non-current asset]\n\n"
        f"**Note**: Fixed asset purchases must never be entered in the Purchases column (which is strictly for trading inventory)."
    )

    hints = make_hints(
        "Where does a purchase on credit get recorded, and which column is used for vehicles?",
        "Creditors Journal: Creditors Control credited; Vehicles debited in Sundry Accounts.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=300000, open_acc_depr=120000, additions=cost, disposal_cv=0, depr_year=60000)
    return finish("33_recording_new_asset_purchase_on_credit_cj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Recording the trade-in allowance in the General Journal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)
    allowance = r.randint(40, 85) * 1000

    q_text = (
        f"**{biz}** trades in an old machine with supplier **{supplier}** and is granted a trade-in allowance of "
        f"**{rand_fmt(allowance)}**.\n\n"
        f"What is the exact General Journal entry to record this trade-in allowance?"
    )

    options = [
        f"Debit Creditors Control / {supplier} {rand_fmt(allowance)}; Credit Asset Disposal {rand_fmt(allowance)}.",
        f"Debit Asset Disposal {rand_fmt(allowance)}; Credit Creditors Control / {supplier} {rand_fmt(allowance)}.",
        f"Debit Bank {rand_fmt(allowance)}; Credit Asset Disposal {rand_fmt(allowance)}.",
        f"Debit Equipment {rand_fmt(allowance)}; Credit Asset Disposal {rand_fmt(allowance)}.",
    ]
    ans_idx = 0

    worked = (
        f"**General Journal Entry: Trade-In Allowance ({supplier})**\n\n"
        f"- **Debit**: **Creditors Control / {supplier}** ({rand_fmt(allowance)})\n"
        f"  * Effect: Reduces the liability owed to the supplier for the new asset.\n"
        f"- **Credit**: **Asset Disposal** ({rand_fmt(allowance)})\n"
        f"  * Effect: Records the agreed trade-in value as proceeds received for the old asset.\n\n"
        f"**Subsidiary Ledger**: Also posted to the debit side of {supplier}'s account in the Creditors Ledger."
    )

    hints = make_hints(
        "Does a trade-in increase or reduce what you owe the creditor?",
        "It reduces the creditor liability: Debit Creditors Control, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account="Equipment", cost_price=allowance + 20000, acc_depr=30000, proceeds=allowance, contra_proceeds_acc=f"Creditors Control ({supplier})")
    return finish("34_trade_in_allowance_general_journal_entry", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Recording remaining cash settlement in the Cash Payments Journal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)
    settlement = r.randint(80, 190) * 1000

    q_text = (
        f"Following a vehicle trade-in transaction, **{biz}** pays the remaining outstanding balance of "
        f"**{rand_fmt(settlement)}** to **{supplier}** by electronic funds transfer (EFT).\n\n"
        f"In which journal and with which ledger entries is this final payment recorded?"
    )

    options = [
        f"Cash Payments Journal (CPJ): Credit Bank {rand_fmt(settlement)}; Debit Creditors Control / {supplier} {rand_fmt(settlement)}.",
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(settlement)}; Credit Creditors Control {rand_fmt(settlement)}.",
        f"General Journal (GJ): Debit Vehicles {rand_fmt(settlement)}; Credit Bank {rand_fmt(settlement)}.",
        f"Cash Payments Journal (CPJ): Debit Asset Disposal {rand_fmt(settlement)}; Credit Bank {rand_fmt(settlement)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Trade-In Cash Settlement ({supplier})**\n\n"
        f"- **Subsidiary Book**: **Cash Payments Journal (CPJ)**\n"
        f"- **Bank column**: Credited with **{rand_fmt(settlement)}** (cash outflow)\n"
        f"- **Creditors Control column**: Debited with **{rand_fmt(settlement)}** (clears the remaining supplier liability)\n\n"
        f"**Outcome**: {supplier}'s balance in the Creditors Ledger is settled in full."
    )

    hints = make_hints(
        "Paying a creditor by EFT goes into which journal?",
        "Cash Payments Journal: Credit Bank, Debit Creditors Control.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=400000, open_acc_depr=180000, additions=settlement + 60000, disposal_cv=40000, depr_year=75000)
    return finish("35_recording_remaining_cash_settlement_in_cpj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Calculating partial-year depreciation on newly acquired replacement asset."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = "New Delivery Vehicle"

    new_cost = r.choice([240000, 300000, 360000])
    rate = r.choice([15, 20, 25])
    months = r.choice([3, 4, 6, 8])

    annual_depr = int(new_cost * (rate / 100))
    partial_depr = int(new_cost * (rate / 100) * (months / 12))

    q_text = (
        f"The financial year of **{biz}** ends on 28 February 20.9. "
        f"A **{asset}** was purchased on credit for **{rand_fmt(new_cost)}** and brought into service on **{12 - months} months into the year** "
        f"(used for exactly **{months} months** before year-end). "
        f"Depreciation is provided at **{rate}% p.a. on cost price**.\n\n"
        f"What is the depreciation expense on this newly acquired vehicle for the financial year ending 28 February 20.9?"
    )

    options = [
        f"{rand_fmt(partial_depr)} ({rand_fmt(new_cost)} × {rate}% × {months}/12).",
        f"{rand_fmt(annual_depr)} (A full 12 months depreciation must be provided on all new assets).",
        f"{rand_fmt(annual_depr - partial_depr)} ({rand_fmt(new_cost)} × {rate}% × {12 - months}/12).",
        f"R0 (New assets are exempt from depreciation in their first financial year).",
    ]
    ans_idx = 0

    worked = (
        f"**Partial-Year Depreciation on New Asset ({asset})**\n\n"
        f"- **Cost Price**: {rand_fmt(new_cost)}\n"
        f"- **Depreciation Rate**: {rate}% per annum on cost\n"
        f"- **Months in Use**: {months} months\n"
        f"- **Calculation**:\n"
        f"  $$\\text{{Depreciation}} = \\text{{Cost}} \\times \\text{{Rate}} \\times \\frac{{\\text{{Months}}}}{{12}}$$\n"
        f"  $$= {rand_fmt(new_cost)} \\times {rate}\\% \\times \\frac{{{months}}}{{12}} = \\mathbf{{{rand_fmt(partial_depr)}}}\\$$\n\n"
        f"**Matching Principle**: Assets are depreciated only for the period they were available for use in generating revenue during the financial year."
    )

    hints = make_hints(
        "Multiply the cost of the new asset by the rate and by months/12.",
        f"Evaluate {rand_fmt(new_cost)} × {rate}% × {months}/12 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=new_cost, acc_depr=partial_depr, proceeds=new_cost - partial_depr)
    return finish("36_partial_year_depreciation_newly_acquired_asset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Total depreciation expense for the year (Disposed + New + Remaining)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_cat = "Vehicles"

    depr_disposed = r.randint(3, 8) * 1000   # Pro-rata to disposal date
    depr_new = r.randint(4, 12) * 1000        # Pro-rata from purchase date
    depr_remaining = r.randint(25, 55) * 1000 # Full 12 months on remaining assets
    total_depr = depr_disposed + depr_new + depr_remaining

    q_text = (
        f"At the financial year-end of **{biz}**, the bookkeeper calculates the depreciation components for **{asset_cat}**:\n"
        f"1. Pro-rata depreciation on an old vehicle sold during the year (Step 1): **{rand_fmt(depr_disposed)}**\n"
        f"2. Pro-rata depreciation on a new replacement vehicle bought during the year: **{rand_fmt(depr_new)}**\n"
        f"3. Full 12 months depreciation on vehicles owned for the entire year: **{rand_fmt(depr_remaining)}**\n\n"
        f"What is the **Total Depreciation on {asset_cat}** for the financial year disclosed in Note 3 and the Income Statement?"
    )

    options = [
        f"{rand_fmt(total_depr)} (Sum of disposed {rand_fmt(depr_disposed)} + new {rand_fmt(depr_new)} + remaining {rand_fmt(depr_remaining)}).",
        f"{rand_fmt(depr_new + depr_remaining)} (Depreciation on the sold vehicle must be excluded from total annual depreciation).",
        f"{rand_fmt(depr_remaining)} (Only remaining assets count toward year-end depreciation).",
        f"{rand_fmt(total_depr + 20000)} (Disposal profit must be added to depreciation).",
    ]
    ans_idx = 0

    worked = (
        f"**Total Depreciation Expense Components ({asset_cat})**\n\n"
        f"The total depreciation expense for any asset category consists of 3 distinct groups:\n"
        f"1. **Disposed Asset (Pro-Rata to sale date)**: {rand_fmt(depr_disposed)}\n"
        f"2. **New Asset (Pro-Rata from acquisition date)**: {rand_fmt(depr_new)}\n"
        f"3. **Remaining Assets (Full 12 months)**: {rand_fmt(depr_remaining)}\n"
        f"4. **Total Depreciation for the Year**:\n"
        f"   $${rand_fmt(depr_disposed)} + {rand_fmt(depr_new)} + {rand_fmt(depr_remaining)} = \\mathbf{{{rand_fmt(total_depr)}}}\\$$\n\n"
        f"**Financial Statement Impact**: This full amount of {rand_fmt(total_depr)} is debited to Depreciation (Operating Expense) and deducted in Note 3."
    )

    hints = make_hints(
        "Add all three depreciation components together: sold asset + new asset + remaining assets.",
        f"Evaluate {rand_fmt(depr_disposed)} + {rand_fmt(depr_new)} + {rand_fmt(depr_remaining)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=350000, open_acc_depr=140000, additions=120000, disposal_cv=35000, depr_year=total_depr)
    return finish("37_total_depreciation_expense_disposed_new_remaining", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Preparing Fixed Asset Register extract for disposed asset."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_id = f"EQ-{r.randint(100, 999)}/B"
    cost = 80000
    acc_dep_prev = 28800
    dep_year3 = 10240
    dep_disposal = 6144
    total_acc_depr = acc_dep_prev + dep_year3 + dep_disposal
    cv = cost - total_acc_depr
    trade_in = 33000
    loss = cv - trade_in

    q_text = (
        f"The Fixed Asset Register of **{biz}** tracks an item of Equipment (**{asset_id}**; Cost: **{rand_fmt(cost)}**; "
        f"Depreciation: 20% p.a. on carrying value). "
        f"Accumulated depreciation at the beginning of the year was **{rand_fmt(acc_dep_prev + dep_year3)}** ({rand_fmt(39040)}). "
        f"Current year pro-rata depreciation to disposal date (9 months) is **{rand_fmt(dep_disposal)}** "
        f"(Total accumulated depreciation: **{rand_fmt(total_acc_depr)}**). "
        f"The asset was traded in for **{rand_fmt(trade_in)}**.\n\n"
        f"What final entries must be recorded in the disposal section of the Fixed Asset Register card?"
    )

    options = [
        f"Carrying value at disposal: {rand_fmt(cv)}; Disposal value / Trade-in: {rand_fmt(trade_in)}; Loss on disposal: {rand_fmt(loss)}.",
        f"Carrying value at disposal: {rand_fmt(cost)}; Disposal value: {rand_fmt(trade_in)}; Profit on disposal: {rand_fmt(trade_in)}.",
        f"Carrying value at disposal: {rand_fmt(total_acc_depr)}; Disposal value: {rand_fmt(cv)}; Loss: R0.",
        f"Carrying value at disposal: R1; Disposal value: {rand_fmt(trade_in)}; Profit: {rand_fmt(trade_in - 1)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Asset Register Card Finalization ({asset_id})**\n\n"
        f"1. **Cost Price**: {rand_fmt(cost)}\n"
        f"2. **Total Accumulated Depreciation**: {rand_fmt(total_acc_depr)}\n"
        f"3. **Carrying Value at Disposal**: {rand_fmt(cost)} − {rand_fmt(total_acc_depr)} = **{rand_fmt(cv)}**\n"
        f"4. **Disposal Value (Trade-in Allowance)**: **{rand_fmt(trade_in)}**\n"
        f"5. **Outcome**: $\\text{{Carrying Value}} ({rand_fmt(cv)}) - \\text{{Trade-in}} ({rand_fmt(trade_in)}) = \\mathbf{{{rand_fmt(loss)}\\text{{ Loss}}}}\\$\n\n"
        f"**Asset Register Function**: The card is stamped 'DISPOSED OF ON 1 DECEMBER', documenting the authorization, sale proceeds, and final loss."
    )

    hints = make_hints(
        "Subtract total accumulated depreciation from cost to get carrying value, then compare with trade-in allowance.",
        f"Carrying value is {rand_fmt(cv)}. Trade-in is {rand_fmt(trade_in)}, resulting in a Loss of {rand_fmt(loss)}.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=f"Equipment {asset_id}", cost_price=cost, acc_depr=total_acc_depr, proceeds=trade_in)
    return finish("38_fixed_asset_register_card_extract_disposal", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Preparing Fixed Asset Register extract for new replacement asset."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)
    asset_id = f"VEH-{r.randint(100, 999)}/N"
    cost = r.randint(220, 360) * 1000
    dep_rate = 20

    q_text = (
        f"When **{biz}** takes delivery of a newly acquired delivery vehicle (**{asset_id}**; Cost: **{rand_fmt(cost)}**) "
        f"from **{supplier}**, the internal control officer sets up a new **Fixed Asset Register Card**.\n\n"
        f"Which comprehensive set of data fields must be documented on this register card at the date of acquisition?"
    )

    options = [
        f"Asset identification code ({asset_id}), vehicle VIN/engine number, date acquired, supplier ({supplier}), physical location/depot, custodian driver, historical cost ({rand_fmt(cost)}), depreciation method ({dep_rate}% p.a.), and estimated useful life.",
        f"Only the vehicle's eventual future selling price, licence plate number, and the managing partner's private residential street address.",
        f"The personal bank credit rating of the vehicle dealership supplier, tyre brand specifications, and the average highway fuel consumption rate.",
        f"The projected second-hand auction market value of the delivery truck estimated twenty years into the future after full write-off.",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Asset Register Setup for New Asset ({asset_id})**\n\n"
        f"A compliant Fixed Asset Register must contain:\n"
        f"1. **Identification**: Asset number, description, make, model, chassis/serial number.\n"
        f"2. **Origin**: Date purchased, supplier name ({supplier}), invoice number.\n"
        f"3. **Cost Basis**: Historical cost ({rand_fmt(cost)}) broken down into purchase price and delivery/installation.\n"
        f"4. **Accounting Policies**: Depreciation rate ({dep_rate}%), method (Cost / Diminishing Balance), residual value.\n"
        f"5. **Physical Control**: Department, designated driver/custodian, physical barcoding tag."
    )

    hints = make_hints(
        "What details does an auditor expect to see on an asset register card for a new vehicle?",
        "Serial/VIN number, acquisition date, cost, depreciation method/rate, location, and assigned custodian.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=f"New Vehicle {asset_id}", cost_price=cost, acc_depr=0, proceeds=cost)
    return finish("39_fixed_asset_register_setup_new_asset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Internal control procedures for asset retirement and disposal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"The external auditors of **{biz}** recommend strengthening internal controls over the disposal of tangible fixed assets. "
        f"Which internal governance protocol must be strictly enforced before any vehicle or equipment is sold, traded in, or scrapped?"
    )

    options = [
        "Formal written authorization by the partners / Board, independent valuation or minimum of three competitive bids for salvage, physical inspection by internal audit, and issuance of a certified scrapping/disposal certificate.",
        "Allowing individual vehicle drivers to sell their delivery vans privately and deposit the cash into petty cash.",
        "Disposing of fixed assets without written documentation to maintain trade secrecy.",
        "Permitting sales representatives to gift surplus machinery to friends without partner approval.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Control Governance for Asset Disposals ({biz})**\n\n"
        f"To prevent asset misappropriation and fraudulent sweetheart sales:\n"
        f"1. **Segregation of Authority**: Staff operating the asset must have ZERO authority to approve its disposal.\n"
        f"2. **Written Authorization**: Signed Board / Partner resolution approving retirement.\n"
        f"3. **Competitive Tendering**: At least 3 independent sealed bids or public auction to ensure fair market value.\n"
        f"4. **Physical Verification**: Verification that the disposed serial number matches the asset register, followed by removal from premises under security supervision."
    )

    hints = make_hints(
        "How do you stop employees from selling company vehicles cheaply to their friends?",
        "Mandate senior partner authorization, competitive tenders/bids, and formal scrapping certificates.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name="Commercial Fleet")
    return finish("40_internal_control_governance_over_asset_disposals", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: FIXED ASSETS NOTE DISCLOSURE (NOTE 3) & FINANCIAL STATEMENTS
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Standard layout of Note 3 (Tangible / Fixed Assets) movement schedule."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Under South African National Curriculum Standards and GAAP for partnerships, what is the mandatory structural "
        f"layout of **Note 3 (Fixed / Tangible Assets)** to the Annual Financial Statements?"
    )

    options = [
        "A 3-tier movement schedule for each asset class (Land & buildings, Vehicles, Equipment, Total) showing: 1. Carrying value at beginning of year (Cost less Accum Depr); 2. Movements during the year (Additions at cost, Disposals at carrying value, Depreciation); 3. Carrying value at end of year (Cost less Accum Depr).",
        "A simple chronological list of all cash stock purchases made during the month taken directly from the Cash Payments Journal.",
        "A graphical pie chart comparing annual delivery vehicle fuel and maintenance expenses against municipal factory electricity charges.",
        "A year-end reconciliation summary of individual trade debtors' and trade creditors' balances extracted from subsidiary ledgers.",
    ]
    ans_idx = 0

    worked = (
        f"**Standard Note 3 Architecture ({biz})**\n\n"
        f"Note 3 reconciles the movement of tangible fixed assets over the financial year across columns:\n"
        f"- **Columns**: Land & Buildings | Vehicles | Equipment | Total\n"
        f"- **Tier 1 (Beginning of year)**:\n"
        f"  * Cost price\n"
        f"  * Accumulated depreciation (in brackets)\n"
        f"  * **Carrying value at beginning of year**\n"
        f"- **Tier 2 (Movements during year)**:\n"
        f"  * Additions at cost (+)\n"
        f"  * Disposals at CARRYING VALUE (in brackets)\n"
        f"  * Depreciation for the year (in brackets)\n"
        f"- **Tier 3 (End of year)**:\n"
        f"  * Cost price\n"
        f"  * Accumulated depreciation (in brackets)\n"
        f"  * **Carrying value at end of year**"
    )

    hints = make_hints(
        "What are the three tiers in Note 3?",
        "Carrying value at beginning of year, Movements (Additions, Disposals at carrying value, Depreciation), and Carrying value at end of year.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz)
    return finish("41_standard_layout_note_three_tangible_assets", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Disclosing Carrying Value at beginning of year in Note 3."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_col = "Equipment"

    cost_beg = r.randint(180, 320) * 1000
    acc_beg = int(cost_beg * r.choice([0.35, 0.45, 0.55]))
    cv_beg = cost_beg - acc_beg

    q_text = (
        f"In preparing Note 3 for **{biz}**, the records show **Cost of {asset_col} on 1 March 20.8: {rand_fmt(cost_beg)}** "
        f"and **Accumulated Depreciation on {asset_col}: {rand_fmt(acc_beg)}**.\n\n"
        f"How should the opening carrying value section for {asset_col} be presented in Note 3?"
    )

    options = [
        f"Cost price: {rand_fmt(cost_beg)}; Accumulated depreciation: ({rand_fmt(acc_beg)}); Carrying value at beginning of year: {rand_fmt(cv_beg)}.",
        f"Cost price: {rand_fmt(cost_beg)}; Carrying value at beginning of year: {rand_fmt(cost_beg)} (Accumulated depreciation is omitted at the beginning).",
        f"Carrying value at beginning of year: {rand_fmt(cost_beg + acc_beg)}.",
        f"Accumulated depreciation: {rand_fmt(acc_beg)}; Carrying value: R0.",
    ]
    ans_idx = 0

    worked = (
        f"**Note 3 Opening Carrying Value Disclosure ({asset_col})**\n\n"
        f"| Item | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Cost price | {rand_fmt(cost_beg)} |\n"
        f"| Accumulated depreciation | ({rand_fmt(acc_beg)}) |\n"
        f"| **Carrying value at beginning of year** | **{rand_fmt(cv_beg)}** |\n\n"
        f"**Verification**: {rand_fmt(cost_beg)} − {rand_fmt(acc_beg)} = {rand_fmt(cv_beg)}."
    )

    hints = make_hints(
        "Present Cost, subtract Accumulated Depreciation in brackets, and show the net Carrying Value.",
        f"Evaluate {rand_fmt(cost_beg)} - {rand_fmt(acc_beg)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=cost_beg, open_acc_depr=acc_beg)
    return finish("42_disclosing_carrying_value_at_beginning_of_year_note3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Disclosing Movements during the year: Additions at cost."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_col = "Vehicles"

    cash_addition = r.randint(80, 160) * 1000
    credit_addition = r.randint(120, 220) * 1000
    tot_additions = cash_addition + credit_addition

    q_text = (
        f"During the financial year, **{biz}** acquired two new delivery vehicles:\n"
        f"• One vehicle paid by cash/EFT (recorded in CPJ): **{rand_fmt(cash_addition)}**\n"
        f"• One vehicle purchased on credit from Orapi Motors (recorded in CJ): **{rand_fmt(credit_addition)}**\n\n"
        f"What figure must be disclosed on the **'Additions at cost'** line in Note 3 under Vehicles?"
    )

    options = [
        f"{rand_fmt(tot_additions)} (Both cash and credit additions are combined and recorded at historical cost).",
        f"{rand_fmt(cash_addition)} (Only cash additions are included in Note 3).",
        f"{rand_fmt(credit_addition)} (Only credit additions are recorded in Note 3).",
        f"{rand_fmt(tot_additions // 2)} (Additions are averaged over the year).",
    ]
    ans_idx = 0

    worked = (
        f"**Note 3 Movements: Additions at Cost ({asset_col})**\n\n"
        f"1. **Cash Additions (CPJ)**: {rand_fmt(cash_addition)}\n"
        f"2. **Credit Additions (CJ)**: {rand_fmt(credit_addition)}\n"
        f"3. **Total Additions at Cost**: {rand_fmt(cash_addition)} + {rand_fmt(credit_addition)} = **{rand_fmt(tot_additions)}**\n\n"
        f"**Standard Rule**: In Note 3, all acquisitions of tangible assets during the period (whether paid in cash, bought on credit, or contributed as capital by a partner) are aggregated at their historical cost prices."
    )

    hints = make_hints(
        "Does 'Additions at cost' include both cash and credit vehicle purchases?",
        "Yes; add cash additions and credit additions together.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, additions=tot_additions)
    return finish("43_disclosing_movements_additions_at_cost_note3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Disclosing Movements during the year: Disposals at CARRYING VALUE."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_col = "Vehicles"

    cost = r.randint(140, 240) * 1000
    acc_depr = int(cost * 0.60)
    cv = cost - acc_depr
    selling_price = cv + r.randint(10, 25) * 1000

    q_text = (
        f"During the year, **{biz}** sold a vehicle for **{rand_fmt(selling_price)}**. "
        f"The vehicle originally cost **{rand_fmt(cost)}**, and accumulated depreciation up to the date of sale "
        f"was **{rand_fmt(acc_depr)}** (Carrying value: **{rand_fmt(cv)}**).\n\n"
        f"What exact figure must be entered on the **'Asset disposal at carrying value'** line in Note 3?"
    )

    options = [
        f"({rand_fmt(cv)}) [Disposals in Note 3 MUST strictly be entered at carrying value in brackets, never cost or selling price!]",
        f"({rand_fmt(cost)}) [The original cost price must be deducted in the movements section].",
        f"{rand_fmt(selling_price)} [The selling price received must be entered as a positive inflow].",
        f"({rand_fmt(selling_price)}) [The selling price must be entered in brackets].",
    ]
    ans_idx = 0

    worked = (
        f"**The Golden Rule of Note 3 Disposals ({asset_col})**\n\n"
        f"- **Original Cost**: {rand_fmt(cost)}\n"
        f"- **Accumulated Depreciation to date of sale**: {rand_fmt(acc_depr)}\n"
        f"- **Carrying Value at disposal**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n"
        f"- **Selling Price / Proceeds**: {rand_fmt(selling_price)}\n\n"
        f"**CRITICAL ACCOUNTING MANDATE**:\n"
        f"The Movements section of Note 3 tracks changes in **CARRYING VALUE**. Therefore, the disposal entry is "
        f"**STRICTLY AT CARRYING VALUE: ({rand_fmt(cv)})**.\n"
        f"- Entering the Cost ({rand_fmt(cost)}) is WRONG.\n"
        f"- Entering the Selling Price ({rand_fmt(selling_price)}) is WRONG.\n"
        f"- The profit on sale ({rand_fmt(selling_price - cv)}) is reported in the Income Statement, NOT in Note 3."
    )

    hints = make_hints(
        "At what value are disposals disclosed in the movements section of Note 3?",
        "Strictly at CARRYING VALUE (in brackets): Cost less total accumulated depreciation to date of sale.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, disposal_cv=cv)
    return finish("44_disclosing_movements_disposals_strictly_at_carrying_value", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Disclosing Movements during the year: Depreciation expense."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_col = "Equipment"

    depr_year = r.randint(28, 65) * 1000

    q_text = (
        f"The total depreciation expense calculated on **{asset_col}** for the entire financial year "
        f"(including pro-rata depreciation on disposed equipment and remaining equipment) is **{rand_fmt(depr_year)}**.\n\n"
        f"How is this figure presented in the Movements section of Note 3?"
    )

    options = [
        f"({rand_fmt(depr_year)}) in brackets, because depreciation reduces the carrying value of fixed assets.",
        f"+{rand_fmt(depr_year)} as a positive addition to non-current assets.",
        f"R0 (Depreciation is only disclosed in the Income Statement, not in Note 3).",
        f"({rand_fmt(depr_year * 2)}) because depreciation must be doubled for tax purposes.",
    ]
    ans_idx = 0

    worked = (
        f"**Depreciation Disclosure in Note 3 ({asset_col})**\n\n"
        f"- **Line Item**: 'Depreciation for the year'\n"
        f"- **Presentation**: **({rand_fmt(depr_year)})** [Always in brackets]\n"
        f"- **Impact on Carrying Value**: Directly decreases opening carrying value + additions to arrive at closing carrying value."
    )

    hints = make_hints(
        "Does depreciation increase or reduce carrying value in Note 3?",
        "It reduces carrying value, so it is shown in brackets: (Amount).",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, depr_year=depr_year)
    return finish("45_disclosing_movements_depreciation_in_brackets_note3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Disclosing Carrying Value at end of year in Note 3."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_col = "Vehicles"

    cost_close = r.randint(400, 650) * 1000
    acc_close = int(cost_close * r.choice([0.30, 0.40, 0.50]))
    cv_close = cost_close - acc_close

    q_text = (
        f"At the end of the financial year on 28 February 20.9, the General Ledger of **{biz}** shows "
        f"**{asset_col} cost: {rand_fmt(cost_close)}** and **Accumulated Depreciation on {asset_col}: {rand_fmt(acc_close)}**.\n\n"
        f"How should the closing carrying value tier be presented at the bottom of Note 3 for {asset_col}?"
    )

    options = [
        f"Cost price: {rand_fmt(cost_close)}; Accumulated depreciation: ({rand_fmt(acc_close)}); Carrying value at end of year: {rand_fmt(cv_close)}.",
        f"Carrying value at end of year: {rand_fmt(cost_close)}; Accumulated depreciation is excluded.",
        f"Carrying value at end of year: {rand_fmt(cost_close + acc_close)}.",
        f"Cost price: {rand_fmt(cv_close)}; Accumulated depreciation: R0.",
    ]
    ans_idx = 0

    worked = (
        f"**Note 3 Closing Carrying Value Disclosure ({asset_col})**\n\n"
        f"| Item | Amount |\n"
        f"| :--- | :--- |\n"
        f"| **Carrying value at end of year** | **{rand_fmt(cv_close)}** |\n"
        f"| Cost price | {rand_fmt(cost_close)} |\n"
        f"| Accumulated depreciation | ({rand_fmt(acc_close)}) |\n\n"
        f"**Reconciliation Integrity**: The closing carrying value ({rand_fmt(cv_close)}) calculated from Cost − Accum Depr MUST equal Opening Carrying Value + Additions − Disposals (CV) − Depreciation."
    )

    hints = make_hints(
        "Subtract closing accumulated depreciation from closing cost price.",
        f"Evaluate {rand_fmt(cost_close)} - {rand_fmt(acc_close)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=cost_close - 50000, open_acc_depr=acc_close - 20000)
    return finish("46_disclosing_carrying_value_at_end_of_year_note3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Tracing Note 3 closing carrying values into Balance Sheet."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    cv_land = r.randint(500, 900) * 1000
    cv_veh = r.randint(250, 450) * 1000
    cv_equip = r.randint(120, 260) * 1000
    total_non_current = cv_land + cv_veh + cv_equip

    q_text = (
        f"The completed Note 3 (Fixed/Tangible Assets) of **{biz}** shows the following closing carrying values:\n"
        f"• Land and buildings: **{rand_fmt(cv_land)}**\n"
        f"• Vehicles: **{rand_fmt(cv_veh)}**\n"
        f"• Equipment: **{rand_fmt(cv_equip)}**\n"
        f"• **Total Fixed Assets**: **{rand_fmt(total_non_current)}**\n\n"
        f"Where and at what amount does this figure transfer to the face of the **Balance Sheet (Statement of Financial Position)**?"
    )

    options = [
        f"Under Non-Current Assets on the face of the Balance Sheet as 'Tangible / Fixed Assets (Note 3)': {rand_fmt(total_non_current)}.",
        f"Under Current Assets as 'Cash and Cash Equivalents': {rand_fmt(total_non_current)}.",
        f"Under Owner's Equity as 'Partners Capital Reserves': {rand_fmt(total_non_current)}.",
        f"Under Current Liabilities as 'Trade and Other Payables': {rand_fmt(total_non_current)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Presentation of Note 3 Total ({biz})**\n\n"
        f"- **Note 3 Total Closing Carrying Value**: **{rand_fmt(total_non_current)}**\n"
        f"- **Balance Sheet Location**:\n"
        f"  * **ASSETS**\n"
        f"  * **Non-Current Assets**\n"
        f"  * **Fixed / Tangible Assets (Note 3)**: **{rand_fmt(total_non_current)}**\n\n"
        f"**Core Linkage**: The face of the Balance Sheet presents only the aggregate carrying value of all non-current tangible assets. The granular details (cost, accumulated depreciation, additions, disposals) are found in Note 3."
    )

    hints = make_hints(
        "Where do fixed assets appear on the Balance Sheet?",
        "Under Non-Current Assets as 'Fixed/Tangible Assets (Note 3)'.",
        worked,
    )

    d_spec = build_tangible_assets_note_movements_svg(r, business_name=biz, open_cost=total_non_current, open_acc_depr=int(total_non_current * 0.3))
    return finish("47_tracing_note_three_total_into_balance_sheet", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Tracing Profit on Sale of Asset into Income Statement."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    profit = r.randint(12, 35) * 1000

    q_text = (
        f"During the financial year, **{biz}** made a **Profit on Sale of Asset of {rand_fmt(profit)}** "
        f"upon disposing of an old delivery van.\n\n"
        f"Where and under which specific section is this profit disclosed in the **Statement of Comprehensive Income (Income Statement)**?"
    )

    options = [
        f"Under Other Operating Income (added to Gross Profit).",
        f"Under Sales Revenue as trading turnover.",
        f"Under Operating Expenses (deducted from Gross Profit).",
        f"Under Financial Assets in the Balance Sheet.",
    ]
    ans_idx = 0

    worked = (
        f"**Income Statement Disclosure of Profit on Disposal ({biz})**\n\n"
        f"- **Section**: **Other Operating Income**\n"
        f"- **Presentation**:\n"
        f"  * Gross Operating Income\n"
        f"  * Gross Profit\n"
        f"  * **Other Operating Income**:\n"
        f"    - Fee Income\n"
        f"    - Rent Income\n"
        f"    - **Profit on Sale of Asset**: **{rand_fmt(profit)}**\n\n"
        f"**Reasoning**: Selling fixed assets is not the business's primary trading activity, so the gain is categorized as Other Operating Income rather than Sales turnover."
    )

    hints = make_hints(
        "Is a profit on selling an old vehicle part of Sales, or is it Other Operating Income?",
        "It is non-trading operating income: Other Operating Income.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, cost_price=120000, acc_depr=70000, proceeds=50000 + profit)
    return finish("48_tracing_profit_on_sale_into_income_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Tracing Loss on Sale of Asset into Income Statement."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    loss = r.randint(8, 26) * 1000

    q_text = (
        f"**{biz}** incurs a **Loss on Sale of Asset of {rand_fmt(loss)}** upon disposing of obsolete equipment.\n\n"
        f"Where and under which specific section is this loss disclosed in the **Statement of Comprehensive Income (Income Statement)**?"
    )

    options = [
        f"Under Operating Expenses (deducted along with other overheads like salaries, rent, and depreciation).",
        f"Under Cost of Sales (increasing the cost of trading merchandise).",
        f"Under Other Operating Income as a negative bracketed figure.",
        f"Directly in the Balance Sheet as a deduction from Partners Capital.",
    ]
    ans_idx = 0

    worked = (
        f"**Income Statement Disclosure of Loss on Disposal ({biz})**\n\n"
        f"- **Section**: **Operating Expenses**\n"
        f"- **Presentation**:\n"
        f"  * Operating Expenses:\n"
        f"    - Salaries and Wages\n"
        f"    - Rent Expense\n"
        f"    - Depreciation\n"
        f"    - **Loss on Sale of Asset**: **{rand_fmt(loss)}**\n\n"
        f"**Reasoning**: A loss on disposal represents unamortized capital cost that was not recovered through disposal proceeds, recognized as an operating expense in the period of disposal."
    )

    hints = make_hints(
        "Is a loss on selling equipment treated as an operating expense or cost of sales?",
        "Operating Expenses, alongside depreciation and administrative expenses.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, cost_price=120000, acc_depr=60000, proceeds=60000 - loss)
    return finish("49_tracing_loss_on_sale_into_income_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Asset Disposal Master Case: depreciation, journals, ledger, and Note 3."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    # Master case numbers
    cost = 180000
    open_acc = 72000
    rate = 20
    months = 6
    pro_rata_depr = int(cost * (rate / 100) * (months / 12))  # 18 000
    tot_acc = open_acc + pro_rata_depr                        # 90 000
    cv = cost - tot_acc                                       # 90 000
    trade_in = 105000
    profit = trade_in - cv                                    # 15 000

    q_text = (
        f"**Comprehensive Master Problem ({biz})**:\n"
        f"• Financial year ends: 28 February 20.9\n"
        f"• On 1 September 20.8 (6 months into the year), a delivery van was traded in for **{rand_fmt(trade_in)}** on a new van.\n"
        f"• Original cost of the old van: **{rand_fmt(cost)}** (Depreciation: 20% p.a. on cost price)\n"
        f"• Accumulated depreciation on 1 March 20.8: **{rand_fmt(open_acc)}**\n\n"
        f"Which complete set of figures correctly summarizes: 1. Current year pro-rata depreciation; 2. Carrying value on disposal date; "
        f"3. Profit/Loss on disposal; and 4. Disposals figure in Note 3?"
    )

    options = [
        f"1. Current year depreciation: {rand_fmt(pro_rata_depr)}; 2. Carrying value at disposal: {rand_fmt(cv)}; 3. Profit on sale: {rand_fmt(profit)}; 4. Note 3 disposal line: ({rand_fmt(cv)}).",
        f"1. Current year depreciation: {rand_fmt(cost * 0.20)}; 2. Carrying value at disposal: {rand_fmt(cost - open_acc)}; 3. Loss: {rand_fmt(10000)}; 4. Note 3 disposal line: ({rand_fmt(cost)}).",
        f"1. Current year depreciation: R0; 2. Carrying value at disposal: {rand_fmt(cost)}; 3. Profit: {rand_fmt(trade_in)}; 4. Note 3 disposal line: {rand_fmt(trade_in)}.",
        f"1. Current year depreciation: {rand_fmt(pro_rata_depr)}; 2. Carrying value: {rand_fmt(cv)}; 3. Profit: {rand_fmt(profit)}; 4. Note 3 disposal line: ({rand_fmt(trade_in)}).",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Case Solution ({biz})**\n\n"
        f"1. **Step 1: Current Year Pro-Rata Depreciation (6 months)**:\n"
        f"   - {rand_fmt(cost)} × 20% × 6/12 = **{rand_fmt(pro_rata_depr)}**\n"
        f"2. **Total Accumulated Depreciation at Disposal**:\n"
        f"   - {rand_fmt(open_acc)} (opening) + {rand_fmt(pro_rata_depr)} (current) = **{rand_fmt(tot_acc)}**\n"
        f"3. **Carrying Value at Disposal Date**:\n"
        f"   - {rand_fmt(cost)} − {rand_fmt(tot_acc)} = **{rand_fmt(cv)}**\n"
        f"4. **Profit on Sale of Asset**:\n"
        f"   - Trade-in Allowance ({rand_fmt(trade_in)}) − Carrying Value ({rand_fmt(cv)}) = **{rand_fmt(profit)} Profit**\n"
        f"5. **Note 3 Disposals Entry**:\n"
        f"   - Entered strictly at carrying value in brackets: **({rand_fmt(cv)})**"
    )

    hints = make_hints(
        "Calculate pro-rata depreciation for 6 months, add to opening accumulated depreciation, subtract from cost to find carrying value, then compare with trade-in allowance.",
        f"Depreciation: {rand_fmt(pro_rata_depr)}; Carrying value: {rand_fmt(cv)}; Profit: {rand_fmt(profit)}; Note 3: ({rand_fmt(cv)}).",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name="Delivery Van", cost_price=cost, curr_depr=pro_rata_depr, tot_acc_depr=tot_acc, proceeds=trade_in)
    return finish("50_comprehensive_asset_disposal_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_posting_to_fixed_asset_account_cost_removal": arch_26,
    "27_posting_accumulated_depreciation_account_disposal_clearing": arch_27,
    "28_accounting_equation_impact_cash_sale_profit": arch_28,
    "29_vat_implications_asset_disposal_output_tax": arch_29,
    "30_insufficient_insurance_coverage_disposal_loss": arch_30,
    "31_compound_trade_in_transaction_mechanics": arch_31,
    "32_calculating_net_liability_after_trade_in": arch_32,
    "33_recording_new_asset_purchase_on_credit_cj": arch_33,
    "34_trade_in_allowance_general_journal_entry": arch_34,
    "35_recording_remaining_cash_settlement_in_cpj": arch_35,
    "36_partial_year_depreciation_newly_acquired_asset": arch_36,
    "37_total_depreciation_expense_disposed_new_remaining": arch_37,
    "38_fixed_asset_register_card_extract_disposal": arch_38,
    "39_fixed_asset_register_setup_new_asset": arch_39,
    "40_internal_control_governance_over_asset_disposals": arch_40,
    "41_standard_layout_note_three_tangible_assets": arch_41,
    "42_disclosing_carrying_value_at_beginning_of_year_note3": arch_42,
    "43_disclosing_movements_additions_at_cost_note3": arch_43,
    "44_disclosing_movements_disposals_strictly_at_carrying_value": arch_44,
    "45_disclosing_movements_depreciation_in_brackets_note3": arch_45,
    "46_disclosing_carrying_value_at_end_of_year_note3": arch_46,
    "47_tracing_note_three_total_into_balance_sheet": arch_47,
    "48_tracing_profit_on_sale_into_income_statement": arch_48,
    "49_tracing_loss_on_sale_into_income_statement": arch_49,
    "50_comprehensive_asset_disposal_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

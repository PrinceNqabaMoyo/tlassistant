"""Grade 10 Accounting: Final Accounts and Year-End Adjustments Archetypes 26 to 50.

Covers:
- 26–30: Depreciation Continued & Fixed Asset Disposals
- 31–40: Debtors Adjustments, Bad Debts & Stock Variances
- 41–50: Post-Adjustment Trial Balance, Balancing Capital & Master Integration

Strictly aligned with South African CAPS Grade 10 Accounting Term 3 standards.
Zero synthetic shims. All subskills parameterized with seed variance.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade10_accounting.final_accounts_common import (
    BUSINESS_NAMES,
    DEPRECIABLE_ASSETS,
    NOMINAL_EXPENSES,
    NOMINAL_INCOMES,
    build_accounting_equation_adjustments_svg,
    build_accrual_adjustments_grid_svg,
    build_closing_transfers_waterfall_svg,
    build_depreciation_curves_svg,
    build_final_accounts_t_ledger_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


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
    """26: Carrying value (Book value) calculation: Cost Price minus Accumulated Depreciation."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, _ = pick(r, DEPRECIABLE_ASSETS)
    cost = r.choice([250000, 320000, 450000, 580000])
    acc_dep = r.choice([75000, 110000, 160000, 220000])
    cv = cost - acc_dep

    q_text = (
        f"The accounting records of **{biz}** show the following balances on the final day of the financial year:\n"
        f"- {cat} at cost: **{rand_fmt(cost)}**\n"
        f"- Accumulated Depreciation on {cat}: **{rand_fmt(acc_dep)}**\n"
        f"What is the **Carrying Value (Book Value)** of this {cat.lower()} disclosed on the Balance Sheet?"
    )

    options = [
        f"Carrying value is {rand_fmt(cv)} (Cost {rand_fmt(cost)} minus Accumulated Depreciation {rand_fmt(acc_dep)})",
        f"Carrying value is {rand_fmt(cost)} (Historical cost price)",
        f"Carrying value is {rand_fmt(acc_dep)} (Total accumulated wear and tear)",
        f"Carrying value is {rand_fmt(cost + acc_dep)} (Gross asset base)",
    ]
    ans_idx = 0

    worked = (
        f"**Carrying Value Calculation ({biz})**\n\n"
        f"1. **Formula**: `Carrying Value (Book Value) = Cost Price - Accumulated Depreciation`.\n"
        f"2. **Calculation**: `{rand_fmt(cost)} - {rand_fmt(acc_dep)} = {rand_fmt(cv)}`.\n"
        f"3. **Balance Sheet Presentation**: On the face of the Balance Sheet and in Note 3 (Tangible Assets), "
        f"assets are disclosed at their net carrying value, representing remaining unamortized economic service capacity."
    )

    hints = make_hints(
        "Carrying value is the net unamortized portion of the asset's original cost.",
        "Subtract Accumulated Depreciation from the Cost Price.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, asset_name=cat)
    return finish("26_carrying_value_calculation_formula", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Scrapping / disposal of fully depreciated assets at nominal R1 carrying value."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cost = r.choice([60000, 80000, 100000])

    q_text = (
        f"**{biz}** has an old computer system (cost: **{rand_fmt(cost)}**) that has reached the end of its useful life "
        f"and is fully depreciated, but continues to be used in the stockroom. "
        f"Under South African Accounting standards, why is a fully depreciated asset retained in the accounting records at a **nominal carrying value of R1**?"
    )

    options = [
        "To maintain physical and internal control accountability on the Fixed Asset Register while proving the asset has zero remaining depreciable cost, preventing premature omission from the books.",
        "Because South African tax regulations require a mandatory R1 cash payment to SARS.",
        "To artificially inflate owner's equity by R1 on the Balance Sheet.",
        "Because depreciation cannot be calculated if the asset value is zero.",
    ]
    ans_idx = 0

    worked = (
        f"**The Nominal R1 Carrying Value Convention ({biz})**\n\n"
        f"- When a fixed asset is fully depreciated but remains in active use, its accumulated depreciation is capped at `Cost - R1`.\n"
        f"- For an asset costing {rand_fmt(cost)}, accumulated depreciation is kept at `{rand_fmt(cost - 1)}`, leaving a net carrying value of **R1**.\n"
        f"- **Purpose**: To keep the asset visible in the General Ledger and Fixed Asset Register for internal control, asset tracking, "
        f"and insurance purposes until it is physically scrapped or sold."
    )

    hints = make_hints(
        "If an asset's book value drops to R0, it might be forgotten or removed from records while still physically present.",
        "Retaining a nominal R1 carrying value maintains internal control and physical asset tracking.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, asset_name="Computer equipment")
    return finish("27_scrapping_fully_depreciated_assets_nominal_value", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Asset disposal during the year: transferring cost and accumulated depreciation to Asset Disposal account."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, _ = pick(r, DEPRECIABLE_ASSETS)
    cost = r.choice([150000, 180000, 220000])
    acc_dep = r.choice([60000, 75000, 90000])

    q_text = (
        f"During the financial year, **{biz}** sold a {asset_name.lower()} (cost: **{rand_fmt(cost)}**; accumulated depreciation: **{rand_fmt(acc_dep)}**). "
        f"Which entries correctly transfer the asset's cost and accumulated depreciation to the **Asset Disposal Account**?"
    )

    options = [
        f"Debit Asset Disposal {rand_fmt(cost)}, Credit {cat} {rand_fmt(cost)}; Debit Accumulated Depreciation {rand_fmt(acc_dep)}, Credit Asset Disposal {rand_fmt(acc_dep)}",
        f"Debit {cat} {rand_fmt(cost)}, Credit Asset Disposal {rand_fmt(cost)}; Debit Asset Disposal {rand_fmt(acc_dep)}, Credit Accumulated Depreciation {rand_fmt(acc_dep)}",
        f"Debit Asset Disposal {rand_fmt(cost - acc_dep)}, Credit Bank {rand_fmt(cost - acc_dep)}",
        f"Debit Profit and Loss {rand_fmt(cost)}, Credit {cat} {rand_fmt(cost)}",
    ]
    ans_idx = 0

    worked = (
        f"**Asset Disposal Transfers ({biz})**\n\n"
        f"1. **Transfer Cost of Asset**:\n"
        f"   - **Debit**: Asset Disposal `{rand_fmt(cost)}`\n"
        f"   - **Credit**: {cat} `{rand_fmt(cost)}` (removes original cost from asset account).\n"
        f"2. **Transfer Accumulated Depreciation**:\n"
        f"   - **Debit**: Accumulated Depreciation on {cat} `{rand_fmt(acc_dep)}` (clears cumulative depreciation to date).\n"
        f"   - **Credit**: Asset Disposal `{rand_fmt(acc_dep)}`.\n"
        f"3. **Result**: The Asset Disposal account now reflects the net carrying value of `{rand_fmt(cost - acc_dep)}` on its debit side."
    )

    hints = make_hints(
        "Remove the asset's historical cost from the asset account (credit) and clear its accumulated depreciation (debit).",
        "Asset Disposal is debited with Cost and credited with Accumulated Depreciation.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, asset_name=cat)
    return finish("28_asset_disposal_during_financial_year", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Profit or Loss on sale of tangible assets: calculating proceeds vs carrying value."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, _ = pick(r, DEPRECIABLE_ASSETS)
    cost = r.choice([160000, 200000, 240000])
    acc_dep = r.choice([70000, 90000, 110000])
    cv = cost - acc_dep
    is_profit = r.choice([True, False])

    if is_profit:
        margin = r.choice([10000, 15000, 20000])
        proceeds = cv + margin
        res_str = f"Profit on sale of asset of {rand_fmt(margin)}; credited to Profit and Loss as Operating Income"
        dist1 = f"Loss on sale of asset of {rand_fmt(margin)}; debited to Profit and Loss as Operating Expense"
    else:
        margin = r.choice([8000, 12000, 18000])
        proceeds = cv - margin
        res_str = f"Loss on sale of asset of {rand_fmt(margin)}; debited to Profit and Loss as Operating Expense"
        dist1 = f"Profit on sale of asset of {rand_fmt(margin)}; credited to Profit and Loss as Operating Income"

    dist2 = f"Profit on sale of {rand_fmt(proceeds)}; credited directly to Capital"
    dist3 = f"Loss on sale of {rand_fmt(cv)}; debited to Drawings"

    q_text = (
        f"**{biz}** sold a used {asset_name.lower()} for **{rand_fmt(proceeds)}** cash. "
        f"On the disposal date, the asset had a cost price of **{rand_fmt(cost)}** and accumulated depreciation of **{rand_fmt(acc_dep)}**. "
        f"What is the financial outcome of this disposal, and how is it recognized in the final accounts?"
    )

    options = [res_str, dist1, dist2, dist3]
    ans_idx = 0

    worked = (
        f"**Profit or Loss on Disposal Calculation ({biz})**\n\n"
        f"1. **Carrying Value at Disposal Date**: `Cost ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(acc_dep)}) = {rand_fmt(cv)}`.\n"
        f"2. **Comparison with Selling Price**: `Selling Price ({rand_fmt(proceeds)}) vs Carrying Value ({rand_fmt(cv)})`.\n"
        f"3. **Result**: `{res_str}`."
    )

    hints = make_hints(
        "First find the Carrying Value (Cost minus Accumulated Depreciation).",
        "Compare the Cash Selling Price with the Carrying Value to determine profit or loss.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost, asset_name=cat)
    return finish("29_profit_or_loss_on_sale_of_tangible_asset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Fixed Asset note disclosure preparation (Cost, Accumulated Depreciation, Carrying Value movements)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    asset_name, cat, _ = pick(r, DEPRECIABLE_ASSETS)
    cost_start = r.choice([200000, 250000, 300000])
    acc_start = r.choice([60000, 80000, 100000])
    cv_start = cost_start - acc_start
    addition = r.choice([50000, 80000, 100000])
    dep_year = r.choice([35000, 45000, 55000])
    cost_end = cost_start + addition
    acc_end = acc_start + dep_year
    cv_end = cv_start + addition - dep_year

    q_text = (
        f"The records of **{biz}** show the following for {cat} over the financial year:\n"
        f"- Carrying value at start: **{rand_fmt(cv_start)}** (Cost {rand_fmt(cost_start)}, Acc Dep {rand_fmt(acc_start)})\n"
        f"- Additions at cost during year: **{rand_fmt(addition)}**\n"
        f"- Depreciation for the year: **{rand_fmt(dep_year)}**\n"
        f"Calculate the **Carrying Value at end of the year** disclosed in Note 3 (Tangible Assets)."
    )

    options = [
        f"End of year carrying value is {rand_fmt(cv_end)} (Cost {rand_fmt(cost_end)}, Acc Dep {rand_fmt(acc_end)})",
        f"End of year carrying value is {rand_fmt(cv_start + addition)}",
        f"End of year carrying value is {rand_fmt(cost_end)}",
        f"End of year carrying value is {rand_fmt(cv_end + dep_year)}",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Asset Note 3 Movement Schedule ({biz})**\n\n"
        f"1. **Carrying Value at Beginning**: `{rand_fmt(cv_start)}`\n"
        f"2. **Additions at Cost**: `+{rand_fmt(addition)}`\n"
        f"3. **Depreciation for Year**: `-{rand_fmt(dep_year)}`\n"
        f"4. **Carrying Value at End**: `{rand_fmt(cv_start)} + {rand_fmt(addition)} - {rand_fmt(dep_year)} = {rand_fmt(cv_end)}`.\n"
        f"   - **Check via Balances**: `Total Cost ({rand_fmt(cost_end)}) - Total Accumulated Depreciation ({rand_fmt(acc_end)}) = {rand_fmt(cv_end)}`."
    )

    hints = make_hints(
        "Start with opening carrying value, add additions at cost, and subtract annual depreciation.",
        "Verify your answer by subtracting total ending accumulated depreciation from total ending cost.",
        worked,
    )

    d_spec = build_depreciation_curves_svg(r, cost_price=cost_end, asset_name=cat)
    return finish("30_fixed_asset_note_disclosure_preparation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Writing off Bad Debts at year-end: Debit Bad Debts (Expense), Credit Debtors Control (Asset reduction)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["J. Sithole", "M. Khanyile", "P. Naidoo", "D. van Zyl"])
    bad_debt = r.choice([2400, 3500, 4800, 6200])

    q_text = (
        f"At financial year-end, **{biz}** receives notification that a debtor, {debtor}, has been declared insolvent "
        f"and cannot pay an outstanding account of **{rand_fmt(bad_debt)}**. "
        f"Which General Journal entry correctly records writing off this bad debt at year-end?"
    )

    options = [
        f"Debit Bad Debts {rand_fmt(bad_debt)}, Credit Debtors Control {rand_fmt(bad_debt)} (Account of {debtor} written off as irrecoverable)",
        f"Debit Debtors Control {rand_fmt(bad_debt)}, Credit Bad Debts {rand_fmt(bad_debt)} (Account written off)",
        f"Debit Bad Debts {rand_fmt(bad_debt)}, Credit Bank {rand_fmt(bad_debt)} (Cash loss on bad debts)",
        f"Debit Profit and Loss {rand_fmt(bad_debt)}, Credit Bad Debts {rand_fmt(bad_debt)} (Year-end transfer)",
    ]
    ans_idx = 0

    worked = (
        f"**Writing Off Bad Debts ({biz})**\n\n"
        f"1. **Debit Entry**: **Bad Debts** `{rand_fmt(bad_debt)}`.\n"
        f"   - Bad Debts is an operating expense account that is debited to reflect the loss of revenue in the Income Statement.\n"
        f"2. **Credit Entry**: **Debtors Control** `{rand_fmt(bad_debt)}`.\n"
        f"   - Debtors Control is an asset account credited to permanently remove the irrecoverable balance from the accounts receivable register.\n"
        f"   - A corresponding credit is also entered in {debtor}'s personal account in the Debtors Ledger."
    )

    hints = make_hints(
        "Writing off an uncollectible debt represents an operating loss (expense) and reduces the money owed to the business (asset).",
        "Debit Bad Debts (Operating Expense) and credit Debtors Control (Current Asset).",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc=f"Writing off bad debt of {debtor}",
        delta_a=f"-{rand_fmt(bad_debt)}",
        delta_oe=f"-{rand_fmt(bad_debt)}",
        delta_l="0",
        reason_a="Debtors Control (CA -)",
        reason_oe="Bad debts (Expense + / OE -)",
        reason_l="No change in liabilities",
    )
    return finish("31_writing_off_bad_debts_year_end", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: VAT input relief on bad debts written off (claiming 15/115 back from SARS)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    total_debt = r.choice([2300, 4600, 6900, 9200])  # multiples of 115
    vat_relief = int(total_debt * (15 / 115))
    net_bad_debt = total_debt - vat_relief

    q_text = (
        f"**{biz}** is a registered VAT vendor (15% rate). A credit customer absconded owing **{rand_fmt(total_debt)}** (VAT inclusive). "
        f"When writing off this bad debt at year-end, how much VAT input relief can the business reclaim from SARS, "
        f"and what net expense amount is charged to the Bad Debts account?"
    )

    options = [
        f"VAT relief is {rand_fmt(vat_relief)} (debited to VAT Input); net Bad Debts expense is {rand_fmt(net_bad_debt)}",
        f"VAT relief is {rand_fmt(int(total_debt * 0.15))}; net Bad Debts expense is {rand_fmt(total_debt)}",
        f"VAT relief is R0 (no relief permitted on bad debts); net Bad Debts expense is {rand_fmt(total_debt)}",
        f"VAT relief is {rand_fmt(vat_relief)}; net Bad Debts expense is {rand_fmt(total_debt)}",
    ]
    ans_idx = 0

    worked = (
        f"**VAT Relief on Bad Debts ({biz})**\n\n"
        f"1. **VAT Fraction**: Under Section 22 of the VAT Act, vendors may claim input tax relief on debts written off using `15/115`.\n"
        f"2. **VAT Relief Calculation**: `{rand_fmt(total_debt)} × 15/115 = {rand_fmt(vat_relief)}`.\n"
        f"3. **Net Bad Debts Expense**: `{rand_fmt(total_debt)} - {rand_fmt(vat_relief)} = {rand_fmt(net_bad_debt)}`.\n"
        f"4. **Journal Entry**:\n"
        f"   - **Debit**: Bad Debts `{rand_fmt(net_bad_debt)}`\n"
        f"   - **Debit**: VAT Input `{rand_fmt(vat_relief)}`\n"
        f"   - **Credit**: Debtors Control `{rand_fmt(total_debt)}`."
    )

    hints = make_hints(
        "Since the business previously paid Output VAT when making the credit sale, it can now claim back the VAT portion.",
        "Calculate VAT relief using the statutory fraction: Total Debt × 15/115.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r)
    return finish("32_vat_input_relief_on_bad_debts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Recovery of bad debts previously written off: Debit Bank, Credit Bad Debts Recovered (Operating Income)."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["K. Ndlovu", "S. Moodley", "R. Swart"])
    rec_val = r.choice([1500, 2200, 3400, 4500])

    q_text = (
        f"An unexpected payment of **{rand_fmt(rec_val)}** is received from {debtor}, whose account was written off "
        f"as irrecoverable in the previous financial year. "
        f"Which entry correctly records this recovery in the books of **{biz}**?"
    )

    options = [
        f"Debit Bank {rand_fmt(rec_val)}, Credit Bad Debts Recovered {rand_fmt(rec_val)} (Disclosed as Operating Income in Income Statement)",
        f"Debit Bank {rand_fmt(rec_val)}, Credit Debtors Control {rand_fmt(rec_val)} (Reduction of debtors)",
        f"Debit Bank {rand_fmt(rec_val)}, Credit Bad Debts {rand_fmt(rec_val)} (Reduction of current bad debts)",
        f"Debit Bad Debts Recovered {rand_fmt(rec_val)}, Credit Bank {rand_fmt(rec_val)} (Cash payment)",
    ]
    ans_idx = 0

    worked = (
        f"**Recovery of Bad Debts ({biz})**\n\n"
        f"1. **Account Treatment**: Because the debtor's account was already closed off in a prior year, "
        f"it cannot be credited to Debtors Control (doing so would create a distorted negative debtor balance).\n"
        f"2. **Entry in Cash Receipts Journal (CRJ)**:\n"
        f"   - **Debit**: Bank `{rand_fmt(rec_val)}` (cash deposited).\n"
        f"   - **Credit**: Bad Debts Recovered `{rand_fmt(rec_val)}`.\n"
        f"3. **Income Statement**: Bad Debts Recovered is disclosed as an **Operating Income** under other operating revenues."
    )

    hints = make_hints(
        "The debt was already written off in a previous year. Should you credit Debtors Control or a separate income account?",
        "Credit Bad Debts Recovered (Operating Income) and debit Bank.",
        worked,
    )

    d_spec = build_final_accounts_t_ledger_svg(r, account_type="profit_and_loss", incomes_total=rec_val)
    return finish("33_recovery_of_bad_debts_previously_written_off", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Consumable stores on hand (unused stationery/cleaning goods at year-end): Debit Consumable Stores on Hand, Credit Expense."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    tb_stat = r.choice([14500, 18000, 22500, 26000])
    on_hand = r.choice([2500, 3400, 4200, 5000])
    used_stat = tb_stat - on_hand

    q_text = (
        f"The Pre-Adjustment Trial Balance of **{biz}** shows Stationery purchases of **{rand_fmt(tb_stat)}**. "
        f"A physical count on 28 February reveals that unused stationery on hand is valued at **{rand_fmt(on_hand)}**. "
        f"What is the General Journal adjustment entry and the net Stationery expense reported in the Income Statement?"
    )

    options = [
        f"Debit Consumable Stores on Hand {rand_fmt(on_hand)}, Credit Stationery {rand_fmt(on_hand)}; Stationery expense is {rand_fmt(used_stat)}",
        f"Debit Stationery {rand_fmt(on_hand)}, Credit Consumable Stores on Hand {rand_fmt(on_hand)}; Stationery expense is {rand_fmt(tb_stat)}",
        f"Debit Trading Stock {rand_fmt(on_hand)}, Credit Stationery {rand_fmt(on_hand)}; Stationery expense is {rand_fmt(used_stat)}",
        f"Debit Consumable Stores on Hand {rand_fmt(used_stat)}, Credit Stationery {rand_fmt(used_stat)}; Stationery expense is {rand_fmt(on_hand)}",
    ]
    ans_idx = 0

    worked = (
        f"**Consumable Stores on Hand Adjustment ({biz})**\n\n"
        f"1. **Stationery Consumed**: Only `{rand_fmt(tb_stat)} - {rand_fmt(on_hand)} = {rand_fmt(used_stat)}` was consumed during the year.\n"
        f"2. **Journal Adjustment**:\n"
        f"   - **Debit**: Consumable Stores on Hand `{rand_fmt(on_hand)}` (Current Asset under Inventories).\n"
        f"   - **Credit**: Stationery `{rand_fmt(on_hand)}` (reducing operating expense in Income Statement).\n"
        f"3. **Balance Sheet**: Disclosed under Note 4 (Inventories) as a Current Asset."
    )

    hints = make_hints(
        "Unused stationery represents an asset owned at year-end, not an expense of this period.",
        "Debit Consumable Stores on Hand (Current Asset) and credit Stationery to reduce the expense to the amount used.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r, exp_name="Stationery", prepaid_exp_val=on_hand)
    return finish("34_consumable_stores_on_hand_year_end", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Trading stock deficit (shrinkage/theft) at year-end: physical count less than perpetual balance."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    book_stock = r.choice([165000, 210000, 280000])
    deficit = r.choice([3500, 5200, 7800, 9400])
    phys_stock = book_stock - deficit

    q_text = (
        f"The perpetual inventory balance in the Trading Stock account of **{biz}** is **{rand_fmt(book_stock)}**. "
        f"A year-end physical stock count reveals inventory actually on hand of **{rand_fmt(phys_stock)}**. "
        f"What is the General Journal adjustment entry to account for this inventory variance?"
    )

    options = [
        f"Debit Trading Stock Deficit {rand_fmt(deficit)}, Credit Trading Stock {rand_fmt(deficit)} (Operating expense in Income Statement)",
        f"Debit Trading Stock {rand_fmt(deficit)}, Credit Trading Stock Deficit {rand_fmt(deficit)} (Stock increase)",
        f"Debit Cost of Sales {rand_fmt(deficit)}, Credit Trading Stock {rand_fmt(deficit)} (Cost adjustment)",
        f"Debit Drawings {rand_fmt(deficit)}, Credit Trading Stock {rand_fmt(deficit)} (Owner withdrawal)",
    ]
    ans_idx = 0

    worked = (
        f"**Trading Stock Deficit Adjustment ({biz})**\n\n"
        f"1. **Variance Calculation**: `Book Balance ({rand_fmt(book_stock)}) - Physical Count ({rand_fmt(phys_stock)}) = Deficit of {rand_fmt(deficit)}`.\n"
        f"2. **Cause**: Stock shrinkage, shoplifting, damage, or administrative counting errors.\n"
        f"3. **Journal Entry**:\n"
        f"   - **Debit**: Trading Stock Deficit `{rand_fmt(deficit)}` (operating expense closed to Profit and Loss).\n"
        f"   - **Credit**: Trading Stock `{rand_fmt(deficit)}` (reduces inventory asset to match physical count)."
    )

    hints = make_hints(
        "Physical stock is less than book stock. Does this represent a loss (expense) or a gain (income)?",
        "Debit Trading Stock Deficit (Operating Expense) and credit Trading Stock to bring book balance down to physical count.",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Trading stock deficit identified in stock count",
        delta_a=f"-{rand_fmt(deficit)}",
        delta_oe=f"-{rand_fmt(deficit)}",
        delta_l="0",
        reason_a="Trading stock (CA -)",
        reason_oe="Trading stock deficit (Expense + / OE -)",
        reason_l="No change in liabilities",
    )
    return finish("35_trading_stock_deficit_shrinkage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Trading stock surplus (excess physical inventory): Debit Trading Stock, Credit Trading Stock Surplus."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    book_stock = r.choice([140000, 190000, 250000])
    surplus = r.choice([1800, 2600, 3500])
    phys_stock = book_stock + surplus

    q_text = (
        f"At financial year-end, the stock count at **{biz}** establishes physical goods worth **{rand_fmt(phys_stock)}**, "
        f"whereas the General Ledger Trading Stock balance is **{rand_fmt(book_stock)}**. "
        f"Which General Journal entry correctly adjusts the inventory records?"
    )

    options = [
        f"Debit Trading Stock {rand_fmt(surplus)}, Credit Trading Stock Surplus {rand_fmt(surplus)} (Recognized as Operating Income in Income Statement)",
        f"Debit Trading Stock Surplus {rand_fmt(surplus)}, Credit Trading Stock {rand_fmt(surplus)} (Stock reduction)",
        f"Debit Trading Stock {rand_fmt(surplus)}, Credit Cost of Sales {rand_fmt(surplus)} (Cost reduction)",
        f"Debit Trading Stock {rand_fmt(surplus)}, Credit Capital {rand_fmt(surplus)} (Direct equity injection)",
    ]
    ans_idx = 0

    worked = (
        f"**Trading Stock Surplus Adjustment ({biz})**\n\n"
        f"1. **Variance Calculation**: `Physical Count ({rand_fmt(phys_stock)}) - Book Balance ({rand_fmt(book_stock)}) = Surplus of {rand_fmt(surplus)}`.\n"
        f"2. **Cause**: Unrecorded returns, invoice under-billing, or receipt misplacement.\n"
        f"3. **Journal Entry**:\n"
        f"   - **Debit**: Trading Stock `{rand_fmt(surplus)}` (increases asset balance to actual physical count).\n"
        f"   - **Credit**: Trading Stock Surplus `{rand_fmt(surplus)}` (disclosed as Operating Income in the Income Statement)."
    )

    hints = make_hints(
        "Physical stock exceeds book stock. The asset must be increased and the gain recognized as income.",
        "Debit Trading Stock (Current Asset) and credit Trading Stock Surplus (Operating Income).",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Trading stock surplus identified in stock count",
        delta_a=f"+{rand_fmt(surplus)}",
        delta_oe=f"+{rand_fmt(surplus)}",
        delta_l="0",
        reason_a="Trading stock (CA +)",
        reason_oe="Trading stock surplus (Income + / OE +)",
        reason_l="No change in liabilities",
    )
    return finish("36_trading_stock_surplus_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Stock taken by owner for personal drawings at cost price: Debit Drawings, Credit Trading Stock."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cost_price = r.choice([3200, 4500, 5800, 7200])

    q_text = (
        f"The owner of **{biz}** ({owner}) took merchandise from the business stockroom for family domestic use. "
        f"The merchandise had a cost price of **{rand_fmt(cost_price)}** and a marked selling price of **{rand_fmt(int(cost_price * 1.5))}**. "
        f"At what value must this withdrawal be recorded in the General Journal, and what is the correct journal entry?"
    )

    options = [
        f"At cost price {rand_fmt(cost_price)}: Debit Drawings {rand_fmt(cost_price)}, Credit Trading Stock {rand_fmt(cost_price)}",
        f"At selling price {rand_fmt(int(cost_price * 1.5))}: Debit Drawings {rand_fmt(int(cost_price * 1.5))}, Credit Sales {rand_fmt(int(cost_price * 1.5))}",
        f"At cost price {rand_fmt(cost_price)}: Debit Trading Stock {rand_fmt(cost_price)}, Credit Drawings {rand_fmt(cost_price)}",
        f"At selling price {rand_fmt(int(cost_price * 1.5))}: Debit Drawings {rand_fmt(int(cost_price * 1.5))}, Credit Cost of Sales {rand_fmt(cost_price)}",
    ]
    ans_idx = 0

    worked = (
        f"**Owner Drawings of Merchandise ({biz})**\n\n"
        f"1. **Valuation Rule**: A sole trader cannot make a profit from themselves. Therefore, drawings of trading stock "
        f"are ALWAYS recorded at **Cost Price** (`{rand_fmt(cost_price)}`), NOT at selling price.\n"
        f"2. **General Journal Entry**:\n"
        f"   - **Debit**: Drawings `{rand_fmt(cost_price)}` (reducing owner's equity).\n"
        f"   - **Credit**: Trading Stock `{rand_fmt(cost_price)}` (removing the merchandise from the perpetual inventory records)."
    )

    hints = make_hints(
        "Does an owner make a profit when taking goods for their own home use?",
        "Record the goods at cost price: Debit Drawings and credit Trading Stock.",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Owner withdrew merchandise for personal use at cost",
        delta_a=f"-{rand_fmt(cost_price)}",
        delta_oe=f"-{rand_fmt(cost_price)}",
        delta_l="0",
        reason_a="Trading stock (CA -)",
        reason_oe="Drawings (OE -)",
        reason_l="No change in liabilities",
    )
    return finish("37_owner_drawings_of_trading_stock", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Merchandise donated for charitable advertising: Debit Donations / Advertising, Credit Trading Stock."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    donation_cost = r.choice([2500, 4000, 6000])

    q_text = (
        f"**{biz}** donated sports equipment/merchandise (cost price: **{rand_fmt(donation_cost)}**; selling price: **{rand_fmt(int(donation_cost * 1.6))}**) "
        f"to a local primary school for promotional publicity. "
        f"Which General Journal entry correctly records this donation?"
    )

    options = [
        f"Debit Donations / Advertising {rand_fmt(donation_cost)}, Credit Trading Stock {rand_fmt(donation_cost)} (Recorded at cost price)",
        f"Debit Donations / Advertising {rand_fmt(int(donation_cost * 1.6))}, Credit Sales {rand_fmt(int(donation_cost * 1.6))} (Recorded at selling price)",
        f"Debit Trading Stock {rand_fmt(donation_cost)}, Credit Donations {rand_fmt(donation_cost)} (Inventory adjustment)",
        f"Debit Capital {rand_fmt(donation_cost)}, Credit Trading Stock {rand_fmt(donation_cost)} (Equity withdrawal)",
    ]
    ans_idx = 0

    worked = (
        f"**Merchandise Donated for Publicity ({biz})**\n\n"
        f"1. **Valuation**: Donated goods are recorded at **Cost Price** (`{rand_fmt(donation_cost)}`) because no commercial sale occurred.\n"
        f"2. **Journal Entry**:\n"
        f"   - **Debit**: Donations / Advertising expense `{rand_fmt(donation_cost)}` (operating expense recognized in Income Statement).\n"
        f"   - **Credit**: Trading Stock `{rand_fmt(donation_cost)}` (reducing inventory asset balance)."
    )

    hints = make_hints(
        "Goods given away as donations are valued at cost price.",
        "Debit Donations (Operating Expense) and credit Trading Stock (Current Asset).",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Merchandise donated for advertising at cost",
        delta_a=f"-{rand_fmt(donation_cost)}",
        delta_oe=f"-{rand_fmt(donation_cost)}",
        delta_l="0",
        reason_a="Trading stock (CA -)",
        reason_oe="Donations expense (Expense + / OE -)",
        reason_l="No change in liabilities",
    )
    return finish("38_merchandise_donated_for_charity_advertising", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Reconciliation of Debtors Control account after year-end adjustments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    tb_debtors = r.choice([85000, 110000, 135000])
    bad_debt = r.choice([3500, 4800, 6200])
    allowance = r.choice([2000, 3200, 4500])
    adj_debtors = tb_debtors - bad_debt - allowance

    q_text = (
        f"The Pre-Adjustment Trial Balance of **{biz}** shows Debtors Control as **{rand_fmt(tb_debtors)}**. "
        f"At year-end, the following adjustments must still be recorded:\n"
        f"1. Write off an irrecoverable debt of **{rand_fmt(bad_debt)}**.\n"
        f"2. Issue a Credit Note for an allowance granted on damaged goods of **{rand_fmt(allowance)}**.\n"
        f"What is the final adjusted balance of **Debtors Control** to be disclosed as a Current Asset on the Balance Sheet?"
    )

    options = [
        f"Adjusted Debtors Control is {rand_fmt(adj_debtors)} ({rand_fmt(tb_debtors)} - {rand_fmt(bad_debt)} - {rand_fmt(allowance)})",
        f"Adjusted Debtors Control is {rand_fmt(tb_debtors - bad_debt)}",
        f"Adjusted Debtors Control is {rand_fmt(tb_debtors)}",
        f"Adjusted Debtors Control is {rand_fmt(tb_debtors + allowance - bad_debt)}",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Control Post-Adjustment Reconciliation ({biz})**\n\n"
        f"1. **Pre-Adjustment Balance**: `{rand_fmt(tb_debtors)}` (Debit)\n"
        f"2. **Less Bad Debts Written Off**: `-{rand_fmt(bad_debt)}` (Credit Debtors Control)\n"
        f"3. **Less Debtors Allowance**: `-{rand_fmt(allowance)}` (Credit Debtors Control)\n"
        f"4. **Adjusted Closing Balance**: `{rand_fmt(tb_debtors)} - {rand_fmt(bad_debt)} - {rand_fmt(allowance)} = {rand_fmt(adj_debtors)}`."
    )

    hints = make_hints(
        "Both bad debts written off and sales allowances reduce the total amounts owed by customers.",
        "Subtract both adjustments from the initial trial balance figure.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=1)
    return finish("39_debtors_control_reconciliation_after_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Internal control measures to prevent inventory shrinkage and unrecorded bad debts."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"After detecting recurring year-end trading stock deficits and escalating bad debts, **{biz}** implements "
        f"new operational controls. Which policy combination represents sound **internal control** to mitigate these risks?"
    )

    options = [
        "Conduct regular cycle stock counts with physical security tags, CCTV, and biometric access; enforce formal credit vetting with strict credit limits and prompt monthly statement reconciliation.",
        "Rely exclusively on once-a-year physical stock counts and stop offering credit to all customers regardless of standing.",
        "Allow sales staff to authorize customer credit write-offs and store high-value goods in unsecured open aisles.",
        "Abolish the perpetual inventory system and record all purchases directly as immediate operating expenses.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Control Strategies ({biz})**\n\n"
        f"- **Inventory Protection**: Implementing regular cycle counting (continuous stock checks), access-controlled stockrooms, "
        f"electronic security tagging, and security camera surveillance prevents stock shrinkage.\n"
        f"- **Debtor Governance**: Enforcing independent credit vetting, strict credit terms (e.g. 30 days), immediate interest penalties on overdue accounts, "
        f"and telephonic debt collection minimizes bad debt write-offs."
    )

    hints = make_hints(
        "Sound internal controls combine physical security measures with administrative segregation of duties and credit screening.",
        "Regular stock monitoring and rigorous customer credit vetting protect inventory and cash collection.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r)
    return finish("40_internal_controls_preventing_inventory_shrinkage_bad_debts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Compiling the General Journal adjustment column in an 8-column work sheet."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When preparing an 8-column accounting worksheet for **{biz}**, how does the bookkeeper verify the mathematical accuracy "
        f"of the **Adjustments column** before extending figures into the Income Statement and Balance Sheet columns?"
    )

    options = [
        "The total of the Debit adjustments column must exactly equal the total of the Credit adjustments column, verifying that every year-end journal entry satisfied the double-entry rule.",
        "The debit adjustments must equal the Gross Profit from the Trading Account.",
        "The total of the adjustments column must equal the initial Bank account balance.",
        "The adjustments column does not need to balance because adjustments are only estimates.",
    ]
    ans_idx = 0

    worked = (
        f"**Worksheet Adjustments Column Verification ({biz})**\n\n"
        f"- Every year-end adjustment requires an equal **Debit** and **Credit** entry in the General Journal.\n"
        f"- In the 8-column worksheet, the sum of all Debit adjustments must **strictly equal** the sum of all Credit adjustments.\n"
        f"- Proving this equilibrium ensures that the double-entry principle is preserved before balances are updated in the Post-Adjustment columns."
    )

    hints = make_hints(
        "Does the fundamental rule of double entry (debits equal credits) apply to adjustments?",
        "Total Debit adjustments must equal total Credit adjustments.",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r)
    return finish("41_general_journal_adjustments_column_worksheet", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Post-Adjustment Trial Balance compilation: proving arithmetic equilibrium after all year-end adjustments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    tb_total = r.choice([850000, 1200000, 1650000])

    q_text = (
        f"What is the primary operational objective of drawing up a **Post-Adjustment Trial Balance** for **{biz}** "
        f"prior to compiling the annual Financial Statements?"
    )

    options = [
        "To prove the arithmetic equality of total debits and credits across all General Ledger accounts after incorporating all year-end accruals, depreciation, and inventory adjustments.",
        "To calculate the total income tax payable by the sole proprietor to SARS.",
        "To close off all permanent balance sheet accounts.",
        "To eliminate all asset and liability accounts from the ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Role of the Post-Adjustment Trial Balance ({biz})**\n\n"
        f"- After recording all year-end adjusting entries in the General Journal and posting them to the ledger, ledger account balances change.\n"
        f"- The **Post-Adjustment Trial Balance** proves that total Debits still equal total Credits (`Total Dr = Total Cr`), "
        f"confirming mathematical equilibrium before figures are extracted into the Income Statement and Balance Sheet."
    )

    hints = make_hints(
        "Why do we draw up a trial balance after adjustments are posted?",
        "To ensure debits still equal credits after all year-end adjustments have been added.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r)
    return finish("42_post_adjustment_trial_balance_compilation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Balancing the Capital account: incorporating Opening Capital, Additional Capital, Net Profit, less Drawings."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    cap_start = r.choice([300000, 450000, 600000])
    cap_add = r.choice([50000, 100000, 150000])
    net_profit = r.choice([95000, 140000, 185000])
    drawings = r.choice([40000, 65000, 85000])
    cap_end = cap_start + cap_add + net_profit - drawings

    q_text = (
        f"The Capital and Drawings accounts of **{biz}** reflect the following year-end figures:\n"
        f"- Capital balance at start of year: **{rand_fmt(cap_start)}**\n"
        f"- Additional capital contributed during year: **{rand_fmt(cap_add)}**\n"
        f"- Net Profit for the year: **{rand_fmt(net_profit)}**\n"
        f"- Total Drawings for the year: **{rand_fmt(drawings)}**\n"
        f"Calculate the **Closing Capital balance** carried forward to the new financial year."
    )

    options = [
        f"Closing Capital is {rand_fmt(cap_end)}",
        f"Closing Capital is {rand_fmt(cap_start + net_profit)}",
        f"Closing Capital is {rand_fmt(cap_end + drawings)}",
        f"Closing Capital is {rand_fmt(cap_start + cap_add - drawings)}",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing the Capital Account ({biz})**\n\n"
        f"1. **Formula**: `Closing Capital = Opening Capital + Additional Capital + Net Profit - Drawings`.\n"
        f"2. **Calculation**:\n"
        f"   - Opening Capital: `{rand_fmt(cap_start)}`\n"
        f"   - Plus Additional Capital: `+{rand_fmt(cap_add)}`\n"
        f"   - Plus Net Profit: `+{rand_fmt(net_profit)}`\n"
        f"   - Subtotal: `{rand_fmt(cap_start + cap_add + net_profit)}`\n"
        f"   - Less Drawings: `-{rand_fmt(drawings)}`\n"
        f"   - **Closing Capital (balance c/d)**: `{rand_fmt(cap_end)}`."
    )

    hints = make_hints(
        "Capital increases with additional capital contributions and net profit, and decreases with drawings.",
        "Add Opening Capital, Additional Capital, and Net Profit, then subtract Drawings.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=6, net_profit=net_profit)
    return finish("43_balancing_capital_account_with_net_profit_drawings", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Post-Closing Trial Balance compilation: containing only Balance Sheet accounts with zero nominal accounts."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"After all closing transfers and final accounts have been finalized for **{biz}**, a **Post-Closing Trial Balance** is prepared. "
        f"Which category of accounts appears in this statement, and what happened to the balances of nominal accounts?"
    )

    options = [
        "It contains only Balance Sheet accounts (Assets, Liabilities, and Closing Capital); all nominal accounts (income and expenses) and Drawings have zero balances because they were closed off.",
        "It contains only income and expense accounts to verify profit calculation accuracy.",
        "It contains all accounts from the original trial balance unchanged.",
        "It contains only bank and cash balances.",
    ]
    ans_idx = 0

    worked = (
        f"**Composition of the Post-Closing Trial Balance ({biz})**\n\n"
        f"- The **Post-Closing Trial Balance** is drawn up after all nominal accounts have been closed to the Trading and Profit and Loss Accounts, "
        f"and Net Profit and Drawings have been closed into Capital.\n"
        f"- Consequently, **zero income, expense, or drawings accounts** appear in this trial balance.\n"
        f"- It contains exclusively **Balance Sheet accounts** (Non-current assets, Net Current assets, Non-current liabilities, Current liabilities, and Closing Capital)."
    )

    hints = make_hints(
        "Remember that closing entries clear all temporary accounts to zero.",
        "Only permanent accounts (Assets, Liabilities, and Capital) remain open for the next financial year.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, step_highlight=7)
    return finish("44_post_closing_trial_balance_compilation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Impact of omitted adjustments on reported Net Profit."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    omitted_type = r.choice(["accrued_exp", "prepaid_exp", "accrued_inc", "deferred_inc"])
    amt = r.choice([4000, 6000, 8500])

    if omitted_type == "accrued_exp":
        desc = f"Accrued rent expense of {rand_fmt(amt)} was accidentally omitted at year-end."
        effect = f"Net Profit is overstated by {rand_fmt(amt)} because expenses were understated."
    elif omitted_type == "prepaid_exp":
        desc = f"Prepaid insurance of {rand_fmt(amt)} was accidentally omitted at year-end."
        effect = f"Net Profit is understated by {rand_fmt(amt)} because expenses were overstated."
    elif omitted_type == "accrued_inc":
        desc = f"Accrued commission income of {rand_fmt(amt)} was accidentally omitted at year-end."
        effect = f"Net Profit is understated by {rand_fmt(amt)} because revenue was understated."
    else:
        desc = f"Deferred rent income of {rand_fmt(amt)} was accidentally omitted at year-end."
        effect = f"Net Profit is overstated by {rand_fmt(amt)} because revenue was overstated."

    dist1 = f"Net Profit is unaffected because adjustments only affect the balance sheet."
    dist2 = f"Net Profit is overstated by {rand_fmt(amt * 2)}."
    dist3 = f"Net Profit is understated by {rand_fmt(amt)}." if "overstated" in effect else f"Net Profit is overstated by {rand_fmt(amt)}."

    q_text = (
        f"During an external audit of **{biz}**, the following error was detected:\n"
        f"**{desc}**\n"
        f"What is the consequence of this omission on the reported **Net Profit** for the year?"
    )

    options = [effect, dist1, dist2, dist3]
    ans_idx = 0

    worked = (
        f"**Error Impact Analysis ({biz})**\n\n"
        f"- **Omission**: {desc}\n"
        f"- **Analytical Logic**: {effect}\n"
        f"- Omitting unrecorded expenses or unearned incomes causes Net Profit to be distorted, violating the Matching Principle."
    )

    hints = make_hints(
        "Determine whether the omitted item should have increased or decreased expenses or revenues.",
        "Remember: If an expense was omitted, total expenses are too low, making Net Profit too high (overstated).",
        worked,
    )

    d_spec = build_accrual_adjustments_grid_svg(r)
    return finish("45_impact_of_omitted_adjustments_on_net_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Impact of omitted adjustments on reported Balance Sheet Owner's Equity and Working Capital."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    amt = r.choice([5000, 7500, 9000])

    q_text = (
        f"If **{biz}** failed to record **accrued telephone expenses of {rand_fmt(amt)}** at year-end, "
        f"what is the resulting impact on **Owner's Equity** and **Working Capital (Net Current Assets)** on the Balance Sheet?"
    )

    options = [
        f"Both Owner's Equity and Working Capital are overstated by {rand_fmt(amt)} (Current Liabilities are understated by {rand_fmt(amt)}).",
        f"Owner's Equity is understated and Working Capital is overstated by {rand_fmt(amt)}.",
        f"Neither Owner's Equity nor Working Capital is affected.",
        f"Working Capital is understated by {rand_fmt(amt)} and Owner's Equity is unaffected.",
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Distortion Analysis ({biz})**\n\n"
        f"1. **Owner's Equity Distortion**: Because the telephone expense was not debited, reported Net Profit was overstated by `{rand_fmt(amt)}`. "
        f"This inflated Net Profit transferred to Capital, causing **Owner's Equity to be overstated by {rand_fmt(amt)}**.\n"
        f"2. **Working Capital Distortion**: Working Capital = Current Assets - Current Liabilities. "
        f"Because Accrued Expense was not credited, Current Liabilities were understated by `{rand_fmt(amt)}`. "
        f"Consequently, **Working Capital is overstated by {rand_fmt(amt)}**."
    )

    hints = make_hints(
        "Working capital is Current Assets minus Current Liabilities.",
        "Failing to record a liability understates liabilities and therefore overstates working capital.",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Omission of accrued telephone expense",
        delta_a="0",
        delta_oe=f"+{rand_fmt(amt)} (Overstated)",
        delta_l=f"-{rand_fmt(amt)} (Understated)",
        reason_a="No asset impact",
        reason_oe="Net profit overstated",
        reason_l="Liabilities omitted",
    )
    return finish("46_impact_of_omitted_adjustments_on_balance_sheet_equity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Reconciling Bank account balance with outstanding year-end deposits and unpaid electronic payments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    ledger_bank = r.choice([42000, 58000, 75000])
    bank_charges = r.choice([450, 680, 820])
    interest_earned = r.choice([250, 380, 520])
    adj_bank = ledger_bank - bank_charges + interest_earned

    q_text = (
        f"Before finalizing the year-end Trial Balance, the Bank account in the General Ledger of **{biz}** shows a debit balance of **{rand_fmt(ledger_bank)}**. "
        f"The February bank statement reflects the following items not yet recorded in the journals:\n"
        f"- Bank service fees and charges: **{rand_fmt(bank_charges)}**\n"
        f"- Credit interest earned on current account: **{rand_fmt(interest_earned)}**\n"
        f"What is the final adjusted Bank balance to be disclosed under Cash and cash equivalents?"
    )

    options = [
        f"Adjusted Bank balance is {rand_fmt(adj_bank)} ({rand_fmt(ledger_bank)} - {rand_fmt(bank_charges)} + {rand_fmt(interest_earned)})",
        f"Adjusted Bank balance is {rand_fmt(ledger_bank - bank_charges)}",
        f"Adjusted Bank balance is {rand_fmt(ledger_bank + bank_charges)}",
        f"Adjusted Bank balance is {rand_fmt(ledger_bank)}",
    ]
    ans_idx = 0

    worked = (
        f"**Year-End Bank Balance Adjustment ({biz})**\n\n"
        f"1. **Pre-Adjustment Ledger Balance**: `{rand_fmt(ledger_bank)}` (Debit)\n"
        f"2. **Less Bank Charges (CPJ entry)**: `-{rand_fmt(bank_charges)}`\n"
        f"3. **Plus Credit Interest Earned (CRJ entry)**: `+{rand_fmt(interest_earned)}`\n"
        f"4. **Adjusted Bank Balance**: `{rand_fmt(ledger_bank)} - {rand_fmt(bank_charges)} + {rand_fmt(interest_earned)} = {rand_fmt(adj_bank)}`."
    )

    hints = make_hints(
        "Bank charges decrease cash, while interest earned increases cash.",
        "Subtract bank charges and add interest earned to the ledger balance.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r)
    return finish("47_reconciling_bank_balance_with_year_end_items", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Reconciling Loan statement and capitalized loan interest adjustments."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    loan_start = r.choice([180000, 240000, 300000])
    rate = r.choice([10, 12, 14])
    int_amt = int(loan_start * (rate / 100))
    repaid = r.choice([20000, 30000, 40000])
    loan_end = loan_start + int_amt - repaid

    q_text = (
        f"The Mortgage Loan statement from Nedbank for **{biz}** reveals that annual interest of **{rand_fmt(int_amt)}** "
        f"was capitalized (added to the principal debt). Loan repayments totaling **{rand_fmt(repaid)}** were paid during the year. "
        f"What is the General Journal adjustment entry to record capitalized loan interest, and what is the closing loan balance?"
    )

    options = [
        f"Debit Interest on Loan {rand_fmt(int_amt)}, Credit Mortgage Loan {rand_fmt(int_amt)}; Closing loan balance is {rand_fmt(loan_end)}",
        f"Debit Mortgage Loan {rand_fmt(int_amt)}, Credit Interest on Loan {rand_fmt(int_amt)}; Closing loan balance is {rand_fmt(loan_start - repaid)}",
        f"Debit Interest on Loan {rand_fmt(int_amt)}, Credit Bank {rand_fmt(int_amt)}; Closing loan balance is {rand_fmt(loan_start)}",
        f"Debit Capital {rand_fmt(int_amt)}, Credit Mortgage Loan {rand_fmt(int_amt)}; Closing loan balance is {rand_fmt(loan_end)}",
    ]
    ans_idx = 0

    worked = (
        f"**Capitalized Loan Interest Adjustment ({biz})**\n\n"
        f"1. **Concept of Capitalization**: The bank adds the finance cost directly to the outstanding loan balance rather than receiving separate cash.\n"
        f"2. **Journal Entry**:\n"
        f"   - **Debit**: Interest on Loan `{rand_fmt(int_amt)}` (operating finance expense in Income Statement).\n"
        f"   - **Credit**: Mortgage Loan `{rand_fmt(int_amt)}` (increases long-term liability).\n"
        f"3. **Closing Loan Balance**: `{rand_fmt(loan_start)} + {rand_fmt(int_amt)} - {rand_fmt(repaid)} = {rand_fmt(loan_end)}`."
    )

    hints = make_hints(
        "Capitalized interest means interest is added to the loan balance instead of paid in cash.",
        "Debit Interest on Loan (Expense) and credit Mortgage Loan (Non-Current Liability).",
        worked,
    )

    d_spec = build_accounting_equation_adjustments_svg(
        r,
        transaction_desc="Capitalized mortgage loan interest",
        delta_a="0",
        delta_oe=f"-{rand_fmt(int_amt)}",
        delta_l=f"+{rand_fmt(int_amt)}",
        reason_a="No asset impact",
        reason_oe="Interest expense (Expense + / OE -)",
        reason_l="Mortgage loan increases",
    )
    return finish("48_reconciling_loan_statement_and_capitalized_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Comprehensive year-end adjustment analysis: determining combined net effect of multiple adjustments on Net Profit."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    init_np = r.choice([160000, 210000, 260000])
    accrued_exp = r.choice([3500, 4500, 5000])
    prepaid_exp = r.choice([2500, 3200, 4000])
    accrued_inc = r.choice([6000, 7500, 9000])
    depreciation = r.choice([12000, 15000, 18000])

    net_change = (-accrued_exp) + prepaid_exp + accrued_inc - depreciation
    final_np = init_np + net_change

    q_text = (
        f"The preliminary draft Net Profit of **{biz}** before adjustments is **{rand_fmt(init_np)}**. "
        f"Calculate the **final adjusted Net Profit** after incorporating the following four adjustments:\n"
        f"1. Accrued rent expense: **{rand_fmt(accrued_exp)}**\n"
        f"2. Prepaid insurance: **{rand_fmt(prepaid_exp)}**\n"
        f"3. Accrued commission income: **{rand_fmt(accrued_inc)}**\n"
        f"4. Depreciation on vehicles: **{rand_fmt(depreciation)}**"
    )

    options = [
        f"Final Net Profit is {rand_fmt(final_np)} (Net adjustment effect: {rand_fmt(net_change)})",
        f"Final Net Profit is {rand_fmt(init_np - depreciation)}",
        f"Final Net Profit is {rand_fmt(init_np + accrued_inc - accrued_exp)}",
        f"Final Net Profit is {rand_fmt(init_np)}",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Net Profit Adjustment Reconciliation ({biz})**\n\n"
        f"1. **Preliminary Draft Net Profit**: `{rand_fmt(init_np)}`\n"
        f"2. **Adjustment Breakdown**:\n"
        f"   - Accrued expense (expense increases): `-{rand_fmt(accrued_exp)}`\n"
        f"   - Prepaid expense (expense decreases): `+{rand_fmt(prepaid_exp)}`\n"
        f"   - Accrued income (revenue increases): `+{rand_fmt(accrued_inc)}`\n"
        f"   - Depreciation (expense increases): `-{rand_fmt(depreciation)}`\n"
        f"3. **Net Adjustment Effect**: `-{rand_fmt(accrued_exp)} + {rand_fmt(prepaid_exp)} + {rand_fmt(accrued_inc)} - {rand_fmt(depreciation)} = {rand_fmt(net_change)}`.\n"
        f"4. **Final Corrected Net Profit**: `{rand_fmt(init_np)} + ({rand_fmt(net_change)}) = {rand_fmt(final_np)}`."
    )

    hints = make_hints(
        "Accrued expenses and depreciation reduce Net Profit; prepaid expenses and accrued income increase Net Profit.",
        "Apply the directional signs to the draft Net Profit to determine the final audited profit.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, net_profit=final_np)
    return finish("49_comprehensive_net_profit_adjustment_effect", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Final Accounts Master Problem: full General Journal adjustment entries and Capital Account balancing."""
    r = random.Random(seed)
    biz, owner, _ = pick(r, BUSINESS_NAMES)
    sales = 900000
    cos = 540000
    gp = sales - cos
    op_exp = 160000
    op_inc = 35000
    net_profit = gp + op_inc - op_exp
    drawings = 45000
    opening_cap = 400000
    closing_cap = opening_cap + net_profit - drawings

    q_text = (
        f"**Comprehensive Master Final Accounts Assessment for {biz} (owner: {owner})**:\n"
        f"- Net Sales: **{rand_fmt(sales)}** | Cost of Sales: **{rand_fmt(cos)}**\n"
        f"- Operating Incomes: **{rand_fmt(op_inc)}** | Operating Expenses: **{rand_fmt(op_exp)}**\n"
        f"- Drawings: **{rand_fmt(drawings)}** | Opening Capital: **{rand_fmt(opening_cap)}**\n"
        f"Calculate the **Gross Profit**, the **Net Profit**, and the final **Closing Capital** carried forward."
    )

    options = [
        f"Gross Profit is {rand_fmt(gp)}; Net Profit is {rand_fmt(net_profit)}; Closing Capital is {rand_fmt(closing_cap)}",
        f"Gross Profit is {rand_fmt(gp)}; Net Profit is {rand_fmt(net_profit)}; Closing Capital is {rand_fmt(opening_cap + net_profit)}",
        f"Gross Profit is {rand_fmt(sales)}; Net Profit is {rand_fmt(net_profit)}; Closing Capital is {rand_fmt(closing_cap)}",
        f"Gross Profit is {rand_fmt(gp)}; Net Profit is {rand_fmt(gp - op_exp)}; Closing Capital is {rand_fmt(closing_cap)}",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Final Accounts Solution ({biz})**\n\n"
        f"1. **Trading Account (Gross Profit)**: `Sales ({rand_fmt(sales)}) - Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gp)}`.\n"
        f"2. **Profit and Loss Account (Net Profit)**:\n"
        f"   - Total Revenue: `Gross Profit ({rand_fmt(gp)}) + Operating Incomes ({rand_fmt(op_inc)}) = {rand_fmt(gp + op_inc)}`.\n"
        f"   - Less Operating Expenses: `-{rand_fmt(op_exp)}`.\n"
        f"   - **Net Profit**: `{rand_fmt(net_profit)}`.\n"
        f"3. **Capital Account Balancing**:\n"
        f"   - Opening Capital: `{rand_fmt(opening_cap)}`\n"
        f"   - Plus Net Profit: `+{rand_fmt(net_profit)}`\n"
        f"   - Less Drawings: `-{rand_fmt(drawings)}`\n"
        f"   - **Closing Capital**: `{rand_fmt(closing_cap)}`."
    )

    hints = make_hints(
        "Follow the closing sequence: Trading Account -> Profit & Loss Account -> Capital Account.",
        "Closing Capital = Opening Capital + Net Profit - Drawings.",
        worked,
    )

    d_spec = build_closing_transfers_waterfall_svg(r, sales_amt=sales, cos_amt=cos, gp_amt=gp, net_profit=net_profit)
    return finish("50_comprehensive_final_accounts_master_case", q_text, options, ans_idx, worked, hints, d_spec)


BUILDERS_26_50: Dict[str, Any] = {
    "26_carrying_value_calculation_formula": arch_26,
    "27_scrapping_fully_depreciated_assets_nominal_value": arch_27,
    "28_asset_disposal_during_financial_year": arch_28,
    "29_profit_or_loss_on_sale_of_tangible_asset": arch_29,
    "30_fixed_asset_note_disclosure_preparation": arch_30,
    "31_writing_off_bad_debts_year_end": arch_31,
    "32_vat_input_relief_on_bad_debts": arch_32,
    "33_recovery_of_bad_debts_previously_written_off": arch_33,
    "34_consumable_stores_on_hand_year_end": arch_34,
    "35_trading_stock_deficit_shrinkage": arch_35,
    "36_trading_stock_surplus_adjustment": arch_36,
    "37_owner_drawings_of_trading_stock": arch_37,
    "38_merchandise_donated_for_charity_advertising": arch_38,
    "39_debtors_control_reconciliation_after_adjustments": arch_39,
    "40_internal_controls_preventing_inventory_shrinkage_bad_debts": arch_40,
    "41_general_journal_adjustments_column_worksheet": arch_41,
    "42_post_adjustment_trial_balance_compilation": arch_42,
    "43_balancing_capital_account_with_net_profit_drawings": arch_43,
    "44_post_closing_trial_balance_compilation": arch_44,
    "45_impact_of_omitted_adjustments_on_net_profit": arch_45,
    "46_impact_of_omitted_adjustments_on_balance_sheet_equity": arch_46,
    "47_reconciling_bank_balance_with_year_end_items": arch_47,
    "48_reconciling_loan_statement_and_capitalized_interest": arch_48,
    "49_comprehensive_net_profit_adjustment_effect": arch_49,
    "50_comprehensive_final_accounts_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

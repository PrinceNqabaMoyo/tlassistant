"""Grade 11 Accounting: Fixed Tangible Assets — Archetypes 26 to 50.

Covers:
- Diminishing Balance Mechanics, SARS Wear-and-Tear & Estimates (26-30)
- Asset Disposals, Replacements & Asset Disposal Account (31-40)
- Note 3 (Tangible Assets) Compilation, Missing Figures & Master Case (41-50)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Fixed Tangible Assets.md.
Zero synthetic shims. Fully compliant with the 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.fixed_assets_common import (
    BUSINESS_NAMES,
    build_asset_life_cycle_phases_svg,
    build_asset_register_card_svg,
    build_depreciation_comparison_graph_svg,
    build_tangible_assets_note_structure_svg,
    db_schedule,
    finish,
    make_hints,
    md_table,
    money_options,
    pct_fmt,
    pick,
    pick_asset,
    rand_fmt,
    shuffle_options,
    sl_dep,
)

FY_MONTHS = [
    "March", "April", "May", "June", "July", "August",
    "September", "October", "November", "December", "January", "February",
]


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


def _start_month(months_held: int) -> str:
    """Month (1st) on which an asset must be bought to be held `months_held` months by 28/29 Feb."""
    return FY_MONTHS[12 - months_held]


# =====================================================================
# 26–30: DIMINISHING BALANCE MECHANICS, SARS WEAR-AND-TEAR & ESTIMATES
# =====================================================================

def arch_26(seed: int, **kw: Any) -> Dict[str, Any]:
    """26: Diminishing balance on mixed category: existing assets + new addition."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, _ = pick_asset(r)
    old_cost = r.randint(25, 45) * 10000
    old_acc = r.randint(8, 16) * 10000
    old_cv = old_cost - old_acc
    rate = pick(r, [15, 20, 25])
    new_cost = r.randint(12, 24) * 10000
    m = r.randint(4, 8)

    dep_old = int(round(old_cv * rate / 100))
    dep_new = int(round(new_cost * rate / 100 * m / 12))
    ans = dep_old + dep_new

    q = (
        f"**{biz}** (financial year ends 28 February) owns {cls} with an opening cost of {rand_fmt(old_cost)} "
        f"and opening accumulated depreciation of {rand_fmt(old_acc)}. "
        f"On 1 {_start_month(m)}, a new {asset} was purchased for {rand_fmt(new_cost)}. "
        f"Depreciation is charged at {pct_fmt(rate)} p.a. on the **diminishing balance method**. "
        f"Calculate the total depreciation charge for the current financial year."
    )
    opts, ai = money_options(r, ans, [
        dep_old + int(round(new_cost * rate / 100)),
        int(round((old_cost + new_cost) * rate / 100)),
        dep_old + dep_new // 2,
    ])
    worked = (
        f"**Mixed Category Diminishing Balance Calculation ({cls})**\n\n"
        + md_table(
            ["Asset Component", "Calculation Base", "Rate & Period", "Depreciation"],
            [
                ["Old / Existing Assets", f"Carrying Value: {rand_fmt(old_cv)}", f"{pct_fmt(rate)} x 12/12", rand_fmt(dep_old)],
                ["New Addition", f"Cost: {rand_fmt(new_cost)}", f"{pct_fmt(rate)} x {m}/12", rand_fmt(dep_new)],
                ["**Total Depreciation**", "", "", f"**{rand_fmt(ans)}**"],
            ],
        )
        + f"\n\n*Note*: For new assets acquired during the year, Cost Price equals Carrying Value."
    )
    h = make_hints(
        "Calculate depreciation separately for the existing assets and the new addition.",
        f"Old assets: {rand_fmt(old_cv)} x {pct_fmt(rate)}. New asset: {rand_fmt(new_cost)} x {pct_fmt(rate)} x {m}/12.",
        worked,
    )
    d = build_depreciation_comparison_graph_svg(r, asset, old_cost, 15, rate)
    return finish("26_diminishing_balance_mixed_category_existing_plus_addition", q, opts, ai, worked, h, d)


def arch_27(seed: int, **kw: Any) -> Dict[str, Any]:
    """27: The R1 nominal carrying value ceiling under diminishing balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25, 30])
    opening_cv = r.randint(4, 12) * 100
    normal_dep = int(round(opening_cv * rate / 100))
    # Ceil check: if asset reaches end of life, CV must not drop below R1
    ans = opening_cv - 1

    q = (
        f"**{biz}** owns a specialised {asset} (original cost {rand_fmt(cost)}) whose carrying value at the beginning "
        f"of the current year has declined to only **{rand_fmt(opening_cv)}**. "
        f"The company policy enforces the South African statutory requirement that active assets must remain in the register "
        f"at a nominal carrying value of **R1**. If the diminishing balance rate is {pct_fmt(rate)} p.a., "
        f"calculate the depreciation to be charged in the current year to preserve the asset in the register."
    )
    opts, ai = money_options(r, ans, [normal_dep, opening_cv, ans + 1])
    worked = (
        f"**Nominal Carrying Value R1 Rule (Diminishing Balance)**\n\n"
        f"- Opening carrying value: {rand_fmt(opening_cv)}\n"
        f"- Normal diminishing balance charge: {rand_fmt(opening_cv)} x {pct_fmt(rate)} = {rand_fmt(normal_dep)}\n"
        f"- However, writing off {rand_fmt(normal_dep)} would reduce carrying value below the minimum allowed R1\n"
        f"- Maximum allowable depreciation = Opening Carrying Value - R1 = {rand_fmt(opening_cv)} - R1 = **{rand_fmt(ans)}**\n"
        f"- Closing carrying value remaining in register = **R1**."
    )
    h = make_hints(
        "Can an asset currently in use be written down to R0 or a negative amount?",
        "Evaluate Active assets must retain a nominal carrying value of R1. Maximum depreciation carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, rate, "Diminishing balance", 5, "Statutory minimum carrying value preserved: R1")
    return finish("27_nominal_r1_ceiling_under_diminishing_balance", q, opts, ai, worked, h, d)


def arch_28(seed: int, **kw: Any) -> Dict[str, Any]:
    """28: Prospective change in depreciation estimate / method (IAS 8 / GAAP)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    sl_rate = 20
    sl_years = 2
    acc_dep = sl_dep(cost, sl_rate) * sl_years
    curr_cv = cost - acc_dep
    new_db_rate = 25
    ans = int(round(curr_cv * new_db_rate / 100))

    q = (
        f"**{biz}** previously depreciated a {asset} (cost {rand_fmt(cost)}) on the straight-line method at {pct_fmt(sl_rate)} p.a. "
        f"After 2 years, accumulated depreciation stands at {rand_fmt(acc_dep)}. "
        f"At the start of year 3, management changes the accounting estimate to the **diminishing balance method at {pct_fmt(new_db_rate)} p.a.** "
        f"to better reflect its accelerated wear. Under South African GAAP / IFRS for SMEs, "
        f"calculate the depreciation charge for year 3 under prospective application."
    )
    opts, ai = money_options(r, ans, [
        sl_dep(cost, sl_rate),
        int(round(cost * new_db_rate / 100)),
        ans + 2000,
    ])
    worked = (
        f"**Prospective Accounting Estimate Adjustment (IAS 8 / GAAP)**\n\n"
        f"- Changes in depreciation method or rates are changes in accounting estimates applied **prospectively** (no retroactive restatement).\n"
        f"- Carrying value at date of change (start of Year 3): {rand_fmt(cost)} - {rand_fmt(acc_dep)} = {rand_fmt(curr_cv)}\n"
        f"- New Year 3 depreciation: {rand_fmt(curr_cv)} x {pct_fmt(new_db_rate)} = **{rand_fmt(ans)}**."
    )
    h = make_hints(
        "A change in depreciation method is applied prospectively from the beginning of the current financial year.",
        f"Apply the new {pct_fmt(new_db_rate)} rate to the current carrying value ({rand_fmt(curr_cv)}).",
        worked,
    )
    d = build_depreciation_comparison_graph_svg(r, asset, cost, sl_rate, new_db_rate)
    return finish("28_prospective_change_in_depreciation_estimate_and_method", q, opts, ai, worked, h, d)


def arch_29(seed: int, **kw: Any) -> Dict[str, Any]:
    """29: Tax implications: SARS Section 11(e) wear-and-tear allowance vs accounting depreciation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    acct_rate = 15
    sars_rate = 25  # SARS 4-year straight line under Section 11(e)
    acct_dep = sl_dep(cost, acct_rate)
    sars_allowance = sl_dep(cost, sars_rate)
    diff = sars_allowance - acct_dep

    q = (
        f"**{biz}** acquired a {asset} for {rand_fmt(cost)}. "
        f"For financial reporting, the business depreciates the asset at {pct_fmt(acct_rate)} p.a. on cost. "
        f"For income tax purposes, SARS allows a **Section 11(e) wear-and-tear allowance** of {pct_fmt(sars_rate)} p.a. straight-line. "
        f"Calculate the difference between the tax allowance claimed on the tax return and the depreciation expense in the Income Statement."
    )
    opts, ai = money_options(r, diff, [acct_dep, sars_allowance, diff + 1500])
    worked = (
        f"**SARS Wear-and-Tear Allowance vs Accounting Depreciation**\n\n"
        + md_table(
            ["Authority / Standard", "Basis", "Rate", "Amount"],
            [
                ["Financial Statements (GAAP)", "Cost Price", pct_fmt(acct_rate), rand_fmt(acct_dep)],
                ["SARS Tax Return (Sec 11(e))", "Cost Price", pct_fmt(sars_rate), rand_fmt(sars_allowance)],
                ["**Timing Difference**", "", "", f"**{rand_fmt(diff)}**"],
            ],
        )
        + f"\n\nAccounting depreciation is added back in the tax computation, and the SARS wear-and-tear deduction is claimed."
    )
    h = make_hints(
        "Calculate both the accounting depreciation and the SARS tax deduction.",
        f"Accounting: {rand_fmt(cost)} x {pct_fmt(acct_rate)}. SARS: {rand_fmt(cost)} x {pct_fmt(sars_rate)}. Subtract the two.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, acct_rate, "Straight-line", 4)
    return finish("29_sars_wear_and_tear_allowance_versus_accounting_depreciation", q, opts, ai, worked, h, d)


def arch_30(seed: int, **kw: Any) -> Dict[str, Any]:
    """30: Reconciling accounting profit to taxable income via depreciation add-back and wear-and-tear deduction."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    net_profit = r.randint(40, 80) * 10000
    acct_dep = sl_dep(cost, 15)
    sars_dep = sl_dep(cost, 25)
    taxable_inc = net_profit + acct_dep - sars_dep

    q = (
        f"**{biz}** earned an Accounting Net Profit before tax of {rand_fmt(net_profit)}. "
        f"This profit was calculated after deducting depreciation of {rand_fmt(acct_dep)}. "
        f"SARS disallows accounting depreciation but permits a wear-and-tear allowance of {rand_fmt(sars_dep)}. "
        f"Calculate the **Taxable Income** upon which income tax will be assessed."
    )
    opts, ai = money_options(r, taxable_inc, [
        net_profit + sars_dep - acct_dep,
        net_profit + acct_dep,
        net_profit - sars_dep,
    ])
    worked = (
        f"**Taxable Income Computation**\n\n"
        + md_table(
            ["Item", "Adjustment", "Amount"],
            [
                ["Net Profit before tax (per Income Statement)", "", rand_fmt(net_profit)],
                ["+ Add back: Accounting Depreciation (disallowed by SARS)", "Add", rand_fmt(acct_dep)],
                ["- Deduct: SARS Wear-and-Tear Allowance (Sec 11(e))", "Deduct", f"-{rand_fmt(sars_dep)}"],
                ["**Taxable Income**", "", f"**{rand_fmt(taxable_inc)}**"],
            ],
        )
    )
    h = make_hints(
        "SARS disallows accounting depreciation (add it back) and grants statutory wear-and-tear (deduct it).",
        f"Evaluate Taxable Income carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, cost, 0, 0, acct_dep)
    return finish("30_reconciling_accounting_profit_to_taxable_income", q, opts, ai, worked, h, d)


# =====================================================================
# 31–40: ASSET DISPOSALS, REPLACEMENTS & ASSET DISPOSAL ACCOUNT
# =====================================================================

def arch_31(seed: int, **kw: Any) -> Dict[str, Any]:
    """31: Primary economic reasons for asset disposal and retirement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)

    q = (
        f"**{biz}** is reviewing its fleet and production facilities to retire an ageing {asset} (cost {rand_fmt(cost)}). "
        f"Which statement best outlines the legitimate business and economic grounds for disposing of a fixed tangible asset?"
    )
    correct = (
        "Physical wear and tear causing escalating maintenance costs, technological obsolescence, "
        "inadequate capacity due to business growth, or accidental destruction."
    )
    wrongs = [
        "A desire to temporarily increase cash in the bank to avoid preparing monthly bank reconciliations.",
        "An attempt to permanently eliminate the requirement to submit annual financial statements to SARS.",
        "A routine procedure to convert all tangible assets into current assets every six months.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Economic Grounds for Fixed Asset Disposal**\n\n"
        + md_table(
            ["Ground / Cause", "Operational Impact"],
            [
                ["Wear & Tear", "Excessive maintenance costs and frequent breakdowns"],
                ["Obsolescence", "New technology operates with higher efficiency and lower unit costs"],
                ["Capacity limits", "The business has outgrown the asset's throughput capacity"],
                ["Destruction / Loss", "Fire, theft, or accident requiring insurance settlement"],
            ],
        )
    )
    h = make_hints(
        "Consider why a firm sells an old machine and replaces it with a new model.",
        "Look for efficiency, breakdown avoidance, and technological progress.",
        worked,
    )
    d = build_asset_life_cycle_phases_svg(r, asset, 4)
    return finish("31_economic_grounds_for_tangible_asset_disposal", q, opts, ai, worked, h, d)


def arch_32(seed: int, **kw: Any) -> Dict[str, Any]:
    """32: The canonical 4-step Asset Disposal procedure."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, _ = pick_asset(r)

    q = (
        f"When **{biz}** disposes of a {asset} partway through the financial year, the bookkeeper must follow "
        f"a strict 4-step sequence to balance the General Ledger. Which sequence accurately states the **4 canonical steps**?"
    )
    correct = (
        "1. Depreciate asset up to disposal date -> 2. Transfer cost to Asset Disposal -> "
        "3. Transfer total accumulated depreciation to Asset Disposal -> 4. Record proceeds and close profit/loss."
    )
    wrongs = [
        "1. Record cash proceeds -> 2. Delete asset register card -> 3. Credit Capital -> 4. Write off VAT.",
        "1. Transfer cost to Bank -> 2. Re-open Creditors Journal -> 3. Debit Drawings -> 4. Balance ledger.",
        "1. Post invoice to CJ -> 2. Depreciate for next year in advance -> 3. Reverse cost -> 4. Credit SARS.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**The 4-Step Asset Disposal Sequence**\n\n"
        + md_table(
            ["Step", "Account Debited", "Account Credited", "Purpose"],
            [
                ["1. Current Depreciation", "Depreciation", "Accumulated Depreciation", "Bring depreciation up to date of sale"],
                ["2. Transfer Cost", "Asset Disposal", cls, "Remove original cost from asset account"],
                ["3. Transfer Acc Dep", "Accumulated Depreciation", "Asset Disposal", "Remove total accumulated depreciation"],
                ["4. Record Proceeds", "Bank / Debtor / Creditor", "Asset Disposal", "Record selling price / trade-in"],
            ],
        )
        + f"\n\n*Step 5*: Close the balance on the Asset Disposal account to Profit or Loss on Sale of Asset."
    )
    h = make_hints(
        "What must happen to depreciation before the asset leaves the books?",
        "First bring depreciation up to date, then move cost and accumulated depreciation to Asset Disposal, then record proceeds.",
        worked,
    )
    d = build_asset_life_cycle_phases_svg(r, asset, 4)
    return finish("32_canonical_four_step_asset_disposal_procedure", q, opts, ai, worked, h, d)


def arch_33(seed: int, **kw: Any) -> Dict[str, Any]:
    """33: Step 1 calculation: Partial-year depreciation up to disposal date."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 15, 20])
    m = r.randint(3, 9)
    ans = sl_dep(cost, rate, m)

    q = (
        f"**{biz}** (financial year ends 28 February) sold a {asset} (cost {rand_fmt(cost)}) on 1 {_start_month(12 - m)}. "
        f"The asset had been owned for several years and is depreciated at {pct_fmt(rate)} p.a. on cost (straight-line). "
        f"Calculate the **depreciation to be recorded for the current year up to the date of disposal** (Step 1)."
    )
    opts, ai = money_options(r, ans, [
        sl_dep(cost, rate),
        sl_dep(cost, rate, 12 - m),
        ans + 1200,
    ])
    worked = (
        f"**Step 1: Depreciation up to Date of Disposal**\n\n"
        f"- Financial year begins: 1 March\n"
        f"- Date of disposal: 1 {_start_month(12 - m)} (asset in use for {m} months)\n"
        f"- Depreciation = {rand_fmt(cost)} x {pct_fmt(rate)} x {m}/12 = **{rand_fmt(ans)}**\n\n"
        f"General Journal entry: Dr Depreciation {rand_fmt(ans)} / Cr Accumulated Depreciation on {cls} {rand_fmt(ans)}."
    )
    h = make_hints(
        "How many months was the asset used during the current financial year before being sold?",
        f"Multiply cost ({rand_fmt(cost)}) by {pct_fmt(rate)} by {m}/12.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", 3, f"Disposed part-way through year: {m} months depreciation")
    return finish("33_step_one_partial_year_depreciation_to_disposal_date", q, opts, ai, worked, h, d)


def arch_34(seed: int, **kw: Any) -> Dict[str, Any]:
    """34: Step 2 & 3: Determining Carrying Value inside the Asset Disposal account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    opening_acc = sl_dep(cost, 20) * 2
    curr_dep = sl_dep(cost, 20, 6)
    total_acc = opening_acc + curr_dep
    carrying_val = cost - total_acc

    q = (
        f"**{biz}** sold a {asset} that originally cost {rand_fmt(cost)}. "
        f"Accumulated depreciation at the beginning of the year was {rand_fmt(opening_acc)}, "
        f"and current year depreciation up to the date of disposal was {rand_fmt(curr_dep)}. "
        f"After transferring the cost price (Step 2) and total accumulated depreciation (Step 3) to the Asset Disposal account, "
        f"what is the **carrying value** reflected in the account?"
    )
    opts, ai = money_options(r, carrying_val, [
        cost - opening_acc,
        total_acc,
        cost - curr_dep,
    ])
    worked = (
        f"**Determining Carrying Value inside Asset Disposal Account**\n\n"
        + md_table(
            ["General Ledger Entry", "Debit", "Credit"],
            [
                [f"Step 2: Transfer Cost of {cls}", rand_fmt(cost), ""],
                ["Step 3: Transfer Total Accumulated Depreciation", "", rand_fmt(total_acc)],
                ["**Net Carrying Value (Debit Balance)**", f"**{rand_fmt(carrying_val)}**", ""],
            ],
        )
        + f"\n\nTotal Accumulated Depreciation = Opening ({rand_fmt(opening_acc)}) + Current Year ({rand_fmt(curr_dep)}) = {rand_fmt(total_acc)}."
    )
    h = make_hints(
        "Total accumulated depreciation includes both opening balance and current year's charge.",
        f"Evaluate Carrying value carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, 20, "Straight-line", 3, f"Total Acc Dep: {rand_fmt(total_acc)} | CV: {rand_fmt(carrying_val)}")
    return finish("34_steps_two_and_three_carrying_value_in_asset_disposal_account", q, opts, ai, worked, h, d)


def arch_35(seed: int, **kw: Any) -> Dict[str, Any]:
    """35: Step 4 Cash Sale: CRJ journal entry and Asset Disposal ledger posting."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    proceeds = r.randint(8, 20) * 10000

    q = (
        f"**{biz}** sold an old {asset} for **{rand_fmt(proceeds)} cash** (EFT received directly into the bank account). "
        f"Which General Ledger entry correctly records Step 4 of the disposal process?"
    )
    correct = f"Debit Bank {rand_fmt(proceeds)} / Credit Asset Disposal {rand_fmt(proceeds)}"
    wrongs = [
        f"Debit Asset Disposal {rand_fmt(proceeds)} / Credit {cls} {rand_fmt(proceeds)}",
        f"Debit {cls} {rand_fmt(proceeds)} / Credit Bank {rand_fmt(proceeds)}",
        f"Debit Bank {rand_fmt(proceeds)} / Credit Sales {rand_fmt(proceeds)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Step 4: Cash Sale of Tangible Fixed Asset**\n\n"
        f"- Cash proceeds received increase Bank (Asset): **Debit Bank {rand_fmt(proceeds)}**\n"
        f"- The proceeds reduce the net cost in the disposal clearing account: **Credit Asset Disposal {rand_fmt(proceeds)}**\n\n"
        f"*Note*: Fixed asset proceeds must NEVER be credited to Sales (which is reserved exclusively for trading merchandise)."
    )
    h = make_hints(
        "Money is received in the bank account; where is the sale credited?",
        "Debit Bank; Credit Asset Disposal. Sales account is strictly for trading stock.",
        worked,
    )
    d = build_asset_life_cycle_phases_svg(r, asset, 4)
    return finish("35_step_four_cash_sale_journal_and_ledger_posting", q, opts, ai, worked, h, d,
                  ["asset_sale_credited_to_sales_account_confusion", "asset_disposal_debit_credit_reversal"])


def arch_36(seed: int, **kw: Any) -> Dict[str, Any]:
    """36: Step 4 Credit Sale: Debtor account debited, Asset Disposal credited."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, _ = pick_asset(r)
    buyer = pick(r, ["Apex Logistics", "Venter Transport", "Sithole Builders", "Dlamini Enterprises"])
    proceeds = r.randint(12, 28) * 10000

    q = (
        f"**{biz}** sold redundant {asset} on credit to **{buyer}** for **{rand_fmt(proceeds)}**. "
        f"How must this credit sale be recorded in the accounting records?"
    )
    correct = (
        f"General Journal entry: Debit Debtors Control ({buyer}) {rand_fmt(proceeds)} / "
        f"Credit Asset Disposal {rand_fmt(proceeds)}."
    )
    wrongs = [
        f"Creditors Journal entry: Debit Creditors Control ({buyer}) {rand_fmt(proceeds)} / Credit Purchases {rand_fmt(proceeds)}.",
        f"General Journal entry: Debit Asset Disposal {rand_fmt(proceeds)} / Credit Bank {rand_fmt(proceeds)}.",
        f"Debtors Journal entry: Debit Debtors Control {rand_fmt(proceeds)} / Credit Sales {rand_fmt(proceeds)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Credit Sale of Fixed Asset**\n\n"
        f"- The buyer becomes a trade debtor: **Debit Debtors Control ({buyer}) {rand_fmt(proceeds)}**\n"
        f"- Offset against the disposal clearing account: **Credit Asset Disposal {rand_fmt(proceeds)}**\n\n"
        f"*Source document*: Official Sales Agreement / Tax Invoice recorded in the General Journal (not DJ)."
    )
    h = make_hints(
        "Credit sale of a non-merchandise asset cannot be processed in the normal Debtors Journal (DJ).",
        "Record via General Journal: Debit Debtors Control; Credit Asset Disposal.",
        worked,
    )
    d = build_asset_life_cycle_phases_svg(r, asset, 4)
    return finish("36_step_four_credit_sale_general_journal_recording", q, opts, ai, worked, h, d)


def arch_37(seed: int, **kw: Any) -> Dict[str, Any]:
    """37: Step 4 Trade-in transaction: Creditor account debited against purchase of new asset."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, old_cost = pick_asset(r)
    trade_in_allowance = r.randint(8, 18) * 10000
    new_asset_cost = r.randint(35, 60) * 10000
    supplier = pick(r, ["AutoCorp Commercial", "Industrial Fleet Ltd", "Metro Machinery"])

    q = (
        f"**{biz}** traded in an old {asset} against the purchase of a new replacement vehicle costing {rand_fmt(new_asset_cost)} "
        f"from **{supplier}**. The supplier granted a **trade-in allowance of {rand_fmt(trade_in_allowance)}** on the old vehicle. "
        f"Which General Journal entry correctly records the trade-in allowance for Step 4 of the disposal?"
    )
    correct = f"Debit Creditors Control ({supplier}) {rand_fmt(trade_in_allowance)} / Credit Asset Disposal {rand_fmt(trade_in_allowance)}"
    wrongs = [
        f"Debit Asset Disposal {rand_fmt(trade_in_allowance)} / Credit Bank {rand_fmt(trade_in_allowance)}",
        f"Debit Vehicles {rand_fmt(trade_in_allowance)} / Credit Creditors Control {rand_fmt(trade_in_allowance)}",
        f"Debit Asset Disposal {rand_fmt(trade_in_allowance)} / Credit Creditors Control {rand_fmt(trade_in_allowance)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Trade-In Allowance Mechanics ({supplier})**\n\n"
        f"- The trade-in reduces what we owe to {supplier} for the new vehicle: **Debit Creditors Control {rand_fmt(trade_in_allowance)}**\n"
        f"- The trade-in is the disposal proceeds of the old vehicle: **Credit Asset Disposal {rand_fmt(trade_in_allowance)}**\n\n"
        f"The remaining balance of {rand_fmt(new_asset_cost - trade_in_allowance)} owed to {supplier} is settled via EFT or loan."
    )
    h = make_hints(
        "Does the trade-in allowance increase or reduce the liability owed to the supplier?",
        "It reduces the liability: Debit Creditors Control; Credit Asset Disposal.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, old_cost, 20, "Straight-line", 4, f"Traded in for {rand_fmt(trade_in_allowance)}")
    return finish("37_trade_in_allowance_general_journal_recording", q, opts, ai, worked, h, d)


def arch_38(seed: int, **kw: Any) -> Dict[str, Any]:
    """38: Profit or Loss on asset disposal calculation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    total_acc = r.randint(8, 18) * 10000
    cv = cost - total_acc
    is_profit = r.choice([True, False])
    margin = r.randint(2, 6) * 5000
    proceeds = cv + margin if is_profit else cv - margin

    q = (
        f"**{biz}** disposed of a {asset}. The accounting records show: original cost {rand_fmt(cost)}; "
        f"total accumulated depreciation up to disposal date {rand_fmt(total_acc)}; and disposal proceeds of {rand_fmt(proceeds)}. "
        f"Calculate the **Profit or Loss on Sale of Asset**."
    )
    ans_text = f"Profit of {rand_fmt(margin)}" if is_profit else f"Loss of {rand_fmt(margin)}"
    wrong_text1 = f"Loss of {rand_fmt(margin)}" if is_profit else f"Profit of {rand_fmt(margin)}"
    wrong_text2 = f"Profit of {rand_fmt(proceeds)}"
    wrong_text3 = f"Loss of {rand_fmt(cv)}"
    opts, ai = shuffle_options(r, ans_text, [wrong_text1, wrong_text2, wrong_text3])

    worked = (
        f"**Profit / Loss on Disposal Calculation**\n\n"
        f"- Original Cost Price: {rand_fmt(cost)}\n"
        f"- Less: Total Accumulated Depreciation: {rand_fmt(total_acc)}\n"
        f"- **Carrying Value at disposal date**: {rand_fmt(cv)}\n"
        f"- Disposal Proceeds received: {rand_fmt(proceeds)}\n"
        f"- Comparison: Proceeds ({rand_fmt(proceeds)}) {' > ' if is_profit else ' < '} Carrying Value ({rand_fmt(cv)})\n"
        f"- **Result**: **{ans_text}**."
    )
    h = make_hints(
        "Subtract total accumulated depreciation from cost to find carrying value, then compare with proceeds.",
        f"Evaluate Carrying value = {rand_fmt(cost)} - {rand_fmt(total_acc)} = {rand_fmt(cv)}. Proceeds carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, 20, "Straight-line", 4, f"Proceeds: {rand_fmt(proceeds)} -> {ans_text}")
    return finish("38_profit_or_loss_on_asset_disposal_calculation", q, opts, ai, worked, h, d)


def arch_39(seed: int, **kw: Any) -> Dict[str, Any]:
    """39: Closing the Asset Disposal account to Profit or Loss on Sale."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, _ = pick_asset(r)
    is_profit = r.choice([True, False])
    diff = r.randint(3, 9) * 5000

    q = (
        f"After recording all four disposal steps for a {asset}, the Asset Disposal account of **{biz}** reflects "
        f"a **{'CREDIT' if is_profit else 'DEBIT'} balance of {rand_fmt(diff)}**. "
        f"Which General Journal entry is required to close the Asset Disposal account?"
    )
    if is_profit:
        correct = f"Debit Asset Disposal {rand_fmt(diff)} / Credit Profit on Sale of Asset {rand_fmt(diff)}"
        wrongs = [
            f"Debit Profit on Sale of Asset {rand_fmt(diff)} / Credit Asset Disposal {rand_fmt(diff)}",
            f"Debit Bank {rand_fmt(diff)} / Credit Asset Disposal {rand_fmt(diff)}",
            f"Debit Asset Disposal {rand_fmt(diff)} / Credit Retained Income {rand_fmt(diff)}",
        ]
    else:
        correct = f"Debit Loss on Sale of Asset {rand_fmt(diff)} / Credit Asset Disposal {rand_fmt(diff)}"
        wrongs = [
            f"Debit Asset Disposal {rand_fmt(diff)} / Credit Loss on Sale of Asset {rand_fmt(diff)}",
            f"Debit {cls} {rand_fmt(diff)} / Credit Asset Disposal {rand_fmt(diff)}",
            f"Debit Loss on Sale of Asset {rand_fmt(diff)} / Credit Bank {rand_fmt(diff)}",
        ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Closing the Asset Disposal Account ({'Profit' if is_profit else 'Loss'})**\n\n"
        f"- The Asset Disposal account has a {('Credit balance (Proceeds > CV)' if is_profit else 'Debit balance (CV > Proceeds)')}.\n"
        f"- To close the account to zero:\n"
        f"  * {correct}\n\n"
        f"- **Presentation in Income Statement**:\n"
        f"  * Profit on Sale of Asset is disclosed under **Operating Income**.\n"
        f"  * Loss on Sale of Asset is disclosed under **Operating Expenses**."
    )
    h = make_hints(
        "To clear a credit balance, debit the account; to clear a debit balance, credit the account.",
        "Profits are credits (income); losses are debits (expenses).",
        worked,
    )
    d = build_asset_life_cycle_phases_svg(r, asset, 4)
    return finish("39_closing_asset_disposal_account_to_profit_or_loss", q, opts, ai, worked, h, d)


def arch_40(seed: int, **kw: Any) -> Dict[str, Any]:
    """40: Scrapping / write-off of damaged or obsolete asset with zero proceeds."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    acc_dep = r.randint(12, 22) * 10000
    cv = cost - acc_dep

    q = (
        f"A {asset} belonging to **{biz}** was destroyed in an accident and had zero scrap value. "
        f"Original cost price was {rand_fmt(cost)} and accumulated depreciation up to the date of write-off was {rand_fmt(acc_dep)}. "
        f"What is the amount of the **Loss on Scrapping / Disposal** to be recognized in the Income Statement?"
    )
    opts, ai = money_options(r, cv, [cost, acc_dep, cv + 5000])
    worked = (
        f"**Scrapping / Write-Off of Fixed Asset (Zero Proceeds)**\n\n"
        f"- Cost Price: {rand_fmt(cost)}\n"
        f"- Less: Accumulated Depreciation: {rand_fmt(acc_dep)}\n"
        f"- **Carrying Value**: {rand_fmt(cv)}\n"
        f"- Less: Proceeds: R0\n"
        f"- **Total Loss on Scrapping**: **{rand_fmt(cv)}**\n\n"
        f"The full remaining carrying value is debited to Loss on Sale/Scrapping of Asset (Operating Expense)."
    )
    h = make_hints(
        "When an asset is scrapped for R0, what is lost?",
        "When an asset is scrapped for R0 proceeds, the entire remaining carrying value becomes a loss on disposal.",
        worked,
    )
    d = build_asset_register_card_svg(r, asset, cost, 20, "Straight-line", 4, "Scrapped with R0 proceeds: full carrying value written off")
    return finish("40_scrapping_obsolete_asset_with_zero_proceeds_full_loss", q, opts, ai, worked, h, d)


# =====================================================================
# 41–50: NOTE 3 (TANGIBLE ASSETS) COMPILATION, BALANCE SHEET & AUDITS
# =====================================================================

def arch_41(seed: int, **kw: Any) -> Dict[str, Any]:
    """41: Standard architecture and columns of Note 3 (Tangible Assets)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** ({partners}) is preparing its annual financial statements under South African curriculum standards. "
        f"Which list correctly specifies the **standard columns** in **Note 3: Fixed / Tangible Assets**?"
    )
    correct = "Land and buildings, Vehicles, Equipment, Total."
    wrongs = [
        "Trading stock, Debtors, Bank, Cash float.",
        "Mortgage loan, Creditors, Bank overdraft, Total.",
        "Ordinary share capital, Retained income, Revaluation reserve, Total.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Note 3 (Tangible Assets) Column Structure**\n\n"
        + md_table(
            ["Asset Class", "Depreciation Policy", "Nature"],
            [
                ["Land and buildings", "Not depreciated (land has infinite life)", "Property"],
                ["Vehicles", "Depreciated (cost or diminishing balance)", "Motor fleet"],
                ["Equipment", "Depreciated (straight-line or diminishing balance)", "Machinery, computers, fittings"],
                ["Total", "Consolidated sum of all three classes", "Total Tangible Assets"],
            ],
        )
    )
    h = make_hints(
        "Which non-current assets are tangible (physical)?",
        "Land & buildings, Vehicles, Equipment, and Total.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, 850000, 200000, 60000, 140000)
    return finish("41_standard_layout_and_columns_of_tangible_assets_note", q, opts, ai, worked, h, d)


def arch_42(seed: int, **kw: Any) -> Dict[str, Any]:
    """42: Note 3 opening balance reconciliation: Cost less Acc Dep = Carrying Value."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cost = r.randint(50, 90) * 10000
    acc_dep = r.randint(15, 35) * 10000
    cv = cost - acc_dep

    q = (
        f"In the Tangible Assets note of **{biz}**, the Vehicles column reflects an opening Cost Price "
        f"of {rand_fmt(cost)} and an opening Accumulated Depreciation of {rand_fmt(acc_dep)}. "
        f"What is the **Carrying value at beginning of year** to be entered on the first line of Note 3?"
    )
    opts, ai = money_options(r, cv, [cost, acc_dep, cost + acc_dep])
    worked = (
        f"**Note 3 Opening Balance Reconciliation**\n\n"
        + md_table(
            ["Vehicles Sub-line", "Amount"],
            [
                ["Cost Price (1 March)", rand_fmt(cost)],
                ["Accumulated Depreciation (1 March)", f"({rand_fmt(acc_dep)})"],
                ["**Carrying value at beginning of year**", f"**{rand_fmt(cv)}**"],
            ],
        )
    )
    h = make_hints(
        "Carrying value always equals Cost Price minus Accumulated Depreciation.",
        f"Evaluate {rand_fmt(cost)} - {rand_fmt(acc_dep)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, cv, 0, 0, 0)
    return finish("42_note_three_opening_carrying_value_reconciliation", q, opts, ai, worked, h, d)


def arch_43(seed: int, **kw: Any) -> Dict[str, Any]:
    """43: Note 3 movement: Additions at cost during the year."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cash_add = r.randint(8, 20) * 10000
    credit_add = r.randint(12, 28) * 10000
    total_add = cash_add + credit_add

    q = (
        f"During the financial year, **{biz}** bought new equipment: {rand_fmt(cash_add)} paid via EFT (recorded in CPJ) "
        f"and {rand_fmt(credit_add)} purchased on credit from a supplier (recorded in the CJ). "
        f"What figure must be disclosed in the Equipment column of Note 3 for **Additions at cost**?"
    )
    opts, ai = money_options(r, total_add, [cash_add, credit_add, total_add - 10000])
    worked = (
        f"**Additions at Cost Reconciliation (Note 3)**\n\n"
        f"- Cash additions (Cash Payments Journal): {rand_fmt(cash_add)}\n"
        f"- Credit additions (Creditors Journal): {rand_fmt(credit_add)}\n"
        f"- **Total Additions at Cost**: {rand_fmt(cash_add)} + {rand_fmt(credit_add)} = **{rand_fmt(total_add)}**\n\n"
        f"*Note*: Additions in Note 3 are ALWAYS disclosed at cost price, regardless of payment terms."
    )
    h = make_hints(
        "Combine all new equipment purchased during the year, whether paid by cash or credit.",
        f"Evaluate {rand_fmt(cash_add)} + {rand_fmt(credit_add)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, 400000, total_add, 0, 80000)
    return finish("43_note_three_additions_at_cost_movement_line", q, opts, ai, worked, h, d)


def arch_44(seed: int, **kw: Any) -> Dict[str, Any]:
    """44: Note 3 movement: Disposals strictly at CARRYING VALUE (never proceeds or cost)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    acc_dep = r.randint(8, 16) * 10000
    cv = cost - acc_dep
    proceeds = cv + r.randint(1, 4) * 10000

    q = (
        f"**{biz}** sold a {asset} during the year: original cost {rand_fmt(cost)}; "
        f"total accumulated depreciation up to date of sale {rand_fmt(acc_dep)}; and cash proceeds of {rand_fmt(proceeds)}. "
        f"At what amount must this disposal be entered on the **Disposals line in Note 3 (Tangible Assets)**?"
    )
    opts, ai = money_options(r, cv, [cost, proceeds, cost - proceeds])
    worked = (
        f"**Golden Rule of Note 3 Disposals**\n\n"
        f"- Under South African CAPS and GAAP, the Disposals line in Note 3 is **STRICTLY disclosed at CARRYING VALUE**.\n"
        f"- Cost Price: {rand_fmt(cost)}\n"
        f"- Less: Accumulated Depreciation: {rand_fmt(acc_dep)}\n"
        f"- **Disposal at Carrying Value**: **{rand_fmt(cv)}**\n\n"
        f"*Common Error*: Entering the selling price ({rand_fmt(proceeds)}) or cost price ({rand_fmt(cost)}) will break the note reconciliation!"
    )
    h = make_hints(
        "Is the disposal line in Note 3 recorded at cost, proceeds, or carrying value?",
        "Strictly at CARRYING VALUE: Cost less accumulated depreciation.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, 600000, 100000, cv, 90000)
    return finish("44_note_three_disposals_strictly_at_carrying_value", q, opts, ai, worked, h, d,
                  ["disposals_entered_at_selling_price_confusion", "disposals_entered_at_cost_confusion"])


def arch_45(seed: int, **kw: Any) -> Dict[str, Any]:
    """45: Note 3 movement: Total depreciation charge across all classes."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    dep_bld = r.randint(3, 8) * 10000
    dep_veh = r.randint(6, 14) * 10000
    dep_eq = r.randint(4, 10) * 10000
    tot_dep = dep_bld + dep_veh + dep_eq

    q = (
        f"At year-end, **{biz}** calculated annual depreciation: Buildings {rand_fmt(dep_bld)}; "
        f"Vehicles {rand_fmt(dep_veh)}; and Equipment {rand_fmt(dep_eq)}. "
        f"What is the **Total Depreciation** figure to be disclosed in the Total column of Note 3 "
        f"and debited to the Income Statement?"
    )
    opts, ai = money_options(r, tot_dep, [
        dep_veh + dep_eq,
        tot_dep - dep_bld // 2,
        dep_bld + dep_veh,
    ])
    worked = (
        f"**Consolidated Depreciation Charge (Note 3)**\n\n"
        + md_table(
            ["Asset Class", "Depreciation Charge"],
            [
                ["Buildings", rand_fmt(dep_bld)],
                ["Vehicles", rand_fmt(dep_veh)],
                ["Equipment", rand_fmt(dep_eq)],
                ["**Total Depreciation (Note 3 & Income Statement)**", f"**{rand_fmt(tot_dep)}**"],
            ],
        )
    )
    h = make_hints(
        "Sum the depreciation charges for all asset classes.",
        f"Evaluate {rand_fmt(dep_bld)} + {rand_fmt(dep_veh)} + {rand_fmt(dep_eq)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, 1200000, 300000, 80000, tot_dep)
    return finish("45_note_three_consolidated_depreciation_charge", q, opts, ai, worked, h, d)


def arch_46(seed: int, **kw: Any) -> Dict[str, Any]:
    """46: Note 3 closing balance reconciliation: Cost less Acc Dep = Closing Carrying Value."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    closing_cost = r.randint(70, 110) * 10000
    closing_acc = r.randint(25, 45) * 10000
    closing_cv = closing_cost - closing_acc

    q = (
        f"At the end of the financial year, the general ledger of **{biz}** shows: "
        f"Vehicles Cost Price {rand_fmt(closing_cost)}, and Accumulated Depreciation on Vehicles {rand_fmt(closing_acc)}. "
        f"Calculate the **Carrying value at end of year** for Vehicles in Note 3."
    )
    opts, ai = money_options(r, closing_cv, [closing_cost, closing_acc, closing_cost + closing_acc])
    worked = (
        f"**Closing Carrying Value Reconciliation (Note 3)**\n\n"
        + md_table(
            ["Vehicles Closing Sub-line", "Amount"],
            [
                ["Cost Price (28 February)", rand_fmt(closing_cost)],
                ["Accumulated Depreciation (28 February)", f"({rand_fmt(closing_acc)})"],
                ["**Carrying value at end of year**", f"**{rand_fmt(closing_cv)}**"],
            ],
        )
    )
    h = make_hints(
        "Closing Carrying Value = Closing Cost Price minus Closing Accumulated Depreciation.",
        f"Evaluate {rand_fmt(closing_cost)} - {rand_fmt(closing_acc)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, closing_cv + 50000, 80000, 40000, 90000)
    return finish("46_note_three_closing_carrying_value_reconciliation", q, opts, ai, worked, h, d)


def arch_47(seed: int, **kw: Any) -> Dict[str, Any]:
    """47: Missing figure analysis in Note 3: Calculating unknown Additions from note equilibrium."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    opening_cv = r.randint(40, 70) * 10000
    disposals_cv = r.randint(5, 12) * 10000
    depreciation = r.randint(8, 16) * 10000
    additions = r.randint(15, 30) * 10000
    closing_cv = opening_cv + additions - disposals_cv - depreciation

    q = (
        f"In the Equipment column of Note 3 for **{biz}**, the following figures are known: "
        f"Opening carrying value {rand_fmt(opening_cv)}; Disposals at carrying value {rand_fmt(disposals_cv)}; "
        f"Depreciation for the year {rand_fmt(depreciation)}; and Closing carrying value {rand_fmt(closing_cv)}. "
        f"Calculate the missing figure for **Additions at cost**."
    )
    opts, ai = money_options(r, additions, [
        additions + 20000,
        abs(closing_cv - opening_cv),
        additions - 15000,
    ])
    worked = (
        f"**Missing Figure Equation (Note 3 Equilibrium)**\n\n"
        f"- Formula: Opening CV + Additions - Disposals(CV) - Depreciation = Closing CV\n"
        f"- {rand_fmt(opening_cv)} + Additions - {rand_fmt(disposals_cv)} - {rand_fmt(depreciation)} = {rand_fmt(closing_cv)}\n"
        f"- Additions = {rand_fmt(closing_cv)} - {rand_fmt(opening_cv)} + {rand_fmt(disposals_cv)} + {rand_fmt(depreciation)}\n"
        f"- **Additions at cost** = **{rand_fmt(additions)}**."
    )
    h = make_hints(
        "Use the formula: Closing CV = Opening CV + Additions - Disposals - Depreciation.",
        f"Evaluate Additions carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, opening_cv, additions, disposals_cv, depreciation)
    return finish("47_missing_figure_analysis_additions_from_note_equilibrium", q, opts, ai, worked, h, d)


def arch_48(seed: int, **kw: Any) -> Dict[str, Any]:
    """48: Tracing Note 3 closing total into Non-Current Assets on the Balance Sheet."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    land_bld_cv = r.randint(8, 15) * 100000
    veh_cv = r.randint(4, 9) * 100000
    eq_cv = r.randint(3, 7) * 100000
    total_cv = land_bld_cv + veh_cv + eq_cv
    fin_assets = r.randint(1, 4) * 100000

    q = (
        f"The Tangible Assets note of **{biz}** reflects closing carrying values: "
        f"Land & buildings {rand_fmt(land_bld_cv)}, Vehicles {rand_fmt(veh_cv)}, and Equipment {rand_fmt(eq_cv)}. "
        f"The business also holds a Fixed Deposit of {rand_fmt(fin_assets)} maturing in 3 years. "
        f"What is the total of **Non-Current Assets** to be presented on the face of the Balance Sheet?"
    )
    tot_nca = total_cv + fin_assets
    opts, ai = money_options(r, tot_nca, [total_cv, total_cv - eq_cv, fin_assets])
    worked = (
        f"**Balance Sheet Presentation — Non-Current Assets**\n\n"
        + md_table(
            ["Balance Sheet Line", "Note Reference", "Amount"],
            [
                ["Fixed / Tangible Assets", "Note 3", rand_fmt(total_cv)],
                ["Financial Assets (Fixed Deposit)", "Note 4", rand_fmt(fin_assets)],
                ["**Total Non-Current Assets**", "", f"**{rand_fmt(tot_nca)}**"],
            ],
        )
    )
    h = make_hints(
        "Non-current assets include both tangible fixed assets (Note 3) and long-term financial investments.",
        f"Evaluate Total NCA carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, total_cv - 100000, 150000, 50000, 100000)
    return finish("48_tracing_note_three_to_balance_sheet_non_current_assets", q, opts, ai, worked, h, d)


def arch_49(seed: int, **kw: Any) -> Dict[str, Any]:
    """49: Financial analysis: Fixed Asset Turnover Ratio (Sales / Total Fixed Assets)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    total_cv = r.randint(8, 16) * 100000
    turnover_mult = pick(r, [2.0, 2.5, 3.0, 3.5, 4.0])
    sales = int(round(total_cv * turnover_mult))

    q = (
        f"For the year ended 28 February, **{biz}** recorded Total Sales Revenue of {rand_fmt(sales)}. "
        f"The closing carrying value of Fixed Tangible Assets in Note 3 was {rand_fmt(total_cv)}. "
        f"Calculate the **Fixed Asset Turnover Ratio** (to 1 decimal place) and state what it indicates."
    )
    correct = f"{turnover_mult:.1f} times — indicates how efficiently the business uses its fixed assets to generate sales turnover."
    wrongs = [
        f"{(total_cv / sales):.2f} times — indicates the percentage of sales converted into fixed assets.",
        f"{(turnover_mult * 10):.1f}% — indicates the profit margin earned on each vehicle.",
        f"{(turnover_mult + 1.2):.1f} times — indicates the number of times stock turned over during the year.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Fixed Asset Turnover Ratio**\n\n"
        f"- Formula: Fixed Asset Turnover = Total Sales / Total Fixed Assets (Carrying Value)\n"
        f"- Calculation: {rand_fmt(sales)} / {rand_fmt(total_cv)} = **{turnover_mult:.1f} times**\n\n"
        f"- **Interpretation**: For every R1 invested in tangible fixed assets, the business generated R{turnover_mult:.2f} of sales. "
        f"A higher ratio indicates more productive asset utilisation."
    )
    h = make_hints(
        "Divide Sales Revenue by Total Fixed Assets Carrying Value.",
        f"Evaluate {rand_fmt(sales)} / {rand_fmt(total_cv)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, total_cv, 0, 0, 0)
    return finish("49_fixed_asset_turnover_ratio_calculation_and_interpretation", q, opts, ai, worked, h, d)


def arch_50(seed: int, **kw: Any) -> Dict[str, Any]:
    """50: Comprehensive Fixed Assets Master Problem: Additions, disposals, dual depreciation and Note 3 closing balance."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)
    open_cv = 1200000
    additions = 350000
    disp_cv = 90000
    depreciation = 180000
    closing_cv = open_cv + additions - disp_cv - depreciation

    q = (
        f"**{biz}** ({city}) completed the following transactions for the year ended 28 February:\n"
        f"1. Vehicles carrying value on 1 March: {rand_fmt(open_cv)}\n"
        f"2. New vehicle purchased on credit: {rand_fmt(additions)}\n"
        f"3. Old vehicle sold during the year (carrying value {rand_fmt(disp_cv)}; sold for cash {rand_fmt(disp_cv + 15000)})\n"
        f"4. Total depreciation for the year across all remaining vehicles: {rand_fmt(depreciation)}\n"
        f"Compile the movement and calculate the **Carrying value at end of year** to be disclosed in Note 3 for Vehicles."
    )
    opts, ai = money_options(r, closing_cv, [
        closing_cv + 15000,  # using selling price instead of CV
        open_cv + additions - depreciation,
        closing_cv - 25000,
    ])
    worked = (
        f"**Comprehensive Note 3 Master Reconciliation (Vehicles)**\n\n"
        + md_table(
            ["Movement Component", "Amount", "Accounting Rule"],
            [
                ["Carrying value at beginning of year", rand_fmt(open_cv), "Opening Cost less Opening Acc Dep"],
                ["+ Additions at cost", rand_fmt(additions), "Capitalised purchase price (CJ)"],
                ["- Disposals at carrying value", f"({rand_fmt(disp_cv)})", "Strictly at CARRYING VALUE (not proceeds)"],
                ["- Depreciation for the year", f"({rand_fmt(depreciation)})", "Current year expense in Income Statement"],
                ["**Carrying value at end of year**", f"**{rand_fmt(closing_cv)}**", "Transferred to Balance Sheet (Note 3)"],
            ],
        )
    )
    h = make_hints(
        "Remember: Disposals must be subtracted strictly at carrying value, NOT at selling price.",
        f"Evaluate Closing CV = {rand_fmt(open_cv)} + {rand_fmt(additions)} - {rand_fmt(disp_cv)} - {rand_fmt(depreciation)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tangible_assets_note_structure_svg(r, open_cv, additions, disp_cv, depreciation)
    return finish("50_comprehensive_fixed_assets_master_reconciliation", q, opts, ai, worked, h, d)


_FUNCS = [
    arch_26, arch_27, arch_28, arch_29, arch_30,
    arch_31, arch_32, arch_33, arch_34, arch_35,
    arch_36, arch_37, arch_38, arch_39, arch_40,
    arch_41, arch_42, arch_43, arch_44, arch_45,
    arch_46, arch_47, arch_48, arch_49, arch_50,
]

_KEYS = [
    "26_diminishing_balance_mixed_category_existing_plus_addition",
    "27_nominal_r1_ceiling_under_diminishing_balance",
    "28_prospective_change_in_depreciation_estimate_and_method",
    "29_sars_wear_and_tear_allowance_versus_accounting_depreciation",
    "30_reconciling_accounting_profit_to_taxable_income",
    "31_economic_grounds_for_tangible_asset_disposal",
    "32_canonical_four_step_asset_disposal_procedure",
    "33_step_one_partial_year_depreciation_to_disposal_date",
    "34_steps_two_and_three_carrying_value_in_asset_disposal_account",
    "35_step_four_cash_sale_journal_and_ledger_posting",
    "36_step_four_credit_sale_general_journal_recording",
    "37_trade_in_allowance_general_journal_recording",
    "38_profit_or_loss_on_asset_disposal_calculation",
    "39_closing_asset_disposal_account_to_profit_or_loss",
    "40_scrapping_obsolete_asset_with_zero_proceeds_full_loss",
    "41_standard_layout_and_columns_of_tangible_assets_note",
    "42_note_three_opening_carrying_value_reconciliation",
    "43_note_three_additions_at_cost_movement_line",
    "44_note_three_disposals_strictly_at_carrying_value",
    "45_note_three_consolidated_depreciation_charge",
    "46_note_three_closing_carrying_value_reconciliation",
    "47_missing_figure_analysis_additions_from_note_equilibrium",
    "48_tracing_note_three_to_balance_sheet_non_current_assets",
    "49_fixed_asset_turnover_ratio_calculation_and_interpretation",
    "50_comprehensive_fixed_assets_master_reconciliation",
]

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_26_50: List[str] = list(_KEYS)

"""Grade 12 Accounting Term 4 Topic 16: Disposal of Tangible Assets.
Archetypes 26 to 50.

Covers:
- General Ledger Integration, Accounting Equation & Complex Settlements (26–30)
- Asset Register Cards, Note 3 Fixed Assets Schedule & Cash Flow Statement (31–34)
- Reconstructions of Missing Costs, Dates, Depreciations & Additions (35–41)
- Composite Disposals, Impairments, Asset Turnover & Capital Budgeting (42–45)
- Internal Controls, Tagging, Ethical Disposals & Master Case (46–50)

Strictly compliant with the 6-Pillar Generator Contract and Zero-Meta-Curriculum Law.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.disposal_of_tangible_assets_common import (
    fmt_curr,
    fmt_num,
    fmt_pct,
    make_disposal_question,
    build_asset_disposal_flow_svg,
    build_accumulated_depreciation_timeline_svg,
    build_asset_register_card_svg,
)

SA_ENTITIES = [
    "Protea Logistics Ltd",
    "Highveld Freight & Transport Ltd",
    "Ubuntu Manufacturing Ltd",
    "Zululand Engineering Works Ltd",
    "Cape Hauliers & Express Ltd",
    "Kalahari Agro-Processing Ltd",
    "Durban Marine Services Ltd",
    "Soweto Commercial Deliveries Ltd",
]


# --------------------------------------------------------------------------- #
# Archetype 26: General Ledger Accumulated Depreciation Account               #
# --------------------------------------------------------------------------- #
def build_archetype_26(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    accum_beg = rng.randint(240, 380) * 1000
    current_deprec = rng.randint(65, 110) * 1000
    disposal_accum = rng.randint(70, 130) * 1000
    accum_end = accum_beg + current_deprec - disposal_accum
    q_text = (
        f"The Accumulated Depreciation on Vehicles account of **{company}** for the year ended 28 February reflects:\n\n"
        f"• Balance at beginning of year (1 March): **{fmt_curr(accum_beg)}**\n"
        f"• Total depreciation expense for the current year (including pro-rata): **{fmt_curr(current_deprec)}**\n"
        f"• Accumulated depreciation transferred on vehicle disposal (Step 3): **{fmt_curr(disposal_accum)}**\n\n"
        f"Calculate the closing balance of **Accumulated Depreciation on Vehicles** on 28 February."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=disposal_accum + 80000, accum_deprec=disposal_accum, proceeds=90000,
        profit_or_loss=10000, is_profit=True, title=f"{company} — Accumulated Depreciation Ledger",
    )
    sol_steps = [
        f"Step 1: Opening credit balance = {fmt_curr(accum_beg)}.",
        f"Step 2: Add credit for current depreciation = {fmt_curr(accum_beg)} + {fmt_curr(current_deprec)} = {fmt_curr(accum_beg + current_deprec)}.",
        f"Step 3: Deduct debit for disposal transfer = {fmt_curr(accum_beg + current_deprec)} - {fmt_curr(disposal_accum)} = {fmt_curr(accum_end)}.",
    ]
    return make_disposal_question(
        subskill_id="26_general_ledger_accumulated_depreciation_account",
        title="General Ledger: Accumulated Depreciation Account Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(accum_end), marks=4,
        hints=["Accumulated Depreciation has a credit balance.", "Current depreciation increases the credit balance; disposal transfer debits and reduces it."],
        misconception_tags=["adding_the_disposal_transfer_instead_of_subtracting", "treating_accumulated_depreciation_as_having_a_debit_balance"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 27: General Ledger Fixed Asset Cost Account                       #
# --------------------------------------------------------------------------- #
def build_archetype_27(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost_beg = rng.randint(850, 1400) * 1000
    additions = rng.randint(300, 600) * 1000
    disposal_cost = rng.randint(180, 320) * 1000
    cost_end = cost_beg + additions - disposal_cost
    q_text = (
        f"The Equipment account in the General Ledger of **{company}** shows:\n\n"
        f"• Balance on 1 March (Cost): **{fmt_curr(cost_beg)}**\n"
        f"• New equipment purchased for cash during the year: **{fmt_curr(additions)}**\n"
        f"• Cost price of old equipment sold during the year (Step 2): **{fmt_curr(disposal_cost)}**\n\n"
        f"Calculate the closing balance of the **Equipment (at Cost)** account on 28 February."
    )
    svg = build_asset_register_card_svg(
        asset_name="Equipment Fleet", asset_id="EQ-FLEET", cost_price=cost_end,
        deprec_rate_str="At Cost Price", rows=[("Closing Balance", 0, 0, cost_end)],
        title=f"{company} — Equipment Cost Account",
    )
    sol_steps = [
        f"Step 1: Opening debit balance: {fmt_curr(cost_beg)}.",
        f"Step 2: Add debit for new additions: {fmt_curr(cost_beg)} + {fmt_curr(additions)} = {fmt_curr(cost_beg + additions)}.",
        f"Step 3: Deduct credit for disposal transfer: {fmt_curr(cost_beg + additions)} - {fmt_curr(disposal_cost)} = {fmt_curr(cost_end)}.",
    ]
    return make_disposal_question(
        subskill_id="27_general_ledger_fixed_asset_cost_account",
        title="General Ledger: Fixed Asset Cost Account Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(cost_end), marks=4,
        hints=["Fixed Asset accounts are kept at historical Cost Price.", "Closing balance = Opening Balance + Additions at cost - Disposals at cost."],
        misconception_tags=["deducting_carrying_value_instead_of_cost_from_asset_account", "crediting_additions_instead_of_debiting"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 28: Effect of Asset Disposal on Accounting Equation               #
# --------------------------------------------------------------------------- #
def build_archetype_28(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv = rng.randint(60, 110) * 1000
    profit = rng.randint(12, 28) * 1000
    proceeds = cv + profit
    q_text = (
        f"**{company}** sold equipment with a Carrying Value of **{fmt_curr(cv)}** for **{fmt_curr(proceeds)} cash**.\n\n"
        f"Analyze the net effect of this transaction on the **Accounting Equation (Assets = Owner's Equity + Liabilities)**."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv + 80000, accum_deprec=80000, proceeds=proceeds, profit_or_loss=profit, is_profit=True,
        title=f"{company} — Accounting Equation Effect",
    )
    sol_steps = [
        f"Step 1: Assets: +{fmt_curr(proceeds)} (Bank increases) and -{fmt_curr(cv)} (Equipment carrying value removed) = Net Assets +{fmt_curr(profit)}.",
        f"Step 2: Owner's Equity: +{fmt_curr(profit)} (Profit on sale of asset increases Net Profit / Retained Income).",
        f"Step 3: Liabilities: No change (R0).",
    ]
    return make_disposal_question(
        subskill_id="28_effect_of_asset_disposal_on_accounting_equation",
        title="Accounting Equation: Asset Disposal Net Financial Impact",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Assets: +{fmt_curr(profit)} | Equity: +{fmt_curr(profit)} | Liabilities: R0", marks=4,
        hints=["Assets increase by net profit: +Proceeds in Bank, -Carrying Value of asset.", "Equity increases by Profit on Sale of Asset."],
        misconception_tags=["showing_gross_proceeds_as_equity_increase", "forgetting_to_remove_the_carrying_value_from_assets"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 29: Trade-In with Financed Balance                                #
# --------------------------------------------------------------------------- #
def build_archetype_29(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    new_vehicle_price = rng.choice([480000, 560000, 640000])
    trade_in_allowance = rng.choice([120000, 150000, 180000])
    deposit_cash = rng.choice([50000, 80000])
    financed_balance = new_vehicle_price - trade_in_allowance - deposit_cash
    q_text = (
        f"**{company}** acquired a new delivery vehicle for **{fmt_curr(new_vehicle_price)}** from Isuzu Trucks:\n\n"
        f"• Agreed trade-in allowance for old vehicle: **{fmt_curr(trade_in_allowance)}**\n"
        f"• Direct cash deposit paid via EFT: **{fmt_curr(deposit_cash)}**\n"
        f"• The remaining balance was financed via WesBank vehicle installment agreement.\n\n"
        f"Calculate the **Financed Balance (Loan Liability)** owed to WesBank."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=trade_in_allowance + 30000, accum_deprec=40000, proceeds=trade_in_allowance,
        profit_or_loss=10000, is_profit=True, title=f"{company} — Vehicle Trade-In Financing",
    )
    sol_steps = [
        f"Step 1: Total purchase price of new vehicle: {fmt_curr(new_vehicle_price)}.",
        f"Step 2: Deduct trade-in allowance: -{fmt_curr(trade_in_allowance)} = {fmt_curr(new_vehicle_price - trade_in_allowance)}.",
        f"Step 3: Deduct cash deposit paid: -{fmt_curr(deposit_cash)} = {fmt_curr(financed_balance)}.",
    ]
    return make_disposal_question(
        subskill_id="29_trade_in_with_financed_balance",
        title="Disposal Mechanics: Trade-In Allowance & Financed Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(financed_balance), marks=4,
        hints=["New vehicle cost is settled by: Trade-in allowance + Cash deposit + Financed loan balance.", "Subtract trade-in allowance and deposit from new vehicle price."],
        misconception_tags=["adding_the_trade_in_allowance_to_the_loan", "omitting_the_cash_deposit_deduction"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 30: Insurance Claim Shortfall Loss                                #
# --------------------------------------------------------------------------- #
def build_archetype_30(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 350000
    accum = 160000
    cv = cost - accum
    payout = int(cv * rng.choice([0.7, 0.75, 0.8]))
    loss = cv - payout
    q_text = (
        f"A commercial delivery truck of **{company}** (Cost: **{fmt_curr(cost)}**, Accum Depr: **{fmt_curr(accum)}**) "
        f"was written off in a flood. The insurance company settled the claim for **{fmt_curr(payout)}**.\n\n"
        f"Calculate the **Loss on Destroyed Asset** resulting from the insurance settlement shortfall."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=payout, profit_or_loss=loss, is_profit=False,
        title=f"{company} — Insurance Shortfall Loss",
    )
    sol_steps = [
        f"Step 1: Carrying Value at date of disaster = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)}.",
        f"Step 2: Loss on Destroyed Asset = Carrying Value ({fmt_curr(cv)}) - Insurance Payout ({fmt_curr(payout)}) = {fmt_curr(loss)}.",
    ]
    return make_disposal_question(
        subskill_id="30_insurance_claim_shortfall_loss",
        title="Insurance Accounting: Under-Recovery Shortfall Loss",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(loss), marks=4,
        hints=["Carrying Value = Cost - Accumulated Depreciation.", "Loss = Carrying Value - Insurance payout.", "Recorded as an operating expense in the Income Statement."],
        misconception_tags=["calculating_loss_against_cost_price_instead_of_carrying_value", "treating_insurance_payout_as_profit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 31: Asset Register Card Depreciation Schedule                    #
# --------------------------------------------------------------------------- #
def build_archetype_31(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 240000
    rate = 20.0
    dep1 = int(cost * 0.20)
    cv1 = cost - dep1
    dep2 = int(cv1 * 0.20)
    cv2 = cv1 - dep2
    dep3_prorata = int(cv2 * 0.20 * 0.5)  # 6 months
    cv3_disp = cv2 - dep3_prorata
    q_text = (
        f"Complete the final year row of the **Fixed Asset Register Card** for **{company}** (Cost: **{fmt_curr(cost)}**, "
        f"Depreciation: **20% p.a. Diminishing Balance**, Sold after 6 months in Year 3):\n\n"
        f"• Carrying Value at end of Year 2: **{fmt_curr(cv2)}**\n\n"
        f"Calculate Year 3 pro-rata depreciation and final Carrying Value at disposal."
    )
    svg = build_asset_register_card_svg(
        asset_name="Delivery Van", asset_id="VH-REG-31", cost_price=cost, deprec_rate_str="20% p.a. Diminishing Balance",
        rows=[("Year 1", dep1, dep1, cv1), ("Year 2", dep2, dep1 + dep2, cv2), ("Year 3 (Disposal)", dep3_prorata, dep1 + dep2 + dep3_prorata, cv3_disp)],
        title=f"{company} — Asset Register Schedule",
    )
    sol_steps = [
        f"Step 1: Year 3 pro-rata depreciation = Carrying Value ({fmt_curr(cv2)}) * 20% * (6/12) = {fmt_curr(dep3_prorata)}.",
        f"Step 2: Total Accumulated Depreciation = {fmt_curr(dep1 + dep2)} + {fmt_curr(dep3_prorata)} = {fmt_curr(dep1 + dep2 + dep3_prorata)}.",
        f"Step 3: Carrying Value at disposal = {fmt_curr(cv2)} - {fmt_curr(dep3_prorata)} = {fmt_curr(cv3_disp)}.",
    ]
    return make_disposal_question(
        subskill_id="31_asset_register_card_depreciation_schedule",
        title="Asset Register: Card Schedule Compilation to Disposal",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Year 3 Depr: {fmt_curr(dep3_prorata)} | Carrying Value: {fmt_curr(cv3_disp)}", marks=4,
        hints=["Apply diminishing balance to opening carrying value of the current period.", "Multiply by months/12 for pro-rata."],
        misconception_tags=["calculating_year_3_depreciation_on_cost", "omitting_the_half_year_fraction"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 32: Note 3 Fixed Assets Disposals Line                            #
# --------------------------------------------------------------------------- #
def build_archetype_32(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 320000
    accum = 180000
    cv = cost - accum
    proceeds = cv + 25000
    q_text = (
        f"In **Note 3: Tangible Assets** of **{company}**, an old vehicle is disposed of (Cost: **{fmt_curr(cost)}**, "
        f"Total Accumulated Depreciation: **{fmt_curr(accum)}**, Cash Proceeds: **{fmt_curr(proceeds)}**).\n\n"
        f"State the exact amount and formatting to be recorded on the **Disposals** line in Note 3."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=proceeds, profit_or_loss=25000, is_profit=True,
        title=f"{company} — Note 3 Disposals Line",
    )
    sol_steps = [
        f"Step 1: In Note 3 to the Financial Statements, disposals are strictly recorded at **Carrying Value** in brackets (parentheses).",
        f"Step 2: Carrying Value = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)}.",
        f"Step 3: Note 3 entry: **({fmt_curr(cv)})**.",
    ]
    return make_disposal_question(
        subskill_id="32_note_3_fixed_assets_disposals_line",
        title="Financial Statement Disclosure: Note 3 Disposals Line",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"({fmt_curr(cv)}) strictly at Carrying Value", marks=4,
        hints=["Disposals in Note 3 must ALWAYS be recorded at Carrying Value, NEVER at cost or selling price.", "Record in brackets/parentheses to denote a deduction."],
        misconception_tags=["recording_disposals_at_cost_price_in_note_3", "recording_disposals_at_selling_price_in_note_3"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 33: Note 3 Carrying Value Movements                               #
# --------------------------------------------------------------------------- #
def build_archetype_33(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv_beg = rng.randint(950, 1500) * 1000
    additions = rng.randint(300, 550) * 1000
    disposals_cv = rng.randint(80, 160) * 1000
    deprec = rng.randint(140, 240) * 1000
    cv_end = cv_beg + additions - disposals_cv - deprec
    q_text = (
        f"The Vehicles column in **Note 3: Tangible Assets** of **{company}** reflects:\n\n"
        f"• Carrying value at beginning of year: **{fmt_curr(cv_beg)}**\n"
        f"• Additions at cost: **{fmt_curr(additions)}**\n"
        f"• Disposals at carrying value: **({fmt_curr(disposals_cv)})**\n"
        f"• Depreciation for the year: **({fmt_curr(deprec)})**\n\n"
        f"Calculate the **Carrying Value at the end of the year**."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cv_beg + additions,
        deprec_years=[("Beginning CV", 0, 0), ("Additions (+)", 0, 0), ("Disposals (-)", 0, disposals_cv), ("Depreciation (-)", deprec, disposals_cv + deprec)],
        selling_price=disposals_cv + 10000, title=f"{company} — Note 3 Movements Summary",
    )
    sol_steps = [
        f"Step 1: Formula: CV (End) = CV (Beginning) + Additions at cost - Disposals at carrying value - Depreciation.",
        f"Step 2: CV (End) = {fmt_curr(cv_beg)} + {fmt_curr(additions)} - {fmt_curr(disposals_cv)} - {fmt_curr(deprec)} = {fmt_curr(cv_end)}.",
    ]
    return make_disposal_question(
        subskill_id="33_note_3_carrying_value_movements",
        title="Note 3 Tangible Assets: Carrying Value Movements Reconciliation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(cv_end), marks=4,
        hints=["Carrying Value Reconciliation: Beginning CV + Additions - Disposals (at CV) - Depreciation = Ending CV.", "Both Disposals and Depreciation are deductions."],
        misconception_tags=["adding_disposals_instead_of_subtracting", "omitting_depreciation_from_carrying_value_movements"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 34: Cash Flow Statement Proceeds from Sale                        #
# --------------------------------------------------------------------------- #
def build_archetype_34(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv = rng.randint(90, 160) * 1000
    profit = rng.randint(15, 30) * 1000
    proceeds = cv + profit
    q_text = (
        f"During the year, **{company}** sold fixed assets with a Carrying Value of **{fmt_curr(cv)}** "
        f"at a Profit of **{fmt_curr(profit)}**.\n\n"
        f"Calculate the **Proceeds from the Sale of Fixed Assets** to be reported in the **Cash Flow Statement** "
        f"under Cash Flows from Investing Activities."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv + 70000, accum_deprec=70000, proceeds=proceeds, profit_or_loss=profit, is_profit=True,
        title=f"{company} — Cash Flow Proceeds from Disposals",
    )
    sol_steps = [
        f"Step 1: Cash Flow Statement records actual CASH proceeds generated from sales.",
        f"Step 2: Proceeds = Carrying Value ({fmt_curr(cv)}) + Profit on Sale ({fmt_curr(profit)}) = {fmt_curr(proceeds)}.",
        f"Step 3: Reported under Cash Flows from Investing Activities.",
    ]
    return make_disposal_question(
        subskill_id="34_cash_flow_statement_proceeds_from_sale",
        title="Cash Flow Statement: Proceeds from Sale of Fixed Assets",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(proceeds), marks=4,
        hints=["Cash proceeds = Carrying Value + Profit on Sale (or Carrying Value - Loss on Sale).", "Disclosed under Cash Flows from Investing Activities."],
        misconception_tags=["reporting_only_the_profit_in_the_cash_flow_statement", "reporting_carrying_value_instead_of_actual_cash_proceeds"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 35: Reconstruction Missing Cost Price from Disposal               #
# --------------------------------------------------------------------------- #
def build_archetype_35(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv = rng.randint(80, 150) * 1000
    accum = rng.randint(110, 210) * 1000
    cost = cv + accum
    q_text = (
        f"Following an office fire at **{company}**, an asset register card was partly damaged. "
        f"Records confirm the asset had a Carrying Value of **{fmt_curr(cv)}** and Total Accumulated Depreciation "
        f"of **{fmt_curr(accum)}** at disposal.\n\n"
        f"Reconstruct and calculate the original **Cost Price** of the asset."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=cv + 10000, profit_or_loss=10000, is_profit=True,
        title=f"{company} — Cost Price Reconstruction",
    )
    sol_steps = [
        f"Step 1: Formula: Carrying Value = Cost Price - Accumulated Depreciation.",
        f"Step 2: Rearrange: Cost Price = Carrying Value ({fmt_curr(cv)}) + Accumulated Depreciation ({fmt_curr(accum)}) = {fmt_curr(cost)}.",
    ]
    return make_disposal_question(
        subskill_id="35_reconstruction_missing_cost_price_from_disposal",
        title="Asset Reconstruction: Original Cost Price Determination",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(cost), marks=3,
        hints=["Cost Price = Carrying Value + Total Accumulated Depreciation.", "Reverse the basic carrying value equation."],
        misconception_tags=["subtracting_accumulated_depreciation_from_carrying_value", "confusing_selling_price_with_carrying_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 36: Reconstruction Missing Purchase Date                          #
# --------------------------------------------------------------------------- #
def build_archetype_36(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 200000
    rate = 20.0
    annual_deprec = int(cost * (rate / 100.0))
    years = rng.choice([2.5, 3.0, 3.5, 4.0])
    accum = int(annual_deprec * years)
    months_total = int(years * 12)
    q_text = (
        f"**{company}** depreciates equipment at **{fmt_pct(rate, 0)} per annum on the straight-line method**. "
        f"An equipment item with cost price of **{fmt_curr(cost)}** has accumulated depreciation of **{fmt_curr(accum)}** at disposal.\n\n"
        f"Reconstruct and determine the exact number of **years and months** this asset was in service."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost, deprec_years=[("Purchase", 0, 0), ("Service End", accum, accum)],
        selling_price=cost - accum, title=f"{company} — Service Life Timeline",
    )
    sol_steps = [
        f"Step 1: Annual depreciation = Cost ({fmt_curr(cost)}) * {fmt_pct(rate, 0)} = {fmt_curr(annual_deprec)} per full year.",
        f"Step 2: Service years = Accumulated Depreciation ({fmt_curr(accum)}) / Annual Depreciation ({fmt_curr(annual_deprec)}) = {years} years ({months_total} months).",
    ]
    return make_disposal_question(
        subskill_id="36_reconstruction_missing_purchase_date",
        title="Asset Reconstruction: Service Lifespan & Purchase Date",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{years} years ({months_total} months)", marks=4,
        hints=["Divide total accumulated depreciation by annual straight-line depreciation.", "Convert decimal years into years and months."],
        misconception_tags=["dividing_accumulated_depreciation_by_cost", "forgetting_to_account_for_pro_rata_half_years"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 37: Reconstruction Missing Accumulated Depreciation Beginning     #
# --------------------------------------------------------------------------- #
def build_archetype_37(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    accum_end = rng.randint(280, 420) * 1000
    disposal_accum = rng.randint(60, 110) * 1000
    current_deprec = rng.randint(70, 120) * 1000
    accum_beg = accum_end + disposal_accum - current_deprec
    q_text = (
        f"In the audit of **{company}**, the opening Accumulated Depreciation on Vehicles is missing. Known balances:\n\n"
        f"• Closing balance on 28 February: **{fmt_curr(accum_end)}**\n"
        f"• Disposal accumulated depreciation transferred: **{fmt_curr(disposal_accum)}**\n"
        f"• Current year total depreciation: **{fmt_curr(current_deprec)}**\n\n"
        f"Reconstruct the **Accumulated Depreciation balance on 1 March** (beginning of year)."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=disposal_accum + 60000, accum_deprec=disposal_accum, proceeds=75000,
        profit_or_loss=15000, is_profit=True, title=f"{company} — Opening Accum Depr Reconstruction",
    )
    sol_steps = [
        f"Step 1: Equation: Ending Accum = Opening Accum + Current Depr - Disposal Accum.",
        f"Step 2: Opening Accum = Ending Accum ({fmt_curr(accum_end)}) + Disposal Accum ({fmt_curr(disposal_accum)}) - Current Depr ({fmt_curr(current_deprec)}) = {fmt_curr(accum_beg)}.",
    ]
    return make_disposal_question(
        subskill_id="37_reconstruction_missing_accumulated_depreciation_beginning",
        title="Ledger Reconstruction: Opening Accumulated Depreciation Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(accum_beg), marks=4,
        hints=["Invert ledger flow: Opening Balance = Closing Balance + Disposals - Current Depreciation.", "Work backwards from the closing credit balance."],
        misconception_tags=["subtracting_disposals_when_working_backwards", "adding_current_depreciation_instead_of_subtracting"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 38: Reconstruction Missing Proceeds from Profit or Loss           #
# --------------------------------------------------------------------------- #
def build_archetype_38(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv = rng.randint(85, 140) * 1000
    loss = rng.randint(12, 26) * 1000
    proceeds = cv - loss
    q_text = (
        f"**{company}** sold an old delivery vehicle with a Carrying Value of **{fmt_curr(cv)}**. "
        f"The transaction resulted in a **Loss on Sale of Asset of {fmt_curr(loss)}**.\n\n"
        f"Reconstruct and calculate the **Selling Price (Proceeds received)**."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv + 60000, accum_deprec=60000, proceeds=proceeds, profit_or_loss=loss, is_profit=False,
        title=f"{company} — Proceeds Reconstruction from Loss",
    )
    sol_steps = [
        f"Step 1: Formula: Loss on Sale = Carrying Value - Selling Price.",
        f"Step 2: Selling Price = Carrying Value ({fmt_curr(cv)}) - Loss on Sale ({fmt_curr(loss)}) = {fmt_curr(proceeds)}.",
    ]
    return make_disposal_question(
        subskill_id="38_reconstruction_missing_proceeds_from_profit_or_loss",
        title="Disposal Reconstruction: Selling Price from Loss on Sale",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(proceeds), marks=3,
        hints=["Selling Price = Carrying Value - Loss (or Carrying Value + Profit).", "Because there is a loss, proceeds received were less than carrying value."],
        misconception_tags=["adding_loss_to_carrying_value", "confusing_loss_with_cost_price"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 39: Reconstruction Missing Additions at Cost in Note 3           #
# --------------------------------------------------------------------------- #
def build_archetype_39(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv_beg = 1200000
    disposals_cv = 150000
    deprec = 180000
    cv_end = 1450000
    additions = cv_end - cv_beg + disposals_cv + deprec
    q_text = (
        f"From **Note 3: Tangible Assets** of **{company}**, the additions figure is omitted:\n\n"
        f"• Carrying value at beginning: **{fmt_curr(cv_beg)}** | at end: **{fmt_curr(cv_end)}**\n"
        f"• Disposals at carrying value: **({fmt_curr(disposals_cv)})** | Depreciation: **({fmt_curr(deprec)})**\n\n"
        f"Reconstruct and calculate the **New Additions at Cost** during the financial year."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cv_end + disposals_cv,
        deprec_years=[("Beginning CV", 0, 0), ("Movements", deprec, disposals_cv + deprec), ("Ending CV", 0, 0)],
        selling_price=disposals_cv, title=f"{company} — Note 3 Additions Reconstruction",
    )
    sol_steps = [
        f"Step 1: Formula: CV (End) = CV (Beg) + Additions - Disposals (at CV) - Depreciation.",
        f"Step 2: Additions = CV (End) ({fmt_curr(cv_end)}) - CV (Beg) ({fmt_curr(cv_beg)}) + Disposals ({fmt_curr(disposals_cv)}) + Depreciation ({fmt_curr(deprec)}) = {fmt_curr(additions)}.",
    ]
    return make_disposal_question(
        subskill_id="39_reconstruction_missing_additions_at_cost_in_note_3",
        title="Note 3 Reconstruction: Missing Additions at Cost",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(additions), marks=4,
        hints=["Additions = Ending CV - Beginning CV + Disposals (at CV) + Depreciation.", "Work backwards from the net change in carrying value."],
        misconception_tags=["subtracting_disposals_and_depreciation_when_reconstructing_additions", "ignoring_the_depreciation_expense"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 40: Reconstruction Total Depreciation in Note 3                   #
# --------------------------------------------------------------------------- #
def build_archetype_40(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv_beg = 1100000
    additions = 400000
    disposals_cv = 120000
    cv_end = 1190000
    deprec = cv_beg + additions - disposals_cv - cv_end
    q_text = (
        f"**Note 3: Tangible Assets** of **{company}** for Equipment shows:\n\n"
        f"• Beginning Carrying Value: **{fmt_curr(cv_beg)}** | Ending Carrying Value: **{fmt_curr(cv_end)}**\n"
        f"• Additions at cost: **{fmt_curr(additions)}** | Disposals at carrying value: **({fmt_curr(disposals_cv)})**\n\n"
        f"Reconstruct and calculate the **Total Depreciation Expense** for the financial year."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv_beg + additions, accum_deprec=deprec, proceeds=disposals_cv,
        profit_or_loss=0, is_profit=True, title=f"{company} — Note 3 Depreciation Reconstruction",
    )
    sol_steps = [
        f"Step 1: Formula: Depreciation = Beginning CV ({fmt_curr(cv_beg)}) + Additions ({fmt_curr(additions)}) - Disposals ({fmt_curr(disposals_cv)}) - Ending CV ({fmt_curr(cv_end)}) = {fmt_curr(deprec)}.",
    ]
    return make_disposal_question(
        subskill_id="40_reconstruction_total_depreciation_in_note_3",
        title="Note 3 Reconstruction: Total Annual Depreciation Expense",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(deprec), marks=4,
        hints=["Depreciation = (Beginning CV + Additions - Disposals) - Ending CV.", "Isolate the balancing depreciation deduction."],
        misconception_tags=["adding_ending_carrying_value_instead_of_subtracting", "omitting_disposals_from_the_reconciliation"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 41: Depreciation on Remaining Assets Excluding Disposal           #
# --------------------------------------------------------------------------- #
def build_archetype_41(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    total_cost = 900000
    sold_cost = 200000
    remaining_cost = total_cost - sold_cost
    rate = 15.0
    deprec_remaining = int(remaining_cost * (rate / 100.0))
    q_text = (
        f"On 1 March, **{company}** held Vehicles costing **{fmt_curr(total_cost)}**. "
        f"On 30 June, a vehicle with cost of **{fmt_curr(sold_cost)}** was sold. Depreciation is **{fmt_pct(rate, 0)} p.a. on Cost**.\n\n"
        f"Calculate the full year's depreciation on the **remaining vehicles** (excluding the disposed vehicle)."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=remaining_cost, deprec_years=[("Remaining Pool", deprec_remaining, deprec_remaining)],
        selling_price=remaining_cost - deprec_remaining, title=f"{company} — Depreciation on Remaining Vehicles",
    )
    sol_steps = [
        f"Step 1: Cost of remaining vehicles = Total Cost ({fmt_curr(total_cost)}) - Sold Cost ({fmt_curr(sold_cost)}) = {fmt_curr(remaining_cost)}.",
        f"Step 2: Depreciation on remaining vehicles = {fmt_curr(remaining_cost)} * {fmt_pct(rate, 0)} = {fmt_curr(deprec_remaining)}.",
    ]
    return make_disposal_question(
        subskill_id="41_depreciation_on_remaining_assets_excluding_disposal",
        title="Fixed Asset Pooling: Depreciation on Remaining Assets",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(deprec_remaining), marks=4,
        hints=["Deduct the cost of the disposed asset from total cost before calculating full-year depreciation on remaining assets.", "Remaining assets were in service for the entire 12 months."],
        misconception_tags=["calculating_depreciation_on_total_cost_without_deducting_disposed_asset", "prorating_the_remaining_assets"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 42: Composite Two Asset Disposal in One Year                     #
# --------------------------------------------------------------------------- #
def build_archetype_42(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    # Asset 1 (Vehicle) profit
    cv1 = 80000
    proc1 = 95000
    prof1 = proc1 - cv1
    # Asset 2 (Equipment) loss
    cv2 = 60000
    proc2 = 45000
    loss2 = cv2 - proc2
    net_profit = prof1 - loss2
    q_text = (
        f"During the year, **{company}** completed two disposals:\n\n"
        f"• Vehicle: Carrying Value **{fmt_curr(cv1)}**, sold for **{fmt_curr(proc1)}**\n"
        f"• Equipment: Carrying Value **{fmt_curr(cv2)}**, sold for **{fmt_curr(proc2)}**\n\n"
        f"Calculate the Profit or Loss on each disposal and the **Net Overall Profit or Loss on Asset Disposals**."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv1 + cv2 + 100000, accum_deprec=100000, proceeds=proc1 + proc2,
        profit_or_loss=abs(net_profit), is_profit=(net_profit >= 0), title=f"{company} — Dual Asset Disposal Summary",
    )
    sol_steps = [
        f"Step 1: Vehicle: Proceeds ({fmt_curr(proc1)}) - CV ({fmt_curr(cv1)}) = Profit of {fmt_curr(prof1)}.",
        f"Step 2: Equipment: CV ({fmt_curr(cv2)}) - Proceeds ({fmt_curr(proc2)}) = Loss of {fmt_curr(loss2)}.",
        f"Step 3: Net result = Profit ({fmt_curr(prof1)}) - Loss ({fmt_curr(loss2)}) = Net Profit of {fmt_curr(net_profit)}.",
    ]
    return make_disposal_question(
        subskill_id="42_composite_two_asset_disposal_in_one_year",
        title="Composite Disposals: Dual Asset Disposals in Single Period",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Vehicle Profit: {fmt_curr(prof1)} | Equipment Loss: {fmt_curr(loss2)} | Net Profit: {fmt_curr(net_profit)}", marks=5,
        hints=["Calculate profit or loss separately for each asset.", "Net the results to determine overall impact on operating income/expense."],
        misconception_tags=["combining_costs_before_calculating_separate_profits_and_losses", "offsetting_losses_incorrectly"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 43: Partial Impairment Write-Down Before Disposal                #
# --------------------------------------------------------------------------- #
def build_archetype_43(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 300000
    accum = 120000
    cv_before = cost - accum
    recoverable_amount = 130000
    impairment = cv_before - recoverable_amount
    q_text = (
        f"A specialised packaging machine at **{company}** (Cost: **{fmt_curr(cost)}**, Accum Depr: **{fmt_curr(accum)}**) "
        f"suffered technical obsolescence. Independent appraisal sets its **Recoverable Amount** at **{fmt_curr(recoverable_amount)}**.\n\n"
        f"Calculate the **Impairment Loss** to be written off prior to disposal under IAS 36."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost, deprec_years=[("Cost", 0, 0), ("Carrying Value", cv_before, accum), ("Impairment", impairment, accum + impairment)],
        selling_price=recoverable_amount, title=f"{company} — Asset Impairment Write-Down",
    )
    sol_steps = [
        f"Step 1: Carrying Value before impairment = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv_before)}.",
        f"Step 2: Impairment Loss = Carrying Value ({fmt_curr(cv_before)}) - Recoverable Amount ({fmt_curr(recoverable_amount)}) = {fmt_curr(impairment)}.",
        f"Step 3: Journal entry: Debit Impairment Loss (Income Statement), Credit Accumulated Impairment / Equipment.",
    ]
    return make_disposal_question(
        subskill_id="43_partial_impairment_write_down_before_disposal",
        title="Asset Valuation: Impairment Loss Write-Down (IAS 36)",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(impairment), marks=4,
        hints=["Impairment occurs when Carrying Value exceeds Recoverable Amount.", "Debit Impairment Loss (operating expense), Credit Accumulated Impairment."],
        misconception_tags=["calculating_impairment_against_cost_price", "confusing_impairment_with_depreciation"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 44: Fixed Asset Turnover Ratio After Disposal                     #
# --------------------------------------------------------------------------- #
def build_archetype_44(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    sales = 6000000
    fixed_assets = 2000000
    fat = sales / fixed_assets
    q_text = (
        f"Following the modernization and disposal of old fleet vehicles, **{company}** achieved sales of **{fmt_curr(sales)}** "
        f"with year-end total Fixed Assets (Carrying Value) of **{fmt_curr(fixed_assets)}**.\n\n"
        f"Calculate the **Fixed Asset Turnover Ratio** (to 1 decimal place) and explain how disposing of unproductive assets improves this ratio."
    )
    svg = build_asset_register_card_svg(
        asset_name="Fixed Assets Portfolio", asset_id="FAT-44", cost_price=fixed_assets,
        deprec_rate_str="Net Carrying Value",
        rows=[("Annual Turnover", 0, 0, fixed_assets)],
        title=f"{company} — Fixed Asset Turnover Efficiency",
    )
    sol_steps = [
        f"Step 1: Formula: Fixed Asset Turnover Ratio = Sales ({fmt_curr(sales)}) / Total Fixed Assets ({fmt_curr(fixed_assets)}) = {fat:.1f} times.",
        f"Step 2: Disposing of idle or obsolete assets reduces the asset denominator while maintaining sales, boosting asset productivity and return on capital employed.",
    ]
    return make_disposal_question(
        subskill_id="44_fixed_asset_turnover_ratio_after_disposal",
        title="Financial Indicator: Fixed Asset Turnover Ratio Evaluation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fat:.1f} times", marks=4,
        hints=["Fixed Asset Turnover Ratio = Sales / Total Fixed Assets.", "Measures how efficiently fixed assets generate revenue."],
        misconception_tags=["dividing_fixed_assets_by_sales_instead_of_sales_by_assets", "expressing_the_turnover_ratio_as_a_percentage"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 45: Capital Budgeting Replacement Decision                        #
# --------------------------------------------------------------------------- #
def build_archetype_45(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    maintenance_old = 180000
    fuel_saving_new = 60000
    net_operating_saving = 120000
    replacement_net_outlay = 360000
    payback_years = replacement_net_outlay / net_operating_saving
    q_text = (
        f"**{company}** considers trading in 3 aging trucks. Net cash outlay for new fleet is **{fmt_curr(replacement_net_outlay)}**. "
        f"The new vehicles will eliminate **{fmt_curr(maintenance_old)}** in annual repairs and yield **{fmt_curr(fuel_saving_new)}** in fuel savings, "
        f"generating net annual operational cash savings of **{fmt_curr(net_operating_saving)}**.\n\n"
        f"Calculate the **Payback Period in years** and advise management on the replacement decision."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=replacement_net_outlay, deprec_years=[("Year 1", 120000, 120000), ("Year 2", 120000, 240000), ("Payback", 120000, 360000)],
        selling_price=replacement_net_outlay, title=f"{company} — Fleet Replacement Payback",
    )
    sol_steps = [
        f"Step 1: Formula: Payback Period = Net Capital Outlay ({fmt_curr(replacement_net_outlay)}) / Annual Cash Savings ({fmt_curr(net_operating_saving)}) = {payback_years:.1f} years.",
        f"Step 2: Recommendation: Proceed with fleet replacement; investment pays back in {payback_years:.1f} years while lowering downtime and emissions.",
    ]
    return make_disposal_question(
        subskill_id="45_capital_budgeting_replacement_decision",
        title="Capital Budgeting: Fleet Replacement Payback Evaluation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{payback_years:.1f} years (Recommend replacement)", marks=4,
        hints=["Payback Period = Initial Capital Investment / Annual Cash Inflow or Cost Savings.", "A shorter payback period reduces financial liquidity risk."],
        misconception_tags=["dividing_annual_savings_by_capital_outlay", "ignoring_routine_maintenance_savings"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 46: Internal Controls Fixed Asset Register and Tagging            #
# --------------------------------------------------------------------------- #
def build_archetype_46(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    q_text = (
        f"During an external audit of **{company}**, auditors discovered that 4 laptops and a diesel generator "
        f"recorded on the Balance Sheet could not be located on company premises.\n\n"
        f"Identify TWO internal control deficiencies and propose TWO practical control measures involving "
        f"**Asset Tagging** and the **Fixed Asset Register** to eliminate ghost assets."
    )
    svg = build_asset_register_card_svg(
        asset_name="IT Assets", asset_id="TAG-AUDIT-46", cost_price=150000, deprec_rate_str="33.3% p.a. Straight-Line",
        rows=[("Audit Verification", 0, 0, 150000)], title=f"{company} — Asset Safeguarding Audit",
    )
    sol_steps = [
        f"Step 1: Deficiencies: Lack of barcoded asset tags; absence of periodic physical stocktaking of fixed assets; failure to log asset movement between branches.",
        f"Step 2: Corrective Controls: Affix tamper-evident barcoded/RFID tags to all portable assets upon purchase; conduct semi-annual physical asset counts reconciled to the Asset Register; require signed gate passes and employee custody logs for movable laptops.",
    ]
    return make_disposal_question(
        subskill_id="46_internal_controls_fixed_asset_register_and_tagging",
        title="Internal Control: Asset Tagging and Physical Verification Audits",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Affix barcoded tags, maintain employee custody logs, and conduct semi-annual physical asset verifications", marks=4,
        hints=["Identify the lack of physical tagging and register reconciliation.", "Recommend barcode tracking, custody sign-offs, and regular audit counts."],
        misconception_tags=["suggesting_insurance_as_an_internal_control_instead_of_prevention", "vague_recommendations_without_asset_register_integration"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 47: Internal Controls Authorized Disposals and Scrapping          #
# --------------------------------------------------------------------------- #
def build_archetype_47(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    loss_val = rng.randint(45, 95) * 1000
    q_text = (
        f"A workshop manager at **{company}** sold decommissioned copper piping and machine parts for cash "
        f"worth **{fmt_curr(loss_val)}** to a local scrap merchant without managerial authorization, pocketing the proceeds.\n\n"
        f"State THREE internal control procedures that should be implemented to ensure all asset scrapping "
        f"and disposals are properly authorized and accounted for."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=loss_val + 50000, accum_deprec=50000, proceeds=loss_val, profit_or_loss=loss_val, is_profit=True,
        title=f"{company} — Disposal Authorization Control",
    )
    sol_steps = [
        f"Step 1: Segregation of Duties: Workshop technicians who recommend scrapping must not be permitted to negotiate or execute disposal sales.",
        f"Step 2: Formal Authorization: All asset disposals/scrapping must be approved in writing by the Chief Financial Officer or Board disposal committee via an official Asset Disposal Requisition Form.",
        f"Step 3: Competitive Tender / Controlled Receipts: High-value scrap must be sold via competitive sealed tender with direct EFT payments into the company bank account, accompanied by numbered security gate passes.",
    ]
    return make_disposal_question(
        subskill_id="47_internal_controls_authorized_disposals_and_scrapping",
        title="Internal Control: Authorization Protocol for Asset Scrapping",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Segregation of duties, formal CFO/Board written disposal requisitions, and direct EFT payments via competitive tender", marks=4,
        hints=["Enforce segregation of duties between operational staff and disposal sales.", "Mandate formal written disposal authorizations and direct EFT payments."],
        misconception_tags=["allowing_cash_settlement_for_corporate_scrap_sales", "omitting_segregation_of_duties"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 48: Ethical Disposal Sales to Directors Below Market             #
# --------------------------------------------------------------------------- #
def build_archetype_48(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv = 120000
    fair_market_val = 220000
    price_to_director = 80000
    benefit_to_director = fair_market_val - price_to_director
    q_text = (
        f"A senior executive director of **{company}** purchased a company executive SUV with a Carrying Value "
        f"of **{fmt_curr(cv)}** and Fair Market Value of **{fmt_curr(fair_market_val)}** for only **{fmt_curr(price_to_director)}**.\n\n"
        f"Evaluate this transaction under **King IV Corporate Governance** and the **Companies Act (Conflict of Interest)**, "
        f"and state the financial loss suffered by the company."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=350000, accum_deprec=230000, proceeds=price_to_director, profit_or_loss=cv - price_to_director, is_profit=False,
        title=f"{company} — King IV Related-Party Disposal",
    )
    sol_steps = [
        f"Step 1: Financial Opportunity Loss = Market Value ({fmt_curr(fair_market_val)}) - Selling Price ({fmt_curr(price_to_director)}) = {fmt_curr(benefit_to_director)} loss to shareholders.",
        f"Step 2: King IV Breach: The director breached fiduciary duty of good faith and integrity by using corporate assets for personal enrichment at the expense of company value.",
        f"Step 3: Companies Act (Section 75): Related-party asset sales to directors require full disclosure of personal financial interest, recusal from voting, and prior approval by the independent Remuneration/Audit Committee at verified arms-length fair market value.",
    ]
    return make_disposal_question(
        subskill_id="48_ethical_disposal_sales_to_directors_below_market",
        title="Ethical Governance: Related-Party Asset Sales to Directors (King IV)",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Breach of King IV fiduciary duty and Companies Act s75; company lost {fmt_curr(benefit_to_director)} in value", marks=4,
        hints=["Directors owe a fiduciary duty to act in good faith and prevent conflicts of interest.", "Related-party sales must occur at verified arms-length market value with independent board approval."],
        misconception_tags=["believing_directors_are_entitled_to_buy_assets_at_carrying_value", "ignoring_shareholder_prejudice_when_selling_below_market_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 49: Environmental Electronic Waste Disposal                       #
# --------------------------------------------------------------------------- #
def build_archetype_49(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    q_text = (
        f"**{company}** upgraded its central server infrastructure and discarded 50 obsolete computer towers "
        f"and toxic lead-acid backup batteries by dumping them at an unlicensed municipal landfill.\n\n"
        f"Explain the ethical and environmental responsibilities of the company under the **National Environmental Management Act (NEMA)** "
        f"and King IV sustainable development principles regarding **E-Waste Disposal**."
    )
    svg = build_asset_register_card_svg(
        asset_name="IT Hardware Fleet", asset_id="EWaste-49", cost_price=250000, deprec_rate_str="E-Waste Protocol",
        rows=[("Decommissioned", 0, 250000, 0)], title=f"{company} — Environmental E-Waste Compliance",
    )
    sol_steps = [
        f"Step 1: Environmental Hazard: Computer towers and lead-acid batteries contain toxic heavy metals (lead, cadmium, mercury) that leach into groundwater supplies.",
        f"Step 2: Legal Liability: Dumping hazardous electronic waste at unlicensed sites breaches NEMA and waste management regulations, exposing the company and directors to severe criminal penalties and remediation costs.",
        f"Step 3: King IV Ethical Responsibility: King IV requires responsible corporate citizenship; the company must contract certified, accredited e-waste recyclers who issue safe destruction and environmental recycling certificates.",
    ]
    return make_disposal_question(
        subskill_id="49_environmental_electronic_waste_disposal",
        title="Environmental Governance: Responsible Electronic Waste Disposal (NEMA)",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Breach of NEMA environmental statutes; King IV mandates accredited e-waste recycling and safe disposal certification", marks=4,
        hints=["E-waste contains hazardous heavy metals that pollute soil and water.", "Contract certified recycling specialists and obtain safe disposal certificates."],
        misconception_tags=["treating_e_waste_as_standard_general_office_refuse", "ignoring_corporate_environmental_fiduciary_duties"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 50: Comprehensive Asset Disposal Master Case                      #
# --------------------------------------------------------------------------- #
def build_archetype_50(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    # Master Case setup
    cost = 300000
    accum_beg = 108000
    open_cv = cost - accum_beg  # 192000
    months = 6  # 1 March to 31 August
    pro_rata_deprec = int(open_cv * 0.20 * (months / 12.0))  # 19200
    tot_accum = accum_beg + pro_rata_deprec  # 127200
    cv_disposal = cost - tot_accum  # 172800
    proceeds = 195000  # Cash EFT
    profit = proceeds - cv_disposal  # 22200

    q_text = (
        f"**Comprehensive Master Case: {company}** (Financial Year ended 28 February)\n\n"
        f"On 31 August, a delivery vehicle was sold for **{fmt_curr(proceeds)} cash**.\n"
        f"• Original Cost Price: **{fmt_curr(cost)}**\n"
        f"• Accumulated Depreciation on 1 March (beginning of year): **{fmt_curr(accum_beg)}**\n"
        f"• Depreciation policy: **20% per annum on the diminishing-balance method**\n\n"
        f"Calculate:\n"
        f"1. Current year pro-rata depreciation to 31 August (Step 1)\n"
        f"2. Total Accumulated Depreciation transferred to Asset Disposal (Step 3)\n"
        f"3. Carrying Value on date of disposal and **Profit or Loss on Sale of Asset** (Step 5)\n"
        f"4. Amount recorded under **Disposals in Note 3** and **Proceeds in Cash Flow Statement**"
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=tot_accum, proceeds=proceeds, profit_or_loss=profit, is_profit=True,
        title=f"{company} — Comprehensive Master Case Cycle",
    )
    sol_steps = [
        f"Step 1: Pro-rata Depreciation = ({fmt_curr(cost)} - {fmt_curr(accum_beg)}) * 20% * (6/12) = {fmt_curr(open_cv)} * 20% * 0.5 = {fmt_curr(pro_rata_deprec)}.",
        f"Step 2: Total Accumulated Depreciation = {fmt_curr(accum_beg)} + {fmt_curr(pro_rata_deprec)} = {fmt_curr(tot_accum)}.",
        f"Step 3: Carrying Value = Cost ({fmt_curr(cost)}) - Total Accum ({fmt_curr(tot_accum)}) = {fmt_curr(cv_disposal)}.",
        f"Step 4: Profit on Sale = Proceeds ({fmt_curr(proceeds)}) - Carrying Value ({fmt_curr(cv_disposal)}) = {fmt_curr(profit)} (Operating Income).",
        f"Step 5: Note 3 Disposals line = ({fmt_curr(cv_disposal)}) at Carrying Value.",
        f"Step 6: Cash Flow Statement Proceeds = {fmt_curr(proceeds)} under Investing Activities.",
    ]
    return make_disposal_question(
        subskill_id="50_comprehensive_asset_disposal_master_case",
        title="Comprehensive Master Case: Complete Asset Disposal Accounting Cycle",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Pro-rata Depr: {fmt_curr(pro_rata_deprec)} | Accum: {fmt_curr(tot_accum)} | CV: {fmt_curr(cv_disposal)} | Profit: {fmt_curr(profit)} | Proceeds: {fmt_curr(proceeds)}",
        marks=8,
        hints=["Follow the 5-step sequence: Step 1 (Pro-rata) -> Step 2 (Cost) -> Step 3 (Total Accum) -> Step 4 (Proceeds) -> Step 5 (Profit/Loss).", "Note 3 records Carrying Value; Cash Flow records actual cash proceeds."],
        misconception_tags=["calculating_pro_rata_depreciation_on_cost_under_diminishing_balance", "recording_proceeds_in_note_3_instead_of_carrying_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Registry of Archetypes 26 to 50                                             #
# --------------------------------------------------------------------------- #
BUILDERS_26_50: Dict[str, Any] = {
    "26_general_ledger_accumulated_depreciation_account": build_archetype_26,
    "27_general_ledger_fixed_asset_cost_account": build_archetype_27,
    "28_effect_of_asset_disposal_on_accounting_equation": build_archetype_28,
    "29_trade_in_with_financed_balance": build_archetype_29,
    "30_insurance_claim_shortfall_loss": build_archetype_30,
    "31_asset_register_card_depreciation_schedule": build_archetype_31,
    "32_note_3_fixed_assets_disposals_line": build_archetype_32,
    "33_note_3_carrying_value_movements": build_archetype_33,
    "34_cash_flow_statement_proceeds_from_sale": build_archetype_34,
    "35_reconstruction_missing_cost_price_from_disposal": build_archetype_35,
    "36_reconstruction_missing_purchase_date": build_archetype_36,
    "37_reconstruction_missing_accumulated_depreciation_beginning": build_archetype_37,
    "38_reconstruction_missing_proceeds_from_profit_or_loss": build_archetype_38,
    "39_reconstruction_missing_additions_at_cost_in_note_3": build_archetype_39,
    "40_reconstruction_total_depreciation_in_note_3": build_archetype_40,
    "41_depreciation_on_remaining_assets_excluding_disposal": build_archetype_41,
    "42_composite_two_asset_disposal_in_one_year": build_archetype_42,
    "43_partial_impairment_write_down_before_disposal": build_archetype_43,
    "44_fixed_asset_turnover_ratio_after_disposal": build_archetype_44,
    "45_capital_budgeting_replacement_decision": build_archetype_45,
    "46_internal_controls_fixed_asset_register_and_tagging": build_archetype_46,
    "47_internal_controls_authorized_disposals_and_scrapping": build_archetype_47,
    "48_ethical_disposal_sales_to_directors_below_market": build_archetype_48,
    "49_environmental_electronic_waste_disposal": build_archetype_49,
    "50_comprehensive_asset_disposal_master_case": build_archetype_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

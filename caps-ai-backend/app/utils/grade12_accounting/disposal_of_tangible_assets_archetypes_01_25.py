"""Grade 12 Accounting Term 4 Topic 16: Disposal of Tangible Assets.
Archetypes 01 to 25.

Covers:
- Asset Valuation & Up-to-Date Depreciation Mechanics (01–15)
- The 5-Step Asset Disposal Account Procedure & Disposal Considerations (16–25)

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
# Archetype 01: Asset Cost Price Components                                   #
# --------------------------------------------------------------------------- #
def build_archetype_01(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    invoice_price = rng.randint(320, 580) * 1000
    delivery_freight = rng.randint(12, 28) * 1000
    installation_customs = rng.randint(15, 35) * 1000
    registration_licence = rng.randint(4, 9) * 1000
    insurance_premium = rng.randint(18, 36) * 1000  # Operating expense, NOT cost
    maintenance_contract = rng.randint(20, 40) * 1000  # Operating expense, NOT cost

    capitalised_cost = invoice_price + delivery_freight + installation_customs + registration_licence

    q_text = (
        f"**{company}** acquired a heavy-duty delivery vehicle for distribution operations:\n\n"
        f"• Supplier vehicle invoice price: **{fmt_curr(invoice_price)}**\n"
        f"• Delivery freight & transit transit costs: **{fmt_curr(delivery_freight)}**\n"
        f"• Fitting customized refrigeration unit (installation): **{fmt_curr(installation_customs)}**\n"
        f"• Official vehicle roadworthy & initial registration: **{fmt_curr(registration_licence)}**\n"
        f"• Annual vehicle comprehensive insurance premium: **{fmt_curr(insurance_premium)}**\n"
        f"• 2-year routine service and maintenance contract: **{fmt_curr(maintenance_contract)}**\n\n"
        f"Calculate the **Total Capitalised Cost Price** of the vehicle to be debited to the Vehicles account."
    )
    svg = build_asset_register_card_svg(
        asset_name="Delivery Truck", asset_id="REG-VH-01", cost_price=capitalised_cost,
        deprec_rate_str="20% p.a. Diminishing Balance",
        rows=[("Acquisition Date", 0, 0, capitalised_cost)],
        title=f"{company} — Asset Acquisition Cost",
    )
    sol_steps = [
        f"Step 1: Identify capital expenditure costs required to bring asset to operating condition: Invoice ({fmt_curr(invoice_price)}) + Delivery ({fmt_curr(delivery_freight)}) + Fitting/Installation ({fmt_curr(installation_customs)}) + Initial Registration ({fmt_curr(registration_licence)}) = {fmt_curr(capitalised_cost)}.",
        f"Step 2: Exclude annual insurance ({fmt_curr(insurance_premium)}) and routine maintenance ({fmt_curr(maintenance_contract)}) as they are recurrent operating period expenses.",
    ]
    return make_disposal_question(
        subskill_id="01_asset_cost_price_components",
        title="Asset Valuation: Capitalised Cost Price Determination",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(capitalised_cost), marks=4,
        hints=["Cost price includes all expenditures to acquire, deliver, and prepare the asset for use.", "Exclude annual insurance and maintenance; they are operating expenses."],
        misconception_tags=["including_annual_insurance_in_cost_price", "excluding_installation_or_registration_from_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 02: Straight-Line Depreciation Full Year                          #
# --------------------------------------------------------------------------- #
def build_archetype_02(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([180000, 240000, 300000, 360000])
    rate = rng.choice([10.0, 15.0, 20.0])
    deprec = int(cost * (rate / 100.0))
    q_text = (
        f"**{company}** owns commercial equipment purchased for **{fmt_curr(cost)}**. "
        f"Depreciation policy is **{fmt_pct(rate, 0)} per annum on the straight-line (cost price) method**.\n\n"
        f"Calculate the depreciation expense for a full financial year."
    )
    svg = build_asset_register_card_svg(
        asset_name="Processing Equipment", asset_id="EQ-101", cost_price=cost,
        deprec_rate_str=f"{fmt_pct(rate, 0)} p.a. Straight-Line",
        rows=[("Year 1", deprec, deprec, cost - deprec)],
        title=f"{company} — Straight-Line Depreciation",
    )
    sol_steps = [
        f"Step 1: Formula: Depreciation = Cost Price ({fmt_curr(cost)}) * Rate ({fmt_pct(rate, 0)}) = {fmt_curr(deprec)}.",
    ]
    return make_disposal_question(
        subskill_id="02_straight_line_depreciation_full_year",
        title="Depreciation Mechanics: Straight-Line Method Full Year",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(deprec), marks=3,
        hints=["Straight-line depreciation is always calculated on the original Cost Price.", "The annual depreciation amount remains constant each full year."],
        misconception_tags=["calculating_straight_line_on_carrying_value", "forgetting_to_divide_percentage_by_100"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 03: Diminishing-Balance Depreciation Full Year                   #
# --------------------------------------------------------------------------- #
def build_archetype_03(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([250000, 300000, 400000, 500000])
    accum_beg = rng.choice([70000, 96000, 120000])
    rate = rng.choice([15.0, 20.0])
    carrying_beg = cost - accum_beg
    deprec = int(carrying_beg * (rate / 100.0))
    carrying_end = carrying_beg - deprec
    q_text = (
        f"On 1 March, the records of **{company}** show a delivery truck with:\n\n"
        f"• Original Cost: **{fmt_curr(cost)}**\n"
        f"• Accumulated Depreciation (1 March): **{fmt_curr(accum_beg)}**\n"
        f"• Depreciation method: **{fmt_pct(rate, 0)} per annum on the diminishing-balance method**\n\n"
        f"Calculate the depreciation for the financial year ended 28 February and the year-end Carrying Value."
    )
    svg = build_asset_register_card_svg(
        asset_name="Delivery Truck", asset_id="VH-202", cost_price=cost,
        deprec_rate_str=f"{fmt_pct(rate, 0)} p.a. Diminishing Balance",
        rows=[("Opening Balance", 0, accum_beg, carrying_beg), ("Current Year", deprec, accum_beg + deprec, carrying_end)],
        title=f"{company} — Diminishing Balance Depreciation",
    )
    sol_steps = [
        f"Step 1: Carrying Value at beginning = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum_beg)}) = {fmt_curr(carrying_beg)}.",
        f"Step 2: Depreciation = Carrying Value ({fmt_curr(carrying_beg)}) * {fmt_pct(rate, 0)} = {fmt_curr(deprec)}.",
        f"Step 3: Year-end Carrying Value = {fmt_curr(carrying_beg)} - {fmt_curr(deprec)} = {fmt_curr(carrying_end)}.",
    ]
    return make_disposal_question(
        subskill_id="03_diminishing_balance_depreciation_full_year",
        title="Depreciation Mechanics: Diminishing-Balance Method Full Year",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Depreciation: {fmt_curr(deprec)} | Carrying Value: {fmt_curr(carrying_end)}", marks=4,
        hints=["Diminishing balance is calculated on Carrying Value (Cost - Accumulated Depreciation).", "Deduct current depreciation to find closing carrying value."],
        misconception_tags=["calculating_diminishing_balance_depreciation_on_cost", "forgetting_to_deduct_accumulated_depreciation"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 04: Pro-Rata Depreciation Months Calculation                      #
# --------------------------------------------------------------------------- #
def build_archetype_04(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    start_month = "1 March"
    disposal_options = [
        ("31 May", 3),
        ("31 August", 6),
        ("30 November", 9),
        ("31 December", 10),
        ("31 January", 11),
    ]
    disp_date, months = rng.choice(disposal_options)
    q_text = (
        f"**{company}** operates on a financial year ending 28 February. "
        f"A delivery vehicle was sold on **{disp_date}** during the current financial year.\n\n"
        f"Calculate the exact number of months for which pro-rata depreciation must be brought up to date in Step 1 of disposal."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=240000, accum_deprec=96000, proceeds=160000, profit_or_loss=16000, is_profit=True,
        title=f"{company} — Step 1 Pro-Rata Month Cutoff",
    )
    sol_steps = [
        f"Step 1: Count months from financial year start ({start_month}) to disposal date ({disp_date}).",
        f"Step 2: Total elapsed months in service during current financial period = **{months} months** ({months}/12).",
    ]
    return make_disposal_question(
        subskill_id="04_pro_rata_depreciation_months_calculation",
        title="Disposal Step 1: Pro-Rata Months in Service Determination",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{months} months ({months}/12)", marks=3,
        hints=["Count months from the first day of the current financial year to the exact date of disposal.", "Do not calculate depreciation for the entire 12 months when an asset is sold mid-year."],
        misconception_tags=["calculating_for_12_months_instead_of_pro_rata", "miscounting_months_from_start_of_financial_year"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 05: Pro-Rata Depreciation Straight-Line Disposal                 #
# --------------------------------------------------------------------------- #
def build_archetype_05(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([160000, 200000, 240000, 320000])
    rate = rng.choice([10.0, 15.0, 20.0])
    months = rng.choice([3, 6, 9])
    pro_rata = int(cost * (rate / 100.0) * (months / 12.0))
    q_text = (
        f"The financial year of **{company}** ends on 28 February. Equipment costing **{fmt_curr(cost)}** "
        f"was sold after **{months} months** of active use in the current financial year.\n\n"
        f"Depreciation policy: **{fmt_pct(rate, 0)} p.a. on the straight-line method**.\n\n"
        f"Calculate the **pro-rata depreciation** on this equipment up to the date of disposal (Step 1)."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost,
        deprec_years=[("Year 1", int(cost * rate / 100), int(cost * rate / 100)), ("Disposal", pro_rata, int(cost * rate / 100) + pro_rata)],
        selling_price=int(cost * 0.6), title=f"{company} — Pro-Rata Straight-Line Depreciation",
    )
    sol_steps = [
        f"Step 1: Formula: Pro-rata Depreciation = Cost ({fmt_curr(cost)}) * Rate ({fmt_pct(rate, 0)}) * ({months}/12) = {fmt_curr(pro_rata)}.",
    ]
    return make_disposal_question(
        subskill_id="05_pro_rata_depreciation_straight_line_disposal",
        title="Disposal Step 1: Pro-Rata Straight-Line Depreciation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(pro_rata), marks=4,
        hints=["Formula: Cost * Rate% * (Months / 12).", "Straight-line uses original cost price regardless of past depreciation."],
        misconception_tags=["omitting_the_months_fraction", "using_carrying_value_for_straight_line"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 06: Pro-Rata Depreciation Diminishing-Balance Disposal            #
# --------------------------------------------------------------------------- #
def build_archetype_06(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([280000, 360000, 420000])
    accum_beg = rng.choice([100000, 140000, 180000])
    open_cv = cost - accum_beg
    months = rng.choice([4, 6, 9])
    rate = rng.choice([15.0, 20.0])
    pro_rata = int(open_cv * (rate / 100.0) * (months / 12.0))
    q_text = (
        f"On 1 March, a vehicle owned by **{company}** had a cost price of **{fmt_curr(cost)}** and "
        f"accumulated depreciation of **{fmt_curr(accum_beg)}**. The vehicle was sold after **{months} months**.\n\n"
        f"Depreciation policy: **{fmt_pct(rate, 0)} per annum on the diminishing-balance method**.\n\n"
        f"Calculate the **current year pro-rata depreciation** to the date of disposal."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost,
        deprec_years=[("1 March", 0, accum_beg), ("Disposal Date", pro_rata, accum_beg + pro_rata)],
        selling_price=int(cost * 0.45), title=f"{company} — Pro-Rata Diminishing Balance",
    )
    sol_steps = [
        f"Step 1: Carrying Value at start of year = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum_beg)}) = {fmt_curr(open_cv)}.",
        f"Step 2: Pro-rata Depreciation = Carrying Value ({fmt_curr(open_cv)}) * {fmt_pct(rate, 0)} * ({months}/12) = {fmt_curr(pro_rata)}.",
    ]
    return make_disposal_question(
        subskill_id="06_pro_rata_depreciation_diminishing_balance_disposal",
        title="Disposal Step 1: Pro-Rata Diminishing-Balance Depreciation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(pro_rata), marks=4,
        hints=["Calculate opening carrying value (Cost - Opening Accumulated Depreciation).", "Multiply opening carrying value by rate% and (months / 12)."],
        misconception_tags=["calculating_pro_rata_on_cost_instead_of_carrying_value", "using_full_year_rate_without_prorating"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 07: Accumulated Depreciation to Date of Disposal                  #
# --------------------------------------------------------------------------- #
def build_archetype_07(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 320000
    accum_beg = rng.choice([85000, 115000, 140000])
    curr_pro_rata = rng.choice([16000, 24000, 32000])
    tot_accum = accum_beg + curr_pro_rata
    q_text = (
        f"**{company}** disposed of equipment on 31 August (financial year ends 28 February):\n\n"
        f"• Original Cost Price: **{fmt_curr(cost)}**\n"
        f"• Accumulated Depreciation at beginning of year (1 March): **{fmt_curr(accum_beg)}**\n"
        f"• Current year pro-rata depreciation to date of disposal (Step 1): **{fmt_curr(curr_pro_rata)}**\n\n"
        f"Calculate the **Total Accumulated Depreciation** to be transferred to the Asset Disposal account in Step 3."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=tot_accum, proceeds=cost - tot_accum + 15000,
        profit_or_loss=15000, is_profit=True, title=f"{company} — Step 3 Total Accumulated Depreciation",
    )
    sol_steps = [
        f"Step 1: Total Accumulated Depreciation = Opening Accum Depr ({fmt_curr(accum_beg)}) + Current Year Pro-rata Depr ({fmt_curr(curr_pro_rata)}) = {fmt_curr(tot_accum)}.",
    ]
    return make_disposal_question(
        subskill_id="07_accumulated_depreciation_to_date_of_disposal",
        title="Disposal Step 3: Total Accumulated Depreciation to Disposal Date",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_accum), marks=3,
        hints=["Total Accumulated Depreciation = Prior Accumulated Depreciation + Current Year Pro-rata Depreciation.", "This full total must be transferred out of Accumulated Depreciation."],
        misconception_tags=["transferring_only_current_year_depreciation", "omitting_current_year_pro_rata_from_total_accumulated_depreciation"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 08: Carrying Value at Date of Disposal                            #
# --------------------------------------------------------------------------- #
def build_archetype_08(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([260000, 340000, 450000])
    accum_total = int(cost * rng.uniform(0.4, 0.65))
    cv_disposal = cost - accum_total
    q_text = (
        f"On the date of disposal, the accounting records of **{company}** reflect:\n\n"
        f"• Original Cost Price: **{fmt_curr(cost)}**\n"
        f"• Total Accumulated Depreciation up to the date of disposal: **{fmt_curr(accum_total)}**\n\n"
        f"Calculate the **Carrying Value** of the asset at the date of disposal."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum_total, proceeds=cv_disposal + 12000,
        profit_or_loss=12000, is_profit=True, title=f"{company} — Carrying Value at Disposal",
    )
    sol_steps = [
        f"Step 1: Carrying Value at date of disposal = Cost Price ({fmt_curr(cost)}) - Total Accumulated Depreciation ({fmt_curr(accum_total)}) = {fmt_curr(cv_disposal)}.",
    ]
    return make_disposal_question(
        subskill_id="08_carrying_value_at_date_of_disposal",
        title="Asset Valuation: Carrying Value at Date of Disposal",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(cv_disposal), marks=3,
        hints=["Carrying Value = Cost Price - Total Accumulated Depreciation.", "Carrying Value is compared to disposal proceeds to determine profit or loss."],
        misconception_tags=["adding_accumulated_depreciation_to_cost", "using_opening_carrying_value_instead_of_disposal_date_carrying_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 09: R1 Residual Carrying Value Rule                               #
# --------------------------------------------------------------------------- #
def build_archetype_09(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 100000
    accum_beg = 95000
    current_calc_deprec = 15000
    # Under R1 rule, max depreciation allowed = Cost - Accum_beg - R1 = 100000 - 95000 - 1 = R4999
    max_deprec = cost - accum_beg - 1
    q_text = (
        f"**{company}** owns specialized machinery purchased for **{fmt_curr(cost)}** with opening accumulated "
        f"depreciation of **{fmt_curr(accum_beg)}**. Standard depreciation formula yields **{fmt_curr(current_calc_deprec)}**.\n\n"
        f"Applying the standard South African curriculum **R1 Residual Value Rule**, calculate the maximum depreciation "
        f"allowed for the year so the asset remains recorded at **R1**."
    )
    svg = build_asset_register_card_svg(
        asset_name="Machinery (R1 Rule)", asset_id="MCH-R1", cost_price=cost,
        deprec_rate_str="R1 Residual Value Invariant",
        rows=[("Opening", 0, accum_beg, cost - accum_beg), ("Capped Depr", max_deprec, cost - 1, 1)],
        title=f"{company} — R1 Minimum Residual Carrying Value",
    )
    sol_steps = [
        f"Step 1: Uncapped depreciation would reduce carrying value below R1 (to negative value).",
        f"Step 2: Under GAAP/CAPS rules, an asset still in active service cannot be depreciated below R1.",
        f"Step 3: Maximum allowed depreciation = Cost ({fmt_curr(cost)}) - Opening Accum Depr ({fmt_curr(accum_beg)}) - R1 = {fmt_curr(max_deprec)}.",
        f"Step 4: New Carrying Value = R1.",
    ]
    return make_disposal_question(
        subskill_id="09_r1_residual_carrying_value_rule",
        title="Asset Valuation: The R1 Minimum Residual Value Rule",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Depreciation: {fmt_curr(max_deprec)} (Carrying Value: R1)", marks=4,
        hints=["An asset still in use must retain a minimum carrying value of R1 on the Balance Sheet.", "Allowed depreciation = Cost - Opening Accumulated Depreciation - R1."],
        misconception_tags=["depreciating_the_asset_to_zero_while_still_in_use", "writing_off_the_full_calculated_depreciation_resulting_in_negative_carrying_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 10: Pro-Rata Depreciation Ledger Journal Entry                   #
# --------------------------------------------------------------------------- #
def build_archetype_10(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    deprec_val = rng.randint(12, 36) * 1000
    q_text = (
        f"In Step 1 of the disposal process for **{company}**, pro-rata depreciation of **{fmt_curr(deprec_val)}** "
        f"was calculated on the disposed vehicle up to the date of sale.\n\n"
        f"Provide the General Journal entry (debit account, credit account, and subsidiary journal) to record this depreciation."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=280000, accum_deprec=120000, proceeds=175000, profit_or_loss=15000, is_profit=True,
        title=f"{company} — Step 1 Journal Entry",
    )
    sol_steps = [
        f"Step 1: Debit: Depreciation expense ({fmt_curr(deprec_val)}) -> increases nominal expense in Income Statement.",
        f"Step 2: Credit: Accumulated Depreciation on Vehicles ({fmt_curr(deprec_val)}) -> increases negative asset contra account.",
        f"Step 3: Subsidiary book: General Journal (GJ).",
    ]
    return make_disposal_question(
        subskill_id="10_pro_rata_depreciation_ledger_journal_entry",
        title="Disposal Step 1: Pro-Rata Depreciation Journal Entry",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Depreciation ({fmt_curr(deprec_val)}) | Credit: Accumulated Depreciation ({fmt_curr(deprec_val)}) [GJ]", marks=4,
        hints=["Step 1 brings depreciation up to date: Debit Depreciation, Credit Accumulated Depreciation.", "This entry is recorded in the General Journal."],
        misconception_tags=["crediting_the_vehicles_cost_account_directly_instead_of_accumulated_depreciation", "debiting_asset_disposal_in_step_1"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 11: Cost Price Transfer to Asset Disposal                         #
# --------------------------------------------------------------------------- #
def build_archetype_11(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = rng.choice([220000, 310000, 450000])
    q_text = (
        f"In Step 2 of the asset disposal process for **{company}**, a vehicle originally purchased for **{fmt_curr(cost)}** "
        f"is removed from the books upon disposal.\n\n"
        f"State the General Journal entry to transfer the cost price of the vehicle to the Asset Disposal account."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=int(cost * 0.4), proceeds=int(cost * 0.65),
        profit_or_loss=int(cost * 0.05), is_profit=True, title=f"{company} — Step 2 Cost Price Transfer",
    )
    sol_steps = [
        f"Step 1: Debit: Asset Disposal account with original cost ({fmt_curr(cost)}).",
        f"Step 2: Credit: Vehicles asset account with original cost ({fmt_curr(cost)}) to remove the asset from company books.",
    ]
    return make_disposal_question(
        subskill_id="11_cost_price_transfer_to_asset_disposal",
        title="Disposal Step 2: Transfer of Cost Price to Asset Disposal",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Asset Disposal ({fmt_curr(cost)}) | Credit: Vehicles ({fmt_curr(cost)})", marks=4,
        hints=["Step 2 transfers original cost: Debit Asset Disposal, Credit Fixed Asset account.", "Always transfer original Cost Price, not Carrying Value."],
        misconception_tags=["transferring_carrying_value_instead_of_cost_price_in_step_2", "crediting_asset_disposal_with_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 12: Accumulated Depreciation Transfer to Asset Disposal           #
# --------------------------------------------------------------------------- #
def build_archetype_12(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    tot_accum = rng.choice([95000, 140000, 185000])
    q_text = (
        f"In Step 3 of the asset disposal process for **{company}**, the total accumulated depreciation to date of disposal "
        f"on an equipment item stands at **{fmt_curr(tot_accum)}**.\n\n"
        f"State the General Journal entry to transfer this accumulated depreciation to the Asset Disposal account."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=tot_accum + 80000, accum_deprec=tot_accum, proceeds=90000,
        profit_or_loss=10000, is_profit=True, title=f"{company} — Step 3 Accum Depr Transfer",
    )
    sol_steps = [
        f"Step 1: Debit: Accumulated Depreciation on Equipment ({fmt_curr(tot_accum)}) -> closes out accumulated depreciation on this asset.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(tot_accum)}).",
    ]
    return make_disposal_question(
        subskill_id="12_accumulated_depreciation_transfer_to_asset_disposal",
        title="Disposal Step 3: Transfer of Accumulated Depreciation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Accumulated Depreciation ({fmt_curr(tot_accum)}) | Credit: Asset Disposal ({fmt_curr(tot_accum)})", marks=4,
        hints=["Step 3 closes out accumulated depreciation: Debit Accumulated Depreciation, Credit Asset Disposal.", "Debit accumulated depreciation to reduce the contra-asset balance to zero."],
        misconception_tags=["debiting_asset_disposal_instead_of_accumulated_depreciation", "crediting_equipment_with_accumulated_depreciation"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 13: Carrying Value in Asset Disposal Account                      #
# --------------------------------------------------------------------------- #
def build_archetype_13(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 300000
    accum = 120000
    cv = cost - accum
    q_text = (
        f"In the General Ledger of **{company}**, the Asset Disposal account has been debited with **{fmt_curr(cost)}** (Cost) "
        f"and credited with **{fmt_curr(accum)}** (Accumulated Depreciation).\n\n"
        f"Explain how these two entries mathematically establish the **Carrying Value** of the disposed asset inside the account."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=cv, profit_or_loss=0, is_profit=True,
        title=f"{company} — Carrying Value in Asset Disposal",
    )
    sol_steps = [
        f"Step 1: Debit balance in Asset Disposal represents original cost: {fmt_curr(cost)}.",
        f"Step 2: Credit entry in Asset Disposal represents total accumulated depreciation: {fmt_curr(accum)}.",
        f"Step 3: Net debit balance before recording proceeds = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)} (Carrying Value).",
    ]
    return make_disposal_question(
        subskill_id="13_carrying_value_in_asset_disposal_account",
        title="Ledger Mechanics: Establishing Carrying Value in Asset Disposal",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Net debit balance = Cost ({fmt_curr(cost)}) - Accum ({fmt_curr(accum)}) = Carrying Value ({fmt_curr(cv)})", marks=4,
        hints=["The Asset Disposal account brings together Cost (debit) and Accumulated Depreciation (credit).", "The difference represents the Carrying Value at disposal."],
        misconception_tags=["treating_carrying_value_as_a_separate_journal_entry", "believing_asset_disposal_only_records_cash"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 14: Asset Disposal Mid-Year Depreciation Cutoff                   #
# --------------------------------------------------------------------------- #
def build_archetype_14(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 240000
    rate = 20.0
    full_deprec = int(cost * (rate / 100.0))
    months = 6
    correct_pro_rata = int(full_deprec * (months / 12.0))
    error_diff = full_deprec - correct_pro_rata
    q_text = (
        f"A trainee bookkeeper at **{company}** calculated a full year's depreciation of **{fmt_curr(full_deprec)}** on a vehicle "
        f"that was actually sold on 31 August (after **{months} months** in the financial year ending 28 February).\n\n"
        f"1. Calculate the correct pro-rata depreciation.\n"
        f"2. Explain the impact of this bookkeeper error on current year Net Profit."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost, deprec_years=[("Correct Pro-Rata", correct_pro_rata, correct_pro_rata), ("Overstatement", full_deprec, full_deprec)],
        selling_price=120000, title=f"{company} — Mid-Year Cutoff Audit Error",
    )
    sol_steps = [
        f"Step 1: Correct pro-rata depreciation = {fmt_curr(cost)} * {fmt_pct(rate, 0)} * ({months}/12) = {fmt_curr(correct_pro_rata)}.",
        f"Step 2: Depreciation was overstated by {fmt_curr(full_deprec)} - {fmt_curr(correct_pro_rata)} = {fmt_curr(error_diff)}.",
        f"Step 3: Overstating depreciation expense understated Net Profit by {fmt_curr(error_diff)}.",
    ]
    return make_disposal_question(
        subskill_id="14_asset_disposal_mid_year_depreciation_cutoff",
        title="Audit Adjustment: Depreciation Mid-Year Cutoff Correction",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Correct pro-rata: {fmt_curr(correct_pro_rata)} | Net profit understated by {fmt_curr(error_diff)}", marks=4,
        hints=["Mid-year disposals only incur depreciation for months prior to disposal.", "Overstated expenses cause net profit to be understated."],
        misconception_tags=["thinking_overstated_depreciation_overstates_profit", "omitting_pro_rata_correction"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 15: Depreciation Methods Comparative Impact                       #
# --------------------------------------------------------------------------- #
def build_archetype_15(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 200000
    rate = 20.0
    # Over 2 full years:
    # Straight line: Year 1 = 40000, Year 2 = 40000 -> Accum = 80000, CV = 120000
    # Diminishing: Year 1 = 40000, Year 2 = (160000*0.2) = 32000 -> Accum = 72000, CV = 128000
    cv_sl = 120000
    cv_db = 128000
    diff = cv_db - cv_sl
    q_text = (
        f"**{company}** considers selling a delivery van after exactly 2 years of service (Cost: **{fmt_curr(cost)}**, Rate: **{fmt_pct(rate, 0)} p.a.**).\n\n"
        f"Calculate the Carrying Value after 2 years under:\n"
        f"1. Straight-Line method\n"
        f"2. Diminishing-Balance method\n"
        f"State which method results in a higher carrying value and by how much."
    )
    svg = build_accumulated_depreciation_timeline_svg(
        cost_price=cost,
        deprec_years=[("Year 1", 40000, 40000), ("Year 2 (SL)", 40000, 80000), ("Year 2 (DB)", 32000, 72000)],
        selling_price=135000, title=f"{company} — Comparative Depreciation Methods",
    )
    sol_steps = [
        f"Step 1: Straight-Line: Yr 1 Depr = R40 000, Yr 2 Depr = R40 000. Total Accum = R80 000. CV = {fmt_curr(cv_sl)}.",
        f"Step 2: Diminishing-Balance: Yr 1 Depr = R40 000 (CV = R160 000). Yr 2 Depr = R160 000 * 20% = R32 000. Total Accum = R72 000. CV = {fmt_curr(cv_db)}.",
        f"Step 3: Diminishing-balance gives a higher carrying value by {fmt_curr(diff)} because depreciation decreases each year.",
    ]
    return make_disposal_question(
        subskill_id="15_depreciation_methods_comparative_impact",
        title="Comparative Depreciation: Straight-Line vs Diminishing-Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"SL: {fmt_curr(cv_sl)} | DB: {fmt_curr(cv_db)} (DB higher by {fmt_curr(diff)})", marks=5,
        hints=["Straight-line annual depreciation remains constant; diminishing-balance depreciation declines each year.", "Diminishing-balance results in higher carrying value in later years."],
        misconception_tags=["calculating_diminishing_balance_on_cost_in_year_2", "reversing_the_carrying_value_comparison"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 16: Disposal Consideration Cash Sale                             #
# --------------------------------------------------------------------------- #
def build_archetype_16(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    proceeds = rng.randint(90, 180) * 1000
    q_text = (
        f"In Step 4 of the disposal process for **{company}**, an old delivery van was sold for **{fmt_curr(proceeds)} cash** "
        f"(EFT payment received in the business bank account).\n\n"
        f"Provide the entry (accounts to debit and credit, and subsidiary journal) to record the receipt of disposal proceeds."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=proceeds + 60000, accum_deprec=70000, proceeds=proceeds,
        profit_or_loss=10000, is_profit=True, title=f"{company} — Step 4 Cash Sale",
    )
    sol_steps = [
        f"Step 1: Debit: Bank asset account ({fmt_curr(proceeds)}) -> increases bank balance.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(proceeds)}).",
        f"Step 3: Subsidiary journal: Cash Receipts Journal (CRJ).",
    ]
    return make_disposal_question(
        subskill_id="16_disposal_consideration_cash_sale",
        title="Disposal Step 4: Cash Sale Proceeds Recording",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Bank ({fmt_curr(proceeds)}) | Credit: Asset Disposal ({fmt_curr(proceeds)}) [CRJ]", marks=4,
        hints=["Cash proceeds: Debit Bank, Credit Asset Disposal in the Cash Receipts Journal (CRJ).", "Do NOT credit Vehicles directly for cash proceeds; proceeds go to Asset Disposal."],
        misconception_tags=["crediting_vehicles_directly_for_cash_proceeds", "recording_proceeds_in_the_general_journal_instead_of_crj"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 17: Disposal Consideration Credit Sale                            #
# --------------------------------------------------------------------------- #
def build_archetype_17(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    debtor_name = "Kgotso Logistics"
    credit_price = rng.randint(85, 160) * 1000
    q_text = (
        f"**{company}** sold surplus packaging equipment on credit to **{debtor_name}** for **{fmt_curr(credit_price)}** "
        f"payable in 60 days.\n\n"
        f"State the journal entry (accounts to debit and credit, and subsidiary book) to record this credit disposal in Step 4."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=credit_price + 50000, accum_deprec=60000, proceeds=credit_price,
        profit_or_loss=10000, is_profit=True, title=f"{company} — Step 4 Credit Sale",
    )
    sol_steps = [
        f"Step 1: Debit: Debtors Control / {debtor_name} ({fmt_curr(credit_price)}) -> establishes trade and other receivable.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(credit_price)}).",
        f"Step 3: Subsidiary book: General Journal (GJ).",
    ]
    return make_disposal_question(
        subskill_id="17_disposal_consideration_credit_sale",
        title="Disposal Step 4: Credit Sale of Asset to Debtor",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Debtors Control ({fmt_curr(credit_price)}) | Credit: Asset Disposal ({fmt_curr(credit_price)}) [GJ]", marks=4,
        hints=["Credit sale of fixed asset: Debit Debtors Control, Credit Asset Disposal in the General Journal (GJ).", "Do not record fixed asset sales in the Debtors Journal (DJ is for trading stock only)."],
        misconception_tags=["recording_credit_asset_sale_in_the_debtors_journal", "crediting_sales_instead_of_asset_disposal"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 18: Disposal Consideration Trade-In Allowance                     #
# --------------------------------------------------------------------------- #
def build_archetype_18(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    supplier = "Toyota Commercial Motors"
    trade_in_allowance = rng.randint(90, 180) * 1000
    q_text = (
        f"**{company}** traded in an old delivery truck against a new replacement vehicle from **{supplier}**. "
        f"The dealership agreed on a trade-in allowance of **{fmt_curr(trade_in_allowance)}**.\n\n"
        f"State the General Journal entry to record the trade-in allowance in Step 4 of the disposal process."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=trade_in_allowance + 40000, accum_deprec=60000, proceeds=trade_in_allowance,
        profit_or_loss=20000, is_profit=True, title=f"{company} — Step 4 Trade-In Allowance",
    )
    sol_steps = [
        f"Step 1: Debit: Creditors Control / {supplier} (or Vehicles: New) with {fmt_curr(trade_in_allowance)} -> reduces amount owed for new vehicle.",
        f"Step 2: Credit: Asset Disposal account with {fmt_curr(trade_in_allowance)}.",
        f"Step 3: Subsidiary book: General Journal (GJ).",
    ]
    return make_disposal_question(
        subskill_id="18_disposal_consideration_trade_in_allowance",
        title="Disposal Step 4: Trade-In Allowance Against New Asset",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Creditors Control ({fmt_curr(trade_in_allowance)}) | Credit: Asset Disposal ({fmt_curr(trade_in_allowance)}) [GJ]", marks=4,
        hints=["Trade-in allowance reduces the liability to the vehicle dealership.", "Debit Creditors Control, Credit Asset Disposal in the General Journal."],
        misconception_tags=["debiting_bank_for_a_trade_in_allowance", "omitting_the_creditors_control_entry"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 19: Disposal Consideration Owner Drawings                         #
# --------------------------------------------------------------------------- #
def build_archetype_19(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    owner = "Mr T. Khumalo"
    agreed_val = rng.randint(35, 75) * 1000
    q_text = (
        f"The managing proprietor of **{company}**, **{owner}**, took a company laptop and office printer "
        f"for private personal use at an agreed valuation of **{fmt_curr(agreed_val)}**.\n\n"
        f"State the General Journal entry to record this asset withdrawal in Step 4 of disposal."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=agreed_val + 20000, accum_deprec=25000, proceeds=agreed_val,
        profit_or_loss=5000, is_profit=True, title=f"{company} — Step 4 Owner Drawings",
    )
    sol_steps = [
        f"Step 1: Debit: Drawings ({fmt_curr(agreed_val)}) -> reduces owner's equity.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(agreed_val)}).",
        f"Step 3: Subsidiary book: General Journal (GJ).",
    ]
    return make_disposal_question(
        subskill_id="19_disposal_consideration_owner_drawings",
        title="Disposal Step 4: Asset Withdrawal for Owner Personal Use",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Drawings ({fmt_curr(agreed_val)}) | Credit: Asset Disposal ({fmt_curr(agreed_val)}) [GJ]", marks=4,
        hints=["Asset taken for private use is a withdrawal of capital: Debit Drawings, Credit Asset Disposal.", "Recorded in the General Journal."],
        misconception_tags=["debiting_salaries_expense_instead_of_drawings", "crediting_equipment_directly"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 20: Disposal Consideration Donation                               #
# --------------------------------------------------------------------------- #
def build_archetype_20(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cv_val = rng.randint(20, 50) * 1000
    recipient = "Phambili Secondary School"
    q_text = (
        f"**{company}** donated 5 fully depreciated but functioning computer workstations with a carrying value "
        f"of **{fmt_curr(cv_val)}** to **{recipient}** as part of corporate social investment.\n\n"
        f"State the General Journal entry to record this donation in Step 4 of disposal."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cv_val + 40000, accum_deprec=40000, proceeds=cv_val,
        profit_or_loss=0, is_profit=True, title=f"{company} — Step 4 Asset Donation",
    )
    sol_steps = [
        f"Step 1: Debit: Donations expense ({fmt_curr(cv_val)}) -> recorded under operating expenses in the Income Statement.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(cv_val)}).",
        f"Step 3: Subsidiary book: General Journal (GJ).",
    ]
    return make_disposal_question(
        subskill_id="20_disposal_consideration_donation",
        title="Disposal Step 4: Asset Donated for Corporate Social Investment",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Donations ({fmt_curr(cv_val)}) | Credit: Asset Disposal ({fmt_curr(cv_val)}) [GJ]", marks=4,
        hints=["Asset donated: Debit Donations (nominal expense), Credit Asset Disposal in the General Journal.", "The donation is recorded at carrying value to ensure zero profit or loss."],
        misconception_tags=["debiting_charity_receivable", "crediting_donations_as_an_income"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 21: Disposal Consideration Insurance Payout                       #
# --------------------------------------------------------------------------- #
def build_archetype_21(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    payout = rng.randint(110, 220) * 1000
    q_text = (
        f"A delivery vehicle belonging to **{company}** was written off in a road accident. "
        f"Old Mutual Insurance paid **{fmt_curr(payout)}** directly into the bank account in full settlement of the claim.\n\n"
        f"State the journal entry to record the insurance compensation in Step 4 of disposal."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=payout + 50000, accum_deprec=70000, proceeds=payout,
        profit_or_loss=20000, is_profit=True, title=f"{company} — Step 4 Insurance Settlement",
    )
    sol_steps = [
        f"Step 1: Debit: Bank ({fmt_curr(payout)}) -> Cash Receipts Journal (CRJ) upon receipt of insurance funds.",
        f"Step 2: Credit: Asset Disposal account ({fmt_curr(payout)}).",
    ]
    return make_disposal_question(
        subskill_id="21_disposal_consideration_insurance_payout",
        title="Disposal Step 4: Insurance Settlement for Destroyed Asset",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debit: Bank ({fmt_curr(payout)}) | Credit: Asset Disposal ({fmt_curr(payout)}) [CRJ]", marks=4,
        hints=["Insurance payout received: Debit Bank, Credit Asset Disposal.", "If payment is pending, Debit Insurance Claim (Receivable) in the General Journal."],
        misconception_tags=["crediting_insurance_recovery_income_directly", "crediting_vehicles_directly_for_insurance_settlement"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 22: Disposal Scrapped Zero Proceeds                              #
# --------------------------------------------------------------------------- #
def build_archetype_22(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 140000
    accum = 110000
    cv = cost - accum
    q_text = (
        f"**{company}** decommissioned and scrapped defective manufacturing equipment (Cost: **{fmt_curr(cost)}**, "
        f"Total Accumulated Depreciation: **{fmt_curr(accum)}**). The scrap dealer removed the metal for **R0 proceeds**.\n\n"
        f"1. What is the value of disposal proceeds in Step 4?\n"
        f"2. Calculate the resulting loss on scrapping the asset."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=0, profit_or_loss=cv, is_profit=False,
        title=f"{company} — Asset Scrapped with Nil Proceeds",
    )
    sol_steps = [
        f"Step 1: Disposal proceeds = R0.",
        f"Step 2: Carrying value = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)}.",
        f"Step 3: Loss on Disposal = Carrying Value ({fmt_curr(cv)}) - Proceeds (R0) = {fmt_curr(cv)} (operating loss in Income Statement).",
    ]
    return make_disposal_question(
        subskill_id="22_disposal_scrapped_zero_proceeds",
        title="Disposal Step 4: Obsolete Asset Scrapped with Zero Proceeds",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Proceeds: R0 | Loss on Disposal: {fmt_curr(cv)}", marks=4,
        hints=["When an asset is scrapped for nil value, proceeds = R0.", "The entire remaining Carrying Value becomes a Loss on Sale of Asset."],
        misconception_tags=["assuming_there_is_no_loss_when_scrapping_an_asset", "recording_cost_price_as_the_loss_instead_of_carrying_value"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 23: Profit on Sale of Asset Calculation                          #
# --------------------------------------------------------------------------- #
def build_archetype_23(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 250000
    accum = 130000
    cv = cost - accum
    profit = rng.choice([15000, 20000, 25000])
    selling_price = cv + profit
    q_text = (
        f"On disposal date, **{company}** sold equipment for **{fmt_curr(selling_price)}**:\n\n"
        f"• Original Cost: **{fmt_curr(cost)}**\n"
        f"• Total Accumulated Depreciation: **{fmt_curr(accum)}**\n\n"
        f"1. Calculate the Carrying Value at disposal date.\n"
        f"2. Calculate the **Profit on Sale of Asset** and state its classification in the Income Statement."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=selling_price, profit_or_loss=profit, is_profit=True,
        title=f"{company} — Step 5 Profit on Sale",
    )
    sol_steps = [
        f"Step 1: Carrying Value = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)}.",
        f"Step 2: Profit on Sale = Proceeds ({fmt_curr(selling_price)}) - Carrying Value ({fmt_curr(cv)}) = {fmt_curr(profit)}.",
        f"Step 3: Classification: Operating Income in the Income Statement (Statement of Comprehensive Income).",
    ]
    return make_disposal_question(
        subskill_id="23_profit_on_sale_of_asset_calculation",
        title="Disposal Step 5: Profit on Sale of Asset Determination",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Carrying Value: {fmt_curr(cv)} | Profit on Sale: {fmt_curr(profit)} (Operating Income)", marks=4,
        hints=["Profit on Sale occurs when Proceeds > Carrying Value.", "Profit on sale is classified as Operating Income in the Income Statement."],
        misconception_tags=["calculating_profit_against_cost_price_instead_of_carrying_value", "classifying_profit_as_gross_profit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 24: Loss on Sale of Asset Calculation                            #
# --------------------------------------------------------------------------- #
def build_archetype_24(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 280000
    accum = 120000
    cv = cost - accum
    loss = rng.choice([15000, 22000, 30000])
    selling_price = cv - loss
    q_text = (
        f"**{company}** sold a vehicle for **{fmt_curr(selling_price)}**:\n\n"
        f"• Cost Price: **{fmt_curr(cost)}**\n"
        f"• Total Accumulated Depreciation: **{fmt_curr(accum)}**\n\n"
        f"1. Calculate the Carrying Value at disposal date.\n"
        f"2. Calculate the **Loss on Sale of Asset** and state its classification in the Income Statement."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=selling_price, profit_or_loss=loss, is_profit=False,
        title=f"{company} — Step 5 Loss on Sale",
    )
    sol_steps = [
        f"Step 1: Carrying Value = Cost ({fmt_curr(cost)}) - Accum Depr ({fmt_curr(accum)}) = {fmt_curr(cv)}.",
        f"Step 2: Loss on Sale = Carrying Value ({fmt_curr(cv)}) - Proceeds ({fmt_curr(selling_price)}) = {fmt_curr(loss)}.",
        f"Step 3: Classification: Operating Expense in the Income Statement.",
    ]
    return make_disposal_question(
        subskill_id="24_loss_on_sale_of_asset_calculation",
        title="Disposal Step 5: Loss on Sale of Asset Determination",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Carrying Value: {fmt_curr(cv)} | Loss on Sale: {fmt_curr(loss)} (Operating Expense)", marks=4,
        hints=["Loss on Sale occurs when Proceeds < Carrying Value.", "Loss on sale is classified as an Operating Expense in the Income Statement."],
        misconception_tags=["calculating_loss_against_cost_price_instead_of_carrying_value", "treating_loss_on_sale_as_an_asset"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 25: Asset Disposal T-Account Full Compilation                     #
# --------------------------------------------------------------------------- #
def build_archetype_25(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_ENTITIES)
    cost = 320000
    accum = 145000
    cv = cost - accum
    profit = 25000
    proceeds = cv + profit
    q_text = (
        f"Compile the **Asset Disposal Account** in the General Ledger of **{company}**:\n\n"
        f"• Cost price of vehicle: **{fmt_curr(cost)}**\n"
        f"• Accumulated depreciation up to disposal date: **{fmt_curr(accum)}**\n"
        f"• Cash proceeds received: **{fmt_curr(proceeds)}**\n\n"
        f"Show all debit entries, credit entries, and the balancing Profit on Sale of Asset."
    )
    svg = build_asset_disposal_flow_svg(
        cost_price=cost, accum_deprec=accum, proceeds=proceeds, profit_or_loss=profit, is_profit=True,
        title=f"{company} — Asset Disposal Ledger T-Account",
    )
    sol_steps = [
        f"Step 1: Debit Side: Vehicles (Cost) = {fmt_curr(cost)}.",
        f"Step 2: Credit Side: Accumulated Depreciation = {fmt_curr(accum)}; Bank (Proceeds) = {fmt_curr(proceeds)}.",
        f"Step 3: Total Credits = {fmt_curr(accum + proceeds)}. Total Debits before profit = {fmt_curr(cost)}.",
        f"Step 4: Balancing Debit Entry: Profit on Sale of Asset = {fmt_curr(accum + proceeds)} - {fmt_curr(cost)} = {fmt_curr(profit)}.",
    ]
    return make_disposal_question(
        subskill_id="25_asset_disposal_t_account_full_compilation",
        title="General Ledger: Full Asset Disposal T-Account Compilation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Debits: Cost ({fmt_curr(cost)}) + Profit ({fmt_curr(profit)}) = Credits: Accum ({fmt_curr(accum)}) + Bank ({fmt_curr(proceeds)}) = {fmt_curr(cost + profit)}",
        marks=6,
        hints=["Asset Disposal T-Account: Debit Cost, Credit Accumulated Depreciation, Credit Proceeds.", "If credits exceed debits, balance on debit side with Profit on Sale of Asset."],
        misconception_tags=["placing_accumulated_depreciation_on_debit_side", "placing_proceeds_on_debit_side"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Registry of Archetypes 01 to 25                                             #
# --------------------------------------------------------------------------- #
BUILDERS_01_25: Dict[str, Any] = {
    "01_asset_cost_price_components": build_archetype_01,
    "02_straight_line_depreciation_full_year": build_archetype_02,
    "03_diminishing_balance_depreciation_full_year": build_archetype_03,
    "04_pro_rata_depreciation_months_calculation": build_archetype_04,
    "05_pro_rata_depreciation_straight_line_disposal": build_archetype_05,
    "06_pro_rata_depreciation_diminishing_balance_disposal": build_archetype_06,
    "07_accumulated_depreciation_to_date_of_disposal": build_archetype_07,
    "08_carrying_value_at_date_of_disposal": build_archetype_08,
    "09_r1_residual_carrying_value_rule": build_archetype_09,
    "10_pro_rata_depreciation_ledger_journal_entry": build_archetype_10,
    "11_cost_price_transfer_to_asset_disposal": build_archetype_11,
    "12_accumulated_depreciation_transfer_to_asset_disposal": build_archetype_12,
    "13_carrying_value_in_asset_disposal_account": build_archetype_13,
    "14_asset_disposal_mid_year_depreciation_cutoff": build_archetype_14,
    "15_depreciation_methods_comparative_impact": build_archetype_15,
    "16_disposal_consideration_cash_sale": build_archetype_16,
    "17_disposal_consideration_credit_sale": build_archetype_17,
    "18_disposal_consideration_trade_in_allowance": build_archetype_18,
    "19_disposal_consideration_owner_drawings": build_archetype_19,
    "20_disposal_consideration_donation": build_archetype_20,
    "21_disposal_consideration_insurance_payout": build_archetype_21,
    "22_disposal_scrapped_zero_proceeds": build_archetype_22,
    "23_profit_on_sale_of_asset_calculation": build_archetype_23,
    "24_loss_on_sale_of_asset_calculation": build_archetype_24,
    "25_asset_disposal_t_account_full_compilation": build_archetype_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

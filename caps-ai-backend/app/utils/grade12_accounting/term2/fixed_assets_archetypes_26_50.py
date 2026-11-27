"""Grade 12 Accounting Term 4 Topic 17: Fixed Assets.
Archetypes 26 through 50 (Pillars 3–6: Reconstructions, Insurance Average Clause, Cash Flow, Ratios, and Master Audit).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.term2.fixed_assets_common import (
    make_fixed_assets_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


def _b26_note3_vehicles_complete_column(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cost = 800_000
    open_accum = 300_000
    open_cv = open_cost - open_accum  # 500 000
    additions = rng.choice([200_000, 250_000, 300_000])
    disp_cv = rng.choice([40_000, 60_000, 80_000])
    depr_total = rng.choice([95_000, 110_000, 125_000])
    closing_cv = open_cv + additions - disp_cv - depr_total

    prompt = (
        f"The Vehicles column of Note 3 shows: Opening Carrying Value of {rand_fmt(open_cv)} "
        f"(Cost {rand_fmt(open_cost)} less Accumulated Depreciation {rand_fmt(open_accum)}). "
        f"Movements during the year: Additions at cost {rand_fmt(additions)}, Disposals at carrying value ({rand_fmt(disp_cv)}), "
        f"and Depreciation for the year ({rand_fmt(depr_total)}). Calculate the closing Carrying Value at year-end."
    )
    correct = rand_fmt(closing_cv)
    distractors = [
        rand_fmt(open_cv + additions + disp_cv - depr_total),
        rand_fmt(open_cv + additions - depr_total),
        rand_fmt(closing_cv + disp_cv),
    ]
    sol = [
        "1. Vehicles Column Reconciliation in Note 3:",
        f"2. Opening Carrying Value = {rand_fmt(open_cv)}.",
        f"3. Add: Additions at cost = {rand_fmt(additions)}.",
        f"4. Less: Disposals at carrying value = ({rand_fmt(disp_cv)}).",
        f"5. Less: Depreciation for the year = ({rand_fmt(depr_total)}).",
        f"6. Closing Carrying Value = {rand_fmt(open_cv)} + {rand_fmt(additions)} - {rand_fmt(disp_cv)} - {rand_fmt(depr_total)} = {rand_fmt(closing_cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Reconcile down the Vehicles column in Note 3.",
        "Add additions at cost; subtract disposals at carrying value and annual depreciation.",
        "Formula: Opening CV + Additions - Disposals CV - Depr = Closing CV.",
    ]
    return make_fixed_assets_question(
        "26_note_3_vehicles_schedule_complete_column_compilation",
        "Note 3: Vehicles Schedule Complete Column Compilation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Express Couriers Ltd", 1_800_000, closing_cv, 450_000, 2_250_000 + closing_cv),
    )


def _b27_note3_equipment_complete_column(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cost = 500_000
    open_accum = 200_000
    open_cv = open_cost - open_accum  # 300 000
    additions = rng.choice([120_000, 150_000, 180_000])
    disp_cv = rng.choice([25_000, 35_000, 45_000])
    depr_total = rng.choice([55_000, 65_000, 75_000])
    closing_cv = open_cv + additions - disp_cv - depr_total

    prompt = (
        f"In compiling Note 3 for Equipment: Opening carrying value is {rand_fmt(open_cv)}. "
        f"Movements during the year: Additions at cost {rand_fmt(additions)}, Disposals at carrying value ({rand_fmt(disp_cv)}), "
        f"and Depreciation for the year ({rand_fmt(depr_total)}). Calculate the closing Carrying Value at year-end."
    )
    correct = rand_fmt(closing_cv)
    distractors = [
        rand_fmt(open_cv + additions - depr_total),
        rand_fmt(closing_cv + disp_cv),
        rand_fmt(open_cv + additions + disp_cv - depr_total),
    ]
    sol = [
        "1. Equipment Column Movements Formula: Opening Carrying Value + Additions - Disposals CV - Depreciation = Closing Carrying Value.",
        f"2. Calculation: {rand_fmt(open_cv)} + {rand_fmt(additions)} - {rand_fmt(disp_cv)} - {rand_fmt(depr_total)} = {rand_fmt(closing_cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Start with opening carrying value of Equipment.",
        "Add additions, subtract disposals at book value, and subtract annual depreciation.",
        "Ensure the column balances down to closing carrying value.",
    ]
    return make_fixed_assets_question(
        "27_note_3_equipment_schedule_complete_column_compilation",
        "Note 3: Equipment Schedule Complete Column Compilation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Tech Supplies Ltd", 1_500_000, 650_000, closing_cv, 2_150_000 + closing_cv),
    )


def _b28_note3_land_buildings_complete_column(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cost = rng.choice([3_000_000, 4_000_000, 5_000_000])
    additions = rng.choice([600_000, 800_000, 1_000_000])
    closing_cost = open_cost + additions

    prompt = (
        f"In Note 3 for Land & Buildings: Opening carrying value is {rand_fmt(open_cost)}. "
        f"During the year, new factory extensions costing {rand_fmt(additions)} were completed. "
        f"What are the entries for Disposals, Depreciation, and Closing Carrying Value in the Land & Buildings column?"
    )
    correct = (
        f"Disposals: R0; Depreciation: (R0); Closing Carrying Value: {rand_fmt(closing_cost)} "
        "(Land & Buildings are not depreciated and carry zero accumulated depreciation)"
    )
    distractors = [
        f"Disposals: R0; Depreciation: ({rand_fmt(int(round(open_cost * 0.05)))}); Closing Carrying Value: {rand_fmt(closing_cost - int(round(open_cost * 0.05)))}",
        f"Disposals: R0; Depreciation: ({rand_fmt(int(round(open_cost * 0.10)))}); Closing Carrying Value: {rand_fmt(closing_cost - int(round(open_cost * 0.10)))}",
        f"Disposals: ({rand_fmt(additions)}); Depreciation: (R0); Closing Carrying Value: {rand_fmt(open_cost)}",
    ]
    sol = [
        "1. Land & Buildings have an indefinite useful life under GAAP/IFRS and are not depreciated (Depreciation = R0).",
        "2. No property disposals took place during the year (Disposals = R0).",
        f"3. Closing Carrying Value = Opening Cost ({rand_fmt(open_cost)}) + Additions at Cost ({rand_fmt(additions)}) = {rand_fmt(closing_cost)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        'Land & Buildings are never depreciated in Grade 12 Accounting.',
        "Add additions directly to opening cost.",
        "Closing carrying value equals closing cost price.",
    ]
    return make_fixed_assets_question(
        "28_note_3_land_and_buildings_schedule_complete_column_compilation",
        "Note 3: Land & Buildings Schedule Complete Column Compilation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Industrial Parks Ltd", closing_cost, 700_000, 400_000, closing_cost + 1_100_000),
    )


def _b29_note3_cross_casting_totals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    land = rng.choice([3_500_000, 4_500_000])
    veh = rng.choice([750_000, 900_000])
    equip = rng.choice([450_000, 600_000])
    total_cv = land + veh + equip

    prompt = (
        f"In Note 3 (Property, Plant and Equipment) at year-end, the closing carrying values are:\n"
        f"• Land and Buildings: {rand_fmt(land)}\n"
        f"• Vehicles: {rand_fmt(veh)}\n"
        f"• Equipment: {rand_fmt(equip)}\n"
        f"Verify the horizontal cross-casting of the 'Total' column for closing Carrying Value."
    )
    correct = rand_fmt(total_cv)
    distractors = [
        rand_fmt(veh + equip),
        rand_fmt(total_cv + 100_000),
        rand_fmt(total_cv - 100_000),
    ]
    sol = [
        "1. Cross-casting verification: The Total column must exactly equal the horizontal sum of all asset categories.",
        f"2. Calculation: Land & Buildings ({rand_fmt(land)}) + Vehicles ({rand_fmt(veh)}) + Equipment ({rand_fmt(equip)}) = {rand_fmt(total_cv)}.",
        "3. This total must also reconcile downwards through the movements rows of the Total column.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cross-casting means summing horizontally across all columns.",
        "Add Land & Buildings + Vehicles + Equipment.",
        "The horizontal sum must equal the Total column.",
    ]
    return make_fixed_assets_question(
        "29_note_3_cross_casting_horizontal_total_column_verification",
        "Note 3: Cross-Casting Horizontal Total Column Verification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Universal Enterprises Ltd", land, veh, equip, total_cv),
    )


def _b30_balance_sheet_integration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_fa = rng.choice([4_500_000, 5_600_000, 6_800_000])
    fin_assets = rng.choice([500_000, 750_000])
    total_non_current = total_fa + fin_assets

    prompt = (
        f"Note 3 reflects total Property, Plant and Equipment closing Carrying Value of {rand_fmt(total_fa)}. "
        f"The company also holds a Fixed Deposit at Nedbank of {rand_fmt(fin_assets)} maturing in three years. "
        f"How is this presented in the Non-Current Assets section of the Balance Sheet?"
    )
    correct = (
        f"Property, plant and equipment is disclosed at {rand_fmt(total_fa)}, Other financial assets at {rand_fmt(fin_assets)}, "
        f"giving Total Non-Current Assets of {rand_fmt(total_non_current)}"
    )
    distractors = [
        f"Property, plant and equipment is disclosed at historical cost without deducting accumulated depreciation",
        f"Fixed assets are combined with inventory under Current Assets",
        f"Total Non-Current Assets is {rand_fmt(total_fa)} (financial fixed deposits are excluded from Balance Sheet)",
    ]
    sol = [
        "1. Note 3 integrates directly into the Balance Sheet under Non-Current Assets.",
        f"2. Property, plant and equipment is presented strictly at Net Carrying Value ({rand_fmt(total_fa)}).",
        f"3. Long-term fixed deposits (>12 months) are classified as Other Financial Assets ({rand_fmt(fin_assets)}).",
        f"4. Total Non-Current Assets = {rand_fmt(total_fa)} + {rand_fmt(fin_assets)} = {rand_fmt(total_non_current)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carrying value from Note 3 is entered directly on the Balance Sheet.",
        "Non-Current Assets include Fixed Assets and Financial Assets (Fixed Deposits).",
        "Sum Property, Plant and Equipment and Fixed Deposits.",
    ]
    return make_fixed_assets_question(
        "30_balance_sheet_integration_carrying_value_under_non_current_assets",
        "Balance Sheet Integration: Carrying Value Under Non-Current Assets",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Corporate Holdings Ltd", total_fa // 2, total_fa // 3, total_fa - (total_fa // 2) - (total_fa // 3), total_fa),
    )


def _b31_reconstructing_additions_from_cv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cv = rng.choice([500_000, 600_000, 700_000])
    disp_cv = rng.choice([40_000, 60_000, 80_000])
    depr = rng.choice([80_000, 100_000, 120_000])
    closing_cv = rng.choice([650_000, 750_000, 850_000])

    # closing_cv = open_cv + additions - disp_cv - depr
    # additions = closing_cv - open_cv + disp_cv + depr
    additions = closing_cv - open_cv + disp_cv + depr

    prompt = (
        f"An accountant is reconstructing missing figures in Note 3 for Vehicles:\n"
        f"• Carrying value at beginning of year: {rand_fmt(open_cv)}\n"
        f"• Disposals at carrying value: ({rand_fmt(disp_cv)})\n"
        f"• Depreciation for the year: ({rand_fmt(depr)})\n"
        f"• Carrying value at end of year: {rand_fmt(closing_cv)}\n"
        f"Calculate the missing 'Additions at cost' for the year."
    )
    correct = rand_fmt(additions)
    distractors = [
        rand_fmt(closing_cv - open_cv),
        rand_fmt(additions - disp_cv),
        rand_fmt(additions + depr),
    ]
    sol = [
        "1. Note 3 Formula: Opening CV + Additions - Disposals CV - Depreciation = Closing CV.",
        f"2. Rearrange to solve for Additions: Additions = Closing CV ({rand_fmt(closing_cv)}) - Opening CV ({rand_fmt(open_cv)}) + Disposals CV ({rand_fmt(disp_cv)}) + Depreciation ({rand_fmt(depr)}).",
        f"3. Calculation: {rand_fmt(closing_cv)} - {rand_fmt(open_cv)} + {rand_fmt(disp_cv)} + {rand_fmt(depr)} = {rand_fmt(additions)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Rearrange the Note 3 formula to make Additions the subject.",
        "Additions = Closing CV - Opening CV + Disposals CV + Depreciation.",
        "Verify your answer by adding it back into Note 3.",
    ]
    return make_fixed_assets_question(
        "31_reconstructing_missing_additions_at_cost_from_carrying_value",
        "Reconstructing Missing Additions at Cost from Carrying Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Logistics Transport Ltd", 1_500_000, closing_cv, 400_000, 1_900_000 + closing_cv),
    )


def _b32_reconstructing_disposals_cv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cv = rng.choice([700_000, 800_000, 900_000])
    additions = rng.choice([250_000, 300_000, 350_000])
    depr = rng.choice([100_000, 120_000, 140_000])
    closing_cv = rng.choice([750_000, 850_000, 950_000])

    # closing_cv = open_cv + additions - disp_cv - depr
    # disp_cv = open_cv + additions - depr - closing_cv
    disp_cv = open_cv + additions - depr - closing_cv

    prompt = (
        f"The Equipment column in Note 3 contains a missing figure for Disposals:\n"
        f"• Opening carrying value: {rand_fmt(open_cv)}\n"
        f"• Additions at cost: {rand_fmt(additions)}\n"
        f"• Depreciation for the year: ({rand_fmt(depr)})\n"
        f"• Closing carrying value: {rand_fmt(closing_cv)}\n"
        f"Calculate the missing 'Disposals at carrying value' figure."
    )
    correct = f"({rand_fmt(disp_cv)}) in brackets"
    distractors = [
        f"({rand_fmt(disp_cv + 20_000)})",
        f"({rand_fmt(open_cv + additions - closing_cv)}) (failing to subtract depreciation)",
        f"({rand_fmt(disp_cv // 2)})",
    ]
    sol = [
        "1. Note 3 Formula: Opening CV + Additions - Disposals CV - Depreciation = Closing CV.",
        f"2. Rearrange: Disposals CV = Opening CV ({rand_fmt(open_cv)}) + Additions ({rand_fmt(additions)}) - Depreciation ({rand_fmt(depr)}) - Closing CV ({rand_fmt(closing_cv)}).",
        f"3. Calculation: {rand_fmt(open_cv + additions - depr)} - {rand_fmt(closing_cv)} = {rand_fmt(disp_cv)}.",
        f"4. Disclosed in Note 3 in brackets: ({rand_fmt(disp_cv)}).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Formula: Disposals CV = Opening CV + Additions - Depreciation - Closing CV.",
        "Calculate the total before disposals, then subtract the closing carrying value.",
        "Disposals are always entered in brackets.",
    ]
    return make_fixed_assets_question(
        "32_reconstructing_missing_disposals_carrying_value_from_movements",
        "Reconstructing Missing Disposals Carrying Value from Movements",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Commercial Printing Ltd", 1_800_000, 600_000, closing_cv, 2_400_000 + closing_cv),
    )


def _b33_reconstructing_depreciation_from_accum(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_accum = rng.choice([200_000, 250_000, 300_000])
    disp_accum = rng.choice([60_000, 80_000, 100_000])
    closing_accum = rng.choice([260_000, 320_000, 380_000])

    # closing_accum = open_accum - disp_accum + depr_year
    # depr_year = closing_accum - open_accum + disp_accum
    depr_year = closing_accum - open_accum + disp_accum

    prompt = (
        f"An accountant needs to determine the annual depreciation expense for Vehicles from the ledger balances:\n"
        f"• Accumulated depreciation at start of year: {rand_fmt(open_accum)}\n"
        f"• Accumulated depreciation on vehicle sold during the year (transferred to Asset Disposal): {rand_fmt(disp_accum)}\n"
        f"• Accumulated depreciation at end of year: {rand_fmt(closing_accum)}\n"
        f"Calculate the total depreciation for the year debited to the Income Statement."
    )
    correct = rand_fmt(depr_year)
    distractors = [
        rand_fmt(closing_accum - open_accum),
        rand_fmt(depr_year - disp_accum),
        rand_fmt(closing_accum + disp_accum),
    ]
    sol = [
        "1. Accumulated Depreciation Ledger Reconciliation:",
        "   Closing Accum Depr = Opening Accum Depr - Disposed Asset Accum Depr + Annual Depreciation.",
        f"2. Rearrange: Annual Depreciation = Closing Accum ({rand_fmt(closing_accum)}) - Opening Accum ({rand_fmt(open_accum)}) + Disposed Accum ({rand_fmt(disp_accum)}).",
        f"3. Calculation: {rand_fmt(closing_accum)} - {rand_fmt(open_accum)} + {rand_fmt(disp_accum)} = {rand_fmt(depr_year)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Accumulated depreciation increases with current depreciation and decreases with disposals.",
        "Formula: Depreciation = Closing Accum - Opening Accum + Disposed Accum.",
        "Add back the depreciation that was removed on disposal.",
    ]
    return make_fixed_assets_question(
        "33_reconstructing_missing_total_depreciation_from_accumulated_balances",
        "Reconstructing Missing Total Depreciation from Accumulated Balances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Vehicles Ledger Account", 900_000, "Accumulated Depreciation Reconciliation", closing_accum, 900_000 - closing_accum),
    )


def _b34_reconstructing_opening_cv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    additions = rng.choice([150_000, 200_000, 250_000])
    disp_cv = rng.choice([35_000, 45_000, 55_000])
    depr = rng.choice([75_000, 90_000, 105_000])
    closing_cv = rng.choice([550_000, 650_000, 750_000])

    # closing_cv = open_cv + additions - disp_cv - depr
    # open_cv = closing_cv - additions + disp_cv + depr
    open_cv = closing_cv - additions + disp_cv + depr

    prompt = (
        f"The beginning Carrying Value for Equipment was lost in a data migration. The remaining Note 3 entries show:\n"
        f"• Additions at cost: {rand_fmt(additions)}\n"
        f"• Disposals at carrying value: ({rand_fmt(disp_cv)})\n"
        f"• Depreciation for the year: ({rand_fmt(depr)})\n"
        f"• Closing carrying value: {rand_fmt(closing_cv)}\n"
        f"Reconstruct the missing 'Carrying value at beginning of year'."
    )
    correct = rand_fmt(open_cv)
    distractors = [
        rand_fmt(closing_cv + additions - disp_cv - depr),
        rand_fmt(closing_cv - additions),
        rand_fmt(open_cv + 50_000),
    ]
    sol = [
        "1. Reverse the Note 3 movements from the closing carrying value.",
        f"2. Formula: Opening CV = Closing CV ({rand_fmt(closing_cv)}) - Additions ({rand_fmt(additions)}) + Disposals CV ({rand_fmt(disp_cv)}) + Depreciation ({rand_fmt(depr)}).",
        f"3. Calculation: {rand_fmt(closing_cv)} - {rand_fmt(additions)} + {rand_fmt(disp_cv)} + {rand_fmt(depr)} = {rand_fmt(open_cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Work backwards from closing carrying value.",
        "Subtract additions, add back disposals, and add back depreciation.",
        "Formula: Closing CV - Additions + Disposals CV + Depreciation = Opening CV.",
    ]
    return make_fixed_assets_question(
        "34_reconstructing_missing_opening_carrying_value_from_closing_balances",
        "Reconstructing Missing Opening Carrying Value from Closing Balances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Manufacturing Plant Ltd", 1_600_000, 500_000, closing_cv, 2_100_000 + closing_cv),
    )


def _b35_reconstructing_disposal_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cost = rng.choice([700_000, 850_000, 1_000_000])
    add_cost = rng.choice([200_000, 280_000, 350_000])
    closing_cost = rng.choice([750_000, 920_000, 1_100_000])

    # closing_cost = open_cost + add_cost - sold_cost
    # sold_cost = open_cost + add_cost - closing_cost
    sold_cost = open_cost + add_cost - closing_cost

    prompt = (
        f"The Vehicles cost price account reflects:\n"
        f"• Opening balance at cost: {rand_fmt(open_cost)}\n"
        f"• Additions at cost during the year: {rand_fmt(add_cost)}\n"
        f"• Closing balance at cost: {rand_fmt(closing_cost)}\n"
        f"Calculate the original cost price of the vehicle sold during the year."
    )
    correct = rand_fmt(sold_cost)
    distractors = [
        rand_fmt(open_cost + add_cost),
        rand_fmt(sold_cost + 50_000),
        rand_fmt(open_cost - closing_cost),
    ]
    sol = [
        "1. Fixed Asset Cost Account Formula: Opening Cost + Additions - Disposals Cost = Closing Cost.",
        f"2. Rearrange: Disposals Cost = Opening Cost ({rand_fmt(open_cost)}) + Additions ({rand_fmt(add_cost)}) - Closing Cost ({rand_fmt(closing_cost)}).",
        f"3. Calculation: {rand_fmt(open_cost + add_cost)} - {rand_fmt(closing_cost)} = {rand_fmt(sold_cost)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Sum opening cost and additions to find total assets available.",
        "Subtract closing cost to find the cost of the asset sold.",
        "Formula: Opening Cost + Additions - Closing Cost = Sold Cost.",
    ]
    return make_fixed_assets_question(
        "35_reconstructing_missing_disposal_cost_price_from_asset_records",
        "Reconstructing Missing Disposal Cost Price from Asset Records",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Sold Vehicle Cost", sold_cost, "Cost Price Reconciliation", 0, sold_cost),
    )


def _b36_reconstructing_disposal_accum_depr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([150_000, 180_000, 220_000, 250_000])
    cv = rng.choice([35_000, 45_000, 55_000, 65_000])
    accum = cost - cv

    prompt = (
        f"A machine originally costing {rand_fmt(cost)} was sold during the year. "
        f"The Disposals line in Note 3 shows this machine at a carrying value of ({rand_fmt(cv)}). "
        f"Calculate the total Accumulated Depreciation on this machine up to the date of disposal."
    )
    correct = rand_fmt(accum)
    distractors = [
        rand_fmt(cost + cv),
        rand_fmt(cost),
        rand_fmt(accum - 10_000),
    ]
    sol = [
        "1. Relationship: Cost Price - Accumulated Depreciation = Carrying Value.",
        f"2. Rearrange: Accumulated Depreciation = Cost Price ({rand_fmt(cost)}) - Carrying Value ({rand_fmt(cv)}).",
        f"3. Calculation: {rand_fmt(cost)} - {rand_fmt(cv)} = {rand_fmt(accum)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carrying value is Cost minus Accumulated Depreciation.",
        "Subtract carrying value from original cost.",
        "This is the amount transferred from Accumulated Depreciation to Asset Disposal.",
    ]
    return make_fixed_assets_question(
        "36_reconstructing_missing_disposal_accumulated_depreciation",
        "Reconstructing Missing Disposal Accumulated Depreciation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Disposed Machine", cost, "Cost vs Book Value", accum, cv),
    )


def _b37_reconstructing_purchase_date(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([240_000, 360_000, 480_000])
    rate = 20  # 20% p.a. on cost
    months = rng.choice([3, 6, 8, 9])
    pro_rata_depr = int(round(cost * (rate / 100) * (months / 12)))

    # Year end 28 February
    month_names = {3: "1 December", 6: "1 September", 8: "1 July", 9: "1 June"}
    correct_date = month_names[months]

    prompt = (
        f"A company with a financial year ending on 28 February purchased new equipment costing {rand_fmt(cost)}. "
        f"Depreciation is written off at 20% p.a. on the straight-line method. "
        f"The pro-rata depreciation recorded on this equipment for the current financial year was {rand_fmt(pro_rata_depr)}. "
        f"On what date was this equipment purchased?"
    )
    correct = f"{correct_date} ({months} months of depreciation)"
    distractors = [
        f"1 March (Full 12 months)",
        f"1 October ({months - 1} months)",
        f"1 January (2 months)",
    ]
    sol = [
        f"1. Annual Full-Year Depreciation = {rand_fmt(cost)} × 20% = {rand_fmt(int(round(cost * 0.20)))}.",
        f"2. Months in service = (Actual Depreciation ÷ Annual Depreciation) × 12.",
        f"3. Calculation: ({rand_fmt(pro_rata_depr)} ÷ {rand_fmt(int(round(cost * 0.20)))}) × 12 = {months} months.",
        f"4. Counting back {months} months from 28 February gives the acquisition date: {correct_date}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate a full year's depreciation first.",
        "Divide actual depreciation by full-year depreciation to find the fraction of the year.",
        "Multiply by 12 to find months, then count backwards from 28 February.",
    ]
    return make_fixed_assets_question(
        "37_reconstructing_missing_addition_purchase_date_from_pro_rata_depreciation",
        "Reconstructing Addition Purchase Date from Pro-Rata Depreciation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Equipment Addition", cost, f"20% SL ({months} months)", pro_rata_depr, cost - pro_rata_depr),
    )


def _b38_insurance_adequacy_book_vs_replacement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([300_000, 400_000, 500_000])
    accum = int(round(cost * 0.70))
    book_val = cost - accum
    replacement_val = int(round(cost * 1.35))

    prompt = (
        f"A factory delivery truck has an historical cost of {rand_fmt(cost)} and accumulated depreciation of {rand_fmt(accum)} "
        f"(Carrying Value = {rand_fmt(book_val)}). Due to inflation and exchange rate depreciation, buying an equivalent brand-new replacement "
        f"would cost {rand_fmt(replacement_val)}. For insurance risk management, explain the difference between Book Value and Replacement Value."
    )
    correct = (
        f"Book Value ({rand_fmt(book_val)}) reflects depreciated historical cost for accounting records; "
        f"Insurance must be based on Current Replacement Value ({rand_fmt(replacement_val)}) to ensure the business can replace the asset if destroyed"
    )
    distractors = [
        f"Assets must always be insured strictly for their accounting Book Value ({rand_fmt(book_val)}) under GAAP regulations",
        f"Insurance companies legally refuse to insure any asset whose replacement value exceeds its historical cost",
        f"Book value and replacement value are identical concepts under IFRS",
    ]
    sol = [
        "1. Accounting Book Value reflects historical cost minus accumulated depreciation for financial reporting.",
        "2. Insurance Replacement Value is the current market price to replace the asset with a new equivalent.",
        "3. Insuring only for book value leads to severe under-insurance and application of the Average Clause penalty in a claim.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Book value is historical depreciated cost.",
        "Replacement value is what it costs to buy a new one today.",
        "Assets must be insured for current replacement value to avoid under-insurance.",
    ]
    return make_fixed_assets_question(
        "38_insurance_adequacy_book_value_vs_current_replacement_value",
        "Insurance Adequacy: Book Value vs Current Replacement Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Commercial Truck", cost, "Insurance Valuation", accum, book_val),
    )


def _b39_insurance_average_clause(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    var = rng.choice([800_000, 1_000_000, 1_200_000])  # Value at risk (replacement value)
    sum_ins = int(round(var * 0.75))  # Insured for only 75%
    loss = rng.choice([200_000, 300_000, 400_000])  # Partial loss from fire

    payout = int(round((sum_ins / var) * loss))
    shortfall = loss - payout

    prompt = (
        f"A warehouse holding machinery with a current replacement value of {rand_fmt(var)} is insured for only {rand_fmt(sum_ins)}. "
        f"A fire causes partial damage of {rand_fmt(loss)}. Applying the Average Clause formula, "
        f"calculate the insurance claim payout that the insurance company will pay."
    )
    correct = (
        f"Insurance Payout is {rand_fmt(payout)} (Formula: [Sum Insured ÷ Value at Risk] × Actual Loss; "
        f"the business suffers an under-insurance shortfall of {rand_fmt(shortfall)})"
    )
    distractors = [
        f"Insurance Payout is {rand_fmt(loss)} (full damage payout)",
        f"Insurance Payout is {rand_fmt(sum_ins)}",
        f"Insurance Payout is R0 because under-insured policies are completely void",
    ]
    sol = [
        "1. Average Clause Formula: Payout = (Sum Insured ÷ Value at Risk) × Actual Loss.",
        f"2. Calculation: ({rand_fmt(sum_ins)} ÷ {rand_fmt(var)}) × {rand_fmt(loss)} = 75% × {rand_fmt(loss)} = {rand_fmt(payout)}.",
        f"3. Because the owner under-insured the property by 25%, the insurer pays only 75% of the damage.",
        f"4. The remaining shortfall of {rand_fmt(shortfall)} must be borne by the business as an uninsured loss.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Average Clause: (Sum Insured / Value at Risk) × Actual Loss.",
        "The business is under-insured and only receives a proportionate payout.",
        "Multiply the loss by the ratio of sum insured to total value.",
    ]
    return make_fixed_assets_question(
        "39_insurance_average_clause_calculation_under_insurance",
        "Insurance Average Clause: Under-Insurance Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Insured Machinery", var, "Average Clause (75% covered)", loss - payout, payout),
    )


def _b40_insurance_full_coverage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    var = rng.choice([500_000, 600_000, 800_000])
    sum_ins = var  # Fully insured
    loss = rng.choice([150_000, 220_000, 300_000])

    prompt = (
        f"A business insured its equipment for {rand_fmt(sum_ins)}, which exactly equals its full market replacement value. "
        f"Storm damage causes verified repairs and replacement losses of {rand_fmt(loss)}. "
        f"How much will the insurance company pay out?"
    )
    correct = (
        f"Full payout of {rand_fmt(loss)} (100% of the actual loss is covered because the asset was not under-insured)"
    )
    distractors = [
        f"Payout of {rand_fmt(sum_ins)} (the entire insured amount is paid out)",
        f"Payout of {rand_fmt(int(round(loss * 0.80)))} due to mandatory 20% insurance deductible",
        f"Payout of R0 because storm damage is classified as an act of nature",
    ]
    sol = [
        "1. When Sum Insured equals or exceeds Value at Risk, the Average Clause does NOT apply.",
        f"2. The insurer indemnifies the insured for 100% of the actual loss suffered = {rand_fmt(loss)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The business is 100% fully insured.",
        "The Average Clause only penalizes under-insurance.",
        "The payout equals the full actual loss.",
    ]
    return make_fixed_assets_question(
        "40_insurance_full_coverage_claim_payout_calculation",
        "Insurance: Full Coverage Claim Payout Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Fully Insured Equipment", var, "100% Full Insurance Coverage", 0, loss),
    )


def _b41_insurance_shortfall_loss(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_loss = rng.choice([200_000, 250_000, 300_000])
    payout = int(round(actual_loss * 0.70))  # 70% payout
    shortfall = actual_loss - payout

    prompt = (
        f"Following a burglary, a company suffered inventory and computer losses of {rand_fmt(actual_loss)}. "
        f"Due to under-insurance, the insurance company paid out only {rand_fmt(payout)}. "
        f"How must the shortfall loss of {rand_fmt(shortfall)} be treated in the financial statements?"
    )
    correct = (
        f"Recognized as an operating expense in the Statement of Comprehensive Income: Debit Loss from Burglary/Under-insurance {rand_fmt(shortfall)}"
    )
    distractors = [
        f"Capitalised as an intangible asset to be amortised over ten years",
        f"Carried forward as a receivable from SARS on the VAT 201 return",
        f"Deducted directly from share capital without affecting net profit",
    ]
    sol = [
        f"1. Actual Loss ({rand_fmt(actual_loss)}) - Insurance Indemnity ({rand_fmt(payout)}) = Uninsured Shortfall ({rand_fmt(shortfall)}).",
        "2. The unrecovered loss represents a permanent loss of economic value.",
        f"3. General Ledger Entry: Debit Loss on Burglary (operating expense in Income Statement) with {rand_fmt(shortfall)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The shortfall is the uncompensated portion of the loss.",
        "Uncompensated losses are expensed in the Income Statement.",
        "It directly reduces the Net Profit for the year.",
    ]
    return make_fixed_assets_question(
        "41_insurance_payout_shortfall_loss_recording",
        "Insurance: Payout Shortfall Loss Recording",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Uninsured Burglary Loss", actual_loss, "Under-Insurance Shortfall", shortfall, payout),
    )


def _b42_cash_flow_disposals_investing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = 200_000
    accum = 120_000
    cv = cost - accum  # 80 000
    cash_proceeds = rng.choice([75_000, 95_000, 110_000])

    prompt = (
        f"A delivery vehicle (Cost {rand_fmt(cost)}, Carrying Value {rand_fmt(cv)}) was sold for {rand_fmt(cash_proceeds)} cash. "
        f"In the Cash Flow Statement under Cash Flows from Investing Activities, at what amount is this transaction disclosed?"
    )
    correct = (
        f"Proceeds from sale of tangible assets: {rand_fmt(cash_proceeds)} (cash inflow); "
        "the Cash Flow Statement records actual CASH PROCEEDS received, NOT carrying value or profit/loss"
    )
    distractors = [
        f"Proceeds from sale of tangible assets: {rand_fmt(cv)} (carrying value)",
        f"Proceeds from sale of tangible assets: {rand_fmt(cost)} (historical cost)",
        f"Proceeds from sale of tangible assets: R{abs(cash_proceeds - cv):,} (profit or loss on sale)",
    ]
    sol = [
        "1. Cash Flow Statement Rule: Cash Flows from Investing Activities report actual CASH INFLOWS and OUTFLOWS.",
        f"2. The cash received from the buyer was {rand_fmt(cash_proceeds)}.",
        f"3. Therefore, Note/Line: 'Proceeds from the sale of fixed assets' = {rand_fmt(cash_proceeds)} (positive cash inflow).",
        "4. Note 3 records Carrying Value, the Income Statement records Profit/Loss, and the Cash Flow Statement records Cash Proceeds.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cash Flow Statement reflects actual cash received.",
        "The actual cash received was the selling price.",
        "Do not confuse cash proceeds with carrying value or profit on sale.",
    ]
    return make_fixed_assets_question(
        "42_impact_of_asset_disposals_on_cash_flow_statement_investing_activities",
        "Cash Flow Statement: Asset Disposals Under Investing Activities",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Fleet Disposals Ltd", 1_800_000, 600_000, 400_000, 2_800_000),
    )


def _b43_cash_flow_additions_investing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cash_additions = rng.choice([350_000, 450_000, 600_000])

    prompt = (
        f"During the year, a company paid {rand_fmt(cash_additions)} cash for additions to factory machinery and delivery trucks. "
        f"How is this transaction presented in the Cash Flow Statement?"
    )
    correct = (
        f"Cash outflow under Investing Activities: 'Purchase of tangible assets' ({rand_fmt(cash_additions)}) in brackets"
    )
    distractors = [
        f"Cash outflow under Operating Activities: 'Cash generated from operations' ({rand_fmt(cash_additions)})",
        f"Cash inflow under Financing Activities: 'Additions to capital' {rand_fmt(cash_additions)}",
        f"Non-cash movement omitted entirely from the Cash Flow Statement",
    ]
    sol = [
        "1. Capital expenditure to acquire fixed assets represents an investment in long-term productive capacity.",
        f"2. Cash paid to purchase fixed assets is disclosed under Cash Flows from Investing Activities as ({rand_fmt(cash_additions)}).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Purchasing fixed assets is an Investing Activity.",
        "Paying cash for assets is a cash outflow (shown in brackets).",
        "Label: Purchase of tangible assets / Capital expenditure.",
    ]
    return make_fixed_assets_question(
        "43_impact_of_asset_additions_on_cash_flow_statement_investing_activities",
        "Cash Flow Statement: Asset Additions Under Investing Activities",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Capital Investments Ltd", 2_000_000, cash_additions, 500_000, 2_500_000 + cash_additions),
    )


def _b44_fixed_asset_turnover_ratio(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales = rng.choice([6_000_000, 8_000_000, 10_000_000])
    fa_cv = rng.choice([2_000_000, 2_500_000])
    ratio = round(sales / fa_cv, 1)
    ratio_str = f"{ratio:.1f}".replace(".", ",") + " times"

    prompt = (
        f"A commercial manufacturing company achieved total Sales revenue of {rand_fmt(sales)} during the year. "
        f"Its total Property, Plant and Equipment (Carrying Value) at year-end was {rand_fmt(fa_cv)}. "
        f"Calculate the Fixed Asset Turnover Ratio."
    )
    correct = f"{ratio_str} (Sales ÷ Total Fixed Assets)"
    distractors = [
        f"{round(fa_cv / sales, 2):.2f}".replace(".", ",") + " times (Inverting the formula)",
        f"{int(round((fa_cv / sales) * 100))}%",
        f"{ratio * 2:.1f}".replace(".", ",") + " times",
    ]
    sol = [
        "1. Fixed Asset Turnover Ratio Formula: Sales ÷ Total Fixed Assets (Carrying Value).",
        f"2. Calculation: {rand_fmt(sales)} ÷ {rand_fmt(fa_cv)} = {ratio_str}.",
        "3. Interpretation: Indicates how many Rands of sales are generated for every R1 invested in fixed assets.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Formula: Sales divided by Total Fixed Assets (Carrying Value).",
        "The ratio is expressed in 'times'.",
        "Higher turnover indicates more efficient use of productive assets.",
    ]
    return make_fixed_assets_question(
        "44_fixed_asset_turnover_ratio_evaluation",
        "Financial Indicator: Fixed Asset Turnover Ratio Evaluation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Production Enterprises Ltd", fa_cv // 2, fa_cv // 3, fa_cv - (fa_cv // 2) - (fa_cv // 3), fa_cv),
    )


def _b45_payback_period_capital_budgeting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([600_000, 800_000, 1_000_000])
    annual_inflow = rng.choice([200_000, 250_000])
    years = round(cost / annual_inflow, 1)
    years_str = f"{years:.1f}".replace(".", ",") + " years"

    prompt = (
        f"A company is evaluating the purchase of a new automated packaging machine costing {rand_fmt(cost)}. "
        f"The machine is expected to generate net annual cash savings and inflows of {rand_fmt(annual_inflow)} per year. "
        f"Calculate the Payback Period for this capital investment."
    )
    correct = years_str
    distractors = [
        f"{round(annual_inflow / cost, 2):.2f}".replace(".", ",") + " years",
        f"{years * 2:.1f}".replace(".", ",") + " years",
        f"{years - 1:.1f}".replace(".", ",") + " years",
    ]
    sol = [
        "1. Payback Period Formula: Initial Capital Investment Cost ÷ Annual Net Cash Inflow.",
        f"2. Calculation: {rand_fmt(cost)} ÷ {rand_fmt(annual_inflow)} = {years_str}.",
        "3. Management evaluates this against target investment thresholds to assess liquidity recovery.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Payback period = Investment cost divided by annual cash inflow.",
        "Measures how many years it takes to recoup the initial cash spent.",
        "Divide total machine cost by annual savings.",
    ]
    return make_fixed_assets_question(
        "45_capital_budgeting_payback_period_new_fixed_asset_investment",
        "Capital Budgeting: Payback Period for Fixed Asset Investment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Packaging Machine Investment", cost, "Payback Period", 0, cost),
    )


def _b46_internal_control_physical_verification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "An internal auditor conducts a surprise annual fixed asset audit of a transport and logistics firm. "
        "Which internal control procedure is essential to ensure that assets recorded in the Asset Register physically exist "
        "and are properly accounted for?"
    )
    correct = (
        "Conducting regular physical inspections by independent staff, verifying asset serial numbers and physical condition "
        "against the Asset Register, and investigating any unrecorded disposals or missing equipment immediately"
    )
    distractors = [
        "Assuming all assets exist without physical inspection as long as depreciation has been calculated mathematically",
        "Relying entirely on the managing director's verbal assurance without inspecting warehouse vehicles",
        "Updating the Asset Register only once every ten years when the company undergoes statutory re-registration",
    ]
    sol = [
        "1. Internal control requires independent verification between accounting records and disk/yard reality.",
        "2. Regular physical asset counts detect: theft, unrecorded scrapings, obsolete equipment, and neglected maintenance.",
        "3. Discrepancies must be reconciled by adjusting the Asset Register and General Ledger.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Physical inspection by independent staff is essential.",
        "Match serial numbers to the asset register cards.",
        "Investigate missing assets immediately to prevent fraud.",
    ]
    return make_fixed_assets_question(
        "46_internal_control_physical_verification_against_asset_register",
        "Internal Control: Physical Verification Against Asset Register",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Asset Register Audit", 1_000_000, "Physical Verification Protocol", 400_000, 600_000),
    )


def _b47_internal_control_barcode_tagging(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "To prevent fixed asset misappropriation and streamline asset register updates, which technology-based "
        "internal control system is widely implemented by modern corporate entities?"
    )
    correct = (
        "Attaching tamper-evident electronic barcode or RFID tags to all movable assets, logging departmental custodianship, "
        "and requiring signed transfer notes for any inter-branch asset movements"
    )
    distractors = [
        "Allowing employees to borrow company laptops and power tools indefinitely without logging serial numbers",
        "Removing serial number plates to protect manufacturer intellectual property",
        "Recording all asset purchases anonymously on a whiteboard in the staff canteen",
    ]
    sol = [
        "1. Barcode/RFID asset tagging uniquely identifies each item of equipment.",
        "2. Departmental custodianship establishes clear individual accountability.",
        "3. Transfer authorization notes prevent unauthorized relocation or theft.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Tamper-proof barcode or RFID tags identify each asset.",
        "Departmental transfer notes track movement.",
        "Accountability deters employee theft.",
    ]
    return make_fixed_assets_question(
        "47_internal_control_electronic_barcode_tagging_and_movement_logs",
        "Internal Control: Electronic Barcode Tagging & Movement Logs",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Tagged Fixed Assets", 800_000, "RFID & Barcode Asset Tagging", 300_000, 500_000),
    )


def _b48_king_iv_ethical_asset_stewardship(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A senior executive director instructs the transport manager to transfer an executive company vehicle "
        "(Carrying Value R280 000; market value R350 000) to the director's spouse for a nominal payment of R20 000. "
        "Evaluate this transaction in terms of King IV ethical governance, related-party disclosure, and fiduciary duties."
    )
    correct = (
        "Unacceptable and unethical: Directors owe a fiduciary duty of loyalty; selling company assets to related parties "
        "at below market value constitutes misappropriation of shareholder wealth, requires audit committee approval, "
        "and must be fully disclosed as a related-party transaction at arms-length value"
    )
    distractors = [
        "Acceptable practice: Executive directors are legally entitled to purchase company assets at a 90% discount as an executive bonus",
        "Permissible provided the company uses the R20 000 proceeds to buy fuel for other company cars",
        "Permissible under King IV provided the director promises not to sell the car for two years",
    ]
    sol = [
        "1. Fiduciary Duties: Directors must act in good faith and in the best interests of the company and all shareholders.",
        "2. Related-Party Transactions: Assets sold to directors or family members must take place at fair market value (arms-length).",
        "3. Transferring an asset worth R350 000 for R20 000 breaches King IV ethical stewardship and constitutes corporate fraud.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Directors must act in the best interests of the company.",
        "Company assets cannot be sold to directors at undervalue.",
        "King IV requires arms-length pricing and full related-party disclosure.",
    ]
    return make_fixed_assets_question(
        "48_king_iv_ethical_stewardship_and_preventing_asset_misappropriation",
        "King IV Governance: Ethical Stewardship & Asset Misappropriation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Executive Vehicle", 500_000, "King IV Ethical Stewardship", 220_000, 280_000),
    )


def _b49_king_iv_environmental_e_waste(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A financial institution replaces 500 obsolete desktop computers, servers, and lithium battery power packs. "
        "To avoid disposal fees, an operations supervisor recommends dumping the electronic waste at a public municipal landfill. "
        "Evaluate this proposal under the National Environmental Management Act (NEMA) and King IV corporate citizenship."
    )
    correct = (
        "Unlawful and unethical: hazardous e-waste must be recycled through licensed, certified e-waste recyclers "
        "with compliance certificates under NEMA and King IV"
    )
    distractors = [
        "Sound commercial practice: dumping obsolete IT hardware at a landfill avoids recycling costs and maximizes short-term net profit",
        "Permissible under NEMA provided the company buries all lithium battery packs and circuit boards at least two metres underground",
        "Permissible under King IV provided the obsolete computers are delivered to the municipal landfill during off-peak nighttime hours",
    ]
    sol = [
        "1. King IV Principle 3 requires entities to act as responsible corporate citizens regarding the environment and society.",
        "2. Electronic waste contains toxic chemicals that contaminate soil and groundwater.",
        "3. Under NEMA and environmental regulations, e-waste must be disposed of through licensed, certified electronic recycling partners.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "King IV governance requires environmental responsibility.",
        "E-waste contains hazardous toxic metals.",
        "Certified recycling is legally mandatory under environmental laws.",
    ]
    return make_fixed_assets_question(
        "49_king_iv_environmental_responsibility_disposal_of_electronic_e_waste",
        "King IV Governance: Environmental Disposal of E-Waste",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Obsolete E-Waste", 600_000, "NEMA & King IV Green Disposal", 599_999, 1),
    )


def _b50_master_comprehensive_fixed_assets_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Full capstone scenario
    land = 3_000_000
    land_add = 500_000
    land_closing = land + land_add

    # Vehicles: Opening cost 800k, accum 320k -> CV = 480k
    # Additions 240k (6 months @ 20% = 24k)
    # Disposed cost 160k, accum to sale 100k -> CV = 60k (depr on sold up to date of sale = 16k)
    # Remaining cost = 640k @ 20% = 128k
    # Total depr vehicles = 128k + 24k + 16k = 168k
    # Closing CV vehicles = 480k + 240k - 60k - 168k = 492k

    # Total carrying value = 3 500k + 492k = 3 992k
    prompt = (
        "A comprehensive fixed assets audit of Soweto Commercial Logistics Ltd for the financial year ended 28 February 20.5 reveals:\n"
        "• Land and Buildings: Opening cost R3 000 000; additions to factory warehouse completed on 1 October costing R500 000.\n"
        "• Vehicles: Opening Cost R800 000, Opening Accumulated Depreciation R320 000 (Carrying value R480 000).\n"
        "  - On 1 September, an old vehicle costing R160 000 (accumulated depreciation up to 1 September R100 000) was sold for R75 000 cash.\n"
        "  - On 1 September, a new vehicle costing R240 000 was purchased for cash.\n"
        "  - Depreciation is calculated at 20% p.a. on the straight-line method.\n"
        "Calculate the total annual depreciation on Vehicles, the closing carrying value of Vehicles, "
        "and the total Property, Plant and Equipment Carrying Value in Note 3."
    )
    correct = (
        "Vehicles Depreciation: (R168 000); Vehicles Closing Carrying Value: R492 000; "
        "Total Property, Plant & Equipment Closing Carrying Value: R3 992 000 (Land & Buildings R3 500 000 + Vehicles R492 000)"
    )
    distractors = [
        "Vehicles Depreciation: (R128 000); Vehicles Closing Carrying Value: R532 000; Total Note 3 Carrying Value: R4 032 000",
        "Vehicles Depreciation: (R200 000); Vehicles Closing Carrying Value: R460 000; Total Note 3 Carrying Value: R3 960 000",
        "Vehicles Depreciation: (R160 000); Vehicles Closing Carrying Value: R500 000; Total Note 3 Carrying Value: R4 000 000",
    ]
    sol = [
        "1. Land and Buildings: Opening R3 000 000 + Additions R500 000 = Closing Carrying Value R3 500 000 (zero depreciation).",
        "2. Vehicles Depreciation breakdown (20% straight-line):",
        "   - Sold vehicle (6 months: 1 Mar to 1 Sep): R160 000 × 20% × 6/12 = R16 000.",
        "   - New vehicle addition (6 months: 1 Sep to 28 Feb): R240 000 × 20% × 6/12 = R24 000.",
        "   - Remaining vehicles (full 12 months): (R800 000 - R160 000) × 20% = R640 000 × 20% = R128 000.",
        "   Total Vehicles Depreciation for the year = R16 000 + R24 000 + R128 000 = R168 000.",
        "3. Vehicles Closing Carrying Value = Opening CV (R480 000) + Additions (R240 000) - Disposals CV (R60 000) - Depreciation (R168 000) = R492 000.",
        "4. Total Note 3 Property, Plant and Equipment = Land & Buildings (R3 500 000) + Vehicles (R492 000) = R3 992 000.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate vehicle depreciation across all three components: sold (6 months), new (6 months), and remaining (12 months).",
        "Evaluate Disposals are entered in Note 3 at carrying value (R160 000 - R100 000 carefully and verify the Rand amount.",
        "Sum Land & Buildings and Vehicles for total Note 3 carrying value.",
    ]
    return make_fixed_assets_question(
        "50_master_comprehensive_fixed_assets_note_3_and_audit_case",
        "Master Comprehensive Fixed Assets Note 3 & Audit Case",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Soweto Commercial Logistics Ltd", land_closing, 492_000, 0, 3_992_000),
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_note_3_vehicles_schedule_complete_column_compilation": _b26_note3_vehicles_complete_column,
    "27_note_3_equipment_schedule_complete_column_compilation": _b27_note3_equipment_complete_column,
    "28_note_3_land_and_buildings_schedule_complete_column_compilation": _b28_note3_land_buildings_complete_column,
    "29_note_3_cross_casting_horizontal_total_column_verification": _b29_note3_cross_casting_totals,
    "30_balance_sheet_integration_carrying_value_under_non_current_assets": _b30_balance_sheet_integration,
    "31_reconstructing_missing_additions_at_cost_from_carrying_value": _b31_reconstructing_additions_from_cv,
    "32_reconstructing_missing_disposals_carrying_value_from_movements": _b32_reconstructing_disposals_cv,
    "33_reconstructing_missing_total_depreciation_from_accumulated_balances": _b33_reconstructing_depreciation_from_accum,
    "34_reconstructing_missing_opening_carrying_value_from_closing_balances": _b34_reconstructing_opening_cv,
    "35_reconstructing_missing_disposal_cost_price_from_asset_records": _b35_reconstructing_disposal_cost,
    "36_reconstructing_missing_disposal_accumulated_depreciation": _b36_reconstructing_disposal_accum_depr,
    "37_reconstructing_missing_addition_purchase_date_from_pro_rata_depreciation": _b37_reconstructing_purchase_date,
    "38_insurance_adequacy_book_value_vs_current_replacement_value": _b38_insurance_adequacy_book_vs_replacement,
    "39_insurance_average_clause_calculation_under_insurance": _b39_insurance_average_clause,
    "40_insurance_full_coverage_claim_payout_calculation": _b40_insurance_full_coverage,
    "41_insurance_payout_shortfall_loss_recording": _b41_insurance_shortfall_loss,
    "42_impact_of_asset_disposals_on_cash_flow_statement_investing_activities": _b42_cash_flow_disposals_investing,
    "43_impact_of_asset_additions_on_cash_flow_statement_investing_activities": _b43_cash_flow_additions_investing,
    "44_fixed_asset_turnover_ratio_evaluation": _b44_fixed_asset_turnover_ratio,
    "45_capital_budgeting_payback_period_new_fixed_asset_investment": _b45_payback_period_capital_budgeting,
    "46_internal_control_physical_verification_against_asset_register": _b46_internal_control_physical_verification,
    "47_internal_control_electronic_barcode_tagging_and_movement_logs": _b47_internal_control_barcode_tagging,
    "48_king_iv_ethical_stewardship_and_preventing_asset_misappropriation": _b48_king_iv_ethical_asset_stewardship,
    "49_king_iv_environmental_responsibility_disposal_of_electronic_e_waste": _b49_king_iv_environmental_e_waste,
    "50_master_comprehensive_fixed_assets_note_3_and_audit_case": _b50_master_comprehensive_fixed_assets_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

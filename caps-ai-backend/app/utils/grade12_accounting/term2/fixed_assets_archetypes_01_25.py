"""Grade 12 Accounting Term 4 Topic 17: Fixed Assets.
Archetypes 01 through 25 (Pillars 1 & 2: Asset Register Cards, Depreciation Mechanics, and Note 3 Compilation).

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


def _b01_gaap_historical_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Industrial Printing Press", "Automated Packaging Machine", "Heavy Commercial Delivery Truck", "CNC Milling Lathe"]
    item = rng.choice(items)
    p = rng.choice([300_000, 400_000, 500_000])
    d = rng.choice([15_000, 20_000, 25_000])
    i = rng.choice([20_000, 25_000, 30_000])
    ins_transit = rng.choice([5_000, 8_000, 10_000])
    maint_contract = rng.choice([12_000, 18_000, 24_000])  # operating expense, not capitalised

    total_cost = p + d + i + ins_transit

    prompt = (
        f"A corporate vendor acquired an {item} and incurred the following expenditure:\n"
        f"• Supplier purchase price: {rand_fmt(p)}\n"
        f"• Freight and delivery charges to warehouse: {rand_fmt(d)}\n"
        f"• Professional installation and calibration fees: {rand_fmt(i)}\n"
        f"• Insurance during transit: {rand_fmt(ins_transit)}\n"
        f"• Annual routine maintenance service contract for the first year: {rand_fmt(maint_contract)}\n"
        f"Under the GAAP Historical Cost Principle, calculate the initial capitalised cost price of this asset "
        f"to be debited to the Fixed Asset account."
    )
    correct = rand_fmt(total_cost)
    distractors = [
        rand_fmt(total_cost + maint_contract),
        rand_fmt(p),
        rand_fmt(p + d + i),
    ]
    sol = [
        "1. GAAP Historical Cost Principle: All costs directly incurred to bring a fixed asset to its operational location and condition must be capitalised.",
        f"2. Capitalised Costs: Purchase Price ({rand_fmt(p)}) + Delivery ({rand_fmt(d)}) + Installation ({rand_fmt(i)}) + Transit Insurance ({rand_fmt(ins_transit)}) = {rand_fmt(total_cost)}.",
        f"3. Operational Expenses: The annual maintenance contract ({rand_fmt(maint_contract)}) is an ongoing operating expense expensed in the Income Statement, not capitalised.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Include all costs required to get the asset ready for operational use.",
        "Delivery, installation, and transit insurance must be capitalised.",
        "Routine annual maintenance is an operating expense, not an asset cost.",
    ]
    return make_fixed_assets_question(
        "01_gaap_historical_cost_principle_capitalised_acquisition_expenses",
        "GAAP Historical Cost Principle: Capitalised Acquisition Expenses",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, total_cost, "Historical Cost Principle", 0, total_cost),
    )


def _b02_land_and_buildings_indefinite_life(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    land_cost = rng.choice([2_500_000, 3_200_000, 4_000_000, 5_000_000])

    prompt = (
        f"A public company holds Land & Buildings with an historical cost of {rand_fmt(land_cost)}. "
        f"In South African financial accounting and IFRS, what is the statutory depreciation rule applicable to Land & Buildings, "
        f"and what amount of annual depreciation is recorded in Note 3?"
    )
    correct = (
        "Land & Buildings are considered to have an indefinite useful life and are not depreciated (R0 depreciation); "
        f"Carrying value remains at {rand_fmt(land_cost)} in Note 3"
    )
    distractors = [
        f"Land & Buildings are depreciated at 5% p.a. on straight-line ({rand_fmt(int(round(land_cost * 0.05)))} annual depreciation)",
        f"Land & Buildings are depreciated at 10% on diminishing balance ({rand_fmt(int(round(land_cost * 0.10)))} annual depreciation)",
        f"Land is depreciated at 20% while buildings are exempt from accounting disclosure",
    ]
    sol = [
        "1. Under IFRS (IAS 16) and South African GAAP, land normally has an unlimited useful life and does not depreciate.",
        "2. Buildings are combined with land in secondary school curriculum standards and are not depreciated in Grade 12 Accounting.",
        "3. Therefore, annual depreciation for Land & Buildings is R0, and accumulated depreciation is R0.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Land and buildings have an indefinite useful life.",
        "In South African school accounting, Land and Buildings are never depreciated.",
        "Annual depreciation is R0.",
    ]
    return make_fixed_assets_question(
        "02_land_and_buildings_indefinite_life_and_non_depreciation",
        "Land & Buildings: Indefinite Life & Non-Depreciation Rule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Commercial Properties Ltd", land_cost, 800_000, 500_000, land_cost + 1_300_000),
    )


def _b03_land_improvements_vs_repairs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    opening_lb = rng.choice([3_000_000, 4_000_000, 5_000_000])
    extension = rng.choice([500_000, 750_000, 1_000_000])
    paving = rng.choice([120_000, 180_000, 250_000])
    painting = rng.choice([45_000, 60_000, 80_000])  # repair/maintenance
    plumbing_repairs = rng.choice([25_000, 35_000, 50_000])  # repair/maintenance

    additions = extension + paving
    closing_lb = opening_lb + additions

    prompt = (
        f"A company commenced the financial year with Land & Buildings of {rand_fmt(opening_lb)}. During the year, it incurred:\n"
        f"• Constructing a new storage warehouse wing: {rand_fmt(extension)}\n"
        f"• Paving the client parking lot and security perimeter: {rand_fmt(paving)}\n"
        f"• Repainting existing office walls: {rand_fmt(painting)}\n"
        f"• Routine repairs to factory plumbing leaks: {rand_fmt(plumbing_repairs)}\n"
        f"Calculate the 'Additions at cost' to be disclosed under Land & Buildings in Note 3, and state the closing carrying value."
    )
    correct = (
        f"Additions at cost: {rand_fmt(additions)}; Closing Carrying Value: {rand_fmt(closing_lb)} "
        f"(painting and plumbing repairs of {rand_fmt(painting + plumbing_repairs)} are expensed as Repairs & Maintenance)"
    )
    distractors = [
        f"Additions at cost: {rand_fmt(additions + painting + plumbing_repairs)}; Closing Carrying Value: {rand_fmt(closing_lb + painting + plumbing_repairs)}",
        f"Additions at cost: {rand_fmt(extension)}; Closing Carrying Value: {rand_fmt(opening_lb + extension)}",
        f"Additions at cost: R0 because Land & Buildings cannot have additions under GAAP",
    ]
    sol = [
        "1. Capital Expenditure (enhances asset capacity/life): Warehouse extension + Parking lot paving = Additions to Land & Buildings.",
        f"2. Additions at Cost = {rand_fmt(extension)} + {rand_fmt(paving)} = {rand_fmt(additions)}.",
        f"3. Operational Maintenance: Repainting ({rand_fmt(painting)}) and plumbing repairs ({rand_fmt(plumbing_repairs)}) maintain existing condition and must be expensed.",
        f"4. Closing Carrying Value = {rand_fmt(opening_lb)} + {rand_fmt(additions)} = {rand_fmt(closing_lb)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Permanent structural improvements and paving are capitalised.",
        "Repainting and routine repairs are operating expenses.",
        "Add capitalised improvements to opening land & buildings.",
    ]
    return make_fixed_assets_question(
        "03_land_and_buildings_capitalising_improvements_vs_repairs",
        "Land & Buildings: Capitalising Improvements vs Repairs",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Industrial Estates Ltd", closing_lb, 900_000, 600_000, closing_lb + 1_500_000),
    )


def _b04_straight_line_full_year(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Delivery Van Fleet", "Forklift Fleet", "Heavy Equipment", "Office Server Racks"]
    item = rng.choice(items)
    cost = rng.choice([200_000, 300_000, 400_000, 500_000])
    rate = rng.choice([15, 20, 25])
    depr = int(round(cost * (rate / 100)))

    prompt = (
        f"An enterprise owns {item} with an historical cost of {rand_fmt(cost)}. "
        f"Depreciation is provided at {rate}% per annum using the straight-line method (cost price method). "
        f"Calculate the annual depreciation expense for a full financial year."
    )
    correct = rand_fmt(depr)
    distractors = [
        rand_fmt(int(round((cost - depr) * (rate / 100)))),
        rand_fmt(int(round(cost * (rate / 100) * 0.5))),
        rand_fmt(depr * 2),
    ]
    sol = [
        f"1. Straight-Line Method: Depreciation is calculated as a fixed percentage on Historical Cost Price.",
        f"2. Formula: Annual Depreciation = Cost Price × Rate = {rand_fmt(cost)} × {rate}% = {rand_fmt(depr)}.",
        "3. This annual depreciation amount remains constant every year until the asset reaches R1 scrap value.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Straight-line depreciation is always calculated on the original cost price.",
        "Multiply the cost price by the annual rate.",
        "Do not deduct accumulated depreciation under the cost price method.",
    ]
    return make_fixed_assets_question(
        "04_straight_line_depreciation_full_year_cost_price",
        "Straight-Line Depreciation: Full Year on Cost Price",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="curve",
        curve_vals=(item, cost, depr, int(round(cost * 0.8 * (rate / 100)))),
    )


def _b05_straight_line_pro_rata_mid_year(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Bakery Delivery Van", "High-Volume Printer", "Solar Inverter System", "Workshop Lathe"]
    item = rng.choice(items)
    cost = rng.choice([180_000, 240_000, 300_000, 360_000])
    rate = 20
    months = rng.choice([3, 6, 8, 9])
    pro_rata_depr = int(round(cost * (rate / 100) * (months / 12)))

    prompt = (
        f"A firm whose financial year ends on 28 February purchased a new {item} on 1 { 'November' if months == 4 else ('1 June' if months == 9 else ('1 September' if months == 6 else '1 December')) } "
        f"at a cost of {rand_fmt(cost)}. Depreciation is written off at 20% p.a. on the straight-line method. "
        f"Calculate the pro-rata depreciation expense for the current financial year ({months} months in service)."
    )
    correct = rand_fmt(pro_rata_depr)
    distractors = [
        rand_fmt(int(round(cost * 0.20))),
        rand_fmt(int(round(pro_rata_depr * (12 / months)))),
        rand_fmt(pro_rata_depr // 2),
    ]
    sol = [
        f"1. Cost Price = {rand_fmt(cost)}; Depreciation Rate = {rate}% p.a. on cost.",
        f"2. Asset was in use for {months} months during the financial year.",
        f"3. Pro-rata Formula: Cost × Rate × (Months in service ÷ 12).",
        f"4. Calculation: {rand_fmt(cost)} × 20% × ({months} ÷ 12) = {rand_fmt(pro_rata_depr)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate a full year's depreciation first: Cost × 20%.",
        "Multiply by the fraction of the year the asset was owned: months / 12.",
        "Do not charge a full 12 months for an asset purchased mid-year.",
    ]
    return make_fixed_assets_question(
        "05_straight_line_depreciation_pro_rata_mid_year_addition",
        "Straight-Line Depreciation: Pro-Rata Mid-Year Addition",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, f"20% p.a. Straight-Line ({months} months)", pro_rata_depr, cost - pro_rata_depr),
    )


def _b06_diminishing_balance_full_year(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Executive Fleet Vehicles", "Computer Equipment", "Packaging Machinery"]
    item = rng.choice(items)
    cost = rng.choice([400_000, 500_000, 600_000])
    accum = rng.choice([120_000, 160_000, 200_000])
    cv = cost - accum
    rate = rng.choice([15, 20])
    depr = int(round(cv * (rate / 100)))

    prompt = (
        f"At the beginning of the financial year, {item} had an historical cost of {rand_fmt(cost)} and "
        f"accumulated depreciation of {rand_fmt(accum)}. Depreciation is calculated at {rate}% p.a. on the "
        f"diminishing balance method (carrying value). Calculate the annual depreciation expense for the full year."
    )
    correct = rand_fmt(depr)
    distractors = [
        rand_fmt(int(round(cost * (rate / 100)))),
        rand_fmt(int(round(accum * (rate / 100)))),
        rand_fmt(depr + 10_000),
    ]
    sol = [
        f"1. Diminishing Balance Method: Depreciation is calculated on Carrying Value (Book Value).",
        f"2. Carrying Value at beginning of year = Cost ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(accum)}) = {rand_fmt(cv)}.",
        f"3. Annual Depreciation = Carrying Value × Rate = {rand_fmt(cv)} × {rate}% = {rand_fmt(depr)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Diminishing balance means calculating tax on carrying value.",
        "First find Carrying Value: Cost minus Accumulated Depreciation.",
        "Multiply the Carrying Value by the depreciation percentage.",
    ]
    return make_fixed_assets_question(
        "06_diminishing_balance_depreciation_full_year_carrying_value",
        "Diminishing Balance Depreciation: Full Year on Carrying Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="curve",
        curve_vals=(item, cost, int(round(cost * (rate / 100))), depr),
    )


def _b07_diminishing_balance_pro_rata_mid_year(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Warehouse Forklift", "Fleet Delivery Bakkie", "Commercial Generator"]
    item = rng.choice(items)
    cost = rng.choice([250_000, 300_000, 360_000, 420_000])
    rate = 20
    months = rng.choice([4, 6, 9])
    # For a new addition, carrying value equals cost price at date of purchase
    depr = int(round(cost * (rate / 100) * (months / 12)))

    prompt = (
        f"A business whose financial year ends on 31 December purchased a new {item} on 1 { 'May' if months == 8 else ('1 July' if months == 6 else ('1 September' if months == 4 else '1 April')) } "
        f"for {rand_fmt(cost)}. Depreciation is charged at 20% p.a. on the diminishing balance method. "
        f"Calculate the depreciation for the current year ({months} months in service)."
    )
    correct = rand_fmt(depr)
    distractors = [
        rand_fmt(int(round(cost * 0.20))),
        rand_fmt(depr // 2),
        rand_fmt(int(round(cost * 0.20 * ((12 - months) / 12)))),
    ]
    sol = [
        f"1. For a newly acquired asset, Accumulated Depreciation at acquisition date is R0.",
        f"2. Therefore, initial Carrying Value equals Cost Price = {rand_fmt(cost)}.",
        f"3. Pro-rata Depreciation = Carrying Value × Rate × (Months in service ÷ 12) = {rand_fmt(cost)} × 20% × ({months} ÷ 12) = {rand_fmt(depr)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A brand new asset has zero prior accumulated depreciation.",
        "Initial carrying value equals its cost price.",
        "Pro-rate for the months in service: Cost × 20% × months / 12.",
    ]
    return make_fixed_assets_question(
        "07_diminishing_balance_depreciation_pro_rata_mid_year_addition",
        "Diminishing Balance Depreciation: Pro-Rata Mid-Year Addition",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, f"20% Diminishing Balance ({months} months)", depr, cost - depr),
    )


def _b08_r1_residual_carrying_value_rule(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Warehouse Computer", "Office Photocopier", "Delivery Scooter", "Security Radio System"]
    item = rng.choice(items)
    cost = rng.choice([25_000, 30_000, 40_000, 50_000])
    accum_prior = cost - rng.choice([400, 600, 800])
    cv_start = cost - accum_prior  # e.g. R400 to R800
    normal_depr = int(round(cost * 0.20))  # e.g. R5 000, which exceeds cv_start
    actual_depr = cv_start - 1  # leaves R1 scrap value

    prompt = (
        f"At the start of the financial year, a fully operational {item} had an original cost of {rand_fmt(cost)} "
        f"and accumulated depreciation of {rand_fmt(accum_prior)} (Carrying Value = {rand_fmt(cv_start)}). "
        f"Depreciation is standardly 20% p.a. on cost price ({rand_fmt(normal_depr)}). "
        f"Applying the South African R1 residual scrap value rule, calculate the maximum allowable depreciation for the current year."
    )
    correct = (
        f"Allowable depreciation is {rand_fmt(actual_depr)}, leaving the asset at a minimum carrying value of R1"
    )
    distractors = [
        f"Allowable depreciation is {rand_fmt(normal_depr)}, resulting in a negative carrying value of -{rand_fmt(normal_depr - cv_start)}",
        f"Allowable depreciation is {rand_fmt(cv_start)}, reducing the carrying value to R0 and removing it from the register",
        "R0 depreciation because assets older than four years cannot be depreciated",
    ]
    sol = [
        "1. Scrap Value Rule: An asset still in operational use cannot be depreciated below a minimum carrying value of R1.",
        f"2. Carrying value before current year depreciation = {rand_fmt(cv_start)}.",
        f"3. Maximum allowable depreciation = Opening Carrying Value ({rand_fmt(cv_start)}) - R1 = {rand_fmt(actual_depr)}.",
        "4. This ensures the asset remains visible in the asset register and ledger at R1 until physically disposed of.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An asset still in operational use cannot have a carrying value below R1.",
        "Subtract R1 from the opening carrying value to find allowable depreciation.",
        "Depreciation cannot exceed the amount that reduces carrying value to R1.",
    ]
    return make_fixed_assets_question(
        "08_r1_residual_carrying_value_rule_fully_depreciated_asset",
        "R1 Residual Carrying Value Rule for Fully Depreciated Assets",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, "R1 Scrap Value Principle", cost - 1, 1),
    )


def _b09_asset_register_card_straight_line(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Toyota Hilux Delivery Van", "Isuzu 4-Ton Truck", "Ford Transit Van"]
    item = rng.choice(items)
    cost = rng.choice([200_000, 240_000, 300_000])
    rate = 20
    annual_depr = int(round(cost * (rate / 100)))

    # After 3 full years
    accum_3 = annual_depr * 3
    cv_3 = cost - accum_3

    prompt = (
        f"An Asset Register card is maintained for a {item} purchased on 1 March 20.1 for {rand_fmt(cost)}. "
        f"Depreciation is written off at 20% p.a. on the cost price method. "
        f"What will be the Accumulated Depreciation and Carrying Value recorded on the card at the end of the third financial year (28 February 20.4)?"
    )
    correct = (
        f"Accumulated Depreciation: {rand_fmt(accum_3)}; Carrying Value: {rand_fmt(cv_3)}"
    )
    distractors = [
        f"Accumulated Depreciation: {rand_fmt(annual_depr)}; Carrying Value: {rand_fmt(cost - annual_depr)}",
        f"Accumulated Depreciation: {rand_fmt(annual_depr * 2)}; Carrying Value: {rand_fmt(cost - annual_depr * 2)}",
        f"Accumulated Depreciation: {rand_fmt(cost)}; Carrying Value: R0",
    ]
    sol = [
        f"1. Annual Depreciation = {rand_fmt(cost)} × 20% = {rand_fmt(annual_depr)} per year.",
        f"2. After 3 years: Accumulated Depreciation = {rand_fmt(annual_depr)} × 3 = {rand_fmt(accum_3)}.",
        f"3. Carrying Value at end of Year 3 = Cost Price ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(accum_3)}) = {rand_fmt(cv_3)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Straight-line depreciation is identical every year.",
        "Multiply annual depreciation by 3 to find accumulated depreciation after 3 years.",
        "Carrying value = Cost minus accumulated depreciation.",
    ]
    return make_fixed_assets_question(
        "09_asset_register_card_compilation_straight_line",
        "Asset Register Card Compilation: Straight-Line Method",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, "20% p.a. Straight-Line", accum_3, cv_3),
    )


def _b10_asset_register_card_diminishing_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Dell Enterprise Server", "HP Multifunction Network Printer", "Warehouse CCTV Network"]
    item = rng.choice(items)
    cost = rng.choice([50_000, 80_000, 100_000])
    rate = 15  # 15% diminishing balance

    depr_y1 = int(round(cost * (rate / 100)))
    cv_y1 = cost - depr_y1
    depr_y2 = int(round(cv_y1 * (rate / 100)))
    cv_y2 = cv_y1 - depr_y2
    accum_y2 = depr_y1 + depr_y2

    prompt = (
        f"An asset register card for a {item} costing {rand_fmt(cost)} records depreciation at 15% p.a. on diminishing balance. "
        f"Calculate the depreciation for Year 2 and the net carrying value at the end of Year 2."
    )
    correct = (
        f"Year 2 Depreciation: {rand_fmt(depr_y2)}; Year 2 Closing Carrying Value: {rand_fmt(cv_y2)} "
        f"(Accumulated Depreciation: {rand_fmt(accum_y2)})"
    )
    distractors = [
        f"Year 2 Depreciation: {rand_fmt(depr_y1)}; Year 2 Closing Carrying Value: {rand_fmt(cost - depr_y1 * 2)}",
        f"Year 2 Depreciation: {rand_fmt(int(round(cost * 0.30)))}; Year 2 Closing Carrying Value: {rand_fmt(cost - int(round(cost * 0.30)))}",
        f"Year 2 Depreciation: {rand_fmt(depr_y2)}; Year 2 Closing Carrying Value: {rand_fmt(cv_y1)}",
    ]
    sol = [
        f"1. Year 1 Depreciation = {rand_fmt(cost)} × 15% = {rand_fmt(depr_y1)}.",
        f"2. Carrying Value at end of Year 1 = {rand_fmt(cost)} - {rand_fmt(depr_y1)} = {rand_fmt(cv_y1)}.",
        f"3. Year 2 Depreciation = {rand_fmt(cv_y1)} × 15% = {rand_fmt(depr_y2)}.",
        f"4. Carrying Value at end of Year 2 = {rand_fmt(cv_y1)} - {rand_fmt(depr_y2)} = {rand_fmt(cv_y2)}.",
        f"5. Total Accumulated Depreciation = {rand_fmt(depr_y1)} + {rand_fmt(depr_y2)} = {rand_fmt(accum_y2)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Under diminishing balance, calculate Year 1 depreciation on cost.",
        "Deduct Year 1 depreciation to find Year 1 carrying value.",
        "Calculate Year 2 depreciation on the Year 1 carrying value.",
    ]
    return make_fixed_assets_question(
        "10_asset_register_card_compilation_diminishing_balance",
        "Asset Register Card Compilation: Diminishing Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, "15% p.a. Diminishing Balance", accum_y2, cv_y2),
    )


def _b11_asset_register_running_total(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Heavy Excavator", "Articulated Dump Truck", "Bulldozer"]
    item = rng.choice(items)
    cost = rng.choice([800_000, 1_000_000, 1_200_000])
    annual_depr = int(round(cost * 0.15))
    years = rng.choice([2, 3, 4])
    total_accum = annual_depr * years
    cv = cost - total_accum

    prompt = (
        f"The internal auditor inspects the asset register card for a {item} costing {rand_fmt(cost)}, "
        f"depreciated at 15% p.a. on the straight-line method for {years} full financial years. "
        f"What is the running total of Accumulated Depreciation and the current Carrying Value?"
    )
    correct = (
        f"Accumulated Depreciation: {rand_fmt(total_accum)}; Net Carrying Value: {rand_fmt(cv)}"
    )
    distractors = [
        f"Accumulated Depreciation: {rand_fmt(annual_depr)}; Net Carrying Value: {rand_fmt(cost - annual_depr)}",
        f"Accumulated Depreciation: {rand_fmt(total_accum + annual_depr)}; Net Carrying Value: {rand_fmt(cv - annual_depr)}",
        f"Accumulated Depreciation: {rand_fmt(cost)}; Net Carrying Value: R0",
    ]
    sol = [
        f"1. Annual Straight-Line Depreciation = {rand_fmt(cost)} × 15% = {rand_fmt(annual_depr)}.",
        f"2. Over {years} years: Total Accumulated Depreciation = {rand_fmt(annual_depr)} × {years} = {rand_fmt(total_accum)}.",
        f"3. Carrying Value = Cost Price ({rand_fmt(cost)}) - Accumulated Depreciation ({rand_fmt(total_accum)}) = {rand_fmt(cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Accumulated depreciation is the cumulative running total.",
        "Multiply annual depreciation by the number of years in service.",
        "Carrying value is Cost minus the accumulated depreciation.",
    ]
    return make_fixed_assets_question(
        "11_asset_register_tracking_accumulated_depreciation_running_total",
        "Asset Register: Tracking Accumulated Depreciation Running Total",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=(item, cost, "15% Straight-Line", total_accum, cv),
    )


def _b12_comparative_early_years(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([300_000, 400_000, 500_000])
    rate = 20
    sl_y1 = int(round(cost * 0.20))
    # DB with 25% or same 20%
    db_y1 = int(round(cost * 0.20))
    # In practice DB rates are set higher to accelerate or compare
    prompt = (
        f"In Year 1 of an asset's useful life costing {rand_fmt(cost)}, compare the financial statement effects "
        "of applying an accelerated Diminishing Balance method compared to a Straight-Line method."
    )
    correct = (
        "In the early years, the diminishing balance method writes off higher depreciation, resulting in a lower net profit "
        "and a lower asset carrying value on the Balance Sheet compared to the straight-line method"
    )
    distractors = [
        "In the early years, the diminishing balance method writes off lower depreciation and inflates net profit",
        "Both methods produce identical depreciation every year throughout the asset's life",
        "Straight-line depreciation produces higher depreciation in Year 1 because all costs are expensed immediately",
    ]
    sol = [
        "1. Diminishing balance is an accelerated depreciation method.",
        "2. In early years, because carrying value is at its highest (close to cost), depreciation is higher than straight-line.",
        "3. Higher depreciation -> Lower reported Net Profit -> Lower carrying value on Balance Sheet.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Diminishing balance accelerates depreciation in the early years.",
        "Higher depreciation expense reduces net profit.",
        "Higher depreciation reduces the carrying value of the asset faster.",
    ]
    return make_fixed_assets_question(
        "12_comparative_impact_straight_line_vs_diminishing_balance_early_years",
        "Comparative Impact: Straight-Line vs Diminishing Balance (Early Years)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="curve",
        curve_vals=("Commercial Vehicle", cost, sl_y1, int(round(cost * 0.25))),
    )


def _b13_comparative_later_years(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "How does the diminishing balance method compare to the straight-line method in the LATER YEARS "
        "of an asset's useful life regarding its effect on annual depreciation expense and reported profit?"
    )
    correct = (
        "In later years, the diminishing balance method produces lower annual depreciation expense because the carrying value base has diminished, "
        "resulting in a higher reported net profit than straight-line"
    )
    distractors = [
        "In later years, diminishing balance produces significantly higher depreciation than straight-line",
        "In later years, straight-line depreciation drops to R0 while diminishing balance doubles",
        "There is no difference in later years because all assets are written off to R0 automatically",
    ]
    sol = [
        "1. Straight-line depreciation remains constant throughout the asset's life.",
        "2. Diminishing balance depreciation decreases every year as the carrying value shrinks.",
        "3. Therefore, in later years, diminishing balance depreciation is lower than straight-line, resulting in higher reported profit.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "As carrying value diminishes, the depreciation calculated on it shrinks.",
        "Lower depreciation expense leads to higher reported profit in later years.",
        "Straight-line continues to write off the exact same amount each year.",
    ]
    return make_fixed_assets_question(
        "13_comparative_impact_straight_line_vs_diminishing_balance_later_years",
        "Comparative Impact: Straight-Line vs Diminishing Balance (Later Years)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="curve",
        curve_vals=("Factory Machine", 400_000, 80_000, 32_000),
    )


def _b14_general_journal_depreciation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    depr_veh = rng.choice([60_000, 75_000, 90_000])
    depr_equip = rng.choice([25_000, 35_000, 45_000])
    total_depr = depr_veh + depr_equip

    prompt = (
        f"At financial year-end, total depreciation calculated for the year is {rand_fmt(depr_veh)} on Vehicles "
        f"and {rand_fmt(depr_equip)} on Equipment. What is the correct year-end adjusting entry in the General Journal?"
    )
    correct = (
        f"Debit Depreciation (expense) {rand_fmt(total_depr)}; "
        f"Credit Accumulated Depreciation on Vehicles {rand_fmt(depr_veh)}, "
        f"Credit Accumulated Depreciation on Equipment {rand_fmt(depr_equip)}"
    )
    distractors = [
        f"Debit Vehicles {rand_fmt(depr_veh)}, Debit Equipment {rand_fmt(depr_equip)}, Credit Depreciation {rand_fmt(total_depr)}",
        f"Debit Depreciation {rand_fmt(total_depr)}, Credit Vehicles {rand_fmt(depr_veh)}, Credit Equipment {rand_fmt(depr_equip)} (crediting asset cost directly)",
        f"Debit Bank {rand_fmt(total_depr)}, Credit Depreciation {rand_fmt(total_depr)}",
    ]
    sol = [
        "1. Depreciation is an operating expense debited to the Depreciation account in the Income Statement.",
        "2. Under the GAAP historical cost convention, the cost of the asset account is never credited directly.",
        "3. Instead, depreciation is credited to a contra-asset account: Accumulated Depreciation.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Depreciation expense is debited.",
        "Accumulated Depreciation (negative asset) is credited.",
        "Never credit the Vehicle or Equipment cost account directly for annual depreciation.",
    ]
    return make_fixed_assets_question(
        "14_general_journal_recording_annual_depreciation_adjusting_entry",
        "General Journal: Recording Annual Depreciation Adjusting Entry",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Commercial Traders Ltd", 1_800_000, 600_000, 350_000, 2_750_000),
    )


def _b15_accumulated_depreciation_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In the General Ledger and Balance Sheet, what is the accounting classification and nature of the "
        "'Accumulated Depreciation' account?"
    )
    correct = (
        "It is a Negative Asset (Contra-Asset) account with a normal credit balance, disclosed in Note 3 and the Balance Sheet "
        "as a direct deduction from the historical cost price of fixed assets"
    )
    distractors = [
        "It is a Current Liability account representing cash owed to SARS for future asset replacements",
        "It is an Owners' Equity reserve account that increases the net worth of the business",
        "It is a Nominal operating income account that increases gross profit",
    ]
    sol = [
        "1. Accumulated Depreciation is classified as a negative asset (contra-asset) account.",
        "2. It carries a normal credit balance, accumulating the total depreciation written off since the asset was acquired.",
        "3. In Note 3 and on the Balance Sheet, it is deducted from the Cost Price to show Net Carrying Value.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Accumulated depreciation is a contra-asset account.",
        "It carries a credit balance.",
        "It reduces the asset cost on the Balance Sheet.",
    ]
    return make_fixed_assets_question(
        "15_general_ledger_accumulated_depreciation_negative_asset_contra_account",
        "General Ledger: Accumulated Depreciation as Negative Asset Contra-Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Fixed Assets Portfolio", 1_000_000, "Contra-Asset Nature", 400_000, 600_000),
    )


def _b16_note3_carrying_value_beginning(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([600_000, 750_000, 900_000, 1_200_000])
    accum = rng.choice([180_000, 250_000, 320_000, 450_000])
    cv = cost - accum

    prompt = (
        f"In compiling Note 3 (Property, Plant and Equipment) for Vehicles, the records show: "
        f"Cost price on the first day of the year: {rand_fmt(cost)}; "
        f"Accumulated depreciation on the first day of the year: {rand_fmt(accum)}. "
        f"Calculate the 'Carrying value at beginning of year' to be entered in Note 3."
    )
    correct = rand_fmt(cv)
    distractors = [
        rand_fmt(cost),
        rand_fmt(cost + accum),
        rand_fmt(cost - accum // 2),
    ]
    sol = [
        "1. Note 3 Opening Structure: Cost Price minus Accumulated Depreciation = Carrying Value at beginning of year.",
        f"2. Calculation: {rand_fmt(cost)} - {rand_fmt(accum)} = {rand_fmt(cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carrying value = Cost minus Accumulated Depreciation.",
        "Subtract opening accumulated depreciation from opening cost.",
        "This is the first row entered in Note 3.",
    ]
    return make_fixed_assets_question(
        "16_note_3_structure_carrying_value_beginning_of_year",
        "Note 3: Structure of Carrying Value at Beginning of Year",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Logistics Fleet Ltd", 2_000_000, cv, 450_000, 2_000_000 + cv + 450_000),
    )


def _b17_note3_additions_at_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    purch_cash = rng.choice([150_000, 200_000, 250_000])
    purch_credit = rng.choice([180_000, 220_000, 280_000])
    delivery = rng.choice([15_000, 20_000])
    total_additions = purch_cash + purch_credit + delivery

    prompt = (
        f"During the financial year, an enterprise acquired new equipment as follows:\n"
        f"• Cash purchase paid by EFT: {rand_fmt(purch_cash)}\n"
        f"• Credit purchase on invoice from supplier: {rand_fmt(purch_credit)}\n"
        f"• Delivery and installation paid in cash: {rand_fmt(delivery)}\n"
        f"What is the total 'Additions at cost' to be entered under Equipment in the movements section of Note 3?"
    )
    correct = rand_fmt(total_additions)
    distractors = [
        rand_fmt(purch_cash + purch_credit),
        rand_fmt(purch_cash),
        rand_fmt(purch_credit),
    ]
    sol = [
        "1. Note 3 Movements: 'Additions at cost' includes ALL new assets acquired during the year at historical cost.",
        f"2. Additions = Cash purchases ({rand_fmt(purch_cash)}) + Credit purchases ({rand_fmt(purch_credit)}) + Delivery & installation ({rand_fmt(delivery)}) = {rand_fmt(total_additions)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Include both cash and credit additions.",
        "Capitalised installation and delivery costs are included.",
        "Additions are recorded strictly at cost price in Note 3.",
    ]
    return make_fixed_assets_question(
        "17_note_3_movements_additions_at_cost_price",
        "Note 3 Movements: Additions at Cost Price",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Engineering Works Ltd", 2_500_000, 800_000, total_additions, 3_300_000 + total_additions),
    )


def _b18_note3_disposals_at_carrying_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([120_000, 150_000, 180_000])
    accum_at_disposal = rng.choice([70_000, 90_000, 110_000])
    cv_disposal = cost - accum_at_disposal
    selling_price = cv_disposal + rng.choice([15_000, 25_000])  # profit

    prompt = (
        f"A delivery vehicle with an original cost of {rand_fmt(cost)} and total accumulated depreciation up to the date of disposal "
        f"of {rand_fmt(accum_at_disposal)} was sold for {rand_fmt(selling_price)} cash. "
        f"At what amount must this disposal be disclosed in Note 3 (Property, Plant and Equipment) under Movements?"
    )
    correct = f"Disposals at carrying value: ({rand_fmt(cv_disposal)}) in brackets"
    distractors = [
        f"Disposals at original historical cost price: ({rand_fmt(cost)}) in brackets",
        f"Disposals at cash selling price received: ({rand_fmt(selling_price)}) in brackets",
        f"Disposals at net profit on sale realised: R{selling_price - cv_disposal:,}",
    ]
    sol = [
        "1. Note 3 movements disclosure rule: Disposals are recorded strictly at CARRYING VALUE on the date of sale.",
        f"2. Carrying Value at disposal = Cost ({rand_fmt(cost)}) - Total Accumulated Depreciation ({rand_fmt(accum_at_disposal)}) = {rand_fmt(cv_disposal)}.",
        f"3. Note 3 Entry: Disposals at carrying value = ({rand_fmt(cv_disposal)}).",
        "4. The selling price and profit/loss are recorded in the Asset Disposal account and Income Statement, not in the movements line of Note 3.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Disposals in Note 3 are ALWAYS disclosed at Carrying Value.",
        "Never enter the selling price or original cost in the Note 3 disposal line.",
        "Carrying Value = Cost minus total accumulated depreciation up to sale date.",
    ]
    return make_fixed_assets_question(
        "18_note_3_movements_disposals_recorded_strictly_at_carrying_value",
        "Note 3 Movements: Disposals Recorded Strictly at Carrying Value",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Transport Fleet Ltd", 1_800_000, 750_000, 400_000, 2_950_000),
    )


def _b19_depr_on_disposed_asset(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([160_000, 200_000, 240_000])
    rate = 20
    months = rng.choice([3, 6, 8, 9])
    pro_rata = int(round(cost * (rate / 100) * (months / 12)))

    prompt = (
        f"A business whose financial year begins on 1 March sold a delivery truck on 1 { 'June' if months == 3 else ('1 September' if months == 6 else ('1 November' if months == 8 else '1 December')) }. "
        f"The original cost was {rand_fmt(cost)} and depreciation is 20% p.a. on the straight-line method. "
        f"Calculate the additional depreciation on the disposed truck for the current year up to the date of disposal ({months} months)."
    )
    correct = rand_fmt(pro_rata)
    distractors = [
        rand_fmt(int(round(cost * 0.20))),
        rand_fmt(pro_rata // 2),
        rand_fmt(int(round(cost * 0.20 * ((12 - months) / 12)))),
    ]
    sol = [
        f"1. Pro-rata depreciation must be calculated from the beginning of the financial year to the date of sale ({months} months).",
        f"2. Calculation: {rand_fmt(cost)} × 20% × ({months} ÷ 12) = {rand_fmt(pro_rata)}.",
        "3. This additional depreciation is debited to Depreciation and credited to Accumulated Depreciation before closing off to Asset Disposal.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate depreciation from the first day of the financial year to the sale date.",
        "Formula: Cost × 20% × months / 12.",
        "This is Step 1 of the asset disposal process.",
    ]
    return make_fixed_assets_question(
        "19_note_3_reconciling_depreciation_on_disposed_asset_up_to_sale_date",
        "Note 3: Reconciling Depreciation on Disposed Asset Up to Sale Date",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("Disposed Truck", cost, f"20% Straight-Line ({months} months to sale)", pro_rata, cost - pro_rata),
    )


def _b20_depr_on_additions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.choice([240_000, 300_000, 360_000])
    rate = 15
    months = rng.choice([4, 6, 8])
    depr_add = int(round(cost * (rate / 100) * (months / 12)))

    prompt = (
        f"New equipment costing {rand_fmt(cost)} was purchased on 1 { 'November' if months == 4 else ('1 September' if months == 6 else '1 July') } "
        f"(financial year ends 28 February, {months} months in service). Depreciation is 15% p.a. on cost price. "
        f"Calculate the depreciation on this new addition to be included in Note 3 for the current financial year."
    )
    correct = rand_fmt(depr_add)
    distractors = [
        rand_fmt(int(round(cost * 0.15))),
        rand_fmt(depr_add // 2),
        rand_fmt(int(round(cost * 0.15 * ((12 - months) / 12)))),
    ]
    sol = [
        f"1. New additions are depreciated only for the period they were owned during the year ({months} months).",
        f"2. Calculation: {rand_fmt(cost)} × 15% × ({months} ÷ 12) = {rand_fmt(depr_add)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate depreciation from purchase date to the end of the financial year.",
        "Formula: Cost × 15% × months / 12.",
        "Include this amount in the total annual depreciation.",
    ]
    return make_fixed_assets_question(
        "20_note_3_reconciling_depreciation_on_new_additions_from_purchase_date",
        "Note 3: Reconciling Depreciation on New Additions from Purchase Date",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="card",
        card_vals=("New Addition Equipment", cost, f"15% Straight-Line ({months} months)", depr_add, cost - depr_add),
    )


def _b21_depr_on_remaining_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_opening_cost = rng.choice([800_000, 1_000_000, 1_200_000])
    sold_cost = rng.choice([150_000, 200_000])
    remaining_cost = total_opening_cost - sold_cost
    rate = 20
    depr_rem = int(round(remaining_cost * (rate / 100)))

    prompt = (
        f"At the start of the financial year, total vehicles cost was {rand_fmt(total_opening_cost)}. "
        f"During the year, a vehicle costing {rand_fmt(sold_cost)} was sold. No other vehicles were purchased. "
        f"Depreciation is 20% p.a. on the straight-line method. "
        f"Calculate the depreciation for the year on the REMAINING vehicles that were owned for the full 12 months."
    )
    correct = rand_fmt(depr_rem)
    distractors = [
        rand_fmt(int(round(total_opening_cost * 0.20))),
        rand_fmt(int(round(sold_cost * 0.20))),
        rand_fmt(depr_rem + int(round(sold_cost * 0.10))),
    ]
    sol = [
        f"1. Cost of remaining vehicles owned for full year = Opening Cost ({rand_fmt(total_opening_cost)}) - Cost of Disposed Asset ({rand_fmt(sold_cost)}) = {rand_fmt(remaining_cost)}.",
        f"2. Depreciation on Remaining Vehicles = {rand_fmt(remaining_cost)} × 20% = {rand_fmt(depr_rem)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Deduct the cost of the sold asset from the opening cost price.",
        "The remaining cost was owned for the entire 12-month financial year.",
        "Multiply remaining cost by 20%.",
    ]
    return make_fixed_assets_question(
        "21_note_3_reconciling_depreciation_on_remaining_old_assets",
        "Note 3: Reconciling Depreciation on Remaining Old Assets",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Fleet Management Ltd", 1_500_000, remaining_cost, 400_000, 1_500_000 + remaining_cost + 400_000),
    )


def _b22_note3_total_depreciation_aggregation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    depr_rem = rng.choice([80_000, 100_000, 120_000])
    depr_add = rng.choice([15_000, 20_000, 25_000])
    depr_sold = rng.choice([10_000, 15_000, 18_000])
    total_depr = depr_rem + depr_add + depr_sold

    prompt = (
        f"In preparing Note 3 for Vehicles, the accountant calculates the three components of depreciation:\n"
        f"• Depreciation on remaining vehicles (owned full year): {rand_fmt(depr_rem)}\n"
        f"• Depreciation on new vehicle additions (pro-rata): {rand_fmt(depr_add)}\n"
        f"• Additional depreciation on vehicle sold during the year (pro-rata): {rand_fmt(depr_sold)}\n"
        f"Calculate the total 'Depreciation for the year' to be disclosed in Note 3 and debited to the Income Statement."
    )
    correct = (
        f"Total Depreciation is ({rand_fmt(total_depr)}) in Note 3 (debited as {rand_fmt(total_depr)} in Income Statement)"
    )
    distractors = [
        f"Total Depreciation is ({rand_fmt(depr_rem + depr_add)}) (omitting depreciation on the disposed asset)",
        f"Total Depreciation is ({rand_fmt(depr_rem)}) (only remaining assets)",
        f"Total Depreciation is ({rand_fmt(total_depr * 2)})",
    ]
    sol = [
        "1. Total Depreciation for the Year must capture all depreciation incurred during the financial period.",
        f"2. Formula: Total Depreciation = Remaining Assets ({rand_fmt(depr_rem)}) + New Additions ({rand_fmt(depr_add)}) + Sold Asset ({rand_fmt(depr_sold)}) = {rand_fmt(total_depr)}.",
        "3. In Note 3, this is shown as a negative movement in brackets; in the Income Statement, it is an operating expense.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Total depreciation includes all three components.",
        "Include remaining assets, new additions, AND disposed assets up to sale date.",
        "Sum all three amounts.",
    ]
    return make_fixed_assets_question(
        "22_note_3_total_depreciation_for_the_year_aggregation",
        "Note 3: Total Depreciation for the Year Aggregation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Consolidated Logistics Ltd", 2_000_000, 850_000, 450_000, 3_300_000),
    )


def _b23_note3_closing_carrying_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cv = rng.choice([600_000, 750_000, 900_000])
    additions = rng.choice([200_000, 300_000, 400_000])
    disposals_cv = rng.choice([50_000, 75_000, 100_000])
    depr = rng.choice([90_000, 120_000, 150_000])
    closing_cv = open_cv + additions - disposals_cv - depr

    prompt = (
        f"In Note 3 for Equipment, the movements section reflects:\n"
        f"• Carrying value at beginning of year: {rand_fmt(open_cv)}\n"
        f"• Additions at cost: {rand_fmt(additions)}\n"
        f"• Disposals at carrying value: ({rand_fmt(disposals_cv)})\n"
        f"• Depreciation for the year: ({rand_fmt(depr)})\n"
        f"Calculate the 'Carrying value at end of year' to be entered in Note 3."
    )
    correct = rand_fmt(closing_cv)
    distractors = [
        rand_fmt(open_cv + additions + disposals_cv - depr),
        rand_fmt(open_cv + additions - depr),
        rand_fmt(closing_cv + disposals_cv),
    ]
    sol = [
        "1. Note 3 Carrying Value Formula: Opening Carrying Value + Additions at Cost - Disposals at Carrying Value - Depreciation = Closing Carrying Value.",
        f"2. Calculation: {rand_fmt(open_cv)} + {rand_fmt(additions)} - {rand_fmt(disposals_cv)} - {rand_fmt(depr)} = {rand_fmt(closing_cv)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Add additions to opening carrying value.",
        "Subtract disposals at carrying value and annual depreciation.",
        "Formula: Opening CV + Additions - Disposals CV - Depreciation = Closing CV.",
    ]
    return make_fixed_assets_question(
        "23_note_3_carrying_value_end_of_year_reconciliation",
        "Note 3: Carrying Value at End of Year Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Manufacturing Plant Ltd", 1_800_000, 650_000, closing_cv, 1_800_000 + 650_000 + closing_cv),
    )


def _b24_note3_closing_cost_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_cost = rng.choice([800_000, 1_000_000, 1_200_000])
    add_cost = rng.choice([250_000, 350_000, 450_000])
    sold_cost = rng.choice([120_000, 180_000, 220_000])
    closing_cost = open_cost + add_cost - sold_cost

    prompt = (
        f"The fixed asset records for Vehicles show:\n"
        f"• Cost price at beginning of year: {rand_fmt(open_cost)}\n"
        f"• New vehicles acquired at cost: {rand_fmt(add_cost)}\n"
        f"• Cost price of vehicle disposed of during the year: {rand_fmt(sold_cost)}\n"
        f"Calculate the 'Cost Price at end of year' to be disclosed in the bottom section of Note 3."
    )
    correct = rand_fmt(closing_cost)
    distractors = [
        rand_fmt(open_cost + add_cost + sold_cost),
        rand_fmt(open_cost + add_cost),
        rand_fmt(closing_cost - 50_000),
    ]
    sol = [
        "1. Closing Cost Price Formula: Opening Cost + Additions at Cost - Cost of Disposals.",
        f"2. Calculation: {rand_fmt(open_cost)} + {rand_fmt(add_cost)} - {rand_fmt(sold_cost)} = {rand_fmt(closing_cost)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Add additions to opening cost.",
        "Deduct the original cost of the sold asset.",
        "Do not deduct depreciation from the cost price row.",
    ]
    return make_fixed_assets_question(
        "24_note_3_cost_price_end_of_year_reconstruction",
        "Note 3: Cost Price at End of Year Reconstruction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Fleet Hire Ltd", 1_500_000, closing_cost, 450_000, 1_500_000 + closing_cost + 450_000),
    )


def _b25_note3_closing_accumulated_depr(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_accum = rng.choice([250_000, 320_000, 400_000])
    transferred_sold = rng.choice([80_000, 110_000, 140_000])  # accum depr on sold asset transferred out
    depr_year = rng.choice([100_000, 130_000, 160_000])  # depr for year added
    closing_accum = open_accum - transferred_sold + depr_year

    prompt = (
        f"In reconciling the Accumulated Depreciation on Equipment for Note 3, the records show:\n"
        f"• Opening accumulated depreciation: {rand_fmt(open_accum)}\n"
        f"• Accumulated depreciation on disposed equipment transferred to Asset Disposal: {rand_fmt(transferred_sold)}\n"
        f"• Total depreciation expense for the year: {rand_fmt(depr_year)}\n"
        f"Calculate the 'Accumulated Depreciation at end of year' to be entered in Note 3."
    )
    correct = f"({rand_fmt(closing_accum)}) in brackets"
    distractors = [
        f"({rand_fmt(open_accum + depr_year)}) (failing to remove accumulated depreciation on disposed asset)",
        f"({rand_fmt(open_accum + transferred_sold + depr_year)}) (adding sold asset depreciation instead of subtracting)",
        f"({rand_fmt(closing_accum - 50_000)})",
    ]
    sol = [
        "1. Closing Accumulated Depreciation Formula: Opening Accumulated Depreciation - Accumulated Depreciation on Disposals + Annual Depreciation.",
        f"2. Calculation: {rand_fmt(open_accum)} - {rand_fmt(transferred_sold)} + {rand_fmt(depr_year)} = {rand_fmt(closing_accum)}.",
        f"3. In Note 3, this is entered as a negative deduction in brackets: ({rand_fmt(closing_accum)}).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Subtract accumulated depreciation of the sold asset (transferred to Asset Disposal).",
        "Add the current year's total depreciation expense.",
        "Formula: Opening Accum - Disposed Accum + Current Depr = Closing Accum.",
    ]
    return make_fixed_assets_question(
        "25_note_3_accumulated_depreciation_end_of_year_reconciliation",
        "Note 3: Accumulated Depreciation at End of Year Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="note3",
        note3_vals=("Precision Machinery Ltd", 2_000_000, 700_000, 500_000, 3_200_000),
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_gaap_historical_cost_principle_capitalised_acquisition_expenses": _b01_gaap_historical_cost,
    "02_land_and_buildings_indefinite_life_and_non_depreciation": _b02_land_and_buildings_indefinite_life,
    "03_land_and_buildings_capitalising_improvements_vs_repairs": _b03_land_improvements_vs_repairs,
    "04_straight_line_depreciation_full_year_cost_price": _b04_straight_line_full_year,
    "05_straight_line_depreciation_pro_rata_mid_year_addition": _b05_straight_line_pro_rata_mid_year,
    "06_diminishing_balance_depreciation_full_year_carrying_value": _b06_diminishing_balance_full_year,
    "07_diminishing_balance_depreciation_pro_rata_mid_year_addition": _b07_diminishing_balance_pro_rata_mid_year,
    "08_r1_residual_carrying_value_rule_fully_depreciated_asset": _b08_r1_residual_carrying_value_rule,
    "09_asset_register_card_compilation_straight_line": _b09_asset_register_card_straight_line,
    "10_asset_register_card_compilation_diminishing_balance": _b10_asset_register_card_diminishing_balance,
    "11_asset_register_tracking_accumulated_depreciation_running_total": _b11_asset_register_running_total,
    "12_comparative_impact_straight_line_vs_diminishing_balance_early_years": _b12_comparative_early_years,
    "13_comparative_impact_straight_line_vs_diminishing_balance_later_years": _b13_comparative_later_years,
    "14_general_journal_recording_annual_depreciation_adjusting_entry": _b14_general_journal_depreciation,
    "15_general_ledger_accumulated_depreciation_negative_asset_contra_account": _b15_accumulated_depreciation_nature,
    "16_note_3_structure_carrying_value_beginning_of_year": _b16_note3_carrying_value_beginning,
    "17_note_3_movements_additions_at_cost_price": _b17_note3_additions_at_cost,
    "18_note_3_movements_disposals_recorded_strictly_at_carrying_value": _b18_note3_disposals_at_carrying_value,
    "19_note_3_reconciling_depreciation_on_disposed_asset_up_to_sale_date": _b19_depr_on_disposed_asset,
    "20_note_3_reconciling_depreciation_on_new_additions_from_purchase_date": _b20_depr_on_additions,
    "21_note_3_reconciling_depreciation_on_remaining_old_assets": _b21_depr_on_remaining_assets,
    "22_note_3_total_depreciation_for_the_year_aggregation": _b22_note3_total_depreciation_aggregation,
    "23_note_3_carrying_value_end_of_year_reconciliation": _b23_note3_closing_carrying_value,
    "24_note_3_cost_price_end_of_year_reconstruction": _b24_note3_closing_cost_price,
    "25_note_3_accumulated_depreciation_end_of_year_reconciliation": _b25_note3_closing_accumulated_depr,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

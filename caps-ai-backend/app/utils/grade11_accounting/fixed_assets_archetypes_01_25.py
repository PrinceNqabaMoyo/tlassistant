"""Grade 11 Accounting: Fixed Tangible Assets — Archetypes 01 to 25.

Covers:
- Asset Concepts, Historical Cost & Capitalization Rules (01-10)
- Straight-Line (Cost Price) Depreciation Mechanics (11-20)
- Diminishing Balance (Carrying Value) Mechanics, Part 1 (21-25)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Fixed Tangible Assets.md.
Zero synthetic shims. 6-pillar contract compliant.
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

FY_MONTHS = ["March", "April", "May", "June", "July", "August",
             "September", "October", "November", "December", "January", "February"]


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
# 01-10: ASSET CONCEPTS, HISTORICAL COST & CAPITALIZATION RULES
# =====================================================================

def arch_01(seed: int, **kw: Any) -> Dict[str, Any]:
    """01: Definition and recognition criteria of tangible non-current assets (IAS 16)."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    q = (f"**{biz}** of {city} buys a {asset} for {rand_fmt(cost)} to use in its daily operations for several years. "
         f"Which statement correctly explains why this item is recognised as a **tangible non-current asset (Property, Plant and Equipment)**?")
    correct = "It has physical substance, is held for use in the business (not for resale) and is expected to be used for more than one financial period."
    wrongs = [
        "It will be sold to customers within the next twelve months at a profit.",
        "It has no physical substance but gives the business a legal right such as a patent.",
        "It is purchased and consumed completely within the current financial year.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = (f"**Recognition of Tangible Non-Current Assets (IAS 16)**\n\n"
              + md_table(["Criterion", "Applied to the " + asset], [
                  ["Physical substance", "Yes - can be seen and touched"],
                  ["Held for use, not resale", "Yes - used in daily operations"],
                  ["Useful life > 1 period", "Yes - several years"],
                  ["Cost measured reliably", f"Yes - {rand_fmt(cost)}"]])
              + f"\n\nThe asset is therefore recorded under **{cls}** in the Tangible Assets note.")
    h = make_hints("Ask: can I touch it, and will it help earn income for more than one year?",
                   "Tangible = physical. Non-current = used for longer than 12 months and not bought to resell.", worked)
    d = build_asset_life_cycle_phases_svg(r, asset, 0)
    return finish("01_recognition_criteria_of_tangible_non_current_assets", q, opts, ai, worked, h, d)


def arch_02(seed: int, **kw: Any) -> Dict[str, Any]:
    """02: Historical cost = purchase price + transport + installation + site preparation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, price = pick_asset(r)
    transport = r.randint(4, 14) * 500
    install = r.randint(3, 12) * 500
    site = r.randint(2, 9) * 500
    training = r.randint(2, 6) * 500
    cost = price + transport + install + site
    q = (f"**{biz}** acquired a {asset}. Costs incurred: purchase price {rand_fmt(price)}; delivery to premises {rand_fmt(transport)}; "
         f"installation and erection {rand_fmt(install)}; site preparation {rand_fmt(site)}; and staff training on its use {rand_fmt(training)}. "
         f"Calculate the **historical cost** at which the asset must be capitalised.")
    opts, ai = money_options(r, cost, [cost + training, price, price + transport + install])
    worked = ("**Historical Cost = costs needed to bring the asset to its location and working condition**\n\n"
              + md_table(["Item", "Capitalise?", "Amount"], [
                  ["Purchase price", "Yes", rand_fmt(price)], ["Delivery", "Yes", rand_fmt(transport)],
                  ["Installation & erection", "Yes", rand_fmt(install)], ["Site preparation", "Yes", rand_fmt(site)],
                  ["Staff training", "No - expense", "-"], ["**Historical cost**", "", f"**{rand_fmt(cost)}**"]]))
    h = make_hints("Which costs are needed to get the asset ready for use?",
                   "Add price, delivery, installation and site preparation. Training is an operating expense.", worked)
    d = build_asset_life_cycle_phases_svg(r, asset, 0)
    return finish("02_historical_cost_purchase_price_plus_directly_attributable_costs", q, opts, ai, worked, h, d)


def arch_03(seed: int, **kw: Any) -> Dict[str, Any]:
    """03: Capital expenditure vs revenue expenditure."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ac = r.randint(18, 60) * 1000
    svc = r.randint(2, 9) * 500
    paint = r.randint(5, 20) * 500
    overhaul = r.randint(25, 80) * 1000
    q = (f"During the year **{biz}** spent: (a) {rand_fmt(ac)} installing a new air-conditioning system that increases the capacity of its factory; "
         f"(b) {rand_fmt(svc)} on the routine annual service of a vehicle; (c) {rand_fmt(paint)} repainting the exterior of the building; "
         f"(d) {rand_fmt(overhaul)} on an engine overhaul that extends the machine's useful life by five years. "
         f"Calculate the total **capital expenditure** to be added to the cost of tangible assets.")
    cap = ac + overhaul
    opts, ai = money_options(r, cap, [cap + svc, cap + paint, ac + overhaul + svc + paint])
    worked = ("**Capital vs Revenue Expenditure**\n\n"
              + md_table(["Item", "Effect", "Treatment", "Amount"], [
                  ["(a) New air-conditioning", "Increases capacity", "Capital", rand_fmt(ac)],
                  ["(b) Routine service", "Maintains performance", "Revenue (expense)", rand_fmt(svc)],
                  ["(c) Repainting", "Maintains appearance", "Revenue (expense)", rand_fmt(paint)],
                  ["(d) Engine overhaul", "Extends useful life", "Capital", rand_fmt(overhaul)],
                  ["**Total capital**", "", "", f"**{rand_fmt(cap)}**"]]))
    h = make_hints("Capital spending improves or extends the asset; revenue spending only maintains it.",
                   "Add only items (a) and (d).", worked)
    d = build_tangible_assets_note_structure_svg(r, cap * 3, cap, 0, cap // 4)
    return finish("03_capital_versus_revenue_expenditure_classification", q, opts, ai, worked, h, d)


def arch_04(seed: int, **kw: Any) -> Dict[str, Any]:
    """04: Land is not depreciated; only the buildings are."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    land = r.randint(8, 20) * 100000
    bld = r.randint(6, 15) * 100000
    rate = pick(r, [2, 4, 5])
    ans = bld * rate // 100
    q = (f"**{biz}** bought land and buildings in {city} for {rand_fmt(land + bld)}. A valuer allocated {rand_fmt(land)} to the land and "
         f"{rand_fmt(bld)} to the buildings. Buildings are depreciated at {pct_fmt(rate)} per annum on cost (straight-line). "
         f"Calculate the depreciation for the first full year.")
    opts, ai = money_options(r, ans, [(land + bld) * rate // 100, land * rate // 100, ans * 2])
    worked = (f"**Land has an unlimited useful life - it is not depreciated.**\n\n"
              + md_table(["Component", "Cost", "Rate", "Depreciation"], [
                  ["Land", rand_fmt(land), "0%", "R0"],
                  ["Buildings", rand_fmt(bld), pct_fmt(rate), rand_fmt(ans)]]))
    h = make_hints("Which part of the purchase wears out over time?", f"Apply {pct_fmt(rate)} only to the buildings.", worked)
    d = build_asset_register_card_svg(r, "Buildings", bld, rate, "Straight-line", 3)
    return finish("04_land_not_depreciated_buildings_depreciated", q, opts, ai, worked, h, d)


def arch_05(seed: int, **kw: Any) -> Dict[str, Any]:
    """05: Imported machinery: duty + transit insurance + testing capitalised; claimable VAT excluded."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    price = r.randint(90, 260) * 1000
    duty = r.randint(6, 25) * 500
    ins = r.randint(2, 9) * 500
    test = r.randint(2, 8) * 500
    vat = price * 15 // 100
    cost = price + duty + ins + test
    q = (f"**{biz}** imported a packaging machine. Invoice price {rand_fmt(price)} (excluding VAT); non-refundable import duty {rand_fmt(duty)}; "
         f"transit insurance {rand_fmt(ins)}; cost of test runs before production started {rand_fmt(test)}; VAT of {rand_fmt(vat)} is claimable from SARS. "
         f"Calculate the capitalised cost of the machine.")
    opts, ai = money_options(r, cost, [cost + vat, price + duty, price + duty + ins])
    worked = ("**Capitalised cost of imported equipment**\n\n"
              + md_table(["Item", "Included?", "Amount"], [
                  ["Invoice price", "Yes", rand_fmt(price)], ["Import duty", "Yes", rand_fmt(duty)],
                  ["Transit insurance", "Yes", rand_fmt(ins)], ["Testing before use", "Yes", rand_fmt(test)],
                  ["VAT claimable from SARS", "No - receivable from SARS", "-"], ["**Cost**", "", f"**{rand_fmt(cost)}**"]]))
    h = make_hints("Costs to get the machine ready for use are capitalised; recoverable VAT is not a cost.",
                   "Add price, duty, insurance and testing.", worked)
    d = build_asset_life_cycle_phases_svg(r, "Packaging machine", 0)
    return finish("05_equipment_capitalisation_duty_insurance_testing", q, opts, ai, worked, h, d)


def arch_06(seed: int, **kw: Any) -> Dict[str, Any]:
    """06: Vehicle capitalisation: registration, tracker, initial licence capitalised; renewal & fuel expensed."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    price = r.randint(180, 450) * 1000
    reg = r.randint(2, 6) * 250
    track = r.randint(3, 9) * 500
    lic = r.randint(2, 5) * 250
    renew = r.randint(2, 5) * 250
    fuel = r.randint(1, 4) * 500
    cost = price + reg + track + lic
    q = (f"**{biz}** purchased a delivery vehicle: price {rand_fmt(price)}; registration fee {rand_fmt(reg)}; tracking unit installed {rand_fmt(track)}; "
         f"initial licence fee {rand_fmt(lic)}; first annual licence renewal one year later {rand_fmt(renew)}; fuel for the first month {rand_fmt(fuel)}. "
         f"Calculate the cost price of the vehicle in the books.")
    opts, ai = money_options(r, cost, [cost + renew + fuel, price, cost + fuel])
    worked = ("**Vehicle cost price**\n\n"
              + md_table(["Item", "Treatment", "Amount"], [
                  ["Purchase price", "Capital", rand_fmt(price)], ["Registration", "Capital", rand_fmt(reg)],
                  ["Tracking unit", "Capital", rand_fmt(track)], ["Initial licence", "Capital", rand_fmt(lic)],
                  ["Licence renewal", "Expense (Licences)", "-"], ["Fuel", "Expense (Fuel)", "-"],
                  ["**Cost price**", "", f"**{rand_fmt(cost)}**"]]))
    h = make_hints("Once-off costs to put the vehicle on the road are capital; running costs are expenses.",
                   "Exclude renewal and fuel.", worked)
    d = build_asset_register_card_svg(r, "Delivery vehicle", cost, 20, "Straight-line", 2)
    return finish("06_motor_vehicle_capitalisation_registration_tracker_licence", q, opts, ai, worked, h, d)


def arch_07(seed: int, **kw: Any) -> Dict[str, Any]:
    """07: Internal control over fixed assets."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    q = (f"The owners of **{biz}** ({city}) fear 'ghost assets' - assets in the register that no longer exist or were sold without authority. "
         f"Which internal control would **best detect** this risk?")
    correct = "An annual physical verification of every asset (barcode/tag) against the asset register by a person independent of the asset custodian."
    wrongs = ["Allowing the custodian of each asset to update the register without review.",
              "Recording all fixed asset purchases in the Cash Payments Journal only.",
              "Depreciating every asset to R1 in its first year of use."]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = ("**Internal controls over tangible assets**\n\n"
              + md_table(["Control", "Purpose"], [
                  ["Asset register with unique tag/barcode", "Identifies each asset"],
                  ["Annual physical count vs register", "Detects missing or ghost assets"],
                  ["Independent verifier", "Segregation of duties"],
                  ["Written authority for disposal", "Prevents unauthorised sales"]]))
    h = make_hints("A detective control compares what is recorded with what physically exists.",
                   "Look for a count done by someone other than the custodian.", worked)
    d = build_asset_register_card_svg(r, asset, cost, 20, "Straight-line", 2, "Physical verification: sighted and tagged")
    return finish("07_internal_control_asset_verification_against_register", q, opts, ai, worked, h, d,
                  ["fixed_asset_internal_control_confusion", "segregation_of_duties_confusion"])


def arch_08(seed: int, **kw: Any) -> Dict[str, Any]:
    """08: Contents of the fixed asset register."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    q = (f"**{biz}** keeps a Fixed Asset Register for its {asset}. Which set of details must be recorded for **each** asset?")
    correct = "Asset number, description and serial number, location, custodian, date acquired, cost price, depreciation rate and accumulated depreciation."
    wrongs = ["Supplier's bank account number, selling price to customers and staff leave balances.",
              "Only the cost price - all other details are in the General Ledger.",
              "The owner's personal drawings and the bank balance at year-end."]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = ("**Fixed Asset Register - minimum information**\n\n"
              + md_table(["Field", "Why it is needed"], [
                  ["Asset number / serial", "Unique identification"], ["Location & custodian", "Accountability and verification"],
                  ["Date and cost price", "Basis of depreciation"], ["Rate & accumulated depreciation", "Carrying value"]]))
    h = make_hints("A register must let you find, identify and value every asset.", "Check the depreciation method (straight-line vs diminishing balance), pro-rata months, and carrying-value floor of R1.", worked)
    d = build_asset_register_card_svg(r, asset, cost, 20, "Straight-line", 3)
    return finish("08_fixed_asset_register_required_details", q, opts, ai, worked, h, d)


def arch_09(seed: int, **kw: Any) -> Dict[str, Any]:
    """09: Preventative maintenance schedule cost (revenue expenditure)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    km_m = r.randint(2, 6) * 1000
    interval = pick(r, [10000, 15000])
    cost_each = r.randint(8, 22) * 250
    services = km_m * 12 // interval
    ans = services * cost_each
    q = (f"A delivery vehicle of **{biz}** travels {km_m} km per month. The preventative maintenance schedule requires a service every {interval} km at "
         f"{rand_fmt(cost_each)} per service. Calculate the maintenance expense for a full 12-month year (services are only done on full intervals).")
    opts, ai = money_options(r, ans, [ans + cost_each, max(ans - cost_each, cost_each), km_m * 12 // interval * cost_each * 2])
    worked = (f"**Preventative maintenance is revenue expenditure (Repairs & Maintenance)**\n\n"
              f"- Annual distance = {km_m} km x 12 = {km_m * 12} km\n- Services = {km_m * 12} / {interval} = {services}\n"
              f"- Expense = {services} x {rand_fmt(cost_each)} = **{rand_fmt(ans)}**\n\nNone of this is added to the cost of the vehicle.")
    h = make_hints("How many service intervals fit into one year of driving?", "Annual km / interval = services; multiply by cost per service.", worked)
    d = build_asset_life_cycle_phases_svg(r, "Delivery vehicle", 1)
    return finish("09_preventative_maintenance_schedule_expense_calculation", q, opts, ai, worked, h, d)


def arch_10(seed: int, **kw: Any) -> Dict[str, Any]:
    """10: Adequate insurance - average clause."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, _ = pick_asset(r)
    repl = r.randint(8, 20) * 50000
    frac = pick(r, [50, 60, 75])
    insured = repl * frac // 100
    loss = r.randint(3, 7) * 20000
    ans = loss * frac // 100
    q = (f"**{biz}** insured its {asset} for {rand_fmt(insured)}, but its replacement value is {rand_fmt(repl)}. The insurance policy has an **average clause**. "
         f"The asset suffers partial damage costing {rand_fmt(loss)} to repair. Calculate the amount the insurer will pay.")
    opts, ai = money_options(r, ans, [loss, loss - ans if loss - ans > 0 else loss + 1000, insured])
    worked = (f"**Average clause: Claim = Loss x (Sum insured / Replacement value)**\n\n"
              f"- Insured fraction = {rand_fmt(insured)} / {rand_fmt(repl)} = {frac}%\n- Claim = {rand_fmt(loss)} x {frac}% = **{rand_fmt(ans)}**\n\n"
              f"The business bears the remaining {rand_fmt(loss - ans)} because it was under-insured.")
    h = make_hints("Under-insurance reduces every claim proportionally.", "Multiply the loss by insured value / replacement value.", worked)
    d = build_asset_life_cycle_phases_svg(r, asset, 1)
    return finish("10_insurance_replacement_value_average_clause_claim", q, opts, ai, worked, h, d)


# =====================================================================
# 11-20: STRAIGHT-LINE (COST PRICE) DEPRECIATION
# =====================================================================

def arch_11(seed: int, **kw: Any) -> Dict[str, Any]:
    """11: SL formula: Cost x Rate%."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 12, 15, 20, 25])
    ans = sl_dep(cost, rate)
    q = (f"**{biz}** owns a {asset} that cost {rand_fmt(cost)}. It is depreciated at {pct_fmt(rate)} per annum on **cost price** (straight-line). "
         f"Calculate the annual depreciation.")
    opts, ai = money_options(r, ans, [sl_dep(cost, rate) * 2, cost * (rate + 5) // 100, cost - ans])
    worked = (f"**Straight-line: Depreciation = Cost price x Rate**\n\n- {rand_fmt(cost)} x {pct_fmt(rate)} = **{rand_fmt(ans)}** every year.")
    h = make_hints("Straight-line charges the same amount every year.", "Multiply the cost price by the rate.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", 4)
    return finish("11_straight_line_depreciation_cost_times_rate", q, opts, ai, worked, h, d)


def arch_12(seed: int, **kw: Any) -> Dict[str, Any]:
    """12: SL with residual value and useful life."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    life = pick(r, [4, 5, 8, 10])
    resid = cost * pick(r, [10, 15, 20]) // 100
    ans = (cost - resid) // life
    q = (f"**{biz}** bought a {asset} for {rand_fmt(cost)}. Its estimated useful life is {life} years and its estimated residual (scrap) value is {rand_fmt(resid)}. "
         f"Calculate the annual straight-line depreciation.")
    opts, ai = money_options(r, ans, [cost // life, (cost + resid) // life, (cost - resid) // (life + 1)])
    worked = (f"**Annual depreciation = (Cost - Residual value) / Useful life**\n\n- ({rand_fmt(cost)} - {rand_fmt(resid)}) / {life} = **{rand_fmt(ans)}**")
    h = make_hints("Only the depreciable amount (cost less residual) is written off.", "Divide (cost - residual) by the useful life.", worked)
    d = build_asset_register_card_svg(r, asset, cost, round(ans * 100 / cost, 1), "Straight-line", min(life, 5))
    return finish("12_straight_line_with_residual_value_and_useful_life", q, opts, ai, worked, h, d)


def arch_13(seed: int, **kw: Any) -> Dict[str, Any]:
    """13: Pro-rata SL for an asset bought part-way through the year."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 15, 20, 25])
    m = r.randint(3, 9)
    ans = sl_dep(cost, rate, m)
    q = (f"**{biz}** has a financial year ending 28 February. On 1 {_start_month(m)} it bought a {asset} for {rand_fmt(cost)}, depreciated at {pct_fmt(rate)} p.a. "
         f"on cost (straight-line). Calculate the depreciation for the first financial year.")
    opts, ai = money_options(r, ans, [sl_dep(cost, rate), sl_dep(cost, rate, 12 - m), sl_dep(cost, rate, m + 1)])
    worked = (f"**Months held** = {_start_month(m)} to February = **{m} months**\n\n- {rand_fmt(cost)} x {pct_fmt(rate)} x {m}/12 = **{rand_fmt(ans)}**")
    h = make_hints("The asset was only owned for part of the year.", "Count the months from the purchase month to February inclusive.", worked)
    d = build_asset_life_cycle_phases_svg(r, asset, 2)
    return finish("13_pro_rata_straight_line_depreciation_part_year", q, opts, ai, worked, h, d)


def arch_14(seed: int, **kw: Any) -> Dict[str, Any]:
    """14: Cumulative accumulated depreciation under SL."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 15, 20])
    n = r.randint(3, 5)
    acc = sl_dep(cost, rate) * n
    q = (f"**{biz}** bought a {asset} for {rand_fmt(cost)} at the start of year 1 and depreciates it at {pct_fmt(rate)} p.a. on cost. "
         f"Calculate the **accumulated depreciation** at the end of year {n}.")
    opts, ai = money_options(r, acc, [sl_dep(cost, rate) * (n - 1), sl_dep(cost, rate) * (n + 1), cost - acc])
    rows = [[f"Year {i}", rand_fmt(sl_dep(cost, rate)), rand_fmt(sl_dep(cost, rate) * i), rand_fmt(cost - sl_dep(cost, rate) * i)] for i in range(1, n + 1)]
    worked = "**Straight-line schedule**\n\n" + md_table(["Year", "Depreciation", "Accumulated", "Carrying value"], rows) + f"\n\nAccumulated depreciation after year {n} = **{rand_fmt(acc)}**."
    h = make_hints("Straight-line adds the same amount each year.", f"Multiply annual depreciation by {n}.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", n)
    return finish("14_cumulative_accumulated_depreciation_straight_line", q, opts, ai, worked, h, d)


def arch_15(seed: int, **kw: Any) -> Dict[str, Any]:
    """15: R1 rule when fully depreciated."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25])
    yrs = 100 // rate
    d_ann = sl_dep(cost, rate)
    ans = cost - d_ann * (yrs - 1) - 1
    q = (f"**{biz}** bought a {asset} for {rand_fmt(cost)} depreciated at {pct_fmt(rate)} p.a. on cost. The business keeps fully depreciated assets in the register at a "
         f"nominal carrying value of **R1**. Calculate the depreciation charged in year {yrs}.")
    opts, ai = money_options(r, ans, [d_ann, ans + 1, d_ann + 1])
    worked = (f"- Annual depreciation = {rand_fmt(d_ann)}\n- Accumulated after {yrs - 1} years = {rand_fmt(d_ann * (yrs - 1))}\n"
              f"- Carrying value start of year {yrs} = {rand_fmt(cost - d_ann * (yrs - 1))}\n- Depreciation year {yrs} = CV - R1 = **{rand_fmt(ans)}**")
    h = make_hints("The asset may not be written below R1.", "Depreciation = carrying value at start of the year less R1.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", min(yrs, 5))
    return finish("15_nominal_r1_carrying_value_rule_final_year", q, opts, ai, worked, h, d)


def arch_16(seed: int, **kw: Any) -> Dict[str, Any]:
    """16: Remaining depreciable amount approaching the R1 ceiling."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25])
    ann = sl_dep(cost, rate)
    acc = cost - (ann // 2)  # leaves carrying value of half an annual charge
    cv = cost - acc
    ans = cv - 1
    q = (f"**{biz}** has a {asset} that cost {rand_fmt(cost)} with accumulated depreciation of {rand_fmt(acc)} at the start of the year. The rate is {pct_fmt(rate)} p.a. on cost "
         f"and assets are never depreciated below R1. Calculate the depreciation for the year.")
    opts, ai = money_options(r, ans, [ann, cv, ann - 1])
    worked = (f"- Normal annual charge = {rand_fmt(ann)}\n- Carrying value = {rand_fmt(cost)} - {rand_fmt(acc)} = {rand_fmt(cv)}\n"
              f"- Maximum allowed = CV - R1 = {rand_fmt(ans)} (less than the normal charge)\n- Depreciation = **{rand_fmt(ans)}**")
    h = make_hints("Compare the normal charge with what is still available to write off.", "Take the smaller of the normal charge and (CV - R1).", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", 5)
    return finish("16_remaining_depreciable_amount_before_r1_ceiling", q, opts, ai, worked, h, d)


def arch_17(seed: int, **kw: Any) -> Dict[str, Any]:
    """17: SL schedule for two assets bought at different dates."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    rate = pick(r, [10, 15, 20])
    c1 = r.randint(10, 30) * 10000
    c2 = r.randint(8, 24) * 10000
    m = r.randint(3, 9)
    d1, d2 = sl_dep(c1, rate), sl_dep(c2, rate, m)
    tot = d1 + d2
    q = (f"**{biz}** (year-end 28 February) owns Machine A bought in an earlier year for {rand_fmt(c1)} and Machine B bought on 1 {_start_month(m)} of the current year for {rand_fmt(c2)}. "
         f"Both are depreciated at {pct_fmt(rate)} p.a. on cost. Calculate the **total** depreciation for the current year.")
    opts, ai = money_options(r, tot, [sl_dep(c1 + c2, rate), d1 + sl_dep(c2, rate, 12 - m), d2])
    worked = ("**Depreciation schedule**\n\n" + md_table(["Asset", "Cost", "Months", "Depreciation"], [
        ["Machine A", rand_fmt(c1), "12", rand_fmt(d1)], ["Machine B", rand_fmt(c2), str(m), rand_fmt(d2)], ["**Total**", "", "", f"**{rand_fmt(tot)}**"]]))
    h = make_hints("Treat each asset separately - one is for a full year, one for part of it.", "Pro-rate Machine B by months held.", worked)
    d = build_asset_register_card_svg(r, "Machines A and B", c1 + c2, rate, "Straight-line", 3)
    return finish("17_straight_line_schedule_multiple_assets_different_dates", q, opts, ai, worked, h, d)


def arch_18(seed: int, **kw: Any) -> Dict[str, Any]:
    """18: Capital addition part-way through year."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 15, 20])
    add = r.randint(4, 15) * 5000
    m = r.randint(3, 9)
    base, extra = sl_dep(cost, rate), sl_dep(add, rate, m)
    q = (f"**{biz}** owns a {asset} (cost {rand_fmt(cost)}, bought in an earlier year) depreciated at {pct_fmt(rate)} p.a. on cost. On 1 {_start_month(m)} (year-end 28 February) "
         f"a capital improvement of {rand_fmt(add)} was added to the asset. Calculate the total depreciation for the year on this asset.")
    tot = base + extra
    opts, ai = money_options(r, tot, [base, sl_dep(cost + add, rate), base + sl_dep(add, rate)])
    worked = ("**Improvement is depreciated from the date it is added**\n\n" + md_table(["Component", "Cost", "Months", "Depreciation"], [
        ["Original asset", rand_fmt(cost), "12", rand_fmt(base)], ["Improvement", rand_fmt(add), str(m), rand_fmt(extra)], ["**Total**", "", "", f"**{rand_fmt(tot)}**"]]))
    h = make_hints("The improvement did not exist for the whole year.", "Depreciate the addition only for the months since it was added.", worked)
    d = build_asset_register_card_svg(r, asset, cost + add, rate, "Straight-line", 3)
    return finish("18_capital_improvement_part_year_straight_line_adjustment", q, opts, ai, worked, h, d)


def arch_19(seed: int, **kw: Any) -> Dict[str, Any]:
    """19: General Journal entry for depreciation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [10, 15, 20])
    dep = sl_dep(cost, rate)
    q = (f"At year-end **{biz}** calculates depreciation of {rand_fmt(dep)} on its {asset}. Which General Journal entry records this correctly?")
    correct = f"Dr Depreciation {rand_fmt(dep)} / Cr Accumulated Depreciation on {cls} {rand_fmt(dep)}"
    wrongs = [f"Dr {cls} {rand_fmt(dep)} / Cr Depreciation {rand_fmt(dep)}",
              f"Dr Accumulated Depreciation on {cls} {rand_fmt(dep)} / Cr Depreciation {rand_fmt(dep)}",
              f"Dr Depreciation {rand_fmt(dep)} / Cr Bank {rand_fmt(dep)}"]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = ("**Year-end depreciation journal**\n\n" + md_table(["Account", "Debit", "Credit"], [
        ["Depreciation (expense)", rand_fmt(dep), ""], [f"Accumulated Depreciation on {cls}", "", rand_fmt(dep)]])
        + "\n\nDepreciation is a non-cash expense; the asset account stays at cost.")
    h = make_hints("Depreciation is an expense and no cash leaves the bank.", "Expense is debited; the contra-asset is credited.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Straight-line", 2)
    return finish("19_year_end_general_journal_straight_line_depreciation", q, opts, ai, worked, h, d,
                  ["depreciation_credited_to_asset_account", "depreciation_as_cash_payment_confusion"])


def arch_20(seed: int, **kw: Any) -> Dict[str, Any]:
    """20: Accounting equation effect of depreciation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    dep = sl_dep(cost, pick(r, [10, 15, 20]))
    q = (f"**{biz}** records depreciation of {rand_fmt(dep)} on its {asset}. What is the effect on the accounting equation (A = O + L)?")
    correct = f"Assets decrease by {rand_fmt(dep)}; Owner's Equity decreases by {rand_fmt(dep)}; Liabilities are unchanged."
    wrongs = [f"Assets increase by {rand_fmt(dep)}; Owner's Equity increases by {rand_fmt(dep)}; Liabilities are unchanged.",
              f"Assets decrease by {rand_fmt(dep)}; Liabilities decrease by {rand_fmt(dep)}; Owner's Equity is unchanged.",
              f"Assets are unchanged; Owner's Equity decreases by {rand_fmt(dep)}; Liabilities increase by {rand_fmt(dep)}."]
    opts, ai = shuffle_options(r, correct, wrongs)
    worked = ("**Depreciation and the equation**\n\n" + md_table(["Element", "Effect"], [
        ["Assets", f"- {rand_fmt(dep)} (carrying value falls)"], ["Owner's Equity", f"- {rand_fmt(dep)} (expense reduces profit)"], ["Liabilities", "No effect"]]))
    h = make_hints("Depreciation lowers the carrying value of an asset and is an expense.", "Expenses reduce Owner's Equity; no creditor is involved.", worked)
    d = build_tangible_assets_note_structure_svg(r, cost, 0, 0, dep)
    return finish("20_accounting_equation_effect_of_depreciation", q, opts, ai, worked, h, d)


# =====================================================================
# 21-25: DIMINISHING BALANCE (CARRYING VALUE) - PART 1
# =====================================================================

def arch_21(seed: int, **kw: Any) -> Dict[str, Any]:
    """21: DB formula (Cost - Accumulated Depreciation) x Rate."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [15, 20, 25, 30])
    acc = sl_dep(cost, 20) * r.randint(1, 2)
    cv = cost - acc
    ans = int(round(cv * rate / 100))
    q = (f"**{biz}** depreciates its {asset} (cost {rand_fmt(cost)}) at {pct_fmt(rate)} p.a. on the **diminishing balance** (carrying value). "
         f"Accumulated depreciation at the start of the year is {rand_fmt(acc)}. Calculate the depreciation for the year.")
    opts, ai = money_options(r, ans, [int(round(cost * rate / 100)), int(round(acc * rate / 100)), int(round((cv - 1000) * rate / 100))])
    worked = (f"**Diminishing balance: (Cost - Accumulated depreciation) x Rate**\n\n- ({rand_fmt(cost)} - {rand_fmt(acc)}) x {pct_fmt(rate)} = {rand_fmt(cv)} x {pct_fmt(rate)} = **{rand_fmt(ans)}**")
    h = make_hints("The rate is applied to what the asset is worth now, not what it cost.", "Subtract accumulated depreciation first.", worked)
    d = build_depreciation_comparison_graph_svg(r, asset, cost, 20, rate)
    return finish("21_diminishing_balance_formula_on_carrying_value", q, opts, ai, worked, h, d)


def arch_22(seed: int, **kw: Any) -> Dict[str, Any]:
    """22: Carrying value at beginning of year as the base; ask closing carrying value."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25, 30])
    sched = db_schedule(cost, rate, 2)
    ans = sched[1][2]
    q = (f"**{biz}** bought a {asset} for {rand_fmt(cost)} at the start of year 1 and depreciates it at {pct_fmt(rate)} p.a. on the diminishing balance. "
         f"Calculate the **carrying value at the end of year 2**.")
    opts, ai = money_options(r, ans, [cost - 2 * sched[0][0], sched[0][2], int(round(cost * (100 - rate) / 100 * (100 - rate) / 100)) + 1000])
    worked = ("**Opening carrying value is the base each year**\n\n" + md_table(["Year", "Opening CV", "Depreciation", "Closing CV"], [
        ["1", rand_fmt(cost), rand_fmt(sched[0][0]), rand_fmt(sched[0][2])], ["2", rand_fmt(sched[0][2]), rand_fmt(sched[1][0]), rand_fmt(ans)]]))
    h = make_hints("Year 2 starts with the closing value of year 1.", f"Year 2 depreciation = year 1 closing CV x {pct_fmt(rate)}.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Diminishing balance", 3)
    return finish("22_opening_carrying_value_as_depreciation_base", q, opts, ai, worked, h, d)


def arch_23(seed: int, **kw: Any) -> Dict[str, Any]:
    """23: Multi-year DB decay: depreciation in year 3."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25, 30])
    sched = db_schedule(cost, rate, 3)
    ans = sched[2][0]
    q = (f"**{biz}** bought a {asset} for {rand_fmt(cost)} on 1 March of year 1 and depreciates it at {pct_fmt(rate)} p.a. on the diminishing balance. "
         f"Calculate the depreciation charged in **year 3**.")
    opts, ai = money_options(r, ans, [sched[0][0], sched[1][0], sched[2][0] + sched[0][0] // 10])
    worked = ("**Depreciation declines year by year**\n\n" + md_table(["Year", "Opening CV", "Depreciation", "Accumulated", "Closing CV"], [
        [str(i + 1), rand_fmt(cost if i == 0 else sched[i - 1][2]), rand_fmt(sched[i][0]), rand_fmt(sched[i][1]), rand_fmt(sched[i][2])] for i in range(3)]))
    h = make_hints("Each year's charge is smaller than the last.", "Build the schedule year by year.", worked)
    d = build_depreciation_comparison_graph_svg(r, asset, cost, 20, rate)
    return finish("23_multi_year_diminishing_balance_decay_schedule", q, opts, ai, worked, h, d)


def arch_24(seed: int, **kw: Any) -> Dict[str, Any]:
    """24: Pro-rata DB for a new asset; ask year-2 depreciation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    rate = pick(r, [20, 25, 30])
    m = r.randint(3, 9)
    d1 = int(round(cost * rate / 100 * m / 12))
    d2 = int(round((cost - d1) * rate / 100))
    q = (f"**{biz}** (year-end 28 February) bought a {asset} for {rand_fmt(cost)} on 1 {_start_month(m)}. Depreciation is {pct_fmt(rate)} p.a. on the diminishing balance, "
         f"pro-rated in the first year. Calculate the depreciation for the **second** financial year.")
    opts, ai = money_options(r, d2, [d1, int(round(cost * rate / 100)), int(round((cost - d1 * 12 // m) * rate / 100))])
    worked = (f"**Year 1 (pro-rata, {m} months)**: {rand_fmt(cost)} x {pct_fmt(rate)} x {m}/12 = {rand_fmt(d1)}\n\n"
              f"**Year 2 (full year)**: ({rand_fmt(cost)} - {rand_fmt(d1)}) x {pct_fmt(rate)} = {rand_fmt(cost - d1)} x {pct_fmt(rate)} = **{rand_fmt(d2)}**")
    h = make_hints("Only the first year is pro-rated.", "Year 2 uses the carrying value after the part-year charge.", worked)
    d = build_asset_register_card_svg(r, asset, cost, rate, "Diminishing balance", 3)
    return finish("24_pro_rata_diminishing_balance_new_asset_second_year", q, opts, ai, worked, h, d)


def arch_25(seed: int, **kw: Any) -> Dict[str, Any]:
    """25: Compare SL and DB: higher early depreciation."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    asset, cls, cost = pick_asset(r)
    sl_rate = pick(r, [10, 15])
    db_rate = sl_rate + pick(r, [10, 15])
    sl1, db1 = sl_dep(cost, sl_rate), int(round(cost * db_rate / 100))
    q = (f"**{biz}** is deciding how to depreciate a new {asset} costing {rand_fmt(cost)}: straight-line at {pct_fmt(sl_rate)} on cost, or diminishing balance at {pct_fmt(db_rate)}. "
         f"By how much will the **year 1** depreciation under the diminishing-balance method exceed that under straight-line?")
    diff = db1 - sl1
    opts, ai = money_options(r, diff, [db1, sl1, diff + sl1 // 5])
    worked = ("**Comparison in year 1**\n\n" + md_table(["Method", "Rate", "Year 1 depreciation"], [
        ["Straight-line", pct_fmt(sl_rate), rand_fmt(sl1)], ["Diminishing balance", pct_fmt(db_rate), rand_fmt(db1)], ["**Difference**", "", f"**{rand_fmt(diff)}**"]])
        + "\n\nDiminishing balance front-loads depreciation; straight-line spreads it evenly.")
    h = make_hints("In year 1 both methods apply their rate to the full cost.", "Subtract the straight-line charge from the diminishing-balance charge.", worked)
    d = build_depreciation_comparison_graph_svg(r, asset, cost, sl_rate, db_rate)
    return finish("25_straight_line_versus_diminishing_balance_comparison", q, opts, ai, worked, h, d)


_FUNCS = [arch_01, arch_02, arch_03, arch_04, arch_05, arch_06, arch_07, arch_08, arch_09, arch_10,
          arch_11, arch_12, arch_13, arch_14, arch_15, arch_16, arch_17, arch_18, arch_19, arch_20,
          arch_21, arch_22, arch_23, arch_24, arch_25]

_KEYS = [
    "01_recognition_criteria_of_tangible_non_current_assets",
    "02_historical_cost_purchase_price_plus_directly_attributable_costs",
    "03_capital_versus_revenue_expenditure_classification",
    "04_land_not_depreciated_buildings_depreciated",
    "05_equipment_capitalisation_duty_insurance_testing",
    "06_motor_vehicle_capitalisation_registration_tracker_licence",
    "07_internal_control_asset_verification_against_register",
    "08_fixed_asset_register_required_details",
    "09_preventative_maintenance_schedule_expense_calculation",
    "10_insurance_replacement_value_average_clause_claim",
    "11_straight_line_depreciation_cost_times_rate",
    "12_straight_line_with_residual_value_and_useful_life",
    "13_pro_rata_straight_line_depreciation_part_year",
    "14_cumulative_accumulated_depreciation_straight_line",
    "15_nominal_r1_carrying_value_rule_final_year",
    "16_remaining_depreciable_amount_before_r1_ceiling",
    "17_straight_line_schedule_multiple_assets_different_dates",
    "18_capital_improvement_part_year_straight_line_adjustment",
    "19_year_end_general_journal_straight_line_depreciation",
    "20_accounting_equation_effect_of_depreciation",
    "21_diminishing_balance_formula_on_carrying_value",
    "22_opening_carrying_value_as_depreciation_base",
    "23_multi_year_diminishing_balance_decay_schedule",
    "24_pro_rata_diminishing_balance_new_asset_second_year",
    "25_straight_line_versus_diminishing_balance_comparison",
]

BUILDERS_01_25: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_01_25: List[str] = list(_KEYS)

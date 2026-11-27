"""Grade 11 Accounting: Disposal of Tangible Assets — Archetypes 01 to 25.

Covers:
- Asset Disposal Principles, Acquisition Cost & Carrying Value (01–10)
- General Journal Entries for Asset Disposal & Pro-Rata Depreciation (11–20)
- Profit or Loss on Disposal Calculation & Ledger Posting (21–25)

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
# 01–10: ASSET DISPOSAL PRINCIPLES, ACQUISITION COST & CARRYING VALUE
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition of tangible fixed assets, economic utility, and reasons for disposal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Vehicle", "Office Equipment", "Warehouse Forklift", "Packaging Machine"])

    q_text = (
        f"**{biz}** ({partners}) reviews its Fixed Asset Register at the end of the financial year. "
        f"Management decides to dispose of an old **{asset}**. "
        f"Which statement best explains the valid accounting justifications for disposing of a tangible fixed asset?"
    )

    options = [
        f"The asset has reached the end of its useful economic life, suffered physical wear-and-tear or obsolescence, incurs excessive maintenance costs, or has been replaced by more modern and efficient technology.",
        f"The asset's market value temporarily dropped below cost price, requiring immediate mandatory disposal under South African GAAP.",
        f"Disposing of fixed assets is required annually by the South African Revenue Service to calculate corporate tax.",
        f"Tangible fixed assets must be discarded every two years to prevent the business from accumulating non-current assets.",
    ]
    ans_idx = 0

    worked = (
        f"**Tangible Fixed Asset Disposal Principles ({biz})**\n\n"
        f"- **Definition**: Tangible fixed assets (Property, Plant, and Equipment - IAS 16) are long-term resources owned and controlled by the business to generate operating revenue over multiple financial periods.\n"
        f"- **Reasons for Disposal**:\n"
        f"  1. **Wear-and-Tear**: Physical deterioration where repair costs exceed the economic return from continued use.\n"
        f"  2. **Technological Obsolescence**: Availability of modern machinery that operates faster, cheaper, and with fewer breakdowns.\n"
        f"  3. **Capacity Constraints**: Business expansion necessitating larger commercial equipment or vehicle fleet upgrades.\n"
        f"  4. **Casualty / Destruction**: Damage from accidents, flood, or fire where the asset is scrapped or replaced via insurance."
    )

    hints = make_hints(
        "Why does a business retire or sell its vehicles or machinery?",
        "Assets are disposed of when they become worn out, obsolete, too costly to maintain, or superseded by modern equipment.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset)
    return finish("01_definition_and_reasons_for_asset_disposal", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Acquisition Cost determination: purchase price + transport + installation."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_type = pick(r, ["Industrial Lathe", "Commercial Delivery Van", "Computer Server System", "Refrigeration Unit"])

    base_price = r.randint(120, 240) * 1000
    delivery_fee = r.randint(4, 9) * 1000
    installation_fee = r.randint(6, 12) * 1000
    initial_service_contract = r.randint(3, 7) * 1000  # Operating expense, NOT capitalized

    capitalized_cost = base_price + delivery_fee + installation_fee

    q_text = (
        f"**{biz}** ({partners}) acquired a new **{asset_type}**. The invoices reveal the following costs incurred:\n"
        f"• Basic purchase invoice price: **{rand_fmt(base_price)}**\n"
        f"• Special delivery and freight charges to factory premises: **{rand_fmt(delivery_fee)}**\n"
        f"• Professional installation, calibration, and electrical erection: **{rand_fmt(installation_fee)}**\n"
        f"• Routine annual maintenance service contract for the upcoming year: **{rand_fmt(initial_service_contract)}**\n\n"
        f"According to historical cost accounting standards (IAS 16), at what total acquisition cost price should "
        f"the {asset_type} be capitalized in the General Ledger?"
    )

    options = [
        f"{rand_fmt(capitalized_cost)} (Base purchase price {rand_fmt(base_price)} + Delivery {rand_fmt(delivery_fee)} + Installation {rand_fmt(installation_fee)}; routine maintenance is an operating expense).",
        f"{rand_fmt(capitalized_cost + initial_service_contract)} (All expenses including the routine annual service contract must be capitalized to the asset account).",
        f"{rand_fmt(base_price)} (Only the basic purchase invoice price can be capitalized; delivery and installation must be expensed immediately).",
        f"{rand_fmt(base_price + delivery_fee)} (Installation fees cannot be capitalized under South African curriculum rules).",
    ]
    ans_idx = 0

    worked = (
        f"**Historical Acquisition Cost Determination ({asset_type})**\n\n"
        f"1. **Capitalization Rule**: All costs directly attributable to bringing the asset to its present location and condition necessary for it to be capable of operating as intended by management MUST be capitalized to the asset account.\n"
        f"2. **Calculation**:\n"
        f"   - Purchase Price: {rand_fmt(base_price)}\n"
        f"   - Delivery / Transport: {rand_fmt(delivery_fee)}\n"
        f"   - Installation / Erection: {rand_fmt(installation_fee)}\n"
        f"   - **Total Capitalized Cost**: **{rand_fmt(capitalized_cost)}**\n"
        f"3. **Excluded Item**: Routine maintenance contract ({rand_fmt(initial_service_contract)}) is a future operating expense, expensed in the Statement of Comprehensive Income when incurred."
    )

    hints = make_hints(
        "Which expenses get added to the asset's cost price to get it ready for use?",
        "Purchase price + transport + installation are capitalized. Routine future maintenance is an operating expense.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset_type, cost_price=capitalized_cost, acc_depr=0, proceeds=capitalized_cost)
    return finish("02_acquisition_cost_capitalization_determination", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Concept of accumulated depreciation as a negative asset contra account."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_name = pick(r, ["Vehicles", "Equipment"])

    cost = r.randint(180, 360) * 1000
    acc_depr = int(cost * r.choice([0.35, 0.45, 0.55]))
    cv = cost - acc_depr

    q_text = (
        f"The Trial Balance of **{biz}** reflects **{asset_name} at cost: {rand_fmt(cost)}** and "
        f"**Accumulated Depreciation on {asset_name}: {rand_fmt(acc_depr)}**. "
        f"Which statement correctly describes the accounting classification and reporting function of the "
        f"**Accumulated Depreciation** account?"
    )

    options = [
        f"It is a negative asset (contra-asset) account with a credit balance that accumulates total depreciation written off since acquisition, deducted directly from the asset's cost price to disclose carrying value ({rand_fmt(cv)}) in the Balance Sheet.",
        f"It is an accumulated cash reserve fund deposited in a fixed bank account to purchase a replacement vehicle in future years.",
        f"It is a non-current liability owed to commercial equipment suppliers that must be paid back within 12 months.",
        f"It is an owner's equity capital reserve that increases the partners' capital contributions.",
    ]
    ans_idx = 0

    worked = (
        f"**Nature of Accumulated Depreciation ({asset_name})**\n\n"
        f"- **Classification**: Contra-Asset (Negative Asset) account.\n"
        f"- **Normal Balance**: Credit (reduces the debit balance of the corresponding tangible asset account).\n"
        f"- **Primary Function**: It preserves the historical cost of the asset in the primary asset account while accumulating the total cumulative economic wear-and-tear written off over its lifespan.\n"
        f"- **Carrying Value**: Cost ({rand_fmt(cost)}) − Accumulated Depreciation ({rand_fmt(acc_depr)}) = **{rand_fmt(cv)}**.\n"
        f"- **Common Misconception**: It does NOT represent cash set aside in a bank vault for replacements."
    )

    hints = make_hints(
        "Is accumulated depreciation an expense, a cash fund, a liability, or a contra-asset?",
        "It is a contra-asset account with a credit balance that reduces the asset cost to carrying value on the Balance Sheet.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset_name, cost_price=cost, acc_depr=acc_depr, proceeds=cv)
    return finish("03_accumulated_depreciation_contra_asset_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Carrying value (Book value) calculation: Cost Price minus Accumulated Depreciation."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Van", "Computer Network", "Excavator", "Printing Press"])

    cost = r.randint(150, 400) * 1000
    acc_pct = r.choice([30, 40, 50, 60, 70])
    acc_depr = int(cost * (acc_pct / 100))
    cv = cost - acc_depr

    q_text = (
        f"On 1 March 20.8, the Fixed Asset Register of **{biz}** shows the following figures for a **{asset}**:\n"
        f"• Original Cost Price: **{rand_fmt(cost)}**\n"
        f"• Accumulated Depreciation to date: **{rand_fmt(acc_depr)}** ({acc_pct}% written off)\n\n"
        f"What is the **Carrying Value (Book Value)** of the {asset} on this date, and what does this figure represent?"
    )

    options = [
        f"{rand_fmt(cv)}; it represents the unamortized net cost of the asset remaining to be written off over its remaining useful life.",
        f"{rand_fmt(cost + acc_depr)}; it represents the total insured replacement value of the asset in today's market.",
        f"{rand_fmt(acc_depr)}; it represents the cash scrap value guaranteed upon disposal.",
        f"{rand_fmt(cv // 2)}; it represents the maximum second-hand market price allowed by SARS.",
    ]
    ans_idx = 0

    worked = (
        f"**Carrying Value Calculation ({asset})**\n\n"
        f"- **Formula**: $\\text{{Carrying Value}} = \\text{{Cost Price}} - \\text{{Accumulated Depreciation}}$\n"
        f"- **Cost Price**: {rand_fmt(cost)}\n"
        f"- **Accumulated Depreciation**: {rand_fmt(acc_depr)}\n"
        f"- **Carrying Value**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n\n"
        f"**Significance**: Carrying value is the net historical cost recorded in the accounting records that has not yet been allocated to depreciation expense."
    )

    hints = make_hints(
        "Subtract accumulated depreciation from original cost price.",
        f"Evaluate {rand_fmt(cost)} - {rand_fmt(acc_depr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=acc_depr, proceeds=cv)
    return finish("04_carrying_value_calculation_and_interpretation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: The statutory minimum carrying value rule (R1 nominal book value)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Heavy Duty Truck", "Warehouse Crane", "Factory Generator"])

    cost = r.randint(200, 500) * 1000
    # Fully depreciated asset
    max_acc_depr = cost - 1

    q_text = (
        f"**{biz}** owns a **{asset}** with an original cost price of **{rand_fmt(cost)}**. "
        f"The asset has been fully depreciated over its initial useful life, but it remains in active operational use "
        f"on the factory floor.\n\n"
        f"According to South African accounting practice, what is the maximum accumulated depreciation that can be "
        f"recorded, and why must the asset be retained at a **carrying value of R1**?"
    )

    options = [
        f"Maximum accumulated depreciation: {rand_fmt(max_acc_depr)}; the asset must be retained at a nominal carrying value of R1 so that it continues to be tracked on the Fixed Asset Register and accounted for in the Balance Sheet until physically retired or sold.",
        f"Maximum accumulated depreciation: {rand_fmt(cost)}; the carrying value becomes R0 and the asset must be immediately removed from the asset register and deleted from the books.",
        f"Maximum accumulated depreciation: {rand_fmt(cost + 10000)}; the business must record a negative carrying value as a liability.",
        f"Maximum accumulated depreciation: R1; depreciation can never exceed the nominal coin value under SARS regulations.",
    ]
    ans_idx = 0

    worked = (
        f"**The R1 Nominal Carrying Value Rule ({asset})**\n\n"
        f"1. **Cost Price**: {rand_fmt(cost)}\n"
        f"2. **Rule**: An asset that is 100% depreciated but remains in active physical service MUST NOT be written off to R0.\n"
        f"3. **Maximum Accumulated Depreciation**: {rand_fmt(cost)} − R1 = **{rand_fmt(max_acc_depr)}**\n"
        f"4. **Carrying Value Retained**: **R1** (nominal tracking value)\n\n"
        f"**Governance Rationale**: If an asset is reduced to R0, it risks disappearing from the Fixed Asset Register, eliminating internal control and exposing the business to undetected physical theft."
    )

    hints = make_hints(
        "Why can't an asset in active use have a carrying value of R0?",
        "It must retain a nominal carrying value of R1 to remain visible on the Fixed Asset Register for tracking and physical control.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=max_acc_depr, proceeds=1)
    return finish("05_statutory_minimum_carrying_value_nominal_one_rand", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: The 4-step Asset Disposal sequence."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Vehicle", "Manufacturing Equipment", "Office Server"])

    q_text = (
        f"When **{biz}** sells or trades in an existing **{asset}** partway through the financial year, "
        f"the bookkeeper must execute the standardized **4-Step Asset Disposal Sequence** in the accounting records.\n\n"
        f"Which of the following outlines the correct chronological 4-step procedure?"
    )

    options = [
        "Step 1: Calculate and record pro-rata depreciation for the current year up to the disposal date; Step 2: Transfer the asset cost price to Asset Disposal; Step 3: Transfer total accumulated depreciation to Asset Disposal; Step 4: Record disposal proceeds and close off profit or loss.",
        "Step 1: Record cash received in CRJ; Step 2: Delete the asset from the ledger; Step 3: Write off remaining cost as Bad Debts; Step 4: Issue a credit note.",
        "Step 1: Transfer cost price to Profit and Loss; Step 2: Calculate 12 months depreciation on original cost; Step 3: Transfer proceeds to Capital; Step 4: Balance the Bank account.",
        "Step 1: Credit Bank with the selling price; Step 2: Debit Asset Disposal; Step 3: Credit Drawings; Step 4: Inform SARS.",
    ]
    ans_idx = 0

    worked = (
        f"**The 4-Step Asset Disposal Procedure ({biz})**\n\n"
        f"1. **Step 1: Pro-Rata Depreciation to Disposal Date**\n"
        f"   - Dr Depreciation, Cr Accumulated Depreciation (GJ)\n"
        f"   - Ensures accumulated depreciation is completely up-to-date at the exact moment of sale.\n"
        f"2. **Step 2: Transfer Cost Price**\n"
        f"   - Dr Asset Disposal, Cr Asset Account (GJ)\n"
        f"   - Removes the historical cost from the balance sheet asset account.\n"
        f"3. **Step 3: Transfer Total Accumulated Depreciation**\n"
        f"   - Dr Accumulated Depreciation, Cr Asset Disposal (GJ)\n"
        f"   - Clears accumulated wear-and-tear into Asset Disposal, establishing carrying value.\n"
        f"4. **Step 4: Record Proceeds & Recognize Profit/Loss**\n"
        f"   - Dr Bank (CRJ) / Debtors (GJ) / Creditors (GJ), Cr Asset Disposal\n"
        f"   - Transfer the difference to Profit on Sale of Asset (Cr) or Loss on Sale of Asset (Dr)."
    )

    hints = make_hints(
        "What must you do first before transferring cost and accumulated depreciation?",
        "First bring depreciation up to date (Step 1), then move cost (Step 2), move accumulated depreciation (Step 3), and record proceeds (Step 4).",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset)
    return finish("06_four_step_asset_disposal_sequence_chronology", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Straight-line (cost price) depreciation method: fixed annual amount."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Truck", "Bakery Oven", "Distribution Van"])

    cost = r.choice([150000, 200000, 240000, 300000])
    rate = r.choice([10, 15, 20, 25])
    annual_depr = int(cost * (rate / 100))

    q_text = (
        f"**{biz}** purchases a **{asset}** for **{rand_fmt(cost)}**. "
        f"The partnership's accounting policy provides for depreciation at **{rate}% per annum on the straight-line (cost price) method**.\n\n"
        f"What is the annual depreciation charge for each full financial year, and how does the depreciation amount "
        f"behave over the asset's useful life under this method?"
    )

    options = [
        f"{rand_fmt(annual_depr)} each year; under the straight-line method, the annual depreciation amount remains constant every year because it is calculated on the unchanging original cost price.",
        f"{rand_fmt(annual_depr)} in Year 1, decreasing by {rate}% in each subsequent year.",
        f"{rand_fmt(cost // 10)} each year; straight-line always divides the cost by exactly 10 years regardless of the rate.",
        f"{rand_fmt(annual_depr * 2)} in Year 1 and R0 in all following years.",
    ]
    ans_idx = 0

    worked = (
        f"**Straight-Line (Cost Price) Depreciation ({asset})**\n\n"
        f"- **Cost Price**: {rand_fmt(cost)}\n"
        f"- **Depreciation Rate**: {rate}% p.a. on Cost\n"
        f"- **Annual Depreciation**: {rand_fmt(cost)} × {rate}% = **{rand_fmt(annual_depr)}** per full year\n\n"
        f"**Characteristics**:\n"
        f"- Fixed, equal depreciation expense in every full financial period.\n"
        f"- Straight-line graph: Carrying value decreases at a constant linear rate down to zero or nominal R1."
    )

    hints = make_hints(
        "Multiply the original cost price by the straight-line percentage.",
        f"Evaluate {rand_fmt(cost)} × {rate}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=annual_depr * 2, proceeds=cost - (annual_depr * 2), method_label=f"{rate}% Straight-Line")
    return finish("07_straight_line_cost_price_depreciation_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Diminishing balance (carrying value) depreciation method: decreasing annual amount."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Office Equipment", "Computer System", "Photocopier"])

    cost = r.choice([80000, 100000, 120000, 160000])
    rate = 20
    depr_y1 = int(cost * 0.20)
    cv_y1 = cost - depr_y1
    depr_y2 = int(cv_y1 * 0.20)
    cv_y2 = cv_y1 - depr_y2

    q_text = (
        f"**{biz}** buys new **{asset}** for **{rand_fmt(cost)}** on 1 March 20.6. "
        f"Depreciation is written off at **{rate}% per annum on the diminishing balance (carrying value) method** "
        f"(Financial year ends 28 February).\n\n"
        f"What is the depreciation charge for the second financial year (ending 28 February 20.8)?"
    )

    options = [
        f"{rand_fmt(depr_y2)} (Year 1 depr: {rand_fmt(depr_y1)}; Year 2 depr: 20% on beginning carrying value of {rand_fmt(cv_y1)}).",
        f"{rand_fmt(depr_y1)} (Depreciation is always 20% of the original cost of {rand_fmt(cost)} every year).",
        f"{rand_fmt(cv_y2)} (Depreciation in Year 2 equals the remaining carrying value).",
        f"{rand_fmt(depr_y1 + depr_y2)} (Depreciation in Year 2 must include Year 1 accumulated depreciation).",
    ]
    ans_idx = 0

    worked = (
        f"**Diminishing Balance Depreciation Calculation ({asset})**\n\n"
        f"1. **Year 1 (ending 28 Feb 20.7)**:\n"
        f"   - Opening Carrying Value = Cost = {rand_fmt(cost)}\n"
        f"   - Depreciation Year 1 = {rand_fmt(cost)} × 20% = **{rand_fmt(depr_y1)}**\n"
        f"   - Carrying Value at 28 Feb 20.7 = {rand_fmt(cost)} − {rand_fmt(depr_y1)} = **{rand_fmt(cv_y1)}**\n\n"
        f"2. **Year 2 (ending 28 Feb 20.8)**:\n"
        f"   - Depreciation is calculated strictly on beginning carrying value: {rand_fmt(cv_y1)}\n"
        f"   - Depreciation Year 2 = {rand_fmt(cv_y1)} × 20% = **{rand_fmt(depr_y2)}**\n"
        f"   - Carrying Value at 28 Feb 20.8 = {rand_fmt(cv_y1)} − {rand_fmt(depr_y2)} = **{rand_fmt(cv_y2)}**"
    )

    hints = make_hints(
        "Calculate Year 1 depreciation, subtract it from cost to get carrying value, then take 20% of that carrying value.",
        f"Evaluate Year 1 carrying value is {rand_fmt(cv_y1)}. 20% of {rand_fmt(cv_y1)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=depr_y1 + depr_y2, proceeds=cv_y2, method_label=f"{rate}% Diminishing Balance")
    return finish("08_diminishing_balance_carrying_value_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Pro-rata depreciation calculation for assets disposed of mid-year (straight-line)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Bakkie", "Packaging Machine", "Warehouse Stacker"])

    cost = r.choice([120000, 180000, 240000, 300000])
    rate = r.choice([15, 20])
    months = r.choice([3, 5, 7, 9, 10])

    annual_depr = int(cost * (rate / 100))
    pro_rata_depr = int(cost * (rate / 100) * (months / 12))

    q_text = (
        f"The financial year of **{biz}** ends on 28 February annually. "
        f"On 1 March 20.8, the cost price of a **{asset}** was **{rand_fmt(cost)}**. "
        f"Depreciation is provided at **{rate}% p.a. on the straight-line (cost) method**. "
        f"The asset was sold on **{months} months into the financial year**.\n\n"
        f"What is the pro-rata depreciation charge for the current financial year up to the date of disposal (Step 1)?"
    )

    options = [
        f"{rand_fmt(pro_rata_depr)} ({rand_fmt(cost)} × {rate}% × {months}/12).",
        f"{rand_fmt(annual_depr)} (A full 12 months depreciation must be charged in the year of disposal).",
        f"{rand_fmt(annual_depr - pro_rata_depr)} ({rand_fmt(cost)} × {rate}% × {12 - months}/12).",
        f"R0 (No depreciation is recorded in the financial year an asset is sold).",
    ]
    ans_idx = 0

    worked = (
        f"**Pro-Rata Depreciation on Disposal ({asset})**\n\n"
        f"- **Cost Price**: {rand_fmt(cost)}\n"
        f"- **Depreciation Rate**: {rate}% per annum on cost\n"
        f"- **Period Used in Current Year**: {months} months\n"
        f"- **Calculation**:\n"
        f"  $$\\text{{Pro-Rata Depreciation}} = \\text{{Cost}} \\times \\text{{Rate}} \\times \\frac{{\\text{{Months}}}}{{12}}$$\n"
        f"  $$= {rand_fmt(cost)} \\times {rate}\\% \\times \\frac{{{months}}}{{12}} = \\mathbf{{{rand_fmt(pro_rata_depr)}}}\\$$\n\n"
        f"**Matching Principle**: The business derived economic benefit from the asset for {months} months during the current year, so depreciation must be recognized for that exact fraction before disposal."
    )

    hints = make_hints(
        "Multiply the annual depreciation by months/12.",
        f"Evaluate {rand_fmt(cost)} × {rate}% × {months}/12 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset, cost_price=cost, curr_depr=pro_rata_depr, tot_acc_depr=int(cost * 0.5) + pro_rata_depr, proceeds=int(cost * 0.45))
    return finish("09_pro_rata_depreciation_calculation_mid_year_straight_line", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Repairs & maintenance (expense) vs capital improvements (capitalized)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    vehicle = "Delivery Van"

    repair_cost = r.randint(4, 9) * 1000
    engine_overhaul = r.randint(35, 60) * 1000

    q_text = (
        f"During the financial year, **{biz}** incurs two payments regarding a **{vehicle}**:\n"
        f"1. **{rand_fmt(repair_cost)}** for routine oil changes, replacement of worn brake pads, and new wiper blades.\n"
        f"2. **{rand_fmt(engine_overhaul)}** to install a brand new high-capacity refrigerated cooling unit and re-engineered engine "
        f"that increases load capacity and extends the vehicle's useful life by 4 years.\n\n"
        f"How should these two expenditures be classified and treated in the accounting records?"
    )

    options = [
        f"Item 1 ({rand_fmt(repair_cost)}) is Revenue Expenditure (debited to Repairs and Maintenance expense); Item 2 ({rand_fmt(engine_overhaul)}) is Capital Expenditure (debited to Vehicles asset account, increasing historical cost).",
        f"Both items must be expensed as Repairs and Maintenance in the Statement of Comprehensive Income (Total: {rand_fmt(repair_cost + engine_overhaul)}).",
        f"Both items must be capitalized to the Vehicles account in the Balance Sheet.",
        f"Item 1 must be debited to Drawings and Item 2 debited to Asset Disposal.",
    ]
    ans_idx = 0

    worked = (
        f"**Capital vs Revenue Expenditure ({biz})**\n\n"
        f"1. **Revenue Expenditure (Repairs & Maintenance - {rand_fmt(repair_cost)})**:\n"
        f"   - Purpose: Restores or maintains the asset in normal operating condition.\n"
        f"   - Does not increase original capacity or extend useful life.\n"
        f"   - Treatment: Debited to **Repairs and Maintenance** (Operating Expense).\n\n"
        f"2. **Capital Expenditure (Major Improvement - {rand_fmt(engine_overhaul)})**:\n"
        f"   - Purpose: Substantially enhances earning capacity, efficiency, or extends useful life.\n"
        f"   - Treatment: Debited to **Vehicles** asset account (capitalized), increasing the cost basis for future depreciation."
    )

    hints = make_hints(
        "Does replacing brake pads extend an asset's useful life beyond original expectations, or does installing a new refrigerated unit do that?",
        "Routine maintenance is an expense. Major additions that improve capacity or useful life are capitalized to the asset account.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=vehicle, cost_price=150000 + engine_overhaul, acc_depr=60000, proceeds=120000)
    return finish("10_repairs_maintenance_vs_capital_improvements", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: GENERAL JOURNAL ENTRIES FOR ASSET DISPOSAL & PRO-RATA DEPR
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Step 1 GJ entry: Current year pro-rata depreciation up to disposal date."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_name = pick(r, ["Vehicles", "Equipment"])

    depr_amt = r.randint(6, 18) * 1000

    q_text = (
        f"**{biz}** sells an item of **{asset_name}** partway through the financial year. "
        f"The pro-rata depreciation for the current year up to the date of disposal is calculated as **{rand_fmt(depr_amt)}**.\n\n"
        f"What is the correct **Step 1 General Journal entry** to record this depreciation before transferring the asset balances?"
    )

    options = [
        f"Debit Depreciation {rand_fmt(depr_amt)}; Credit Accumulated Depreciation on {asset_name} {rand_fmt(depr_amt)}.",
        f"Debit Asset Disposal {rand_fmt(depr_amt)}; Credit Depreciation {rand_fmt(depr_amt)}.",
        f"Debit Accumulated Depreciation on {asset_name} {rand_fmt(depr_amt)}; Credit Depreciation {rand_fmt(depr_amt)}.",
        f"Debit Depreciation {rand_fmt(depr_amt)}; Credit {asset_name} {rand_fmt(depr_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Step 1: Current Year Depreciation to Date of Disposal**\n\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: **Depreciation** ({rand_fmt(depr_amt)}) [Operating Expense]\n"
        f"  * **Credit**: **Accumulated Depreciation on {asset_name}** ({rand_fmt(depr_amt)}) [Contra-Asset]\n\n"
        f"**Reasoning**: Before removing the asset from the books, the wear-and-tear incurred during the current period must be charged to the Depreciation expense account and credited to Accumulated Depreciation so that total accumulated depreciation is 100% complete."
    )

    hints = make_hints(
        "What is the standard journal entry to record depreciation expense?",
        "Debit Depreciation (expense), Credit Accumulated Depreciation (contra-asset).",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset_name, curr_depr=depr_amt)
    return finish("11_step_one_journal_entry_current_year_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Step 2 GJ entry: Transfer of asset cost price to Asset Disposal account."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_account = pick(r, ["Vehicles", "Equipment"])
    cost = r.randint(120, 320) * 1000

    q_text = (
        f"**{biz}** disposes of an asset recorded in the **{asset_account}** account at an original cost price of "
        f"**{rand_fmt(cost)}**.\n\n"
        f"What is the correct **Step 2 General Journal entry** to remove the cost price from the asset account and "
        f"transfer it to the Asset Disposal account?"
    )

    options = [
        f"Debit Asset Disposal {rand_fmt(cost)}; Credit {asset_account} {rand_fmt(cost)}.",
        f"Debit {asset_account} {rand_fmt(cost)}; Credit Asset Disposal {rand_fmt(cost)}.",
        f"Debit Bank {rand_fmt(cost)}; Credit Asset Disposal {rand_fmt(cost)}.",
        f"Debit Asset Disposal {rand_fmt(cost)}; Credit Capital {rand_fmt(cost)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Step 2: Transfer Cost Price to Asset Disposal**\n\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: **Asset Disposal** ({rand_fmt(cost)})\n"
        f"  * **Credit**: **{asset_account}** ({rand_fmt(cost)})\n\n"
        f"**Accounting Effect**:\n"
        f"- The {asset_account} account has a debit balance. Crediting it removes the sold asset's cost completely.\n"
        f"- The Asset Disposal account is debited with the cost price, ready to be offset against accumulated depreciation and proceeds."
    )

    hints = make_hints(
        "To clear a cost price from an asset account that normally has a debit balance, what do you do to the asset account?",
        "Credit the asset account to remove the cost; Debit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset_account, cost_price=cost)
    return finish("12_step_two_journal_entry_transfer_cost_price", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Step 3 GJ entry: Transfer of total accumulated depreciation to Asset Disposal."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_name = pick(r, ["Vehicles", "Equipment"])

    open_acc = r.randint(40, 90) * 1000
    curr_depr = r.randint(8, 20) * 1000
    total_acc_depr = open_acc + curr_depr

    q_text = (
        f"An asset being disposed of by **{biz}** had an opening accumulated depreciation of **{rand_fmt(open_acc)}** "
        f"at the start of the financial year. Pro-rata depreciation for the current year to date of disposal is **{rand_fmt(curr_depr)}** "
        f"(Total accumulated depreciation: **{rand_fmt(total_acc_depr)}**).\n\n"
        f"What is the correct **Step 3 General Journal entry** to transfer the total accumulated depreciation to the Asset Disposal account?"
    )

    options = [
        f"Debit Accumulated Depreciation on {asset_name} {rand_fmt(total_acc_depr)}; Credit Asset Disposal {rand_fmt(total_acc_depr)}.",
        f"Debit Asset Disposal {rand_fmt(total_acc_depr)}; Credit Accumulated Depreciation on {asset_name} {rand_fmt(total_acc_depr)}.",
        f"Debit Accumulated Depreciation on {asset_name} {rand_fmt(open_acc)}; Credit Asset Disposal {rand_fmt(open_acc)} (Current year depr is excluded).",
        f"Debit Depreciation {rand_fmt(total_acc_depr)}; Credit Asset Disposal {rand_fmt(total_acc_depr)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Step 3: Transfer Total Accumulated Depreciation to Asset Disposal**\n\n"
        f"1. **Total Accumulated Depreciation at Disposal Date**:\n"
        f"   - Opening Accumulated Depreciation: {rand_fmt(open_acc)}\n"
        f"   - Current Year Pro-Rata Depreciation: {rand_fmt(curr_depr)}\n"
        f"   - **Total Accumulated Depreciation**: **{rand_fmt(total_acc_depr)}**\n"
        f"2. **General Journal Entry**:\n"
        f"   - **Debit**: **Accumulated Depreciation on {asset_name}** ({rand_fmt(total_acc_depr)}) [Clears the credit balance]\n"
        f"   - **Credit**: **Asset Disposal** ({rand_fmt(total_acc_depr)})"
    )

    hints = make_hints(
        "Accumulated depreciation normally has a credit balance. How do you clear it?",
        "Debit Accumulated Depreciation for the full cumulative amount (opening + current); Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_4step_flow_svg(r, business_name=biz, asset_name=asset_name, tot_acc_depr=total_acc_depr)
    return finish("13_step_three_journal_entry_transfer_accumulated_depreciation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Calculating net carrying value inside Asset Disposal after Step 2 & 3."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_name = pick(r, ["Delivery Vehicle", "Packaging Unit", "Generator"])

    cost = r.randint(180, 360) * 1000
    acc_depr = int(cost * r.choice([0.45, 0.55, 0.65]))
    cv = cost - acc_depr

    q_text = (
        f"In the General Ledger of **{biz}**, the **Asset Disposal** account has been posted with Step 2 "
        f"(Debit: Cost Price **{rand_fmt(cost)}**) and Step 3 (Credit: Accumulated Depreciation **{rand_fmt(acc_depr)}**). "
        f"Disposal proceeds have not yet been recorded.\n\n"
        f"What does the net debit balance of **{rand_fmt(cv)}** currently residing in the Asset Disposal account represent?"
    )

    options = [
        f"The net Carrying Value (Book Value) of the disposed asset, representing the unamortized cost that must be compared against the disposal proceeds to determine profit or loss.",
        f"The cash amount that must be refunded to the purchaser.",
        f"The total profit earned by {biz} on the transaction before receiving proceeds.",
        f"The Value Added Tax liability payable to SARS.",
    ]
    ans_idx = 0

    worked = (
        f"**Net Balance in Asset Disposal after Steps 2 & 3 ({asset_name})**\n\n"
        f"- **Debit Side (Cost Price)**: {rand_fmt(cost)}\n"
        f"- **Credit Side (Total Accumulated Depreciation)**: {rand_fmt(acc_depr)}\n"
        f"- **Net Debit Balance**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n\n"
        f"**Significance**: The net balance inside Asset Disposal is mathematically equal to the asset's **Carrying Value** on the disposal date. When proceeds are credited in Step 4, any surplus is profit, and any deficit is loss."
    )

    hints = make_hints(
        "What do you get when you take Cost on the debit side and subtract Accumulated Depreciation on the credit side?",
        "Carrying Value (Book Value) of the asset at the date of disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset_name, cost_price=cost, acc_depr=acc_depr, proceeds=cv, contra_proceeds_acc="Pending Proceeds")
    return finish("14_net_carrying_value_inside_asset_disposal_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Step 4 Cash Sale: Asset sold for cash recorded in CRJ."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Van", "Office Copier", "Factory Forklift"])
    cash_price = r.randint(30, 95) * 1000

    q_text = (
        f"**{biz}** sells an old **{asset}** for **{rand_fmt(cash_price)} cash** (EFT payment received directly into the bank account).\n\n"
        f"In which subsidiary journal and with which debit and credit entries should this cash disposal transaction be recorded?"
    )

    options = [
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(cash_price)}; Credit Asset Disposal {rand_fmt(cash_price)} (Sundry Accounts column).",
        f"General Journal (GJ): Debit Asset Disposal {rand_fmt(cash_price)}; Credit Bank {rand_fmt(cash_price)}.",
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(cash_price)}; Credit Sales {rand_fmt(cash_price)}.",
        f"Cash Receipts Journal (CRJ): Debit Bank {rand_fmt(cash_price)}; Credit {asset} {rand_fmt(cash_price)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Cash Disposal of Fixed Asset ({asset})**\n\n"
        f"- **Subsidiary Book**: **Cash Receipts Journal (CRJ)**\n"
        f"- **Bank column**: Debited with **{rand_fmt(cash_price)}** (cash inflow)\n"
        f"- **Sundry Accounts column**: Credited to **Asset Disposal** ({rand_fmt(cash_price)})\n\n"
        f"**Crucial Rule**: The proceeds must NEVER be credited to Sales (which is reserved for trading merchandise) nor directly to the asset account (which was already cleared in Step 2)."
    )

    hints = make_hints(
        "Where do you record cash received, and which temporary account receives the credit?",
        "Cash Receipts Journal: Debit Bank, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=cash_price + 20000, acc_depr=30000, proceeds=cash_price, contra_proceeds_acc="Bank (CRJ)")
    return finish("15_step_four_cash_sale_disposal_crj_entry", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Step 4 Credit Sale: Asset sold on credit to an external buyer."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    buyer = pick(r, BUYER_NAMES)
    asset = pick(r, ["Delivery Vehicle", "Surplus Equipment"])
    credit_price = r.randint(40, 110) * 1000

    q_text = (
        f"**{biz}** sells a **{asset}** on credit to **{buyer}** for **{rand_fmt(credit_price)}** on 30-day terms.\n\n"
        f"What is the correct journal and entry to record this credit disposal in the accounting records?"
    )

    options = [
        f"General Journal (GJ): Debit Debtors Control / {buyer} {rand_fmt(credit_price)}; Credit Asset Disposal {rand_fmt(credit_price)}.",
        f"Debtors Journal (DJ): Debit Debtors Control / {buyer} {rand_fmt(credit_price)}; Credit Sales {rand_fmt(credit_price)}.",
        f"General Journal (GJ): Debit Asset Disposal {rand_fmt(credit_price)}; Credit Debtors Control / {buyer} {rand_fmt(credit_price)}.",
        f"Cash Payments Journal (CPJ): Debit {buyer} {rand_fmt(credit_price)}; Credit Bank {rand_fmt(credit_price)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Credit Disposal of Fixed Asset ({buyer})**\n\n"
        f"- **Subsidiary Book**: **General Journal (GJ)**\n"
        f"- **Debit**: **Debtors Control / {buyer}** ({rand_fmt(credit_price)}) [Creates asset receivable in Debtors Ledger]\n"
        f"- **Credit**: **Asset Disposal** ({rand_fmt(credit_price)})\n\n"
        f"**Curriculum Invariant**: The Debtors Journal (DJ) is strictly reserved for sales of trading inventory on credit. Non-trading sales of fixed assets on credit must be recorded in the General Journal."
    )

    hints = make_hints(
        "Can a sale of a vehicle on credit be entered in the Debtors Journal alongside merchandise?",
        "No; only trading inventory goes into the Debtors Journal. Non-merchandise credit sales go to the General Journal: Debit Debtors Control, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=credit_price + 15000, acc_depr=25000, proceeds=credit_price, contra_proceeds_acc=f"Debtors Control ({buyer})")
    return finish("16_step_four_credit_sale_disposal_general_journal", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Step 4 Trade-in / Exchange: Asset traded in against purchase of a new asset."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, SUPPLIER_NAMES)
    old_asset = "Old Delivery Van"
    trade_in_allowance = r.randint(35, 80) * 1000

    q_text = (
        f"**{biz}** purchases a new delivery vehicle from **{supplier}** and negotiates a **trade-in allowance** "
        f"of **{rand_fmt(trade_in_allowance)}** for its **{old_asset}**.\n\n"
        f"What is the correct General Journal entry to record the trade-in allowance for the old vehicle?"
    )

    options = [
        f"Debit Creditors Control / {supplier} {rand_fmt(trade_in_allowance)}; Credit Asset Disposal {rand_fmt(trade_in_allowance)}.",
        f"Debit Asset Disposal {rand_fmt(trade_in_allowance)}; Credit Creditors Control / {supplier} {rand_fmt(trade_in_allowance)}.",
        f"Debit Vehicles {rand_fmt(trade_in_allowance)}; Credit Bank {rand_fmt(trade_in_allowance)}.",
        f"Debit Creditors Control / {supplier} {rand_fmt(trade_in_allowance)}; Credit Vehicles {rand_fmt(trade_in_allowance)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Trade-in Allowance ({supplier})**\n\n"
        f"- **Subsidiary Book**: **General Journal (GJ)**\n"
        f"- **Debit**: **Creditors Control / {supplier}** ({rand_fmt(trade_in_allowance)}) [Reduces our liability owed to the vehicle supplier]\n"
        f"- **Credit**: **Asset Disposal** ({rand_fmt(trade_in_allowance)}) [Records the proceeds value attributed to the traded-in asset]\n\n"
        f"**Trade-In Logic**: Instead of receiving cash, the selling price of the old vehicle reduces what {biz} owes to {supplier} for the new replacement vehicle."
    )

    hints = make_hints(
        "Does trading in an old vehicle increase or decrease what you owe to the supplier of the new vehicle?",
        "It decreases what you owe: Debit Creditors Control (liability down), Credit Asset Disposal (proceeds).",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=old_asset, cost_price=trade_in_allowance + 20000, acc_depr=30000, proceeds=trade_in_allowance, contra_proceeds_acc=f"Creditors Control ({supplier})")
    return finish("17_step_four_trade_in_allowance_journal_entry", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Step 4 Owner Drawings: Asset taken by business owner for personal use."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    partner = partners.split("&")[0].strip()
    asset = pick(r, ["Laptop Computer", "Executive Vehicle", "Office Furniture Suite"])
    agreed_val = r.randint(15, 60) * 1000

    q_text = (
        f"Partner **{partner}** of **{biz}** withdraws an item of **{asset}** from the business for personal home use. "
        f"The partners agree on a fair takeover value of **{rand_fmt(agreed_val)}**.\n\n"
        f"How should this transaction be recorded in the General Journal?"
    )

    options = [
        f"Debit Drawings: {partner} {rand_fmt(agreed_val)}; Credit Asset Disposal {rand_fmt(agreed_val)}.",
        f"Debit Asset Disposal {rand_fmt(agreed_val)}; Credit Drawings: {partner} {rand_fmt(agreed_val)}.",
        f"Debit Capital: {partner} {rand_fmt(agreed_val)}; Credit Bank {rand_fmt(agreed_val)}.",
        f"Debit Salaries and Wages {rand_fmt(agreed_val)}; Credit Asset Disposal {rand_fmt(agreed_val)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Asset Withdrawn by Owner for Personal Use ({partner})**\n\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: **Drawings: {partner}** ({rand_fmt(agreed_val)}) [Reduces owner's equity]\n"
        f"  * **Credit**: **Asset Disposal** ({rand_fmt(agreed_val)}) [Proceeds recognized]\n\n"
        f"**Rationale**: When an owner takes a business asset, the takeover value is treated as proceeds credited to Asset Disposal, while the debit reduces the partner's equity via the Drawings account."
    )

    hints = make_hints(
        "Which equity account tracks assets taken by an owner for private use?",
        "Drawings is debited; Asset Disposal is credited.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=agreed_val + 10000, acc_depr=18000, proceeds=agreed_val, contra_proceeds_acc=f"Drawings ({partner})")
    return finish("18_step_four_owner_drawings_takeover_asset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Step 4 Scrapping / Write-off: Asset damaged or obsolete with zero proceeds."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Office Server", "Manufacturing Machine", "Delivery Trailer"])

    cost = r.randint(60, 140) * 1000
    acc_depr = int(cost * r.choice([0.70, 0.80, 0.85]))
    cv = cost - acc_depr

    q_text = (
        f"**{biz}** physically scraps a broken **{asset}** (Cost price: **{rand_fmt(cost)}**; "
        f"Total accumulated depreciation to date: **{rand_fmt(acc_depr)}**; Carrying value: **{rand_fmt(cv)}**). "
        f"The asset has zero scrap or resale value and is discarded.\n\n"
        f"What is the financial outcome of this write-off, and what journal entry closes the Asset Disposal account?"
    )

    options = [
        f"Loss on Disposal of {rand_fmt(cv)}; Debit Loss on Sale/Disposal of Asset {rand_fmt(cv)}; Credit Asset Disposal {rand_fmt(cv)}.",
        f"Profit on Disposal of {rand_fmt(cv)}; Debit Asset Disposal {rand_fmt(cv)}; Credit Profit on Sale of Asset {rand_fmt(cv)}.",
        f"Zero loss or profit because the asset was physically thrown away.",
        f"Debit Bad Debts {rand_fmt(cv)}; Credit Asset Disposal {rand_fmt(cv)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Scrapping a Tangible Asset with Zero Proceeds ({asset})**\n\n"
        f"1. **Carrying Value at Disposal**: Cost ({rand_fmt(cost)}) − Accum. Depr. ({rand_fmt(acc_depr)}) = **{rand_fmt(cv)}**\n"
        f"2. **Proceeds**: R0\n"
        f"3. **Outcome**: Proceeds (R0) − Carrying Value ({rand_fmt(cv)}) = **Loss of {rand_fmt(cv)}**\n"
        f"4. **Closing Journal Entry**:\n"
        f"   - **Debit**: **Loss on Sale/Disposal of Asset** ({rand_fmt(cv)}) [Operating Expense]\n"
        f"   - **Credit**: **Asset Disposal** ({rand_fmt(cv)}) [Closes the account to zero]"
    )

    hints = make_hints(
        "If an asset with carrying value of R15 000 is scrapped for R0, what is the loss?",
        "The entire carrying value is lost: Debit Loss on Sale of Asset, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=cost, acc_depr=acc_depr, proceeds=0, contra_proceeds_acc="Zero Proceeds (Scrapped)")
    return finish("19_step_four_scrapping_obsolete_asset_zero_proceeds", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Step 4 Insurance Claim: Asset destroyed by accident/fire."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Truck", "Forklift", "Company Vehicle"])

    cost = r.randint(180, 320) * 1000
    acc_depr = int(cost * 0.40)
    cv = cost - acc_depr
    ins_payout = int(cv * 0.90)  # Payout slightly below CV

    q_text = (
        f"A **{asset}** owned by **{biz}** is written off following a road accident. "
        f"At the date of the accident, the asset had a cost price of **{rand_fmt(cost)}** and accumulated depreciation "
        f"of **{rand_fmt(acc_depr)}** (Carrying value: **{rand_fmt(cv)}**). "
        f"The insurance company approves a settlement payout of **{rand_fmt(ins_payout)}**.\n\n"
        f"How should the insurance compensation be recorded in Step 4 before closing off profit or loss?"
    )

    options = [
        f"General Journal (or CRJ upon receipt): Debit Insurance Claim Receivable / Bank {rand_fmt(ins_payout)}; Credit Asset Disposal {rand_fmt(ins_payout)}.",
        f"Debit Asset Disposal {rand_fmt(ins_payout)}; Credit Insurance Expense {rand_fmt(ins_payout)}.",
        f"Debit Bank {rand_fmt(ins_payout)}; Credit {asset} {rand_fmt(ins_payout)}.",
        f"Debit Loss on Disposal {rand_fmt(ins_payout)}; Credit Bank {rand_fmt(ins_payout)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Insurance Compensation for Destroyed Asset ({asset})**\n\n"
        f"1. **Carrying Value**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n"
        f"2. **Insurance Compensation (Proceeds)**: **{rand_fmt(ins_payout)}**\n"
        f"3. **Journal Entry**:\n"
        f"   - **Debit**: **Insurance Claim Receivable / Bank** ({rand_fmt(ins_payout)})\n"
        f"   - **Credit**: **Asset Disposal** ({rand_fmt(ins_payout)})\n"
        f"4. **Net Disposal Outcome**: Proceeds ({rand_fmt(ins_payout)}) − Carrying Value ({rand_fmt(cv)}) = **Loss of {rand_fmt(cv - ins_payout)}**."
    )

    hints = make_hints(
        "Does the insurance payout act as disposal proceeds in the Asset Disposal account?",
        "Yes; the payout is treated as proceeds: Debit Insurance Claim Receivable / Bank, Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset, cost_price=cost, acc_depr=acc_depr, proceeds=ins_payout, contra_proceeds_acc="Insurance Claim Receivable")
    return finish("20_step_four_insurance_claim_settlement_destroyed_asset", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: PROFIT OR LOSS ON DISPOSAL CALCULATION & LEDGER POSTING
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Profit on Sale of Asset calculation: Disposal Proceeds > Carrying Value."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Bakkie", "Commercial Oven", "Packaging Machine"])

    cost = r.choice([160000, 200000, 240000])
    acc_depr = int(cost * r.choice([0.50, 0.60, 0.70]))
    cv = cost - acc_depr
    profit = r.randint(6, 18) * 1000
    proceeds = cv + profit

    q_text = (
        f"**{biz}** sells a **{asset}** for **{rand_fmt(proceeds)}**. "
        f"The asset originally cost **{rand_fmt(cost)}**, and accumulated depreciation up to the disposal date "
        f"totalled **{rand_fmt(acc_depr)}**.\n\n"
        f"What is the **Profit or Loss on Sale of Asset**, and how is it classified in the financial statements?"
    )

    options = [
        f"Profit on Sale of Asset: {rand_fmt(profit)} (Proceeds {rand_fmt(proceeds)} − Carrying Value {rand_fmt(cv)}); classified under Other Operating Income in the Statement of Comprehensive Income.",
        f"Loss on Sale of Asset: {rand_fmt(profit)}; classified under Operating Expenses.",
        f"Profit on Sale of Asset: {rand_fmt(proceeds - acc_depr)}; classified under Non-Current Assets.",
        f"Zero profit or loss because fixed asset sales are capital transactions exempt from income statements.",
    ]
    ans_idx = 0

    worked = (
        f"**Profit on Sale of Asset Calculation ({asset})**\n\n"
        f"1. **Cost Price**: {rand_fmt(cost)}\n"
        f"2. **Accumulated Depreciation**: {rand_fmt(acc_depr)}\n"
        f"3. **Carrying Value at Disposal**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n"
        f"4. **Selling Price (Proceeds)**: **{rand_fmt(proceeds)}**\n"
        f"5. **Comparison**: $\\text{{Proceeds}} ({rand_fmt(proceeds)}) > \\text{{Carrying Value}} ({rand_fmt(cv)})$\n"
        f"   $$\\text{{Profit on Sale}} = {rand_fmt(proceeds)} - {rand_fmt(cv)} = \\mathbf{{{rand_fmt(profit)}}}\\$$\n\n"
        f"**Financial Statement Disclosure**: Disclosed under **Other Operating Income** in the Statement of Comprehensive Income (Income Statement)."
    )

    hints = make_hints(
        "Subtract carrying value from proceeds. If proceeds are higher, is it a profit or a loss?",
        f"Evaluate Carrying value is {rand_fmt(cv)}. Proceeds {rand_fmt(proceeds)} − {rand_fmt(cv)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=acc_depr, proceeds=proceeds)
    return finish("21_profit_on_sale_of_asset_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Loss on Sale of Asset calculation: Disposal Proceeds < Carrying Value."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset = pick(r, ["Delivery Van", "Laser Cutter", "Office Server"])

    cost = r.choice([150000, 180000, 220000])
    acc_depr = int(cost * r.choice([0.40, 0.50]))
    cv = cost - acc_depr
    loss = r.randint(5, 16) * 1000
    proceeds = cv - loss

    q_text = (
        f"**{biz}** disposes of an item of **{asset}** for **{rand_fmt(proceeds)}**. "
        f"The asset's original cost price was **{rand_fmt(cost)}**, with total accumulated depreciation to date of "
        f"**{rand_fmt(acc_depr)}**.\n\n"
        f"What is the **Profit or Loss on Sale of Asset**, and how is it classified in the financial statements?"
    )

    options = [
        f"Loss on Sale of Asset: {rand_fmt(loss)} (Carrying Value {rand_fmt(cv)} − Proceeds {rand_fmt(proceeds)}); classified under Operating Expenses in the Statement of Comprehensive Income.",
        f"Profit on Sale of Asset: {rand_fmt(loss)}; classified under Other Operating Income.",
        f"Loss on Sale of Asset: {rand_fmt(cost - proceeds)}; classified as a deduction from Capital.",
        f"Zero loss because depreciation already accounted for the loss in value.",
    ]
    ans_idx = 0

    worked = (
        f"**Loss on Sale of Asset Calculation ({asset})**\n\n"
        f"1. **Cost Price**: {rand_fmt(cost)}\n"
        f"2. **Accumulated Depreciation**: {rand_fmt(acc_depr)}\n"
        f"3. **Carrying Value at Disposal**: {rand_fmt(cost)} − {rand_fmt(acc_depr)} = **{rand_fmt(cv)}**\n"
        f"4. **Selling Price (Proceeds)**: **{rand_fmt(proceeds)}**\n"
        f"5. **Comparison**: $\\text{{Proceeds}} ({rand_fmt(proceeds)}) < \\text{{Carrying Value}} ({rand_fmt(cv)})$\n"
        f"   $$\\text{{Loss on Sale}} = {rand_fmt(cv)} - {rand_fmt(proceeds)} = \\mathbf{{{rand_fmt(loss)}}}\\$$\n\n"
        f"**Financial Statement Disclosure**: Disclosed under **Operating Expenses** in the Statement of Comprehensive Income."
    )

    hints = make_hints(
        "Subtract proceeds from carrying value. If proceeds are lower, is it a profit or a loss?",
        f"Carrying value is {rand_fmt(cv)}. Proceeds {rand_fmt(proceeds)} is less than {rand_fmt(cv)}, creating a {rand_fmt(loss)} Loss (Operating Expense).",
        worked,
    )

    d_spec = build_carrying_value_decay_svg(r, asset_name=asset, cost_price=cost, acc_depr=acc_depr, proceeds=proceeds)
    return finish("22_loss_on_sale_of_asset_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Journal entry to close Asset Disposal account with a Profit."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    profit = r.randint(8, 22) * 1000

    q_text = (
        f"After recording all steps of an asset sale, the **Asset Disposal** account of **{biz}** has a "
        f"credit surplus of **{rand_fmt(profit)}** (Proceeds exceeded Carrying Value).\n\n"
        f"What is the correct General Journal entry to close off the Asset Disposal account and transfer the profit?"
    )

    options = [
        f"Debit Asset Disposal {rand_fmt(profit)}; Credit Profit on Sale of Asset {rand_fmt(profit)}.",
        f"Debit Profit on Sale of Asset {rand_fmt(profit)}; Credit Asset Disposal {rand_fmt(profit)}.",
        f"Debit Bank {rand_fmt(profit)}; Credit Profit on Sale of Asset {rand_fmt(profit)}.",
        f"Debit Asset Disposal {rand_fmt(profit)}; Credit Capital {rand_fmt(profit)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Asset Disposal with a Profit ({biz})**\n\n"
        f"- **Status of Asset Disposal**: The credit side (proceeds + accumulated depreciation) exceeds the debit side (cost price) by {rand_fmt(profit)}.\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: **Asset Disposal** ({rand_fmt(profit)}) [Brings Asset Disposal account to zero]\n"
        f"  * **Credit**: **Profit on Sale of Asset** ({rand_fmt(profit)}) [Recognizes Operating Income]\n\n"
        f"**Balancing**: Both sides of the Asset Disposal account now balance perfectly to zero."
    )

    hints = make_hints(
        "To clear a credit surplus in Asset Disposal and record income, what do you debit and credit?",
        "Debit Asset Disposal, Credit Profit on Sale of Asset.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, cost_price=150000, acc_depr=80000, proceeds=70000 + profit)
    return finish("23_journal_entry_closing_asset_disposal_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Journal entry to close Asset Disposal account with a Loss."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    loss = r.randint(6, 19) * 1000

    q_text = (
        f"After recording all entries for an asset disposal, the **Asset Disposal** account of **{biz}** has a "
        f"debit deficit of **{rand_fmt(loss)}** (Carrying Value exceeded Proceeds).\n\n"
        f"What is the correct General Journal entry to close off the Asset Disposal account and record the loss?"
    )

    options = [
        f"Debit Loss on Sale of Asset {rand_fmt(loss)}; Credit Asset Disposal {rand_fmt(loss)}.",
        f"Debit Asset Disposal {rand_fmt(loss)}; Credit Loss on Sale of Asset {rand_fmt(loss)}.",
        f"Debit Loss on Sale of Asset {rand_fmt(loss)}; Credit Bank {rand_fmt(loss)}.",
        f"Debit Drawings {rand_fmt(loss)}; Credit Asset Disposal {rand_fmt(loss)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Closing Asset Disposal with a Loss ({biz})**\n\n"
        f"- **Status of Asset Disposal**: The debit side (cost price) exceeds the credit side (proceeds + accumulated depreciation) by {rand_fmt(loss)}.\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: **Loss on Sale of Asset** ({rand_fmt(loss)}) [Recognizes Operating Expense]\n"
        f"  * **Credit**: **Asset Disposal** ({rand_fmt(loss)}) [Brings Asset Disposal account to zero]\n\n"
        f"**Balancing**: Both sides of the Asset Disposal account now equal each other, closing off the nominal account."
    )

    hints = make_hints(
        "To clear a debit deficit in Asset Disposal and record an expense, what do you debit and credit?",
        "Debit Loss on Sale of Asset (expense), Credit Asset Disposal.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, cost_price=150000, acc_depr=80000, proceeds=70000 - loss)
    return finish("24_journal_entry_closing_asset_disposal_loss", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Posting Asset Disposal in General Ledger: verifying both sides balance to zero."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_account = "Vehicles"

    cost = 140000
    acc_depr = 85000
    proceeds = 62000
    profit = proceeds - (cost - acc_depr)  # 62000 - 55000 = 7000

    q_text = (
        f"The bookkeeper of **{biz}** posts all entries for the disposal of a vehicle to the **Asset Disposal** account:\n"
        f"• Debit side: Vehicles (Cost) **{rand_fmt(cost)}**; Profit on Sale of Asset **{rand_fmt(profit)}**\n"
        f"• Credit side: Accumulated Depreciation on Vehicles **{rand_fmt(acc_depr)}**; Bank (Proceeds) **{rand_fmt(proceeds)}**\n\n"
        f"What is the total of each side of the Asset Disposal account, and what is its closing balance at year-end?"
    )

    tot = cost + profit

    options = [
        f"Total Debit: {rand_fmt(tot)}; Total Credit: {rand_fmt(tot)}; Closing balance is R0 (the account is completely closed off and carries no balance to the next year).",
        f"Total Debit: {rand_fmt(cost)}; Total Credit: {rand_fmt(acc_depr + proceeds)}; Closing balance is {rand_fmt(profit)} carried down to next year.",
        f"Total Debit: {rand_fmt(tot * 2)}; Closing balance is {rand_fmt(cost)}.",
        f"Total Debit: R0; Closing balance is {rand_fmt(proceeds)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing the Asset Disposal Account ({biz})**\n\n"
        f"- **Debit Side**: Cost ({rand_fmt(cost)}) + Profit on Sale ({rand_fmt(profit)}) = **{rand_fmt(tot)}**\n"
        f"- **Credit Side**: Accum. Depr. ({rand_fmt(acc_depr)}) + Proceeds ({rand_fmt(proceeds)}) = **{rand_fmt(tot)}**\n"
        f"- **Closing Balance**: **R0**\n\n"
        f"**Core Invariant**: Asset Disposal is a temporary clearing account that exists solely to calculate the profit or loss on disposal. Once the profit or loss is transferred to nominal accounts, the account MUST balance out with zero remaining balance."
    )

    hints = make_hints(
        "Does the Asset Disposal account ever have a closing balance carried down to the next year?",
        "No; it is a temporary clearing account that always closes off to zero.",
        worked,
    )

    d_spec = build_asset_disposal_t_account_svg(r, business_name=biz, asset_account=asset_account, cost_price=cost, acc_depr=acc_depr, proceeds=proceeds)
    return finish("25_asset_disposal_ledger_posting_zero_balance_verification", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_and_reasons_for_asset_disposal": arch_01,
    "02_acquisition_cost_capitalization_determination": arch_02,
    "03_accumulated_depreciation_contra_asset_nature": arch_03,
    "04_carrying_value_calculation_and_interpretation": arch_04,
    "05_statutory_minimum_carrying_value_nominal_one_rand": arch_05,
    "06_four_step_asset_disposal_sequence_chronology": arch_06,
    "07_straight_line_cost_price_depreciation_mechanics": arch_07,
    "08_diminishing_balance_carrying_value_depreciation": arch_08,
    "09_pro_rata_depreciation_calculation_mid_year_straight_line": arch_09,
    "10_repairs_maintenance_vs_capital_improvements": arch_10,
    "11_step_one_journal_entry_current_year_depreciation": arch_11,
    "12_step_two_journal_entry_transfer_cost_price": arch_12,
    "13_step_three_journal_entry_transfer_accumulated_depreciation": arch_13,
    "14_net_carrying_value_inside_asset_disposal_account": arch_14,
    "15_step_four_cash_sale_disposal_crj_entry": arch_15,
    "16_step_four_credit_sale_disposal_general_journal": arch_16,
    "17_step_four_trade_in_allowance_journal_entry": arch_17,
    "18_step_four_owner_drawings_takeover_asset": arch_18,
    "19_step_four_scrapping_obsolete_asset_zero_proceeds": arch_19,
    "20_step_four_insurance_claim_settlement_destroyed_asset": arch_20,
    "21_profit_on_sale_of_asset_calculation": arch_21,
    "22_loss_on_sale_of_asset_calculation": arch_22,
    "23_journal_entry_closing_asset_disposal_profit": arch_23,
    "24_journal_entry_closing_asset_disposal_loss": arch_24,
    "25_asset_disposal_ledger_posting_zero_balance_verification": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

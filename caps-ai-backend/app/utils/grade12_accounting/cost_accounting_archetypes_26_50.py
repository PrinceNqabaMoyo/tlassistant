"""Grade 12 Accounting Term 3 Topic 14: Manufacturing / Cost Accounting.
Archetypes 26 to 50.

Covers:
- Reconstructions, Waste/Damage, Inter-departmental Allocations (26–30)
- Unit Costs, Mark-ups, Cost Aggregations (31–37)
- Break-Even Analysis, Margin of Safety, Economies of Scale & Make-or-Buy (38–45)
- Internal Controls, Labour Fraud, Ethical Manufacturing & Master Case (46–50)

Strictly compliant with the 6-Pillar Generator Contract and Zero-Meta-Curriculum Law.
"""

from __future__ import annotations

import random
from typing import Any, Dict, List, Optional

from app.utils.grade12_accounting.cost_accounting_common import (
    fmt_curr,
    fmt_num,
    fmt_pct,
    make_cost_accounting_question,
    build_production_cost_waterfall_svg,
    build_break_even_analysis_svg,
    build_unit_cost_volume_curve_svg,
)

SA_MANUFACTURERS = [
    "Protea Apparel Manufacturers Ltd",
    "Cape Precision Engineering Ltd",
    "Highveld Furniture Crafters Ltd",
    "Karoo Leather Goods Ltd",
    "Durban Timber & Millworks Ltd",
    "Soweto Industrial Bakeware Ltd",
    "Zululand Footwear Ltd",
    "Mpumalanga Brick & Tile Ltd",
]


# --------------------------------------------------------------------------- #
# Archetype 26: Reconstruction Missing Direct Labour Hours                    #
# --------------------------------------------------------------------------- #
def build_archetype_26(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    num_workers = rng.choice([10, 12, 15])
    normal_rate = rng.choice([60, 75, 80, 90])
    normal_hours_total = num_workers * 1920
    normal_wages = normal_hours_total * normal_rate
    overtime_hours_total = num_workers * rng.choice([100, 150, 200])
    overtime_rate = normal_rate * 1.5
    overtime_wages = int(overtime_hours_total * overtime_rate)
    gross_wages = normal_wages + overtime_wages
    contribs = int(gross_wages * 0.08)
    tot_dl = gross_wages + contribs
    q_text = (
        f"**{company}** reports Total Direct Labour Cost of **{fmt_curr(tot_dl)}** for **{num_workers} workers**. "
        f"Employer contributions were **8% of gross wages**.\n\n"
        f"• Normal time worked: **{normal_hours_total:,} total hours** at basic rate of **{fmt_curr(normal_rate)}/hr**\n"
        f"• Overtime was remunerated at **1,5 times** normal rate\n\n"
        f"Reconstruct and calculate the **total overtime hours worked** by the factory team."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1200000, direct_labour=tot_dl, factory_overheads=700000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Labour Hours Reconstruction",
    )
    sol_steps = [
        f"Step 1: Gross wages = Total DL ({fmt_curr(tot_dl)}) / 1.08 = {fmt_curr(gross_wages)}.",
        f"Step 2: Normal wages = {normal_hours_total:,} hrs * {fmt_curr(normal_rate)} = {fmt_curr(normal_wages)}.",
        f"Step 3: Overtime wages = Gross ({fmt_curr(gross_wages)}) - Normal ({fmt_curr(normal_wages)}) = {fmt_curr(overtime_wages)}.",
        f"Step 4: Overtime rate = {fmt_curr(normal_rate)} * 1.5 = {fmt_curr(overtime_rate)}/hr.",
        f"Step 5: Overtime hours = {fmt_curr(overtime_wages)} / {fmt_curr(overtime_rate)} = {overtime_hours_total:,} hours.",
    ]
    return make_cost_accounting_question(
        subskill_id="26_reconstruction_missing_direct_labour_hours",
        title="Direct Labour Reconstruction: Overtime Hours Worked",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{overtime_hours_total:,} hours", marks=5,
        hints=["Remove employer contributions first to find gross wages.", "Subtract normal wages to isolate overtime earnings.", "Divide overtime earnings by overtime hourly rate."],
        misconception_tags=["dividing_overtime_pay_by_normal_rate", "forgetting_to_remove_employer_contributions"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 27: Reconstruction Missing Factory Overhead Item                  #
# --------------------------------------------------------------------------- #
def build_archetype_27(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    prime = rng.randint(1800, 2600) * 1000
    ind_mat = rng.randint(60, 95) * 1000
    ind_lab = rng.randint(320, 480) * 1000
    deprec = rng.randint(80, 140) * 1000
    rent = rng.randint(120, 180) * 1000
    maint_missing = rng.randint(45, 95) * 1000
    tot_foh = ind_mat + ind_lab + deprec + rent + maint_missing
    tmc = prime + tot_foh
    q_text = (
        f"**{company}** reports Total Manufacturing Cost of **{fmt_curr(tmc)}** and Prime Cost of **{fmt_curr(prime)}**.\n\n"
        f"Known Factory Overheads: Indirect materials: **{fmt_curr(ind_mat)}**, Indirect labour: **{fmt_curr(ind_lab)}**, "
        f"Depreciation: **{fmt_curr(deprec)}**, Factory rent: **{fmt_curr(rent)}**.\n\n"
        f"Reconstruct and calculate the missing expense: **Factory Machinery Maintenance**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=int(prime * 0.55), direct_labour=int(prime * 0.45), factory_overheads=tot_foh,
        wip_beginning=50000, wip_ending=40000, title=f"{company} — Reconstruction Factory Maintenance",
    )
    known_foh = ind_mat + ind_lab + deprec + rent
    sol_steps = [
        f"Step 1: Total Factory Overhead = TMC ({fmt_curr(tmc)}) - Prime Cost ({fmt_curr(prime)}) = {fmt_curr(tot_foh)}.",
        f"Step 2: Sum known overhead items = {fmt_curr(ind_mat)} + {fmt_curr(ind_lab)} + {fmt_curr(deprec)} + {fmt_curr(rent)} = {fmt_curr(known_foh)}.",
        f"Step 3: Factory Maintenance = Total FOH ({fmt_curr(tot_foh)}) - Known FOH ({fmt_curr(known_foh)}) = {fmt_curr(maint_missing)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="27_reconstruction_missing_factory_overhead_item",
        title="Factory Overhead Reconstruction: Missing Expense Item",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(maint_missing), marks=4,
        hints=["Total Factory Overhead = Total Manufacturing Cost - Prime Cost.", "Subtract known overhead expenses to isolate the missing item."],
        misconception_tags=["subtracting_prime_cost_from_sales_instead_of_tmc", "omitting_an_overhead_line_item"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 28: Production Cost Statement with Stolen/Damaged Stock           #
# --------------------------------------------------------------------------- #
def build_archetype_28(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    stolen_raw = rng.randint(25, 60) * 1000
    insurance_payout = int(stolen_raw * rng.choice([0.7, 0.8]))
    net_loss = stolen_raw - insurance_payout
    q_text = (
        f"A break-in at **{company}** resulted in raw materials costing **{fmt_curr(stolen_raw)}** being stolen from the storeroom. "
        f"The insurance company admitted the claim and agreed to pay out **{fmt_curr(insurance_payout)}**.\n\n"
        f"Explain how this stock theft is recorded in the **Raw Material Stock Account / Note 1** and the **Income Statement**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=850000, direct_labour=600000, factory_overheads=400000,
        wip_beginning=30000, wip_ending=25000, title=f"{company} — Stock Loss & Insurance Allocation",
    )
    sol_steps = [
        f"Step 1: Note 1 Raw Materials: Deduct stolen materials of {fmt_curr(stolen_raw)} from raw materials available (or credit Raw Material Stock Account at full cost price).",
        f"Step 2: Balance Sheet: Debit Insurance Claim (Receivable) with {fmt_curr(insurance_payout)} under Trade and Other Receivables.",
        f"Step 3: Income Statement: Debit Net Loss due to Theft with {fmt_curr(net_loss)} ({fmt_curr(stolen_raw)} - {fmt_curr(insurance_payout)}) under Operating Expenses.",
    ]
    return make_cost_accounting_question(
        subskill_id="28_production_cost_statement_with_stolen_damaged_stock",
        title="Inventory Loss Treatment: Stolen or Damaged Raw Materials",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Credit Raw Materials at cost ({fmt_curr(stolen_raw)}); Debit Loss on Theft ({fmt_curr(net_loss)}) in Income Statement",
        marks=4,
        hints=["Stolen materials were NOT issued to production and must not be loaded onto finished goods.", "The net uninsured shortfall is debited as an operating loss in the Income Statement."],
        misconception_tags=["including_stolen_stock_in_raw_materials_issued", "crediting_insurance_recovery_to_factory_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 29: Inter-departmental Cost Allocation Matrix                     #
# --------------------------------------------------------------------------- #
def build_archetype_29(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    canteen_cost = rng.choice([120000, 150000, 180000])
    factory_heads = 40
    office_heads = 10
    sales_heads = 10
    tot_heads = factory_heads + office_heads + sales_heads
    factory_canteen = int(canteen_cost * (factory_heads / tot_heads))
    q_text = (
        f"**{company}** operates a subsidized staff canteen costing **{fmt_curr(canteen_cost)}** annually. "
        f"Staff headcount: Factory: **{factory_heads} employees**, Office: **{office_heads} employees**, Sales: **{sales_heads} employees**.\n\n"
        f"Apportion the canteen cost based on employee headcount and calculate the amount allocated to **Factory Overhead Cost**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1200000, direct_labour=850000, factory_overheads=factory_canteen + 400000,
        wip_beginning=50000, wip_ending=35000, title=f"{company} — Joint Canteen Cost Apportionment",
    )
    sol_steps = [
        f"Step 1: Total headcount = {factory_heads} + {office_heads} + {sales_heads} = {tot_heads} employees.",
        f"Step 2: Factory share = {factory_heads} / {tot_heads} = {fmt_pct((factory_heads / tot_heads) * 100, 1)}.",
        f"Step 3: Factory Overhead Canteen = {fmt_curr(canteen_cost)} * ({factory_heads} / {tot_heads}) = {fmt_curr(factory_canteen)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="29_inter_departmental_cost_allocation_matrix",
        title="Joint Cost Allocation: Service Department Allocation to Factory",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(factory_canteen), marks=4,
        hints=["Headcount ratio = Department Headcount / Total Headcount.", "Only the factory staff portion is charged to Factory Overhead."],
        misconception_tags=["allocating_entire_service_cost_to_factory", "using_floor_space_when_headcount_basis_is_specified"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 30: Composite Production Cost Statement                          #
# --------------------------------------------------------------------------- #
def build_archetype_30(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    # Product A and Product B
    dm_a = rng.randint(400, 650) * 1000
    dl_a = rng.randint(300, 500) * 1000
    foh_a = rng.randint(200, 350) * 1000
    tcpfg_a = dm_a + dl_a + foh_a

    dm_b = rng.randint(550, 850) * 1000
    dl_b = rng.randint(450, 700) * 1000
    foh_b = rng.randint(280, 420) * 1000
    tcpfg_b = dm_b + dl_b + foh_b
    tot_tcpfg = tcpfg_a + tcpfg_b
    q_text = (
        f"**{company}** manufactures two product lines: **Product Alpha** and **Product Beta** (assuming nil WIP):\n\n"
        f"• Alpha: Direct Materials: **{fmt_curr(dm_a)}**, Direct Labour: **{fmt_curr(dl_a)}**, Factory Overhead: **{fmt_curr(foh_a)}**\n"
        f"• Beta: Direct Materials: **{fmt_curr(dm_b)}**, Direct Labour: **{fmt_curr(dl_b)}**, Factory Overhead: **{fmt_curr(foh_b)}**\n\n"
        f"Calculate the **Total Cost of Production of Finished Goods** for Alpha, Beta, and combined operations."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=dm_a + dm_b, direct_labour=dl_a + dl_b, factory_overheads=foh_a + foh_b,
        wip_beginning=0, wip_ending=0, title=f"{company} — Multi-Product Production Cost",
    )
    sol_steps = [
        f"Step 1: Product Alpha TCPFG = {fmt_curr(dm_a)} + {fmt_curr(dl_a)} + {fmt_curr(foh_a)} = {fmt_curr(tcpfg_a)}.",
        f"Step 2: Product Beta TCPFG = {fmt_curr(dm_b)} + {fmt_curr(dl_b)} + {fmt_curr(foh_b)} = {fmt_curr(tcpfg_b)}.",
        f"Step 3: Combined TCPFG = {fmt_curr(tcpfg_a)} + {fmt_curr(tcpfg_b)} = {fmt_curr(tot_tcpfg)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="30_composite_production_cost_statement",
        title="Production Cost Statement: Multi-Product Line Breakdown",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Alpha: {fmt_curr(tcpfg_a)} | Beta: {fmt_curr(tcpfg_b)} | Combined: {fmt_curr(tot_tcpfg)}", marks=5,
        hints=["Calculate TMC for each separate product line.", "Sum across product lines to obtain total company production cost."],
        misconception_tags=["mixing_costs_between_product_lines", "forgetting_to_include_factory_overheads_for_both_lines"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 31: Direct Material Cost Per Unit                                 #
# --------------------------------------------------------------------------- #
def build_archetype_31(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units = rng.choice([20000, 25000, 30000, 40000])
    dm_cost = units * rng.randint(45, 95)
    dm_pu = dm_cost / units
    q_text = (
        f"During the year, **{company}** completed **{fmt_num(units)} units** of product. "
        f"Note 1 confirms total Direct Raw Material Cost issued was **{fmt_curr(dm_cost)}**.\n\n"
        f"Calculate the **Direct Material Cost per Unit**."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=500000, variable_cost_per_unit=float(dm_pu + 40),
        volumes=[units // 2, units, int(units * 1.3)], title=f"{company} — Direct Material Unit Cost",
    )
    sol_steps = [
        f"Step 1: Direct Material Cost per unit = Direct Material Cost ({fmt_curr(dm_cost)}) / Units Produced ({fmt_num(units)}) = {fmt_curr(dm_pu)} per unit.",
    ]
    return make_cost_accounting_question(
        subskill_id="31_direct_material_cost_per_unit",
        title="Unit Cost Analysis: Direct Material Cost per Unit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fmt_curr(dm_pu)} per unit", marks=3,
        hints=["Divide Total Direct Material Cost by total completed units.", "Compare against past years to detect price increases or material wastage."],
        misconception_tags=["dividing_by_units_sold_instead_of_units_produced", "using_raw_material_purchases_instead_of_issued"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 32: Direct Labour Cost Per Unit                                   #
# --------------------------------------------------------------------------- #
def build_archetype_32(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units = rng.choice([20000, 25000, 30000, 35000])
    dl_cost = units * rng.randint(35, 75)
    dl_pu = dl_cost / units
    q_text = (
        f"**{company}** produced **{fmt_num(units)} finished items**. "
        f"Total Direct Labour Cost per Note 2 was **{fmt_curr(dl_cost)}**.\n\n"
        f"Calculate the **Direct Labour Cost per Unit**."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=450000, variable_cost_per_unit=float(dl_pu + 50),
        volumes=[units // 2, units, int(units * 1.3)], title=f"{company} — Direct Labour Unit Cost",
    )
    sol_steps = [
        f"Step 1: Direct Labour Cost per unit = Direct Labour Cost ({fmt_curr(dl_cost)}) / Units Produced ({fmt_num(units)}) = {fmt_curr(dl_pu)} per unit.",
    ]
    return make_cost_accounting_question(
        subskill_id="32_direct_labour_cost_per_unit",
        title="Unit Cost Analysis: Direct Labour Cost per Unit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fmt_curr(dl_pu)} per unit", marks=3,
        hints=["Direct Labour per unit = Total Direct Labour Cost / Units Produced.", "Tracks productivity and wage inflation per unit assembled."],
        misconception_tags=["dividing_by_units_sold_instead_of_units_produced", "omitting_employer_contributions_from_labour_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 33: Factory Overhead Cost Per Unit                                #
# --------------------------------------------------------------------------- #
def build_archetype_33(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units = rng.choice([20000, 25000, 30000])
    foh_cost = rng.randint(400, 750) * 1000
    foh_pu = foh_cost / units
    q_text = (
        f"**{company}** incurred Total Factory Overhead Cost of **{fmt_curr(foh_cost)}** while manufacturing "
        f"**{fmt_num(units)} finished units**.\n\n"
        f"Calculate the **Factory Overhead Cost per Unit** (to 2 decimal places)."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=foh_cost, variable_cost_per_unit=65.0,
        volumes=[units // 2, units, int(units * 1.4)], title=f"{company} — Overhead Cost Dilution",
    )
    sol_steps = [
        f"Step 1: Factory Overhead Cost per unit = Total Factory Overhead ({fmt_curr(foh_cost)}) / Units Produced ({fmt_num(units)}) = {fmt_curr(foh_pu)} per unit.",
    ]
    return make_cost_accounting_question(
        subskill_id="33_factory_overhead_cost_per_unit",
        title="Unit Cost Analysis: Factory Overhead Cost per Unit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fmt_curr(foh_pu)} per unit", marks=3,
        hints=["Factory Overhead per unit = Total Factory Overhead Cost / Units Produced.", "Higher output dilutes fixed factory overhead per unit."],
        misconception_tags=["dividing_by_units_sold", "confusing_factory_overhead_with_commercial_operating_costs"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 34: Total Cost of Production Per Unit                             #
# --------------------------------------------------------------------------- #
def build_archetype_34(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units = rng.choice([20000, 25000, 30000, 40000])
    tcpfg = rng.randint(2000, 3600) * 1000
    cost_pu = tcpfg / units
    q_text = (
        f"The Production Cost Statement of **{company}** reflects a Total Cost of Production of Finished Goods "
        f"(TCPFG) of **{fmt_curr(tcpfg)}** for **{fmt_num(units)} completed units**.\n\n"
        f"Calculate the **Total Production Cost per Unit** (to 2 decimal places)."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=int(tcpfg * 0.3), variable_cost_per_unit=cost_pu * 0.7,
        volumes=[units // 2, units, int(units * 1.3)], title=f"{company} — Total Cost of Production per Unit",
    )
    sol_steps = [
        f"Step 1: Production Cost per unit = TCPFG ({fmt_curr(tcpfg)}) / Units Produced ({fmt_num(units)}) = {fmt_curr(cost_pu)} per unit.",
    ]
    return make_cost_accounting_question(
        subskill_id="34_total_cost_of_production_per_unit",
        title="Unit Cost Analysis: Total Production Cost per Unit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fmt_curr(cost_pu)} per unit", marks=3,
        hints=["Divide Total Cost of Production of Finished Goods (TCPFG) by units produced.", "Used to value closing inventory and determine mark-up."],
        misconception_tags=["dividing_tmc_instead_of_tcpfg", "dividing_by_units_sold_instead_of_units_produced"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 35: Selling Price and Mark-up on Production Cost                  #
# --------------------------------------------------------------------------- #
def build_archetype_35(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    unit_cost = rng.choice([80, 100, 120, 150])
    markup_pct = rng.choice([50, 60, 75, 100])
    selling_price = unit_cost * (1 + markup_pct / 100.0)
    profit_pu = selling_price - unit_cost
    q_text = (
        f"**{company}** calculates its production cost as **{fmt_curr(unit_cost)} per unit**. "
        f"The pricing committee establishes a target mark-up of **{markup_pct}% on production cost**.\n\n"
        f"Calculate the gross profit per unit and the required **Selling Price per Unit**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=500000, variable_cost_per_unit=float(unit_cost * 0.7),
        selling_price_per_unit=float(selling_price), break_even_units=12000, current_production=20000,
        title=f"{company} — Unit Pricing & Target Mark-up",
    )
    sol_steps = [
        f"Step 1: Profit per unit = {fmt_curr(unit_cost)} * {markup_pct}% = {fmt_curr(profit_pu)}.",
        f"Step 2: Selling price per unit = Cost ({fmt_curr(unit_cost)}) + Profit ({fmt_curr(profit_pu)}) = {fmt_curr(selling_price)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="35_selling_price_and_mark_up_on_production_cost",
        title="Product Pricing: Target Mark-up on Production Cost",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Profit: {fmt_curr(profit_pu)}/u | Selling Price: {fmt_curr(selling_price)}/u", marks=4,
        hints=["Selling Price = Unit Cost * (1 + Mark-up% / 100).", "Ensure mark-up is calculated on cost, not on selling price."],
        misconception_tags=["calculating_markup_on_selling_price_instead_of_cost", "forgetting_to_add_profit_to_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 36: Variable Cost Per Unit Aggregation                            #
# --------------------------------------------------------------------------- #
def build_archetype_36(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    dm_pu = rng.randint(40, 75)
    dl_pu = rng.randint(30, 60)
    selling_var_pu = rng.randint(10, 25)
    tot_var_pu = dm_pu + dl_pu + selling_var_pu
    q_text = (
        f"For break-even purposes, **{company}** analyzes unit cost behavior:\n\n"
        f"• Direct Raw Material: **{fmt_curr(dm_pu)}/unit**\n"
        f"• Direct Labour: **{fmt_curr(dl_pu)}/unit**\n"
        f"• Variable Selling & Distribution commission: **{fmt_curr(selling_var_pu)}/unit**\n\n"
        f"Calculate the **Total Variable Cost per Unit** to be used in the Break-Even formula."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=600000, variable_cost_per_unit=float(tot_var_pu), selling_price_per_unit=float(tot_var_pu * 1.6),
        break_even_units=15000, current_production=22000, title=f"{company} — Variable Cost per Unit Breakdown",
    )
    sol_steps = [
        f"Step 1: Total Variable Cost per unit = Direct Materials ({fmt_curr(dm_pu)}) + Direct Labour ({fmt_curr(dl_pu)}) + Variable Selling ({fmt_curr(selling_var_pu)}) = {fmt_curr(tot_var_pu)}/unit.",
    ]
    return make_cost_accounting_question(
        subskill_id="36_variable_cost_per_unit_aggregation",
        title="Break-Even Analysis: Variable Cost per Unit Aggregation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{fmt_curr(tot_var_pu)} per unit", marks=3,
        hints=["Variable Cost per unit includes all costs that vary directly with units: Direct Materials + Direct Labour + Variable Selling Cost.", "Do NOT include fixed overheads."],
        misconception_tags=["omitting_variable_selling_expenses_from_bep_variable_cost", "including_fixed_overheads_in_variable_costs"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 37: Fixed Cost Aggregation in Manufacturing                       #
# --------------------------------------------------------------------------- #
def build_archetype_37(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    foh_fixed = rng.randint(450, 750) * 1000
    admin_fixed = rng.randint(250, 450) * 1000
    selling_fixed = rng.randint(150, 300) * 1000
    tot_fixed = foh_fixed + admin_fixed + selling_fixed
    q_text = (
        f"The management accountant of **{company}** consolidates annual fixed overheads:\n\n"
        f"• Total Factory Overhead Costs (Note 3): **{fmt_curr(foh_fixed)}**\n"
        f"• Administrative Costs (all fixed): **{fmt_curr(admin_fixed)}**\n"
        f"• Fixed Selling & Distribution expenses: **{fmt_curr(selling_fixed)}**\n\n"
        f"Calculate the **Total Fixed Costs** to be used in the Break-Even Point calculation."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=tot_fixed, variable_cost_per_unit=50.0, selling_price_per_unit=90.0,
        break_even_units=20000, current_production=28000, title=f"{company} — Total Fixed Costs Pool",
    )
    sol_steps = [
        f"Step 1: Total Fixed Costs = Factory Overhead ({fmt_curr(foh_fixed)}) + Admin Costs ({fmt_curr(admin_fixed)}) + Fixed Selling ({fmt_curr(selling_fixed)}) = {fmt_curr(tot_fixed)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="37_fixed_cost_aggregation_in_manufacturing",
        title="Break-Even Analysis: Total Fixed Costs Aggregation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_fixed), marks=3,
        hints=["In Grade 12 Accounting, Total Fixed Costs for BEP = Factory Overhead + Administrative Costs + Fixed Selling Costs.", "Do NOT include Prime Costs."],
        misconception_tags=["using_only_factory_overhead_as_fixed_cost_and_omitting_admin", "including_direct_labour_in_fixed_costs"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 38: Contribution Per Unit Formula                                 #
# --------------------------------------------------------------------------- #
def build_archetype_38(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    sp = rng.choice([140, 160, 180, 200])
    vc = int(sp * rng.choice([0.55, 0.60, 0.65]))
    contrib = sp - vc
    contrib_ratio = (contrib / sp) * 100.0
    q_text = (
        f"**{company}** sells its finished product at **{fmt_curr(sp)} per unit**. "
        f"Total variable cost per unit is **{fmt_curr(vc)}**.\n\n"
        f"Calculate:\n"
        f"1. **Contribution per Unit**\n"
        f"2. Contribution Margin Ratio (percentage of selling price, to 1 decimal place)"
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=600000, variable_cost_per_unit=float(vc), selling_price_per_unit=float(sp),
        break_even_units=15000, current_production=22000, title=f"{company} — Contribution per Unit",
    )
    sol_steps = [
        f"Step 1: Contribution per unit = Selling Price ({fmt_curr(sp)}) - Variable Cost per unit ({fmt_curr(vc)}) = {fmt_curr(contrib)}/unit.",
        f"Step 2: Contribution Ratio = ({contrib} / {sp}) * 100 = {fmt_pct(contrib_ratio, 1)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="38_contribution_per_unit_formula",
        title="Break-Even Analysis: Contribution per Unit and Margin Ratio",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Contribution: {fmt_curr(contrib)}/u | Ratio: {fmt_pct(contrib_ratio, 1)}", marks=4,
        hints=["Contribution per unit = Selling Price per unit - Variable Cost per unit.", "Contribution ratio = (Contribution / Selling Price) * 100%."],
        misconception_tags=["dividing_contribution_by_variable_cost_instead_of_selling_price", "confusing_contribution_with_gross_profit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 39: Break-Even Point Formula Calculation                         #
# --------------------------------------------------------------------------- #
def build_archetype_39(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    contrib = rng.choice([40, 50, 60, 80])
    bep_units = rng.choice([12000, 15000, 18000, 20000])
    tot_fc = bep_units * contrib
    vc = rng.choice([60, 75, 90])
    sp = vc + contrib
    q_text = (
        f"The records of **{company}** for the year ended 28 February reflect:\n\n"
        f"• Total Fixed Costs: **{fmt_curr(tot_fc)}**\n"
        f"• Selling price per unit: **{fmt_curr(sp)}**\n"
        f"• Total variable cost per unit: **{fmt_curr(vc)}**\n\n"
        f"Calculate the **Break-Even Point in Units**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=tot_fc, variable_cost_per_unit=float(vc), selling_price_per_unit=float(sp),
        break_even_units=bep_units, current_production=int(bep_units * 1.3), title=f"{company} — Break-Even Point",
    )
    sol_steps = [
        f"Step 1: Calculate Contribution per unit = Selling Price ({fmt_curr(sp)}) - Variable Cost ({fmt_curr(vc)}) = {fmt_curr(contrib)}/unit.",
        f"Step 2: Break-Even Point = Total Fixed Costs ({fmt_curr(tot_fc)}) / Contribution per unit ({fmt_curr(contrib)}) = {bep_units:,} units.",
    ]
    return make_cost_accounting_question(
        subskill_id="39_break_even_point_formula_calculation",
        title="Break-Even Analysis: Break-Even Point in Units",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{bep_units:,} units", marks=4,
        hints=["Formula: BEP (units) = Total Fixed Costs / (Selling price per unit - Variable cost per unit).", "At this production volume, Total Revenue equals Total Cost."],
        misconception_tags=["dividing_fixed_costs_by_selling_price_instead_of_contribution", "subtracting_fixed_costs_from_revenue"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 40: Break-Even Point in Rands                                     #
# --------------------------------------------------------------------------- #
def build_archetype_40(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    sp = rng.choice([150, 180, 200, 250])
    bep_units = rng.choice([10000, 14000, 16000, 20000])
    bep_rand = bep_units * sp
    q_text = (
        f"**{company}** calculated its Break-Even production level at **{fmt_num(bep_units)} units** at a selling price "
        f"of **{fmt_curr(sp)} per unit**.\n\n"
        f"Calculate the **Break-Even Turnover Value in Rands**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=int(bep_rand * 0.4), variable_cost_per_unit=float(sp * 0.6), selling_price_per_unit=float(sp),
        break_even_units=bep_units, current_production=int(bep_units * 1.25), title=f"{company} — Break-Even Turnover Value",
    )
    sol_steps = [
        f"Step 1: Break-Even Value = Break-Even Units ({fmt_num(bep_units)}) * Selling Price per unit ({fmt_curr(sp)}) = {fmt_curr(bep_rand)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="40_break_even_point_in_rands",
        title="Break-Even Analysis: Break-Even Turnover Value in Rands",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(bep_rand), marks=3,
        hints=["Break-Even Rand Turnover = Break-Even Units * Selling Price per unit.", "Represents minimum sales revenue required to avoid an operating loss."],
        misconception_tags=["multiplying_bep_units_by_cost_instead_of_selling_price", "dividing_bep_units_by_selling_price"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 41: Margin of Safety in Units and Percentage                     #
# --------------------------------------------------------------------------- #
def build_archetype_41(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    bep_units = rng.choice([15000, 18000, 20000])
    actual_units = int(bep_units * rng.choice([1.3, 1.4, 1.5]))
    mos_units = actual_units - bep_units
    mos_pct = (mos_units / actual_units) * 100.0
    q_text = (
        f"During the financial year, **{company}** produced and sold **{fmt_num(actual_units)} units**. "
        f"The break-even point is **{fmt_num(bep_units)} units**.\n\n"
        f"Calculate:\n"
        f"1. **Margin of Safety in units**\n"
        f"2. Margin of Safety as a percentage of actual production (to 1 decimal place)"
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=600000, variable_cost_per_unit=50.0, selling_price_per_unit=90.0,
        break_even_units=bep_units, current_production=actual_units, title=f"{company} — Margin of Safety",
    )
    sol_steps = [
        f"Step 1: Margin of Safety (units) = Actual Units ({fmt_num(actual_units)}) - BEP Units ({fmt_num(bep_units)}) = {fmt_num(mos_units)} units.",
        f"Step 2: Margin of Safety % = ({mos_units} / {actual_units}) * 100 = {fmt_pct(mos_pct, 1)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="41_margin_of_safety_in_units_and_percentage",
        title="Break-Even Analysis: Margin of Safety Calculation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"MOS: {fmt_num(mos_units)} units | MOS %: {fmt_pct(mos_pct, 1)}", marks=4,
        hints=["Margin of Safety = Actual Output - Break-Even Output.", "Margin of Safety % = (MOS units / Actual units) * 100%."],
        misconception_tags=["calculating_percentage_over_bep_units_instead_of_actual_production", "reversing_actual_and_bep_units"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 42: Target Profit Production Level                                #
# --------------------------------------------------------------------------- #
def build_archetype_42(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    contrib = rng.choice([40, 50, 60])
    fixed_costs = rng.choice([600000, 800000, 900000])
    target_profit = rng.choice([200000, 300000, 400000])
    req_units = (fixed_costs + target_profit) // contrib
    q_text = (
        f"The Board of Directors of **{company}** sets a target operating profit of **{fmt_curr(target_profit)}**:\n\n"
        f"• Total Fixed Costs: **{fmt_curr(fixed_costs)}**\n"
        f"• Contribution per unit: **{fmt_curr(contrib)}/unit**\n\n"
        f"Calculate the **Production Volume (Units)** required to achieve this target profit."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=fixed_costs, variable_cost_per_unit=50.0, selling_price_per_unit=float(50 + contrib),
        break_even_units=fixed_costs // contrib, current_production=req_units, title=f"{company} — Target Profit Volume",
    )
    sol_steps = [
        f"Step 1: Required Contribution = Fixed Costs ({fmt_curr(fixed_costs)}) + Target Profit ({fmt_curr(target_profit)}) = {fmt_curr(fixed_costs + target_profit)}.",
        f"Step 2: Required Units = Required Contribution / Contribution per unit ({fmt_curr(contrib)}) = {req_units:,} units.",
    ]
    return make_cost_accounting_question(
        subskill_id="42_target_profit_production_level",
        title="Break-Even Application: Target Operating Profit Volume",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{req_units:,} units", marks=4,
        hints=["Formula: Required Volume = (Total Fixed Costs + Target Profit) / Contribution per unit.", "Treat target profit as an additional required fixed coverage."],
        misconception_tags=["subtracting_target_profit_from_fixed_costs", "dividing_target_profit_by_selling_price"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 43: Economies of Scale Fixed Cost Dilution                        #
# --------------------------------------------------------------------------- #
def build_archetype_43(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    fc = 800000
    vc_pu = 45.0
    q1 = 20000
    q2 = 40000
    tc1_pu = vc_pu + (fc / q1)
    tc2_pu = vc_pu + (fc / q2)
    saving_pu = tc1_pu - tc2_pu
    q_text = (
        f"**{company}** incurs annual fixed costs of **{fmt_curr(fc)}** with variable cost of **{fmt_curr(vc_pu)}/unit**.\n\n"
        f"1. Calculate total cost per unit at **{fmt_num(q1)} units** vs **{fmt_num(q2)} units**.\n"
        f"2. Explain the concept of **Economies of Scale** and state the unit cost saving achieved."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=fc, variable_cost_per_unit=vc_pu, volumes=[10000, q1, 30000, q2],
        title=f"{company} — Economies of Scale Fixed Dilution",
    )
    sol_steps = [
        f"Step 1: Cost/unit at {fmt_num(q1)} = {fmt_curr(vc_pu)} + ({fmt_curr(fc)} / {fmt_num(q1)}) = {fmt_curr(vc_pu)} + {fmt_curr(fc / q1)} = {fmt_curr(tc1_pu)}/unit.",
        f"Step 2: Cost/unit at {fmt_num(q2)} = {fmt_curr(vc_pu)} + ({fmt_curr(fc)} / {fmt_num(q2)}) = {fmt_curr(vc_pu)} + {fmt_curr(fc / q2)} = {fmt_curr(tc2_pu)}/unit.",
        f"Step 3: Unit saving = {fmt_curr(tc1_pu)} - {fmt_curr(tc2_pu)} = {fmt_curr(saving_pu)}/unit due to fixed overhead dilution over double the volume.",
    ]
    return make_cost_accounting_question(
        subskill_id="43_economies_of_scale_fixed_cost_dilution",
        title="Production Economics: Economies of Scale and Fixed Dilution",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"At {q1:,}: {fmt_curr(tc1_pu)}/u | At {q2:,}: {fmt_curr(tc2_pu)}/u (Saving: {fmt_curr(saving_pu)}/u)", marks=5,
        hints=["Total unit cost = Variable cost per unit + (Total Fixed Costs / Output).", "As output doubles, fixed cost per unit is halved."],
        misconception_tags=["assuming_variable_cost_per_unit_changes", "forgetting_to_add_variable_cost_to_fixed_cost_per_unit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 44: Break-Even Sensitivity to Wage or Material Increase           #
# --------------------------------------------------------------------------- #
def build_archetype_44(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    fc = 720000
    sp = 160.0
    vc_orig = 100.0
    wage_hike = rng.choice([10, 15, 20])
    vc_new = vc_orig + wage_hike
    bep_orig = int(fc / (sp - vc_orig))
    bep_new = int(fc / (sp - vc_new))
    diff_bep = bep_new - bep_orig
    q_text = (
        f"**{company}** faces an impending trade union wage increase:\n\n"
        f"• Total Fixed Costs: **{fmt_curr(fc)}** | Selling Price: **{fmt_curr(sp)}/unit**\n"
        f"• Current Variable Cost: **{fmt_curr(vc_orig)}/unit**\n"
        f"• The wage settlement will increase variable cost by **{fmt_curr(wage_hike)}/unit** to **{fmt_curr(vc_new)}/unit**\n\n"
        f"Calculate the current BEP and new BEP in units, and state the increase in units needed to break even."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=fc, variable_cost_per_unit=vc_new, selling_price_per_unit=sp,
        break_even_units=bep_new, current_production=int(bep_new * 1.2), title=f"{company} — Wage Increase BEP Shift",
    )
    sol_steps = [
        f"Step 1: Current BEP = {fmt_curr(fc)} / ({fmt_curr(sp)} - {fmt_curr(vc_orig)}) = {fmt_curr(fc)} / R60 = {bep_orig:,} units.",
        f"Step 2: New BEP = {fmt_curr(fc)} / ({fmt_curr(sp)} - {fmt_curr(vc_new)}) = {fmt_curr(fc)} / R{int(sp - vc_new)} = {bep_new:,} units.",
        f"Step 3: Increase in break-even requirement = {bep_new:,} - {bep_orig:,} = +{diff_bep:,} units.",
    ]
    return make_cost_accounting_question(
        subskill_id="44_break_even_sensitivity_to_wage_or_material_increase",
        title="Sensitivity Analysis: Break-Even Shifts under Wage Inflation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Current: {bep_orig:,} units | New: {bep_new:,} units (+{diff_bep:,} units)", marks=5,
        hints=["An increase in variable cost reduces contribution per unit, driving the break-even point higher.", "BEP = Fixed Costs / New Contribution."],
        misconception_tags=["assuming_bep_decreases_when_costs_rise", "failing_to_recalculate_contribution_per_unit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 45: Make or Buy Decision Analysis                                 #
# --------------------------------------------------------------------------- #
def build_archetype_45(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units = 15000
    dm_pu = 40
    dl_pu = 30
    var_foh_pu = 15
    relevant_internal_cost_pu = dm_pu + dl_pu + var_foh_pu
    external_offer_pu = rng.choice([75, 95])
    diff_pu = abs(external_offer_pu - relevant_internal_cost_pu)
    decision = "Make internally" if relevant_internal_cost_pu < external_offer_pu else "Buy externally"
    q_text = (
        f"**{company}** requires **{fmt_num(units)} sub-assemblies**. Current internal manufacturing costs are:\n\n"
        f"• Direct materials: **{fmt_curr(dm_pu)}/unit** | Direct labour: **{fmt_curr(dl_pu)}/unit**\n"
        f"• Variable factory overhead: **{fmt_curr(var_foh_pu)}/unit** | Fixed factory overhead allocated: **R25/unit**\n"
        f"• An outside engineering supplier offers to provide all {fmt_num(units)} units at **{fmt_curr(external_offer_pu)}/unit**.\n\n"
        f"Assuming fixed overheads cannot be avoided, advise management whether to **Make or Buy** with Rand justification."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=units * 25, variable_cost_per_unit=float(relevant_internal_cost_pu),
        volumes=[units // 2, units, int(units * 1.5)], title=f"{company} — Make or Buy Analysis",
    )
    sol_steps = [
        f"Step 1: Relevant internal cost = Direct Materials ({fmt_curr(dm_pu)}) + Direct Labour ({fmt_curr(dl_pu)}) + Variable FOH ({fmt_curr(var_foh_pu)}) = {fmt_curr(relevant_internal_cost_pu)}/unit.",
        f"Step 2: Allocated fixed overhead (R25/unit) is unavoidable and irrelevant to the short-term decision.",
        f"Step 3: Compare: Internal ({fmt_curr(relevant_internal_cost_pu)}/unit) vs External ({fmt_curr(external_offer_pu)}/unit).",
        f"Step 4: Recommendation: **{decision}**, saving {fmt_curr(diff_pu)} per unit ({fmt_curr(diff_pu * units)} total).",
    ]
    return make_cost_accounting_question(
        subskill_id="45_make_or_buy_decision_analysis",
        title="Managerial Decision Analysis: Make or Buy Component Evaluation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"{decision} (Internal relevant cost: {fmt_curr(relevant_internal_cost_pu)}/u vs External: {fmt_curr(external_offer_pu)}/u)", marks=5,
        hints=["Only relevant variable costs are considered; unavoidable fixed costs continue regardless.", "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."],
        misconception_tags=["including_unavoidable_fixed_overhead_in_the_internal_cost", "ignoring_total_rand_cost_impact"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 46: Internal Controls Raw Materials Wastage and Theft             #
# --------------------------------------------------------------------------- #
def build_archetype_46(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    scrap_actual_pct = rng.choice([12.5, 15.0, 18.0])
    standard_scrap_pct = 5.0
    excess_scrap_val = rng.randint(80, 180) * 1000
    q_text = (
        f"At **{company}**, timber scrap and off-cut wastage surged to **{fmt_pct(scrap_actual_pct, 1)}** of raw materials issued, "
        f"compared to standard benchmark of **{fmt_pct(standard_scrap_pct, 1)}**, costing an excess **{fmt_curr(excess_scrap_val)}**.\n\n"
        f"Identify TWO internal control weaknesses leading to this discrepancy and propose TWO corrective control measures."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1200000, direct_labour=750000, factory_overheads=500000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Raw Material Wastage Control",
    )
    sol_steps = [
        f"Step 1: Weaknesses: Lack of supervisory inspection during pattern cutting; poor storage allowing timber warping; unauthorized removal of scrap.",
        f"Step 2: Corrective controls: Implement formal Material Requisition Vouchers; conduct regular bin-card physical counts; train workers on efficient pattern cutting; secure storeroom access with biometric logging.",
    ]
    return make_cost_accounting_question(
        subskill_id="46_internal_controls_raw_materials_wastage_and_theft",
        title="Internal Control: Raw Materials Pilferage and Wastage Prevention",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Control: Material requisition vouchers, biometric storeroom access, and cutting pattern optimization", marks=4,
        hints=["Identify vulnerabilities in requisitioning, cutting, or scrap disposal.", "Recommend preventive physical and documentation controls."],
        misconception_tags=["giving_vague_advice_without_accounting_controls", "confusing_wip_with_raw_material_scrap"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 47: Internal Controls Direct Labour Clock Card Fraud              #
# --------------------------------------------------------------------------- #
def build_archetype_47(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    overtime_billed = rng.randint(180, 280) * 1000
    unauthorized_ot = int(overtime_billed * 0.4)
    q_text = (
        f"An internal audit at **{company}** uncovered **{fmt_curr(unauthorized_ot)}** in unapproved overtime wages. "
        f"Workers clocked cards for absent colleagues ('buddy-clocking') and remained idle during standard hours.\n\n"
        f"Recommend THREE internal control procedures to eliminate payroll fraud and optimize factory labour productivity."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1100000, direct_labour=950000, factory_overheads=600000,
        wip_beginning=45000, wip_ending=35000, title=f"{company} — Labour Payroll Internal Audit",
    )
    sol_steps = [
        f"Step 1: Replace manual swipe cards with biometric fingerprint or facial recognition clocking terminals.",
        f"Step 2: Enforce prior written supervisor authorization for all overtime shifts with production output quotas.",
        f"Step 3: Reconcile clock-card hours against actual job-card production logs independently in payroll.",
    ]
    return make_cost_accounting_question(
        subskill_id="47_internal_controls_direct_labour_clock_card_fraud",
        title="Internal Control: Factory Payroll and Clock-Card Fraud Prevention",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Biometric clocking terminals, pre-authorized overtime quotas, and job-card cross-reconciliations", marks=4,
        hints=["Address buddy-clocking via biometrics.", "Tie overtime directly to verified factory output."],
        misconception_tags=["relying_on_informal_supervisor_trust", "failing_to_segregate_clocking_from_payroll_processing"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 48: Ethical Manufacturing Quality Safety and Environment          #
# --------------------------------------------------------------------------- #
def build_archetype_48(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    saving = rng.randint(120, 250) * 1000
    q_text = (
        f"To meet annual bonus targets, the factory manager of **{company}** substituted high-grade certified timber with "
        f"cheap untreated wood (saving **{fmt_curr(saving)}**) and discharged untreated chemical dyes into the municipal drainage canal.\n\n"
        f"Evaluate the ethical, legal (OHSA / NEMA), and long-term brand implications of these decisions under King IV governance."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=700000, variable_cost_per_unit=55.0, selling_price_per_unit=105.0,
        break_even_units=14000, current_production=20000, title=f"{company} — King IV Ethical Governance",
    )
    sol_steps = [
        f"Step 1: Product Quality / Consumer Safety: Substandard wood leads to product failure, warranty claims, reputational collapse, and Consumer Protection Act liabilities.",
        f"Step 2: Environmental Violation: Dumping untreated chemicals breaches the National Environmental Management Act (NEMA), risking heavy fines and factory closure.",
        f"Step 3: Corporate Governance: The manager breached King IV fiduciary duty by prioritizing short-term personal bonus over stakeholder trust and sustainability.",
    ]
    return make_cost_accounting_question(
        subskill_id="48_ethical_manufacturing_quality_safety_and_environment",
        title="Ethical Manufacturing: King IV Governance, Quality & Environment",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer="Violation of King IV ethics, CPA consumer standards, and NEMA environmental statutes", marks=4,
        hints=["Evaluate quality risks (CPA), environmental violations (NEMA), and executive governance (King IV).", "Focus on long-term sustainability over short-term cost cuts."],
        misconception_tags=["justifying_cost_cuts_at_the_expense_of_consumer_safety", "treating_environmental_dumping_as_a_minor_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 49: Strategic Cost Reduction and Efficiency Report                #
# --------------------------------------------------------------------------- #
def build_archetype_49(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    old_bep = 25000
    new_bep = 18000
    capital_investment = rng.choice([800000, 1200000, 1500000])
    q_text = (
        f"**{company}** evaluated a CNC automated cutter requiring **{fmt_curr(capital_investment)}** investment. "
        f"This reduces variable cost from R80 to R55 per unit, lowering BEP from **{old_bep:,} units** to **{new_bep:,} units**.\n\n"
        f"Draft a brief strategic motivation to the Board explaining how this technology investment protects profit margins "
        f"and widens the Margin of Safety."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=900000, variable_cost_per_unit=55.0, selling_price_per_unit=105.0,
        break_even_units=new_bep, current_production=28000, title=f"{company} — CNC Automation BEP Improvement",
    )
    sol_steps = [
        f"Step 1: Lowering variable cost from R80 to R55 increases contribution margin from R25 to R50 per unit.",
        f"Step 2: BEP drops from {old_bep:,} to {new_bep:,} units (-{old_bep - new_bep:,} units), significantly lowering operating risk.",
        f"Step 3: At current output, Margin of Safety widens by {old_bep - new_bep:,} units, ensuring sustained profitability even during market downturns.",
    ]
    return make_cost_accounting_question(
        subskill_id="49_strategic_cost_reduction_and_efficiency_report",
        title="Strategic Cost Management: Automation and Margin of Safety Expansion",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Lowers BEP by {old_bep - new_bep:,} units, doubles contribution margin, and expands Margin of Safety", marks=4,
        hints=["Show how lower variable costs increase unit contribution.", "Explain that lower BEP widens the Margin of Safety."],
        misconception_tags=["failing_to_link_contribution_increase_to_margin_of_safety", "confusing_fixed_capital_outlay_with_recurrent_variable_costs"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 50: Comprehensive Manufacturing Master Case                       #
# --------------------------------------------------------------------------- #
def build_archetype_50(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units_prod = rng.choice([25000, 30000])
    dm = units_prod * 50
    dl = units_prod * 40
    prime = dm + dl
    foh = 600000
    tmc = prime + foh
    wip_beg = 80000
    wip_end = 60000
    tcpfg = tmc + wip_beg - wip_end
    cost_pu = tcpfg / units_prod
    admin_costs = 350000
    tot_fixed = foh + admin_costs
    sp = 160.0
    vc_pu = 90.0
    contrib = sp - vc_pu
    bep = int(tot_fixed / contrib)
    mos = units_prod - bep
    q_text = (
        f"**Comprehensive Master Case: {company}** (Financial Year ended 28 February)\n\n"
        f"The factory produced **{fmt_num(units_prod)} finished units**. Audited figures:\n"
        f"• Direct Materials: **{fmt_curr(dm)}** | Direct Labour: **{fmt_curr(dl)}**\n"
        f"• Factory Overhead: **{fmt_curr(foh)}** | Admin Costs: **{fmt_curr(admin_costs)}**\n"
        f"• WIP (1 March): **{fmt_curr(wip_beg)}** | WIP (28 February): **{fmt_curr(wip_end)}**\n"
        f"• Selling Price: **{fmt_curr(sp)}/unit** | Variable Cost: **{fmt_curr(vc_pu)}/unit**\n\n"
        f"Calculate:\n"
        f"1. Prime Cost and Total Manufacturing Cost\n"
        f"2. Total Cost of Production of Finished Goods (TCPFG) and Production Cost per unit\n"
        f"3. Break-Even Point (units) and Margin of Safety (units)"
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=dm, direct_labour=dl, factory_overheads=foh,
        wip_beginning=wip_beg, wip_ending=wip_end, title=f"{company} — Comprehensive Master Case Flow",
    )
    sol_steps = [
        f"Step 1: Prime Cost = {fmt_curr(dm)} + {fmt_curr(dl)} = {fmt_curr(prime)}.",
        f"Step 2: TMC = Prime ({fmt_curr(prime)}) + FOH ({fmt_curr(foh)}) = {fmt_curr(tmc)}.",
        f"Step 3: TCPFG = TMC ({fmt_curr(tmc)}) + Opening WIP ({fmt_curr(wip_beg)}) - Closing WIP ({fmt_curr(wip_end)}) = {fmt_curr(tcpfg)}.",
        f"Step 4: Unit Cost = TCPFG ({fmt_curr(tcpfg)}) / {fmt_num(units_prod)} units = {fmt_curr(cost_pu)}/unit.",
        f"Step 5: Total Fixed Costs = FOH ({fmt_curr(foh)}) + Admin ({fmt_curr(admin_costs)}) = {fmt_curr(tot_fixed)}.",
        f"Step 6: BEP = {fmt_curr(tot_fixed)} / ({fmt_curr(sp)} - {fmt_curr(vc_pu)}) = {fmt_curr(tot_fixed)} / R70 = {bep:,} units.",
        f"Step 7: Margin of Safety = {fmt_num(units_prod)} - {bep:,} = {mos:,} units.",
    ]
    return make_cost_accounting_question(
        subskill_id="50_comprehensive_manufacturing_master_case",
        title="Comprehensive Master Case: Production Cost Statement, Unit Costs & BEP",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"TCPFG: {fmt_curr(tcpfg)} | Unit Cost: {fmt_curr(cost_pu)}/u | BEP: {bep:,} units | MOS: {mos:,} units", marks=8,
        hints=["Follow the 3-tier sequence: Prime -> TMC -> TCPFG -> Unit Cost -> BEP & MOS.", "Include Administration Costs in Total Fixed Costs for BEP."],
        misconception_tags=["omitting_admin_costs_from_break_even_fixed_costs", "dividing_tmc_instead_of_tcpfg_by_units_produced"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Registry of Archetypes 26 to 50                                             #
# --------------------------------------------------------------------------- #
BUILDERS_26_50: Dict[str, Any] = {
    "26_reconstruction_missing_direct_labour_hours": build_archetype_26,
    "27_reconstruction_missing_factory_overhead_item": build_archetype_27,
    "28_production_cost_statement_with_stolen_damaged_stock": build_archetype_28,
    "29_inter_departmental_cost_allocation_matrix": build_archetype_29,
    "30_composite_production_cost_statement": build_archetype_30,
    "31_direct_material_cost_per_unit": build_archetype_31,
    "32_direct_labour_cost_per_unit": build_archetype_32,
    "33_factory_overhead_cost_per_unit": build_archetype_33,
    "34_total_cost_of_production_per_unit": build_archetype_34,
    "35_selling_price_and_mark_up_on_production_cost": build_archetype_35,
    "36_variable_cost_per_unit_aggregation": build_archetype_36,
    "37_fixed_cost_aggregation_in_manufacturing": build_archetype_37,
    "38_contribution_per_unit_formula": build_archetype_38,
    "39_break_even_point_formula_calculation": build_archetype_39,
    "40_break_even_point_in_rands": build_archetype_40,
    "41_margin_of_safety_in_units_and_percentage": build_archetype_41,
    "42_target_profit_production_level": build_archetype_42,
    "43_economies_of_scale_fixed_cost_dilution": build_archetype_43,
    "44_break_even_sensitivity_to_wage_or_material_increase": build_archetype_44,
    "45_make_or_buy_decision_analysis": build_archetype_45,
    "46_internal_controls_raw_materials_wastage_and_theft": build_archetype_46,
    "47_internal_controls_direct_labour_clock_card_fraud": build_archetype_47,
    "48_ethical_manufacturing_quality_safety_and_environment": build_archetype_48,
    "49_strategic_cost_reduction_and_efficiency_report": build_archetype_49,
    "50_comprehensive_manufacturing_master_case": build_archetype_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

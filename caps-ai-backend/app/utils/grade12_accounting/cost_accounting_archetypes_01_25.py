"""Grade 12 Accounting Term 3 Topic 14: Manufacturing / Cost Accounting.
Archetypes 01 to 25.

Covers:
- Direct / Prime Costs and Factory Overheads Notes (01–15)
- Production Cost Statement, WIP Adjustments, Finished Goods Trading & Income Statement (16–23)
- Reconstructions of Missing Costs and WIP Balances (24–25)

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
# Archetype 01: Cost Classification Direct vs Indirect                        #
# --------------------------------------------------------------------------- #
def build_archetype_01(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    cost_items = [
        ("Fabric & Textiles issued to cutting line", "Direct Raw Material", "Direct / Prime Cost", rng.randint(450, 850) * 1000),
        ("Machinists assembling garments (wages)", "Direct Labour", "Direct / Prime Cost", rng.randint(350, 650) * 1000),
        ("Factory supervisor monthly salary", "Factory Overhead", "Indirect Production Cost", rng.randint(180, 260) * 1000),
        ("Depreciation on factory sewing machinery", "Factory Overhead", "Indirect Production Cost", rng.randint(40, 95) * 1000),
        ("Office reception stationery & telephone", "Administration", "Non-Manufacturing Office Cost", rng.randint(25, 60) * 1000),
        ("Sales representatives commission on turnover", "Selling & Distribution", "Non-Manufacturing Sales Cost", rng.randint(80, 160) * 1000),
    ]
    target_idx = rng.randint(0, len(cost_items) - 1)
    target = cost_items[target_idx]
    q_text = (
        f"**{company}** operates a factory manufacturing commercial products. "
        f"Analyze expenditure item: **'{target[0]}'** valued at **{fmt_curr(target[3])}**.\n\n"
        f"State its primary accounting category and whether it forms part of **Prime Cost**, **Factory Overhead**, or a **Period Cost**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=cost_items[0][3], direct_labour=cost_items[1][3],
        factory_overheads=cost_items[2][3] + cost_items[3][3], wip_beginning=50000, wip_ending=40000,
        title=f"{company} — Cost Stream Hierarchy",
    )
    sol_steps = [
        f"Step 1: Identify point of incurrence for '{target[0]}'.",
        f"Step 2: Classify into manufacturing category: **{target[1]}**.",
        f"Step 3: Determine cost stream classification: **{target[2]}**.",
    ]
    return make_cost_accounting_question(
        subskill_id="01_cost_classification_direct_vs_indirect",
        title="Manufacturing Cost Classification: Direct vs Indirect",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"{target[1]} ({target[2]})", marks=4,
        hints=["Direct costs physically trace to units.", "Factory overheads support production indirectly.", "Admin/selling are period expenses."],
        misconception_tags=["confusing_indirect_factory_labour_with_direct_labour", "misclassifying_office_overhead_as_factory"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 02: Fixed vs Variable Manufacturing Costs                         #
# --------------------------------------------------------------------------- #
def build_archetype_02(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    units_base = rng.choice([20000, 25000, 30000])
    units_peak = int(units_base * 1.4)
    tot_var_pu = rng.randint(90, 160)
    fixed_factory_oh = rng.randint(400, 750) * 1000
    tot_cost_base = (tot_var_pu * units_base) + fixed_factory_oh
    tot_cost_peak = (tot_var_pu * units_peak) + fixed_factory_oh
    q_text = (
        f"**{company}** produced **{fmt_num(units_base)} units** with total manufacturing costs of **{fmt_curr(tot_cost_base)}**. "
        f"In the peak quarter, production reached **{fmt_num(units_peak)} units** with costs of **{fmt_curr(tot_cost_peak)}**.\n\n"
        f"Assuming constant variable cost per unit and total fixed costs, calculate the variable cost per unit and total fixed factory costs."
    )
    svg = build_unit_cost_volume_curve_svg(
        fixed_costs=fixed_factory_oh, variable_cost_per_unit=float(tot_var_pu),
        volumes=[units_base // 2, units_base, units_peak, int(units_peak * 1.3)],
        title=f"{company} — Cost Behavior with Output",
    )
    sol_steps = [
        f"Step 1: Change in units = {fmt_num(units_peak)} - {fmt_num(units_base)} = {fmt_num(units_peak - units_base)} units.",
        f"Step 2: Change in costs = {fmt_curr(tot_cost_peak)} - {fmt_curr(tot_cost_base)} = {fmt_curr(tot_cost_peak - tot_cost_base)}.",
        f"Step 3: Variable cost per unit = {fmt_curr(tot_cost_peak - tot_cost_base)} / {fmt_num(units_peak - units_base)} = {fmt_curr(tot_var_pu)}/unit.",
        f"Step 4: Fixed costs = {fmt_curr(tot_cost_base)} - ({fmt_curr(tot_var_pu)} * {units_base}) = {fmt_curr(fixed_factory_oh)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="02_fixed_vs_variable_manufacturing_costs",
        title="Fixed vs Variable Manufacturing Cost Analysis",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Variable: {fmt_curr(tot_var_pu)}/u | Fixed: {fmt_curr(fixed_factory_oh)}", marks=5,
        hints=["Variable costs change in total proportionally with volume.", "Fixed costs remain constant in total.", "High-low: delta Cost / delta Units."],
        misconception_tags=["assuming_fixed_costs_increase_per_unit", "dividing_total_cost_by_units_without_isolating_fixed_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 03: Raw Materials Purchases and Transport                         #
# --------------------------------------------------------------------------- #
def build_archetype_03(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    opening_stock = rng.randint(40, 95) * 1000
    cash_purchases = rng.randint(250, 450) * 1000
    credit_purchases = rng.randint(550, 950) * 1000
    carriage_on_purchases = rng.randint(25, 65) * 1000
    total_cost_of_purchases = cash_purchases + credit_purchases + carriage_on_purchases
    q_text = (
        f"The records of **{company}** for the financial year reflect:\n\n"
        f"• Opening stock of raw materials: **{fmt_curr(opening_stock)}**\n"
        f"• Cash purchases of raw materials: **{fmt_curr(cash_purchases)}**\n"
        f"• Credit purchases of raw materials: **{fmt_curr(credit_purchases)}**\n"
        f"• Carriage on purchases of raw materials: **{fmt_curr(carriage_on_purchases)}**\n\n"
        f"Calculate the **Total Cost of Raw Materials Purchased** for Note 1."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=total_cost_of_purchases, direct_labour=600000, factory_overheads=400000,
        wip_beginning=30000, wip_ending=25000, title=f"{company} — Raw Material Purchases Flow",
    )
    sol_steps = [
        f"Step 1: Gross purchases = {fmt_curr(cash_purchases)} + {fmt_curr(credit_purchases)} = {fmt_curr(cash_purchases + credit_purchases)}.",
        f"Step 2: Add carriage on purchases: {fmt_curr(cash_purchases + credit_purchases)} + {fmt_curr(carriage_on_purchases)} = {fmt_curr(total_cost_of_purchases)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="03_raw_materials_purchases_and_transport",
        title="Direct Material Cost Note: Purchases and Carriage Inward",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(total_cost_of_purchases), marks=4,
        hints=["Carriage on purchases is a direct capitalised landing cost added to purchases.", "Combine cash and credit purchases.", "Do not confuse carriage inward with carriage on sales."],
        misconception_tags=["excluding_carriage_from_raw_material_purchases", "treating_carriage_on_purchases_as_selling_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 04: Raw Materials Customs Duties and Returns                      #
# --------------------------------------------------------------------------- #
def build_archetype_04(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    raw_purchases = rng.randint(900, 1500) * 1000
    customs_duties = rng.randint(45, 95) * 1000
    carriage = rng.randint(30, 60) * 1000
    returns = rng.randint(18, 42) * 1000
    net_cost = raw_purchases + customs_duties + carriage - returns
    q_text = (
        f"**{company}** sourced raw materials during the financial year:\n\n"
        f"• Invoice purchases: **{fmt_curr(raw_purchases)}**\n"
        f"• Customs and import duties: **{fmt_curr(customs_duties)}**\n"
        f"• Carriage on purchases: **{fmt_curr(carriage)}**\n"
        f"• Defective raw materials returned to suppliers: **{fmt_curr(returns)}**\n\n"
        f"Calculate the **Net Delivered Cost of Raw Materials Purchased**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=net_cost, direct_labour=700000, factory_overheads=500000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Raw Material Net Additions",
    )
    sol_steps = [
        f"Step 1: Purchases ({fmt_curr(raw_purchases)}) + Customs ({fmt_curr(customs_duties)}) + Carriage ({fmt_curr(carriage)}) = {fmt_curr(raw_purchases + customs_duties + carriage)}.",
        f"Step 2: Deduct returns = {fmt_curr(raw_purchases + customs_duties + carriage)} - {fmt_curr(returns)} = {fmt_curr(net_cost)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="04_raw_materials_customs_duties_and_returns",
        title="Direct Material Note: Customs Duties and Purchase Returns",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(net_cost), marks=4,
        hints=["Add import customs and carriage to purchases.", "Subtract damaged purchase returns.", "Net cost represents landed raw materials."],
        misconception_tags=["failing_to_deduct_returns_from_raw_materials", "omitting_customs_duties_from_direct_materials"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 05: Raw Material Stock Issued Complete Note                       #
# --------------------------------------------------------------------------- #
def build_archetype_05(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    opening_stock = rng.randint(45, 90) * 1000
    purchases = rng.randint(1100, 1800) * 1000
    carriage = rng.randint(35, 70) * 1000
    returns = rng.randint(15, 35) * 1000
    closing_stock = rng.randint(50, 110) * 1000
    raw_issued = opening_stock + purchases + carriage - returns - closing_stock
    q_text = (
        f"Compile **Note 1: Direct Material Cost** for **{company}**:\n\n"
        f"• Opening stock (1 March): **{fmt_curr(opening_stock)}**\n"
        f"• Purchases: **{fmt_curr(purchases)}** | Carriage on purchases: **{fmt_curr(carriage)}**\n"
        f"• Defective returns: **{fmt_curr(returns)}** | Closing stock (28 February): **{fmt_curr(closing_stock)}**\n\n"
        f"Calculate the total **Direct Raw Materials Issued to Production**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=raw_issued, direct_labour=850000, factory_overheads=550000,
        wip_beginning=60000, wip_ending=45000, title=f"{company} — Note 1 Raw Materials Issued",
    )
    sol_steps = [
        f"Step 1: Opening stock ({fmt_curr(opening_stock)}) + Net Purchases ({fmt_curr(purchases + carriage - returns)}) = {fmt_curr(opening_stock + purchases + carriage - returns)}.",
        f"Step 2: Deduct closing stock ({fmt_curr(closing_stock)}) = {fmt_curr(raw_issued)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="05_raw_material_stock_issued_complete_note",
        title="Direct Material Cost Note 1: Raw Materials Issued",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(raw_issued), marks=5,
        hints=["Raw Materials Issued = Opening Stock + Net Purchases + Carriage - Closing Stock.", "Subtract closing stock as it remains unused."],
        misconception_tags=["adding_closing_stock_instead_of_subtracting", "omitting_carriage_from_direct_materials"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 06: Direct Labour Normal Time Wages                               #
# --------------------------------------------------------------------------- #
def build_archetype_06(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    num_workers = rng.choice([8, 10, 12, 15])
    normal_hours = 1920
    hourly_rate = rng.choice([65, 75, 80, 90, 100])
    tot_normal_wages = num_workers * normal_hours * hourly_rate
    q_text = (
        f"**{company}** employs **{num_workers} machine operators** directly assembling units.\n\n"
        f"• Standard hours: **{normal_hours} normal hours** per worker per year\n"
        f"• Basic agreed wage rate: **{fmt_curr(hourly_rate)} per hour**\n\n"
        f"Calculate the **Total Basic Normal Time Wages** of the direct workers."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=900000, direct_labour=tot_normal_wages, factory_overheads=600000,
        wip_beginning=50000, wip_ending=40000, title=f"{company} — Direct Labour Base Wages",
    )
    sol_steps = [
        f"Step 1: Total hours = {num_workers} * {normal_hours} = {num_workers * normal_hours:,} hrs.",
        f"Step 2: Multiply by rate = {num_workers * normal_hours:,} * {fmt_curr(hourly_rate)} = {fmt_curr(tot_normal_wages)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="06_direct_labour_normal_time_wages",
        title="Direct Labour Cost: Normal Time Basic Wages",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_normal_wages), marks=4,
        hints=["Multiply workers by hours and hourly rate.", "Direct labour only includes production line operators."],
        misconception_tags=["calculating_wage_for_only_one_worker", "including_factory_supervisor_in_direct_labour"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 07: Direct Labour Overtime Premium                                #
# --------------------------------------------------------------------------- #
def build_archetype_07(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    num_workers = rng.choice([8, 10, 12])
    basic_rate = rng.choice([70, 80, 90, 100])
    normal_wages_total = num_workers * 1920 * basic_rate
    overtime_hours = rng.choice([120, 150, 180, 200])
    overtime_hourly_rate = basic_rate * 1.5
    tot_overtime = int(num_workers * overtime_hours * overtime_hourly_rate)
    gross_wages = normal_wages_total + tot_overtime
    q_text = (
        f"**{company}** scheduled overtime for **{num_workers} direct factory workers**:\n\n"
        f"• Total normal wages: **{fmt_curr(normal_wages_total)}** (standard rate: **{fmt_curr(basic_rate)}/hr**)\n"
        f"• Overtime worked: **{overtime_hours} hours** per worker at **1,5 times** normal rate\n\n"
        f"Calculate total overtime wages and total gross direct wages."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1200000, direct_labour=gross_wages, factory_overheads=750000,
        wip_beginning=55000, wip_ending=45000, title=f"{company} — Direct Labour Overtime",
    )
    sol_steps = [
        f"Step 1: Overtime rate = {fmt_curr(basic_rate)} * 1.5 = {fmt_curr(overtime_hourly_rate)}/hr.",
        f"Step 2: Total overtime wages = {num_workers} * {overtime_hours} * {fmt_curr(overtime_hourly_rate)} = {fmt_curr(tot_overtime)}.",
        f"Step 3: Gross wages = {fmt_curr(normal_wages_total)} + {fmt_curr(tot_overtime)} = {fmt_curr(gross_wages)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="07_direct_labour_overtime_premium",
        title="Direct Labour Cost: Overtime Wage Premium",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Overtime: {fmt_curr(tot_overtime)} | Gross: {fmt_curr(gross_wages)}", marks=5,
        hints=["Overtime rate = Basic rate * 1.5.", "Multiply by workers and overtime hours.", "Gross wages = normal + overtime."],
        misconception_tags=["calculating_overtime_at_1_0x_rate", "forgetting_to_multiply_by_number_of_workers"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 08: Direct Labour Employer Contributions                          #
# --------------------------------------------------------------------------- #
def build_archetype_08(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    gross_wages = rng.randint(650, 1200) * 1000
    uif_contrib = int(gross_wages * 0.01)
    pension_contrib = int(gross_wages * 0.08)
    medical_aid = rng.randint(35, 75) * 1000
    tot_contrib = uif_contrib + pension_contrib + medical_aid
    tot_dl = gross_wages + tot_contrib
    q_text = (
        f"**{company}** reports gross direct wages of **{fmt_curr(gross_wages)}**. Employer contributions are:\n\n"
        f"• UIF (1%): **{fmt_curr(uif_contrib)}** | Pension (8%): **{fmt_curr(pension_contrib)}**\n"
        f"• Medical Aid subsidies: **{fmt_curr(medical_aid)}**\n\n"
        f"Calculate total employer contributions and Total Direct Labour Cost."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1100000, direct_labour=tot_dl, factory_overheads=700000,
        wip_beginning=45000, wip_ending=35000, title=f"{company} — Labour Benefits & CTC",
    )
    sol_steps = [
        f"Step 1: Total contributions = {fmt_curr(uif_contrib)} + {fmt_curr(pension_contrib)} + {fmt_curr(medical_aid)} = {fmt_curr(tot_contrib)}.",
        f"Step 2: Total Direct Labour = Gross Wages ({fmt_curr(gross_wages)}) + Contributions ({fmt_curr(tot_contrib)}) = {fmt_curr(tot_dl)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="08_direct_labour_employer_contributions",
        title="Direct Labour Cost: Employer Benefits and Contributions",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Contributions: {fmt_curr(tot_contrib)} | Total DL: {fmt_curr(tot_dl)}", marks=5,
        hints=["Direct Labour is total Cost to Company (CTC): Gross Wages + Employer Contributions.", "Do not deduct employee contributions."],
        misconception_tags=["subtracting_employee_deductions_from_direct_labour", "failing_to_add_employer_contributions_to_wages"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 09: Direct Labour Total Cost Complete Note                        #
# --------------------------------------------------------------------------- #
def build_archetype_09(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    normal = rng.randint(550, 950) * 1000
    overtime = rng.randint(90, 210) * 1000
    bonus = rng.randint(40, 80) * 1000
    gross = normal + overtime + bonus
    contribs = int(gross * 0.09) + rng.randint(25, 55) * 1000
    tot_dl = gross + contribs
    q_text = (
        f"Compile **Note 2: Direct Labour Cost** for **{company}**:\n\n"
        f"• Normal wages: **{fmt_curr(normal)}** | Overtime: **{fmt_curr(overtime)}** | Bonus: **{fmt_curr(bonus)}**\n"
        f"• Total employer statutory and benefit contributions: **{fmt_curr(contribs)}**\n\n"
        f"Calculate the total **Direct Labour Cost**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1250000, direct_labour=tot_dl, factory_overheads=800000,
        wip_beginning=50000, wip_ending=35000, title=f"{company} — Note 2 Direct Labour",
    )
    sol_steps = [
        f"Step 1: Gross wages & bonuses = {fmt_curr(normal)} + {fmt_curr(overtime)} + {fmt_curr(bonus)} = {fmt_curr(gross)}.",
        f"Step 2: Total Direct Labour = Gross ({fmt_curr(gross)}) + Contributions ({fmt_curr(contribs)}) = {fmt_curr(tot_dl)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="09_direct_labour_total_cost_complete_note",
        title="Direct Labour Cost Note 2: Full Compilation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_dl), marks=5,
        hints=["Combine normal wages, overtime, production bonus, and employer contributions.", "Direct labour transfers to the Production Cost Statement."],
        misconception_tags=["omitting_production_bonuses_from_direct_labour", "misclassifying_overtime_as_factory_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 10: Prime Cost Calculation and Ratio                              #
# --------------------------------------------------------------------------- #
def build_archetype_10(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    dm = rng.randint(600, 1400) * 1000
    dl = rng.randint(400, 950) * 1000
    prime = dm + dl
    dm_pct = (dm / prime) * 100.0
    q_text = (
        f"**{company}** reports Direct Materials of **{fmt_curr(dm)}** and Direct Labour of **{fmt_curr(dl)}**.\n\n"
        f"Calculate the **Prime Cost** and the percentage contribution of Direct Materials to Prime Cost (1 decimal place)."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=dm, direct_labour=dl, factory_overheads=500000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Prime Cost Structure",
    )
    sol_steps = [
        f"Step 1: Prime Cost = Direct Materials ({fmt_curr(dm)}) + Direct Labour ({fmt_curr(dl)}) = {fmt_curr(prime)}.",
        f"Step 2: Direct Material % = ({dm} / {prime}) * 100 = {fmt_pct(dm_pct, 1)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="10_prime_cost_calculation_and_ratio",
        title="Prime Cost: Determination and Cost Component Ratios",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Prime: {fmt_curr(prime)} | DM %: {fmt_pct(dm_pct, 1)}", marks=4,
        hints=["Prime Cost = Direct Materials + Direct Labour.", "Do not include Factory Overheads in Prime Cost."],
        misconception_tags=["including_factory_overheads_in_prime_cost", "calculating_percentage_against_total_manufacturing_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 11: Factory Overhead Indirect Materials Consumed                 #
# --------------------------------------------------------------------------- #
def build_archetype_11(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    open_ind = rng.randint(6, 15) * 1000
    purch_ind = rng.randint(65, 120) * 1000
    close_ind = rng.randint(5, 14) * 1000
    consumed = open_ind + purch_ind - close_ind
    q_text = (
        f"**{company}** records for factory indirect materials (lubricants and consumables) reflect:\n\n"
        f"• Opening inventory (1 March): **{fmt_curr(open_ind)}**\n"
        f"• Purchases: **{fmt_curr(purch_ind)}** | Closing inventory (28 February): **{fmt_curr(close_ind)}**\n\n"
        f"Calculate **Indirect Materials Consumed** for Note 3."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=950000, direct_labour=650000, factory_overheads=consumed + 400000,
        wip_beginning=30000, wip_ending=25000, title=f"{company} — Indirect Consumables Flow",
    )
    sol_steps = [
        f"Step 1: Indirect materials consumed = Opening ({fmt_curr(open_ind)}) + Purchases ({fmt_curr(purch_ind)}) - Closing ({fmt_curr(close_ind)}) = {fmt_curr(consumed)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="11_factory_overhead_indirect_materials_consumed",
        title="Factory Overhead Note 3: Indirect Materials Consumed",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(consumed), marks=4,
        hints=["Indirect Materials Consumed = Opening + Purchases - Closing.", "Unused consumables at year-end must be subtracted."],
        misconception_tags=["recording_purchases_without_adjusting_for_opening_and_closing_stock", "misclassifying_indirect_materials_as_direct"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 12: Factory Overhead Indirect Labour Supervision                  #
# --------------------------------------------------------------------------- #
def build_archetype_12(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    salaries = rng.randint(450, 750) * 1000
    contribs = int(salaries * 0.085)
    tot_ind_labour = salaries + contribs
    q_text = (
        f"**{company}** factory indirect labour (supervisors, maintenance, security) earned gross earnings of **{fmt_curr(salaries)}**. "
        f"Employer contributions were **{fmt_curr(contribs)}**.\n\n"
        f"Calculate the total **Indirect Labour Cost** for Factory Overhead."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1200000, direct_labour=850000, factory_overheads=tot_ind_labour + 250000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Indirect Labour Note",
    )
    sol_steps = [
        f"Step 1: Total Indirect Labour = Gross ({fmt_curr(salaries)}) + Contributions ({fmt_curr(contribs)}) = {fmt_curr(tot_ind_labour)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="12_factory_overhead_indirect_labour_supervision",
        title="Factory Overhead Note 3: Indirect Factory Labour",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_ind_labour), marks=4,
        hints=["Indirect factory labour includes supervisors, cleaners, and maintenance staff.", "Always include employer benefit contributions."],
        misconception_tags=["including_office_staff_in_factory_indirect_labour", "omitting_employer_contributions_on_indirect_labour"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 13: Factory Overhead Depreciation Plant Machinery                 #
# --------------------------------------------------------------------------- #
def build_archetype_13(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    cost = rng.choice([800000, 1000000, 1200000])
    accum = rng.choice([200000, 300000, 400000])
    rate = rng.choice([15.0, 20.0])
    carrying = cost - accum
    deprec = int(carrying * (rate / 100.0))
    q_text = (
        f"Factory machinery of **{company}** cost **{fmt_curr(cost)}** with accumulated depreciation of **{fmt_curr(accum)}** on 1 March. "
        f"Depreciation is **{fmt_pct(rate, 0)} p.a. on diminishing balance**.\n\n"
        f"Calculate the **Depreciation on Factory Machinery** for Note 3."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1100000, direct_labour=800000, factory_overheads=deprec + 350000,
        wip_beginning=50000, wip_ending=35000, title=f"{company} — Plant Depreciation Overhead",
    )
    sol_steps = [
        f"Step 1: Carrying value = Cost ({fmt_curr(cost)}) - Accum Deprec ({fmt_curr(accum)}) = {fmt_curr(carrying)}.",
        f"Step 2: Depreciation = {fmt_curr(carrying)} * {fmt_pct(rate, 0)} = {fmt_curr(deprec)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="13_factory_overhead_depreciation_plant_machinery",
        title="Factory Overhead Note 3: Depreciation on Factory Plant",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(deprec), marks=4,
        hints=["Diminishing balance applies to Carrying Value (Cost - Accumulated Depreciation).", "Factory machinery depreciation is a Factory Overhead."],
        misconception_tags=["calculating_diminishing_balance_depreciation_on_cost", "allocating_machinery_depreciation_to_administration"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 14: Factory Overhead Shared Service Apportionment                 #
# --------------------------------------------------------------------------- #
def build_archetype_14(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    f_sqm, o_sqm, s_sqm = 1200, 300, 500
    tot_sqm = f_sqm + o_sqm + s_sqm
    rent = rng.choice([240000, 300000, 360000])
    factory_rent = int(rent * (f_sqm / tot_sqm))
    q_text = (
        f"**{company}** incurs total rent of **{fmt_curr(rent)}** across factory ({f_sqm:,} m²), office ({o_sqm:,} m²), and shop ({s_sqm:,} m²).\n\n"
        f"Calculate the rent amount allocated to **Factory Overhead Cost**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1300000, direct_labour=900000, factory_overheads=factory_rent + 300000,
        wip_beginning=60000, wip_ending=40000, title=f"{company} — Joint Rent Floor Allocation",
    )
    sol_steps = [
        f"Step 1: Total area = {f_sqm:,} + {o_sqm:,} + {s_sqm:,} = {tot_sqm:,} m².",
        f"Step 2: Factory share = {fmt_curr(rent)} * ({f_sqm} / {tot_sqm}) = {fmt_curr(factory_rent)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="14_factory_overhead_shared_service_apportionment",
        title="Factory Overhead Note 3: Floor Space Cost Apportionment",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(factory_rent), marks=4,
        hints=["Multiply total rent by (Factory area / Total area).", "Office and shop shares belong in period expenses."],
        misconception_tags=["allocating_100_percent_of_rent_to_factory", "incorrectly_summing_total_floor_area"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 15: Factory Overhead Complete Note                                #
# --------------------------------------------------------------------------- #
def build_archetype_15(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    ind_mat = rng.randint(45, 85) * 1000
    ind_lab = rng.randint(220, 360) * 1000
    deprec = rng.randint(60, 120) * 1000
    rent = rng.randint(110, 180) * 1000
    utils = rng.randint(70, 130) * 1000
    maint = rng.randint(35, 75) * 1000
    tot_foh = ind_mat + ind_lab + deprec + rent + utils + maint
    q_text = (
        f"Compile **Note 3: Factory Overhead Cost** for **{company}**:\n\n"
        f"• Indirect materials: **{fmt_curr(ind_mat)}** | Indirect labour: **{fmt_curr(ind_lab)}**\n"
        f"• Depreciation on machinery: **{fmt_curr(deprec)}** | Factory rent: **{fmt_curr(rent)}**\n"
        f"• Factory utilities: **{fmt_curr(utils)}** | Factory maintenance: **{fmt_curr(maint)}**\n\n"
        f"Calculate the **Total Factory Overhead Cost**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=1400000, direct_labour=950000, factory_overheads=tot_foh,
        wip_beginning=50000, wip_ending=35000, title=f"{company} — Note 3 Factory Overhead",
    )
    sol_steps = [
        f"Step 1: Sum indirect expenses: {fmt_curr(ind_mat)} + {fmt_curr(ind_lab)} + {fmt_curr(deprec)} + {fmt_curr(rent)} + {fmt_curr(utils)} + {fmt_curr(maint)} = {fmt_curr(tot_foh)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="15_factory_overhead_complete_note",
        title="Factory Overhead Cost Note 3: Full Compilation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_foh), marks=5,
        hints=["Sum all indirect production costs in the factory.", "Do NOT include direct materials or office expenses."],
        misconception_tags=["including_direct_costs_in_overhead_note", "including_administrative_costs_in_factory_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 16: Total Manufacturing Cost Calculation                         #
# --------------------------------------------------------------------------- #
def build_archetype_16(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    dm = rng.randint(700, 1300) * 1000
    dl = rng.randint(500, 900) * 1000
    prime = dm + dl
    foh = rng.randint(400, 800) * 1000
    tmc = prime + foh
    q_text = (
        f"**{company}** reports Direct Materials of **{fmt_curr(dm)}**, Direct Labour of **{fmt_curr(dl)}**, "
        f"and Factory Overhead of **{fmt_curr(foh)}**.\n\n"
        f"Calculate Prime Cost and **Total Manufacturing Cost (TMC)**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=dm, direct_labour=dl, factory_overheads=foh,
        wip_beginning=0, wip_ending=0, title=f"{company} — Total Manufacturing Cost (TMC)",
    )
    sol_steps = [
        f"Step 1: Prime Cost = Direct Materials ({fmt_curr(dm)}) + Direct Labour ({fmt_curr(dl)}) = {fmt_curr(prime)}.",
        f"Step 2: Total Manufacturing Cost = Prime Cost ({fmt_curr(prime)}) + Factory Overhead ({fmt_curr(foh)}) = {fmt_curr(tmc)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="16_total_manufacturing_cost_calculation",
        title="Production Cost Statement: Total Manufacturing Cost (TMC)",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Prime: {fmt_curr(prime)} | TMC: {fmt_curr(tmc)}", marks=4,
        hints=["TMC = Prime Cost + Factory Overhead Cost.", "TMC represents all current manufacturing inputs before WIP."],
        misconception_tags=["adjusting_for_wip_before_calculating_tmc", "omitting_direct_labour_from_tmc"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 17: Work-in-Process Opening and Closing Adjustment                 #
# --------------------------------------------------------------------------- #
def build_archetype_17(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    tmc = rng.randint(1800, 2800) * 1000
    wip_beg = rng.randint(80, 160) * 1000
    wip_end = rng.randint(60, 140) * 1000
    tcpfg = tmc + wip_beg - wip_end
    q_text = (
        f"**{company}** incurred Total Manufacturing Cost of **{fmt_curr(tmc)}**. WIP balances are:\n\n"
        f"• Opening WIP (1 March): **{fmt_curr(wip_beg)}** | Closing WIP (28 February): **{fmt_curr(wip_end)}**\n\n"
        f"Calculate the **Total Cost of Production of Finished Goods (TCPFG)**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=int(tmc * 0.45), direct_labour=int(tmc * 0.35), factory_overheads=int(tmc * 0.20),
        wip_beginning=wip_beg, wip_ending=wip_end, title=f"{company} — WIP Adjustment Bridge",
    )
    sol_steps = [
        f"Step 1: TCPFG = TMC ({fmt_curr(tmc)}) + Opening WIP ({fmt_curr(wip_beg)}) - Closing WIP ({fmt_curr(wip_end)}) = {fmt_curr(tcpfg)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="17_work_in_process_opening_and_closing_adjustment",
        title="Production Cost Statement: Work-in-Process (WIP) Adjustments",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tcpfg), marks=4,
        hints=["TCPFG = TMC + Opening WIP - Closing WIP.", "Opening WIP is added; closing WIP is deducted."],
        misconception_tags=["subtracting_opening_wip_and_adding_closing_wip", "treating_wip_as_finished_goods_trading_stock"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 18: Production Cost Statement Compilation                         #
# --------------------------------------------------------------------------- #
def build_archetype_18(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    dm = rng.randint(850, 1400) * 1000
    dl = rng.randint(650, 1100) * 1000
    prime = dm + dl
    foh = rng.randint(450, 750) * 1000
    tmc = prime + foh
    wip_beg = rng.randint(70, 140) * 1000
    wip_end = rng.randint(50, 120) * 1000
    tcpfg = tmc + wip_beg - wip_end
    q_text = (
        f"Compile the **Production Cost Statement** for **{company}**:\n\n"
        f"• Direct Materials: **{fmt_curr(dm)}** | Direct Labour: **{fmt_curr(dl)}**\n"
        f"• Factory Overhead: **{fmt_curr(foh)}**\n"
        f"• Work-in-Process (1 March): **{fmt_curr(wip_beg)}** | (28 February): **{fmt_curr(wip_end)}**\n\n"
        f"Determine Prime Cost, TMC, and **Total Cost of Production of Finished Goods**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=dm, direct_labour=dl, factory_overheads=foh,
        wip_beginning=wip_beg, wip_ending=wip_end, title=f"{company} — Production Cost Statement",
    )
    sol_steps = [
        f"Step 1: Prime Cost = Direct Materials ({fmt_curr(dm)}) + Direct Labour ({fmt_curr(dl)}) = {fmt_curr(prime)}.",
        f"Step 2: TMC = Prime Cost ({fmt_curr(prime)}) + Factory Overhead ({fmt_curr(foh)}) = {fmt_curr(tmc)}.",
        f"Step 3: TCPFG = TMC ({fmt_curr(tmc)}) + Opening WIP ({fmt_curr(wip_beg)}) - Closing WIP ({fmt_curr(wip_end)}) = {fmt_curr(tcpfg)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="18_production_cost_statement_compilation",
        title="Production Cost Statement: Complete Statement Compilation",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Prime: {fmt_curr(prime)} | TMC: {fmt_curr(tmc)} | TCPFG: {fmt_curr(tcpfg)}", marks=6,
        hints=["Prime = DM + DL.", "TMC = Prime + FOH.", "TCPFG = TMC + Beg WIP - End WIP."],
        misconception_tags=["reversing_the_wip_signs", "adding_wip_to_prime_cost_before_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 19: Finished Goods Trading Stock Flow                             #
# --------------------------------------------------------------------------- #
def build_archetype_19(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    open_fg = rng.randint(90, 180) * 1000
    tcpfg = rng.randint(2200, 3400) * 1000
    close_fg = rng.randint(80, 190) * 1000
    cost_of_sales = open_fg + tcpfg - close_fg
    q_text = (
        f"Finished goods records of **{company}** reflect:\n\n"
        f"• Opening stock (1 March): **{fmt_curr(open_fg)}**\n"
        f"• TCPFG completed: **{fmt_curr(tcpfg)}**\n"
        f"• Closing stock (28 February): **{fmt_curr(close_fg)}**\n\n"
        f"Calculate the **Cost of Finished Goods Sold (Cost of Sales)**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=int(tcpfg * 0.45), direct_labour=int(tcpfg * 0.35), factory_overheads=int(tcpfg * 0.20),
        wip_beginning=50000, wip_ending=40000, title=f"{company} — Finished Goods Trading Flow",
    )
    sol_steps = [
        f"Step 1: Cost of Sales = Opening FG ({fmt_curr(open_fg)}) + TCPFG ({fmt_curr(tcpfg)}) - Closing FG ({fmt_curr(close_fg)}) = {fmt_curr(cost_of_sales)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="19_finished_goods_trading_stock_flow",
        title="Finished Goods Trading Flow: Cost of Finished Goods Sold",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(cost_of_sales), marks=4,
        hints=["Cost of Sales = Opening Finished Goods + TCPFG - Closing Finished Goods.", "TCPFG is goods completed; Cost of Sales is goods sold."],
        misconception_tags=["confusing_tcpfg_with_cost_of_sales", "omitting_opening_finished_goods_stock"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 20: Short-form Income Statement Gross Profit                      #
# --------------------------------------------------------------------------- #
def build_archetype_20(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    cost_of_sales = rng.randint(1800, 3000) * 1000
    markup_pct = rng.choice([50, 60, 75, 100])
    gross_profit = int(cost_of_sales * (markup_pct / 100.0))
    sales = cost_of_sales + gross_profit
    q_text = (
        f"**{company}** sold finished goods at a policy mark-up of **{markup_pct}% on cost**:\n\n"
        f"• Cost of Finished Goods Sold: **{fmt_curr(cost_of_sales)}**\n\n"
        f"Calculate Sales Revenue and Gross Profit."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=600000, variable_cost_per_unit=50.0,
        selling_price_per_unit=float(50.0 * (1 + markup_pct / 100.0)),
        break_even_units=15000, current_production=25000, title=f"{company} — Revenue and Gross Margin",
    )
    sol_steps = [
        f"Step 1: Gross Profit = Cost of Sales ({fmt_curr(cost_of_sales)}) * {markup_pct}% = {fmt_curr(gross_profit)}.",
        f"Step 2: Sales = Cost of Sales ({fmt_curr(cost_of_sales)}) + Gross Profit ({fmt_curr(gross_profit)}) = {fmt_curr(sales)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="20_short_form_income_statement_gross_profit",
        title="Short-form Income Statement: Sales and Gross Profit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=f"Sales: {fmt_curr(sales)} | Gross Profit: {fmt_curr(gross_profit)}", marks=4,
        hints=["Gross Profit = Cost of Sales * (Mark-up% / 100).", "Sales = Cost of Sales + Gross Profit."],
        misconception_tags=["calculating_markup_on_sales_instead_of_cost", "confusing_gross_profit_with_net_profit"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 21: Administration Costs Note and Schedule                        #
# --------------------------------------------------------------------------- #
def build_archetype_21(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    sal = rng.randint(240, 380) * 1000
    rent = rng.randint(40, 80) * 1000
    deprec = rng.randint(20, 45) * 1000
    stationery = rng.randint(15, 35) * 1000
    audit = rng.randint(60, 110) * 1000
    tot_admin = sal + rent + deprec + stationery + audit
    q_text = (
        f"Administration accounts of **{company}** show:\n\n"
        f"• Office salaries: **{fmt_curr(sal)}** | Office rent: **{fmt_curr(rent)}**\n"
        f"• Office depreciation: **{fmt_curr(deprec)}** | Office stationery: **{fmt_curr(stationery)}**\n"
        f"• Audit & directors fees: **{fmt_curr(audit)}**\n\n"
        f"Calculate total **Administration Costs**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=tot_admin + 500000, variable_cost_per_unit=45.0, selling_price_per_unit=85.0,
        break_even_units=18000, current_production=26000, title=f"{company} — Administration Schedule",
    )
    sol_steps = [
        f"Step 1: Total Admin = {fmt_curr(sal)} + {fmt_curr(rent)} + {fmt_curr(deprec)} + {fmt_curr(stationery)} + {fmt_curr(audit)} = {fmt_curr(tot_admin)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="21_administration_costs_note_and_schedule",
        title="Non-Manufacturing Costs: Administration Cost Schedule",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_admin), marks=4,
        hints=["Administration expenses are non-manufacturing period costs.", "Do NOT include factory overheads."],
        misconception_tags=["including_factory_supervisor_in_administration", "omitting_directors_and_audit_fees"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 22: Selling and Distribution Costs Schedule                       #
# --------------------------------------------------------------------------- #
def build_archetype_22(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    comm = rng.randint(180, 320) * 1000
    adv = rng.randint(90, 180) * 1000
    deprec = rng.randint(45, 90) * 1000
    running = rng.randint(60, 110) * 1000
    bad = rng.randint(15, 35) * 1000
    tot_sell = comm + adv + deprec + running + bad
    q_text = (
        f"Sales department records of **{company}** reflect:\n\n"
        f"• Sales commission: **{fmt_curr(comm)}** | Advertising: **{fmt_curr(adv)}**\n"
        f"• Delivery vehicle depreciation: **{fmt_curr(deprec)}** | Fuel & maintenance: **{fmt_curr(running)}**\n"
        f"• Bad debts: **{fmt_curr(bad)}**\n\n"
        f"Calculate total **Selling and Distribution Costs**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=tot_sell + 600000, variable_cost_per_unit=55.0, selling_price_per_unit=95.0,
        break_even_units=20000, current_production=28000, title=f"{company} — Selling & Distribution Breakdown",
    )
    sol_steps = [
        f"Step 1: Total Selling = {fmt_curr(comm)} + {fmt_curr(adv)} + {fmt_curr(deprec)} + {fmt_curr(running)} + {fmt_curr(bad)} = {fmt_curr(tot_sell)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="22_selling_and_distribution_costs_schedule",
        title="Non-Manufacturing Costs: Selling and Distribution Schedule",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(tot_sell), marks=4,
        hints=["Selling and distribution costs relate to marketing, delivery, and sales collection.", "Do not confuse carriage on purchases with delivery expenses."],
        misconception_tags=["confusing_carriage_on_purchases_with_delivery_expenses", "allocating_sales_commission_to_factory_overhead"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 23: Short-form Income Statement Net Profit                        #
# --------------------------------------------------------------------------- #
def build_archetype_23(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    sales = rng.randint(4500, 7500) * 1000
    cost_of_sales = int(sales * rng.uniform(0.55, 0.65))
    gross_profit = sales - cost_of_sales
    admin_costs = rng.randint(350, 650) * 1000
    selling_costs = rng.randint(450, 850) * 1000
    tot_expenses = admin_costs + selling_costs
    net_profit = gross_profit - tot_expenses
    q_text = (
        f"Compile the **Short-form Income Statement** for **{company}**:\n\n"
        f"• Sales: **{fmt_curr(sales)}** | Cost of Finished Goods Sold: **{fmt_curr(cost_of_sales)}**\n"
        f"• Administration Costs: **{fmt_curr(admin_costs)}** | Selling Costs: **{fmt_curr(selling_costs)}**\n\n"
        f"Determine Gross Profit, Total Operating Expenses, and **Net Operating Profit**."
    )
    svg = build_break_even_analysis_svg(
        fixed_costs=admin_costs + 400000, variable_cost_per_unit=60.0, selling_price_per_unit=110.0,
        break_even_units=15000, current_production=25000, title=f"{company} — Income Statement Flow",
    )
    sol_steps = [
        f"Step 1: Gross Profit = Sales ({fmt_curr(sales)}) - Cost of Sales ({fmt_curr(cost_of_sales)}) = {fmt_curr(gross_profit)}.",
        f"Step 2: Operating Expenses = Admin ({fmt_curr(admin_costs)}) + Selling ({fmt_curr(selling_costs)}) = {fmt_curr(tot_expenses)}.",
        f"Step 3: Net Operating Profit = Gross Profit ({fmt_curr(gross_profit)}) - Expenses ({fmt_curr(tot_expenses)}) = {fmt_curr(net_profit)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="23_short_form_income_statement_net_profit",
        title="Short-form Income Statement: Operating and Net Profit",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps,
        final_answer=f"Gross: {fmt_curr(gross_profit)} | Expenses: {fmt_curr(tot_expenses)} | Net: {fmt_curr(net_profit)}", marks=5,
        hints=["Gross Profit = Sales - Cost of Finished Goods Sold.", "Deduct Administration and Selling costs to find Net Operating Profit."],
        misconception_tags=["deducting_factory_overheads_in_the_income_statement", "confusing_cost_of_sales_with_total_manufacturing_cost"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 24: Reconstruction Missing Closing WIP                           #
# --------------------------------------------------------------------------- #
def build_archetype_24(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    tmc = rng.randint(2200, 3600) * 1000
    wip_beg = rng.randint(90, 180) * 1000
    wip_end = rng.randint(70, 160) * 1000
    tcpfg = tmc + wip_beg - wip_end
    q_text = (
        f"An audit of **{company}** reveals:\n\n"
        f"• Total Manufacturing Cost (TMC): **{fmt_curr(tmc)}**\n"
        f"• Opening Work-in-Process (1 March): **{fmt_curr(wip_beg)}**\n"
        f"• Total Cost of Production of Finished Goods (TCPFG): **{fmt_curr(tcpfg)}**\n\n"
        f"Reconstruct and calculate **Closing Work-in-Process inventory (28 February)**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=int(tmc * 0.45), direct_labour=int(tmc * 0.35), factory_overheads=int(tmc * 0.20),
        wip_beginning=wip_beg, wip_ending=wip_end, title=f"{company} — Reconstruction Closing WIP",
    )
    sol_steps = [
        f"Step 1: Formula: TCPFG = TMC + Opening WIP - Closing WIP.",
        f"Step 2: Closing WIP = (TMC + Opening WIP) - TCPFG = ({fmt_curr(tmc)} + {fmt_curr(wip_beg)}) - {fmt_curr(tcpfg)} = {fmt_curr(wip_end)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="24_reconstruction_missing_closing_wip",
        title="Production Cost Reconstruction: Missing Closing WIP Balance",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(wip_end), marks=4,
        hints=["Closing WIP = TMC + Opening WIP - TCPFG.", "Work backwards from the finished goods output."],
        misconception_tags=["adding_tcpfg_to_tmc_to_find_closing_wip", "swapping_opening_and_closing_wip_signs"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Archetype 25: Reconstruction Missing Raw Materials Purchased               #
# --------------------------------------------------------------------------- #
def build_archetype_25(seed: int, mode: str = "compound") -> Dict[str, Any]:
    rng = random.Random(seed)
    company = rng.choice(SA_MANUFACTURERS)
    opening_stock = rng.randint(40, 80) * 1000
    carriage = rng.randint(25, 50) * 1000
    returns = rng.randint(10, 25) * 1000
    closing_stock = rng.randint(50, 95) * 1000
    purchases = rng.randint(900, 1600) * 1000
    raw_issued = opening_stock + purchases + carriage - returns - closing_stock
    q_text = (
        f"In **{company}**, purchase invoices were misfiled. Inventory records confirm:\n\n"
        f"• Raw materials issued to production: **{fmt_curr(raw_issued)}**\n"
        f"• Opening stock: **{fmt_curr(opening_stock)}** | Closing stock: **{fmt_curr(closing_stock)}**\n"
        f"• Carriage on purchases: **{fmt_curr(carriage)}** | Damaged returns: **{fmt_curr(returns)}**\n\n"
        f"Reconstruct and calculate gross **Raw Materials Purchased**."
    )
    svg = build_production_cost_waterfall_svg(
        direct_materials=raw_issued, direct_labour=750000, factory_overheads=500000,
        wip_beginning=40000, wip_ending=30000, title=f"{company} — Reconstruction Raw Material Purchases",
    )
    sol_steps = [
        f"Step 1: Formula: Issued = Opening + Purchases + Carriage - Returns - Closing.",
        f"Step 2: Purchases = Issued ({fmt_curr(raw_issued)}) + Closing ({fmt_curr(closing_stock)}) + Returns ({fmt_curr(returns)}) - Opening ({fmt_curr(opening_stock)}) - Carriage ({fmt_curr(carriage)}) = {fmt_curr(purchases)}.",
    ]
    return make_cost_accounting_question(
        subskill_id="25_reconstruction_missing_raw_materials_purchased",
        title="Direct Material Reconstruction: Missing Purchases Amount",
        question_text=q_text, diagram_spec=svg,
        solution_steps=sol_steps, final_answer=fmt_curr(purchases), marks=5,
        hints=["Invert Note 1: Purchases = Issued + Closing + Returns - Opening - Carriage.", "Ensure returns are added and carriage subtracted."],
        misconception_tags=["failing_to_reverse_signs_when_working_backwards", "confusing_purchases_with_materials_issued"],
        seed=seed, mode=mode,
    )


# --------------------------------------------------------------------------- #
# Registry of Archetypes 01 to 25                                             #
# --------------------------------------------------------------------------- #
BUILDERS_01_25: Dict[str, Any] = {
    "01_cost_classification_direct_vs_indirect": build_archetype_01,
    "02_fixed_vs_variable_manufacturing_costs": build_archetype_02,
    "03_raw_materials_purchases_and_transport": build_archetype_03,
    "04_raw_materials_customs_duties_and_returns": build_archetype_04,
    "05_raw_material_stock_issued_complete_note": build_archetype_05,
    "06_direct_labour_normal_time_wages": build_archetype_06,
    "07_direct_labour_overtime_premium": build_archetype_07,
    "08_direct_labour_employer_contributions": build_archetype_08,
    "09_direct_labour_total_cost_complete_note": build_archetype_09,
    "10_prime_cost_calculation_and_ratio": build_archetype_10,
    "11_factory_overhead_indirect_materials_consumed": build_archetype_11,
    "12_factory_overhead_indirect_labour_supervision": build_archetype_12,
    "13_factory_overhead_depreciation_plant_machinery": build_archetype_13,
    "14_factory_overhead_shared_service_apportionment": build_archetype_14,
    "15_factory_overhead_complete_note": build_archetype_15,
    "16_total_manufacturing_cost_calculation": build_archetype_16,
    "17_work_in_process_opening_and_closing_adjustment": build_archetype_17,
    "18_production_cost_statement_compilation": build_archetype_18,
    "19_finished_goods_trading_stock_flow": build_archetype_19,
    "20_short_form_income_statement_gross_profit": build_archetype_20,
    "21_administration_costs_note_and_schedule": build_archetype_21,
    "22_selling_and_distribution_costs_schedule": build_archetype_22,
    "23_short_form_income_statement_net_profit": build_archetype_23,
    "24_reconstruction_missing_closing_wip": build_archetype_24,
    "25_reconstruction_missing_raw_materials_purchased": build_archetype_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

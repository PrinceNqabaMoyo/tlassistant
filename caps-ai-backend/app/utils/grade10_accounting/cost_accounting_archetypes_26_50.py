"""Grade 10 Accounting: Cost Accounting (Introductory Manufacturing Concepts).
Archetypes 26 to 50.
Grounded in curriculum_docs_auto/Accounting_Gr10/Term 3/01. Cost accounting.md
(Via Afrika Grade 10 Accounting, Term 3 Topic 2).
"""
from __future__ import annotations

import random
from typing import Any, Dict, List

from app.utils.grade10_accounting.cost_accounting_common import (
    build_cost_break_even_chart_svg,
    build_cost_scenario_context,
    build_fixed_vs_variable_behavior_svg,
    build_manufacturing_cost_structure_svg,
    build_production_flow_stages_svg,
    format_rand,
)


def archetype_26_factory_overheads_schedule_compilation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    rent = rng.choice([15000, 18000, 20000])
    ind_mat = rng.choice([2500, 3200, 4000])
    ind_labour = rng.choice([16000, 20000, 24000])
    power = rng.choice([5000, 6500, 8000])
    maint = rng.choice([3000, 4200, 5000])
    deprec = rng.choice([4000, 5500, 7000])
    insurance = rng.choice([2500, 3000, 3800])
    total_foh = rent + ind_mat + ind_labour + power + maint + deprec + insurance

    question_text = (
        f"{biz} manufactures {prod}. The accounting clerk extracts the following factory costs for October:\n"
        f"- Factory rent: {format_rand(rent)}\n"
        f"- Indirect materials (consumables): {format_rand(ind_mat)}\n"
        f"- Indirect labour (supervisor & cleaner): {format_rand(ind_labour)}\n"
        f"- Factory water and electricity: {format_rand(power)}\n"
        f"- Maintenance of factory machinery: {format_rand(maint)}\n"
        f"- Depreciation on factory plant: {format_rand(deprec)}\n"
        f"- Factory building insurance: {format_rand(insurance)}\n\n"
        f"Calculate the **Total Factory Overheads** for the month."
    )
    correct = (
        f"{format_rand(total_foh)} (calculated as: Rent {format_rand(rent)} + Indirect Materials {format_rand(ind_mat)} + "
        f"Indirect Labour {format_rand(ind_labour)} + Power {format_rand(power)} + Maintenance {format_rand(maint)} + "
        f"Depreciation {format_rand(deprec)} + Insurance {format_rand(insurance)} = {format_rand(total_foh)})."
    )
    distractors = [
        f"{format_rand(total_foh - ind_labour)} (omitting indirect labour and treating it as a head office expense).",
        f"{format_rand(total_foh + 45000)} (incorrectly including direct machine operators' wages).",
        f"{format_rand(rent + power + insurance)} (including only property overheads and omitting materials, labour, and depreciation)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "26_factory_overheads_schedule_compilation",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Manufacturing Cost"),
        "table": {
            "columns": ["Overhead Cost Component", "Cost Category", "Monthly Amount"],
            "rows": [
                ["Factory Rent", "Fixed plant overhead", format_rand(rent)],
                ["Indirect Materials (Consumables)", "Variable factory overhead", format_rand(ind_mat)],
                ["Indirect Labour (Supervision & Cleaning)", "Fixed factory overhead", format_rand(ind_labour)],
                ["Factory Water & Electricity", "Semi-variable factory overhead", format_rand(power)],
                ["Machinery Maintenance", "Variable factory overhead", format_rand(maint)],
                ["Depreciation on Plant Equipment", "Fixed non-cash overhead", format_rand(deprec)],
                ["Factory Insurance", "Fixed plant overhead", format_rand(insurance)],
                ["TOTAL FACTORY OVERHEADS", "Sum of all indirect factory costs", format_rand(total_foh)]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies and sums all indirect factory costs", "marks": 1},
            {"criterion": f"Calculates total factory overheads correctly as {format_rand(total_foh)}", "marks": 1}
        ],
        "hints": [
            "Sum all indirect costs incurred inside the factory plant.",
            f"Add {format_rand(rent)} + {format_rand(ind_mat)} + {format_rand(ind_labour)} + {format_rand(power)} + {format_rand(maint)} + {format_rand(deprec)} + {format_rand(insurance)}.",
            f"Total is {format_rand(total_foh)}."
        ],
        "misconception_tags": ["overhead_schedule_omission", "depreciation_overhead_exclusion_slip"]
    }


def archetype_27_apportionment_of_shared_costs_floor_area_m2_basis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    total_rent = rng.choice([30000, 40000, 50000, 60000])
    factory_area = 800  # 800 m2
    office_area = 200   # 200 m2
    total_area = factory_area + office_area  # 1000 m2
    factory_rent = int(total_rent * (factory_area / total_area))
    office_rent = total_rent - factory_rent

    question_text = (
        f"{biz} rents a commercial premises comprising **{total_area} m²** for a total monthly rent of **{format_rand(total_rent)}**. "
        f"The factory production workshop occupies **{factory_area} m²**, while the administration sales office occupies **{office_area} m²**.\n\n"
        f"Calculate the portion of rent to be debited to **Factory Overheads** compared to **Administration Costs**."
    )
    correct = (
        f"Factory Overheads = {format_rand(factory_rent)} ({factory_area}/{total_area} = 80%); "
        f"Administration Costs = {format_rand(office_rent)} ({office_area}/{total_area} = 20%)."
    )
    distractors = [
        f"Factory Overheads = {format_rand(int(total_rent / 2))}; Administration = {format_rand(int(total_rent / 2))} (split 50/50 without regard to floor area).",
        f"Factory Overheads = {format_rand(total_rent)}; Administration = R0,00 (allocating 100% of premises rent to the factory).",
        f"Factory Overheads = {format_rand(office_rent)}; Administration = {format_rand(factory_rent)} (inverting the factory and office proportions)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "27_apportionment_of_shared_costs_floor_area_m2_basis",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Manufacturing Cost"),
        "table": {
            "columns": ["Department", "Floor Area (m²)", "Apportionment Ratio", "Allocated Rent Expense"],
            "rows": [
                ["Factory Production Floor", f"{factory_area} m²", f"{factory_area}/{total_area} (80%)", format_rand(factory_rent)],
                ["Administration & Sales Office", f"{office_area} m²", f"{office_area}/{total_area} (20%)", format_rand(office_rent)],
                ["TOTAL PREMISES", f"{total_area} m²", "100%", format_rand(total_rent)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Apportions 80% to Factory Overheads ({format_rand(factory_rent)}) based on floor area ratio", "marks": 1},
            {"criterion": f"Apportions 20% to Administration Costs ({format_rand(office_rent)})", "marks": 1}
        ],
        "hints": [
            f"What fraction of the building does the factory occupy? {factory_area} out of {total_area} m².",
            f"Multiply {format_rand(total_rent)} by {factory_area}/{total_area} for factory rent, and by {office_area}/{total_area} for office rent.",
            f"Factory = {format_rand(factory_rent)}, Office = {format_rand(office_rent)}."
        ],
        "misconception_tags": ["cost_apportionment_error", "arbitrary_split_fallacy"]
    }


def archetype_28_total_cost_of_production_prime_cost_plus_overheads(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prime_cost = rng.choice([120000, 150000, 180000, 220000])
    foh = rng.choice([45000, 60000, 75000, 90000])
    total_prod_cost = prime_cost + foh

    question_text = (
        f"{biz}'s production records for the quarter show **Prime Cost of {format_rand(prime_cost)}** "
        f"and **Factory Overheads of {format_rand(foh)}**.\n\n"
        f"State the statutory formula for **Total Cost of Production (Manufacturing Cost)** and calculate the total cost for {biz}."
    )
    correct = (
        f"Formula: Total Cost of Production = Prime Cost + Factory Overheads; "
        f"Total Cost of Production = {format_rand(prime_cost)} + {format_rand(foh)} = {format_rand(total_prod_cost)}."
    )
    distractors = [
        f"Formula: Total Cost of Production = Prime Cost - Factory Overheads; Cost = {format_rand(prime_cost - foh)}.",
        f"Formula: Total Cost of Production = Prime Cost + Administration Costs; Cost = {format_rand(prime_cost + 30000)}.",
        f"Formula: Total Cost of Production = Factory Overheads × 2; Cost = {format_rand(foh * 2)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "28_total_cost_of_production_prime_cost_plus_overheads",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Manufacturing Cost"),
        "table": {
            "columns": ["Production Cost Tier", "Components", "Amount"],
            "rows": [
                ["Prime Cost", "Direct Materials + Direct Labour", format_rand(prime_cost)],
                ["Factory Overheads", "Indirect Materials + Indirect Labour + Plant Costs", format_rand(foh)],
                ["TOTAL COST OF PRODUCTION", "Prime Cost + Factory Overheads", format_rand(total_prod_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "States formula Total Cost of Production = Prime Cost + Factory Overheads", "marks": 1},
            {"criterion": f"Calculates Total Cost of Production correctly as {format_rand(total_prod_cost)}", "marks": 1}
        ],
        "hints": [
            "Add Prime Cost to Factory Overheads.",
            f"{format_rand(prime_cost)} + {format_rand(foh)} = {format_rand(total_prod_cost)}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["total_production_cost_formula_error", "prime_cost_overheads_confusion"]
    }


def archetype_29_unit_cost_of_production_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    units = rng.choice([500, 800, 1000, 1200, 1500])
    unit_cost = rng.choice([85, 120, 150, 180, 220])
    total_prod_cost = units * unit_cost

    question_text = (
        f"{biz} manufactured **{units:,} completed units of {prod}** during the month at a "
        f"**Total Cost of Production of {format_rand(total_prod_cost)}**.\n\n"
        f"Calculate the **Unit Cost of Production** and state the formula used."
    )
    correct = (
        f"Unit Cost = {format_rand(unit_cost)} per unit (Formula: Total Cost of Production ÷ Number of Units Produced = "
        f"{format_rand(total_prod_cost)} ÷ {units:,} units = {format_rand(unit_cost)} per unit)."
    )
    distractors = [
        f"Unit Cost = {format_rand(unit_cost * 1.5)} per unit (incorrectly adding a 50% profit markup to the cost).",
        f"Unit Cost = {format_rand(total_prod_cost)} (failing to divide by the number of units produced).",
        f"Unit Cost = {format_rand(round(units / total_prod_cost, 2))} per unit (inverting the formula to units ÷ cost)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "29_unit_cost_of_production_calculation",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Finished Goods"),
        "table": {
            "columns": ["Metric", "Value / Formula", "Result"],
            "rows": [
                ["Total Manufacturing Cost", format_rand(total_prod_cost), "Numerator"],
                ["Completed Units Manufactured", f"{units:,} units", "Denominator"],
                ["UNIT COST OF PRODUCTION", f"{format_rand(total_prod_cost)} ÷ {units:,}", f"{format_rand(unit_cost)} per unit"]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Unit Cost = Total Cost of Production ÷ Units Produced", "marks": 1},
            {"criterion": f"Calculates unit cost correctly as {format_rand(unit_cost)} per unit", "marks": 1}
        ],
        "hints": [
            "Divide the total cost of production by the number of completed units made.",
            f"{format_rand(total_prod_cost)} / {units:,} = {format_rand(unit_cost)}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["unit_cost_formula_inversion", "markup_inclusion_trap"]
    }


def archetype_30_reconciling_unit_cost_differences_volume_changes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    tfc = 40000
    vc_per_unit = 60

    u1 = 500
    u2 = 1000

    total1 = tfc + (vc_per_unit * u1)
    unit_cost1 = total1 / u1  # 40000/500 + 60 = 80 + 60 = 140

    total2 = tfc + (vc_per_unit * u2)
    unit_cost2 = total2 / u2  # 40000/1000 + 60 = 40 + 60 = 100

    diff = unit_cost1 - unit_cost2

    question_text = (
        f"{biz} manufactures {prod}. In July, the factory made {u1} units at a unit cost of {format_rand(unit_cost1)}. "
        f"In August, production increased to {u2} units and the unit cost dropped to {format_rand(unit_cost2)}.\n\n"
        f"Why did the **unit cost of production decrease by {format_rand(diff)} per unit** when output increased?"
    )
    correct = (
        f"Fixed overheads (e.g. factory rent and supervisory salaries) remained constant in total and were spread over "
        f"more units (diluting fixed cost from {format_rand(tfc/u1)} to {format_rand(tfc/u2)} per unit), while variable cost per unit remained flat at {format_rand(vc_per_unit)}."
    )
    distractors = [
        "Raw material timber and steel suppliers reduced their wholesale invoice prices by 75% as an unannounced promotional gift.",
        "The factory floor machine operators agreed to work for zero hourly wages during August to help reduce total production costs.",
        "Factory assembly machinery stopped incurring straight-line depreciation once monthly production volume exceeded 750 units."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "30_reconciling_unit_cost_differences_volume_changes",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Fixed Cost Per Unit"),
        "table": {
            "columns": ["Month", "Units Made", "Fixed Cost / Unit", "Variable Cost / Unit", "Total Unit Cost"],
            "rows": [
                ["July (Low Volume)", f"{u1} units", format_rand(tfc/u1), format_rand(vc_per_unit), format_rand(unit_cost1)],
                ["August (High Volume)", f"{u2} units", format_rand(tfc/u2), format_rand(vc_per_unit), format_rand(unit_cost2)],
                ["Variance / Dilution", f"+{u2 - u1} units", f"-{format_rand(diff)} (Dilution)", "R0,00 (Constant)", f"-{format_rand(diff)} per unit"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains fixed cost dilution over higher production volume", "marks": 1},
            {"criterion": f"Notes that variable cost per unit remains constant ({format_rand(vc_per_unit)}) while fixed cost per unit drops", "marks": 1}
        ],
        "hints": [
            "Why does it cost less per unit to produce 1 000 units than 500 units?",
            "Because total fixed costs are spread over twice as many units (economies of scale).",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["unit_cost_variance_misunderstanding", "economies_of_scale_confusion"]
    }


def archetype_31_cost_of_sales_in_manufacturing_units_sold_times_unit_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    units_sold = rng.choice([600, 750, 900, 1100])
    unit_cost = rng.choice([90, 110, 130, 150])
    cos = units_sold * unit_cost

    question_text = (
        f"{biz} produced finished {prod} at a unit cost of **{format_rand(unit_cost)}**. "
        f"During the financial year, **{units_sold:,} units were sold** to customers.\n\n"
        f"Calculate the **Cost of Sales** for the manufacturing business to be recorded in the Income Statement."
    )
    correct = (
        f"{format_rand(cos)} (calculated as: Units Sold {units_sold:,} × Unit Cost of Production {format_rand(unit_cost)} = {format_rand(cos)})."
    )
    distractors = [
        f"{format_rand(int(cos * 1.5))} (multiplying by selling price instead of manufacturing cost).",
        f"{format_rand(cos + 50000)} (incorrectly adding unsold finished goods stock to Cost of Sales).",
        f"{format_rand(unit_cost * 100)} (calculating cost for an arbitrary 100 units)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "31_cost_of_sales_in_manufacturing_units_sold_times_unit_cost",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Cost of Sales"),
        "table": {
            "columns": ["Component", "Value", "Explanation"],
            "rows": [
                ["Units Sold to Customers", f"{units_sold:,} units", "Quantity of finished goods dispatched"],
                ["Unit Cost of Production", format_rand(unit_cost), "Manufacturing cost per completed unit"],
                ["COST OF SALES", format_rand(cos), "Units Sold × Unit Cost (Debited to Cost of Sales)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Cost of Sales = Units Sold × Unit Cost of Production", "marks": 1},
            {"criterion": f"Calculates Cost of Sales correctly as {format_rand(cos)}", "marks": 1}
        ],
        "hints": [
            "Multiply the number of units actually sold by the unit cost of production.",
            f"{units_sold:,} × {format_rand(unit_cost)} = {format_rand(cos)}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["cos_manufacturing_formula_error", "selling_price_in_cos_slip"]
    }


def archetype_32_finished_goods_inventory_valuation_at_unit_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    produced = 1200
    sold = rng.choice([800, 900, 1000])
    closing_units = produced - sold
    unit_cost = rng.choice([80, 100, 120, 140])
    closing_val = closing_units * unit_cost

    question_text = (
        f"{biz} manufactured **{produced:,} units of {prod}** at a unit cost of **{format_rand(unit_cost)}**. "
        f"At year-end, **{sold:,} units have been sold**, and the remaining units are stored in the warehouse.\n\n"
        f"Calculate the **valuation of Closing Inventory of Finished Goods** to be reported on the Balance Sheet."
    )
    correct = (
        f"{format_rand(closing_val)} (calculated as: Unsold Units [{produced:,} - {sold:,} = {closing_units:,} units] × "
        f"Unit Cost {format_rand(unit_cost)} = {format_rand(closing_val)})."
    )
    distractors = [
        f"{format_rand(produced * unit_cost)} (valuing all units produced, ignoring units sold).",
        f"{format_rand(sold * unit_cost)} (confusing Cost of Sales with closing inventory asset).",
        f"{format_rand(int(closing_val * 1.5))} (valuing closing stock at retail selling price including markup)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "32_finished_goods_inventory_valuation_at_unit_cost",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Finished Goods"),
        "table": {
            "columns": ["Inventory Stage", "Physical Units", "Unit Cost", "Total Asset Valuation"],
            "rows": [
                ["Total Units Produced", f"{produced:,} units", format_rand(unit_cost), format_rand(produced * unit_cost)],
                ["Less: Units Sold (Cost of Sales)", f"{sold:,} units", format_rand(unit_cost), format_rand(sold * unit_cost)],
                ["CLOSING FINISHED GOODS STOCK", f"{closing_units:,} units", format_rand(unit_cost), format_rand(closing_val)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates unsold closing units as {closing_units:,} units", "marks": 1},
            {"criterion": f"Multiplies unsold units by unit cost to value inventory at {format_rand(closing_val)}", "marks": 1}
        ],
        "hints": [
            f"How many units are left unsold? {produced:,} produced - {sold:,} sold = {closing_units:,} units.",
            f"Multiply {closing_units:,} unsold units by {format_rand(unit_cost)} unit cost.",
            f"Closing stock value is {format_rand(closing_val)}."
        ],
        "misconception_tags": ["inventory_selling_price_valuation_error", "unsold_units_miscalculation"]
    }


def archetype_33_work_in_process_wip_concept_and_stages_of_completion(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"At the end of the financial month, {biz}'s factory floor contains 200 units of {prod} that have been cut "
        f"and partially stitched, but are not yet completed.\n\n"
        f"What is the accounting term for these incomplete units, and how are they defined?"
    )
    correct = (
        "Work-in-Process (WIP); incomplete units at various stages of completion (1% to 99% finished) "
        "on the factory floor at reporting date, on which direct material, direct labour, and overheads have already been partially incurred."
    )
    distractors = [
        "Finished Goods; all materials issued to the factory floor are automatically treated as 100% completed goods.",
        "Scrap Material; any unit not completed by 17:00 on the last day of the month must be thrown away as rubbish.",
        "Cost of Sales; incomplete items are debited directly to the customer's trade receivable account."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "33_work_in_process_wip_concept_and_stages_of_completion",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Factory Floor"),
        "table": {
            "columns": ["Inventory Category", "Physical State", "Completion Stage", "Location"],
            "rows": [
                ["Raw Materials", "Uncut, unworked materials", "0% Complete", "Raw Materials Storeroom"],
                ["Work-in-Process (WIP)", "Partially cut, machined, or assembled", "1% – 99% Complete", "Factory Assembly Floor"],
                ["Finished Goods", "100% completed and packaged", "100% Complete", "Finished Goods Warehouse"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies incomplete production units as Work-in-Process (WIP)", "marks": 1},
            {"criterion": "Defines WIP as partially completed units (1%–99%) carrying accumulated manufacturing costs", "marks": 1}
        ],
        "hints": [
            "What do you call units that are halfway through the production process?",
            "They are called Work-in-Process (WIP).",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["wip_finished_goods_confusion", "wip_as_scrap_myth"]
    }


def archetype_34_impact_of_wip_opening_plus_costs_minus_closing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    open_wip = rng.choice([15000, 20000, 25000])
    curr_costs = rng.choice([140000, 160000, 180000])
    close_wip = rng.choice([12000, 18000, 22000])
    fin_cost = open_wip + curr_costs - close_wip

    question_text = (
        f"{biz} accounts for work-in-process during the production cycle:\n"
        f"- Work-in-Process at beginning of month: {format_rand(open_wip)}\n"
        f"- Total manufacturing costs incurred during the month: {format_rand(curr_costs)}\n"
        f"- Work-in-Process at end of month: {format_rand(close_wip)}\n\n"
        f"Calculate the **Cost of Production of Finished Goods** completed during the month."
    )
    correct = (
        f"{format_rand(fin_cost)} (calculated as: Opening WIP {format_rand(open_wip)} + Current Costs {format_rand(curr_costs)} - "
        f"Closing WIP {format_rand(close_wip)} = {format_rand(fin_cost)})."
    )
    distractors = [
        f"{format_rand(curr_costs)} (ignoring opening and closing work-in-process adjustments).",
        f"{format_rand(curr_costs - open_wip + close_wip)} (inverting the WIP signs by subtracting opening and adding closing WIP).",
        f"{format_rand(open_wip + curr_costs + close_wip)} (adding both opening and closing WIP together)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "34_impact_of_wip_opening_plus_costs_minus_closing",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Factory Floor"),
        "table": {
            "columns": ["Production Statement Line", "Accounting Formula", "Amount (Rands)"],
            "rows": [
                ["Total Manufacturing Costs Incurred", "Prime Cost + Overheads", format_rand(curr_costs)],
                ["Add: Work-in-Process at Beginning", "Completed during current period", f"+{format_rand(open_wip)}"],
                ["Subtotal", "Total production effort", format_rand(curr_costs + open_wip)],
                ["Less: Work-in-Process at End", "Carried forward to next period", f"-{format_rand(close_wip)}"],
                ["COST OF PRODUCTION OF FINISHED GOODS", "Transferred to Finished Goods stock", format_rand(fin_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "Adds Opening WIP and subtracts Closing WIP from current manufacturing costs", "marks": 1},
            {"criterion": f"Calculates Cost of Finished Goods correctly as {format_rand(fin_cost)}", "marks": 1}
        ],
        "hints": [
            "Formula: Opening WIP + Current Manufacturing Costs - Closing WIP.",
            f"{format_rand(open_wip)} + {format_rand(curr_costs)} - {format_rand(close_wip)} = {format_rand(fin_cost)}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["wip_sign_inversion_error", "wip_omission_slip"]
    }


def archetype_35_setting_selling_price_with_markup_on_production_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    unit_cost = rng.choice([100, 120, 150, 200])
    markup_pct = rng.choice([40, 50, 60, 75])
    profit_unit = int(unit_cost * markup_pct / 100)
    selling_price = unit_cost + profit_unit

    question_text = (
        f"{biz} manufactures {prod} at a unit cost of production of **{format_rand(unit_cost)}**. "
        f"The owner applies a **{markup_pct}% markup on production cost** to establish the wholesale selling price.\n\n"
        f"Calculate the **selling price per unit**."
    )
    correct = (
        f"{format_rand(selling_price)} (calculated as: Unit Cost {format_rand(unit_cost)} + "
        f"{markup_pct}% Profit Markup [{format_rand(unit_cost)} × {markup_pct}% = {format_rand(profit_unit)}] = {format_rand(selling_price)})."
    )
    distractors = [
        f"{format_rand(unit_cost + markup_pct)} (incorrectly adding the percentage number as rands: {format_rand(unit_cost)} + R{markup_pct}).",
        f"{format_rand(unit_cost)} (failing to add any profit margin to the manufacturing cost).",
        f"{format_rand(int(unit_cost / (1 - markup_pct / 100)))} (incorrectly calculating markup on selling price instead of cost)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "35_setting_selling_price_with_markup_on_production_cost",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=400, bep_rand=selling_price * 400),
        "table": {
            "columns": ["Pricing Tier", "Formula / Percentage", "Amount Per Unit"],
            "rows": [
                ["Unit Cost of Production", "100% Base Cost", format_rand(unit_cost)],
                ["Add: Profit Markup", f"{markup_pct}% of Unit Cost", format_rand(profit_unit)],
                ["SELLING PRICE PER UNIT", "Cost + Markup", format_rand(selling_price)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates markup correctly as {format_rand(profit_unit)} ({markup_pct}% of {format_rand(unit_cost)})", "marks": 1},
            {"criterion": f"Adds markup to unit cost to find selling price of {format_rand(selling_price)}", "marks": 1}
        ],
        "hints": [
            f"Calculate {markup_pct}% of {format_rand(unit_cost)}, then add it to {format_rand(unit_cost)}.",
            f"{format_rand(unit_cost)} × {markup_pct / 100} = {format_rand(profit_unit)}.",
            f"{format_rand(unit_cost)} + {format_rand(profit_unit)} = {format_rand(selling_price)}."
        ],
        "misconception_tags": ["percentage_as_rands_trap", "margin_vs_markup_confusion"]
    }


def archetype_36_gross_profit_calculation_sales_minus_cost_of_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    sales_rev = rng.choice([300000, 400000, 500000])
    cos = rng.choice([180000, 240000, 300000])
    gross_profit = sales_rev - cos

    question_text = (
        f"{biz}'s manufacturing income statement records total **Sales Revenue of {format_rand(sales_rev)}** "
        f"and **Cost of Sales of {format_rand(cos)}** for the year.\n\n"
        f"Calculate {biz}'s **Gross Profit** and state the formula used."
    )
    correct = (
        f"{format_rand(gross_profit)} (Formula: Gross Profit = Sales Revenue - Cost of Sales = "
        f"{format_rand(sales_rev)} - {format_rand(cos)} = {format_rand(gross_profit)})."
    )
    distractors = [
        f"{format_rand(sales_rev + cos)} (incorrectly adding Sales Revenue and Cost of Sales together).",
        f"{format_rand(sales_rev)} (treating total sales turnover as gross profit without deducting production cost).",
        f"{format_rand(cos)} (treating cost of sales as profit)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "36_gross_profit_calculation_sales_minus_cost_of_sales",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=500, bep_rand=cos),
        "table": {
            "columns": ["Trading Line Item", "Accounting Formula", "Amount (Rands)"],
            "rows": [
                ["Sales Revenue", "Units Sold × Selling Price", format_rand(sales_rev)],
                ["Less: Cost of Sales", "Units Sold × Production Unit Cost", f"-{format_rand(cos)}"],
                ["GROSS PROFIT", "Sales Revenue - Cost of Sales", format_rand(gross_profit)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Gross Profit = Sales Revenue - Cost of Sales", "marks": 1},
            {"criterion": f"Calculates Gross Profit correctly as {format_rand(gross_profit)}", "marks": 1}
        ],
        "hints": [
            "Subtract Cost of Sales from Sales Revenue.",
            f"{format_rand(sales_rev)} - {format_rand(cos)} = {format_rand(gross_profit)}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["gross_profit_addition_slip", "cos_omission_error"]
    }


def archetype_37_net_profit_calculation_gross_profit_minus_period_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    gross_profit = rng.choice([150000, 200000, 250000])
    admin_costs = rng.choice([35000, 45000, 55000])
    selling_costs = rng.choice([40000, 50000, 60000])
    total_period = admin_costs + selling_costs
    net_profit = gross_profit - total_period

    question_text = (
        f"{biz} earns **Gross Profit of {format_rand(gross_profit)}**. Non-manufacturing commercial expenses include "
        f"**Administration Costs of {format_rand(admin_costs)}** and **Selling & Distribution Costs of {format_rand(selling_costs)}**.\n\n"
        f"Calculate {biz}'s **Net Profit** for the financial year."
    )
    correct = (
        f"{format_rand(net_profit)} (calculated as: Gross Profit {format_rand(gross_profit)} - "
        f"Total Commercial Period Expenses [{format_rand(admin_costs)} + {format_rand(selling_costs)} = {format_rand(total_period)}] = {format_rand(net_profit)})."
    )
    distractors = [
        f"{format_rand(gross_profit + total_period)} (incorrectly adding commercial expenses to gross profit).",
        f"{format_rand(gross_profit - admin_costs)} (omitting selling and distribution expenses).",
        f"{format_rand(total_period)} (treating period expenses as net profit)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "37_net_profit_calculation_gross_profit_minus_period_costs",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=600, bep_rand=gross_profit),
        "table": {
            "columns": ["Income Statement Tier", "Calculation", "Amount (Rands)"],
            "rows": [
                ["Gross Profit", "From Trading Account", format_rand(gross_profit)],
                ["Less: Administration Expenses", "Head office salaries & supplies", f"-{format_rand(admin_costs)}"],
                ["Less: Selling & Distribution Expenses", "Advertising, commissions & delivery", f"-{format_rand(selling_costs)}"],
                ["NET PROFIT FOR THE YEAR", "Gross Profit - Operating Period Expenses", format_rand(net_profit)]
            ]
        },
        "marking_schema": [
            {"criterion": "Deducts Administration and Selling & Distribution expenses from Gross Profit", "marks": 1},
            {"criterion": f"Calculates Net Profit correctly as {format_rand(net_profit)}", "marks": 1}
        ],
        "hints": [
            f"Subtract total operating expenses ({format_rand(admin_costs)} + {format_rand(selling_costs)}) from Gross Profit.",
            f"{format_rand(gross_profit)} - {format_rand(total_period)} = {format_rand(net_profit)}.",
            f"Net profit is {format_rand(net_profit)}."
        ],
        "misconception_tags": ["net_profit_subtraction_slip", "period_cost_omission_error"]
    }


def archetype_38_contribution_margin_per_unit_sp_minus_vc(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    sp = rng.choice([150, 200, 250, 300])
    vc = rng.choice([60, 80, 100, 120])
    cm = sp - vc

    question_text = (
        f"{biz} sells {prod} at **{format_rand(sp)} per unit**. The variable cost to manufacture "
        f"and distribute each unit is **{format_rand(vc)}**.\n\n"
        f"Calculate the **Contribution Margin per unit** and explain what this amount contributes towards."
    )
    correct = (
        f"{format_rand(cm)} per unit (Formula: Selling Price {format_rand(sp)} - Variable Cost {format_rand(vc)} = {format_rand(cm)}); "
        f"each unit sold contributes {format_rand(cm)} towards covering the business's fixed costs and generating net profit."
    )
    distractors = [
        f"{format_rand(sp + vc)} per unit (incorrectly adding selling price and variable cost together).",
        f"{format_rand(vc)} per unit (treating variable cost alone as contribution).",
        f"{format_rand(round(sp / vc, 2))} per unit (dividing selling price by variable cost)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "38_contribution_margin_per_unit_sp_minus_vc",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=500, bep_rand=sp * 500),
        "table": {
            "columns": ["Component", "Formula", "Amount Per Unit"],
            "rows": [
                ["Selling Price Per Unit (SP)", "Wholesale unit price", format_rand(sp)],
                ["Less: Variable Cost Per Unit (VC)", "Materials, direct labour & variable selling", f"-{format_rand(vc)}"],
                ["CONTRIBUTION MARGIN PER UNIT", "SP - VC", format_rand(cm)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Contribution Margin = Selling Price - Variable Cost per unit", "marks": 1},
            {"criterion": f"Calculates Contribution Margin correctly as {format_rand(cm)} per unit and explains fixed cost coverage", "marks": 1}
        ],
        "hints": [
            "Contribution margin per unit = Selling Price - Variable Cost.",
            f"{format_rand(sp)} - {format_rand(vc)} = {format_rand(cm)}.",
            f"Result is {format_rand(cm)} per unit."
        ],
        "misconception_tags": ["contribution_margin_formula_slip", "fixed_cost_in_cm_trap"]
    }


def archetype_39_total_contribution_margin_revenue_minus_variable_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    units = rng.choice([500, 800, 1000, 1200])
    sp = 200
    vc = 80
    cm_unit = sp - vc
    total_rev = units * sp
    total_vc = units * vc
    total_cm = units * cm_unit

    question_text = (
        f"{biz} sold **{units:,} units** during the period. Total sales revenue was **{format_rand(total_rev)}** "
        f"and total variable costs were **{format_rand(total_vc)}**.\n\n"
        f"Calculate the **Total Contribution Margin** for the business."
    )
    correct = (
        f"{format_rand(total_cm)} (calculated as: Total Revenue {format_rand(total_rev)} - Total Variable Costs {format_rand(total_vc)} = "
        f"{format_rand(total_cm)} [or {units:,} units × {format_rand(cm_unit)} CM/unit])."
    )
    distractors = [
        f"{format_rand(total_rev + total_vc)} (adding revenue and variable costs together).",
        f"{format_rand(total_rev)} (failing to subtract variable costs).",
        f"{format_rand(cm_unit)} (stating the per-unit contribution rather than total contribution)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "39_total_contribution_margin_revenue_minus_variable_costs",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=units, bep_rand=total_rev),
        "table": {
            "columns": ["Metric", "Per Unit", "Total ({units:,} Units)"],
            "rows": [
                ["Sales Revenue", format_rand(sp), format_rand(total_rev)],
                ["Less: Variable Costs", format_rand(vc), f"-{format_rand(total_vc)}"],
                ["TOTAL CONTRIBUTION MARGIN", format_rand(cm_unit), format_rand(total_cm)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Total Contribution = Total Revenue - Total Variable Costs", "marks": 1},
            {"criterion": f"Calculates Total Contribution Margin correctly as {format_rand(total_cm)}", "marks": 1}
        ],
        "hints": [
            "Subtract total variable costs from total revenue.",
            f"{format_rand(total_rev)} - {format_rand(total_vc)} = {format_rand(total_cm)}.",
            f"Total contribution is {format_rand(total_cm)}."
        ],
        "misconception_tags": ["total_vs_unit_cm_confusion", "total_cm_addition_slip"]
    }


def archetype_40_break_even_point_conceptual_zero_profit_threshold(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    fc = rng.choice([30000, 40000, 50000, 60000])
    cm_unit = rng.choice([50, 80, 100])
    bep_units = int(fc / cm_unit)

    question_text = (
        f"{biz} incurs **Total Fixed Costs of {format_rand(fc)} per month**. "
        f"Each {prod} generates a **Contribution Margin of {format_rand(cm_unit)}**.\n\n"
        f"Calculate the **Break-Even Point in units**, and explain what happens to profitability at this exact production volume."
    )
    correct = (
        f"{bep_units:,} units (Formula: Fixed Costs ÷ Contribution Margin per unit = {format_rand(fc)} ÷ {format_rand(cm_unit)} = {bep_units:,} units); "
        f"at this volume, Total Revenue exactly equals Total Costs, resulting in ZERO profit and ZERO loss."
    )
    distractors = [
        f"{int(fc * cm_unit):,} units (incorrectly multiplying fixed costs by the contribution margin).",
        f"{int(fc / 2):,} units (dividing fixed costs by 2).",
        f"0 units (incorrectly assuming break-even means producing nothing)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "40_break_even_point_conceptual_zero_profit_threshold",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=bep_units, bep_rand=fc * 2),
        "table": {
            "columns": ["Break-Even Parameter", "Value", "Calculation"],
            "rows": [
                ["Total Fixed Costs", format_rand(fc), "Numerator (To be recovered)"],
                ["Contribution Margin Per Unit", format_rand(cm_unit), "Denominator (Contribution per unit)"],
                ["BREAK-EVEN POINT (UNITS)", f"{bep_units:,} units", f"{format_rand(fc)} ÷ {format_rand(cm_unit)}"]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies formula Break-Even Units = Total Fixed Costs ÷ Contribution Margin per unit", "marks": 1},
            {"criterion": f"Calculates Break-Even Point correctly as {bep_units:,} units and defines zero profit/loss", "marks": 1}
        ],
        "hints": [
            "Divide Total Fixed Costs by Contribution Margin per unit.",
            f"{format_rand(fc)} / {format_rand(cm_unit)} = {bep_units:,} units.",
            "At the break-even point, profit is exactly zero."
        ],
        "misconception_tags": ["bep_formula_multiplication_error", "break_even_definition_error"]
    }


def archetype_41_material_usage_variance_actual_vs_standard_recipe(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    std_meters = 0.75
    actual_meters = 0.90
    units_made = 1000
    std_rate = 30

    std_total_meters = std_meters * units_made      # 750 m
    actual_total_meters = actual_meters * units_made  # 900 m
    excess_meters = actual_total_meters - std_total_meters  # 150 m
    waste_cost = excess_meters * std_rate            # R4 500

    question_text = (
        f"Standard specifications at {biz} state that one {prod} requires **{std_meters}m of fabric at {format_rand(std_rate)}/m**. "
        f"To produce {units_made:,} units, factory artisans actually used **{actual_total_meters:,.0f}m ({actual_meters}m per unit)**.\n\n"
        f"Identify the variance, calculate the financial cost of excess material used, and state the probable operational cause."
    )
    correct = (
        f"Unfavourable Material Usage Variance of {format_rand(waste_cost)} ({excess_meters:,.0f} excess metres × {format_rand(std_rate)}/m); "
        f"caused by careless fabric cutting, inaccurate machine template calibration, or poorly trained cutting staff."
    )
    distractors = [
        f"Favourable variance of {format_rand(waste_cost)} because using more material makes the product stronger.",
        f"Zero variance because material costs are classified as fixed overheads.",
        f"Unfavourable variance of {format_rand(waste_cost * 10)} due to currency exchange depreciation."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "41_material_usage_variance_actual_vs_standard_recipe",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Standard Allowance", "Actual Consumption", "Variance (Metres)", "Financial Cost"],
            "rows": [
                [f"{std_total_meters:,.0f}m ({std_meters}m × {units_made:,})", f"{actual_total_meters:,.0f}m ({actual_meters}m × {units_made:,})", f"+{excess_meters:,.0f}m (Excess)", format_rand(waste_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates excess material consumed as {excess_meters:,.0f}m valued at {format_rand(waste_cost)}", "marks": 1},
            {"criterion": "Identifies unfavourable variance caused by careless cutting or poor calibration", "marks": 1}
        ],
        "hints": [
            f"Standard allowance is {units_made:,} × {std_meters}m = {std_total_meters:,.0f}m. Actual was {actual_total_meters:,.0f}m.",
            f"Excess is {excess_meters:,.0f}m × {format_rand(std_rate)} = {format_rand(waste_cost)}.",
            "This is an unfavourable usage variance due to cutting waste."
        ],
        "misconception_tags": ["favourable_unfavourable_confusion", "usage_variance_arithmetic_error"]
    }


def archetype_42_material_price_variance_actual_vs_standard_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    std_price = 40
    actual_price = 45
    kg_bought = rng.choice([2000, 3000, 4000])
    price_diff = actual_price - std_price
    variance_amt = price_diff * kg_bought

    question_text = (
        f"{biz} budgeted to purchase raw materials at a **standard price of {format_rand(std_price)} per kg**. "
        f"Due to poor supplier negotiation, the purchasing officer bought {kg_bought:,} kg at **{format_rand(actual_price)} per kg**.\n\n"
        f"Calculate the **Material Price Variance** and explain its impact on business profitability."
    )
    correct = (
        f"Unfavourable Material Price Variance of {format_rand(variance_amt)} ({kg_bought:,} kg × {format_rand(price_diff)} extra per kg); "
        f"paying higher prices directly inflates direct material costs, reducing gross and net profit margins."
    )
    distractors = [
        f"Favourable variance of {format_rand(variance_amt)} because higher prices represent superior brand prestige.",
        f"Zero variance because raw material prices are legally fixed by the government.",
        f"Unfavourable variance of {format_rand(variance_amt / 10)} due to VAT rounding."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "42_material_price_variance_actual_vs_standard_price",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Quantity Bought", "Standard Price", "Actual Price Paid", "Price Variance"],
            "rows": [
                [f"{kg_bought:,} kg", f"{format_rand(std_price)}/kg", f"{format_rand(actual_price)}/kg", f"+{format_rand(price_diff)}/kg (Unfavourable)"],
                ["FINANCIAL IMPACT", "-", "-", f"{format_rand(variance_amt)} Unfavourable Variance"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates price variance correctly as {format_rand(variance_amt)} unfavourable", "marks": 1},
            {"criterion": "Explains that paying higher prices inflates production costs and reduces profit", "marks": 1}
        ],
        "hints": [
            f"The business paid {format_rand(price_diff)} more per kg than budgeted.",
            f"Multiply {kg_bought:,} kg by {format_rand(price_diff)} = {format_rand(variance_amt)}.",
            "This is an unfavourable price variance."
        ],
        "misconception_tags": ["price_variance_direction_error", "quantity_multiplier_omission"]
    }


def archetype_43_labour_efficiency_variance_standard_hours_vs_timesheets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    std_hours_per_unit = 2.0
    actual_hours_per_unit = 2.5
    wage_rate = 50
    units_produced = 400

    std_total_hours = std_hours_per_unit * units_produced   # 800h
    actual_total_hours = actual_hours_per_unit * units_produced  # 1000h
    lost_hours = actual_total_hours - std_total_hours       # 200h
    cost_of_inefficiency = lost_hours * wage_rate           # R10 000

    question_text = (
        f"Standard labour time at {biz} is **{std_hours_per_unit} hours per unit of {prod}** at **{format_rand(wage_rate)}/hour**. "
        f"To manufacture {units_produced:,} units, artisans took **{actual_total_hours:,.0f} hours ({actual_hours_per_unit}h per unit)**.\n\n"
        f"Calculate the **Labour Efficiency Variance** and suggest how management can remediate this inefficiency."
    )
    correct = (
        f"Unfavourable Labour Efficiency Variance of {format_rand(cost_of_inefficiency)} ({lost_hours:,.0f} lost hours × {format_rand(wage_rate)}/hour); "
        f"remediated through artisan skills training, workflow reorganization, and closer machine supervision."
    )
    distractors = [
        f"Favourable variance of {format_rand(cost_of_inefficiency)} because workers spent more time on the factory floor.",
        f"Zero variance because factory wages are paid on monthly contracts.",
        f"Unfavourable variance of {format_rand(cost_of_inefficiency * 2)} because all workers must be dismissed."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "43_labour_efficiency_variance_standard_hours_vs_timesheets",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Standard Hours Allowed", "Actual Hours Taken", "Lost Hours", "Cost of Inefficiency"],
            "rows": [
                [f"{std_total_hours:,.0f} hours", f"{actual_total_hours:,.0f} hours", f"+{lost_hours:,.0f} hours (Excess)", format_rand(cost_of_inefficiency)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates {lost_hours:,.0f} excess hours valued at {format_rand(cost_of_inefficiency)}", "marks": 1},
            {"criterion": "Identifies unfavourable efficiency variance and suggests training/supervision remedies", "marks": 1}
        ],
        "hints": [
            f"Standard hours: {units_produced:,} × {std_hours_per_unit} = {std_total_hours:,.0f}h. Actual: {actual_total_hours:,.0f}h.",
            f"Excess hours: {lost_hours:,.0f}h × {format_rand(wage_rate)} = {format_rand(cost_of_inefficiency)}.",
            "This is an unfavourable labour efficiency variance."
        ],
        "misconception_tags": ["labour_efficiency_concept_slip", "favourable_inefficiency_trap"]
    }


def archetype_44_overtime_costs_control_scheduling_vs_production_rush(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    supervisor = ctx["supervisor"]

    question_text = (
        f"{supervisor}, factory supervisor at {biz}, frequently schedules workers for weekend overtime at 1,5x and 2,0x wage rates. "
        f"An internal audit reveals that overtime costs have escalated by 40%.\n\n"
        f"When is overtime cost legitimately justified, and what operational flaw does persistent overtime indicate?"
    )
    correct = (
        "Justified for unexpected emergency customer rush orders or machine breakdown catch-up; "
        "persistent overtime indicates poor production shift scheduling, artificial worker slowdowns during normal hours, or inadequate plant capacity."
    )
    distractors = [
        "Overtime is always desirable because paying higher wage rates maximizes the business's tax deductions.",
        "Overtime should be mandatory every weekend regardless of whether customer orders exist.",
        "Overtime costs are paid directly by the Department of Labour with zero cost to the business."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "44_overtime_costs_control_scheduling_vs_production_rush",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Operational Situation", "Overtime Justification", "Control Safeguard"],
            "rows": [
                ["Unexpected Emergency Order", "Legitimate (profitable rush order premium)", "Prior written approval by factory manager"],
                ["Machine Breakdown Recovery", "Legitimate temporary measure", "Scheduled preventive maintenance"],
                ["Routine Production Backlog", "Unjustified (Inefficiency indicator)", "Reorganize normal shift rosters"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies valid justification (emergency orders, breakdown catch-up)", "marks": 1},
            {"criterion": "Identifies that persistent overtime indicates poor scheduling or artificial slowdowns", "marks": 1}
        ],
        "hints": [
            "Is overtime justified for urgent customer orders with high profit?",
            "Yes, but if overtime happens every single week, it indicates poor planning or worker slowdowns.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["overtime_justification_misunderstanding", "uncontrolled_overtime_fallacy"]
    }


def archetype_45_scrap_wastage_and_spoilage_control_in_fabrication(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"In {biz}'s manufacturing process of {prod}, cutting and machining creates off-cuts, trimmings, and spoiled units.\n\n"
        f"How does cost accounting distinguish between **Normal Loss (unavoidable scrap)** and **Abnormal Loss (avoidable spoilage)**?"
    )
    correct = (
        "Normal loss is unavoidable scrap inherent in the production technology (e.g. corner fabric off-cuts) and its cost is absorbed into good finished units; "
        "Abnormal loss is avoidable waste caused by negligence, operator error, or machine defects, and is written off as an expense in the Income Statement."
    )
    distractors = [
        "Normal loss is written off directly to SARS as a VAT credit, while abnormal loss is sold to retail customers at full showroom price.",
        "Both normal scrap and abnormal spoilage losses are classified as direct materials and added to the finished goods selling price.",
        "There is zero accounting distinction; all damaged raw materials and spoiled units remain capitalized in work-in-process indefinitely."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "45_scrap_wastage_and_spoilage_control_in_fabrication",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Factory Floor"),
        "table": {
            "columns": ["Loss Category", "Operational Cause", "Accounting Treatment"],
            "rows": [
                ["Normal Scrap / Loss", "Inherent in production cutting process", "Absorbed into cost of good completed units"],
                ["Abnormal Spoilage / Loss", "Worker carelessness, machine malfunction", "Written off as an expense/loss in Income Statement"],
                ["Recyclable Off-cuts", "Saleable scrap materials", "Credited against Factory Overheads or Direct Material"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines normal loss as inherent and absorbed into production cost of good units", "marks": 1},
            {"criterion": "Defines abnormal loss as avoidable waste written off to the Income Statement", "marks": 1}
        ],
        "hints": [
            "Are unavoidable trimmings treated the same as units ruined by careless workers?",
            "Unavoidable normal scrap is absorbed into unit cost; abnormal waste from carelessness is written off as a loss.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["normal_vs_abnormal_loss_confusion", "scrap_absorption_error"]
    }


def archetype_46_quality_control_inspections_avoiding_customer_returns(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"{biz} introduces a quality control inspection station at the end of the assembly line for {prod}.\n\n"
        f"What is the commercial and accounting purpose of conducting **quality control inspections** before goods are transferred to the warehouse?"
    )
    correct = (
        "To intercept defective units before delivery to customers, preventing costly warranty returns, "
        "reputation damage, customer loss, and debtors allowances that reduce net sales revenue."
    )
    distractors = [
        "To automatically double the selling price of every inspected item regardless of market demand.",
        "To eliminate the need for the enterprise to register for VAT with SARS.",
        "To enable the factory to stop paying machine operators their regular wages."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "46_quality_control_inspections_avoiding_customer_returns",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Finished Goods"),
        "table": {
            "columns": ["Inspection Point", "Quality Safeguard", "Commercial Protection"],
            "rows": [
                ["Raw Materials Receipt", "Inspect fabric/timber for defects before cutting", "Prevents wasting labor on defective inputs"],
                ["In-Process Assembly", "Verify stitching/welding seam strength", "Prevents building flawed components into final product"],
                ["Finished Goods Final Check", "Examine final finish, dimensions, packaging", "Eliminates customer returns and protects commercial goodwill"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies prevention of customer returns, warranty costs, and reputation damage", "marks": 1},
            {"criterion": "Explains economic value of catching defects before warehouse dispatch", "marks": 1}
        ],
        "hints": [
            "What happens if defective goods are sent to customers?",
            "Customers return goods, demand refunds, and reputation is damaged.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["quality_control_purpose_slip", "returns_cost_unawareness"]
    }


def archetype_47_ethical_sourcing_of_raw_materials_fair_trade_sustainability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    owner = ctx["owner"]

    question_text = (
        f"{owner}, owner of {biz}, evaluates raw material suppliers. A foreign supplier offers fabric at 30% below "
        f"local market price, but the supplier is known to use exploitative child labour and dump toxic dyes into rivers.\n\n"
        f"From an **ethical governance and triple bottom line (People, Planet, Profit)** perspective, how should {owner} respond?"
    )
    correct = (
        "Reject the unethical supplier; businesses have a moral and corporate governance obligation to ensure sustainable, "
        "fair trade sourcing that respects human dignity, complies with labour laws, and protects the environment."
    )
    distractors = [
        "Accept the supplier immediately because minimizing cost of production is the sole moral duty of a business owner.",
        "Buy from the supplier secretly and fabricate false supplier invoices in the accounting books.",
        "Report the supplier to the local municipality to receive a cash whistleblowing reward."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "47_ethical_sourcing_of_raw_materials_fair_trade_sustainability",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Ethical Dimension", "Unethical Practice", "Sustainable Sourcing Standard"],
            "rows": [
                ["People (Social)", "Exploitative child labor, sweatshops", "Fair living wages, safe working conditions, dignity"],
                ["Planet (Environmental)", "Toxic dye river dumping, deforestation", "Eco-friendly dyes, FSC-certified sustainable timber"],
                ["Profit (Governance)", "Short-term predatory price exploitation", "Long-term sustainable stakeholder value creation"]
            ]
        },
        "marking_schema": [
            {"criterion": "Rejects unethical supplier on grounds of human dignity, legal compliance, and environmental protection", "marks": 1},
            {"criterion": "Applies triple bottom line principles (People, Planet, Profit) to procurement", "marks": 1}
        ],
        "hints": [
            "Should a business buy cheap materials from a supplier using child labor and polluting rivers?",
            "No, ethical governance requires rejecting suppliers who violate human rights and environmental laws.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["profit_above_all_fallacy", "ethical_sourcing_irrelevance_myth"]
    }


def archetype_48_workplace_safety_ohsa_in_factory_environments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} operates high-speed cutting blades, industrial sewing machines, and welding equipment in its factory. "
        f"Which of the following demonstrates compliance with the **Occupational Health and Safety Act (OHSA)** in a manufacturing environment?"
    )
    correct = (
        "Providing mandatory Personal Protective Equipment (PPE) like safety goggles and steel-toe boots, "
        "installing emergency stop switches and physical machine guards, and maintaining clear, unblocked fire escape exits."
    )
    distractors = [
        "Requiring workers to buy their own safety gear and locking factory fire exit doors during shifts to prevent theft.",
        "Instructing workers to ignore safety guidelines to speed up production and double their output.",
        "Turning off factory ventilation fans to save electricity costs during the winter months."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "48_workplace_safety_ohsa_in_factory_environments",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Factory Floor"),
        "table": {
            "columns": ["Safety Area", "OHSA Statutory Requirement", "Operational Risk Mitigated"],
            "rows": [
                ["Personal Protection", "Employer-provided PPE (earmuffs, goggles, boots)", "Artisan physical injury and hearing damage"],
                ["Machine Guards", "Interlocking physical guards on cutting blades", "Preventing limb amputations and severe lacerations"],
                ["Emergency Preparedness", "Unblocked fire exits, functional extinguishers, drills", "Preventing catastrophic loss of life in factory fires"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies employer-provided PPE, machine guards, and unblocked fire exits as OHSA compliance", "marks": 1},
            {"criterion": "Rejects illegal practices like locking fire exits or shifting PPE costs to workers", "marks": 1}
        ],
        "hints": [
            "What does OHSA require employers to provide for factory workers?",
            "Employers must provide free PPE, machine safety guards, and unblocked emergency exits.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["ohsa_compliance_confusion", "safety_as_worker_cost_myth"]
    }


def archetype_49_internal_controls_over_raw_materials_storeroom_requisitions(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"{biz} experiences unexplained inventory shrinkage of valuable raw materials used to make {prod}. "
        f"Which internal control measures should management implement to safeguard the **Raw Materials Storeroom**?"
    )
    correct = (
        "Appoint a dedicated storekeeper, keep storerooms locked with keycard access, issue materials only upon receipt "
        "of an authorized Material Requisition Note signed by the supervisor, and record every issue immediately on perpetual bin cards."
    )
    distractors = [
        "Allow all factory workers unrestricted access to the storeroom 24 hours a day so production never stops.",
        "Stop counting raw materials and rely entirely on annual supplier statements.",
        "Store valuable raw materials outside on the open public pavement to save warehouse space."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "49_internal_controls_over_raw_materials_storeroom_requisitions",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Control Procedure", "Mechanism", "Internal Control Objective"],
            "rows": [
                ["Physical Security", "Locked storeroom with restricted keycard access", "Prevents unauthorized entry and pilferage"],
                ["Material Requisition Form", "Formal requisition signed by production supervisor", "Ensures all material issues are authorized for valid production"],
                ["Perpetual Bin Cards", "Bin card updated immediately upon receipt and issue", "Maintains real-time stock balances to detect shrinkage"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies locked storeroom, dedicated storekeeper, and authorized Material Requisition Notes", "marks": 1},
            {"criterion": "Explains perpetual bin card tracking to eliminate raw material shrinkage and theft", "marks": 1}
        ],
        "hints": [
            "How do you stop people from stealing raw materials from a warehouse?",
            "Lock the store, use signed requisition slips, and keep bin cards updated.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["storeroom_control_omission", "open_access_fallacy"]
    }


def archetype_50_comprehensive_cost_accounting_master_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    units_made = 1000
    dm = rng.choice([60000, 75000, 80000])
    dl = rng.choice([40000, 50000, 60000])
    prime_cost = dm + dl

    foh = rng.choice([30000, 40000, 50000])
    total_mfg = prime_cost + foh
    unit_cost = int(total_mfg / units_made)

    units_sold = 800
    cos = units_sold * unit_cost
    selling_price_per_unit = int(unit_cost * 1.5)  # 50% markup
    sales_rev = units_sold * selling_price_per_unit
    gross_profit = sales_rev - cos

    admin_selling = rng.choice([25000, 30000, 35000])
    net_profit = gross_profit - admin_selling

    question_text = (
        f"{biz} manufactured **{units_made:,} units of {prod}** and sold **{units_sold:,} units** during the period. The audited figures show:\n"
        f"- Direct Materials Used: {format_rand(dm)}\n"
        f"- Direct Labour Wages: {format_rand(dl)}\n"
        f"- Factory Overheads Incurred: {format_rand(foh)}\n"
        f"- Wholesale Selling Price per unit: {format_rand(selling_price_per_unit)}\n"
        f"- Commercial Period Expenses (Admin & Selling): {format_rand(admin_selling)}\n\n"
        f"Calculate the **Prime Cost**, the **Unit Cost of Production**, the **Cost of Sales**, and the **Net Profit** for {biz}."
    )
    correct = (
        f"Prime Cost = {format_rand(prime_cost)} ({format_rand(dm)} + {format_rand(dl)});\n"
        f"Unit Cost = {format_rand(unit_cost)} ({format_rand(total_mfg)} ÷ {units_made:,} units);\n"
        f"Cost of Sales = {format_rand(cos)} ({units_sold:,} sold × {format_rand(unit_cost)});\n"
        f"Net Profit = {format_rand(net_profit)} (Gross Profit {format_rand(gross_profit)} - Expenses {format_rand(admin_selling)})."
    )
    distractors = [
        f"Prime Cost = {format_rand(total_mfg)}; Unit Cost = {format_rand(unit_cost * 2)}; Cost of Sales = {format_rand(cos * 2)}; Net Profit = {format_rand(net_profit / 2)}.",
        f"Prime Cost = {format_rand(dm)}; Unit Cost = {format_rand(unit_cost)}; Cost of Sales = {format_rand(sales_rev)}; Net Profit = R0,00.",
        f"Prime Cost = {format_rand(dl)}; Unit Cost = {format_rand(unit_cost * 1.5)}; Cost of Sales = {format_rand(cos)}; Net Profit = {format_rand(gross_profit)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "50_comprehensive_cost_accounting_master_case",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Enterprise Cost"),
        "table": {
            "columns": ["Financial Statement Schedule", "Calculation Formula", "Amount (Rands)"],
            "rows": [
                ["Prime Cost", f"Direct Material ({format_rand(dm)}) + Direct Labour ({format_rand(dl)})", format_rand(prime_cost)],
                ["Total Manufacturing Cost", f"Prime Cost ({format_rand(prime_cost)}) + Overheads ({format_rand(foh)})", format_rand(total_mfg)],
                ["Unit Cost of Production", f"Total Manufacturing ({format_rand(total_mfg)}) ÷ {units_made:,} units", f"{format_rand(unit_cost)}/unit"],
                ["Cost of Sales", f"{units_sold:,} units sold × {format_rand(unit_cost)}", format_rand(cos)],
                ["Sales Revenue", f"{units_sold:,} units × {format_rand(selling_price_per_unit)}", format_rand(sales_rev)],
                ["Gross Profit", f"Sales ({format_rand(sales_rev)}) - Cost of Sales ({format_rand(cos)})", format_rand(gross_profit)],
                ["NET PROFIT", f"Gross Profit ({format_rand(gross_profit)}) - Period Expenses ({format_rand(admin_selling)})", format_rand(net_profit)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates Prime Cost ({format_rand(prime_cost)}) and Unit Cost ({format_rand(unit_cost)}/unit)", "marks": 1},
            {"criterion": f"Calculates Cost of Sales ({format_rand(cos)}) and Net Profit ({format_rand(net_profit)})", "marks": 1}
        ],
        "hints": [
            f"Prime Cost = {format_rand(dm)} + {format_rand(dl)} = {format_rand(prime_cost)}.",
            f"Manufacturing Cost = {format_rand(prime_cost)} + {format_rand(foh)} = {format_rand(total_mfg)}; Unit Cost = {format_rand(unit_cost)}.",
            f"Cost of Sales = {units_sold:,} × {format_rand(unit_cost)} = {format_rand(cos)}; Net Profit = {format_rand(net_profit)}."
        ],
        "misconception_tags": ["comprehensive_costing_omission", "master_cost_reconciliation_slip"]
    }

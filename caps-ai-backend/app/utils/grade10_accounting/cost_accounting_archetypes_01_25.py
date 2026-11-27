"""Grade 10 Accounting: Cost Accounting (Introductory Manufacturing Concepts).
Archetypes 01 to 25.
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


def archetype_01_types_of_enterprises_trading_service_manufacturing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"{biz} converts raw materials into finished {prod} in an industrial workshop. "
        f"In introductory accounting, businesses are classified into three operational categories.\n\n"
        f"Which statement correctly differentiates between a **Trading enterprise**, a **Service enterprise**, and a **Manufacturing enterprise**?"
    )
    correct = (
        "A Trading enterprise purchases finished goods to resell at a profit without altering them; "
        "a Service enterprise sells skills and professional labor rather than physical products; "
        "and a Manufacturing enterprise converts raw materials into completed finished goods through production."
    )
    distractors = [
        "A Manufacturing enterprise resells finished imported clothing, while a Trading enterprise operates only as a commercial bank.",
        "A Service enterprise converts physical timber into furniture, while a Trading enterprise manufactures raw steel.",
        "All three enterprise types purchase raw materials and pay direct factory wages to assemble goods."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "01_types_of_enterprises_trading_service_manufacturing",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Enterprise Type", "Core Activity", "Nature of Inventory Held"],
            "rows": [
                ["Trading Enterprise", "Buys and resells completed stock at a markup", "Trading Stock (finished goods only)"],
                ["Service Enterprise", "Provides specialized skills, expertise, or labor", "No physical stock held for resale (consumables only)"],
                ["Manufacturing Enterprise", "Converts raw materials into finished products", "Raw Materials, Work-in-Process (WIP), Finished Goods"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies Trading (reselling finished goods) and Service (rendering skills)", "marks": 1},
            {"criterion": "Defines Manufacturing as converting raw materials into completed products", "marks": 1}
        ],
        "hints": [
            "Which business type takes raw materials and physically manufactures finished goods?",
            "Trading resells finished stock; Service provides skills; Manufacturing produces goods.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["trading_vs_manufacturing_confusion", "service_enterprise_inventory_myth"]
    }


def archetype_02_concept_of_cost_monetary_sacrifice(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"During an accounting management workshop at {biz}, the financial manager discusses cost control. "
        f"Which statement correctly defines the fundamental accounting concept of **Cost** in manufacturing?"
    )
    correct = (
        "Cost is the monetary value of economic resources surrendered, sacrificed, or consumed "
        "to produce a specific product, perform a production process, or deliver a commercial service."
    )
    distractors = [
        "Cost is the retail price charged to customers after adding the profit markup.",
        "Cost represents only the statutory VAT remitted to the South African Revenue Service (SARS).",
        "Cost is the net cash balance remaining in the commercial bank current account at month-end."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "02_concept_of_cost_monetary_sacrifice",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Enterprise Cost"),
        "table": {
            "columns": ["Term", "Accounting Meaning", "Primary Focus in Manufacturing"],
            "rows": [
                ["Cost", "Monetary value of resources consumed to produce goods", "Determining product manufacturing valuation"],
                ["Selling Price", "Cost plus profit markup quoted to customers", "Generating operating sales revenue"],
                ["Expense (Period Cost)", "Expired costs written off to income statement", "Operating head office administration and sales"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines cost as monetary value of resources sacrificed to manufacture goods", "marks": 1},
            {"criterion": "Distinguishes cost from selling price and revenue", "marks": 1}
        ],
        "hints": [
            "Is cost what the customer pays, or what the business spends to make the item?",
            "Cost is the monetary sacrifice of resources consumed to make the product.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["cost_vs_price_confusion", "cost_as_cash_myth"]
    }


def archetype_03_direct_vs_indirect_cost_traceability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"In {biz}'s factory, costs are categorized based on their traceability to each {prod} produced.\n\n"
        f"What is the fundamental accounting distinction between **Direct costs** and **Indirect costs**?"
    )
    correct = (
        "Direct costs can be physically, conveniently, and specifically traced directly to a specific unit of finished product; "
        "Indirect costs cannot be specifically or conveniently traced to individual units and are treated as factory overheads."
    )
    distractors = [
        "Direct costs are paid in cash, while indirect costs are paid exclusively by electronic funds transfer (EFT).",
        "Direct costs are incurred by the head office, while indirect costs are incurred on the factory production line.",
        "Direct costs never change, while indirect costs change every single day."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "03_direct_vs_indirect_cost_traceability",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Classification", "Traceability Criterion", "Factory Examples"],
            "rows": [
                ["Direct Costs", "Physically and economically traceable to each unit", "Fabric for blazers, timber for desks, machinist wages"],
                ["Indirect Costs", "Common shared costs; cannot be economically traced per unit", "Factory rent, supervisor salary, machine oil, cleaning rags"],
                ["Non-Manufacturing", "Incurred outside production facility", "Office audit fees, advertising billboards, delivery fuel"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines direct costs as specifically and conveniently traceable to individual products", "marks": 1},
            {"criterion": "Defines indirect costs as common overheads not economically traceable per unit", "marks": 1}
        ],
        "hints": [
            "Can you tell exactly how much fabric went into one blazer? What about factory rent?",
            "Fabric is directly traceable; factory rent is shared and indirect.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["traceability_confusion", "direct_vs_indirect_payment_myth"]
    }


def archetype_04_direct_material_definition_and_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    d_mat = ctx["direct_material"]
    ind_mat = ctx["indirect_material"]

    question_text = (
        f"{biz} manufactures {prod}. The production manager purchases various inventory items including "
        f"{d_mat}, {ind_mat}, and office paper.\n\n"
        f"Which item represents **Direct Material**, and what is its accounting definition?"
    )
    correct = (
        f"{d_mat.capitalize()}; direct materials are raw materials and primary components that form a major physical "
        f"part of the completed finished product and whose cost can be easily and directly traced to each finished unit."
    )
    distractors = [
        f"{ind_mat.capitalize()}; direct materials are minor consumables used in small quantities like cleaning cloths.",
        "Office printing paper; direct materials refer to all stationery used by administrative accountants.",
        "Factory light bulbs; direct materials are electrical components used to illuminate the factory floor."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "04_direct_material_definition_and_examples",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Manufactured Product", "Direct Material (Raw Material)", "Indirect Material (Consumable)"],
            "rows": [
                ["School blazers", "Poly-viscose blazer fabric", "Sewing thread, machine oil"],
                ["Pine study desks", "Solid pine timber planks", "Wood glue, sandpaper, screws"],
                ["Leather work boots", "Tanned cattle hide leather", "Shoe polish, stitching thread"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies {d_mat} as the direct material for {prod}", "marks": 1},
            {"criterion": "Defines direct material as raw materials forming a major physical part of finished goods", "marks": 1}
        ],
        "hints": [
            "What is the main physical raw material that makes up the finished item?",
            f"For {prod}, the primary physical material is {d_mat}.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["indirect_material_conflation", "raw_material_identification_error"]
    }


def archetype_05_indirect_material_consumables_definition_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    ind_mat = ctx["indirect_material"]

    question_text = (
        f"In {biz}'s production of {prod}, the factory storekeeper issues {ind_mat} and cleaning solvents to artisans.\n\n"
        f"What is the accounting definition of **Indirect Material (consumables)**, and how is it classified in the financial records?"
    )
    correct = (
        "Indirect materials are materials used in production in small or incidental quantities that do not form a major physical "
        "part of the product or cannot be economically traced per unit; they are classified as Factory Overheads."
    )
    distractors = [
        "Indirect materials are the primary raw materials forming 90% of the finished product's weight and physical mass.",
        "Indirect materials are administrative office stationery expenses debited directly to the Capital account.",
        "Indirect materials are goods purchased solely for resale to retail customers without any manufacturing."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "05_indirect_material_consumables_definition_examples",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Factory Floor"),
        "table": {
            "columns": ["Material Category", "Characteristics", "Accounting Treatment"],
            "rows": [
                ["Direct Material", "Major physical component; traceable per unit", "Debited to Prime Cost"],
                ["Indirect Material", "Minor consumables (glue, thread, cleaning rags)", "Debited to Factory Overheads"],
                ["Office Supplies", "Non-production office consumables", "Debited to Administration Costs"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines indirect materials as consumables not easily or economically traced per unit", "marks": 1},
            {"criterion": "Classifies indirect materials under Factory Overheads", "marks": 1}
        ],
        "hints": [
            "Are small items like glue, thread, and cleaning solvents direct materials or factory overheads?",
            "They are indirect materials grouped under Factory Overheads.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["consumables_direct_cost_slip", "overhead_classification_error"]
    }


def archetype_06_direct_labour_artisans_wages_definition_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    artisan = ctx["artisan"]

    question_text = (
        f"{artisan} works on {biz}'s production line operating heavy machinery and assembling {prod}.\n\n"
        f"How is {artisan}'s remuneration classified in cost accounting, and what defines **Direct Labour**?"
    )
    correct = (
        "Direct Labour; direct labour comprises wages paid to production workers and artisans who physically touch, "
        "machine, cut, fabricate, or assemble the raw materials into completed finished goods."
    )
    distractors = [
        "Indirect Labour; direct labour applies only to the factory security guard and cleaner.",
        "Administration Expense; all wages and salaries across the enterprise are classified under head office administration.",
        "Selling Cost; machine operators are treated as commercial sales representatives."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "06_direct_labour_artisans_wages_definition_examples",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Factory Worker", "Physical Activity", "Labour Classification"],
            "rows": [
                ["Machinists / Cutters", "Operating fabric cutters and sewing machines", "Direct Labour (Prime Cost)"],
                ["Welders / Assemblers", "Welding steel tubing and assembling gates", "Direct Labour (Prime Cost)"],
                ["Factory Supervisor", "Overseeing shift safety and workflow", "Indirect Labour (Factory Overhead)"],
                ["Plant Cleaner", "Sweeping factory floor and clearing wood shavings", "Indirect Labour (Factory Overhead)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies hands-on machine operators and assemblers as Direct Labour", "marks": 1},
            {"criterion": "Defines direct labour as workers physically converting raw materials into finished goods", "marks": 1}
        ],
        "hints": [
            "Does the worker physically transform raw materials into the finished item?",
            "Yes, hands-on workers who assemble or cut materials are Direct Labour.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["direct_labour_scope_confusion", "supervisor_direct_wage_myth"]
    }


def archetype_07_indirect_labour_supervisors_cleaners_definition_examples(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    supervisor = ctx["supervisor"]

    question_text = (
        f"{supervisor} is employed as the factory floor supervisor at {biz}, responsible for monitoring worker attendance, "
        f"scheduling shifts, and enforcing safety standards, but does NOT physically work on the product.\n\n"
        f"How is {supervisor}'s salary classified in cost accounting, and what is the rule for **Indirect Labour**?"
    )
    correct = (
        "Indirect Labour (Factory Overhead); indirect labour comprises remuneration paid to factory personnel who support, "
        "supervise, clean, or maintain the factory plant, but do not directly handle or assemble the physical product."
    )
    distractors = [
        "Direct Labour; all employees working within the physical factory perimeter are classified as direct labour.",
        "Selling Expense; factory supervisors are classified under commercial marketing and advertising.",
        "Direct Material; supervisory salaries are capitalized as physical raw materials."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "07_indirect_labour_supervisors_cleaners_definition_examples",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Manufacturing Cost"),
        "table": {
            "columns": ["Role", "Primary Responsibilities", "Cost Category"],
            "rows": [
                ["Factory Production Supervisor", "Production scheduling, quality oversight", "Indirect Labour (Factory Overhead)"],
                ["Factory Plant Cleaner", "Clearing production debris, floor sanitation", "Indirect Labour (Factory Overhead)"],
                ["Maintenance Technician", "Servicing and repairing factory machinery", "Indirect Labour (Factory Overhead)"],
                ["Factory Security Officer", "Guarding raw materials gate and factory plant", "Indirect Labour (Factory Overhead)"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies supervisory, maintenance, and cleaning personnel as Indirect Labour", "marks": 1},
            {"criterion": "Notes that Indirect Labour forms part of Factory Overheads", "marks": 1}
        ],
        "hints": [
            "Does the supervisor physically cut and assemble the product by hand?",
            "No, supervisory and maintenance roles are Indirect Labour and form part of Factory Overheads.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["supervisor_direct_labour_trap", "factory_perimeter_fallacy"]
    }


def archetype_08_factory_overheads_definition_and_components(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} incurs various costs in operating its production plant. "
        f"Which of the following schedules consists exclusively of items classified as **Factory Overheads**?"
    )
    correct = (
        "Factory rent, factory water and electricity, indirect materials (thread/glue), factory supervisor salary, "
        "wages of factory cleaners, depreciation on factory plant machinery, and factory building insurance."
    )
    distractors = [
        "Direct fabric material, machine operators' direct wages, head office audit fees, and sales representative commissions.",
        "Chief executive officer's salary, head office stationery, advertising billboards, and delivery truck driver wages.",
        "Dividends paid to owners, income tax paid to SARS, and private vehicle drawings by the owner."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "08_factory_overheads_definition_and_components",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Manufacturing Cost"),
        "table": {
            "columns": ["Cost Component", "Classification", "General Ledger Account"],
            "rows": [
                ["Factory Rent & Power", "Indirect operating cost", "Factory Overheads Control"],
                ["Factory Maintenance & Insurance", "Indirect asset upkeep", "Factory Overheads Control"],
                ["Indirect Materials & Cleaners", "Indirect consumables and support labor", "Factory Overheads Control"],
                ["Depreciation on Factory Equipment", "Non-cash asset wear and tear", "Factory Overheads Control"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies indirect factory costs (rent, power, indirect labour, depreciation) as Factory Overheads", "marks": 1},
            {"criterion": "Excludes direct materials, direct wages, and commercial period expenses", "marks": 1}
        ],
        "hints": [
            "Factory overheads include all indirect costs incurred INSIDE the factory workshop.",
            "They include factory rent, power, supervisor salaries, machine depreciation, and consumables.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["foh_scope_confusion", "period_cost_in_foh_slip"]
    }


def archetype_09_non_manufacturing_period_costs_admin_selling_distribution(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"{biz} incurs expenses for advertising in regional newspapers, delivery fuel for customer transport, "
        f"and office bookkeeper salaries. How are these costs classified in cost accounting?"
    )
    correct = (
        "Non-manufacturing costs (Period Costs); subdivided into Administration Costs (office management and accounting) "
        "and Selling & Distribution Costs (advertising, sales commissions, delivery logistics to customers)."
    )
    distractors = [
        "Factory Overheads; all costs incurred by a manufacturing enterprise are treated as factory overheads.",
        "Direct Material Costs; commercial advertising costs are treated as raw material inputs.",
        "Prime Costs; delivery fuel and office bookkeeper wages are added directly to the primary cost of production."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "09_non_manufacturing_period_costs_admin_selling_distribution",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Total Enterprise Cost"),
        "table": {
            "columns": ["Cost Item", "Functional Classification", "Financial Statement Presentation"],
            "rows": [
                ["Office bookkeeper salary", "Administration Cost", "Operating Expense in Income Statement"],
                ["Advertising & social media ads", "Selling & Distribution Cost", "Operating Expense in Income Statement"],
                ["Delivery van petrol & driver wages", "Selling & Distribution Cost", "Operating Expense in Income Statement"],
                ["Head office telephone & stationery", "Administration Cost", "Operating Expense in Income Statement"]
            ]
        },
        "marking_schema": [
            {"criterion": "Classifies non-factory expenses as Period Costs (Administration and Selling & Distribution)", "marks": 1},
            {"criterion": "Explains that period costs are written off against profit in the period incurred", "marks": 1}
        ],
        "hints": [
            "Are office bookkeeper salaries and delivery vehicle fuel incurred inside the factory workshop?",
            "No, they are commercial period costs: Administration and Selling & Distribution.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["period_vs_product_cost_confusion", "delivery_cost_factory_trap"]
    }


def archetype_10_product_costs_inventoriable_vs_period_costs_distinction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"The head accountant at {biz} is preparing year-end financial statements. "
        f"Why is it essential to distinguish between **Product costs (inventoriable costs)** and **Period costs**?"
    )
    correct = (
        "Product costs (Direct Material, Direct Labour, Factory Overheads) attach to inventory and remain as assets "
        "on the Balance Sheet until goods are sold; Period costs (Admin, Selling) are expensed immediately in the Income Statement of that year."
    )
    distractors = [
        "Product costs are expensed immediately, while period costs are capitalized as fixed property assets for 50 years.",
        "Product costs are paid to SARS, while period costs are paid exclusively to commercial banks.",
        "There is zero financial difference; both are subtracted directly from owner's capital on 1 January."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "10_product_costs_inventoriable_vs_period_costs_distinction",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Finished Goods"),
        "table": {
            "columns": ["Cost Category", "Includes", "Financial Accounting Treatment"],
            "rows": [
                ["Product Costs (Inventoriable)", "Direct Material, Direct Labour, Factory Overheads", "Capitalized into inventory on Balance Sheet; expensed as Cost of Sales only when sold"],
                ["Period Costs (Non-inventoriable)", "Administration Costs, Selling & Distribution Costs", "Expensed immediately in the Income Statement of the current financial year"]
            ]
        },
        "marking_schema": [
            {"criterion": "Explains that product costs attach to inventory on Balance Sheet until sold", "marks": 1},
            {"criterion": "Explains that period costs are expensed in the Income Statement in the year incurred", "marks": 1}
        ],
        "hints": [
            "If unsold goods remain in the warehouse at year-end, what happens to the manufacturing costs incurred to make them?",
            "They remain on the Balance Sheet as inventory assets (product costs); period costs are expensed immediately.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["inventoriable_cost_misunderstanding", "period_cost_capitalization_error"]
    }


def archetype_11_fixed_costs_definition_and_total_behaviour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    rent_amt = rng.choice([15000, 20000, 25000, 30000])

    question_text = (
        f"{biz} pays **{format_rand(rent_amt)} monthly rent** for its manufacturing plant. "
        f"In June, production increases from 500 units to 1 000 units.\n\n"
        f"What will happen to the **total factory rent cost** in June, and what does this illustrate about **Fixed Costs**?"
    )
    correct = (
        f"The total factory rent will remain unchanged at {format_rand(rent_amt)}; "
        f"fixed costs remain constant in total regardless of changes in production volume within the relevant range."
    )
    distractors = [
        f"Total factory rent will double to {format_rand(rent_amt * 2)} because production doubled.",
        f"Total factory rent will decrease to {format_rand(int(rent_amt / 2))} as a reward for higher productivity.",
        f"Total factory rent will drop to R0,00 because landlords are prohibited from charging rent at high volumes."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "11_fixed_costs_definition_and_total_behaviour",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Total Fixed Cost"),
        "table": {
            "columns": ["Production Volume (Units)", "Total Factory Rent (Fixed)", "Fixed Cost Per Unit"],
            "rows": [
                ["500 units", format_rand(rent_amt), format_rand(rent_amt / 500)],
                ["750 units", format_rand(rent_amt), format_rand(rent_amt / 750)],
                ["1 000 units", format_rand(rent_amt), format_rand(rent_amt / 1000)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies that total rent remains constant at {format_rand(rent_amt)}", "marks": 1},
            {"criterion": "Explains fixed cost behavior: total amount does not change with production volume", "marks": 1}
        ],
        "hints": [
            "Does the landlord increase your building rent if you manufacture more units in the month?",
            "No, rent is a fixed cost and stays the same in total regardless of output.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["fixed_cost_scaling_fallacy", "total_rent_fluctuation_myth"]
    }


def archetype_12_fixed_cost_per_unit_dilution_economies_of_scale(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    tfc = rng.choice([24000, 36000, 48000, 60000])
    vol1 = 500
    vol2 = 1000
    fc_per_unit1 = round(tfc / vol1, 2)
    fc_per_unit2 = round(tfc / vol2, 2)

    question_text = (
        f"{biz} incurs total fixed manufacturing overheads of **{format_rand(tfc)} per month**.\n\n"
        f"Calculate the **fixed cost per unit** when producing 500 units compared to 1 000 units, "
        f"and explain the economic significance of this change."
    )
    correct = (
        f"At 500 units: {format_rand(fc_per_unit1)} per unit; at 1 000 units: {format_rand(fc_per_unit2)} per unit. "
        f"Fixed cost per unit decreases as production increases because fixed overheads are spread (diluted) over more units (economies of scale)."
    )
    distractors = [
        f"At 500 units: {format_rand(fc_per_unit2)}; at 1 000 units: {format_rand(fc_per_unit1)}; fixed cost per unit increases as volume rises.",
        f"Fixed cost per unit remains constant at {format_rand(tfc)} regardless of volume produced.",
        f"At 500 units: R50,00; at 1 000 units: R100,00; fixed cost per unit doubles when volume doubles."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "12_fixed_cost_per_unit_dilution_economies_of_scale",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Fixed Cost Per Unit"),
        "table": {
            "columns": ["Output Level", "Total Fixed Costs", "Calculation", "Fixed Cost Per Unit"],
            "rows": [
                ["500 units", format_rand(tfc), f"{format_rand(tfc)} ÷ 500", format_rand(fc_per_unit1)],
                ["1 000 units", format_rand(tfc), f"{format_rand(tfc)} ÷ 1 000", format_rand(fc_per_unit2)],
                ["Economies of Scale", "Constant in Total", "Overhead Dilution", f"Reduces by {format_rand(fc_per_unit1 - fc_per_unit2)}/unit"]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates fixed cost per unit at 500 units ({format_rand(fc_per_unit1)}) and 1 000 units ({format_rand(fc_per_unit2)})", "marks": 1},
            {"criterion": "Explains fixed cost dilution / economies of scale as volume expands", "marks": 1}
        ],
        "hints": [
            "Divide total fixed cost by the number of units produced.",
            f"{format_rand(tfc)} / 500 = {format_rand(fc_per_unit1)}; {format_rand(tfc)} / 1 000 = {format_rand(fc_per_unit2)}.",
            "Fixed cost per unit decreases as production increases."
        ],
        "misconception_tags": ["fixed_cost_per_unit_constant_myth", "economies_of_scale_misunderstanding"]
    }


def archetype_13_variable_costs_definition_and_total_behaviour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    vc_per_unit = rng.choice([25, 40, 50, 60, 80])
    vol1 = 200
    vol2 = 600
    tvc1 = vc_per_unit * vol1
    tvc2 = vc_per_unit * vol2

    question_text = (
        f"{biz} incurs variable manufacturing costs of **{format_rand(vc_per_unit)} per unit**.\n\n"
        f"What is the **total variable cost** when producing 200 units compared to 600 units, "
        f"and how does **Total Variable Cost** behave as production increases?"
    )
    correct = (
        f"At 200 units: {format_rand(tvc1)}; at 600 units: {format_rand(tvc2)}. "
        f"Total variable costs change in direct, linear proportion to changes in production volume (tripling output triples total variable cost)."
    )
    distractors = [
        f"At 200 units: {format_rand(tvc2)}; at 600 units: {format_rand(tvc1)}; total variable costs decrease as output expands.",
        f"Total variable costs remain constant at {format_rand(vc_per_unit)} regardless of the number of units produced.",
        f"At 200 units: {format_rand(tvc1)}; at 600 units: {format_rand(tvc1)}; variable costs do not respond to volume."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "13_variable_costs_definition_and_total_behaviour",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Total Variable Cost"),
        "table": {
            "columns": ["Output Level", "Variable Cost Per Unit", "Calculation", "Total Variable Cost"],
            "rows": [
                ["200 units", format_rand(vc_per_unit), f"200 × {format_rand(vc_per_unit)}", format_rand(tvc1)],
                ["400 units", format_rand(vc_per_unit), f"400 × {format_rand(vc_per_unit)}", format_rand(vc_per_unit * 400)],
                ["600 units", format_rand(vc_per_unit), f"600 × {format_rand(vc_per_unit)}", format_rand(tvc2)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total variable cost correctly at 200 units ({format_rand(tvc1)}) and 600 units ({format_rand(tvc2)})", "marks": 1},
            {"criterion": "Identifies that total variable costs increase in direct proportion to production volume", "marks": 1}
        ],
        "hints": [
            "Multiply units produced by the variable cost per unit.",
            f"200 × {format_rand(vc_per_unit)} = {format_rand(tvc1)}; 600 × {format_rand(vc_per_unit)} = {format_rand(tvc2)}.",
            "Total variable cost changes directly in proportion to output."
        ],
        "misconception_tags": ["variable_cost_total_constancy_error", "linear_cost_misunderstanding"]
    }


def archetype_14_variable_cost_per_unit_constant_nature(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]
    mat_cost = rng.choice([35, 45, 55, 65, 75])

    question_text = (
        f"In {biz}'s workshop, each {prod} requires raw material costing **{format_rand(mat_cost)}**.\n\n"
        f"If the factory increases production from 100 units to 500 units, what will happen to the "
        f"**raw material cost per unit**, and why?"
    )
    correct = (
        f"The raw material cost per unit will remain constant at {format_rand(mat_cost)} per unit; "
        f"variable cost per unit remains constant because each individual unit requires the same quantity and rate of raw material."
    )
    distractors = [
        f"The raw material cost per unit will decrease to {format_rand(mat_cost / 5)} because fixed factory overheads are diluted across 500 units.",
        f"The raw material cost per unit will multiply fivefold to {format_rand(mat_cost * 5)} due to mandatory factory overtime wage penalties.",
        "The raw material cost per unit drops to R0,00 once total monthly factory production surpasses 250 units."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "14_variable_cost_per_unit_constant_nature",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Variable Cost Per Unit"),
        "table": {
            "columns": ["Units Produced", "Material Per Unit (Constant)", "Total Material Cost (Variable)"],
            "rows": [
                ["100 units", format_rand(mat_cost), format_rand(mat_cost * 100)],
                ["250 units", format_rand(mat_cost), format_rand(mat_cost * 250)],
                ["500 units", format_rand(mat_cost), format_rand(mat_cost * 500)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Identifies that variable cost per unit remains constant at {format_rand(mat_cost)}", "marks": 1},
            {"criterion": "Explains that each physical unit requires an identical amount of raw material", "marks": 1}
        ],
        "hints": [
            "Does making more blazers change the amount of fabric needed to tailor one blazer?",
            "No, each blazer still needs the exact same amount of fabric, so cost per unit is constant.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["variable_cost_per_unit_dilution_trap", "per_unit_behavior_confusion"]
    }


def archetype_15_semi_variable_mixed_costs_separation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    fixed_base = rng.choice([2000, 3000, 4000, 5000])
    var_rate = rng.choice([2, 3, 4, 5])
    units = rng.choice([500, 800, 1000, 1200])
    total_bill = fixed_base + (var_rate * units)

    question_text = (
        f"{biz}'s factory electricity account includes a **fixed monthly municipal availability charge of {format_rand(fixed_base)}** "
        f"plus a variable charge of **{format_rand(var_rate)} per unit of finished product manufactured**.\n\n"
        f"Calculate the **total electricity cost** for a month in which {units:,} units are produced, "
        f"and classify this type of cost."
    )
    correct = (
        f"Total Electricity = {format_rand(total_bill)} (Fixed base {format_rand(fixed_base)} + Variable {format_rand(var_rate * units)}); "
        f"this is a **Semi-variable (Mixed) Cost** containing both fixed and variable components."
    )
    distractors = [
        f"Total Electricity = {format_rand(var_rate * units)} (omitting the fixed availability charge); Classified as Pure Variable Cost.",
        f"Total Electricity = {format_rand(fixed_base)} (omitting the production usage tariff); Classified as Pure Fixed Cost.",
        f"Total Electricity = {format_rand((fixed_base + var_rate) * units)} (incorrectly multiplying the fixed base by units)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "15_semi_variable_mixed_costs_separation",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=units, bep_rand=total_bill),
        "table": {
            "columns": ["Cost Element", "Nature", "Calculation", "Amount"],
            "rows": [
                ["Municipal Base Availability Charge", "Fixed Component", "Constant every month", format_rand(fixed_base)],
                ["Machine Energy Usage Tariff", "Variable Component", f"{units:,} units × {format_rand(var_rate)}", format_rand(var_rate * units)],
                ["TOTAL MONTHLY UTILITY", "Semi-Variable (Mixed)", f"{format_rand(fixed_base)} + {format_rand(var_rate * units)}", format_rand(total_bill)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates total mixed utility cost correctly as {format_rand(total_bill)}", "marks": 1},
            {"criterion": "Classifies the cost as Semi-Variable (Mixed) with fixed baseline and variable usage", "marks": 1}
        ],
        "hints": [
            "Add the fixed municipal availability fee to the variable machine usage cost.",
            f"{format_rand(fixed_base)} + ({units:,} × {format_rand(var_rate)}) = {format_rand(total_bill)}.",
            "Costs with both fixed and variable elements are called semi-variable or mixed costs."
        ],
        "misconception_tags": ["mixed_cost_omission_error", "semi_variable_concept_slip"]
    }


def archetype_16_cost_classification_schedule_fixed_vs_variable_drill(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    question_text = (
        f"The bookkeeper at {biz} compiles a list of monthly manufacturing costs incurred while producing {prod}. "
        f"Which table correctly classifies all items into **Fixed Costs** versus **Variable Costs**?"
    )
    correct = (
        "Fixed Costs: Factory rent, factory building insurance, supervisor monthly salary, machinery depreciation; "
        "Variable Costs: Raw material fabric, machine operator piecework wages, product packaging boxes, production electricity."
    )
    distractors = [
        "Fixed Costs: Raw material fabric, direct wages, packaging boxes; Variable Costs: Factory rent, building insurance.",
        "Fixed Costs: All cash payments in CPJ; Variable Costs: All credit purchases in CJ.",
        "Fixed Costs: Office bookkeeper salary only; Variable Costs: All other costs of the entire enterprise."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "16_cost_classification_schedule_fixed_vs_variable_drill",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "All"),
        "table": {
            "columns": ["Cost Item", "Classification", "Behavior Pattern"],
            "rows": [
                ["Factory Building Rent", "Fixed Cost", "Remains constant in total regardless of output"],
                ["Raw Materials Included in Product", "Variable Cost", "Increases in direct proportion to units produced"],
                ["Machine Operators' Direct Wages", "Variable Cost", "Fluctuates with production hours and output"],
                ["Plant Machinery Insurance", "Fixed Cost", "Paid as constant annual premium"],
                ["Packaging Boxes per Product", "Variable Cost", "Every unit sold requires one packaging box"]
            ]
        },
        "marking_schema": [
            {"criterion": "Correctly classifies factory rent, insurance, supervisor salary as Fixed", "marks": 1},
            {"criterion": "Correctly classifies raw materials, direct wages, packaging as Variable", "marks": 1}
        ],
        "hints": [
            "Does the cost change when you make 100 extra units?",
            "Rent and insurance stay the same (fixed); materials and packaging increase (variable).",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["fixed_variable_drill_confusion", "packaging_cost_classification_slip"]
    }


def archetype_17_total_cost_formula_fixed_plus_variable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    tfc = rng.choice([35000, 45000, 55000, 65000])
    tvc = rng.choice([60000, 80000, 95000, 110000])
    total_cost = tfc + tvc

    question_text = (
        f"In August, {biz}'s cost accounting records show **Total Fixed Costs of {format_rand(tfc)}** "
        f"and **Total Variable Costs of {format_rand(tvc)}**.\n\n"
        f"State the statutory formula for **Total Costs** and calculate {biz}'s total cost for the month."
    )
    correct = (
        f"Formula: Total Costs = Total Fixed Costs + Total Variable Costs; "
        f"Total Cost = {format_rand(tfc)} + {format_rand(tvc)} = {format_rand(total_cost)}."
    )
    distractors = [
        f"Formula: Total Costs = Total Variable Costs - Total Fixed Costs; Total Cost = {format_rand(tvc - tfc)}.",
        f"Formula: Total Costs = Total Fixed Costs × Total Variable Costs; Total Cost = {format_rand(int(tfc * tvc / 1000))}.",
        f"Formula: Total Costs = Total Fixed Costs ÷ Total Variable Costs; Total Cost = R0,58."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "17_total_cost_formula_fixed_plus_variable",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=1000, bep_rand=total_cost),
        "table": {
            "columns": ["Cost Category", "Accounting Formula", "Monthly Amount"],
            "rows": [
                ["Total Fixed Costs", "Rent + Insurance + Depreciation + Admin Salaries", format_rand(tfc)],
                ["Total Variable Costs", "Direct Materials + Direct Labour + Variable Overheads", format_rand(tvc)],
                ["TOTAL COSTS", "Fixed Costs + Variable Costs", format_rand(total_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "States formula Total Costs = Total Fixed Costs + Total Variable Costs", "marks": 1},
            {"criterion": f"Calculates total cost correctly as {format_rand(total_cost)}", "marks": 1}
        ],
        "hints": [
            "Total cost is the sum of fixed costs plus variable costs.",
            f"Add {format_rand(tfc)} and {format_rand(tvc)} together.",
            f"Result is {format_rand(total_cost)}."
        ],
        "misconception_tags": ["total_cost_formula_error", "subtraction_inversion_slip"]
    }


def archetype_18_cost_equation_fixed_plus_variable_per_unit_times_units(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    fc = rng.choice([20000, 30000, 40000])
    vc_unit = rng.choice([30, 45, 60])
    target_units = rng.choice([800, 1200, 1500])
    total_budget = fc + (vc_unit * target_units)

    question_text = (
        f"{biz} uses the linear cost function equation: **Total Cost = Fixed Cost + (Variable Cost per unit × Units)**. "
        f"Fixed costs are **{format_rand(fc)} per month** and variable cost is **{format_rand(vc_unit)} per unit**.\n\n"
        f"Calculate the **budgeted total cost** for producing {target_units:,} units next month."
    )
    correct = (
        f"{format_rand(total_budget)} (calculated as {format_rand(fc)} + [{target_units:,} × {format_rand(vc_unit)}] = "
        f"{format_rand(fc)} + {format_rand(vc_unit * target_units)} = {format_rand(total_budget)})."
    )
    distractors = [
        f"{format_rand(vc_unit * target_units)} (omitting fixed costs entirely from the cost equation).",
        f"{format_rand((fc + vc_unit) * target_units)} (incorrectly multiplying the fixed cost by the number of units).",
        f"{format_rand(fc + vc_unit)} (failing to multiply variable cost per unit by target units)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "18_cost_equation_fixed_plus_variable_per_unit_times_units",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=target_units, bep_rand=total_budget),
        "table": {
            "columns": ["Cost Equation Component", "Parameter", "Calculation", "Amount"],
            "rows": [
                ["Fixed Cost (FC)", "Constant", "Given", format_rand(fc)],
                ["Variable Cost (VC)", f"{format_rand(vc_unit)}/unit", f"{target_units:,} × {format_rand(vc_unit)}", format_rand(vc_unit * target_units)],
                ["Budgeted Total Cost", "FC + (VC/unit × Q)", f"{format_rand(fc)} + {format_rand(vc_unit * target_units)}", format_rand(total_budget)]
            ]
        },
        "marking_schema": [
            {"criterion": "Applies cost equation Total Cost = FC + (VC per unit × Units)", "marks": 1},
            {"criterion": f"Calculates total cost correctly as {format_rand(total_budget)}", "marks": 1}
        ],
        "hints": [
            "Multiply variable cost per unit by units, then add the fixed cost.",
            f"({target_units:,} × {format_rand(vc_unit)}) = {format_rand(vc_unit * target_units)}, then add {format_rand(fc)}.",
            f"Total is {format_rand(total_budget)}."
        ],
        "misconception_tags": ["cost_equation_misapplication", "order_of_operations_cost_error"]
    }


def archetype_19_step_fixed_costs_capacity_bands_and_shifts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    supervisor_sal = rng.choice([18000, 22000, 26000])

    question_text = (
        f"{biz}'s factory can produce up to 1 000 units per month with one supervisor earning **{format_rand(supervisor_sal)}**. "
        f"If production increases to 1 400 units, a second supervisor must be employed at the same salary.\n\n"
        f"What cost behavior pattern does this represent, and what is its accounting term?"
    )
    correct = (
        f"Step-Fixed Cost (semi-fixed cost); supervisory cost remains fixed at {format_rand(supervisor_sal)} within the 1–1 000 unit capacity band, "
        f"then steps up to {format_rand(supervisor_sal * 2)} once output exceeds 1 000 units and a second shift/supervisor is required."
    )
    distractors = [
        "Pure Variable Cost; because the supervisor's salary changes, it is classified as direct material.",
        "Linear Overhead; the salary increases smoothly by R18 for every single individual unit made.",
        "Sunk Cost; once paid, supervisory salaries can never be recorded in accounting statements."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "19_step_fixed_costs_capacity_bands_and_shifts",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_fixed_vs_variable_behavior_svg(seed, "Total Fixed Cost"),
        "table": {
            "columns": ["Production Band", "Supervisors Required", "Total Supervisory Cost", "Cost Pattern"],
            "rows": [
                ["1 – 1 000 units", "1 Supervisor", format_rand(supervisor_sal), "Fixed within Band 1"],
                ["1 001 – 2 000 units", "2 Supervisors", format_rand(supervisor_sal * 2), "Steps up to Band 2"],
                ["2 001 – 3 000 units", "3 Supervisors", format_rand(supervisor_sal * 3), "Steps up to Band 3"]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies cost pattern as Step-Fixed Cost (semi-fixed cost)", "marks": 1},
            {"criterion": "Explains that cost remains constant within a capacity band then jumps to higher tier", "marks": 1}
        ],
        "hints": [
            "What do you call a fixed cost that stays flat for a while, then jumps up like a staircase step?",
            "It is called a step-fixed cost.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["step_fixed_cost_confusion", "variable_cost_misclassification"]
    }


def archetype_20_relevant_range_concept_in_manufacturing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]

    question_text = (
        f"In cost accounting analysis at {biz}, management refers frequently to the **'relevant range'**.\n\n"
        f"What is the definition and significance of the **relevant range** in manufacturing cost analysis?"
    )
    correct = (
        "The relevant range is the specific band of normal operational volume within which specific cost behavior assumptions "
        "(such as total fixed costs remaining constant and variable costs per unit remaining flat) remain valid."
    )
    distractors = [
        "The relevant range is the maximum legal distance in kilometers delivery trucks are permitted to travel.",
        "The relevant range is the difference between the highest and lowest invoice numbers issued in a month.",
        "The relevant range refers solely to the interest rate spread charged by commercial commercial banks."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "20_relevant_range_concept_in_manufacturing",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_cost_break_even_chart_svg(seed, bep_units=500, bep_rand=50000),
        "table": {
            "columns": ["Operational Zone", "Cost Behavior Assumption", "Validity Condition"],
            "rows": [
                ["Within Relevant Range", "Total Fixed Costs constant; Variable Cost/unit constant", "Normal operational capacity (e.g. 500–1 500 units)"],
                ["Exceeding Relevant Range", "Fixed costs jump (new plant/machinery required); overtime premiums rise", "Capacity breach (requires capital expansion)"],
                ["Below Relevant Range", "Severe fixed cost under-utilization; idle plant penalties", "Sub-optimal slump in commercial demand"]
            ]
        },
        "marking_schema": [
            {"criterion": "Defines relevant range as band of normal operational volume", "marks": 1},
            {"criterion": "Explains that fixed cost constancy and variable cost linearity apply strictly within this range", "marks": 1}
        ],
        "hints": [
            "Within what activity range do fixed costs stay unchanged?",
            "Within the normal operational range, known as the relevant range.",
            "Separate direct material, direct labour, factory overheads, and administration/selling costs before computing unit cost or break-even."
        ],
        "misconception_tags": ["relevant_range_spatial_error", "infinite_fixed_cost_assumption"]
    }


def archetype_21_prime_cost_primary_cost_formula_material_plus_labour(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    dm = rng.choice([60000, 75000, 90000, 110000])
    dl = rng.choice([45000, 55000, 70000, 85000])
    prime_cost = dm + dl

    question_text = (
        f"{biz} incurs **{format_rand(dm)} in Direct Material costs** and **{format_rand(dl)} in Direct Labour wages** "
        f"during the financial quarter.\n\n"
        f"State the statutory formula for **Prime Cost (Primary Cost)** and calculate the prime cost for {biz}."
    )
    correct = (
        f"Formula: Prime Cost = Direct Material Cost + Direct Labour Cost; "
        f"Prime Cost = {format_rand(dm)} + {format_rand(dl)} = {format_rand(prime_cost)}."
    )
    distractors = [
        f"Formula: Prime Cost = Direct Material Cost + Factory Overheads; Prime Cost = {format_rand(dm + 25000)}.",
        f"Formula: Prime Cost = Direct Labour Cost + Administration Costs; Prime Cost = {format_rand(dl + 18000)}.",
        f"Formula: Prime Cost = Direct Material Cost - Direct Labour Cost; Prime Cost = {format_rand(dm - dl)}."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "21_prime_cost_primary_cost_formula_material_plus_labour",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Component", "Classification", "Amount"],
            "rows": [
                ["Direct Materials Used", "Raw materials incorporated into product", format_rand(dm)],
                ["Direct Labour Wages", "Hands-on artisan assembly wages", format_rand(dl)],
                ["PRIME COST (PRIMARY COST)", "Direct Material + Direct Labour", format_rand(prime_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "States formula Prime Cost = Direct Material + Direct Labour", "marks": 1},
            {"criterion": f"Calculates Prime Cost correctly as {format_rand(prime_cost)}", "marks": 1}
        ],
        "hints": [
            "What are the two direct cost components that make up Prime Cost?",
            "Prime Cost = Direct Materials + Direct Labour.",
            f"Add {format_rand(dm)} and {format_rand(dl)} to get {format_rand(prime_cost)}."
        ],
        "misconception_tags": ["prime_cost_formula_error", "overhead_in_prime_cost_slip"]
    }


def archetype_22_direct_material_cost_purchase_carriage_customs_discounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    inv_price = rng.choice([80000, 100000, 120000, 150000])
    carriage = rng.choice([4000, 6000, 8000])
    customs = rng.choice([5000, 7500, 10000])
    trade_disc = rng.choice([8000, 10000, 12000])
    net_dm = inv_price + carriage + customs - trade_disc

    question_text = (
        f"{biz} purchases raw materials for production. The accounts reflect:\n"
        f"- Supplier invoice list price: {format_rand(inv_price)}\n"
        f"- Carriage on raw materials delivered to factory: {format_rand(carriage)}\n"
        f"- Customs duty on imported fabric: {format_rand(customs)}\n"
        f"- Trade discount granted by supplier: {format_rand(trade_disc)}\n\n"
        f"Calculate the **net cost of direct materials** to be recorded in the production accounts."
    )
    correct = (
        f"{format_rand(net_dm)} (calculated as Invoice {format_rand(inv_price)} + Carriage {format_rand(carriage)} + "
        f"Customs {format_rand(customs)} - Trade Discount {format_rand(trade_disc)} = {format_rand(net_dm)})."
    )
    distractors = [
        f"{format_rand(inv_price + carriage + customs + trade_disc)} (incorrectly adding trade discount instead of deducting it).",
        f"{format_rand(inv_price)} (ignoring carriage, customs duties, and trade discounts entirely).",
        f"{format_rand(inv_price - carriage - customs)} (incorrectly deducting delivery carriage and customs duties)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "22_direct_material_cost_purchase_carriage_customs_discounts",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Transaction / Cost Item", "Accounting Treatment", "Amount (Rands)"],
            "rows": [
                ["Invoice List Price", "Base purchase cost", format_rand(inv_price)],
                ["Add: Carriage on Raw Materials", "Transport to bring materials to factory", f"+{format_rand(carriage)}"],
                ["Add: Customs Import Duty", "Statutory border tariff added to cost", f"+{format_rand(customs)}"],
                ["Less: Trade Discount", "Rebate reducing acquisition cost", f"-{format_rand(trade_disc)}"],
                ["NET DIRECT MATERIAL COST", "Total landed acquisition cost", format_rand(net_dm)]
            ]
        },
        "marking_schema": [
            {"criterion": "Adds carriage on raw materials and customs duties to purchase price", "marks": 1},
            {"criterion": f"Deducts trade discount to calculate net direct material cost of {format_rand(net_dm)}", "marks": 1}
        ],
        "hints": [
            "Are transport costs (carriage) and customs duties added to raw material costs?",
            "Yes, carriage and import duties are added, while trade discount is subtracted.",
            f"{format_rand(inv_price)} + {format_rand(carriage)} + {format_rand(customs)} - {format_rand(trade_disc)} = {format_rand(net_dm)}."
        ],
        "misconception_tags": ["carriage_exclusion_error", "trade_discount_addition_slip"]
    }


def archetype_23_direct_material_usage_quantity_and_rate_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    prod = ctx["product"]

    fabric_meters = 0.75
    fabric_rate = rng.choice([24, 28, 32, 40])
    fabric_cost = round(fabric_meters * fabric_rate, 2)

    webbing_meters = 0.75
    webbing_rate = rng.choice([16, 20, 24])
    webbing_cost = round(webbing_meters * webbing_rate, 2)

    bead_units = 48
    bead_rate_per_doz = rng.choice([6, 7, 8, 9])
    bead_cost = round((bead_units / 12) * bead_rate_per_doz, 2)

    total_dm_per_unit = round(fabric_cost + webbing_cost + bead_cost, 2)

    question_text = (
        f"{biz} manufactures {prod} (based on Thembi's designer bags model). The specification sheet for ONE unit requires:\n"
        f"- Primary material: {fabric_meters}m @ {format_rand(fabric_rate)} per metre\n"
        f"- Webbing handles: {webbing_meters}m @ {format_rand(webbing_rate)} per metre\n"
        f"- Decorative beads: {bead_units} units @ {format_rand(bead_rate_per_doz)} per dozen (12 units)\n\n"
        f"Calculate the **total direct material cost per finished unit**."
    )
    correct = (
        f"{format_rand(total_dm_per_unit)} (calculated as: Material {format_rand(fabric_cost)} + "
        f"Webbing {format_rand(webbing_cost)} + Beads {format_rand(bead_cost)} = {format_rand(total_dm_per_unit)})."
    )
    distractors = [
        f"{format_rand(fabric_rate + webbing_rate + bead_rate_per_doz)} (simply adding rates without multiplying by quantities).",
        f"{format_rand(fabric_cost + webbing_cost + bead_rate_per_doz * 48)} (multiplying bead rate by 48 instead of dozens).",
        f"{format_rand(fabric_cost + webbing_cost)} (omitting the decorative beads component)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "23_direct_material_usage_quantity_and_rate_calculation",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_production_flow_stages_svg(seed, "Raw Materials"),
        "table": {
            "columns": ["Material Item", "Usage Quantity", "Unit Cost Rate", "Total Cost Per Item"],
            "rows": [
                ["Primary Material", f"{fabric_meters}m", f"{format_rand(fabric_rate)}/m", format_rand(fabric_cost)],
                ["Webbing Handles", f"{webbing_meters}m", f"{format_rand(webbing_rate)}/m", format_rand(webbing_cost)],
                ["Decorative Beads", f"{bead_units} units (4 dozen)", f"{format_rand(bead_rate_per_doz)}/dozen", format_rand(bead_cost)],
                ["TOTAL DIRECT MATERIAL", "Per finished product", "-", format_rand(total_dm_per_unit)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates material ({format_rand(fabric_cost)}), webbing ({format_rand(webbing_cost)}), and beads ({format_rand(bead_cost)})", "marks": 1},
            {"criterion": f"Calculates total direct material cost correctly as {format_rand(total_dm_per_unit)}", "marks": 1}
        ],
        "hints": [
            "Calculate the cost of each item: (0,75 × rate), (0,75 × rate), and (48/12 × rate per dozen).",
            f"Material = {format_rand(fabric_cost)}, Webbing = {format_rand(webbing_cost)}, Beads = {format_rand(bead_cost)}.",
            "Sum the individual direct cost components carefully to obtain the total."
        ],
        "misconception_tags": ["bead_dozen_conversion_error", "usage_fraction_slip"]
    }


def archetype_24_direct_labour_cost_normal_hours_plus_overtime_premium(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    normal_hours = 160
    normal_rate = rng.choice([40, 50, 60, 70])
    ot_hours = rng.choice([20, 25, 30])
    ot_rate = normal_rate * 1.5

    normal_wages = normal_hours * normal_rate
    ot_wages = int(ot_hours * ot_rate)
    total_dl = normal_wages + ot_wages

    question_text = (
        f"A direct machine operator at {biz} worked **{normal_hours} normal hours at {format_rand(normal_rate)} per hour** "
        f"and **{ot_hours} overtime hours at 1,5 times the normal rate** during the production month.\n\n"
        f"Calculate the operator's **total Direct Labour cost** to the business."
    )
    correct = (
        f"{format_rand(total_dl)} (calculated as: Normal Wages {format_rand(normal_wages)} [{normal_hours}h × {format_rand(normal_rate)}] + "
        f"Overtime Wages {format_rand(ot_wages)} [{ot_hours}h × {format_rand(ot_rate)}] = {format_rand(total_dl)})."
    )
    distractors = [
        f"{format_rand((normal_hours + ot_hours) * normal_rate)} (paying overtime at normal hourly rate with zero premium).",
        f"{format_rand(normal_hours * normal_rate)} (omitting overtime compensation entirely).",
        f"{format_rand((normal_hours + ot_hours) * int(ot_rate))} (incorrectly paying all hours at the overtime premium rate)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "24_direct_labour_cost_normal_hours_plus_overtime_premium",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Wage Component", "Hours Worked", "Hourly Wage Rate", "Total Remuneration"],
            "rows": [
                ["Normal Working Hours", f"{normal_hours} hours", format_rand(normal_rate), format_rand(normal_wages)],
                ["Overtime Hours (1,5x)", f"{ot_hours} hours", format_rand(ot_rate), format_rand(ot_wages)],
                ["TOTAL DIRECT LABOUR", f"{normal_hours + ot_hours} hours", "-", format_rand(total_dl)]
            ]
        },
        "marking_schema": [
            {"criterion": f"Calculates normal wage ({format_rand(normal_wages)}) and overtime wage at 1,5x ({format_rand(ot_wages)})", "marks": 1},
            {"criterion": f"Calculates total direct labour cost correctly as {format_rand(total_dl)}", "marks": 1}
        ],
        "hints": [
            f"Overtime rate is 1,5 × {format_rand(normal_rate)} = {format_rand(ot_rate)}.",
            f"Multiply {normal_hours} × {format_rand(normal_rate)} = {format_rand(normal_wages)}, and {ot_hours} × {format_rand(ot_rate)} = {format_rand(ot_wages)}.",
            "Sum the individual direct cost components carefully to obtain the total."
        ],
        "misconception_tags": ["overtime_rate_multiplier_error", "overtime_omission_slip"]
    }


def archetype_25_employer_contributions_on_factory_direct_wages(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ctx = build_cost_scenario_context(rng)
    biz = ctx["business"]
    gross_wages = rng.choice([50000, 60000, 70000, 80000])
    uif_contrib = int(gross_wages * 0.01)
    pension_contrib = int(gross_wages * 0.10)
    medical_contrib = int(gross_wages * 0.05)
    total_dl_cost = gross_wages + uif_contrib + pension_contrib + medical_contrib

    question_text = (
        f"In {biz}'s factory, total gross direct wages for machine operators amount to **{format_rand(gross_wages)}**. "
        f"The business contributes: UIF (1% = {format_rand(uif_contrib)}), Pension fund (10% = {format_rand(pension_contrib)}), "
        f"and Medical aid (5% = {format_rand(medical_contrib)}) on behalf of these direct workers.\n\n"
        f"What is the **total Direct Labour cost** to be included in Prime Cost?"
    )
    correct = (
        f"{format_rand(total_dl_cost)} (calculated as Gross Wages {format_rand(gross_wages)} + "
        f"Total Employer Contributions {format_rand(uif_contrib + pension_contrib + medical_contrib)} = {format_rand(total_dl_cost)})."
    )
    distractors = [
        f"{format_rand(gross_wages)} (excluding employer contributions and treating them as head office expenses).",
        f"{format_rand(gross_wages - (uif_contrib + pension_contrib + medical_contrib))} (incorrectly subtracting employer contributions from gross wages).",
        f"{format_rand(uif_contrib + pension_contrib + medical_contrib)} (treating contributions alone as the direct labour cost)."
    ]
    options = [correct] + distractors
    rng.shuffle(options)

    return {
        "subskill_id": "25_employer_contributions_on_factory_direct_wages",
        "term": 3,
        "caps_weight_percent": 10,
        "suggested_duration_mins": 3,
        "mode": "compound",
        "question_text": question_text,
        "options": options,
        "correct_answer": correct,
        "diagram_spec": build_manufacturing_cost_structure_svg(seed, "Prime Cost"),
        "table": {
            "columns": ["Direct Labour Element", "Rate / Percentage", "Amount"],
            "rows": [
                ["Gross Direct Wages", "Basic + Overtime", format_rand(gross_wages)],
                ["Employer UIF Contribution", "1% of Gross Wages", format_rand(uif_contrib)],
                ["Employer Pension Contribution", "10% of Gross Wages", format_rand(pension_contrib)],
                ["Employer Medical Aid Subsidy", "5% of Gross Wages", format_rand(medical_contrib)],
                ["TOTAL DIRECT LABOUR COST", "Gross Wages + Employer Contributions", format_rand(total_dl_cost)]
            ]
        },
        "marking_schema": [
            {"criterion": "Identifies that employer contributions for direct workers form part of Direct Labour cost", "marks": 1},
            {"criterion": f"Calculates total direct labour cost correctly as {format_rand(total_dl_cost)}", "marks": 1}
        ],
        "hints": [
            "Are employer contributions for direct workers added to Direct Labour or treated as overheads?",
            "Contributions for direct workers are added directly to Direct Labour cost.",
            f"{format_rand(gross_wages)} + {format_rand(uif_contrib)} + {format_rand(pension_contrib)} + {format_rand(medical_contrib)} = {format_rand(total_dl_cost)}."
        ],
        "misconception_tags": ["employer_contributions_exclusion_myth", "deduction_subtraction_slip"]
    }

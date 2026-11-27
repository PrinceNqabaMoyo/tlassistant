"""Grade 11 Accounting: Cost Accounting (Manufacturing) — Archetypes 26 to 50.

Covers:
- Factory Overhead Cost (FOC) & Work-in-Process (WIP) (26–30)
- Production Cost of Finished Goods (PCFG) & Unit Costs (31–40)
- Break-Even Analysis, Production Audits & Master Case (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 3/01. Cost accounting Manufacturing.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.cost_accounting_common import (
    MANUFACTURERS,
    build_break_even_chart_svg,
    build_cost_classification_wheel_svg,
    build_production_cost_flow_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 26–30: FACTORY OVERHEAD COST (FOC) & WORK-IN-PROCESS (WIP)
# =====================================================================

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


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Depreciation on factory plant, machinery, and production equipment."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    cost = r.choice([600000, 800000, 1000000])
    rate = r.choice([15, 20])
    depr = int(cost * rate / 100)

    q_text = (
        f"At **{firm}**, specialized production machinery was purchased at a cost of **{rand_fmt(cost)}**. "
        f"Depreciation is calculated at **{rate}%** per annum on the straight-line basis. "
        f"How is the annual depreciation of **{rand_fmt(depr)}** classified in the accounting statements?"
    )

    options = [
        f"Classified as a Factory Overhead Cost (Note 3) and capitalized into the Production Cost of Finished Goods.",
        "Classified as an Administration Cost in the Income Statement.",
        "Classified as a Direct Labour Cost because workers operate the machinery.",
        "Deducted directly from sales revenue as a commercial discount.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Classified as a Factory Overhead Cost (Note 3) and capitalized into the Production Cost of Finished Goods."
    )

    worked = (
        f"**Depreciation on Production Machinery**\n\n"
        f"- **Calculation**: {rand_fmt(cost)} x {rate}% = **{rand_fmt(depr)}**\n"
        f"- **Classification**: Depreciation on manufacturing plant and machinery is an indirect product cost, included under **Factory Overhead Cost (Note 3)**.\n"
        f"- Contrast: Depreciation on office computers is an Administrative Cost; depreciation on delivery vehicles is a Selling Cost."
    )

    hints = make_hints(
        "Is depreciation on factory machines a factory overhead or an office expense?",
        "It is a Factory Overhead Cost because the machine is used directly in manufacturing.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=depr + 100000)
    return finish("26_depreciation_on_factory_plant_and_machinery", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Factory repairs and maintenance on manufacturing machinery."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    maint_cost = r.choice([32000, 48000, 64000, 82000])

    q_text = (
        f"**{firm}** paid **{rand_fmt(maint_cost)}** to service, re-calibrate, and replace worn belts "
        f"on the main assembly line conveyors. What is the correct cost accounting classification of this expense?"
    )

    options = [
        f"Factory Overhead Cost (Note 3), because maintenance of production machinery is an indirect cost necessary to maintain factory operating efficiency.",
        "Direct Material Cost, because replacement belts become part of the finished boot.",
        "Selling and Distribution Cost, because machinery enables finished goods to be sold.",
        "Capitalized into the Asset account as an improvement increasing the machine's historical cost.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Factory Overhead Cost (Note 3), because maintenance of production machinery is an indirect cost necessary to maintain factory operating efficiency."
    )

    worked = (
        f"**Repairs & Maintenance Classification**\n\n"
        f"- **Routine Maintenance**: Routine servicing ({rand_fmt(maint_cost)}) maintains the machine's existing working capacity without extending useful life.\n"
        f"- **Accounting Treatment**: Debited to Factory Maintenance and included in **Note 3: Factory Overhead Cost**."
    )

    hints = make_hints(
        "Are routine factory machine repairs a factory overhead or a direct material?",
        "Routine repairs are an indirect factory expense (Factory Overhead Cost).",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("27_factory_repairs_and_maintenance_on_machinery", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Compiling the Factory Overhead Cost Note (Note 3 to Production Cost Statement)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    consumables = r.choice([25000, 35000])
    ind_labour = r.choice([140000, 180000])
    rent = r.choice([90000, 120000])
    power = r.choice([60000, 80000])
    depr = r.choice([45000, 65000])
    tot_foc = consumables + ind_labour + rent + power + depr

    q_text = (
        f"Compile **Note 3: Factory Overhead Cost** for **{firm}** from the following data:\n"
        f"- Consumable stores used in factory: **{rand_fmt(consumables)}**\n"
        f"- Indirect factory labour: **{rand_fmt(ind_labour)}**\n"
        f"- Factory rent portion: **{rand_fmt(rent)}**\n"
        f"- Factory electricity portion: **{rand_fmt(power)}**\n"
        f"- Depreciation on factory machinery: **{rand_fmt(depr)}**\n"
        f"What is the total Factory Overhead Cost to be transferred to the Production Cost Statement?"
    )

    options = [
        f"{rand_fmt(tot_foc)}",
        f"{rand_fmt(tot_foc - consumables)}",
        f"{rand_fmt(ind_labour + rent + power)}",
        f"{rand_fmt(tot_foc * 2)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_foc)}")

    worked = (
        f"**Note 3: Factory Overhead Cost Compilation**\n\n"
        f"| Details | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Consumable stores used | {rand_fmt(consumables)} |\n"
        f"| Indirect factory labour | {rand_fmt(ind_labour)} |\n"
        f"| Factory rent | {rand_fmt(rent)} |\n"
        f"| Factory electricity | {rand_fmt(power)} |\n"
        f"| Depreciation on factory machinery | {rand_fmt(depr)} |\n"
        f"| **Total Factory Overhead Cost** | **{rand_fmt(tot_foc)}** |\n"
    )

    hints = make_hints(
        "Sum all five indirect factory expenses.",
        f"Evaluate {rand_fmt(consumables)} + {rand_fmt(ind_labour)} + {rand_fmt(rent)} + {rand_fmt(power)} + {rand_fmt(depr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=tot_foc)
    return finish("28_compiling_factory_overhead_cost_note_3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Total Manufacturing Cost calculation: Primary Cost + Factory Overhead Cost."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    prime = r.choice([650000, 800000, 950000])
    foc = r.choice([250000, 320000, 400000])
    tmc = prime + foc

    q_text = (
        f"In the Production Cost Statement of **{firm}**, Primary Cost is **{rand_fmt(prime)}** "
        f"and Factory Overhead Cost is **{rand_fmt(foc)}**. "
        f"What is the **Total Manufacturing Cost (TMC)**?"
    )

    options = [
        f"{rand_fmt(tmc)}",
        f"{rand_fmt(prime - foc)}",
        f"{rand_fmt(prime)}",
        f"{rand_fmt(tmc + 150000)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tmc)}")

    worked = (
        f"**Total Manufacturing Cost Calculation**\n\n"
        f"- **Primary Cost**: {rand_fmt(prime)}\n"
        f"- **Add Factory Overhead Cost**: {rand_fmt(foc)}\n"
        f"- **Total Manufacturing Cost**: {rand_fmt(prime)} + {rand_fmt(foc)} = **{rand_fmt(tmc)}**.\n\n"
        f"This represents the total input costs committed to the factory floor before adjusting for incomplete WIP."
    )

    hints = make_hints(
        "Add Factory Overheads to Primary Cost.",
        f"Evaluate {rand_fmt(prime)} + {rand_fmt(foc)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=prime // 2, direct_lab=prime // 2, factory_oh=foc)
    return finish("29_total_manufacturing_cost_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Work-in-Process (WIP) concept: incomplete goods on factory floor."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    wip_open = r.choice([35000, 48000, 60000])
    wip_close = r.choice([40000, 52000, 68000])

    q_text = (
        f"In the manufacturing accounting system of **{firm}**, what is the definition of **Work-in-Process (WIP)**, "
        f"and why must opening WIP be added and closing WIP deducted in the Production Cost Statement?"
    )

    options = [
        "Work-in-Process represents partially completed goods remaining on the factory floor at financial year-end; opening WIP is added because it was completed this year, while closing WIP is deducted because its costs belong to goods not yet finished.",
        "Work-in-Process represents damaged raw materials returned to suppliers; opening WIP is deducted while closing WIP is added to direct materials.",
        "Work-in-Process represents completed inventory stored in the retail showroom; opening WIP is ignored while closing WIP is expensed as selling costs.",
        "Work-in-Process is an administrative overhead expense written off against gross profit at year-end regardless of factory floor inventory.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Work-in-Process represents partially completed goods remaining on the factory floor at financial year-end; opening WIP is added because it was completed this year, while closing WIP is deducted because its costs belong to goods not yet finished."
    )

    worked = (
        f"**Work-in-Process (WIP) Principles**\n\n"
        f"- **Definition**: Partially manufactured products on which direct materials, labour, and overhead have been spent, but which are not yet fully completed.\n"
        f"- **Opening WIP ({rand_fmt(wip_open)})**: Added because these units were completed and transferred out during the current financial year.\n"
        f"- **Closing WIP ({rand_fmt(wip_close)})**: Deducted because these costs relate to goods still unfinished at year-end."
    )

    hints = make_hints(
        "What is work-in-process (WIP)?",
        "Partially finished goods on the factory floor. Opening WIP is added and closing WIP is subtracted.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, wip_open=wip_open, wip_close=wip_close)
    return finish("30_work_in_process_wip_opening_and_closing_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: PRODUCTION COST OF FINISHED GOODS (PCFG) & UNIT COSTS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Production Cost of Finished Goods (PCFG) calculation."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    tmc = 1000000
    wip_open = r.choice([40000, 60000, 80000])
    wip_close = r.choice([35000, 50000, 70000])
    pcfg = tmc + wip_open - wip_close

    q_text = (
        f"The Production Cost Statement of **{firm}** shows:\n"
        f"- Total Manufacturing Cost (TMC): **{rand_fmt(tmc)}**\n"
        f"- Work-in-Process at start of year: **{rand_fmt(wip_open)}**\n"
        f"- Work-in-Process at end of year: **{rand_fmt(wip_close)}**\n"
        f"What is the **Production Cost of Finished Goods (PCFG)** completed during the year?"
    )

    options = [
        f"{rand_fmt(pcfg)}",
        f"{rand_fmt(tmc - wip_open + wip_close)}",
        f"{rand_fmt(tmc)}",
        f"{rand_fmt(pcfg + 100000)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(pcfg)}")

    worked = (
        f"**Production Cost of Finished Goods Calculation**\n\n"
        f"- **Total Manufacturing Cost**: {rand_fmt(tmc)}\n"
        f"- **Add Opening WIP**: +{rand_fmt(wip_open)}\n"
        f"- **Less Closing WIP**: {rand_bracket_fmt(wip_close)}\n"
        f"- **Production Cost of Finished Goods (PCFG)**: {rand_fmt(tmc)} + {rand_fmt(wip_open)} - {rand_fmt(wip_close)} = **{rand_fmt(pcfg)}**."
    )

    hints = make_hints(
        "Formula: Total Manufacturing Cost + Opening WIP - Closing WIP = PCFG.",
        f"Evaluate {rand_fmt(tmc)} + {rand_fmt(wip_open)} - {rand_fmt(wip_close)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=500000, direct_lab=300000, factory_oh=200000, wip_open=wip_open, wip_close=wip_close)
    return finish("31_production_cost_of_finished_goods_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Compiling the full Production Cost Statement in standard South African curriculum layout."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"Which sequence correctly outlines the official standardized layout of the **Production Cost Statement** "
        f"for a manufacturing enterprise in South Africa?"
    )

    options = [
        "Direct Material Cost (Note 1) + Direct Labour Cost (Note 2) = Primary Cost -> Add Factory Overhead Cost (Note 3) = Total Manufacturing Cost -> Add Opening WIP -> Less Closing WIP = Cost of Finished Goods Produced.",
        "Sales Revenue (CRJ/DJ) - Cost of Sales = Gross Profit -> Add Other Operating Income -> Less Operating Expenses = Net Profit Before Tax -> Less Income Tax = Retained Income.",
        "Total Cash Receipts from Debtors - Total Cash Payments to Creditors = Net Cash Flow -> Add Opening Bank Balance -> Less Bank Overdraft = Closing Bank Balance.",
        "Tangible Fixed Assets + Current Assets (Inventories & Debtors) - Current Liabilities (Trade Creditors) = Net Working Capital -> Add Long-Term Loans = Capital Employed.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Direct Material Cost (Note 1) + Direct Labour Cost (Note 2) = Primary Cost -> Add Factory Overhead Cost (Note 3) = Total Manufacturing Cost -> Add Opening WIP -> Less Closing WIP = Cost of Finished Goods Produced."
    )

    worked = (
        f"**Standard Production Cost Statement Architecture**\n\n"
        f"1. **Direct Material Cost (Note 1)**\n"
        f"2. **Direct Labour Cost (Note 2)**\n"
        f"3. **PRIMARY COST** (1 + 2)\n"
        f"4. **Factory Overhead Cost (Note 3)**\n"
        f"5. **TOTAL MANUFACTURING COST** (3 + 4)\n"
        f"6. **Add: Work-in-process (beginning)**\n"
        f"7. **Less: Work-in-process (end)**\n"
        f"8. **COST OF FINISHED GOODS PRODUCED**"
    )

    hints = make_hints(
        "What are the major section steps in the Production Cost Statement?",
        "Prime Cost + Factory Overheads = Total Manufacturing Cost +/- WIP change = Finished Goods Cost.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm)
    return finish("32_compiling_full_production_cost_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Unit cost of production calculation: PCFG / Number of units produced."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    units = r.choice([8000, 10000, 12000, 15000])
    unit_cost = r.choice([65, 80, 95, 120])
    pcfg = units * unit_cost

    q_text = (
        f"During the year, **{firm}** completed **{units:,}** pairs/units of {prod}, "
        f"with a verified Production Cost of Finished Goods (PCFG) of **{rand_fmt(pcfg)}**. "
        f"What was the **unit cost of production** per item?"
    )

    options = [
        f"R{unit_cost}",
        f"R{unit_cost + 15}",
        f"R{unit_cost - 10}",
        f"R{int(unit_cost * 1.5)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{unit_cost}")

    worked = (
        f"**Unit Cost of Production Calculation**\n\n"
        f"- **Formula**: $\\text{{Unit Cost}} = \\frac{{\\text{{Production Cost of Finished Goods (PCFG)}}}}{{\\text{{Number of Units Produced}}}}$\n"
        f"- **Calculation**: $\\frac{{{rand_fmt(pcfg)}}}{{{units:,}\\text{{ units}}}} = \\mathbf{{R{unit_cost}}}$ per unit.\n\n"
        f"This unit cost is used to value closing Finished Goods inventory and calculate gross profit per unit."
    )

    hints = make_hints(
        "Divide the total cost of finished goods by the number of units made.",
        f"Evaluate {rand_fmt(pcfg)} / {units:,} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=pcfg // 2, direct_lab=pcfg // 3, factory_oh=pcfg - (pcfg//2) - (pcfg//3))
    return finish("33_unit_cost_of_production_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Unit Cost breakdown: Direct Material unit cost + Direct Labour unit cost + FOC unit cost."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    dm_unit = r.choice([40, 50, 60])
    dl_unit = r.choice([30, 40, 45])
    foc_unit = r.choice([20, 25, 30])
    tot_unit = dm_unit + dl_unit + foc_unit

    q_text = (
        f"A cost analysis of **{firm}**'s production reveals the following unit cost components:\n"
        f"- Direct Raw Material cost per unit: **R{dm_unit}**\n"
        f"- Direct Labour cost per unit: **R{dl_unit}**\n"
        f"- Factory Overhead cost per unit: **R{foc_unit}**\n"
        f"What is the total **manufacturing unit cost** and the **primary cost per unit**?"
    )

    options = [
        f"Total Manufacturing Unit Cost: R{tot_unit} | Primary Cost per unit: R{dm_unit + dl_unit}",
        f"Total Manufacturing Unit Cost: R{tot_unit} | Primary Cost per unit: R{tot_unit}",
        f"Total Manufacturing Unit Cost: R{dm_unit + dl_unit} | Primary Cost per unit: R{foc_unit}",
        f"Total Manufacturing Unit Cost: R{tot_unit + 20} | Primary Cost per unit: R{dm_unit}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Total Manufacturing Unit Cost: R{tot_unit} | Primary Cost per unit: R{dm_unit + dl_unit}")

    worked = (
        f"**Unit Cost Component Breakdown**\n\n"
        f"1. **Primary Cost per unit**: Direct Material (R{dm_unit}) + Direct Labour (R{dl_unit}) = **R{dm_unit + dl_unit}**\n"
        f"2. **Total Manufacturing Unit Cost**: Primary Cost (R{dm_unit + dl_unit}) + Factory Overhead (R{foc_unit}) = **R{tot_unit}**."
    )

    hints = make_hints(
        "Primary cost per unit is DM + DL. Total unit cost is DM + DL + FOC.",
        f"Evaluate R{dm_unit} + R{dl_unit} = R{dm_unit + dl_unit}; R{dm_unit + dl_unit} + R{foc_unit} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("34_unit_cost_breakdown_dm_dl_foc", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Cost of Finished Goods Sold calculation."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    open_fg = r.choice([80000, 110000, 140000])
    pcfg = r.choice([850000, 1100000, 1350000])
    close_fg = r.choice([70000, 95000, 120000])
    cogs = open_fg + pcfg - close_fg

    q_text = (
        f"At **{firm}**, the Finished Goods records reflect:\n"
        f"- Finished goods inventory at start of year: **{rand_fmt(open_fg)}**\n"
        f"- Production Cost of Finished Goods (PCFG) completed: **{rand_fmt(pcfg)}**\n"
        f"- Finished goods inventory at end of year: **{rand_fmt(close_fg)}**\n"
        f"What was the **Cost of Finished Goods Sold (Cost of Sales)** for the year?"
    )

    options = [
        f"{rand_fmt(cogs)}",
        f"{rand_fmt(open_fg + pcfg + close_fg)}",
        f"{rand_fmt(pcfg)}",
        f"{rand_fmt(cogs - close_fg)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(cogs)}")

    worked = (
        f"**Cost of Finished Goods Sold Calculation**\n\n"
        f"- **Opening Finished Goods Inventory**: {rand_fmt(open_fg)}\n"
        f"- **Add PCFG (goods completed during year)**: +{rand_fmt(pcfg)}\n"
        f"- **Total Goods Available for Sale**: {rand_fmt(open_fg + pcfg)}\n"
        f"- **Less Closing Finished Goods Inventory**: {rand_bracket_fmt(close_fg)}\n"
        f"- **Cost of Finished Goods Sold (Cost of Sales)**: **{rand_fmt(cogs)}**."
    )

    hints = make_hints(
        "Formula: Opening Finished Goods + PCFG - Closing Finished Goods = Cost of Sales.",
        f"Evaluate {rand_fmt(open_fg)} + {rand_fmt(pcfg)} - {rand_fmt(close_fg)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=pcfg // 2, direct_lab=pcfg // 3, factory_oh=pcfg - (pcfg//2) - (pcfg//3))
    return finish("35_cost_of_finished_goods_sold_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Short-form Income Statement for a Manufacturing Business."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    sales = 2000000
    cogs = r.choice([1200000, 1350000, 1500000])
    gross_profit = sales - cogs
    admin = r.choice([150000, 180000])
    selling = r.choice([120000, 160000])
    net_profit = gross_profit - admin - selling

    q_text = (
        f"For the financial year, **{firm}** achieved Sales revenue of **{rand_fmt(sales)}**, "
        f"Cost of Finished Goods Sold was **{rand_fmt(cogs)}**, Administration Costs were **{rand_fmt(admin)}**, "
        f"and Selling Costs were **{rand_fmt(selling)}**. What was the **Net Profit for the year**?"
    )

    options = [
        f"{rand_fmt(net_profit)}",
        f"{rand_fmt(gross_profit)} (Gross Profit only)",
        f"{rand_fmt(net_profit + admin)}",
        f"{rand_fmt(gross_profit + admin + selling)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(net_profit)}")

    worked = (
        f"**Short-Form Income Statement for Manufacturing**\n\n"
        f"1. **Sales Revenue**: {rand_fmt(sales)}\n"
        f"2. **Less Cost of Finished Goods Sold**: {rand_bracket_fmt(cogs)}\n"
        f"3. **GROSS PROFIT**: **{rand_fmt(gross_profit)}**\n"
        f"4. **Less Operating Expenses (Period Costs)**:\n"
        f"   • Administration Costs: {rand_bracket_fmt(admin)}\n"
        f"   • Selling & Distribution Costs: {rand_bracket_fmt(selling)}\n"
        f"5. **NET PROFIT FOR THE YEAR**: {rand_fmt(gross_profit)} - {rand_fmt(admin)} - {rand_fmt(selling)} = **{rand_fmt(net_profit)}**."
    )

    hints = make_hints(
        "Subtract Cost of Goods Sold from Sales for Gross Profit, then subtract Administration and Selling expenses.",
        f"Evaluate {rand_fmt(sales)} - {rand_fmt(cogs)} = {rand_fmt(gross_profit)}; {rand_fmt(gross_profit)} - {rand_fmt(admin)} - {rand_fmt(selling)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("36_short_form_income_statement_manufacturing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Fixed cost per unit behavior: declines as production volume increases (economies of scale)."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    fixed_cost = 400000
    vol1 = 10000
    vol2 = 20000
    fc_unit1 = fixed_cost // vol1  # R40
    fc_unit2 = fixed_cost // vol2  # R20

    q_text = (
        f"**{firm}** has total fixed costs of **{rand_fmt(fixed_cost)}**. "
        f"If production increases from **{vol1:,} units** to **{vol2:,} units**, "
        f"what happens to the **Fixed Cost per unit**?"
    )

    options = [
        f"Fixed cost per unit drops from R{fc_unit1} to R{fc_unit2} (declines by 50% due to economies of scale).",
        f"Fixed cost per unit doubles from R{fc_unit1} to R{fc_unit1 * 2}.",
        f"Fixed cost per unit remains constant at R{fc_unit1}.",
        f"Total fixed costs increase to {rand_fmt(fixed_cost * 2)}.",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Fixed cost per unit drops from R{fc_unit1} to R{fc_unit2} (declines by 50% due to economies of scale).")

    worked = (
        f"**Economies of Scale & Fixed Cost Behavior**\n\n"
        f"- At {vol1:,} units: $\\frac{{{rand_fmt(fixed_cost)}}}{{{vol1:,}}} = \\mathbf{{R{fc_unit1}}}$ per unit.\n"
        f"- At {vol2:,} units: $\\frac{{{rand_fmt(fixed_cost)}}}{{{vol2:,}}} = \\mathbf{{R{fc_unit2}}}$ per unit.\n"
        f"- **Invariant**: As output expands, fixed overheads are spread across more units, reducing cost per item."
    )

    hints = make_hints(
        f"Divide {rand_fmt(fixed_cost)} by {vol1:,}, then divide by {vol2:,}.",
        f"Evaluate {rand_fmt(fixed_cost)} / {vol1:,} = R{fc_unit1}; {rand_fmt(fixed_cost)} / {vol2:,} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, fixed_cost=fixed_cost)
    return finish("37_fixed_cost_per_unit_economies_of_scale", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Variable cost per unit behavior: remains constant regardless of volume."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    vc_unit = r.choice([45, 60, 75])

    q_text = (
        f"Direct material and labour at **{firm}** cost **R{vc_unit}** per unit produced. "
        f"Assuming supplier bulk discounts and wage rates do not change, what is the expected "
        f"**Variable Cost per unit** if factory output doubles from 5 000 units to 10 000 units?"
    )

    options = [
        f"R{vc_unit} per unit",
        f"R{vc_unit // 2} per unit",
        f"R{vc_unit * 2} per unit",
        f"R0 per unit",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{vc_unit} per unit")

    worked = (
        f"**Variable Cost per Unit Invariant**\n\n"
        f"- **Rule**: By definition, Variable Cost per unit is constant for each additional unit manufactured.\n"
        f"- **Total Variable Cost**: At 5 000 units: 5 000 x R{vc_unit} = R{5000*vc_unit:,}; at 10 000 units: 10 000 x R{vc_unit} = R{10000*vc_unit:,}.\n"
        f"- Unit rate remains: **R{vc_unit}** per unit."
    )

    hints = make_hints(
        "Does the leather needed for one pair of boots change when you make more boots?",
        "No; the cost of materials and labour per unit stays constant (R45).",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, unit_vc=vc_unit)
    return finish("38_variable_cost_per_unit_constant_behavior", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Reconstructing production volume from unit cost figures."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    units = r.choice([12000, 15000, 20000])
    dm_unit = 50
    total_dm = units * dm_unit

    q_text = (
        f"At **{firm}**, Direct Raw Material Cost per unit is **R{dm_unit}**. "
        f"If the Direct Material Cost Note (Note 1) shows total raw materials used of **{rand_fmt(total_dm)}**, "
        f"how many finished units were manufactured during the year?"
    )

    options = [
        f"{units:,} units",
        f"{units + 5000:,} units",
        f"{units - 3000:,} units",
        f"{units * 2:,} units",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{units:,} units")

    worked = (
        f"**Reconstructing Production Volume**\n\n"
        f"- **Formula**: $\\text{{Production Volume}} = \\frac{{\\text{{Total Direct Material Cost}}}}{{\\text{{Direct Material Cost per unit}}}}$\n"
        f"- **Calculation**: $\\frac{{{rand_fmt(total_dm)}}}{{R{dm_unit}}} = \\mathbf{{{units:,}\\text{{ units}}}}$."
    )

    hints = make_hints(
        f"Divide total direct materials ({rand_fmt(total_dm)}) by the unit material cost (R{dm_unit}).",
        f"Evaluate {rand_fmt(total_dm)} / R{dm_unit} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=total_dm)
    return finish("39_reconstructing_production_volume_from_unit_costs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Multi-product cost allocation: allocating shared overhead across two product lines."""
    r = random.Random(seed)
    firm, _, _ = pick(r, MANUFACTURERS)
    tot_foc = r.choice([300000, 450000, 600000])
    # Labour hours: Line A 6000 hrs, Line B 4000 hrs (total 10000 hrs -> 60% and 40%)
    line_a_foc = int(tot_foc * 0.6)
    line_b_foc = tot_foc - line_a_foc

    q_text = (
        f"**{firm}** operates two production lines: Standard Models (which utilized 6 000 direct labour hours) "
        f"and Deluxe Models (which utilized 4 000 direct labour hours). "
        f"Total shared Factory Overhead Cost was **{rand_fmt(tot_foc)}**. "
        f"If overhead is allocated on direct labour hours, what is the overhead allocated to Standard Models?"
    )

    options = [
        f"{rand_fmt(line_a_foc)} (60% based on 6 000/10 000 hours)",
        f"{rand_fmt(line_b_foc)} (40% based on 4 000/10 000 hours)",
        f"{rand_fmt(tot_foc // 2)} (equal 50% split)",
        f"{rand_fmt(tot_foc)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(line_a_foc)} (60% based on 6 000/10 000 hours)")

    worked = (
        f"**Overhead Apportionment on Direct Labour Hours**\n\n"
        f"1. **Total Labour Hours**: 6 000 + 4 000 = **10 000 hours**\n"
        f"2. **Overhead Absorption Rate**: $\\frac{{{rand_fmt(tot_foc)}}}{{10\\,000\\text{{ hrs}}}} = R{tot_foc // 10000}$ per hour\n"
        f"3. **Standard Models (6 000 hrs)**: 6 000 x R{tot_foc // 10000} = **{rand_fmt(line_a_foc)}**\n"
        f"4. **Deluxe Models (4 000 hrs)**: 4 000 x R{tot_foc // 10000} = **{rand_fmt(line_b_foc)}**."
    )

    hints = make_hints(
        "Calculate the proportion of direct labour hours used by Standard models (6 000 / 10 000 = 60%).",
        f"Evaluate {rand_fmt(tot_foc)} x 60% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, factory_oh=tot_foc)
    return finish("40_multi_product_overhead_allocation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: BREAK-EVEN ANALYSIS, PRODUCTION AUDITS & MASTER CASE
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Break-even point definition and concept: Total Revenue = Total Costs."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"In managerial cost accounting at **{firm}**, which statement best defines the **Break-Even Point (BEP)**?"
    )

    options = [
        "The level of production output and sales where Total Revenue equals Total Costs (Total Fixed Costs + Total Variable Costs), resulting in zero net profit and zero net loss.",
        "The point where variable cost per unit equals selling price per unit.",
        "The maximum production capacity that factory machinery can physically achieve in one month.",
        "The point where closing inventory of finished goods reaches zero.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The level of production output and sales where Total Revenue equals Total Costs (Total Fixed Costs + Total Variable Costs), resulting in zero net profit and zero net loss."
    )

    worked = (
        f"**Definition of Break-Even Point (BEP)**\n\n"
        f"- **Core Concept**: $\\text{{Total Revenue}} = \\text{{Total Costs}}$. Net Profit = R0.\n"
        f"- **Above BEP**: The business operates in the **Profit Zone**; every additional unit sold generates net profit equal to contribution margin.\n"
        f"- **Below BEP**: The business operates in the **Loss Zone** because contribution margin has not yet covered total fixed overheads."
    )

    hints = make_hints(
        "What is profit at the break-even point?",
        "Zero profit and zero loss (Total Revenue = Total Costs).",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm)
    return finish("41_break_even_point_definition_and_concept", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Variable cost per unit determination."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    dm_u = r.choice([45, 60, 75])
    dl_u = r.choice([35, 45, 55])
    v_sell_u = r.choice([15, 20, 25])
    tot_vc_u = dm_u + dl_u + v_sell_u

    q_text = (
        f"At **{firm}**, the cost structure per unit of {prod} includes:\n"
        f"- Direct Raw Material per unit: **R{dm_u}**\n"
        f"- Direct Labour per unit: **R{dl_u}**\n"
        f"- Variable Selling Commission per unit: **R{v_sell_u}**\n"
        f"(Factory rent is fixed at R200 000). What is the total **Variable Cost per unit**?"
    )

    options = [
        f"R{tot_vc_u} (Direct Material + Direct Labour + Variable Selling)",
        f"R{dm_u + dl_u} (Production variable cost only)",
        f"R{tot_vc_u + 50}",
        f"R{dm_u}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{tot_vc_u} (Direct Material + Direct Labour + Variable Selling)")

    worked = (
        f"**Variable Cost per Unit Calculation**\n\n"
        f"- **Direct Material per unit**: R{dm_u}\n"
        f"- **Direct Labour per unit**: R{dl_u}\n"
        f"- **Variable Selling per unit**: R{v_sell_u}\n"
        f"- **Total Variable Cost per unit**: R{dm_u} + R{dl_u} + R{v_sell_u} = **R{tot_vc_u}**.\n\n"
        f"All costs that vary directly with each unit produced and sold are summed."
    )

    hints = make_hints(
        "Add together direct materials, direct labour, and variable selling commission per unit.",
        f"Evaluate R{dm_u} + R{dl_u} + R{v_sell_u} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, unit_vc=tot_vc_u)
    return finish("42_variable_cost_per_unit_determination", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Contribution margin per unit calculation: Selling Price - Variable Cost per unit."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    sp = r.choice([250, 300, 350, 400])
    vc = sp - r.choice([80, 100, 120, 150])
    contrib = sp - vc

    q_text = (
        f"**{firm}** sells each unit of {prod} at a selling price of **R{sp}**. "
        f"The total variable cost per unit is **R{vc}**. "
        f"What is the **Contribution Margin per unit**?"
    )

    options = [
        f"R{contrib}",
        f"R{sp + vc}",
        f"R{vc}",
        f"R{contrib * 2}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{contrib}")

    worked = (
        f"**Contribution Margin per Unit Calculation**\n\n"
        f"- **Formula**: $\\text{{Contribution Margin per unit}} = \\text{{Selling Price per unit}} - \\text{{Variable Cost per unit}}$\n"
        f"- **Calculation**: R{sp} - R{vc} = **R{contrib}** per unit.\n\n"
        f"Meaning: Each unit sold contributes R{contrib} towards covering total fixed costs; once fixed costs are covered, it becomes net profit."
    )

    hints = make_hints(
        "Subtract Variable Cost per unit from Selling Price per unit.",
        f"Evaluate R{sp} - R{vc} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, unit_price=sp, unit_vc=vc)
    return finish("43_contribution_margin_per_unit_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Break-even point in units formula: Total Fixed Costs / Contribution margin per unit."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    contrib = r.choice([100, 120, 150, 200])
    be_units = r.choice([1500, 2000, 2500, 3000])
    fixed_costs = be_units * contrib

    q_text = (
        f"At **{firm}**, Total Fixed Costs for the year are **{rand_fmt(fixed_costs)}**. "
        f"Each finished item generates a Contribution Margin of **R{contrib}** per unit. "
        f"What is the **Break-Even Point in units**?"
    )

    options = [
        f"{be_units:,} units",
        f"{be_units + 500:,} units",
        f"{be_units - 400:,} units",
        f"{be_units * 2:,} units",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{be_units:,} units")

    worked = (
        f"**Break-Even Point in Units Calculation**\n\n"
        f"- **Formula**: $\\text{{BEP (units)}} = \\frac{{\\text{{Total Fixed Costs}}}}{{\\text{{Contribution Margin per unit}}}}$\n"
        f"- **Calculation**: $\\frac{{{rand_fmt(fixed_costs)}}}{{R{contrib}}} = \\mathbf{{{be_units:,}\\text{{ units}}}}$.\n\n"
        f"The factory must produce and sell {be_units:,} units to cover all fixed costs."
    )

    hints = make_hints(
        f"Divide Total Fixed Costs ({rand_fmt(fixed_costs)}) by Contribution per unit (R{contrib}).",
        f"Evaluate {rand_fmt(fixed_costs)} / R{contrib} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, fixed_cost=fixed_costs, be_units=be_units)
    return finish("44_break_even_point_in_units_formula", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Margin of safety calculation: Actual Units - Break-Even Units."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    be_units = r.choice([2000, 2500, 3000])
    margin_units = r.choice([500, 750, 1000])
    actual_units = be_units + margin_units
    margin_pct = round(margin_units / actual_units * 100, 1)

    q_text = (
        f"**{firm}** produced and sold **{actual_units:,} units** of {prod} during the year. "
        f"The calculated Break-Even Point was **{be_units:,} units**. "
        f"What is the **Margin of Safety in units** and its percentage of actual sales?"
    )

    options = [
        f"{margin_units:,} units ({pct_fmt(margin_pct)})",
        f"{actual_units + be_units:,} units",
        f"{be_units:,} units",
        f"{margin_units:,} units (50,0%)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{margin_units:,} units ({pct_fmt(margin_pct)})")

    worked = (
        f"**Margin of Safety Calculation**\n\n"
        f"1. **Margin of Safety (Units)**: $\\text{{Actual Units}} - \\text{{Break-Even Units}}$\n"
        f"   {actual_units:,} - {be_units:,} = **{margin_units:,} units**\n"
        f"2. **Margin of Safety (%)**: $\\frac{{{margin_units:,}}}{{{actual_units:,}}} \\times 100 = \\mathbf{{{pct_fmt(margin_pct)}}}$\n\n"
        f"Interpretation: Sales can drop by {margin_units:,} units ({pct_fmt(margin_pct)}) before the firm begins incurring losses."
    )

    hints = make_hints(
        "Subtract Break-Even units from Actual units produced and sold.",
        f"Evaluate {actual_units:,} - {be_units:,} = {margin_units:,} units; ({margin_units:,} / {actual_units:,}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, be_units=be_units, actual_units=actual_units)
    return finish("45_margin_of_safety_units_and_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Calculating required production volume to achieve a target operating profit."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)
    fixed_costs = 360000
    contrib = 120
    target_profit = r.choice([120000, 180000, 240000])
    req_units = (fixed_costs + target_profit) // contrib

    q_text = (
        f"**{firm}** has Total Fixed Costs of **{rand_fmt(fixed_costs)}** and earns a Contribution Margin "
        f"of **R{contrib}** per unit. Management sets a target operating profit of **{rand_fmt(target_profit)}**. "
        f"How many units must the factory produce and sell to achieve this target profit?"
    )

    options = [
        f"{req_units:,} units (Fixed Costs + Target Profit divided by Contribution per unit)",
        f"{fixed_costs // contrib:,} units (Break-Even Units only)",
        f"{target_profit // contrib:,} units",
        f"{req_units + 1000:,} units",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{req_units:,} units (Fixed Costs + Target Profit divided by Contribution per unit)")

    worked = (
        f"**Required Volume for Target Profit**\n\n"
        f"- **Formula**: $\\text{{Target Output (units)}} = \\frac{{\\text{{Fixed Costs}} + \\text{{Target Profit}}}}{{\\text{{Contribution Margin per unit}}}}$\n"
        f"- **Calculation**: $\\frac{{{rand_fmt(fixed_costs)} + {rand_fmt(target_profit)}}}{{R{contrib}}} = \\frac{{{rand_fmt(fixed_costs + target_profit)}}}{{R{contrib}}} = \\mathbf{{{req_units:,}\\text{{ units}}}}$."
    )

    hints = make_hints(
        "Add target profit to fixed costs, then divide by contribution margin per unit.",
        f"Evaluate ({rand_fmt(fixed_costs)} + {rand_fmt(target_profit)}) / R{contrib} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm, fixed_cost=fixed_costs)
    return finish("46_target_operating_profit_required_production", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Sensitivity analysis: impact on break-even point when selling price or costs change."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"Due to rising electricity tariffs, **{firm}**'s Total Fixed Costs increase by 20%, "
        f"while selling prices and variable costs remain unchanged. "
        f"What direct impact does this fixed cost increase have on the **Break-Even Point**?"
    )

    options = [
        "The Break-Even Point in units increases by 20%, requiring the business to manufacture and sell more units simply to cover costs and avoid a loss.",
        "The Break-Even Point in units declines by 20% because costs are higher.",
        "The Contribution Margin per unit increases proportionally.",
        "There is zero effect on the Break-Even Point because output volume is independent of fixed costs.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "The Break-Even Point in units increases by 20%, requiring the business to manufacture and sell more units simply to cover costs and avoid a loss."
    )

    worked = (
        f"**Break-Even Sensitivity Analysis**\n\n"
        f"- **Formula**: $\\text{{BEP}} = \\frac{{\\text{{Fixed Costs}}}}{{\\text{{Contribution Margin}}}}$\n"
        f"- **Relationship**: Break-even units vary in direct proportion to Total Fixed Costs.\n"
        f"- **Impact**: When fixed costs rise, more contribution margins are required to cover them, shifting the BEP to the right."
    )

    hints = make_hints(
        "If your rent and fixed costs go up, do you need to sell more units or fewer units to break even?",
        "You must sell more units; higher fixed costs increase the break-even volume.",
        worked,
    )

    d_spec = build_break_even_chart_svg(r, business_name=firm)
    return finish("47_sensitivity_analysis_impact_of_cost_or_price_changes", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Internal controls in manufacturing: raw material requisitions, clock cards, scrap control."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"An internal audit of **{firm}** discovers significant unexplained raw material shrinkage "
        f"and excessive overtime payments. Which combination of **internal control procedures** "
        f"is most effective in eliminating material theft and payroll fabrication in a factory?"
    )

    options = [
        "Enforcing pre-numbered, supervisor-authorized Raw Material Requisition Vouchers before stores are released, alongside biometric clock-in card machines with supervisor overtime pre-approval.",
        "Allowing factory workers to enter raw material store rooms freely to prevent assembly line pauses.",
        "Eliminating physical stock counts and relying exclusively on automated computer estimates.",
        "Paying all production workers cash wage advances on demand without recording time records.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Enforcing pre-numbered, supervisor-authorized Raw Material Requisition Vouchers before stores are released, alongside biometric clock-in card machines with supervisor overtime pre-approval."
    )

    worked = (
        f"**Internal Controls in a Manufacturing Environment**\n\n"
        f"- **Material Control**: Raw materials must only leave the storeroom upon receipt of an authorized, pre-numbered **Raw Material Requisition Form** signed by the factory foreman.\n"
        f"- **Labour Control**: Biometric time clocks prevent 'buddy-punching' (clocking for friends); overtime must be pre-authorized in writing by supervisors."
    )

    hints = make_hints(
        "How can a factory manager stop workers from stealing raw materials and cheating on overtime hours?",
        "Use requisition vouchers signed by supervisors, and biometric time clocks.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("48_internal_controls_in_manufacturing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Ethical issues in manufacturing: substandard materials, toxic waste disposal, worker safety."""
    r = random.Random(seed)
    firm, prod, _ = pick(r, MANUFACTURERS)

    q_text = (
        f"To reduce Direct Material Costs and boost short-term profits, the production manager at **{firm}** "
        f"substitutes industrial safety leather with cheap, defective synthetic fabric that fails national safety standards, "
        f"and secretly dumps toxic chemical dye effluent into a nearby municipal river. "
        f"How does this conduct violate King IV principles and South African legislation?"
    )

    options = [
        "Violates the King IV principle of Responsibility (endangering consumer safety and breaching the National Environmental Management Act), exposing the firm to severe product liability claims, heavy criminal fines, and catastrophic reputational ruin.",
        "It represents acceptable cost-reduction engineering under IFRS manufacturing rules provided the finished safety boots appear visually identical to the certified premium model.",
        "It is ethically and legally permissible under King IV corporate citizenship guidelines as long as the factory donates 5% of its cost savings to local municipal parks.",
        "It constitutes legitimate tax-avoidance planning under the Income Tax Act because reducing direct material costs lowers taxable manufacturing gross profit.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Violates the King IV principle of Responsibility (endangering consumer safety and breaching the National Environmental Management Act), exposing the firm to severe product liability claims, heavy criminal fines, and catastrophic reputational ruin."
    )

    worked = (
        f"**Ethics & Environmental Responsibility in Manufacturing**\n\n"
        f"- **Product Safety**: Selling substandard safety boots endangers worker lives, violating consumer protection laws and ethics.\n"
        f"- **Environmental Crimes**: Illegal dumping of toxic waste violates the National Environmental Management Act (NEMA).\n"
        f"- **Triple Bottom Line (King IV)**: Sustainable business requires ethical stewardship of **People, Planet, and Profit**."
    )

    hints = make_hints(
        "Is it ethical to cut costs by using dangerous materials or dumping toxic waste in rivers?",
        "No; it violates King IV Responsibility, environmental legislation, and consumer safety laws.",
        worked,
    )

    d_spec = build_cost_classification_wheel_svg(r, business_name=firm)
    return finish("49_ethical_issues_in_manufacturing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: compiling Notes 1, 2, 3, Production Cost Statement & Break-Even audit."""
    r = random.Random(seed)
    firm, prod, city = pick(r, MANUFACTURERS)
    dm = 450000
    dl = 350000
    foc = 200000
    tmc = dm + dl + foc  # 1 000 000
    wip_open = 50000
    wip_close = 30000
    pcfg = tmc + wip_open - wip_close  # 1 020 000
    units = 10000
    unit_cost = pcfg / units  # 102
    fixed_costs = foc + 100000  # 300 000
    contrib_unit = 50
    be_units = fixed_costs // contrib_unit  # 6 000 units

    q_text = (
        f"**Master Case**: Comprehensive audit review for **{firm}** in {city} (manufactured {units:,} units of {prod}):\n"
        f"- Direct Material Cost (Note 1): **{rand_fmt(dm)}**\n"
        f"- Direct Labour Cost (Note 2): **{rand_fmt(dl)}**\n"
        f"- Factory Overhead Cost (Note 3): **{rand_fmt(foc)}**\n"
        f"- Work-in-Process: Opening **{rand_fmt(wip_open)}** | Closing **{rand_bracket_fmt(wip_close)}**\n"
        f"What is the **Cost of Finished Goods Produced (PCFG)** and the **Unit Cost of Production**?"
    )

    options = [
        f"PCFG: {rand_fmt(pcfg)} | Unit Cost: R{unit_cost:.2f}".replace(".", ","),
        f"PCFG: {rand_fmt(tmc)} | Unit Cost: R{tmc / units:.2f}".replace(".", ","),
        f"PCFG: {rand_fmt(pcfg - 50000)} | Unit Cost: R95,00",
        f"PCFG: {rand_fmt(dm + dl)} | Unit Cost: R80,00",
    ]
    r.shuffle(options)
    target_ans = f"PCFG: {rand_fmt(pcfg)} | Unit Cost: R{unit_cost:.2f}".replace(".", ",")
    ans_idx = options.index(target_ans)

    worked = (
        f"**Master Manufacturing Audit Review**\n\n"
        f"1. **Primary Cost**: {rand_fmt(dm)} (DM) + {rand_fmt(dl)} (DL) = **{rand_fmt(dm + dl)}**\n"
        f"2. **Total Manufacturing Cost**: {rand_fmt(dm + dl)} + {rand_fmt(foc)} (FOC) = **{rand_fmt(tmc)}**\n"
        f"3. **WIP Adjustment**: {rand_fmt(tmc)} + {rand_fmt(wip_open)} (Opening) - {rand_fmt(wip_close)} (Closing) = **{rand_fmt(pcfg)}** (PCFG)\n"
        f"4. **Unit Cost of Production**: $\\frac{{{rand_fmt(pcfg)}}}{{{units:,}\\text{{ units}}}} = \\mathbf{{R{unit_cost:.2f}}}$ per unit.".replace(".", ",")
    )

    hints = make_hints(
        "Calculate Total Manufacturing Cost first (DM + DL + FOC), then adjust for Opening and Closing WIP.",
        f"Evaluate {rand_fmt(tmc)} + {rand_fmt(wip_open)} - {rand_fmt(wip_close)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_production_cost_flow_svg(r, business_name=firm, direct_mat=dm, direct_lab=dl, factory_oh=foc, wip_open=wip_open, wip_close=wip_close)
    return finish("50_master_case_full_production_cost_and_breakeven_audit", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_depreciation_on_factory_plant_and_machinery": arch_26,
    "27_factory_repairs_and_maintenance_on_machinery": arch_27,
    "28_compiling_factory_overhead_cost_note_3": arch_28,
    "29_total_manufacturing_cost_calculation": arch_29,
    "30_work_in_process_wip_opening_and_closing_adjustment": arch_30,
    "31_production_cost_of_finished_goods_calculation": arch_31,
    "32_compiling_full_production_cost_statement": arch_32,
    "33_unit_cost_of_production_calculation": arch_33,
    "34_unit_cost_breakdown_dm_dl_foc": arch_34,
    "35_cost_of_finished_goods_sold_calculation": arch_35,
    "36_short_form_income_statement_manufacturing": arch_36,
    "37_fixed_cost_per_unit_economies_of_scale": arch_37,
    "38_variable_cost_per_unit_constant_behavior": arch_38,
    "39_reconstructing_production_volume_from_unit_costs": arch_39,
    "40_multi_product_overhead_allocation": arch_40,
    "41_break_even_point_definition_and_concept": arch_41,
    "42_variable_cost_per_unit_determination": arch_42,
    "43_contribution_margin_per_unit_calculation": arch_43,
    "44_break_even_point_in_units_formula": arch_44,
    "45_margin_of_safety_units_and_percentage": arch_45,
    "46_target_operating_profit_required_production": arch_46,
    "47_sensitivity_analysis_impact_of_cost_or_price_changes": arch_47,
    "48_internal_controls_in_manufacturing": arch_48,
    "49_ethical_issues_in_manufacturing": arch_49,
    "50_master_case_full_production_cost_and_breakeven_audit": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

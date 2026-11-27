"""Grade 11 Accounting Term 2 Topic 9: Analysis and Interpretation of Financial Statements — Archetypes 01 to 25.

Covers:
- Profitability & Operating Efficiency Ratios (01–10)
- Liquidity Ratios & Working Capital Cycle (11–20)
- Solvency, Gearing & Financial Leverage (21–25)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Analysis and Intepretation of financial statements.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.term2.analysis_interpretation_common import (
    BUSINESS_NAMES,
    build_liquidity_thermometer_gauge_svg,
    build_profitability_cascade_waterfall_svg,
    build_working_capital_cycle_timeline_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    ratio_fmt,
    shuffle_options,
)


# =====================================================================
# 01–10: PROFITABILITY & OPERATING EFFICIENCY RATIOS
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


def arch_01(seed: int, **kw: Any) -> Dict[str, Any]:
    """01: % Gross profit on sales (Gross margin): (Gross Profit / Sales) * 100."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)
    sales = r.randint(80, 150) * 10000
    gp_pct = pick(r, [30.0, 35.0, 40.0, 45.0, 50.0])
    gp = int(round(sales * gp_pct / 100))
    cos = sales - gp

    q = (
        f"**{biz}** ({city}) extracts the following trading figures from its Income Statement:\n"
        f"- Sales Turnover: {rand_fmt(sales)}\n"
        f"- Cost of Sales: {rand_fmt(cos)}\n"
        f"- Gross Profit: {rand_fmt(gp)}\n"
        f"Calculate the **% Gross Profit on Sales (Gross Margin)**."
    )
    ans_str = pct_fmt(gp_pct)
    wrongs = [
        pct_fmt(gp_pct + 12.0),
        pct_fmt(max(5.0, gp_pct - 10.0)),
        pct_fmt((gp / cos) * 100),  # Markup on cost
        pct_fmt((cos / sales) * 100),
        pct_fmt(gp_pct + 18.0),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**% Gross Profit on Sales (Gross Margin)**\n\n"
        f"- Formula: $\\frac{{\\text{{Gross Profit}}}}{{\\text{{Sales}}}} \\times 100$\n"
        f"- Calculation: $\\frac{{{rand_fmt(gp)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"This indicates that for every R100 of sales generated, the business earned {rand_fmt(gp_pct)} in gross profit "
        f"before covering operating expenses."
    )
    h = make_hints(
        "Divide Gross Profit by Sales Turnover and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(gp)} / {rand_fmt(sales)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, cos, int(sales * 0.15), gp - int(sales * 0.15))
    return finish("01_gross_profit_on_sales_percentage_margin", q, opts, ai, worked, h, d)


def arch_02(seed: int, **kw: Any) -> Dict[str, Any]:
    """02: % Gross profit on cost of sales (Markup %): (Gross Profit / Cost of Sales) * 100."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cos = r.randint(40, 80) * 10000
    markup_pct = pick(r, [50.0, 60.0, 75.0, 80.0, 100.0])
    gp = int(round(cos * markup_pct / 100))
    sales = cos + gp

    q = (
        f"**{biz}** recorded Cost of Sales of {rand_fmt(cos)} and achieved Sales Turnover of {rand_fmt(sales)}, "
        f"yielding a Gross Profit of {rand_fmt(gp)}. "
        f"Calculate the **% Markup achieved on Cost of Sales**."
    )
    ans_str = pct_fmt(markup_pct)
    wrongs = [
        pct_fmt((gp / sales) * 100),  # Gross margin on sales
        pct_fmt(markup_pct - 15.0),
        pct_fmt(markup_pct + 20.0),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**% Gross Profit on Cost of Sales (Markup %)**\n\n"
        f"- Formula: $\\frac{{\\text{{Gross Profit}}}}{{\\text{{Cost of Sales}}}} \\times 100$\n"
        f"- Calculation: $\\frac{{{rand_fmt(gp)}}}{{{rand_fmt(cos)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"*Distinction*: Markup is calculated on **Cost of Sales**, whereas Gross Margin is calculated on **Sales**."
    )
    h = make_hints(
        "Divide Gross Profit by Cost of Sales (NOT Sales) and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(gp)} / {rand_fmt(cos)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, cos, int(sales * 0.15), gp - int(sales * 0.15))
    return finish("02_gross_profit_on_cost_of_sales_markup_percentage", q, opts, ai, worked, h, d)


def arch_03(seed: int, **kw: Any) -> Dict[str, Any]:
    """03: % Net profit on sales: (Net Profit / Sales) * 100."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    sales = r.randint(100, 200) * 10000
    np_pct = pick(r, [12.0, 15.0, 18.0, 20.0, 22.0])
    net_profit = int(round(sales * np_pct / 100))

    q = (
        f"The audited financial statements of **{biz}** reflect Total Sales of {rand_fmt(sales)} "
        f"and a final Net Profit for the year of {rand_fmt(net_profit)}. "
        f"Calculate the **% Net Profit on Sales**."
    )
    ans_str = pct_fmt(np_pct)
    wrongs = [
        pct_fmt(np_pct + 8.0),
        pct_fmt(np_pct - 5.0),
        pct_fmt((net_profit / (sales - net_profit)) * 100),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**% Net Profit on Sales (Net Margin)**\n\n"
        f"- Formula: $\\frac{{\\text{{Net Profit for Year}}}}{{\\text{{Sales}}}} \\times 100$\n"
        f"- Calculation: $\\frac{{{rand_fmt(net_profit)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"This indicates that {rand_fmt(np_pct)} of every R100 turnover remains as bottom-line profit for the partners."
    )
    h = make_hints(
        "Divide Net Profit by Sales and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(net_profit)} / {rand_fmt(sales)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, int(sales * 0.55), int(sales * 0.25), net_profit)
    return finish("03_net_profit_on_sales_percentage_margin", q, opts, ai, worked, h, d)


def arch_04(seed: int, **kw: Any) -> Dict[str, Any]:
    """04: % Operating expenses on sales: (Operating Expenses / Sales) * 100."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    sales = r.randint(90, 180) * 10000
    opex_pct = pick(r, [18.0, 20.0, 24.0, 25.0, 28.0])
    opex = int(round(sales * opex_pct / 100))

    q = (
        f"For the year ended 28 February, **{biz}** recorded Total Operating Expenses of {rand_fmt(opex)} "
        f"on Total Sales Turnover of {rand_fmt(sales)}. "
        f"Calculate the **% Operating Expenses on Sales**."
    )
    ans_str = pct_fmt(opex_pct)
    wrongs = [
        pct_fmt(opex_pct + 6.0),
        pct_fmt(opex_pct - 4.0),
        pct_fmt((opex / (sales - opex)) * 100),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**% Operating Expenses on Sales**\n\n"
        f"- Formula: $\\frac{{\\text{{Operating Expenses}}}}{{\\text{{Sales}}}} \\times 100$\n"
        f"- Calculation: $\\frac{{{rand_fmt(opex)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"A lower operating expense ratio indicates superior overhead cost control."
    )
    h = make_hints(
        "Divide Operating Expenses by Sales and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(opex)} / {rand_fmt(sales)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, int(sales * 0.55), opex, int(sales * 0.15))
    return finish("04_operating_expenses_on_sales_percentage", q, opts, ai, worked, h, d)


def arch_05(seed: int, **kw: Any) -> Dict[str, Any]:
    """05: % Operating profit on sales: (Operating Profit / Sales) * 100."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    sales = r.randint(120, 220) * 10000
    op_profit_pct = pick(r, [16.0, 18.0, 20.0, 22.0])
    op_profit = int(round(sales * op_profit_pct / 100))

    q = (
        f"**{biz}** achieved an Operating Profit (profit before interest income and financing costs) of {rand_fmt(op_profit)} "
        f"on Sales of {rand_fmt(sales)}. "
        f"Calculate the **% Operating Profit on Sales**."
    )
    ans_str = pct_fmt(op_profit_pct)
    wrongs = [
        pct_fmt(op_profit_pct + 7.5),
        pct_fmt(max(3.0, op_profit_pct - 4.5)),
        pct_fmt((op_profit / (sales - op_profit)) * 100),
        pct_fmt(op_profit_pct + 11.0),
        pct_fmt(max(2.0, op_profit_pct - 8.0)),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**% Operating Profit on Sales**\n\n"
        f"- Formula: $\\frac{{\\text{{Operating Profit}}}}{{\\text{{Sales}}}} \\times 100$\n"
        f"- Calculation: $\\frac{{{rand_fmt(op_profit)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"This evaluates pure core trading performance before financing structure impacts."
    )
    h = make_hints(
        "Divide Operating Profit by Sales Turnover and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(op_profit)} / {rand_fmt(sales)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, int(sales * 0.55), int(sales * 0.25), op_profit)
    return finish("05_operating_profit_on_sales_percentage", q, opts, ai, worked, h, d)


def arch_06(seed: int, **kw: Any) -> Dict[str, Any]:
    """06: Markup achieved vs budgeted markup: diagnosing deviations."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    target_markup = pick(r, [60.0, 75.0, 80.0])
    actual_markup = target_markup - pick(r, [12.0, 15.0, 18.0])

    q = (
        f"**{biz}** ({city}) budgeted for a markup of **{pct_fmt(target_markup)} on cost**, "
        f"but only achieved an actual markup of **{pct_fmt(actual_markup)} on cost** for the year. "
        f"Which combination of factors best explains why the achieved markup fell short of the budgeted target?"
    )
    correct = (
        "Trade discounts granted to bulk buyers, seasonal promotional discount sales, and unrecorded trading stock shrinkage/theft."
    )
    wrongs = [
        "Increases in commercial bank interest rates on the mortgage bond and advertising rate hikes.",
        "Partner cash drawings exceeding the partnership agreement allowance.",
        "Vehicles depreciating on the straight-line method instead of diminishing balance.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Causes of Markup Shortfall**\n\n"
        + md_table(
            ["Valid Ground / Cause", "Impact on Markup Ratio"],
            [
                ["Trade Discounts & Price Cuts", "Reduces selling prices without lowering cost of sales"],
                ["End-of-Season Clearances", "Goods sold below official price list to move old stock"],
                ["Inventory Shrinkage & Shoplifting", "Cost of sales remains high while sale revenue is lost"],
                ["Supplier Price Increases", "Inventory costs rose without immediate retail price increases"],
            ],
        )
    )
    h = make_hints(
        "What factors affect the gap between purchase cost and selling price?",
        "Discounts, promotions, price cuts, and stock losses directly lower achieved markup.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1000000, 600000, 250000, 150000)
    return finish("06_markup_achieved_versus_budgeted_variance_diagnosis", q, opts, ai, worked, h, d)


def arch_07(seed: int, **kw: Any) -> Dict[str, Any]:
    """07: Expense control analysis: Identifying expenses exceeding inflation benchmarks."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inflation_rate = 6.0
    prior_elec = 40000
    curr_elec = int(round(prior_elec * 1.25))  # 25% increase
    elec_inc = 25.0

    q = (
        f"The official CPI inflation rate for the year was **{pct_fmt(inflation_rate)}**. "
        f"In **{biz}**, Electricity and Water increased from {rand_fmt(prior_elec)} to {rand_fmt(curr_elec)} ({pct_fmt(elec_inc)} increase), "
        f"while Sales increased by only {pct_fmt(inflation_rate)}. "
        f"What management conclusion and internal control action is warranted?"
    )
    correct = (
        f"Poor expense control: electricity increased by {pct_fmt(elec_inc)} (far exceeding {pct_fmt(inflation_rate)} inflation); "
        f"management must conduct an energy audit, fix water leaks, and install timer switches."
    )
    wrongs = [
        f"Excellent expense control: electricity increased in line with normal seasonal trends.",
        f"The partners should increase their capital contributions to absorb the municipal tariff increases.",
        f"The electricity bill must be capitalised to Land and Buildings to remove it from the Income Statement.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Overhead Expense Control Evaluation**\n\n"
        f"- Inflation Benchmark: {pct_fmt(inflation_rate)}\n"
        f"- Electricity Increase: $\\frac{{{curr_elec} - {prior_elec}}}{{{prior_elec}}} \\times 100 = \\mathbf{{{pct_fmt(elec_inc)}}}$\n"
        f"- Deviation: +{pct_fmt(elec_inc - inflation_rate)} above general inflation.\n"
        f"- **Remedial Action**: Operational inspection, checking meter accuracy, and introducing strict energy-saving protocols."
    )
    h = make_hints(
        "Compare the percentage increase of the expense with the inflation rate.",
        f"A {pct_fmt(elec_inc)} increase against {pct_fmt(inflation_rate)} inflation indicates significant overspending.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1200000, 700000, curr_elec * 4, 180000)
    return finish("07_overhead_expense_control_inflation_benchmark_analysis", q, opts, ai, worked, h, d)


def arch_08(seed: int, **kw: Any) -> Dict[str, Any]:
    """08: Impact of changes in selling price on turnover volume and net profit."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"To stimulate sales during an economic downturn, the partners of **{biz}** decided to reduce selling prices by 10%. "
        f"Although the physical quantity of goods sold increased by 15%, Net Profit dropped by 18%. "
        f"Why did the price reduction strategy fail to increase net profit?"
    )
    correct = (
        "The 15% increase in volume was insufficient to compensate for the reduced gross margin per unit, "
        "while fixed overhead expenses remained unchanged."
    )
    wrongs = [
        "The business was forced to pay higher VAT rates to SARS on the increased volume of sales.",
        "The commercial bank charged punitive penalty interest on all discounted cash transactions.",
        "The debtors collection period automatically doubled due to the price discount.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Price Elasticity and Profitability Analysis**\n\n"
        + md_table(
            ["Strategic Action", "Operational Result", "Impact on Net Profit"],
            [
                ["10% Price Cut", "Lower Gross Margin per unit", "Direct downward pressure on profit"],
                ["15% Volume Gain", "Higher units sold", "Did not cover the margin shortfall"],
                ["Fixed Overheads", "Rent, salaries, insurance unchanged", "Absorbed a larger fraction of gross profit"],
            ],
        )
    )
    h = make_hints(
        "Does selling more items at a much lower margin always produce higher total profit?",
        "If volume growth cannot make up for lost margin per unit, net profit declines.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1000000, 650000, 250000, 100000)
    return finish("08_selling_price_volume_elasticity_net_profit_tradeoff", q, opts, ai, worked, h, d)


def arch_09(seed: int, **kw: Any) -> Dict[str, Any]:
    """09: Reconstructing missing Income Statement line items from profitability ratios."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    sales = r.randint(120, 200) * 10000
    gp_margin = 40.0
    gp = int(round(sales * gp_margin / 100))
    cos = sales - gp

    q = (
        f"In **{biz}**, Total Sales for the year amounted to **{rand_fmt(sales)}**. "
        f"The gross margin (% Gross Profit on Sales) was maintained at **{pct_fmt(gp_margin)}**. "
        f"Calculate the **Cost of Sales** figure for the year."
    )
    ans_str = rand_fmt(cos)
    wrongs = [
        rand_fmt(gp),
        rand_fmt(int(round(sales * 0.65))),
        rand_fmt(cos - 40000),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Reconstructing Cost of Sales from Gross Margin**\n\n"
        f"- Formula: Gross Profit = Sales $\\times$ {pct_fmt(gp_margin)} = {rand_fmt(sales)} $\\times$ 0.40 = {rand_fmt(gp)}\n"
        f"- Cost of Sales = Sales - Gross Profit = {rand_fmt(sales)} - {rand_fmt(gp)} = **{ans_str}**\n\n"
        f"Alternatively: Cost of Sales = Sales $\\times$ (100% - {pct_fmt(gp_margin)}) = {rand_fmt(sales)} $\\times$ 60% = **{ans_str}**."
    )
    h = make_hints(
        "If gross profit is 40% of sales, cost of sales must be the remaining 60% of sales.",
        f"Evaluate Cost of Sales = {rand_fmt(sales)} x 60% carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, sales, cos, int(sales * 0.20), gp - int(sales * 0.20))
    return finish("09_reconstructing_cost_of_sales_from_gross_margin", q, opts, ai, worked, h, d)


def arch_10(seed: int, **kw: Any) -> Dict[str, Any]:
    """10: Evaluating profitability trends across 3 consecutive financial years."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    gp_y1, gp_y2, gp_y3 = 45.0, 42.0, 38.0
    np_y1, np_y2, np_y3 = 20.0, 16.0, 11.0

    q = (
        f"**{biz}** ({partners}) reviews its 3-year profitability trend:\n"
        f"- Year 1: Gross margin {pct_fmt(gp_y1)} | Net margin {pct_fmt(np_y1)}\n"
        f"- Year 2: Gross margin {pct_fmt(gp_y2)} | Net margin {pct_fmt(np_y2)}\n"
        f"- Year 3: Gross margin {pct_fmt(gp_y3)} | Net margin {pct_fmt(np_y3)}\n"
        f"What trend is evident and what core financial problem must the partners address?"
    )
    correct = (
        "Persistent downward trend in both gross and net profit margins; "
        "the business faces eroding pricing power/higher procurement costs and escalating overhead expense ratios."
    )
    wrongs = [
        "Consistent improvement in operating efficiency resulting from successful expansion policies.",
        "The business is highly profitable and should increase partner drawings immediately.",
        "The trend is healthy because lower percentages mean lower tax liabilities to SARS.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Three-Year Profitability Trend Analysis**\n\n"
        + md_table(
            ["Indicator", "Year 1", "Year 2", "Year 3", "Three-Year Trend"],
            [
                ["Gross Profit on Sales", pct_fmt(gp_y1), pct_fmt(gp_y2), pct_fmt(gp_y3), "**Declining (Erosion of gross margin)**"],
                ["Net Profit on Sales", pct_fmt(np_y1), pct_fmt(np_y2), pct_fmt(np_y3), "**Severe Decline (Profitability squeeze)**"],
            ],
        )
    )
    h = make_hints(
        "Look at the direction of both margins over the 3 years.",
        "Both are steadily falling, indicating worsening profitability and cost control.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1200000, 744000, 324000, 132000)
    return finish("10_three_year_profitability_trend_evaluation", q, opts, ai, worked, h, d)


# =====================================================================
# 11–20: LIQUIDITY RATIOS & WORKING CAPITAL CYCLE
# =====================================================================

def arch_11(seed: int, **kw: Any) -> Dict[str, Any]:
    """11: Current ratio calculation: Current Assets : Current Liabilities (norm 2:1)."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    cl = r.randint(20, 50) * 10000
    cr_val = pick(r, [1.5, 1.8, 2.0, 2.2, 2.5])
    ca = int(round(cl * cr_val))

    q = (
        f"The balance sheet of **{biz}** reflects Total Current Assets of {rand_fmt(ca)} "
        f"and Total Current Liabilities of {rand_fmt(cl)}. "
        f"Calculate the **Current Ratio** (expressed as X:1)."
    )
    ans_str = ratio_fmt(cr_val)
    wrongs = [
        ratio_fmt(cr_val - 0.7),
        ratio_fmt(cr_val + 0.8),
        ratio_fmt(cl / ca),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Current Ratio Calculation**\n\n"
        f"- Formula: $\\frac{{\\text{{Current Assets}}}}{{\\text{{Current Liabilities}}}} : 1$\n"
        f"- Calculation: $\\frac{{{rand_fmt(ca)}}}{{{rand_fmt(cl)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"Standard South African curriculum norm: **2:1**. "
        f"This means the business has {rand_fmt(cr_val)} of liquid assets for every R1 of short-term debt."
    )
    h = make_hints(
        "Divide Current Assets by Current Liabilities and format as X:1.",
        f"Evaluate Calculation: {rand_fmt(ca)} / {rand_fmt(cl)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, cr_val, cr_val * 0.55, biz)
    return finish("11_current_ratio_calculation_and_norm_comparison", q, opts, ai, worked, h, d)


def arch_12(seed: int, **kw: Any) -> Dict[str, Any]:
    """12: Acid-test ratio (Quick ratio): (Current Assets - Inventories) : Current Liabilities (norm 1:1)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cl = r.randint(25, 60) * 10000
    at_val = pick(r, [0.8, 1.0, 1.1, 1.2, 1.4])
    quick_assets = int(round(cl * at_val))
    inventory = r.randint(15, 35) * 10000
    ca = quick_assets + inventory

    q = (
        f"**{biz}** presents the following balance sheet balances at year-end:\n"
        f"- Total Current Assets: {rand_fmt(ca)}\n"
        f"- Inventories (Trading Stock & Consumables): {rand_fmt(inventory)}\n"
        f"- Current Liabilities: {rand_fmt(cl)}\n"
        f"Calculate the **Acid-Test Ratio** (expressed as X:1)."
    )
    ans_str = ratio_fmt(at_val)
    wrongs = [
        ratio_fmt(at_val + 0.6),
        ratio_fmt(max(0.2, at_val - 0.3)),
        ratio_fmt(ca / cl),  # Current ratio mistake
        ratio_fmt(at_val + 0.9),
        ratio_fmt(max(0.1, at_val - 0.5)),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Acid-Test Ratio (Quick Ratio) Calculation**\n\n"
        f"- Formula: $\\frac{{\\text{{Current Assets}} - \\text{{Inventories}}}}{{\\text{{Current Liabilities}}}} : 1$\n"
        f"- Quick Assets: {rand_fmt(ca)} - {rand_fmt(inventory)} = {rand_fmt(quick_assets)}\n"
        f"- Calculation: $\\frac{{{rand_fmt(quick_assets)}}}{{{rand_fmt(cl)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"Standard South African curriculum norm: **1:1**. "
        f"Inventories are excluded because they cannot be converted into cash immediately without a sale."
    )
    h = make_hints(
        "Subtract Inventories from Current Assets before dividing by Current Liabilities.",
        f"Evaluate Quick Assets = {rand_fmt(ca)} - {rand_fmt(inventory)} = {rand_fmt(quick_assets)}. Ratio carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, ca / cl, at_val, biz)
    return finish("12_acid_test_ratio_calculation_and_norm_comparison", q, opts, ai, worked, h, d)


def arch_13(seed: int, **kw: Any) -> Dict[str, Any]:
    """13: Net working capital calculation: Current Assets - Current Liabilities."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    ca = r.randint(60, 120) * 10000
    cl = r.randint(30, 60) * 10000
    nwc = ca - cl

    q = (
        f"**{biz}** ({partners}) reports Current Assets of {rand_fmt(ca)} and Current Liabilities of {rand_fmt(cl)}. "
        f"Calculate the business's **Net Working Capital**."
    )
    ans_str = rand_fmt(nwc)
    wrongs = [
        rand_fmt(ca + cl),
        rand_fmt(ca),
        rand_fmt(nwc - 50000),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Net Working Capital Calculation**\n\n"
        f"- Formula: Net Working Capital = Current Assets - Current Liabilities\n"
        f"- Calculation: {rand_fmt(ca)} - {rand_fmt(cl)} = **{ans_str}**\n\n"
        f"A positive working capital of {ans_str} confirms that short-term operating assets "
        f"are sufficient to satisfy all short-term debts with a safety buffer."
    )
    h = make_hints(
        "Subtract Current Liabilities from Current Assets.",
        f"Evaluate {rand_fmt(ca)} - {rand_fmt(cl)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, ca / cl, (ca - 200000) / cl, biz)
    return finish("13_net_working_capital_buffer_calculation", q, opts, ai, worked, h, d)


def arch_14(seed: int, **kw: Any) -> Dict[str, Any]:
    """14: Stock turnover rate: Cost of Sales / Average Inventories (times per year)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    avg_stock = r.randint(15, 30) * 10000
    turns = pick(r, [4.0, 5.0, 6.0, 8.0, 10.0])
    cos = int(round(avg_stock * turns))

    q = (
        f"**{biz}** recorded Cost of Sales of {rand_fmt(cos)} for the year. "
        f"The average merchandise inventory held during the period was {rand_fmt(avg_stock)}. "
        f"Calculate the **Stock Turnover Rate** (number of times stock is replaced per year)."
    )
    ans_str = f"{turns:.1f} times".replace(".", ",")
    wrongs = [
        f"{(turns - 2.0):.1f} times".replace(".", ","),
        f"{(turns + 2.5):.1f} times".replace(".", ","),
        f"{pct_fmt(turns * 10)}",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Stock Turnover Rate**\n\n"
        f"- Formula: $\\frac{{\\text{{Cost of Sales}}}}{{\\text{{Average Inventories}}}}$\n"
        f"- Calculation: $\\frac{{{rand_fmt(cos)}}}{{{rand_fmt(avg_stock)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"A higher turnover rate indicates rapid sales velocity and reduced risk of stock obsolescence."
    )
    h = make_hints(
        "Divide Cost of Sales by Average Inventory.",
        f"Evaluate Calculation: {rand_fmt(cos)} / {rand_fmt(avg_stock)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, int(365 / turns), 35, 60, biz)
    return finish("14_stock_turnover_rate_annual_velocity", q, opts, ai, worked, h, d)


def arch_15(seed: int, **kw: Any) -> Dict[str, Any]:
    """15: Stock holding period in days: (Average Inventories / Cost of Sales) * 365."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cos = 1200000
    days = pick(r, [45, 60, 73, 90])
    avg_stock = int(round(cos * days / 365))

    q = (
        f"**{biz}** held an average trading stock of {rand_fmt(avg_stock)} and recorded Cost of Sales of {rand_fmt(cos)}. "
        f"Calculate the **Stock Holding Period in days** (using a 365-day year)."
    )
    ans_str = f"{days} days"
    wrongs = [
        f"{days + 25} days",
        f"{days - 18} days",
        f"{int(round(days * 1.5))} days",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Stock Holding Period in Days**\n\n"
        f"- Formula: $\\frac{{\\text{{Average Inventories}}}}{{\\text{{Cost of Sales}}}} \\times 365$\n"
        f"- Calculation: $\\frac{{{rand_fmt(avg_stock)}}}{{{rand_fmt(cos)}}} \\times 365 = \\mathbf{{{ans_str}}}$\n\n"
        f"On average, goods remain in the warehouse for {days} days before being sold."
    )
    h = make_hints(
        "Divide Average Inventory by Cost of Sales and multiply by 365.",
        f"Evaluate Calculation: ({rand_fmt(avg_stock)} / {rand_fmt(cos)}) x 365 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, days, 35, 60, biz)
    return finish("15_stock_holding_period_in_days_calculation", q, opts, ai, worked, h, d)


def arch_16(seed: int, **kw: Any) -> Dict[str, Any]:
    """16: Debtors collection period in days: (Average Debtors / Credit Sales) * 365 (benchmark 30 days)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    credit_sales = 1460000  # convenient for 365
    days = pick(r, [30, 40, 45, 50, 60])
    avg_debtors = int(round(credit_sales * days / 365))

    q = (
        f"**{biz}** had Credit Sales of {rand_fmt(credit_sales)} for the year. "
        f"The average Debtors Control balance was {rand_fmt(avg_debtors)}. "
        f"Calculate the **Debtors Collection Period in days**."
    )
    ans_str = f"{days} days"
    wrongs = [
        f"{days + 15} days",
        f"{days - 10} days",
        f"{days + 30} days",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Debtors Collection Period**\n\n"
        f"- Formula: $\\frac{{\\text{{Average Debtors}}}}{{\\text{{Credit Sales}}}} \\times 365$\n"
        f"- Calculation: $\\frac{{{rand_fmt(avg_debtors)}}}{{{rand_fmt(credit_sales)}}} \\times 365 = \\mathbf{{{ans_str}}}$\n\n"
        f"Standard commercial credit terms are **30 days**. "
        f"{'Debtors are paying strictly on time.' if days <= 30 else 'Debtors are taking longer than agreed terms to settle.'}"
    )
    h = make_hints(
        "Divide Average Debtors by Credit Sales and multiply by 365.",
        f"Evaluate Calculation: ({rand_fmt(avg_debtors)} / {rand_fmt(credit_sales)}) x 365 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 45, days, 60, biz)
    return finish("16_debtors_collection_period_in_days_benchmark", q, opts, ai, worked, h, d)


def arch_17(seed: int, **kw: Any) -> Dict[str, Any]:
    """17: Creditors payment period in days: (Average Creditors / Credit Purchases) * 365 (benchmark 60–90 days)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    credit_purchases = 1095000  # convenient for 365 (3000/day)
    days = pick(r, [45, 60, 75, 90])
    avg_creditors = int(round(credit_purchases * days / 365))

    q = (
        f"**{biz}** bought merchandise on credit totaling {rand_fmt(credit_purchases)}. "
        f"The average balance in the Creditors Control account was {rand_fmt(avg_creditors)}. "
        f"Calculate the **Creditors Payment Period in days**."
    )
    ans_str = f"{days} days"
    wrongs = [
        f"{days + 20} days",
        f"{days - 15} days",
        f"{days + 35} days",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Creditors Payment Period**\n\n"
        f"- Formula: $\\frac{{\\text{{Average Creditors}}}}{{\\text{{Credit Purchases}}}} \\times 365$\n"
        f"- Calculation: $\\frac{{{rand_fmt(avg_creditors)}}}{{{rand_fmt(credit_purchases)}}} \\times 365 = \\mathbf{{{ans_str}}}$\n\n"
        f"Suppliers typically grant 30–60 days credit. Taking {days} days indicates the business's settlement speed."
    )
    h = make_hints(
        "Divide Average Creditors by Credit Purchases and multiply by 365.",
        f"Evaluate Calculation: ({rand_fmt(avg_creditors)} / {rand_fmt(credit_purchases)}) x 365 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 45, 35, days, biz)
    return finish("17_creditors_payment_period_in_days_calculation", q, opts, ai, worked, h, d)


def arch_18(seed: int, **kw: Any) -> Dict[str, Any]:
    """18: Evaluating the Cash Conversion Cycle: Stock days + Debtor days - Creditor days."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    stock_days = pick(r, [40, 50, 60])
    debtor_days = pick(r, [35, 45, 55])
    creditor_days = pick(r, [60, 70, 80])
    ccc = stock_days + debtor_days - creditor_days

    q = (
        f"The working capital schedule of **{biz}** indicates:\n"
        f"- Stock holding period: {stock_days} days\n"
        f"- Debtors collection period: {debtor_days} days\n"
        f"- Creditors payment period: {creditor_days} days\n"
        f"Calculate the **Cash Conversion Cycle (CCC)**."
    )
    ans_str = f"{ccc} days"
    wrongs = [
        f"{stock_days + debtor_days + creditor_days} days",
        f"{stock_days + creditor_days - debtor_days} days",
        f"{ccc + 20} days",
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Cash Conversion Cycle (CCC)**\n\n"
        f"- Formula: $CCC = \\text{{Stock Holding Days}} + \\text{{Debtor Days}} - \\text{{Creditor Days}}$\n"
        f"- Calculation: {stock_days} + {debtor_days} - {creditor_days} = **{ans_str}**\n\n"
        f"Interpretation: The business must finance {ccc} days of working capital between paying suppliers and receiving cash from customers."
    )
    h = make_hints(
        "Add stock holding days and debtor collection days, then subtract creditor payment days.",
        f"Evaluate {stock_days} + {debtor_days} - {creditor_days} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, stock_days, debtor_days, creditor_days, biz)
    return finish("18_cash_conversion_cycle_working_capital_gap", q, opts, ai, worked, h, d)


def arch_19(seed: int, **kw: Any) -> Dict[str, Any]:
    """19: Dangers of over-investment in inventory (holding costs, shrinkage, cash lock-up)."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** has a stock holding period of **140 days**, while competitors in {city} average **45 days**. "
        f"What serious financial risks arise from this over-investment in inventory?"
    )
    correct = (
        "Operating cash is locked up in non-liquid stock, excessive storage and insurance costs, "
        "and increased risk of inventory damage, obsolescence, and shrinkage."
    )
    wrongs = [
        "The business is forced to pay punitive penalty taxes to SARS on unearned trading stock.",
        "Competitors will legally acquire the business under monopoly regulation statutes.",
        "The acid-test ratio will automatically increase beyond 3:1.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Financial Consequences of Excessive Inventory Holding**\n\n"
        + md_table(
            ["Risk Factor", "Operational Consequence"],
            [
                ["Cash Lock-up", "Funds unavailable to pay creditors or exploit early settlement discounts"],
                ["Storage & Handling", "Higher warehouse rental, security, and utility expenses"],
                ["Obsolescence", "Fashion/technology changes render stock unsaleable without heavy write-downs"],
                ["Shrinkage & Deterioration", "Increased vulnerability to theft and perishable spoilage"],
            ],
        )
    )
    h = make_hints(
        "Consider what happens to cash, storage costs, and goods that sit on shelves for months.",
        "Cash is trapped, storage costs rise, and goods become obsolete.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 140, 35, 60, biz)
    return finish("19_inventory_overinvestment_holding_costs_and_risks", q, opts, ai, worked, h, d)


def arch_20(seed: int, **kw: Any) -> Dict[str, Any]:
    """20: Credit control evaluation: assessing credit terms, late payment interest, and settlement discounts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"The credit terms of **{biz}** stipulate payment within 30 days, but the Debtors Collection Period "
        f"has slipped to **65 days**. Which policy combination would **most effectively accelerate debtor payments**?"
    )
    correct = (
        "Offer a 5% prompt settlement discount for payment within 10 days, charge overdue interest at 2% per month, "
        "and stop further credit supply to delinquent accounts."
    )
    wrongs = [
        "Extend credit terms to 90 days and increase credit limits for overdue debtors.",
        "Convert all credit sales into cash donations to claim income tax deductions.",
        "Instruct the bank to dishonour all outgoing payments to suppliers.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Credit Control Remedial Framework**\n\n"
        + md_table(
            ["Control Policy", "Mechanism", "Impact on Collection Speed"],
            [
                ["Early Settlement Discount", "e.g. 5% discount within 10 days", "Incentivises prompt cash settlement"],
                ["Overdue Interest", "Charge commercial interest on arrears", "Penalises late-paying debtors"],
                ["Credit Suspension (Stop-Supply)", "Freeze accounts exceeding 60 days", "Prevents escalating default exposure"],
            ],
        )
    )
    h = make_hints(
        "Look for policies that reward prompt payers and penalise late payers.",
        "Discounts for early payment, interest on overdue balances, and stop-supply.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 45, 65, 60, biz)
    return finish("20_credit_control_acceleration_policies_evaluation", q, opts, ai, worked, h, d)


# =====================================================================
# 21–25: SOLVENCY, GEARING & FINANCIAL LEVERAGE
# =====================================================================

def arch_21(seed: int, **kw: Any) -> Dict[str, Any]:
    """21: Solvency ratio calculation: Total Assets : Total Liabilities (norm > 1:1, benchmark 2:1)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    tot_liab = r.randint(30, 70) * 10000
    solv_val = pick(r, [1.6, 1.8, 2.0, 2.2, 2.5])
    tot_assets = int(round(tot_liab * solv_val))

    q = (
        f"The balance sheet of **{biz}** reflects Total Assets of {rand_fmt(tot_assets)} "
        f"and Total Liabilities of {rand_fmt(tot_liab)}. "
        f"Calculate the **Solvency Ratio** (expressed as X:1)."
    )
    ans_str = ratio_fmt(solv_val)
    wrongs = [
        ratio_fmt(solv_val - 0.7),
        ratio_fmt(solv_val + 0.8),
        ratio_fmt(tot_liab / tot_assets),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Solvency Ratio Calculation**\n\n"
        f"- Formula: $\\frac{{\\text{{Total Assets}}}}{{\\text{{Total Liabilities}}}} : 1$\n"
        f"- Calculation: $\\frac{{{rand_fmt(tot_assets)}}}{{{rand_fmt(tot_liab)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"Benchmark: Solvency must exceed **1:1** to avoid insolvency (assets > liabilities). "
        f"At {ans_str}, the business is solvent and possesses a comfortable safety margin."
    )
    h = make_hints(
        "Divide Total Assets by Total Liabilities and format as X:1.",
        f"Evaluate Calculation: {rand_fmt(tot_assets)} / {rand_fmt(tot_liab)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, solv_val, solv_val - 0.8, biz)
    return finish("21_solvency_ratio_calculation_and_benchmark", q, opts, ai, worked, h, d)


def arch_22(seed: int, **kw: Any) -> Dict[str, Any]:
    """22: Debt-equity ratio: Non-Current Liabilities : Partners' Equity."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    equity = r.randint(50, 100) * 10000
    de_val = pick(r, [0.3, 0.4, 0.5, 0.6, 0.8])
    ncl = int(round(equity * de_val))

    q = (
        f"**{biz}** ({partners}) reflects Non-Current Liabilities (Mortgage Loan) of {rand_fmt(ncl)} "
        f"and Total Partners' Equity of {rand_fmt(equity)}. "
        f"Calculate the **Debt-Equity Ratio (Gearing Ratio)**."
    )
    ans_str = ratio_fmt(de_val)
    wrongs = [
        ratio_fmt(de_val + 0.5),
        ratio_fmt(max(0.1, de_val - 0.25)),
        ratio_fmt(equity / ncl),
        ratio_fmt(de_val + 0.8),
        ratio_fmt(max(0.05, de_val - 0.15)),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)

    worked = (
        f"**Debt-Equity Ratio (Financial Gearing)**\n\n"
        f"- Formula: $\\frac{{\\text{{Non-Current Liabilities}}}}{{\\text{{Partners' Equity}}}} : 1$\n"
        f"- Calculation: $\\frac{{{rand_fmt(ncl)}}}{{{rand_fmt(equity)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"This ratio evaluates the long-term capital structure: borrowed long-term debt vs owner equity."
    )
    h = make_hints(
        "Divide Non-Current Liabilities by Partners' Equity and format as X:1.",
        f"Evaluate Calculation: {rand_fmt(ncl)} / {rand_fmt(equity)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, 2.0, de_val, biz)
    return finish("22_debt_equity_ratio_gearing_calculation", q, opts, ai, worked, h, d)


def arch_23(seed: int, **kw: Any) -> Dict[str, Any]:
    """23: Low gearing vs High gearing: Assessing financial risk from long-term debt commitments."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"Firm A has a Debt-Equity Ratio of **0,3:1** (low gearing), while Firm B has a Debt-Equity Ratio of **1,8:1** (high gearing). "
        f"How does high gearing impact Firm B during an economic recession when trading profits decline?"
    )
    correct = (
        "Firm B faces severe financial risk because fixed loan interest payments must be serviced "
        "regardless of falling profits, which may lead to insolvency."
    )
    wrongs = [
        "Firm B is immune to economic downturns because commercial loans do not require repayment during recessions.",
        "Firm B's return on equity will automatically increase because lower sales reduce inventory holding costs.",
        "Firm B's current ratio will improve because long-term debt converts into cash reserves.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Gearing and Financial Risk Comparison**\n\n"
        + md_table(
            ["Capital Structure", "Debt-Equity Ratio", "Financial Risk Profile"],
            [
                ["Firm A (Low Gearing)", "0,3:1 (mostly equity funded)", "**Low Risk**: Minimal fixed interest burden; highly resilient"],
                ["Firm B (High Gearing)", "1,8:1 (mostly debt funded)", "**High Risk**: Heavy fixed interest commitments threaten solvency in downturns"],
            ],
        )
    )
    h = make_hints(
        "What happens when a company has heavy fixed loan payments but its sales drop?",
        "High debt creates fixed financial commitments that must be paid regardless of revenue.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, 2.1, 1.8, biz)
    return finish("23_low_versus_high_gearing_financial_risk_analysis", q, opts, ai, worked, h, d)


def arch_24(seed: int, **kw: Any) -> Dict[str, Any]:
    """24: Financial leverage analysis: Comparing ROTCE with loan interest rate."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    loan_rate = pick(r, [10.0, 11.0, 12.0])
    rotce = loan_rate + pick(r, [5.0, 7.0, 9.0])

    q = (
        f"**{biz}** borrowed long-term funds at an annual interest rate of **{pct_fmt(loan_rate)}**. "
        f"The business achieved a Return on Total Capital Employed (ROTCE) of **{pct_fmt(rotce)}**. "
        f"Explain whether the business is employing **positive financial gearing**."
    )
    correct = (
        f"Yes, positive gearing: ROTCE ({pct_fmt(rotce)}) > Loan Rate ({pct_fmt(loan_rate)}); "
        f"the business earns more from borrowed funds than the borrowing cost, boosting returns to the partners."
    )
    wrongs = [
        f"No, negative gearing: the loan interest rate should exceed ROTCE to maximise taxable interest deductions.",
        f"No gearing effect: interest on loans is an operating expense and does not interact with ROTCE.",
        f"Neutral gearing: loan financing has zero impact on partner equity returns under South African GAAP.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Financial Leverage / Gearing Mechanics**\n\n"
        f"- Cost of Borrowing (Loan Interest Rate): **{pct_fmt(loan_rate)}**\n"
        f"- Productivity of Capital (ROTCE): **{pct_fmt(rotce)}**\n"
        f"- Comparison: ROTCE ({pct_fmt(rotce)}) > Interest Cost ({pct_fmt(loan_rate)})\n"
        f"- **Conclusion**: **Positive Gearing (Favourable Financial Leverage)**.\n\n"
        f"The surplus return of {pct_fmt(rotce - loan_rate)} accrues directly to the partners, "
        f"elevating the Return on Partners' Equity (ROPE)."
    )
    h = make_hints(
        "Is the business earning a higher return than what it pays the bank to borrow the money?",
        f"Earning {pct_fmt(rotce)} on funds borrowed at {pct_fmt(loan_rate)} is positive leverage.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1200000, 700000, 250000, 250000)
    return finish("24_financial_leverage_rotce_versus_borrowing_rate", q, opts, ai, worked, h, d)


def arch_25(seed: int, **kw: Any) -> Dict[str, Any]:
    """25: Negative gearing analysis: ROTCE below loan interest rate."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    loan_rate = pick(r, [12.0, 13.0, 14.0])
    rotce = loan_rate - pick(r, [4.0, 5.0, 6.0])

    q = (
        f"**{biz}** carries a commercial mortgage loan at an interest rate of **{pct_fmt(loan_rate)}**, "
        f"while its Return on Total Capital Employed (ROTCE) dropped to **{pct_fmt(rotce)}**. "
        f"What is the financial implication of this **negative gearing** position?"
    )
    correct = (
        f"Negative gearing: borrowing at {pct_fmt(loan_rate)} while earning only {pct_fmt(rotce)} "
        f"destroys partner wealth and drags down the Return on Partners' Equity."
    )
    wrongs = [
        f"Positive gearing: the gap of {pct_fmt(loan_rate - rotce)} represents surplus tax shelter profit for the partners.",
        f"It indicates that the business should immediately double its long-term mortgage borrowings.",
        f"Negative gearing only occurs when Current Assets are less than Current Liabilities.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Negative Gearing Diagnosis**\n\n"
        f"- Cost of Borrowed Capital: {pct_fmt(loan_rate)}\n"
        f"- Return Generated on Capital: {pct_fmt(rotce)}\n"
        f"- Gap: Negative {pct_fmt(loan_rate - rotce)}\n"
        f"- **Impact**: The business is paying more in interest to the bank than it earns on the invested assets, "
        f"eroding partner profits and cash reserves."
    )
    h = make_hints(
        "What happens when you borrow at 13% but only make 8% on the money?",
        "You lose money on every borrowed Rand, reducing partner returns.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1000000, 650000, 250000, 100000)
    return finish("25_negative_gearing_wealth_destruction_analysis", q, opts, ai, worked, h, d)


_FUNCS = [
    arch_01, arch_02, arch_03, arch_04, arch_05,
    arch_06, arch_07, arch_08, arch_09, arch_10,
    arch_11, arch_12, arch_13, arch_14, arch_15,
    arch_16, arch_17, arch_18, arch_19, arch_20,
    arch_21, arch_22, arch_23, arch_24, arch_25,
]

_KEYS = [
    "01_gross_profit_on_sales_percentage_margin",
    "02_gross_profit_on_cost_of_sales_markup_percentage",
    "03_net_profit_on_sales_percentage_margin",
    "04_operating_expenses_on_sales_percentage",
    "05_operating_profit_on_sales_percentage",
    "06_markup_achieved_versus_budgeted_variance_diagnosis",
    "07_overhead_expense_control_inflation_benchmark_analysis",
    "08_selling_price_volume_elasticity_net_profit_tradeoff",
    "09_reconstructing_cost_of_sales_from_gross_margin",
    "10_three_year_profitability_trend_evaluation",
    "11_current_ratio_calculation_and_norm_comparison",
    "12_acid_test_ratio_calculation_and_norm_comparison",
    "13_net_working_capital_buffer_calculation",
    "14_stock_turnover_rate_annual_velocity",
    "15_stock_holding_period_in_days_calculation",
    "16_debtors_collection_period_in_days_benchmark",
    "17_creditors_payment_period_in_days_calculation",
    "18_cash_conversion_cycle_working_capital_gap",
    "19_inventory_overinvestment_holding_costs_and_risks",
    "20_credit_control_acceleration_policies_evaluation",
    "21_solvency_ratio_calculation_and_benchmark",
    "22_debt_equity_ratio_gearing_calculation",
    "23_low_versus_high_gearing_financial_risk_analysis",
    "24_financial_leverage_rotce_versus_borrowing_rate",
    "25_negative_gearing_wealth_destruction_analysis",
]

BUILDERS_01_25: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_01_25: List[str] = list(_KEYS)

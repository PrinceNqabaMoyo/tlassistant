"""Grade 12 Accounting Term 3 Topic 13: Inventories.
Archetypes 26 through 50 (Pillars 3–6: Comparative FIFO vs Weighted Average, NRV, Turnover Ratios, Internal Control, Reconstructions, and Comprehensive Audit).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.term2.inventories_common import (
    make_inventory_question,
    num_fmt,
    pct_fmt,
    rand_fmt,
)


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


def _b26_comparative_cost_of_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Smart 4K Televisions", "Commercial Lawn Mowers", "Industrial Coffee Roasters", "Solar Inverters", "Precision Water Pumps"]
    item = rng.choice(items)
    tot_units = rng.choice([400, 500, 600, 800])
    tot_avail = rng.choice([1_200_000, 1_500_000, 1_800_000, 2_400_000])
    closing_units = rng.choice([80, 100, 120, 150])
    fifo_closing = rng.choice([280_000, 320_000, 390_000, 480_000])
    diff = rng.choice([25_000, 30_000, 40_000, 50_000])
    wavg_closing = fifo_closing - diff

    fifo_cos = tot_avail - fifo_closing
    wavg_cos = tot_avail - wavg_closing

    prompt = (
        f"A trading enterprise dealing in {item} records total goods available for sale during the year of "
        f"{rand_fmt(tot_avail)} ({num_fmt(tot_units)} units). Physical inventory at year-end is {num_fmt(closing_units)} units. "
        f"The closing inventory is valued at {rand_fmt(fifo_closing)} under FIFO and {rand_fmt(wavg_closing)} under the "
        f"Weighted Average method. Calculate the Cost of Sales under both methods and indicate the difference."
    )
    correct = (
        f"FIFO Cost of Sales: {rand_fmt(fifo_cos)}; Weighted Average Cost of Sales: {rand_fmt(wavg_cos)} "
        f"(FIFO Cost of Sales is lower by {rand_fmt(diff)})"
    )
    distractors = [
        f"FIFO Cost of Sales: {rand_fmt(fifo_cos + diff)}; Weighted Average Cost of Sales: {rand_fmt(wavg_cos - diff)} (FIFO Cost of Sales is higher by {rand_fmt(diff)})",
        f"FIFO Cost of Sales: {rand_fmt(fifo_cos)}; Weighted Average Cost of Sales: {rand_fmt(wavg_cos + diff)} (Weighted Average is higher by {rand_fmt(diff * 2)})",
        f"FIFO Cost of Sales: {rand_fmt(fifo_closing)}; Weighted Average Cost of Sales: {rand_fmt(wavg_closing)} (Cost of Sales equals closing inventory)",
    ]
    sol = [
        f"1. Cost of Sales = Total Cost of Goods Available for Sale - Closing Inventory Valuation.",
        f"2. FIFO Cost of Sales = {rand_fmt(tot_avail)} - {rand_fmt(fifo_closing)} = {rand_fmt(fifo_cos)}.",
        f"3. Weighted Average Cost of Sales = {rand_fmt(tot_avail)} - {rand_fmt(wavg_closing)} = {rand_fmt(wavg_cos)}.",
        f"4. Difference = {rand_fmt(wavg_cos)} - {rand_fmt(fifo_cos)} = {rand_fmt(diff)} lower under FIFO.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cost of Sales = Goods Available for Sale minus Closing Stock.",
        "Higher closing stock under FIFO directly produces a lower Cost of Sales.",
        "The difference in Cost of Sales exactly equals the difference in closing stock valuation.",
    ]
    return make_inventory_question(
        "26_comparative_cost_of_sales_fifo_vs_weighted_average",
        "Comparative Cost of Sales: FIFO vs Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, fifo_closing, wavg_closing, closing_units),
    )


def _b27_comparative_gross_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Commercial Air Fryers", "Enterprise Server Racks", "Heavy Duty Compressors", "Hydraulic Jacks"]
    item = rng.choice(items)
    sales = rng.choice([2_500_000, 3_000_000, 3_600_000])
    fifo_cos = rng.choice([1_400_000, 1_600_000, 1_800_000])
    diff = rng.choice([40_000, 50_000, 60_000, 75_000])
    wavg_cos = fifo_cos + diff
    closing_units = rng.choice([100, 120, 150])

    fifo_gp = sales - fifo_cos
    wavg_gp = sales - wavg_cos

    prompt = (
        f"During the financial year, total sales of {item} amounted to {rand_fmt(sales)}. "
        f"Cost of Sales was calculated as {rand_fmt(fifo_cos)} under the FIFO method and {rand_fmt(wavg_cos)} under the "
        f"Weighted Average method. Compare the Gross Profit under both methods and identify which method yields the higher profit and by what amount."
    )
    correct = f"FIFO yields higher Gross Profit by {rand_fmt(diff)} (FIFO: {rand_fmt(fifo_gp)}; Weighted Average: {rand_fmt(wavg_gp)})"
    distractors = [
        f"Weighted Average yields higher Gross Profit by {rand_fmt(diff)} (FIFO: {rand_fmt(fifo_gp)}; Weighted Average: {rand_fmt(wavg_gp + diff * 2)})",
        f"Both methods yield identical Gross Profit of {rand_fmt(fifo_gp)} because sales revenue is identical",
        f"FIFO yields higher Gross Profit by {rand_fmt(diff * 2)} (FIFO: {rand_fmt(fifo_gp + diff)}; Weighted Average: {rand_fmt(wavg_gp - diff)})",
    ]
    sol = [
        f"1. Gross Profit = Sales - Cost of Sales.",
        f"2. FIFO Gross Profit = {rand_fmt(sales)} - {rand_fmt(fifo_cos)} = {rand_fmt(fifo_gp)}.",
        f"3. Weighted Average Gross Profit = {rand_fmt(sales)} - {rand_fmt(wavg_cos)} = {rand_fmt(wavg_gp)}.",
        f"4. Comparative Advantage: FIFO Gross Profit exceeds Weighted Average Gross Profit by {rand_fmt(diff)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Gross Profit is Sales minus Cost of Sales.",
        "Since FIFO expensed older, lower costs, FIFO Cost of Sales is lower and Gross Profit is higher.",
        "The difference in Gross Profit is exactly equal to the difference in Cost of Sales.",
    ]
    return make_inventory_question(
        "27_comparative_gross_profit_fifo_vs_weighted_average",
        "Comparative Gross Profit: FIFO vs Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, fifo_gp, wavg_gp, closing_units),
    )


def _b28_inflationary_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Imported Industrial Bearings", "Electronic Microcontrollers", "High-Grade Copper Pipes", "Photovoltaic Solar Panels"]
    item = rng.choice(items)
    batches = [("Q1 Batch", 200, 400), ("Q2 Batch", 250, 480), ("Q3 Batch", 300, 560), ("Q4 Batch", 350, 650)]
    closing_u = rng.choice([150, 200, 250])

    prompt = (
        f"In an economic environment characterized by persistent inflation and steadily rising purchase costs for {item}, "
        f"which statement correctly analyzes the financial statement impact of applying the FIFO method compared to the Weighted Average method?"
    )
    correct = (
        "Under inflation, FIFO assigns the most recent higher prices to closing inventory on the Balance Sheet, "
        "resulting in a lower Cost of Sales and consequently higher Gross and Net Profit than Weighted Average"
    )
    distractors = [
        "Under inflation, FIFO assigns the oldest lower prices to closing inventory, resulting in a higher Cost of Sales and lower Net Profit",
        "Weighted Average produces higher closing inventory and higher profit during inflation because it averages out price increases",
        "Both methods produce identical financial statement results because inventory flows are unaffected by general inflation",
    ]
    sol = [
        "1. Under FIFO, the first goods purchased are assumed to be sold first. Cost of Sales reflects earlier, cheaper inventory.",
        "2. The remaining closing inventory consists of the most recently acquired, more expensive inventory.",
        "3. Therefore, during inflation, FIFO produces: Higher Closing Inventory -> Lower Cost of Sales -> Higher Gross and Net Profit.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Consider which batches remain unsold under FIFO during rising prices.",
        "Recent batches carry higher prices; FIFO leaves recent batches in closing stock.",
        "Lower cost of goods sold leads directly to higher reported net profit.",
    ]
    return make_inventory_question(
        "28_inflationary_impact_on_fifo_vs_weighted_average",
        "Inflationary Impact on FIFO vs Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=(item, batches, closing_u),
    )


def _b29_income_tax_implications(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Medical Diagnostic Equipment", "Commercial Drone Systems", "Specialized Mining Sensors"]
    item = rng.choice(items)
    fifo_np = rng.choice([600_000, 700_000, 800_000, 1_000_000])
    diff = rng.choice([60_000, 80_000, 100_000, 120_000])
    wavg_np = fifo_np - diff
    closing_u = rng.choice([80, 100, 120])

    tax_rate = 0.27  # SARS standard company tax rate
    tax_fifo = int(round(fifo_np * tax_rate))
    tax_wavg = int(round(wavg_np * tax_rate))
    tax_diff = tax_fifo - tax_wavg

    prompt = (
        f"A corporate enterprise trading in {item} reports Net Profit before tax of {rand_fmt(fifo_np)} under FIFO and "
        f"{rand_fmt(wavg_np)} under the Weighted Average method during a period of rising stock costs. "
        f"Applying the South African corporate income tax rate of 27%, calculate the company tax payable under each method and identify the cash flow implication."
    )
    correct = (
        f"FIFO Tax: {rand_fmt(tax_fifo)}; Weighted Average Tax: {rand_fmt(tax_wavg)} "
        f"(FIFO creates an additional tax cash outflow of {rand_fmt(tax_diff)})"
    )
    distractors = [
        f"FIFO Tax: {rand_fmt(tax_wavg)}; Weighted Average Tax: {rand_fmt(tax_fifo)} (Weighted Average creates an additional tax cash outflow of {rand_fmt(tax_diff)})",
        f"FIFO Tax: {rand_fmt(int(round(fifo_np * 0.28)))}; Weighted Average Tax: {rand_fmt(int(round(wavg_np * 0.28)))} (Tax calculated at outdated 28% rate)",
        f"FIFO Tax: {rand_fmt(tax_fifo)}; Weighted Average Tax: {rand_fmt(tax_wavg)} (Tax difference is non-cash and does not affect bank balances)",
    ]
    sol = [
        f"1. SARS Company Tax Rate = 27%.",
        f"2. FIFO Tax Payable = {rand_fmt(fifo_np)} × 27% = {rand_fmt(tax_fifo)}.",
        f"3. Weighted Average Tax Payable = {rand_fmt(wavg_np)} × 27% = {rand_fmt(tax_wavg)}.",
        f"4. Tax Difference = {rand_fmt(tax_fifo)} - {rand_fmt(tax_wavg)} = {rand_fmt(tax_diff)}.",
        f"5. Cash Flow Implication: FIFO reports higher accounting profit and therefore incurs an additional cash outflow of {rand_fmt(tax_diff)} to SARS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Company tax in South Africa is 27% of taxable net profit.",
        "Higher reported profit under FIFO leads directly to higher tax payable.",
        "Income tax payable is an actual cash outflow from the business bank account.",
    ]
    return make_inventory_question(
        "29_income_tax_implications_fifo_vs_weighted_average",
        "Income Tax Implications: FIFO vs Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, fifo_np, wavg_np, closing_u),
    )


def _b30_consistency_principle(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Luxury Watches", "Commercial Refrigeration Units", "Specialized Laboratory Microscopes"]
    item = rng.choice(items)

    prompt = (
        f"The managing director of a firm trading in {item} notices that switching from Weighted Average to FIFO "
        f"would increase reported Gross Profit by R120 000 this year, making the business look more attractive to bank credit evaluators. "
        f"According to GAAP / IFRS and the Consistency Principle, evaluate whether management is permitted to make this change."
    )
    correct = (
        "Unacceptable: Valuation methods must be applied consistently from period to period; a change is permitted only if required by IFRS "
        "or if it results in more reliable and relevant presentation, and the reason and full financial impact must be disclosed in the notes"
    )
    distractors = [
        "Acceptable: Management has absolute discretion to switch valuation methods each financial year to maximize reported earnings for credit approvals",
        "Acceptable: Any valuation method recognized by SARS may be switched without explanation or financial statement disclosure",
        "Unacceptable: Under IFRS, entities are legally forced to use only the Specific Identification method for all goods",
    ]
    sol = [
        "1. The Consistency Principle requires entities to apply the same accounting policies and valuation methods from one year to the next.",
        "2. This ensures comparability of financial statements across different accounting periods.",
        "3. An entity may only change its inventory valuation policy if required by a standard (IFRS / IAS 2) or if the change provides more reliable and relevant information.",
        "4. Arbitrary switching to artificially inflate reported profits violates GAAP / IFRS and requires full disclosure and restatement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The Consistency Principle ensures comparability between financial years.",
        "Accounting policies cannot be changed simply to inflate profits or deceive lenders.",
        "Any legitimate change requires comprehensive footnote disclosure.",
    ]
    return make_inventory_question(
        "30_consistency_principle_and_changing_valuation_method",
        "Consistency Principle & Changing Valuation Method",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, 180_000, 160_000, 120),
    )


def _b31_lower_of_cost_and_nrv(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Smart Fitness Watches", "Wireless Noise-Canceling Earbuds", "Tablet Computers", "Laser Barcode Scanners"]
    item = rng.choice(items)
    units = rng.choice([120, 150, 200, 250])
    cost_per_u = rng.choice([600, 800, 1000, 1200])
    est_sp = rng.choice([480, 650, 820, 950])  # lower than cost
    sell_exp = rng.choice([30, 40, 50, 60])
    nrv_per_u = est_sp - sell_exp
    tot_cost = units * cost_per_u
    tot_val = units * nrv_per_u
    write_down = tot_cost - tot_val

    prompt = (
        f"At financial year-end, a retailer holds {num_fmt(units)} units of {item} purchased at a cost of {rand_fmt(cost_per_u)} each. "
        f"Due to the release of a newer model, the estimated selling price has fallen to {rand_fmt(est_sp)} each, and the business "
        f"estimates it will incur marketing and delivery costs of {rand_fmt(sell_exp)} per unit to sell them. "
        f"Under IAS 2 (Lower of Cost and Net Realisable Value), calculate the inventory valuation on the Balance Sheet and the write-down expense."
    )
    correct = (
        f"Inventory Valuation: {rand_fmt(tot_val)} (NRV of {rand_fmt(nrv_per_u)} per unit); "
        f"Write-down Expense: {rand_fmt(write_down)}"
    )
    distractors = [
        f"Inventory Valuation: {rand_fmt(tot_cost)} (Valued at original cost); Write-down Expense: R0",
        f"Inventory Valuation: {rand_fmt(units * est_sp)} (Selling price without deducting selling costs); Write-down Expense: {rand_fmt(tot_cost - units * est_sp)}",
        f"Inventory Valuation: {rand_fmt(tot_val - write_down)}; Write-down Expense: {rand_fmt(write_down * 2)}",
    ]
    sol = [
        f"1. Net Realisable Value (NRV) per unit = Estimated Selling Price - Estimated Costs to Sell.",
        f"2. NRV per unit = {rand_fmt(est_sp)} - {rand_fmt(sell_exp)} = {rand_fmt(nrv_per_u)}.",
        f"3. Compare Cost vs NRV: Cost = {rand_fmt(cost_per_u)}; NRV = {rand_fmt(nrv_per_u)}. NRV is lower.",
        f"4. Balance Sheet Inventory Valuation = {num_fmt(units)} units × {rand_fmt(nrv_per_u)} = {rand_fmt(tot_val)}.",
        f"5. Write-down Loss = Original Cost ({rand_fmt(tot_cost)}) - NRV Valuation ({rand_fmt(tot_val)}) = {rand_fmt(write_down)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Net Realisable Value = Estimated Selling Price minus Selling Costs.",
        "Inventories must be valued at the lower of cost and net realisable value.",
        "The difference between original cost and NRV is recognized as an expense.",
    ]
    return make_inventory_question(
        "31_lower_of_cost_and_net_realisable_value_principle",
        "Lower of Cost and Net Realisable Value Principle (IAS 2)",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, tot_cost, tot_val, units),
    )


def _b32_damaged_or_obsolete_stock(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Ceramic Floor Tiles", "Designer Glass Chandeliers", "Industrial Water Heaters", "Timber Window Frames"]
    item = rng.choice(items)
    units = rng.choice([40, 50, 60, 80])
    cost = rng.choice([500, 800, 1000, 1500])
    discount_sp = rng.choice([350, 550, 700, 1000])
    repair = rng.choice([50, 80, 100, 150])
    nrv = discount_sp - repair
    tot_cost = units * cost
    tot_nrv = units * nrv
    total_loss = tot_cost - tot_nrv

    prompt = (
        f"A building supply merchant discovers that {num_fmt(units)} units of {item} in the warehouse have sustained water damage. "
        f"The original cost was {rand_fmt(cost)} per unit. Management estimates they can be sold at a clearance price of {rand_fmt(discount_sp)} each, "
        f"provided the business spends {rand_fmt(repair)} per unit on repairs and repackaging. "
        f"Calculate the stock write-down expense to be debited to the Statement of Comprehensive Income."
    )
    correct = f"Total Write-down Expense: {rand_fmt(total_loss)} (Valuation reduced from cost of {rand_fmt(tot_cost)} to NRV of {rand_fmt(tot_nrv)})"
    distractors = [
        f"Total Write-down Expense: {rand_fmt(tot_cost - units * discount_sp)} (Excluding repair and repackaging costs)",
        f"Total Write-down Expense: {rand_fmt(tot_cost)} (Total write-off assuming zero recovery value)",
        f"Total Write-down Expense: {rand_fmt(units * repair)} (Only repair costs recognized as expense)",
    ]
    sol = [
        f"1. Net Realisable Value (NRV) per unit = Clearance Selling Price ({rand_fmt(discount_sp)}) - Repair Cost ({rand_fmt(repair)}) = {rand_fmt(nrv)}.",
        f"2. Original Cost per unit = {rand_fmt(cost)}.",
        f"3. Loss per unit = {rand_fmt(cost)} - {rand_fmt(nrv)} = {rand_fmt(cost - nrv)}.",
        f"4. Total Stock Write-down Expense = {num_fmt(units)} units × {rand_fmt(cost - nrv)} = {rand_fmt(total_loss)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "First calculate Net Realisable Value: selling price minus repairs.",
        "Compare cost per unit with NRV per unit to find the write-down per unit.",
        "Multiply the loss per unit by the number of damaged units.",
    ]
    return make_inventory_question(
        "32_damaged_or_obsolete_stock_write_down_to_nrv",
        "Damaged / Obsolete Stock Write-Down to NRV",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, tot_cost, tot_nrv, units),
    )


def _b33_stock_turnover_rate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Bicycle Accessories", "Hardware Tools", "Automotive Spare Parts", "Plumbing Supplies"]
    item = rng.choice(items)
    avg_inv = rng.choice([150_000, 200_000, 250_000, 300_000])
    rate = rng.choice([4, 5, 6, 8])
    cos = avg_inv * rate
    diff_op = rng.choice([20_000, 30_000, 40_000])
    op_inv = avg_inv - diff_op
    cl_inv = avg_inv + diff_op
    holding_days = int(round(365 / rate))

    prompt = (
        f"The financial records of a retailer dealing in {item} show Opening Inventory of {rand_fmt(op_inv)}, "
        f"Closing Inventory of {rand_fmt(cl_inv)}, and Cost of Sales for the financial year of {rand_fmt(cos)}. "
        f"Calculate the Stock Turnover Rate for the year."
    )
    correct = f"{rate} times per year"
    distractors = [
        f"{round(cos / cl_inv, 1)} times per year (Calculated using closing inventory only)",
        f"{round(cos / op_inv, 1)} times per year (Calculated using opening inventory only)",
        f"{holding_days} times per year (Confusing turnover rate with holding days)",
    ]
    sol = [
        f"1. Average Inventory = (Opening Inventory + Closing Inventory) ÷ 2.",
        f"2. Average Inventory = ({rand_fmt(op_inv)} + {rand_fmt(cl_inv)}) ÷ 2 = {rand_fmt(avg_inv)}.",
        f"3. Stock Turnover Rate = Cost of Sales ÷ Average Inventory.",
        f"4. Stock Turnover Rate = {rand_fmt(cos)} ÷ {rand_fmt(avg_inv)} = {rate} times.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "First find Average Inventory: (Opening + Closing) divided by 2.",
        "Formula: Stock Turnover Rate = Cost of Sales ÷ Average Inventory.",
        "The answer is expressed in 'times per year'.",
    ]
    return make_inventory_question(
        "33_stock_turnover_rate_annual_calculation",
        "Stock Turnover Rate Annual Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, holding_days, 60),
    )


def _b34_stock_holding_period_days(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Electronic Appliances", "Office Stationery Supplies", "Camping Equipment", "Home Audio Systems"]
    item = rng.choice(items)
    avg_inv = rng.choice([180_000, 240_000, 300_000, 360_000])
    rate = rng.choice([4, 5, 6])
    cos = avg_inv * rate
    diff_op = rng.choice([20_000, 30_000, 40_000])
    op_inv = avg_inv - diff_op
    cl_inv = avg_inv + diff_op
    days = int(round((avg_inv / cos) * 365))

    prompt = (
        f"A retail dealer in {item} reports Opening Stock of {rand_fmt(op_inv)}, Closing Stock of {rand_fmt(cl_inv)}, "
        f"and Cost of Sales of {rand_fmt(cos)} for the year. Using a 365-day year, calculate the stock holding period in days."
    )
    correct = f"{days} days"
    distractors = [
        f"{int(round((cl_inv / cos) * 365))} days (Using closing stock instead of average stock)",
        f"{int(round((op_inv / cos) * 365))} days (Using opening stock instead of average stock)",
        f"{int(round((cos / avg_inv) * 365))} days (Inverting the numerator and denominator)",
    ]
    sol = [
        f"1. Average Stock = ({rand_fmt(op_inv)} + {rand_fmt(cl_inv)}) ÷ 2 = {rand_fmt(avg_inv)}.",
        f"2. Stock Holding Period (Days) = (Average Stock ÷ Cost of Sales) × 365.",
        f"3. Calculation: ({rand_fmt(avg_inv)} ÷ {rand_fmt(cos)}) × 365 = {days} days.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "First calculate Average Stock = (Opening + Closing) ÷ 2.",
        "Formula: (Average Stock ÷ Cost of Sales) × 365.",
        "The answer represents the average number of days inventory sits in the warehouse before being sold.",
    ]
    return make_inventory_question(
        "34_stock_holding_period_in_days_calculation",
        "Stock Holding Period in Days Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, days, 60),
    )


def _b35_stock_holding_period_months(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Commercial Lawn Mowers", "Agricultural Pumps", "Electric Generators", "Industrial Sewing Machines"]
    item = rng.choice(items)
    avg_inv = rng.choice([120_000, 180_000, 240_000, 300_000])
    rate = rng.choice([3, 4, 6])
    cos = avg_inv * rate
    diff_op = rng.choice([20_000, 30_000])
    op_inv = avg_inv - diff_op
    cl_inv = avg_inv + diff_op
    months = round((avg_inv / cos) * 12, 1)
    months_str = f"{months:.1f}".replace(".", ",") + " months"

    prompt = (
        f"A distributor of {item} reports Opening Stock of {rand_fmt(op_inv)}, Closing Stock of {rand_fmt(cl_inv)}, "
        f"and annual Cost of Sales of {rand_fmt(cos)}. Calculate the stock holding period in months."
    )
    correct = months_str
    distractors = [
        f"{round((cl_inv / cos) * 12, 1):.1f}".replace(".", ",") + " months",
        f"{round((op_inv / cos) * 12, 1):.1f}".replace(".", ",") + " months",
        f"{rate:.1f}".replace(".", ",") + " months",
    ]
    sol = [
        f"1. Average Stock = ({rand_fmt(op_inv)} + {rand_fmt(cl_inv)}) ÷ 2 = {rand_fmt(avg_inv)}.",
        f"2. Stock Holding Period (Months) = (Average Stock ÷ Cost of Sales) × 12.",
        f"3. Calculation: ({rand_fmt(avg_inv)} ÷ {rand_fmt(cos)}) × 12 = {months_str}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate Average Stock first.",
        "Formula: (Average Stock ÷ Cost of Sales) × 12 months.",
        "Use South African comma notation for decimals if applicable.",
    ]
    return make_inventory_question(
        "35_stock_holding_period_in_months_calculation",
        "Stock Holding Period in Months Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, int(round(months * 30)), 45),
    )


def _b36_evaluating_stock_turnover(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Fashion Apparel", "Athletic Footwear", "Smartphone Accessories", "Seasonal Cosmetics"]
    item = rng.choice(items)
    actual_days = rng.choice([95, 110, 125, 140])
    target_days = rng.choice([40, 45, 50])

    prompt = (
        f"A retail chain selling {item} achieves an average stock holding period of {actual_days} days. "
        f"The industry standard benchmark for this retail sector is {target_days} days. "
        f"Evaluate this stock turnover performance and identify the correct management implication."
    )
    correct = (
        f"Underperforming: Stock takes {actual_days} days to sell compared to the {target_days}-day benchmark, "
        "indicating overstocking, tied-up working capital, and an increased risk of fashion obsolescence"
    )
    distractors = [
        f"Outperforming: Holding stock for {actual_days} days is excellent because it guarantees the warehouse will never run out of inventory",
        f"Optimal: A holding period of {actual_days} days exactly matches the recommended retail operating cycle for seasonal items",
        f"Underperforming: Holding stock for {actual_days} days indicates severe understocking and frequent lost sales",
    ]
    sol = [
        f"1. Actual holding period ({actual_days} days) substantially exceeds the industry target ({target_days} days).",
        f"2. A higher holding period means inventory is moving too slowly (low turnover rate).",
        f"3. Negative impacts: Working capital is locked up in unsold stock, incurring storage costs, interest, and risk of obsolescence.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the actual holding days against the benchmark.",
        "More days means inventory takes longer to sell.",
        "Slow-moving stock in fashion/electronics leads to obsolescence and liquidity strain.",
    ]
    return make_inventory_question(
        "36_evaluating_stock_turnover_against_industry_norms",
        "Evaluating Stock Turnover Against Industry Norms",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, actual_days, target_days),
    )


def _b37_overstocking_holding_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Bulk Building Supplies", "Consumer Electronics", "Commercial Kitchen Equipment"]
    item = rng.choice(items)

    prompt = (
        f"A large wholesaler of {item} consistently maintains inventory levels sufficient for 150 days of sales, "
        f"while customer demand requires only 45 days. What are the primary financial risks and holding costs of this overstocking policy?"
    )
    correct = (
        "Increased warehouse rent and insurance premiums, risk of damage, theft, and obsolescence, "
        "and excessive cash locked up in inventory leading to acute liquidity and cash flow constraints"
    )
    distractors = [
        "Loss of supplier settlement discounts and inability to meet customer delivery deadlines",
        "Mandatory immediate write-off of all inventory by SARS for tax avoidance penalties",
        "Reduced depreciation expense on delivery vehicles and lower insurance premiums",
    ]
    sol = [
        "1. Overstocking incurs direct holding costs: warehouse rental, utility bills, security, and insurance.",
        "2. Holding excessive inventory carries the risk of physical deterioration, expiry, theft, and market obsolescence.",
        "3. Crucially, working capital is tied up in non-liquid inventory instead of earning interest or settling pressing short-term liabilities.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Think about what costs are incurred when storing large quantities of stock.",
        "Consider what happens to cash flow when money is tied up in unsold goods.",
        "Goods kept too long in a warehouse can become obsolete or damaged.",
    ]
    return make_inventory_question(
        "37_overstocking_holding_costs_and_liquidity_risks",
        "Overstocking: Holding Costs & Liquidity Risks",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, 150, 45),
    )


def _b38_understocking_stock_out_costs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Pharmaceutical Supplies", "Critical Automotive Replacement Parts", "Commercial Plumbing Fittings"]
    item = rng.choice(items)

    prompt = (
        f"In an aggressive cost-cutting drive, the procurement manager for {item} reduced inventory holding to only 4 days, "
        f"resulting in frequent stock-outs. What are the principal negative commercial consequences of severe understocking?"
    )
    correct = (
        "Lost sales revenue and customer defection to competitors, damage to business reputation, "
        "forfeiture of bulk purchase discounts, and excessive transport costs from urgent emergency restocking orders"
    )
    distractors = [
        "Excessive storage costs, severe insurance penalty surcharges, and high obsolescence write-downs",
        "Forced statutory liquidation by the Companies and Intellectual Property Commission (CIPC)",
        "Overpayment of corporate income tax to SARS due to understated Cost of Sales",
    ]
    sol = [
        "1. When stock-outs occur, customers cannot be served immediately and often switch permanently to competitors.",
        "2. Placing frequent small rush orders forfeits trade discounts and results in high courier/freight charges.",
        "3. Production delays and lost goodwill undermine the long-term profitability and reputation of the business.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "What happens when a customer visits a shop and the item is out of stock?",
        "Small emergency orders cost much more in transport fees.",
        "Suppliers do not offer volume discounts on tiny orders.",
    ]
    return make_inventory_question(
        "38_understocking_stock_out_costs_and_lost_sales",
        "Understocking: Stock-Out Costs & Lost Sales",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, 4, 30),
    )


def _b39_internal_control_division_of_duties(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["High-End Audio Equipment", "Designer Eyewear", "Precision Power Tools"]
    item = rng.choice(items)

    prompt = (
        f"In an inventory audit of a business distributing {item}, the internal auditor discovers that the warehouse storeman "
        f"physically receives incoming shipments, updates the inventory quantities in the accounting ledger, and conducts the month-end stock count. "
        f"Identify the internal control deficiency and the essential division of duties required."
    )
    correct = (
        "High risk of fraud and theft: Physical custody of stock must be segregated from accounting recordkeeping "
        "and physical stock counts must be conducted by independent staff not responsible for custody or recording"
    )
    distractors = [
        "Proper internal control: Allowing one person to perform all three roles improves operational efficiency and eliminates miscommunication",
        "Minor deficiency: The storeman should simply sign a monthly loyalty pledge without changing job responsibilities",
        "Regulatory violation: The storeman is legally required to also authorize supplier payments to maintain full accountability",
    ]
    sol = [
        "1. Segregation of duties is a fundamental pillar of internal control.",
        "2. An employee who has physical custody of inventory must never have access to the accounting records (otherwise they can steal stock and falsify the ledger).",
        "3. Furthermore, stock counts must be carried out by independent personnel to detect deficits objectively.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Can a person who steals goods cover up their theft if they also write the books?",
        "Custody, recording, and verification must always be kept separate.",
        "Independent verification is essential for honest stock counts.",
    ]
    return make_inventory_question(
        "39_internal_control_division_of_duties_inventory",
        "Internal Control: Division of Duties over Inventory",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, 250_000, 220_000, 300),
    )


def _b40_internal_control_physical_security(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Smartphones & Tablets", "High-End Liquor", "Branded Perfumes & Cosmetics"]
    item = rng.choice(items)

    prompt = (
        f"A distribution centre handling high-value {item} suffers persistent inventory shrinkage. "
        f"Which set of physical security measures and documentation controls provides the most robust deterrent against stock theft?"
    )
    correct = (
        "Restricted biometric warehouse access, continuous CCTV coverage, and mandatory pre-numbered security gate passes "
        "verified and signed by security guards against dispatch notes at all exit gates"
    )
    distractors = [
        "Relying solely on an honesty trust system and leaving warehouse roller doors open during business hours for ventilation",
        "Conducting a physical stock count once every three years and discarding old goods received notes",
        "Allowing delivery drivers to wander freely inside the storage racks while waiting for documentation",
    ]
    sol = [
        "1. Physical security requires controlled, restricted access to storage areas (biometric/access cards).",
        "2. CCTV surveillance monitors loading docks and high-value cages.",
        "3. Security gate control: Goods leaving the premises must be accompanied by pre-numbered dispatch notes and signed security gate passes.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "High-value goods need strict physical access barriers.",
        "Gate passes prevent unauthorized goods from leaving the premises.",
        "Continuous surveillance and access logging deter opportunistic theft.",
    ]
    return make_inventory_question(
        "40_internal_control_physical_security_and_gate_passes",
        "Internal Control: Physical Security & Gate Passes",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, 65, 45),
    )


def _b41_internal_control_three_way_match(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Industrial Generators", "Heavy Vehicle Tyres", "Commercial Air Conditioners"]
    item = rng.choice(items)

    prompt = (
        f"Explain the purpose and mechanics of the 'three-way match' internal control procedure in the procurement of {item} "
        f"before the accounts payable department authorizes payment to a supplier."
    )
    correct = (
        "Cross-checking the authorized Purchase Order, the warehouse Goods Received Note (GRN), and the Supplier's Tax Invoice "
        "to verify that goods billed were actually ordered, physically received in good order, and priced accurately"
    )
    distractors = [
        "Matching the supplier invoice with three different bank account statements before paying cash",
        "Sending three separate copies of the cheque to three different supplier directors",
        "Checking that three separate storemen have physically inspected the warehouse roof for leaks",
    ]
    sol = [
        "1. Purchase Order (PO): Proves goods were officially requisitioned and authorized at agreed prices.",
        "2. Goods Received Note (GRN): Proves goods were physically counted, inspected, and received in the warehouse.",
        "3. Supplier Invoice: The bill demanding payment.",
        "4. The Three-Way Match ensures the business only pays for what was genuinely ordered and actually received.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Three documents: Purchase Order, Goods Received Note, Supplier Tax Invoice.",
        "This prevents paying for fictitious orders or short deliveries.",
        "Accounts payable must never pay an invoice without proof of delivery.",
    ]
    return make_inventory_question(
        "41_internal_control_goods_received_note_three_way_match",
        "Internal Control: Three-Way Match Verification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, 180_000, 180_000, 200),
    )


def _b42_reconstructing_missing_purchases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Solar Inverters", "Precision Lathes", "Commercial Ovens", "Hydraulic Pumps"]
    item = rng.choice(items)
    op_stock = rng.choice([120_000, 150_000, 180_000])
    carriage = rng.choice([15_000, 20_000, 25_000])
    customs = rng.choice([10_000, 12_000, 18_000])
    returns = rng.choice([8_000, 12_000, 15_000])
    cl_stock = rng.choice([140_000, 170_000, 200_000])
    purchases = rng.choice([480_000, 540_000, 620_000, 750_000])

    cos = op_stock + purchases + carriage + customs - returns - cl_stock

    prompt = (
        f"An accountant is reconstructing the annual figures for {item} under the Periodic Inventory System. "
        f"The records show: Opening Stock {rand_fmt(op_stock)}, Carriage on Purchases {rand_fmt(carriage)}, "
        f"Customs Duties {rand_fmt(customs)}, Purchase Returns {rand_fmt(returns)}, Closing Stock {rand_fmt(cl_stock)}, "
        f"and total Cost of Sales of {rand_fmt(cos)}. Calculate the gross purchases figure for the year."
    )
    correct = rand_fmt(purchases)
    distractors = [
        rand_fmt(purchases + carriage),
        rand_fmt(purchases - returns),
        rand_fmt(purchases + returns - customs),
    ]
    sol = [
        f"1. Cost of Sales Formula: Cost of Sales = Opening Stock + Net Purchases + Carriage + Customs - Closing Stock.",
        f"2. {rand_fmt(cos)} = {rand_fmt(op_stock)} + Purchases + {rand_fmt(carriage)} + {rand_fmt(customs)} - {rand_fmt(returns)} - {rand_fmt(cl_stock)}.",
        f"3. Simplify known terms: {rand_fmt(op_stock + carriage + customs - returns - cl_stock)} + Purchases = {rand_fmt(cos)}.",
        f"4. Purchases = {rand_fmt(cos)} - {rand_fmt(op_stock + carriage + customs - returns - cl_stock)} = {rand_fmt(purchases)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Rearrange the periodic Cost of Sales equation to solve for Purchases.",
        "Cost of Sales = Opening Stock + Purchases + Carriage + Customs - Returns - Closing Stock.",
        "Add Closing Stock and Returns, then subtract Opening Stock, Carriage, and Customs from Cost of Sales.",
    ]
    return make_inventory_question(
        "42_reconstructing_missing_purchases_from_cost_of_sales",
        "Reconstructing Missing Purchases from Cost of Sales",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, purchases, cos, 400),
    )


def _b43_reconstructing_missing_closing_units(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["High-Pressure Cleaners", "Industrial Generators", "Heavy-Duty Battery Packs"]
    item = rng.choice(items)
    op_u = rng.choice([200, 300, 400])
    purch_u = rng.choice([1000, 1200, 1500])
    ret_u = rng.choice([30, 40, 50])
    sales_u = rng.choice([800, 1000, 1200])
    stolen_u = rng.choice([20, 25, 30])
    batches = [("Opening", op_u, 500), ("Purchases", purch_u, 550)]

    expected_cl = op_u + purch_u - ret_u - sales_u - stolen_u

    prompt = (
        f"A dealership in {item} started the financial year with {num_fmt(op_u)} units in stock. "
        f"During the year, {num_fmt(purch_u)} units were purchased and {num_fmt(ret_u)} defective units were returned to suppliers. "
        f"Sales records show {num_fmt(sales_u)} units were sold to customers. A police report confirms that {num_fmt(stolen_u)} units "
        f"were stolen during a weekend break-in. How many units should be physically present during the year-end stock count?"
    )
    correct = f"{num_fmt(expected_cl)} units"
    distractors = [
        f"{num_fmt(expected_cl + stolen_u)} units (Failing to subtract stolen units)",
        f"{num_fmt(expected_cl - ret_u)} units (Double counting supplier returns)",
        f"{num_fmt(expected_cl + ret_u)} units (Adding returns instead of subtracting)",
    ]
    sol = [
        f"1. Units Available for Sale = Opening Stock ({num_fmt(op_u)}) + Purchases ({num_fmt(purch_u)}) - Returns to Suppliers ({num_fmt(ret_u)}) = {num_fmt(op_u + purch_u - ret_u)} units.",
        f"2. Deduct Units Sold = {num_fmt(sales_u)} units.",
        f"3. Deduct Stolen Units = {num_fmt(stolen_u)} units.",
        f"4. Expected Physical Closing Stock = {num_fmt(op_u + purch_u - ret_u)} - {num_fmt(sales_u)} - {num_fmt(stolen_u)} = {num_fmt(expected_cl)} units.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Track unit movements step by step.",
        "Add purchases to opening stock, then deduct supplier returns.",
        "Subtract both units sold and stolen units to find closing stock.",
    ]
    return make_inventory_question(
        "43_reconstructing_missing_closing_stock_units",
        "Reconstructing Missing Closing Stock Units",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=(item, batches, expected_cl),
    )


def _b44_reconstructing_missing_unit_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["High-Capacity Solar Batteries", "Electric Motors", "Submersible Pumps"]
    item = rng.choice(items)
    op_u = rng.choice([100, 200])
    op_c = rng.choice([600, 800, 1000])
    op_tot = op_u * op_c
    purch_u = rng.choice([300, 400, 500])
    purch_c = op_c + rng.choice([100, 150, 200])
    purch_tot = purch_u * purch_c
    tot_units = op_u + purch_u
    tot_cost = op_tot + purch_tot
    wavg_c = round(tot_cost / tot_units, 2)
    batches = [("Opening", op_u, op_c), ("Purchases", purch_u, purch_c)]

    prompt = (
        f"A firm dealing in {item} had Opening Inventory of {num_fmt(op_u)} units at {rand_fmt(op_c)} each. "
        f"During the year, a single batch of {num_fmt(purch_u)} units was purchased. "
        f"At year-end, the Weighted Average cost was correctly calculated as {rand_fmt(wavg_c)} per unit. "
        f"Reconstruct the purchase price per unit of the batch purchased during the year."
    )
    correct = rand_fmt(purch_c)
    distractors = [
        rand_fmt(purch_c + 50),
        rand_fmt(purch_c - 50),
        rand_fmt(int(round(wavg_c))),
    ]
    sol = [
        f"1. Total Units Available = Opening Units ({num_fmt(op_u)}) + Purchased Units ({num_fmt(purch_u)}) = {num_fmt(tot_units)} units.",
        f"2. Total Cost of Stock Available = {num_fmt(tot_units)} units × {rand_fmt(wavg_c)} = {rand_fmt(tot_cost)}.",
        f"3. Opening Stock Total Cost = {num_fmt(op_u)} × {rand_fmt(op_c)} = {rand_fmt(op_tot)}.",
        f"4. Cost of Purchased Batch = Total Cost ({rand_fmt(tot_cost)}) - Opening Cost ({rand_fmt(op_tot)}) = {rand_fmt(purch_tot)}.",
        f"5. Unit Purchase Price = {rand_fmt(purch_tot)} ÷ {num_fmt(purch_u)} = {rand_fmt(purch_c)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Total units = Opening units + Purchased units.",
        "Total cost = Total units × Weighted average unit cost.",
        "Subtract opening total cost to find the purchase batch cost, then divide by purchase units.",
    ]
    return make_inventory_question(
        "44_reconstructing_missing_unit_cost_from_weighted_avg",
        "Reconstructing Missing Unit Cost from Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=(item, batches, purch_u),
    )


def _b45_reconstructing_carriage_allocation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Pre-Cast Concrete Pillars", "Structural Steel Beams", "Industrial Valve Assemblies"]
    item = rng.choice(items)
    units = rng.choice([400, 500, 800, 1000])
    unit_inv = rng.choice([250, 300, 400, 500])
    c_per_u = rng.choice([20, 25, 30, 40])
    carriage_tot = units * c_per_u
    landed_cost = unit_inv + c_per_u
    batches = [("Base Invoice", units, unit_inv), ("Landed Unit", units, landed_cost)]

    prompt = (
        f"A construction wholesaler purchased {num_fmt(units)} units of {item} invoiced by the supplier at {rand_fmt(unit_inv)} each. "
        f"The firm paid {rand_fmt(carriage_tot)} in total freight and carriage to deliver the goods to its central depot. "
        f"Under IFRS / GAAP, what is the effective landed cost per unit that must be capitalized into inventory?"
    )
    correct = f"{rand_fmt(landed_cost)} per unit (Invoice price {rand_fmt(unit_inv)} + Carriage {rand_fmt(c_per_u)})"
    distractors = [
        f"{rand_fmt(unit_inv)} per unit (Carriage must be expensed as an operating cost rather than capitalized)",
        f"{rand_fmt(unit_inv + carriage_tot)} per unit (Adding total carriage directly to a single unit's cost)",
        f"{rand_fmt(landed_cost + c_per_u)} per unit (Double counting freight charges)",
    ]
    sol = [
        f"1. Under IAS 2 / GAAP, all costs directly incurred in bringing inventory to its present location and condition must be included in cost.",
        f"2. Carriage per unit = Total Carriage ({rand_fmt(carriage_tot)}) ÷ Units ({num_fmt(units)}) = {rand_fmt(c_per_u)} per unit.",
        f"3. Capitalized Landed Cost per unit = Supplier Invoice Price ({rand_fmt(unit_inv)}) + Carriage ({rand_fmt(c_per_u)}) = {rand_fmt(landed_cost)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carriage on purchases directly adds to the cost of inventory.",
        "Divide total carriage by the total units purchased.",
        "Add the carriage per unit to the supplier's invoice price.",
    ]
    return make_inventory_question(
        "45_reconstructing_missing_carriage_allocation_per_unit",
        "Reconstructing Carriage Allocation per Unit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=(item, batches, units),
    )


def _b46_forensic_theft_syndicate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Copper Telecom Cables", "Commercial Batteries", "Specialized Industrial Solvents"]
    item = rng.choice(items)
    book_units = rng.choice([600, 750, 900])
    unit_cost = rng.choice([300, 400, 500])
    deficit_u = rng.choice([80, 100, 120, 150])
    phys_units = book_units - deficit_u
    book_val = book_units * unit_cost
    deficit_val = deficit_u * unit_cost

    prompt = (
        f"The perpetual inventory records for {item} show closing inventory of {num_fmt(book_units)} units valued at {rand_fmt(book_val)}. "
        f"A surprise forensic physical stock count reveals only {num_fmt(phys_units)} units present in the warehouse. "
        f"Calculate the stock deficit (shortage) in units and monetary terms, and identify the required internal control action."
    )
    correct = (
        f"Deficit: {num_fmt(deficit_u)} units ({rand_fmt(deficit_val)}); reconcile gate security logs with dispatch notes, "
        "conduct employee bag and vehicle searches, and report organized theft to SAPS"
    )
    distractors = [
        f"Surplus: {num_fmt(deficit_u)} units ({rand_fmt(deficit_val)}); credit Trading Stock account and take no security action",
        f"Deficit: {num_fmt(deficit_u)} units ({rand_fmt(deficit_val)}); write off the loss quietly without internal investigation to preserve staff morale",
        f"Deficit: {num_fmt(phys_units)} units ({rand_fmt(phys_units * unit_cost)}); close down the warehouse permanently",
    ]
    sol = [
        f"1. Stock Deficit (Units) = Book Units ({num_fmt(book_units)}) - Physical Count ({num_fmt(phys_units)}) = {num_fmt(deficit_u)} units.",
        f"2. Unit Cost = {rand_fmt(book_val)} ÷ {num_fmt(book_units)} = {rand_fmt(unit_cost)}.",
        f"3. Stock Deficit (Rand Value) = {num_fmt(deficit_u)} units × {rand_fmt(unit_cost)} = {rand_fmt(deficit_val)}.",
        f"4. Internal Control Remedy: Forensic reconciliation of gate passes and vehicle weighbridge logs, rotation of storemen, and reporting to police.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Deficit = Book stock minus Physical stock.",
        "Multiply missing units by unit cost to find the monetary loss.",
        "Internal controls must address the security breach immediately.",
    ]
    return make_inventory_question(
        "46_forensic_audit_inventory_theft_syndicate_detection",
        "Forensic Audit: Inventory Theft Syndicate Detection",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, book_val, phys_units * unit_cost, phys_units),
    )


def _b47_ethical_stock_manipulation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Consumer Electronics", "Luxury Jewelry", "Commercial Refrigeration"]
    item = rng.choice(items)
    inflation_val = rng.choice([150_000, 200_000, 300_000, 400_000])

    prompt = (
        f"Ahead of the financial year-end audit, the managing director instructs the junior inventory accountant to "
        f"artificially inflate the physical closing stock value of {item} by {rand_fmt(inflation_val)} on the inventory sheets. "
        f"Analyze the financial statement impact of this manipulation and state the ethical obligation of the accountant under SAICA / professional codes."
    )
    correct = (
        f"Overstating closing stock by {rand_fmt(inflation_val)} understates Cost of Sales and falsely inflates Gross Profit and Net Profit; "
        "the accountant must refuse to participate, document the instruction, and report the fraud to the Audit Committee"
    )
    distractors = [
        f"Overstating closing stock by {rand_fmt(inflation_val)} increases Cost of Sales and reduces tax, which is fully legal tax avoidance",
        "The accountant must comply with the managing director's order because employees are legally bound to follow executive instructions without question",
        "Inflating closing stock has no impact on profit because profit is determined solely by bank cash balances",
    ]
    sol = [
        f"1. Cost of Sales = Opening Stock + Purchases - Closing Stock. Higher Closing Stock -> Lower Cost of Sales.",
        f"2. Lower Cost of Sales -> Artificially higher Gross Profit and Net Profit.",
        f"3. This misrepresents the financial health of the business to banks, shareholders, and SARS (fraud).",
        f"4. Ethical Obligation: Integrity and objectivity require the accountant to refuse, whistleblow to the Audit Committee, or seek external legal/professional counsel.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Remember: Cost of Sales = Available stock minus Closing stock.",
        "Higher closing stock lowers cost of sales and inflates profit.",
        "Professional accountants must never participate in falsifying accounts.",
    ]
    return make_inventory_question(
        "47_ethical_issue_manipulating_closing_stock_to_inflate_profit",
        "Ethical Issue: Manipulating Closing Stock to Inflate Profit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, 500_000 + inflation_val, 500_000, 200),
    )


def _b48_king_iv_environmental_disposal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Agricultural Pesticides", "Expired Veterinary Medicines", "Lead-Acid Industrial Batteries", "Hazardous Chemical Solvents"]
    item = rng.choice(items)
    cost_val = rng.choice([120_000, 180_000, 250_000])

    prompt = (
        f"A distributor holds {rand_fmt(cost_val)} of expired {item}. To avoid high disposal and incineration fees, "
        f"the operations manager proposes dumping the hazardous inventory in an unmonitored municipal landfill at night. "
        f"Evaluate this proposed action in terms of King IV corporate governance and environmental legislation."
    )
    correct = (
        "Unlawful and unethical: King IV corporate citizenship mandates environmental stewardship; hazardous stock must be destroyed "
        "via certified, compliant waste disposal contractors with issued disposal certificates, and written off in the accounts"
    )
    distractors = [
        "Sound business practice: Minimizing disposal fees maximizes shareholder wealth, which is the sole focus of corporate governance",
        "Permissible provided the company makes a small charitable donation to an environmental non-profit organization",
        "Permissible if the expired stock is mixed with general municipal waste so that it cannot be traced to the company",
    ]
    sol = [
        "1. King IV Principle 1 & Principle 3 define the governing body as the custodian of good corporate citizenship and ethical culture.",
        "2. Entities must account for the impact of their operations on the environment and society (triple bottom line).",
        "3. Dumping hazardous materials violates environmental protection acts and attracts heavy criminal penalties and reputational ruin.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "King IV governance emphasizes responsible corporate citizenship and sustainability.",
        "Hazardous chemical/medical waste disposal is strictly regulated by law.",
        "Financial cost savings cannot justify illegal environmental destruction.",
    ]
    return make_inventory_question(
        "48_king_iv_environmental_responsibility_expired_stock_disposal",
        "King IV Governance & Responsible Disposal of Inventory",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, cost_val, 0, 100),
    )


def _b49_composite_comparative_valuation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Smart Solar Inverters", "Precision Water Pumps", "Commercial Air Conditioners"]
    item = rng.choice(items)
    batches = [("Opening", 100, 1000), ("Batch 1", 200, 1200), ("Batch 2", 300, 1500)]
    tot_u = 100 + 200 + 300  # 600
    tot_cost = 100 * 1000 + 200 * 1200 + 300 * 1500  # 100k + 240k + 450k = 790k
    cl_u = 150
    # FIFO: all 150 from Batch 2 at R1 500 = R225 000
    fifo_val = 150 * 1500
    # Wavg: 790 000 / 600 = 1316.67 * 150 = 197 500
    wavg_val = int(round((tot_cost / tot_u) * cl_u))
    diff = fifo_val - wavg_val

    prompt = (
        f"A supplier of {item} maintains the following inventory records for the financial year:\n"
        f"• Opening stock: 100 units @ R1 000 = R100 000\n"
        f"• Purchases Batch 1: 200 units @ R1 200 = R240 000\n"
        f"• Purchases Batch 2: 300 units @ R1 500 = R450 000\n"
        f"At year-end, a physical stock count reveals {num_fmt(cl_u)} units on hand. "
        f"Calculate the closing stock valuation under FIFO and Weighted Average, and state the comparative difference in Gross Profit."
    )
    correct = (
        f"FIFO: {rand_fmt(fifo_val)}; Weighted Average: {rand_fmt(wavg_val)}; "
        f"FIFO Gross Profit is higher by {rand_fmt(diff)}"
    )
    distractors = [
        f"FIFO: {rand_fmt(wavg_val)}; Weighted Average: {rand_fmt(fifo_val)}; Weighted Average Gross Profit is higher by {rand_fmt(diff)}",
        f"FIFO: {rand_fmt(fifo_val + 25_000)}; Weighted Average: {rand_fmt(wavg_val - 25_000)}; FIFO Gross Profit is higher by {rand_fmt(diff + 50_000)}",
        f"FIFO: {rand_fmt(fifo_val)}; Weighted Average: {rand_fmt(wavg_val)}; Profit is identical under both methods",
    ]
    sol = [
        f"1. Total Units Available = 100 + 200 + 300 = 600 units. Total Cost = {rand_fmt(tot_cost)}.",
        f"2. FIFO Valuation (150 units from latest Batch 2): 150 × R1 500 = {rand_fmt(fifo_val)}.",
        f"3. Weighted Average Cost per unit = {rand_fmt(tot_cost)} ÷ 600 = R1 316,67.",
        f"4. Weighted Average Valuation = 150 units × R1 316,67 = {rand_fmt(wavg_val)}.",
        f"5. Difference in Closing Stock & Gross Profit = {rand_fmt(fifo_val)} - {rand_fmt(wavg_val)} = {rand_fmt(diff)} higher under FIFO.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Under FIFO, closing stock of 150 units comes entirely from the latest purchase batch at R1 500.",
        "Under Weighted Average, find total cost divided by total units, then multiply by 150.",
        "The difference in closing stock translates directly into the difference in gross profit.",
    ]
    return make_inventory_question(
        "49_composite_comparative_inventory_valuation_problem",
        "Composite Comparative Inventory Valuation Problem",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=(item, fifo_val, wavg_val, cl_u),
    )


def _b50_master_comprehensive_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    items = ["Commercial Drone Systems", "Precision Laser Cutters", "Enterprise Telecom Routers"]
    item = rng.choice(items)
    batches = [("Opening", 120, 1500), ("Mid-Year", 280, 1800), ("Year-End", 400, 2200)]
    tot_avail_u = 120 + 280 + 400  # 800
    tot_avail_cost = 120 * 1500 + 280 * 1800 + 400 * 2200  # 180k + 504k + 880k = 1 564 000
    book_cl_u = 200
    phys_cl_u = 180
    deficit_u = book_cl_u - phys_cl_u  # 20 units
    # Under FIFO, 180 physical units valued from latest batch at R2 200 = R396 000
    fifo_phys_val = 180 * 2200
    deficit_val = deficit_u * 2200

    holding_days = 75
    target_days = 45

    prompt = (
        f"A comprehensive audit of {item} yields the following data for the financial year:\n"
        f"• Total units available for sale: {num_fmt(tot_avail_u)} units costing {rand_fmt(tot_avail_cost)}\n"
        f"• Latest purchase batch: 400 units at R2 200 each\n"
        f"• Perpetual book stock at year-end: {num_fmt(book_cl_u)} units\n"
        f"• Physical stock count verified: {num_fmt(phys_cl_u)} units\n"
        f"• Current stock holding period: {holding_days} days (industry benchmark: {target_days} days)\n"
        f"Under FIFO, calculate the physical closing inventory valuation, quantify the stock deficit, "
        f"and provide the required executive governance recommendation."
    )
    correct = (
        f"FIFO Valuation: {rand_fmt(fifo_phys_val)}; Deficit: {num_fmt(deficit_u)} units ({rand_fmt(deficit_val)}); "
        "Recommendation: Implement perpetual cycle counts, biometric warehouse access, gate pass verification, "
        "and discount promotions to reduce excessive holding days"
    )
    distractors = [
        f"FIFO Valuation: {rand_fmt(book_cl_u * 2200)}; Deficit: 0 units (R0); Recommendation: No management action needed",
        f"FIFO Valuation: {rand_fmt(fifo_phys_val - 50_000)}; Deficit: 50 units (R110 000); Recommendation: Cease all sales of this product",
        f"FIFO Valuation: {rand_fmt(fifo_phys_val)}; Deficit: {num_fmt(deficit_u)} units ({rand_fmt(deficit_val)}); Recommendation: Ignore physical count and keep book value",
    ]
    sol = [
        f"1. Physical Count = {num_fmt(phys_cl_u)} units. Under FIFO, these units come from the latest batch at R2 200.",
        f"2. Physical FIFO Closing Inventory = {num_fmt(phys_cl_u)} × R2 200 = {rand_fmt(fifo_phys_val)}.",
        f"3. Stock Deficit = Book Stock ({num_fmt(book_cl_u)}) - Physical Stock ({num_fmt(phys_cl_u)}) = {num_fmt(deficit_u)} units.",
        f"4. Deficit Monetary Loss = {num_fmt(deficit_u)} × R2 200 = {rand_fmt(deficit_val)}.",
        f"5. Operational / Governance Review: Holding period of {holding_days} days exceeds benchmark of {target_days} days (overstocking). Physical security and access controls must be tightened.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "FIFO valuation is based on actual physical units found, priced from the most recent batch.",
        "Deficit = Book units minus physical count units.",
        "Compare holding days (75) to benchmark (45) for governance and inventory control recommendations.",
    ]
    return make_inventory_question(
        "50_master_comprehensive_inventory_valuation_and_audit_case",
        "Master Comprehensive Inventory Valuation & Audit Case",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=(item, holding_days, target_days),
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_comparative_cost_of_sales_fifo_vs_weighted_average": _b26_comparative_cost_of_sales,
    "27_comparative_gross_profit_fifo_vs_weighted_average": _b27_comparative_gross_profit,
    "28_inflationary_impact_on_fifo_vs_weighted_average": _b28_inflationary_impact,
    "29_income_tax_implications_fifo_vs_weighted_average": _b29_income_tax_implications,
    "30_consistency_principle_and_changing_valuation_method": _b30_consistency_principle,
    "31_lower_of_cost_and_net_realisable_value_principle": _b31_lower_of_cost_and_nrv,
    "32_damaged_or_obsolete_stock_write_down_to_nrv": _b32_damaged_or_obsolete_stock,
    "33_stock_turnover_rate_annual_calculation": _b33_stock_turnover_rate,
    "34_stock_holding_period_in_days_calculation": _b34_stock_holding_period_days,
    "35_stock_holding_period_in_months_calculation": _b35_stock_holding_period_months,
    "36_evaluating_stock_turnover_against_industry_norms": _b36_evaluating_stock_turnover,
    "37_overstocking_holding_costs_and_liquidity_risks": _b37_overstocking_holding_costs,
    "38_understocking_stock_out_costs_and_lost_sales": _b38_understocking_stock_out_costs,
    "39_internal_control_division_of_duties_inventory": _b39_internal_control_division_of_duties,
    "40_internal_control_physical_security_and_gate_passes": _b40_internal_control_physical_security,
    "41_internal_control_goods_received_note_three_way_match": _b41_internal_control_three_way_match,
    "42_reconstructing_missing_purchases_from_cost_of_sales": _b42_reconstructing_missing_purchases,
    "43_reconstructing_missing_closing_stock_units": _b43_reconstructing_missing_closing_units,
    "44_reconstructing_missing_unit_cost_from_weighted_avg": _b44_reconstructing_missing_unit_cost,
    "45_reconstructing_missing_carriage_allocation_per_unit": _b45_reconstructing_carriage_allocation,
    "46_forensic_audit_inventory_theft_syndicate_detection": _b46_forensic_theft_syndicate,
    "47_ethical_issue_manipulating_closing_stock_to_inflate_profit": _b47_ethical_stock_manipulation,
    "48_king_iv_environmental_responsibility_expired_stock_disposal": _b48_king_iv_environmental_disposal,
    "49_composite_comparative_inventory_valuation_problem": _b49_composite_comparative_valuation,
    "50_master_comprehensive_inventory_valuation_and_audit_case": _b50_master_comprehensive_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())


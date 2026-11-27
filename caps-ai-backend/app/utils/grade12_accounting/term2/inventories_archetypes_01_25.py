"""Grade 12 Accounting Term 3 Topic 13: Inventories.
Archetypes 01 through 25 (Pillars 1 & 2: Inventory Systems, Cost of Sales, Specific Identification, FIFO & Weighted Average).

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


def _b01_perpetual_vs_periodic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In South African financial accounting, what is the primary operational distinction between "
        "the Perpetual Inventory System and the Periodic Inventory System regarding the recording of Cost of Sales?"
    )
    correct = (
        "In the Perpetual system, Cost of Sales is recorded continuously at the time of each sale and the Trading Stock asset balance is updated constantly; "
        "in the Periodic system, Cost of Sales is calculated only at the end of the accounting period after conducting a physical stock count"
    )
    distractors = [
        "In the Perpetual system, inventory is recorded in a nominal Purchases account, whereas the Periodic system maintains continuous stock cards",
        "The Perpetual system is used exclusively for agricultural livestock, while the Periodic system is mandatory for listed companies",
        "Cost of Sales is calculated daily in the Periodic system and only once every five years in the Perpetual system",
    ]
    sol = [
        "1. Perpetual System: Every sale triggers two entries (Sales at selling price and Cost of Sales/Trading Stock at cost). The ledger reflects current stock continuously.",
        "2. Periodic System: Purchases are accumulated in a nominal Purchases account during the year. Cost of Sales is not recorded during sales transactions.",
        "3. At year-end, a physical stock count determines closing stock, and Cost of Sales is calculated via formula.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Think about when Cost of Sales is entered into the General Ledger.",
        "Perpetual means ongoing/continuous at point of sale.",
        "Periodic means periodically at financial year-end via physical stock count.",
    ]
    return make_inventory_question(
        "01_perpetual_vs_periodic_inventory_system_mechanics",
        "Perpetual vs Periodic Inventory System Mechanics",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Inventory Systems", 100_000, 100_000, 200),
        misconception_tags=["perpetual_vs_periodic_cost_of_sales_timing", "inventory_accounting_systems"],
    )


def _b02_periodic_cost_of_sales_formula(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_stock = rng.choice([80_000, 110_000, 140_000])
    purchases = rng.choice([350_000, 420_000, 500_000])
    close_stock = rng.choice([95_000, 120_000, 150_000])
    cos = open_stock + purchases - close_stock
    prompt = (
        "A business using the Periodic Inventory System extracted the following figures at financial year-end:\n"
        f"• Opening inventory: {rand_fmt(open_stock)}\n"
        f"• Net purchases: {rand_fmt(purchases)}\n"
        f"• Closing inventory (per physical stock count): {rand_fmt(close_stock)}\n"
        "Calculate the Cost of Sales for the financial year."
    )
    correct = rand_fmt(cos)
    distractors = [
        rand_fmt(open_stock + purchases + close_stock),
        rand_fmt(purchases - close_stock),
        rand_fmt(cos + 20_000),
    ]
    sol = [
        "1. Periodic Cost of Sales Formula: Cost of Sales = Opening Stock + Net Purchases - Closing Stock.",
        f"2. Available for Sale = {rand_fmt(open_stock)} + {rand_fmt(purchases)} = {rand_fmt(open_stock + purchases)}.",
        f"3. Cost of Sales = {rand_fmt(open_stock + purchases)} - {rand_fmt(close_stock)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cost of Sales = Opening Stock + Purchases - Closing Stock.",
        f"Add {rand_fmt(open_stock)} and {rand_fmt(purchases)} to find total goods available for sale.",
        f"Subtract closing inventory of {rand_fmt(close_stock)} to find what was sold.",
    ]
    return make_inventory_question(
        "02_periodic_cost_of_sales_fundamental_formula",
        "Periodic System: Fundamental Cost of Sales Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Periodic Cost of Sales", open_stock + purchases, cos, 250),
        misconception_tags=["periodic_cost_of_sales_formula", "closing_stock_deduction_rule"],
    )


def _b03_periodic_cos_carriage_and_customs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_stock = rng.choice([90_000, 120_000, 150_000])
    purchases = rng.choice([400_000, 480_000, 560_000])
    carriage = rng.choice([18_000, 24_000, 30_000])
    customs = rng.choice([25_000, 32_000, 40_000])
    close_stock = rng.choice([105_000, 130_000, 160_000])
    total_cost_purchases = purchases + carriage + customs
    cos = open_stock + total_cost_purchases - close_stock
    prompt = (
        "The accounting records of an importer using the Periodic Inventory System reveal:\n"
        f"• Opening stock: {rand_fmt(open_stock)}\n"
        f"• Purchases of merchandise: {rand_fmt(purchases)}\n"
        f"• Carriage on purchases (freight inwards): {rand_fmt(carriage)}\n"
        f"• Customs duty on imported stock: {rand_fmt(customs)}\n"
        f"• Closing stock on hand: {rand_fmt(close_stock)}\n"
        "Calculate the Cost of Sales."
    )
    correct = rand_fmt(cos)
    distractors = [
        rand_fmt(open_stock + purchases - close_stock),
        rand_fmt(open_stock + total_cost_purchases + close_stock),
        rand_fmt(cos - carriage),
    ]
    sol = [
        "1. All costs incurred to bring inventory to its present location and condition are added to Purchases.",
        f"2. Total Purchases Cost = Purchases ({rand_fmt(purchases)}) + Carriage ({rand_fmt(carriage)}) + Customs ({rand_fmt(customs)}) = {rand_fmt(total_cost_purchases)}.",
        f"3. Cost of Goods Available = Opening ({rand_fmt(open_stock)}) + Purchases Cost ({rand_fmt(total_cost_purchases)}) = {rand_fmt(open_stock + total_cost_purchases)}.",
        f"4. Cost of Sales = Available ({rand_fmt(open_stock + total_cost_purchases)}) - Closing ({rand_fmt(close_stock)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carriage on purchases and customs duties are added to Purchases.",
        "They form part of the landed cost of trading inventory.",
        "Cost of Sales = Opening Stock + Landed Purchases - Closing Stock.",
    ]
    return make_inventory_question(
        "03_periodic_cost_of_sales_carriage_and_customs",
        "Periodic Cost of Sales with Carriage & Customs Duties",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Landed Purchases Cost", purchases, total_cost_purchases, 300),
        misconception_tags=["carriage_inwards_inclusion", "customs_duty_in_cost_of_sales"],
    )


def _b04_periodic_cos_returns_allowances(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_stock = rng.choice([75_000, 95_000, 115_000])
    gross_purchases = rng.choice([380_000, 440_000, 520_000])
    returns = rng.choice([15_000, 22_000, 28_000])
    carriage = rng.choice([12_000, 16_000, 20_000])
    close_stock = rng.choice([85_000, 105_000, 125_000])
    net_purchases = gross_purchases - returns + carriage
    cos = open_stock + net_purchases - close_stock
    prompt = (
        "Given the following data from the books of a retail firm (Periodic Inventory System):\n"
        f"• Opening inventory: {rand_fmt(open_stock)}\n"
        f"• Gross purchases: {rand_fmt(gross_purchases)}\n"
        f"• Purchases returns (Creditors allowances): {rand_fmt(returns)}\n"
        f"• Carriage on purchases: {rand_fmt(carriage)}\n"
        f"• Closing inventory: {rand_fmt(close_stock)}\n"
        "Calculate the Net Purchases and the resulting Cost of Sales."
    )
    correct = f"Net Purchases: {rand_fmt(net_purchases)}; Cost of Sales: {rand_fmt(cos)}"
    distractors = [
        f"Net Purchases: {rand_fmt(gross_purchases + returns)}; Cost of Sales: {rand_fmt(cos + returns * 2)}",
        f"Net Purchases: {rand_fmt(net_purchases)}; Cost of Sales: {rand_fmt(open_stock + gross_purchases - close_stock)}",
        f"Net Purchases: {rand_fmt(gross_purchases - returns)}; Cost of Sales: {rand_fmt(cos - carriage)}",
    ]
    sol = [
        f"1. Net Purchases = Gross Purchases ({rand_fmt(gross_purchases)}) - Returns ({rand_fmt(returns)}) + Carriage ({rand_fmt(carriage)}) = {rand_fmt(net_purchases)}.",
        f"2. Goods Available = Opening ({rand_fmt(open_stock)}) + Net Purchases ({rand_fmt(net_purchases)}) = {rand_fmt(open_stock + net_purchases)}.",
        f"3. Cost of Sales = Goods Available ({rand_fmt(open_stock + net_purchases)}) - Closing ({rand_fmt(close_stock)}) = {rand_fmt(cos)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Returns to suppliers reduce purchases.",
        "Carriage on purchases increases purchases.",
        "Net Purchases = Gross Purchases - Returns + Carriage.",
    ]
    return make_inventory_question(
        "04_periodic_cost_of_sales_returns_and_allowances",
        "Periodic System: Net Purchases and Returns in Cost of Sales",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Net Purchases Flow", gross_purchases, net_purchases, 280),
        misconception_tags=["purchases_returns_deduction", "net_purchases_formula"],
    )


def _b05_trade_discount_vs_cash_discount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    catalog_price = rng.choice([40_000, 60_000, 80_000])
    td_pct = rng.choice([10, 15, 20])
    td_val = int(catalog_price * td_pct / 100)
    inv_price = catalog_price - td_val
    prompt = (
        f"A wholesaler purchased trading stock with a catalog list price of {rand_fmt(catalog_price)} subject to a {td_pct}% trade discount. "
        "The supplier also offers a 5% prompt cash settlement discount if settled within 30 days. "
        "At what amount must the purchase invoice be recorded in the Purchases / Trading Stock account, "
        "and how is the trade discount treated in the General Ledger?"
    )
    correct = (
        f"Record Purchases at the net invoice amount of {rand_fmt(inv_price)}; "
        "trade discount is deducted directly on the invoice and is NEVER recorded in any ledger account"
    )
    distractors = [
        f"Record Purchases at {rand_fmt(catalog_price)} and credit Trade Discount Received account with {rand_fmt(td_val)}",
        f"Record Purchases at {rand_fmt(inv_price - int(inv_price * 0.05))} deducting both trade and cash discounts upfront",
        f"Record Purchases at {rand_fmt(catalog_price)} and debit Discount Allowed with {rand_fmt(td_val)}",
    ]
    sol = [
        f"1. Trade discount ({td_pct}% of {rand_fmt(catalog_price)} = {rand_fmt(td_val)}) is a reduction of catalog price to determine agreed selling price.",
        f"2. Purchases must be recorded strictly net of trade discount: {rand_fmt(catalog_price)} - {rand_fmt(td_val)} = {rand_fmt(inv_price)}.",
        "3. Trade discounts are never recorded in a ledger account; only cash settlement discounts (earned upon early payment) are recorded in Discount Received.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Trade discount is deducted on the invoice before recording.",
        "It is never entered into a separate General Ledger account.",
        "Record purchases at the net price of {rand_fmt(inv_price)}.",
    ]
    return make_inventory_question(
        "05_trade_discount_vs_cash_settlement_discount_recording",
        "Trade Discount vs Cash Settlement Discount Recording",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Invoice Net Price", catalog_price, inv_price, 150),
        misconception_tags=["trade_discount_ledger_omission_rule", "trade_vs_cash_discount_distinction"],
    )


def _b06_import_tariffs_clearing_charges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fob_cost = rng.choice([250_000, 320_000, 400_000])
    freight = rng.choice([35_000, 45_000, 55_000])
    tariffs = rng.choice([25_000, 32_000, 40_000])
    clearing = rng.choice([8_000, 10_000, 12_000])
    landed_cost = fob_cost + freight + tariffs + clearing
    prompt = (
        f"A South African electronics dealer imported inventory with a foreign invoice cost of {rand_fmt(fob_cost)}. "
        f"Associated shipping costs incurred were: Sea freight {rand_fmt(freight)}, Customs import tariffs {rand_fmt(tariffs)}, "
        f"and Port clearing agent fees {rand_fmt(clearing)}. "
        "What is the total landed cost of this inventory to be capitalized in the inventory valuation / Cost of Sales?"
    )
    correct = rand_fmt(landed_cost)
    distractors = [
        rand_fmt(fob_cost),
        rand_fmt(fob_cost + freight),
        rand_fmt(landed_cost - tariffs),
    ]
    sol = [
        "1. Under IFRS (IAS 2) and CAPS, inventory acquisition cost includes purchase price, import duties, freight, handling, and other directly attributable acquisition costs.",
        f"2. Total Landed Cost = Invoice ({rand_fmt(fob_cost)}) + Freight ({rand_fmt(freight)}) + Tariffs ({rand_fmt(tariffs)}) + Clearing ({rand_fmt(clearing)}) = {correct}.",
        "3. These costs are capitalized to inventory and form part of Cost of Sales when the units are sold.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "All costs required to bring goods to the warehouse must be added to inventory cost.",
        "Sea freight, customs tariffs, and clearing fees are all capitalized.",
        "Add all four cost components together.",
    ]
    return make_inventory_question(
        "06_import_tariffs_and_clearing_charges_in_cost_of_sales",
        "Landed Cost: Import Tariffs and Clearing Charges",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Landed Inventory Cost", fob_cost, landed_cost, 200),
        misconception_tags=["landed_cost_capitalization", "import_tariffs_in_cost_of_sales"],
    )


def _b07_physical_stock_count_deficit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ledger_val = rng.choice([180_000, 220_000, 260_000])
    deficit = rng.choice([6_500, 8_200, 11_400, 14_000])
    count_val = ledger_val - deficit
    prompt = (
        f"In a Perpetual Inventory System, the Trading Stock account shows a balance of {rand_fmt(ledger_val)} before year-end adjustments. "
        f"A physical stock count conducted on the last day of the financial year reveals stock on hand valued at {rand_fmt(count_val)}. "
        "What is the required accounting adjustment and financial statement disclosure?"
    )
    correct = (
        f"Debit Trading Stock Deficit {rand_fmt(deficit)} (Operating Expense in Statement of Comprehensive Income) "
        f"and credit Trading Stock {rand_fmt(deficit)} (reducing inventory asset in Balance Sheet)"
    )
    distractors = [
        f"Credit Trading Stock Surplus {rand_fmt(deficit)} and debit Bank {rand_fmt(deficit)}",
        f"Debit Trading Stock {rand_fmt(deficit)} and credit Cost of Sales {rand_fmt(deficit)}",
        f"No entry is made because physical stock counts are internal estimates that cannot adjust ledger accounts",
    ]
    sol = [
        f"1. Physical Count ({rand_fmt(count_val)}) is less than Ledger Balance ({rand_fmt(ledger_val)}) by {rand_fmt(deficit)}.",
        f"2. The difference of {rand_fmt(deficit)} represents stock shrinkage/theft (Trading Stock Deficit).",
        f"3. General Journal Entry: Debit Trading Stock Deficit (Operating Expense) {rand_fmt(deficit)}; Credit Trading Stock (Asset) {rand_fmt(deficit)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "When physical count is less than the ledger balance, stock has been lost/stolen (deficit).",
        "Trading Stock Deficit is an Operating Expense.",
        "Trading Stock asset account must be credited to bring it down to the count figure.",
    ]
    return make_inventory_question(
        "07_physical_stock_count_trading_stock_deficit",
        "Physical Stock Count: Trading Stock Deficit Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Trading Stock Deficit", ledger_val, count_val, 350),
        misconception_tags=["trading_stock_deficit_entry", "shrinkage_operating_expense_classification"],
    )


def _b08_physical_stock_count_surplus(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ledger_val = rng.choice([150_000, 190_000, 230_000])
    surplus = rng.choice([3_500, 4_800, 6_200])
    count_val = ledger_val + surplus
    prompt = (
        f"At year-end, the Trading Stock account in the General Ledger shows {rand_fmt(ledger_val)}. "
        f"The physical stock count yields stock physically present valued at {rand_fmt(count_val)}. "
        "State the journal entry and income statement classification for this discrepancy."
    )
    correct = (
        f"Debit Trading Stock {rand_fmt(surplus)} and credit Trading Stock Surplus {rand_fmt(surplus)} "
        "(disclosed as Other Operating Income in the Statement of Comprehensive Income)"
    )
    distractors = [
        f"Credit Trading Stock {rand_fmt(surplus)} and debit Trading Stock Deficit {rand_fmt(surplus)}",
        f"Debit Cost of Sales {rand_fmt(surplus)} and credit Trading Stock {rand_fmt(surplus)}",
        f"Credit Bank {rand_fmt(surplus)} and debit Retained Income {rand_fmt(surplus)}",
    ]
    sol = [
        f"1. Physical Count ({rand_fmt(count_val)}) exceeds Ledger Balance ({rand_fmt(ledger_val)}) by {rand_fmt(surplus)}.",
        f"2. This surplus arises from unrecorded customer returns or errors during past stock issues.",
        f"3. General Journal Entry: Debit Trading Stock (Asset) {rand_fmt(surplus)}; Credit Trading Stock Surplus (Other Operating Income) {rand_fmt(surplus)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "When physical count exceeds ledger balance, there is a Trading Stock Surplus.",
        "Trading Stock Surplus is an Operating Income.",
        "Debit Trading Stock asset account to bring it up to the physical count.",
    ]
    return make_inventory_question(
        "08_physical_stock_count_trading_stock_surplus",
        "Physical Stock Count: Trading Stock Surplus Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Trading Stock Surplus", ledger_val, count_val, 380),
        misconception_tags=["trading_stock_surplus_entry", "surplus_operating_income_classification"],
    )


def _b09_specific_id_unsold_units(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # 3 distinct models
    m1_buy, m1_sold = 15, 11
    m2_buy, m2_sold = 25, 20
    m3_buy, m3_sold = 20, 16
    m1_left = m1_buy - m1_sold
    m2_left = m2_buy - m2_sold
    m3_left = m3_buy - m3_sold
    tot_left = m1_left + m2_left + m3_left
    prompt = (
        "An appliance retailer uses the Specific Identification method to track major commercial refrigerators:\n"
        f"• Model Arctic-300: Purchased {m1_buy} units | Sold {m1_sold} units\n"
        f"• Model Glacier-500: Purchased {m2_buy} units | Sold {m2_sold} units\n"
        f"• Model Polar-800: Purchased {m3_buy} units | Sold {m3_sold} units\n"
        "Calculate the total number of unsold units remaining on hand at year-end."
    )
    correct = f"{tot_left} units (Arctic: {m1_left}, Glacier: {m2_left}, Polar: {m3_left})"
    distractors = [
        f"{m1_sold + m2_sold + m3_sold} units",
        f"{m1_buy + m2_buy + m3_buy} units",
        f"{tot_left + 5} units",
    ]
    sol = [
        f"1. Model Arctic-300 unsold = {m1_buy} - {m1_sold} = {m1_left} units.",
        f"2. Model Glacier-500 unsold = {m2_buy} - {m2_sold} = {m2_left} units.",
        f"3. Model Polar-800 unsold = {m3_buy} - {m3_sold} = {m3_left} units.",
        f"4. Total unsold units = {m1_left} + {m2_left} + {m3_left} = {tot_left} units.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate unsold units for each distinct model separately.",
        "Unsold Units = Units Purchased - Units Sold.",
        "Sum the unsold units across all three models.",
    ]
    return make_inventory_question(
        "09_specific_identification_method_unsold_units",
        "Specific Identification Method: Unsold Units by Model",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=("Commercial Fridges", [("Arctic-300", m1_buy, 12_000), ("Glacier-500", m2_buy, 18_000), ("Polar-800", m3_buy, 26_000)], tot_left),
        misconception_tags=["specific_identification_unit_count", "model_by_model_inventory_tracking"],
    )


def _b10_specific_id_closing_stock_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    c1, u1 = 12_000, 4
    c2, u2 = 18_000, 5
    c3, u3 = 26_000, 4
    v1 = c1 * u1
    v2 = c2 * u2
    v3 = c3 * u3
    tot_val = v1 + v2 + v3
    prompt = (
        "Under the Specific Identification method, closing inventory consists of:\n"
        f"• Model Arctic-300: {u1} units at cost of {rand_fmt(c1)} each\n"
        f"• Model Glacier-500: {u2} units at cost of {rand_fmt(c2)} each\n"
        f"• Model Polar-800: {u3} units at cost of {rand_fmt(c3)} each\n"
        "Calculate the total valuation of Closing Inventory."
    )
    correct = rand_fmt(tot_val)
    distractors = [
        rand_fmt(tot_val - 20_000),
        rand_fmt(int(((c1 + c2 + c3) / 3) * (u1 + u2 + u3))),
        rand_fmt(tot_val + 24_000),
    ]
    sol = [
        f"1. Arctic-300: {u1} units × {rand_fmt(c1)} = {rand_fmt(v1)}.",
        f"2. Glacier-500: {u2} units × {rand_fmt(c2)} = {rand_fmt(v2)}.",
        f"3. Polar-800: {u3} units × {rand_fmt(c3)} = {rand_fmt(v3)}.",
        f"4. Total Closing Inventory Value = {rand_fmt(v1)} + {rand_fmt(v2)} + {rand_fmt(v3)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Multiply unsold units of each model by their specific unit cost.",
        "Add the model valuations together.",
        f"{rand_fmt(v1)} + {rand_fmt(v2)} + {rand_fmt(v3)} = Total Value.",
    ]
    return make_inventory_question(
        "10_specific_identification_method_closing_stock_value",
        "Specific Identification: Closing Inventory Valuation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Specific ID Closing Stock", tot_val, tot_val, u1 + u2 + u3),
        misconception_tags=["specific_id_cost_aggregation", "exact_cost_multiplication"],
    )


def _b11_specific_id_cost_of_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    c1, s1 = 12_000, 11
    c2, s2 = 18_000, 20
    c3, s3 = 26_000, 16
    cos1 = c1 * s1
    cos2 = c2 * s2
    cos3 = c3 * s3
    tot_cos = cos1 + cos2 + cos3
    prompt = (
        "A luxury motor dealership using Specific Identification sold the following vehicles:\n"
        f"• Sedan Series-A: {s1} vehicles costing {rand_fmt(c1)} each\n"
        f"• SUV Series-B: {s2} vehicles costing {rand_fmt(c2)} each\n"
        f"• Bakkie Series-C: {s3} vehicles costing {rand_fmt(c3)} each\n"
        "Calculate the Cost of Sales for the financial period."
    )
    correct = rand_fmt(tot_cos)
    distractors = [
        rand_fmt(tot_cos - 50_000),
        rand_fmt(tot_cos + 60_000),
        rand_fmt(int(((c1 + c2 + c3) / 3) * (s1 + s2 + s3))),
    ]
    sol = [
        f"1. Cost of Series-A sold = {s1} × {rand_fmt(c1)} = {rand_fmt(cos1)}.",
        f"2. Cost of Series-B sold = {s2} × {rand_fmt(c2)} = {rand_fmt(cos2)}.",
        f"3. Cost of Series-C sold = {s3} × {rand_fmt(c3)} = {rand_fmt(cos3)}.",
        f"4. Total Cost of Sales = {rand_fmt(cos1)} + {rand_fmt(cos2)} + {rand_fmt(cos3)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cost of Sales = Quantity Sold × Specific Unit Cost.",
        "Calculate for each vehicle series and sum the totals.",
        f"Total Cost of Sales = {rand_fmt(tot_cos)}.",
    ]
    return make_inventory_question(
        "11_specific_identification_method_cost_of_sales",
        "Specific Identification: Cost of Sales Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Specific ID Cost of Sales", tot_cos, tot_cos, s1 + s2 + s3),
        misconception_tags=["specific_id_cost_of_sales_sum", "exact_cost_matching_sold_units"],
    )


def _b12_specific_id_gross_profit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales_rev = rng.choice([950_000, 1_100_000, 1_350_000])
    cos = sales_rev - rng.choice([350_000, 420_000, 500_000])
    gp = sales_rev - cos
    markup_pct = round((gp / cos) * 100, 1)
    prompt = (
        f"A jewellery boutique using Specific Identification achieved Total Sales of {rand_fmt(sales_rev)} "
        f"with a verified Cost of Sales of {rand_fmt(cos)}. "
        "Calculate the Gross Profit and the achieved mark-up percentage on cost."
    )
    correct = f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup_pct)}"
    distractors = [
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(round((gp / sales_rev) * 100, 1))}",
        f"Gross Profit: {rand_fmt(sales_rev + cos)}; Mark-up: {pct_fmt(markup_pct)}",
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup_pct // 2)}",
    ]
    sol = [
        f"1. Gross Profit = Sales ({rand_fmt(sales_rev)}) - Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gp)}.",
        f"2. Mark-up % on Cost = (Gross Profit ÷ Cost of Sales) × 100.",
        f"3. Mark-up = ({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100 = {pct_fmt(markup_pct)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Gross Profit = Sales - Cost of Sales.",
        "Mark-up percentage is calculated on Cost of Sales (denominator is Cost of Sales).",
        "Mark-up % = (Gross Profit ÷ Cost of Sales) × 100.",
    ]
    return make_inventory_question(
        "12_specific_identification_method_gross_profit",
        "Specific Identification: Gross Profit & Mark-Up Percentage",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Sales vs Cost of Sales", sales_rev, cos, 100),
        misconception_tags=["markup_on_cost_vs_gross_margin_on_sales", "specific_id_profitability"],
    )


def _b13_stock_theft_unit_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_u = rng.choice([200, 250, 300])
    buy_u = rng.choice([1_000, 1_200, 1_500])
    ret_u = rng.choice([20, 30, 40])
    sold_u = rng.choice([950, 1_150, 1_400])
    expected_u = open_u + buy_u - ret_u - sold_u
    theft_u = rng.choice([15, 22, 28, 35])
    counted_u = expected_u - theft_u
    prompt = (
        "Reconcile the physical inventory units of Soccer Balls for the year ended 28 February 2026:\n"
        f"• Opening stock: {open_u} units\n"
        f"• Purchases during the year: {buy_u} units\n"
        f"• Damaged units returned to suppliers: {ret_u} units\n"
        f"• Units sold: {sold_u} units\n"
        f"• Physical stock count at year-end: {counted_u} units\n"
        "Calculate the number of units missing / stolen."
    )
    correct = f"{theft_u} units missing (Expected: {expected_u} vs Counted: {counted_u})"
    distractors = [
        f"{expected_u} units missing",
        f"{theft_u + 10} units missing",
        f"{counted_u - ret_u} units missing",
    ]
    sol = [
        f"1. Available for Sale Units = Opening ({open_u}) + Purchases ({buy_u}) - Returns ({ret_u}) = {open_u + buy_u - ret_u} units.",
        f"2. Expected Closing Units = Available ({open_u + buy_u - ret_u}) - Units Sold ({sold_u}) = {expected_u} units.",
        f"3. Missing / Stolen Units = Expected Units ({expected_u}) - Physical Count ({counted_u}) = {theft_u} units.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Expected Units = Opening + Purchases - Returns - Sales.",
        f"Compare Expected Units ({expected_u}) with Physical Count ({counted_u}).",
        f"Stolen Units = {expected_u} - {counted_u} = {theft_u}.",
    ]
    return make_inventory_question(
        "13_stock_theft_unit_reconciliation_calculation",
        "Forensic Stock Count: Stolen Inventory Units Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="timeline",
        timeline_vals=("Soccer Balls Count", counted_u, expected_u),
        misconception_tags=["inventory_unit_reconciliation", "stolen_units_formula"],
    )


def _b14_stock_theft_rand_value(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stolen_units = rng.choice([18, 25, 32, 40])
    unit_cost = rng.choice([150, 220, 280, 350])
    rand_loss = stolen_units * unit_cost
    prompt = (
        f"An inventory reconciliation revealed that {stolen_units} designer leather jackets were stolen from the warehouse. "
        f"Under the Weighted Average valuation method, the verified cost price per jacket was {rand_fmt(unit_cost)}. "
        "Calculate the total Rand loss of stolen inventory and state the internal control implication."
    )
    correct = (
        f"{rand_fmt(rand_loss)} loss (Operating Expense) — indicating serious storage facility security lapses or staff collusion"
    )
    distractors = [
        f"{rand_fmt(rand_loss)} gain because the company no longer needs to store these jackets",
        f"{rand_fmt(unit_cost)} loss",
        f"{rand_fmt(rand_loss * 2)} loss",
    ]
    sol = [
        f"1. Total Stolen Inventory Value = Missing Units ({stolen_units}) × Unit Cost ({rand_fmt(unit_cost)}) = {rand_fmt(rand_loss)}.",
        f"2. Disclosed in Statement of Comprehensive Income as Trading Stock Deficit (Operating Expense).",
        "3. Management must review access control, CCTV coverage, and separation of duties in the storeroom.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Multiply the number of stolen units by the cost price per unit.",
        f"Evaluate {stolen_units} × {rand_fmt(unit_cost)} carefully and verify the Rand amount.",
        "Disclosed as Trading Stock Deficit operating expense.",
    ]
    return make_inventory_question(
        "14_stock_theft_rand_value_quantification",
        "Quantifying Rand Value of Stolen Inventory",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Stolen Inventory Value", rand_loss, rand_loss, stolen_units),
        misconception_tags=["stolen_stock_rand_valuation", "theft_operating_loss_classification"],
    )


def _b15_trading_account_periodic_closings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales = 900_000
    open_stock = 80_000
    purchases = 500_000
    carriage = 20_000
    close_stock = 100_000
    cos = open_stock + purchases + carriage - close_stock
    gp = sales - cos
    prompt = (
        "In the Periodic Inventory System, which accounts are transferred to the DEBIT side of the final Trading Account "
        "at year-end to establish Cost of Sales and Gross Profit?"
    )
    correct = "Opening Stock, Purchases, and Carriage on Purchases (transferred to the Debit side); Closing Stock and Sales are credited"
    distractors = [
        "Sales and Closing Stock (transferred to the Debit side); Purchases and Opening Stock are credited",
        "Only Sales and Salaries are debited to the Trading Account",
        "Trading Stock and Bank Overdraft are debited to the Trading Account",
    ]
    sol = [
        "1. In the Periodic system, the Trading Account acts as a calculation account for Gross Profit.",
        "2. Debit side of Trading Account receives: Opening Stock, Purchases, Carriage on Purchases, Customs Duties.",
        "3. Credit side of Trading Account receives: Sales and Closing Stock (which also opens the new asset in Trading Stock).",
        f"4. The balancing credit figure is Gross Profit (transferred to Profit and Loss Account).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debit side reflects the cost of acquiring goods (Opening Stock, Purchases, Freight).",
        "Credit side reflects revenue generated (Sales) plus unsold goods (Closing Stock).",
        "The difference represents Gross Profit.",
    ]
    return make_inventory_question(
        "15_trading_account_periodic_system_closing_transfers",
        "Periodic System: Trading Account Year-End Closing Transfers",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Periodic Trading Account", sales, gp, 400),
        misconception_tags=["trading_account_closing_entries", "periodic_system_ledger_closing"],
    )


def _b16_fifo_valuation_most_recent_batches(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    # Most recent batches
    b1_u, b1_c = 100, 250  # Latest batch (December)
    b2_u, b2_c = 150, 220  # Second latest (September)
    b3_u, b3_c = 200, 180  # Earlier (May)
    closing_u = 180
    # FIFO: 100 from Dec @ 250 + 80 from Sept @ 220
    v1 = b1_u * b1_c  # 25 000
    from_b2 = closing_u - b1_u  # 80 units
    v2 = from_b2 * b2_c  # 17 600
    fifo_val = v1 + v2
    prompt = (
        "A business using the FIFO method has 180 unsold units on hand on 31 December 2025. Purchases were as follows:\n"
        f"• May: {b3_u} units @ {rand_fmt(b3_c)}\n"
        f"• September: {b2_u} units @ {rand_fmt(b2_c)}\n"
        f"• December: {b1_u} units @ {rand_fmt(b1_c)}\n"
        "Calculate the valuation of Closing Inventory under the FIFO method."
    )
    correct = rand_fmt(fifo_val)
    distractors = [
        rand_fmt(closing_u * b3_c),
        rand_fmt(closing_u * b1_c),
        rand_fmt(fifo_val + 5_000),
    ]
    sol = [
        "1. Under FIFO (First-In, First-Out), older stock was sold first; closing stock comes strictly from the MOST RECENT purchases.",
        f"2. December batch: Take all {b1_u} units @ {rand_fmt(b1_c)} = {rand_fmt(v1)}.",
        f"3. September batch: Take remaining {from_b2} units ({closing_u} - {b1_u}) @ {rand_fmt(b2_c)} = {rand_fmt(v2)}.",
        f"4. Total FIFO Closing Inventory Value = {rand_fmt(v1)} + {rand_fmt(v2)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "FIFO values ending inventory from the most recent purchases backwards.",
        f"First take all {b1_u} units from the latest December batch.",
        f"Then take the remaining {from_b2} units from the September batch.",
    ]
    return make_inventory_question(
        "16_fifo_valuation_most_recent_batches_allocation",
        "FIFO Valuation: Allocating Most Recent Purchase Batches",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="batches",
        batches_vals=("Product Inventory", [("May", b3_u, b3_c), ("September", b2_u, b2_c), ("December", b1_u, b1_c)], closing_u),
        misconception_tags=["fifo_most_recent_batches_allocation", "fifo_chronological_reversal_rule"],
    )


def _b17_fifo_closing_stock_with_carriage(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    u_dec = 120
    base_cost = rng.choice([300, 350, 400])
    carriage_per_unit = 25
    effective_cost = base_cost + carriage_per_unit
    tot_val = u_dec * effective_cost
    prompt = (
        f"Under FIFO, closing inventory of 120 gas heaters is valued from the December batch (120 units at {rand_fmt(base_cost)} each). "
        f"The business paid delivery carriage of {rand_fmt(carriage_per_unit)} per unit on this batch. "
        "Calculate the total FIFO valuation of closing inventory."
    )
    correct = rand_fmt(tot_val)
    distractors = [
        rand_fmt(u_dec * base_cost),
        rand_fmt(tot_val - 1_200),
        rand_fmt(tot_val + 2_400),
    ]
    sol = [
        f"1. Landed Cost per Unit = Base Invoice Cost ({rand_fmt(base_cost)}) + Carriage per unit ({rand_fmt(carriage_per_unit)}) = {rand_fmt(effective_cost)}.",
        f"2. FIFO Closing Stock Valuation = 120 units × {rand_fmt(effective_cost)} = {correct}.",
        "3. Carriage on purchases must be capitalized into the unit cost of ending inventory.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Add carriage on purchases per unit to the base unit cost.",
        f"Evaluate Landed Cost = {rand_fmt(base_cost)} + {rand_fmt(carriage_per_unit)} carefully and verify the Rand amount.",
        f"Multiply 120 units by {rand_fmt(effective_cost)}.",
    ]
    return make_inventory_question(
        "17_fifo_valuation_closing_stock_with_carriage",
        "FIFO Closing Stock Valuation Including Carriage",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("FIFO Landed Stock", u_dec * base_cost, tot_val, u_dec),
        misconception_tags=["carriage_capitalization_fifo", "landed_cost_unit_multiplication"],
    )


def _b18_fifo_cost_of_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_val = rng.choice([60_000, 75_000, 90_000])
    purch_val = rng.choice([320_000, 380_000, 450_000])
    avail = open_val + purch_val
    fifo_close = rng.choice([85_000, 105_000, 125_000])
    cos = avail - fifo_close
    prompt = (
        "In a Periodic Inventory System using FIFO valuation:\n"
        f"• Value of opening stock: {rand_fmt(open_val)}\n"
        f"• Value of net purchases (including carriage): {rand_fmt(purch_val)}\n"
        f"• Value of closing inventory under FIFO: {rand_fmt(fifo_close)}\n"
        "Calculate the Cost of Sales under FIFO."
    )
    correct = rand_fmt(cos)
    distractors = [
        rand_fmt(avail + fifo_close),
        rand_fmt(purch_val - fifo_close),
        rand_fmt(cos - 10_000),
    ]
    sol = [
        f"1. Cost of Goods Available for Sale = Opening ({rand_fmt(open_val)}) + Purchases ({rand_fmt(purch_val)}) = {rand_fmt(avail)}.",
        f"2. FIFO Cost of Sales = Available ({rand_fmt(avail)}) - FIFO Closing Stock ({rand_fmt(fifo_close)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate total cost of goods available for sale first.",
        "Subtract the FIFO closing inventory valuation.",
        f"{rand_fmt(avail)} - {rand_fmt(fifo_close)} = {rand_fmt(cos)}.",
    ]
    return make_inventory_question(
        "18_fifo_cost_of_sales_periodic_system",
        "FIFO Cost of Sales Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("FIFO Cost of Sales", avail, cos, 200),
        misconception_tags=["fifo_cost_of_sales_deduction", "available_goods_fifo_formula"],
    )


def _b19_fifo_gross_profit_and_markup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales = rng.choice([600_000, 750_000, 900_000])
    cos = sales - rng.choice([250_000, 300_000, 360_000])
    gp = sales - cos
    markup = round((gp / cos) * 100, 1)
    prompt = (
        f"A retail clothing store using FIFO recorded Total Sales of {rand_fmt(sales)} and FIFO Cost of Sales of {rand_fmt(cos)}. "
        "Calculate the Gross Profit and the achieved mark-up percentage on cost."
    )
    correct = f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup)}"
    distractors = [
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(round((gp / sales) * 100, 1))}",
        f"Gross Profit: {rand_fmt(sales + cos)}; Mark-up: {pct_fmt(markup)}",
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup // 2)}",
    ]
    sol = [
        f"1. Gross Profit = Sales ({rand_fmt(sales)}) - FIFO Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gp)}.",
        f"2. Mark-up % on Cost = (Gross Profit ÷ Cost of Sales) × 100.",
        f"3. Mark-up = ({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100 = {pct_fmt(markup)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Gross Profit = Sales - Cost of Sales.",
        "Mark-up percentage is calculated on Cost of Sales.",
        f"Mark-up % = ({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100.",
    ]
    return make_inventory_question(
        "19_fifo_gross_profit_and_markup_percentage",
        "FIFO Gross Profit & Mark-Up Percentage Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Sales vs FIFO COS", sales, cos, 150),
        misconception_tags=["fifo_gross_profit_calculation", "markup_on_cost_denominator"],
    )


def _b20_weighted_average_unit_cost(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_u = rng.choice([100, 150, 200])
    open_cost = rng.choice([120, 140, 160])
    open_val = open_u * open_cost

    buy_u = rng.choice([400, 500, 600])
    buy_cost = open_cost + rng.choice([20, 30, 40])
    buy_val = buy_u * buy_cost

    tot_val = open_val + buy_val
    tot_u = open_u + buy_u
    wa_cost = round(tot_val / tot_u, 2)
    prompt = (
        "Calculate the Weighted Average Cost per unit from the following inventory records:\n"
        f"• Opening stock: {open_u} units valued at {rand_fmt(open_val)} ({rand_fmt(open_cost)} each)\n"
        f"• Purchases: {buy_u} units valued at {rand_fmt(buy_val)} ({rand_fmt(buy_cost)} each)\n"
        "State the Weighted Average Cost per unit (rounded to the nearest cent)."
    )
    correct = rand_fmt(wa_cost)
    simple_avg = round((open_cost + buy_cost) / 2, 2)
    distractors = [
        rand_fmt(simple_avg),
        rand_fmt(buy_cost),
        rand_fmt(wa_cost + 10),
    ]
    sol = [
        "1. Weighted Average Formula: Total Cost of Available Stock ÷ Total Units Available.",
        f"2. Total Value = {rand_fmt(open_val)} + {rand_fmt(buy_val)} = {rand_fmt(tot_val)}.",
        f"3. Total Units = {open_u} + {buy_u} = {tot_u} units.",
        f"4. Weighted Average Unit Cost = {rand_fmt(tot_val)} ÷ {tot_u} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Do not calculate a simple average of the unit costs.",
        "Weighted Average = Total Cost of Goods Available ÷ Total Units Available.",
        f"Divide {rand_fmt(tot_val)} by {tot_u} units.",
    ]
    return make_inventory_question(
        "20_weighted_average_unit_cost_calculation",
        "Weighted Average Unit Cost Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Weighted Average Unit Cost", int(wa_cost * tot_u), int(wa_cost * tot_u), tot_u),
        misconception_tags=["simple_average_vs_weighted_average_fallacy", "wa_unit_cost_formula"],
    )


def _b21_wa_with_carriage_and_returns(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_u, open_val = 120, 24_000  # R200/u
    buy_u, gross_buy_val = 500, 125_000  # R250/u
    ret_u, ret_val = 20, 5_000  # returned @ R250
    carriage = 6_000

    net_buy_u = buy_u - ret_u  # 480
    net_buy_val = gross_buy_val - ret_val + carriage  # 126 000

    tot_val = open_val + net_buy_val  # 150 000
    tot_u = open_u + net_buy_u  # 600
    wa_cost = round(tot_val / tot_u, 2)  # R250,00
    prompt = (
        "From the records of a retail store for the year ended 28 February:\n"
        f"• Opening stock: {open_u} units valued at {rand_fmt(open_val)}\n"
        f"• Gross purchases: {buy_u} units costing {rand_fmt(gross_buy_val)}\n"
        f"• Purchases returns: {ret_u} units returned to suppliers ({rand_fmt(ret_val)})\n"
        f"• Carriage on purchases paid: {rand_fmt(carriage)}\n"
        "Calculate the Weighted Average Cost per unit."
    )
    correct = rand_fmt(wa_cost)
    wrong_without_carriage = round((open_val + gross_buy_val - ret_val) / tot_u, 2)
    distractors = [
        rand_fmt(wrong_without_carriage),
        rand_fmt(wa_cost + 15),
        rand_fmt(wa_cost - 15),
    ]
    sol = [
        f"1. Net Units Available = Opening ({open_u}) + Purchases ({buy_u}) - Returns ({ret_u}) = {tot_u} units.",
        f"2. Net Cost Available = Opening ({rand_fmt(open_val)}) + Purchases ({rand_fmt(gross_buy_val)}) - Returns ({rand_fmt(ret_val)}) + Carriage ({rand_fmt(carriage)}) = {rand_fmt(tot_val)}.",
        f"3. Weighted Average Unit Cost = {rand_fmt(tot_val)} ÷ {tot_u} units = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Deduct returns from both units and Rand purchase costs.",
        "Add carriage on purchases to the total Rand cost.",
        "Divide total adjusted cost by total net units available.",
    ]
    return make_inventory_question(
        "21_weighted_average_unit_cost_with_carriage_and_returns",
        "Weighted Average Unit Cost Adjusted for Returns and Carriage",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Weighted Average with Freight", tot_val, tot_val, tot_u),
        misconception_tags=["returns_deduction_wa_formula", "carriage_inclusion_weighted_avg"],
    )


def _b22_wa_closing_stock_valuation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    wa_cost = rng.choice([180, 220, 250, 310])
    close_u = rng.choice([75, 90, 110, 140])
    close_val = wa_cost * close_u
    prompt = (
        f"A business determined its Weighted Average Cost per unit to be {rand_fmt(wa_cost)}. "
        f"A physical stock count at financial year-end established that {close_u} units remain on hand. "
        "Calculate the closing inventory valuation under the Weighted Average method."
    )
    correct = rand_fmt(close_val)
    distractors = [
        rand_fmt(close_val - 5_000),
        rand_fmt(close_val + 5_000),
        rand_fmt(wa_cost * (close_u + 10)),
    ]
    sol = [
        "1. Closing Stock Value (WA) = Units on Hand × Weighted Average Cost per Unit.",
        f"2. Calculation = {close_u} units × {rand_fmt(wa_cost)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Multiply closing units on hand by the weighted average unit cost.",
        f"{close_u} × {rand_fmt(wa_cost)} = Closing Inventory Value.",
        "This figure is entered in the Balance Sheet under Inventories (Note 5).",
    ]
    return make_inventory_question(
        "22_weighted_average_closing_stock_valuation",
        "Weighted Average Closing Stock Valuation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Weighted Average Closing Stock", close_val, close_val, close_u),
        misconception_tags=["weighted_avg_closing_stock_math", "closing_units_wa_multiplication"],
    )


def _b23_wa_cost_of_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    tot_cost = rng.choice([350_000, 420_000, 500_000])
    wa_close = rng.choice([70_000, 85_000, 105_000])
    cos = tot_cost - wa_close
    prompt = (
        f"Total cost of goods available for sale under the Weighted Average method was {rand_fmt(tot_cost)}. "
        f"The closing stock valuation under Weighted Average was calculated at {rand_fmt(wa_close)}. "
        "Calculate the Cost of Sales under the Weighted Average method."
    )
    correct = rand_fmt(cos)
    distractors = [
        rand_fmt(tot_cost + wa_close),
        rand_fmt(cos - 20_000),
        rand_fmt(wa_close * 3),
    ]
    sol = [
        f"1. Cost of Sales (WA) = Cost of Goods Available ({rand_fmt(tot_cost)}) - Closing Stock Value ({rand_fmt(wa_close)}).",
        f"2. Cost of Sales = {rand_fmt(tot_cost)} - {rand_fmt(wa_close)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cost of Sales = Available for Sale - Closing Stock.",
        f"Subtract {rand_fmt(wa_close)} from {rand_fmt(tot_cost)}.",
        f"Cost of Sales = {rand_fmt(cos)}.",
    ]
    return make_inventory_question(
        "23_weighted_average_cost_of_sales_calculation",
        "Weighted Average Cost of Sales Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Weighted Average COS", tot_cost, cos, 300),
        misconception_tags=["wa_cost_of_sales_deduction", "periodic_wa_cost_of_sales"],
    )


def _b24_wa_gross_profit_and_markup(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales = rng.choice([700_000, 850_000, 1_000_000])
    cos = sales - rng.choice([300_000, 350_000, 400_000])
    gp = sales - cos
    markup = round((gp / cos) * 100, 1)
    prompt = (
        f"Using the Weighted Average method, a hardware business recorded Sales of {rand_fmt(sales)} "
        f"and Cost of Sales of {rand_fmt(cos)}. "
        "Calculate the Gross Profit and mark-up percentage achieved on cost."
    )
    correct = f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup)}"
    distractors = [
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(round((gp / sales) * 100, 1))}",
        f"Gross Profit: {rand_fmt(sales + cos)}; Mark-up: {pct_fmt(markup)}",
        f"Gross Profit: {rand_fmt(gp)}; Mark-up: {pct_fmt(markup // 2)}",
    ]
    sol = [
        f"1. Gross Profit = Sales ({rand_fmt(sales)}) - Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gp)}.",
        f"2. Mark-up % on Cost = (Gross Profit ÷ Cost of Sales) × 100.",
        f"3. Mark-up = ({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100 = {pct_fmt(markup)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Gross Profit = Sales - Cost of Sales.",
        "Mark-up % on Cost = (Gross Profit ÷ Cost of Sales) × 100.",
        f"Mark-up = ({rand_fmt(gp)} ÷ {rand_fmt(cos)}) × 100.",
    ]
    return make_inventory_question(
        "24_weighted_average_gross_profit_and_markup",
        "Weighted Average Gross Profit & Mark-Up Percentage",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("Sales vs WA COS", sales, cos, 250),
        misconception_tags=["wa_gross_profit_calculation", "markup_on_cost_wa"],
    )


def _b25_comparative_closing_stock_fifo_vs_wa(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    u_on_hand = 150
    # Inflationary environment: FIFO gives R240/u, WA gives R210/u
    fifo_cost = 240
    wa_cost = 210
    fifo_val = u_on_hand * fifo_cost  # 36 000
    wa_val = u_on_hand * wa_cost  # 31 500
    diff = fifo_val - wa_val  # 4 500
    prompt = (
        f"During a financial year with rising purchase prices, {u_on_hand} unsold units remained at year-end. "
        f"Under FIFO, closing stock was valued at {rand_fmt(fifo_val)} ({rand_fmt(fifo_cost)}/unit), "
        f"while under Weighted Average, closing stock was valued at {rand_fmt(wa_val)} ({rand_fmt(wa_cost)}/unit). "
        "State which method produces the higher Balance Sheet inventory asset valuation and calculate the difference."
    )
    correct = f"FIFO produces the higher valuation by {rand_fmt(diff)}"
    distractors = [
        f"Weighted Average produces the higher valuation by {rand_fmt(diff)}",
        f"Both methods produce identical valuations of {rand_fmt(fifo_val)}",
        f"FIFO produces a lower valuation by {rand_fmt(diff)}",
    ]
    sol = [
        f"1. In an inflationary environment (prices rising), FIFO values ending stock at the most recent, higher purchase prices ({rand_fmt(fifo_val)}).",
        f"2. Weighted Average averages earlier cheaper stock with recent expensive stock, producing a lower valuation ({rand_fmt(wa_val)}).",
        f"3. FIFO closing inventory exceeds Weighted Average by: {rand_fmt(fifo_val)} - {rand_fmt(wa_val)} = {rand_fmt(diff)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "In periods of inflation, recent purchase prices are higher than earlier prices.",
        "FIFO assigns recent higher prices to closing inventory.",
        f"Difference = {rand_fmt(fifo_val)} - {rand_fmt(wa_val)} = {rand_fmt(diff)}.",
    ]
    return make_inventory_question(
        "25_comparative_closing_stock_fifo_vs_weighted_average",
        "Comparative Closing Stock: FIFO vs Weighted Average",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="bar",
        bar_vals=("FIFO vs WA Stock", fifo_val, wa_val, u_on_hand),
        misconception_tags=["fifo_vs_wa_inflationary_impact", "higher_asset_valuation_fifo"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_perpetual_vs_periodic_inventory_system_mechanics": _b01_perpetual_vs_periodic,
    "02_periodic_cost_of_sales_fundamental_formula": _b02_periodic_cost_of_sales_formula,
    "03_periodic_cost_of_sales_carriage_and_customs": _b03_periodic_cos_carriage_and_customs,
    "04_periodic_cost_of_sales_returns_and_allowances": _b04_periodic_cos_returns_allowances,
    "05_trade_discount_vs_cash_settlement_discount_recording": _b05_trade_discount_vs_cash_discount,
    "06_import_tariffs_and_clearing_charges_in_cost_of_sales": _b06_import_tariffs_clearing_charges,
    "07_physical_stock_count_trading_stock_deficit": _b07_physical_stock_count_deficit,
    "08_physical_stock_count_trading_stock_surplus": _b08_physical_stock_count_surplus,
    "09_specific_identification_method_unsold_units": _b09_specific_id_unsold_units,
    "10_specific_identification_method_closing_stock_value": _b10_specific_id_closing_stock_value,
    "11_specific_identification_method_cost_of_sales": _b11_specific_id_cost_of_sales,
    "12_specific_identification_method_gross_profit": _b12_specific_id_gross_profit,
    "13_stock_theft_unit_reconciliation_calculation": _b13_stock_theft_unit_reconciliation,
    "14_stock_theft_rand_value_quantification": _b14_stock_theft_rand_value,
    "15_trading_account_periodic_system_closing_transfers": _b15_trading_account_periodic_closings,
    "16_fifo_valuation_most_recent_batches_allocation": _b16_fifo_valuation_most_recent_batches,
    "17_fifo_valuation_closing_stock_with_carriage": _b17_fifo_closing_stock_with_carriage,
    "18_fifo_cost_of_sales_periodic_system": _b18_fifo_cost_of_sales,
    "19_fifo_gross_profit_and_markup_percentage": _b19_fifo_gross_profit_and_markup,
    "20_weighted_average_unit_cost_calculation": _b20_weighted_average_unit_cost,
    "21_weighted_average_unit_cost_with_carriage_and_returns": _b21_wa_with_carriage_and_returns,
    "22_weighted_average_closing_stock_valuation": _b22_wa_closing_stock_valuation,
    "23_weighted_average_cost_of_sales_calculation": _b23_wa_cost_of_sales,
    "24_weighted_average_gross_profit_and_markup": _b24_wa_gross_profit_and_markup,
    "25_comparative_closing_stock_fifo_vs_weighted_average": _b25_comparative_closing_stock_fifo_vs_wa,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

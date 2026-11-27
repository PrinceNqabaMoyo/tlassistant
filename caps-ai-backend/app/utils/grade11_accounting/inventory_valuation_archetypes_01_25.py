"""Grade 11 Accounting Term 4 Topic 16: Inventory systems — Archetypes 01 to 25.

Subskills:
01: 01_perpetual_vs_periodic_fundamental_comparison
02: 02_perpetual_system_merchandise_purchase_recording
03: 03_periodic_system_merchandise_purchase_recording
04: 04_perpetual_system_sale_dual_entry_cost_of_sales
05: 05_periodic_system_sale_single_entry_no_cost_of_sales
06: 06_carriage_on_purchases_perpetual_vs_periodic_treatment
07: 07_customs_and_import_duties_treatment
08: 08_creditors_allowances_and_goods_returned_to_suppliers
09: 09_owner_merchandise_drawings_adjustment
10: 10_trading_stock_donations_and_advertising_samples
11: 11_trade_discount_vs_cash_settlement_discount_on_purchases
12: 12_trading_account_structure_in_periodic_system
13: 13_cost_of_sales_calculation_formula_periodic_system
14: 14_advantages_and_disadvantages_perpetual_inventory
15: 15_advantages_and_disadvantages_periodic_inventory
16: 16_physical_stock_take_purpose_and_procedure
17: 17_trading_stock_deficit_calculation_perpetual
18: 18_trading_stock_surplus_calculation_perpetual
19: 19_stock_theft_concealment_in_periodic_system
20: 20_internal_control_over_inventory_safeguarding
21: 21_fifo_valuation_closing_stock_calculation
22: 22_fifo_valuation_cost_of_sales_calculation
23: 23_weighted_average_cost_per_unit_calculation
24: 24_weighted_average_closing_stock_and_cost_of_sales
25: 25_specific_identification_method_application
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade11_accounting.inventory_valuation_common import (
    BUSINESS_NAMES,
    build_perpetual_vs_periodic_comparison_svg,
    build_stock_card_valuation_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    shuffle_options,
)

# =====================================================================
# ARCHETYPES 01–15: PERPETUAL VS PERIODIC SYSTEMS, ACCOUNTS & ENTRIES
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


def arch_01(seed: int | None = None) -> Dict[str, Any]:
    """01_perpetual_vs_periodic_fundamental_comparison."""
    r = random.Random(seed)
    sub = "01_perpetual_vs_periodic_fundamental_comparison"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} ({city}), managed by {owner}, is reviewing its inventory accounting procedures. "
        "Which statement correctly compares the fundamental difference in recording trading stock and Cost of Sales "
        "between the Perpetual and Periodic inventory systems?"
    )
    correct = (
        "Under the Perpetual system, the Trading Stock account and Cost of Sales are updated continuously at the time of each sale, "
        "whereas under the Periodic system, purchases are recorded in a Purchases account and Cost of Sales is only calculated at year-end."
    )
    wrongs = [
        "Under the Perpetual system, no general ledger accounts are kept during the year, whereas the Periodic system updates stock daily.",
        "Under the Periodic system, Cost of Sales is recorded in the Cash Receipts Journal for every individual cash sale.",
        "Under the Perpetual system, physical stocktaking is completely prohibited by South African national curriculum standards.",
        "Both systems update the Trading Stock balance continually, but only the Periodic system uses computerised barcode scanners.",
        "Under the Perpetual system, merchandise purchases are debited directly to the Trading Account at the end of each week.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Comparison of Inventory Systems for {firm}:**\n\n"
        "- **Perpetual Inventory System:**\n"
        "  • Inventory balance is updated continuously after every purchase and sale.\n"
        "  • Main Account: **Trading Stock** (Balance Sheet asset).\n"
        "  • **Cost of Sales** is recorded at the moment of each sale (in CRJ or DJ).\n"
        "- **Periodic Inventory System:**\n"
        "  • Inventory is NOT updated continuously; no Cost of Sales recorded during the year.\n"
        "  • Purchases are debited to a **Purchases** account (Nominal account).\n"
        "  • Cost of Sales is calculated at financial year-end using a physical stock count."
    )
    hints = make_hints(
        "Does the periodic system record Cost of Sales at the time goods are sold?",
        "Recall when Cost of Sales is determined in each system.",
        "Perpetual updates continuously on each sale; Periodic calculates Cost of Sales at year-end.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_02(seed: int | None = None) -> Dict[str, Any]:
    """02_perpetual_system_merchandise_purchase_recording."""
    r = random.Random(seed)
    sub = "02_perpetual_system_merchandise_purchase_recording"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cost_cash = r.choice([15000, 18500, 22000, 26500])
    cost_credit = r.choice([32000, 45000, 58000, 64000])
    total_purchases = cost_cash + cost_credit

    q = (
        f"{firm} operates the **Perpetual Inventory System**. During July, the business purchased trading stock for "
        f"{rand_fmt(cost_cash)} cash (paid by EFT) and {rand_fmt(cost_credit)} on credit from suppliers. "
        "How are these merchandise acquisitions recorded in the General Ledger under the Perpetual system?"
    )
    correct = (
        f"Debit Trading Stock {rand_fmt(total_purchases)}; Credit Bank {rand_fmt(cost_cash)} and Credit Creditors Control {rand_fmt(cost_credit)}."
    )
    wrongs = [
        f"Debit Purchases {rand_fmt(total_purchases)}; Credit Bank {rand_fmt(cost_cash)} and Credit Creditors Control {rand_fmt(cost_credit)}.",
        f"Debit Cost of Sales {rand_fmt(total_purchases)}; Credit Trading Stock {rand_fmt(total_purchases)}.",
        f"Debit Trading Stock {rand_fmt(cost_cash)}; Credit Purchases {rand_fmt(cost_credit)}.",
        f"Debit Bank {rand_fmt(cost_cash)} and Debit Creditors Control {rand_fmt(cost_credit)}; Credit Trading Stock {rand_fmt(total_purchases)}.",
        f"Debit Trading Account {rand_fmt(total_purchases)}; Credit Bank {rand_fmt(total_purchases)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Transaction", "Journal", "Debit Entry", "Credit Entry", "Amount"],
        [
            ["Cash Purchases", "CPJ", "Trading Stock (Asset +)", "Bank (Asset −)", rand_fmt(cost_cash)],
            ["Credit Purchases", "CJ", "Trading Stock (Asset +)", "Creditors Control (Liability +)", rand_fmt(cost_credit)],
            ["Total Inventory Increase", "--", "Trading Stock", "--", rand_fmt(total_purchases)],
        ],
    )
    worked = (
        f"**Recording Purchases under Perpetual System for {firm}:**\n\n"
        f"{table}\n\n"
        "- In the **Perpetual System**, all merchandise purchased is debited directly to the **Trading Stock** account.\n"
        f"- Total Debit to Trading Stock: {rand_fmt(cost_cash)} + {rand_fmt(cost_credit)} = **{rand_fmt(total_purchases)}**.\n"
        f"- Credits: Bank ({rand_fmt(cost_cash)}) and Creditors Control ({rand_fmt(cost_credit)})."
    )
    hints = make_hints(
        "Which account represents merchandise inventory in the Perpetual system?",
        "In the perpetual system, purchases increase the asset account 'Trading Stock'.",
        f"Debit Trading Stock {rand_fmt(total_purchases)}; Credit Bank and Creditors Control.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, perpetual_stock=total_purchases)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_03(seed: int | None = None) -> Dict[str, Any]:
    """03_periodic_system_merchandise_purchase_recording."""
    r = random.Random(seed)
    sub = "03_periodic_system_merchandise_purchase_recording"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    purch_amt = r.choice([48000, 62000, 75000, 89000])
    supplier = "Zion Wholesalers"

    q = (
        f"{firm} operates the **Periodic Inventory System**. The business buys merchandise on credit from {supplier} "
        f"for {rand_fmt(purch_amt)}. Which general ledger entry correctly records this transaction?"
    )
    correct = f"Debit Purchases {rand_fmt(purch_amt)}; Credit Creditors Control ({supplier}) {rand_fmt(purch_amt)}."
    wrongs = [
        f"Debit Trading Stock {rand_fmt(purch_amt)}; Credit Creditors Control ({supplier}) {rand_fmt(purch_amt)}.",
        f"Debit Cost of Sales {rand_fmt(purch_amt)}; Credit Purchases {rand_fmt(purch_amt)}.",
        f"Debit Creditors Control ({supplier}) {rand_fmt(purch_amt)}; Credit Purchases {rand_fmt(purch_amt)}.",
        f"Debit Trading Account {rand_fmt(purch_amt)}; Credit Bank {rand_fmt(purch_amt)}.",
        f"Debit Opening Stock {rand_fmt(purch_amt)}; Credit Creditors Control {rand_fmt(purch_amt)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory System", "Account Debited", "Account Credited", "Amount"],
        [
            ["Periodic System", "**Purchases** (Nominal account)", "Creditors Control", rand_fmt(purch_amt)],
            ["Perpetual System", "Trading Stock (Asset account)", "Creditors Control", rand_fmt(purch_amt)],
        ],
    )
    worked = (
        f"**Recording Purchases under Periodic System for {firm}:**\n\n"
        f"{table}\n\n"
        "- Under the **Periodic Inventory System**, the Trading Stock account remains untouched throughout the financial year.\n"
        f"- All merchandise acquired is debited to the nominal account **Purchases**: **{rand_fmt(purch_amt)}**.\n"
        f"- Creditors Control is credited because the purchase was on credit."
    )
    hints = make_hints(
        "Is the Trading Stock account used for everyday purchases in the periodic system?",
        "Remember that the periodic system uses the 'Purchases' account.",
        f"Debit Purchases {rand_fmt(purch_amt)}; Credit Creditors Control.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, periodic_purchases=purch_amt)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_04(seed: int | None = None) -> Dict[str, Any]:
    """04_perpetual_system_sale_dual_entry_cost_of_sales."""
    r = random.Random(seed)
    sub = "04_perpetual_system_sale_dual_entry_cost_of_sales"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    selling_price = r.choice([25000, 32000, 40000, 50000])
    markup_pct = r.choice([25, 50, 60, 100])
    cost_price = int(round(selling_price * 100 / (100 + markup_pct)))

    q = (
        f"{firm} uses the **Perpetual Inventory System** and applies a profit markup of {markup_pct}% on cost. "
        f"Merchandise is sold on credit to customer T. Dube for {rand_fmt(selling_price)}. "
        "What dual entry is recorded in the General Ledger for this sale?"
    )
    correct = (
        f"1. Selling Price: Debit Debtors Control {rand_fmt(selling_price)}; Credit Sales {rand_fmt(selling_price)}.\n"
        f"2. Cost Price: Debit Cost of Sales {rand_fmt(cost_price)}; Credit Trading Stock {rand_fmt(cost_price)}."
    )
    wrongs = [
        f"1. Selling Price: Debit Debtors Control {rand_fmt(selling_price)}; Credit Sales {rand_fmt(selling_price)}.\n"
        f"2. Cost Price: Debit Trading Stock {rand_fmt(cost_price)}; Credit Cost of Sales {rand_fmt(cost_price)}.",
        f"Single Entry: Debit Debtors Control {rand_fmt(selling_price)}; Credit Trading Stock {rand_fmt(cost_price)}.",
        f"Debit Cost of Sales {rand_fmt(selling_price)}; Credit Sales {rand_fmt(cost_price)}.",
        f"Debit Debtors Control {rand_fmt(selling_price)}; Credit Purchases {rand_fmt(cost_price)}.",
        f"Debit Bank {rand_fmt(selling_price)}; Credit Profit and Loss {rand_fmt(selling_price - cost_price)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Leg of Transaction", "Debit Entry", "Credit Entry", "Calculation", "Amount"],
        [
            ["Leg 1: Selling Price", "Debtors Control (Asset +)", "Sales (Income +)", "Agreed retail price", rand_fmt(selling_price)],
            ["Leg 2: Cost Price", "Cost of Sales (Expense +)", "Trading Stock (Asset −)", f"{rand_fmt(selling_price)} × 100/{100 + markup_pct}", rand_fmt(cost_price)],
        ],
    )
    worked = (
        f"**Dual Entry under Perpetual System for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Cost of Sales = Selling Price × 100 ÷ (100 + markup) = {rand_fmt(selling_price)} × 100/{100 + markup_pct} = **{rand_fmt(cost_price)}**.\n"
        "- Every sale in the perpetual system triggers two entries:\n"
        "  1. Record the selling price (Debtors Control / Sales).\n"
        "  2. Record the cost price (Cost of Sales / Trading Stock), reducing the inventory balance immediately."
    )
    hints = make_hints(
        "How many legs does every sale transaction have in the perpetual system?",
        "Leg 1 records the revenue at selling price; Leg 2 records the cost of goods sold.",
        f"Debit Debtors Control {rand_fmt(selling_price)} (Sales); Debit Cost of Sales {rand_fmt(cost_price)} (Trading Stock).",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_05(seed: int | None = None) -> Dict[str, Any]:
    """05_periodic_system_sale_single_entry_no_cost_of_sales."""
    r = random.Random(seed)
    sub = "05_periodic_system_sale_single_entry_no_cost_of_sales"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cash_sales = r.choice([18000, 24000, 31000, 42000])

    q = (
        f"{firm} uses the **Periodic Inventory System**. Cash sales of merchandise for the day total {rand_fmt(cash_sales)}. "
        "Which entry is recorded in the General Ledger on the date of sale?"
    )
    correct = (
        f"A single entry: Debit Bank {rand_fmt(cash_sales)}; Credit Sales {rand_fmt(cash_sales)}. "
        "No entry is made for Cost of Sales or Trading Stock at the time of sale."
    )
    wrongs = [
        f"Debit Bank {rand_fmt(cash_sales)}; Credit Purchases {rand_fmt(cash_sales)}.",
        f"Debit Bank {rand_fmt(cash_sales)}; Credit Trading Stock {rand_fmt(cash_sales)}.",
        f"Debit Cost of Sales {rand_fmt(cash_sales)}; Credit Trading Stock {rand_fmt(cash_sales)}.",
        f"Debit Sales {rand_fmt(cash_sales)}; Credit Bank {rand_fmt(cash_sales)}.",
        f"Debit Trading Account {rand_fmt(cash_sales)}; Credit Cost of Sales {rand_fmt(cash_sales)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory System", "Entry at Time of Sale", "Cost of Sales Recorded?"],
        [
            ["Periodic System", f"Debit Bank {rand_fmt(cash_sales)}; Credit Sales {rand_fmt(cash_sales)}", "**NO** (Calculated at year-end only)"],
            ["Perpetual System", "Dual entry: Sales leg + Cost of Sales / Trading Stock leg", "**YES** (Immediately on each transaction)"],
        ],
    )
    worked = (
        f"**Recording Sales under Periodic System for {firm}:**\n\n"
        f"{table}\n\n"
        "- In the **Periodic System**, sales are recorded solely at **selling price**: Debit Bank, Credit Sales.\n"
        "- No Cost of Sales entry is made because inventory levels and cost prices are not tracked per transaction."
    )
    hints = make_hints(
        "Does the periodic system maintain a cost price column in the Cash Receipts Journal?",
        "Only selling price is captured when goods are sold under the periodic system.",
        f"Debit Bank {rand_fmt(cash_sales)}; Credit Sales {rand_fmt(cash_sales)}; zero Cost of Sales entry.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_06(seed: int | None = None) -> Dict[str, Any]:
    """06_carriage_on_purchases_perpetual_vs_periodic_treatment."""
    r = random.Random(seed)
    sub = "06_carriage_on_purchases_perpetual_vs_periodic_treatment"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    carriage_amt = r.choice([2400, 3500, 4800, 6200])

    q = (
        f"{firm} paid {rand_fmt(carriage_amt)} by EFT to Superfreight Logistics for transport of merchandise purchased. "
        "How is this carriage on purchases treated in the General Ledger under (1) Perpetual and (2) Periodic inventory systems?"
    )
    correct = (
        f"(1) Perpetual: Debited directly to Trading Stock {rand_fmt(carriage_amt)}; "
        f"(2) Periodic: Debited to a separate Carriage on Purchases account {rand_fmt(carriage_amt)}."
    )
    wrongs = [
        f"(1) Perpetual: Debited to Carriage on Sales; (2) Periodic: Debited to Trading Stock {rand_fmt(carriage_amt)}.",
        f"In both systems, it is debited to Carriage on Purchases as a general operating overhead.",
        f"In both systems, it is deducted directly from the invoice price of Sales.",
        f"(1) Perpetual: Debited to Purchases; (2) Periodic: Credited to Creditors Control {rand_fmt(carriage_amt)}.",
        f"Debited directly to the proprietor's Drawings account in both systems.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory System", "Account Debited", "Account Credited", "Accounting Rationale"],
        [
            ["Perpetual System", "**Trading Stock**", "Bank / Creditor", "Directly increases the asset carrying cost of inventory"],
            ["Periodic System", "**Carriage on Purchases**", "Bank / Creditor", "Separate nominal account closed off to Trading Account at year-end"],
        ],
    )
    worked = (
        f"**Carriage on Purchases Accounting for {firm}:**\n\n"
        f"{table}\n\n"
        f"- **Amount:** {rand_fmt(carriage_amt)}.\n"
        "- **Perpetual:** All costs incurred to bring stock to its current condition and location are capitalized into **Trading Stock**.\n"
        "- **Periodic:** Kept in a dedicated nominal account (**Carriage on Purchases**), which is added to Purchases when calculating Cost of Sales at year-end."
    )
    hints = make_hints(
        "Does carriage on purchases increase the value of stock?",
        "Perpetual adds it directly to the asset account; periodic uses a dedicated carriage account.",
        "Perpetual: Debit Trading Stock; Periodic: Debit Carriage on Purchases.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_07(seed: int | None = None) -> Dict[str, Any]:
    """07_customs_and_import_duties_treatment."""
    r = random.Random(seed)
    sub = "07_customs_and_import_duties_treatment"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    import_cost = r.choice([120000, 160000, 200000])
    customs_pct = r.choice([10, 15, 20])
    customs_amt = int(import_cost * customs_pct / 100)

    q = (
        f"{firm} imported merchandise with an invoice cost of {rand_fmt(import_cost)} from an overseas supplier. "
        f"SARS Customs levied import duties of {customs_pct}% ({rand_fmt(customs_amt)}), paid by EFT. "
        "Under the **Periodic Inventory System**, how is Customs / Import Duties classified and closed off at year-end?"
    )
    correct = (
        f"It is recorded in the nominal account Customs Duties ({rand_fmt(customs_amt)}) and closed off to the "
        "Trading Account as a direct addition to Cost of Sales."
    )
    wrongs = [
        f"It is treated as a general operating expense in the Profit and Loss Account alongside rent and telephone.",
        f"It is debited directly to the SARS Value Added Tax input account and claimed back as an input refund.",
        f"It is deducted from the Sales account as a sales allowance.",
        f"It is credited directly to the supplier's personal account as trade discount received.",
        f"It is capitalized to Fixed Assets under Land and Buildings.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Component", "Amount", "Classification", "Year-End Destination"],
        [
            ["Invoice Cost of Purchases", rand_fmt(import_cost), "Purchases (Nominal)", "Trading Account (Debit)"],
            ["Customs / Import Duties", rand_fmt(customs_amt), "Customs Duties (Nominal)", "Trading Account (Debit)"],
            ["Total Landed Cost", rand_fmt(import_cost + customs_amt), "Cost of imported inventory", "Part of Cost of Sales"],
        ],
    )
    worked = (
        f"**Treatment of Customs Duties under Periodic System for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Customs Duties ({rand_fmt(customs_amt)}) is a **cost of purchase** necessary to import the stock.\n"
        "- In the **Periodic System**, it is debited to the Customs Duties account during the year.\n"
        "- At year-end, it is closed off to the **Trading Account** (Debit side) to determine the true Cost of Sales."
    )
    hints = make_hints(
        "Is customs duty a direct cost of bringing stock into the country?",
        "Direct purchasing costs are closed off to the Trading Account, not Profit and Loss.",
        "Customs Duties is closed off to the Trading Account as part of Cost of Sales.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_08(seed: int | None = None) -> Dict[str, Any]:
    """08_creditors_allowances_and_goods_returned_to_suppliers."""
    r = random.Random(seed)
    sub = "08_creditors_allowances_and_goods_returned_to_suppliers"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    return_amt = r.choice([3200, 4500, 5600, 7200])

    q = (
        f"{firm} returned damaged merchandise costing {rand_fmt(return_amt)} to a creditor, receiving a credit note. "
        "What account is credited in the General Ledger for this return under (1) Perpetual and (2) Periodic inventory systems?"
    )
    correct = (
        f"(1) Perpetual: Credit Trading Stock {rand_fmt(return_amt)}; "
        f"(2) Periodic: Credit Creditors Allowances (or Purchases Returns) {rand_fmt(return_amt)}."
    )
    wrongs = [
        f"(1) Perpetual: Credit Purchases {rand_fmt(return_amt)}; (2) Periodic: Credit Trading Stock {rand_fmt(return_amt)}.",
        f"In both systems: Credit Sales Returns {rand_fmt(return_amt)}.",
        f"(1) Perpetual: Credit Cost of Sales {rand_fmt(return_amt)}; (2) Periodic: Credit Bank {rand_fmt(return_amt)}.",
        f"In both systems: Credit Debtors Allowances {rand_fmt(return_amt)}.",
        f"(1) Perpetual: Credit Creditors Control; (2) Periodic: Credit Drawings {rand_fmt(return_amt)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory System", "Journal", "Debit Account", "Credit Account", "Amount"],
        [
            ["Perpetual System", "CAJ", "Creditors Control (Liability −)", "**Trading Stock** (Asset −)", rand_fmt(return_amt)],
            ["Periodic System", "CAJ", "Creditors Control (Liability −)", "**Creditors Allowances** (Nominal −)", rand_fmt(return_amt)],
        ],
    )
    worked = (
        f"**Accounting for Goods Returned to Suppliers for {firm}:**\n\n"
        f"{table}\n\n"
        f"- In both systems, Creditors Control is debited ({rand_fmt(return_amt)}) to reduce the liability.\n"
        f"- **Perpetual:** The physical inventory is reduced directly -> **Credit Trading Stock**.\n"
        f"- **Periodic:** Inventory is tracked via nominal accounts -> **Credit Creditors Allowances** (or Purchases Returns)."
    )
    hints = make_hints(
        "Does returning stock to a supplier reduce your stock on hand?",
        "Perpetual credits the Trading Stock account directly; periodic credits Creditors Allowances.",
        "Perpetual: Credit Trading Stock; Periodic: Credit Creditors Allowances.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_09(seed: int | None = None) -> Dict[str, Any]:
    """09_owner_merchandise_drawings_adjustment."""
    r = random.Random(seed)
    sub = "09_owner_merchandise_drawings_adjustment"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cost_price = r.choice([4000, 6000, 7500, 9000])
    selling_price = int(cost_price * 1.5)

    q = (
        f"The owner of {firm}, {owner}, took merchandise with a cost price of {rand_fmt(cost_price)} "
        f"(retail selling price {rand_fmt(selling_price)}) for personal family use. "
        "At what value is this transaction recorded, and what is the general ledger entry under the Perpetual system?"
    )
    correct = f"Recorded at COST PRICE ({rand_fmt(cost_price)}): Debit Drawings; Credit Trading Stock."
    wrongs = [
        f"Recorded at SELLING PRICE ({rand_fmt(selling_price)}): Debit Drawings; Credit Sales.",
        f"Recorded at COST PRICE ({rand_fmt(cost_price)}): Debit Trading Stock; Credit Drawings.",
        f"Recorded at SELLING PRICE ({rand_fmt(selling_price)}): Debit Bank; Credit Trading Stock.",
        f"Recorded at PROFIT MARGIN ({rand_fmt(selling_price - cost_price)}): Debit Drawings; Credit Profit and Loss.",
        f"Recorded at COST PRICE ({rand_fmt(cost_price)}): Debit Cost of Sales; Credit Trading Stock.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Field", "Value", "Accounting Principle"],
        [
            ["Valuation Basis", rand_fmt(cost_price), "Cost price (business entity principle — no profit made on owner)"],
            ["Debit Entry", "Drawings (Equity −)", "Owner withdrawing business resources"],
            ["Credit Entry", "Trading Stock (Asset −)", "Stock physically leaving the business"],
        ],
    )
    worked = (
        f"**Merchandise Drawings by Owner for {firm}:**\n\n"
        f"{table}\n\n"
        f"- The business entity rule dictates that the owner cannot make a profit from themselves.\n"
        f"- Therefore, drawings are strictly recorded at **Cost Price ({rand_fmt(cost_price)})**, not selling price ({rand_fmt(selling_price)}).\n"
        "- **General Ledger Entry:** Debit Drawings {rand_fmt(cost_price)}; Credit Trading Stock {rand_fmt(cost_price)}."
    )
    hints = make_hints(
        "Does a business make a profit when the owner takes stock for home use?",
        "Drawings of stock must always be recorded at cost price.",
        f"Cost price ({rand_fmt(cost_price)}): Debit Drawings; Credit Trading Stock.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_10(seed: int | None = None) -> Dict[str, Any]:
    """10_trading_stock_donations_and_advertising_samples."""
    r = random.Random(seed)
    sub = "10_trading_stock_donations_and_advertising_samples"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    donation_cost = r.choice([2500, 3800, 5000, 6500])
    charity = pick(r, ["local community orphanage", "animal rescue shelter", "school sports fund", "flood relief drive"])

    q = (
        f"{firm} donated merchandise with a cost price of {rand_fmt(donation_cost)} to a {charity}. "
        "Which entry in the General Ledger correctly records this donation under the Perpetual inventory system?"
    )
    correct = f"Debit Donations (Nominal expense) {rand_fmt(donation_cost)}; Credit Trading Stock (Asset) {rand_fmt(donation_cost)}."
    wrongs = [
        f"Debit Trading Stock {rand_fmt(donation_cost)}; Credit Donations {rand_fmt(donation_cost)}.",
        f"Debit Cost of Sales {rand_fmt(donation_cost)}; Credit Sales {rand_fmt(donation_cost)}.",
        f"Debit Drawings {rand_fmt(donation_cost)}; Credit Trading Stock {rand_fmt(donation_cost)}.",
        f"Debit Donations {rand_fmt(donation_cost)}; Credit Bank {rand_fmt(donation_cost)}.",
        f"Debit Profit and Loss {rand_fmt(donation_cost)}; Credit Purchases {rand_fmt(donation_cost)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account", "Section", "Element", "Effect", "Amount"],
        [
            ["Donations", "Nominal Accounts", "Expense", "Debit (+ Expense)", rand_fmt(donation_cost)],
            ["Trading Stock", "Balance Sheet Accounts", "Asset", "Credit (− Asset)", rand_fmt(donation_cost)],
        ],
    )
    worked = (
        f"**Donation of Trading Stock for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Cost price of donated goods: **{rand_fmt(donation_cost)}**.\n"
        "- **Debit Donations:** Recognizes an operating/social responsibility expense.\n"
        "- **Credit Trading Stock:** Removes the donated goods from physical stock on hand at cost price."
    )
    hints = make_hints(
        "What type of expense is incurred when giving goods to charity?",
        "Donations is debited, and Trading Stock is credited at cost price.",
        f"Debit Donations {rand_fmt(donation_cost)}; Credit Trading Stock {rand_fmt(donation_cost)}.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_11(seed: int | None = None) -> Dict[str, Any]:
    """11_trade_discount_vs_cash_settlement_discount_on_purchases."""
    r = random.Random(seed)
    sub = "11_trade_discount_vs_cash_settlement_discount_on_purchases"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    catalog_price = r.choice([50000, 60000, 80000, 100000])
    trade_disc_pct = r.choice([10, 15, 20])
    cash_disc_pct = r.choice([2, 5])

    invoice_price = int(catalog_price * (1 - trade_disc_pct / 100))

    q = (
        f"{firm} bought merchandise with a catalog list price of {rand_fmt(catalog_price)}. "
        f"The supplier offered a {trade_disc_pct}% trade discount on the invoice, with additional credit terms of "
        f"{cash_disc_pct}% cash discount for settlement within 15 days. "
        "At what amount should the purchase be recorded in the accounting records on the purchase date?"
    )
    ans_str = rand_fmt(invoice_price)
    trade_disc_amt = catalog_price - invoice_price
    wrongs = [
        rand_fmt(catalog_price),
        rand_fmt(int(invoice_price * (1 - cash_disc_pct / 100))),
        rand_fmt(trade_disc_amt),
        rand_fmt(invoice_price + 3000),
        rand_fmt(int(catalog_price * (1 - cash_disc_pct / 100))),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Discount Category", "Percentage", "Calculation", "Accounting Treatment"],
        [
            ["Trade Discount", f"{trade_disc_pct}%", f"{rand_fmt(catalog_price)} × {trade_disc_pct}% = {rand_fmt(trade_disc_amt)}", "**Deducted immediately** from catalog price; never recorded in ledger"],
            ["Invoice Purchase Price", "--", f"{rand_fmt(catalog_price)} − {rand_fmt(trade_disc_amt)}", f"**{ans_str}** — recorded in Purchases / Trading Stock"],
            ["Cash Settlement Discount", f"{cash_disc_pct}%", "Contingent on early payment", "Only recorded if paid within 15 days"],
        ],
    )
    worked = (
        f"**Trade Discount vs Settlement Discount for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Trade discount ({trade_disc_pct}%) is a reduction in catalog price granted at point of sale.\n"
        f"- Net invoice price = {rand_fmt(catalog_price)} × (100% − {trade_disc_pct}%) = **{ans_str}**.\n"
        f"- The purchase is recorded at **{ans_str}**.\n"
        f"- The cash discount ({cash_disc_pct}%) is contingent on early settlement and is not recorded until payment is made."
    )
    hints = make_hints(
        "Is trade discount recorded in a separate ledger account?",
        "Deduct the trade discount immediately to find the net invoice price.",
        f"Evaluate Net invoice price = {rand_fmt(catalog_price)} × {100 - trade_disc_pct}% carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_12(seed: int | None = None) -> Dict[str, Any]:
    """12_trading_account_structure_in_periodic_system."""
    r = random.Random(seed)
    sub = "12_trading_account_structure_in_periodic_system"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"In the **Periodic Inventory System**, the final gross profit is calculated in the **Trading Account** at year-end. "
        "Which of the following correctly reflects the structure and ledger accounts closed off to the debit side of the Trading Account?"
    )
    correct = (
        "Debit side: Opening Stock, Purchases, Carriage on Purchases, Customs Duties, and Gross Profit (transferred to Profit and Loss)."
    )
    wrongs = [
        "Debit side: Sales, Closing Stock, and Trading Stock Surplus.",
        "Debit side: Rent Expense, Salaries, Depreciation, and Interest on Loan.",
        "Debit side: Debtors Control, Creditors Control, and Bank Balance.",
        "Debit side: Closing Stock and Purchases only; carriage is debited to Profit and Loss.",
        "Debit side: Sales Returns and Drawings only.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Structure of Trading Account (Periodic System) for {firm}:**\n\n"
        "- **Debit Side (Costs to bring stock to saleable condition + Profit):**\n"
        "  • Opening Stock\n"
        "  • Purchases (net of returns/drawings)\n"
        "  • Carriage on Purchases\n"
        "  • Customs / Import Duties\n"
        "  • **Profit & Loss (Gross Profit)**\n"
        "- **Credit Side (Revenues + Remaining stock):**\n"
        "  • Sales (net of debtors allowances)\n"
        "  • Closing Stock"
    )
    hints = make_hints(
        "What costs are added to goods sold in the trading account?",
        "Recall what appears on the debit side: Opening Stock, Purchases, Carriage on Purchases, Customs Duties.",
        "Debit side contains Opening Stock, Purchases, Carriage, Customs Duties, and Gross Profit.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_13(seed: int | None = None) -> Dict[str, Any]:
    """13_cost_of_sales_calculation_formula_periodic_system."""
    r = random.Random(seed)
    sub = "13_cost_of_sales_calculation_formula_periodic_system"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_stock = r.choice([35000, 45000, 55000, 65000])
    purchases = r.choice([220000, 260000, 300000, 340000])
    carriage = r.choice([8500, 12000, 15000, 18500])
    customs = r.choice([5000, 7500, 10000, 12500])
    close_stock = r.choice([40000, 50000, 60000, 70000])

    cos = open_stock + purchases + carriage + customs - close_stock

    q = (
        f"{firm} uses the **Periodic Inventory System**. The following balances appear at year-end:\n"
        f"• Opening Stock: {rand_fmt(open_stock)}\n"
        f"• Net Purchases: {rand_fmt(purchases)}\n"
        f"• Carriage on Purchases: {rand_fmt(carriage)}\n"
        f"• Customs Duties: {rand_fmt(customs)}\n"
        f"• Closing Stock (physical count): {rand_fmt(close_stock)}\n"
        "Calculate the **Cost of Sales** for the financial year."
    )
    ans_str = rand_fmt(cos)
    wrongs = [
        rand_fmt(open_stock + purchases - close_stock),  # omitted carriage and customs
        rand_fmt(open_stock + purchases + carriage + customs + close_stock),
        rand_fmt(cos + 20000),
        rand_fmt(cos - 15000),
        rand_fmt(purchases + carriage + customs),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Calculation Component", "Formula Element", "Amount"],
        [
            ["Opening Stock", "+ Opening stock on hand", rand_fmt(open_stock)],
            ["Net Purchases", "+ Merchandise acquired", rand_fmt(purchases)],
            ["Carriage on Purchases", "+ Direct freight transport", rand_fmt(carriage)],
            ["Customs Duties", "+ Import levies", rand_fmt(customs)],
            ["Total Cost of Goods Available", "Subtotal", rand_fmt(open_stock + purchases + carriage + customs)],
            ["Less: Closing Stock", "− Unsold stock counted at year-end", f"({rand_fmt(close_stock)})"],
            ["Cost of Sales", "Net cost of goods sold", ans_str],
        ],
    )
    worked = (
        f"**Cost of Sales Calculation (Periodic System) for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Cost of Sales = Opening Stock + Purchases + Carriage + Customs − Closing Stock\n"
        f"= {rand_fmt(open_stock)} + {rand_fmt(purchases)} + {rand_fmt(carriage)} + {rand_fmt(customs)} − {rand_fmt(close_stock)}\n"
        f"= **{ans_str}**."
    )
    hints = make_hints(
        "Add Opening Stock, Purchases, Carriage on Purchases, and Customs Duties.",
        "Subtract Closing Stock from that subtotal.",
        f"Evaluate Cost of Sales carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, periodic_purchases=purchases)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_14(seed: int | None = None) -> Dict[str, Any]:
    """14_advantages_and_disadvantages_perpetual_inventory."""
    r = random.Random(seed)
    sub = "14_advantages_and_disadvantages_perpetual_inventory"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} is considering whether to upgrade to the **Perpetual Inventory System**. "
        "What is the major operational advantage and the primary disadvantage of the Perpetual system?"
    )
    correct = (
        "Advantage: Continuous stock records allow instant detection of stock theft or deficits upon physical count; "
        "Disadvantage: High administrative setup and maintenance cost (barcode systems, scanning software, continuous tracking)."
    )
    wrongs = [
        "Advantage: Physical stocktaking is never required at year-end; Disadvantage: Cost of Sales can only be estimated.",
        "Advantage: Lower tax payments are legally guaranteed by SARS; Disadvantage: Cannot be used for high-value merchandise.",
        "Advantage: Eliminates the need to record selling prices in journals; Disadvantage: Requires daily manual audit checks.",
        "Advantage: Cheaper than periodic systems; Disadvantage: Hides all trading stock deficits in Cost of Sales.",
        "Advantage: Staff do not require any training; Disadvantage: It only works for cash sales.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Perpetual Inventory Evaluation for {firm}:**\n\n"
        "- **Key Advantages:**\n"
        "  1. Continuous real-time visibility of stock on hand.\n"
        "  2. Comparison of book balance with physical stock count immediately exposes **theft, shrinkage, or damage**.\n"
        "  3. Better inventory control prevents over-stocking and stock-outs.\n"
        "- **Key Disadvantages:**\n"
        "  1. More expensive to install and maintain (POS systems, barcoding).\n"
        "  2. Requires trained personnel to maintain accurate item-level records."
    )
    hints = make_hints(
        "What does continuous stock tracking allow management to detect?",
        "Consider why small corner stores might find perpetual systems expensive.",
        "Advantage: Detects theft/deficits; Disadvantage: Higher administrative and system cost.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_15(seed: int | None = None) -> Dict[str, Any]:
    """15_advantages_and_disadvantages_periodic_inventory."""
    r = random.Random(seed)
    sub = "15_advantages_and_disadvantages_periodic_inventory"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"For a small retail shop like {firm}, what is the main advantage of the **Periodic Inventory System**, "
        "and what is its critical internal control weakness?"
    )
    correct = (
        "Advantage: Simple and inexpensive to operate with minimal bookkeeping during the year; "
        "Weakness: Stock theft and losses cannot be detected because missing stock is automatically buried inside Cost of Sales."
    )
    wrongs = [
        "Advantage: Accurately identifies the exact date and time of all employee theft; Weakness: It requires expensive mainframe computers.",
        "Advantage: Completely eliminates the need to conduct any year-end physical stocktaking; Weakness: Zero sales revenue can be earned.",
        "Advantage: Guaranteed 100% gross profit margin; Weakness: Unsold stock must be thrown away at year-end.",
        "Advantage: Real-time inventory alerts; Weakness: Creditors cannot be paid on credit terms.",
        "Advantage: Does not require any bank accounts; Weakness: All sales must be barter transactions.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Periodic Inventory Evaluation for {firm}:**\n\n"
        "- **Advantage:** Low administrative cost, minimal recording during trading hours, ideal for small businesses with "
        "high volumes of low-value goods (e.g. stationery shop, bakery).\n"
        "- **Critical Weakness:** Lack of control. Because Cost of Sales = Opening + Purchases − Closing Stock, "
        "any stolen, damaged, or lost inventory is treated as if it were sold, concealing theft inside Cost of Sales."
    )
    hints = make_hints(
        "Why would a small business prefer the periodic system?",
        "Where does stolen stock end up when using the periodic formula?",
        "Advantage: Simple and cheap; Weakness: Stolen stock is hidden in Cost of Sales.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 16–25: PHYSICAL COUNTS, DEFICITS & VALUATION METHODS
# =====================================================================


def arch_16(seed: int | None = None) -> Dict[str, Any]:
    """16_physical_stock_take_purpose_and_procedure."""
    r = random.Random(seed)
    sub = "16_physical_stock_take_purpose_and_procedure"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} plans its annual physical stocktaking at financial year-end. "
        "Why is a physical stock count legally and managerially necessary even when a business uses the Perpetual system?"
    )
    correct = (
        "To physically verify the existence and condition of stock, and to compare actual quantities with the ledger book balance "
        "in order to identify and record trading stock deficits (theft, shrinkage) or surpluses."
    )
    wrongs = [
        "To legally dissolve the partnership and convert the business into a public company.",
        "To reset all customer credit limits to zero before the new financial year begins.",
        "Because the South African Revenue Service requires all physical stock to be destroyed at year-end.",
        "To revalue all fixed tangible assets including land and buildings at retail selling price.",
        "Physical stocktakes are strictly prohibited in the perpetual system and only allowed in the periodic system.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Purpose of Physical Stocktaking for {firm}:**\n\n"
        "- A physical count involves counting, weighing, or measuring every stock item on hand at financial year-end.\n"
        "- **In Perpetual System:** Verifies physical existence vs General Ledger book balance -> Exposes **theft, spoilage, or errors**.\n"
        "- **In Periodic System:** Essential requirement to determine Closing Stock value, without which Cost of Sales and Gross Profit cannot be calculated."
    )
    hints = make_hints(
        "Does the computer ledger know if someone stole items off the shelf?",
        "Comparing the computer record with a physical count exposes discrepancies.",
        "Physical counts verify existence and detect stock deficits, theft, and damage.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_17(seed: int | None = None) -> Dict[str, Any]:
    """17_trading_stock_deficit_calculation_perpetual."""
    r = random.Random(seed)
    sub = "17_trading_stock_deficit_calculation_perpetual"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    book_val = r.choice([75000, 92000, 115000, 138000])
    deficit_amt = r.choice([2400, 3600, 4800, 6200])
    actual_count = book_val - deficit_amt

    q = (
        f"At financial year-end, the Trading Stock account in {firm}'s General Ledger reflects a balance of {rand_fmt(book_val)}. "
        f"A physical stock count reveals actual merchandise on hand of {rand_fmt(actual_count)}. "
        "Calculate the Trading Stock Deficit and state the required adjusting entry in the General Ledger."
    )
    ans_str = rand_fmt(deficit_amt)
    correct = f"Deficit of {ans_str}: Debit Trading Stock Deficit {ans_str}; Credit Trading Stock {ans_str}."
    wrongs = [
        f"Deficit of {ans_str}: Debit Trading Stock {ans_str}; Credit Trading Stock Deficit {ans_str}.",
        f"Surplus of {ans_str}: Debit Trading Stock {ans_str}; Credit Trading Stock Surplus {ans_str}.",
        f"Deficit of {ans_str}: Debit Cost of Sales {ans_str}; Credit Drawings {ans_str}.",
        f"Deficit of {rand_fmt(deficit_amt + 1500)}: Debit Bank {rand_fmt(deficit_amt + 1500)}; Credit Trading Stock {rand_fmt(deficit_amt + 1500)}.",
        f"Deficit of {ans_str}: Debit Profit and Loss {ans_str}; Credit Bank {ans_str}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory Record", "Amount", "Status"],
        [
            ["Book Balance (General Ledger)", rand_fmt(book_val), "Expected stock value according to books"],
            ["Physical Stock Count", rand_fmt(actual_count), "Actual physical stock verified on shelves"],
            ["Trading Stock Deficit (Shortfall)", ans_str, "Loss from theft / damage / shrinkage"],
        ],
    )
    worked = (
        f"**Trading Stock Deficit for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Deficit = Book Balance − Physical Count = {rand_fmt(book_val)} − {rand_fmt(actual_count)} = **{ans_str}**.\n"
        "- **Adjusting Entry in General Journal:**\n"
        f"  • **Debit:** Trading Stock Deficit (Expense / Loss in Profit and Loss) {ans_str}\n"
        f"  • **Credit:** Trading Stock (Reduces asset to physical count) {ans_str}"
    )
    hints = make_hints(
        "Subtract the physical count from the ledger balance to find the shortfall.",
        f"Evaluate {rand_fmt(book_val)} − {rand_fmt(actual_count)} carefully and verify the Rand or percentage value.",
        f"Evaluate Deficit carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, perpetual_stock=actual_count)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_18(seed: int | None = None) -> Dict[str, Any]:
    """18_trading_stock_surplus_calculation_perpetual."""
    r = random.Random(seed)
    sub = "18_trading_stock_surplus_calculation_perpetual"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    book_val = r.choice([60000, 80000, 100000, 120000])
    surplus_amt = r.choice([1500, 2200, 3100, 4000])
    actual_count = book_val + surplus_amt

    q = (
        f"In {firm}'s records, the Trading Stock account shows a balance of {rand_fmt(book_val)}. "
        f"The physical stock count at year-end amounts to {rand_fmt(actual_count)} (due to clerical omission of a purchase invoice). "
        "Calculate the Trading Stock Surplus and state the adjusting entry."
    )
    ans_str = rand_fmt(surplus_amt)
    correct = f"Surplus of {ans_str}: Debit Trading Stock {ans_str}; Credit Trading Stock Surplus {ans_str}."
    wrongs = [
        f"Surplus of {ans_str}: Debit Trading Stock Surplus {ans_str}; Credit Trading Stock {ans_str}.",
        f"Deficit of {ans_str}: Debit Trading Stock Deficit {ans_str}; Credit Trading Stock {ans_str}.",
        f"Surplus of {ans_str}: Debit Profit and Loss {ans_str}; Credit Sales {ans_str}.",
        f"Surplus of {rand_fmt(surplus_amt + 2000)}: Debit Bank {rand_fmt(surplus_amt + 2000)}; Credit Trading Stock {rand_fmt(surplus_amt + 2000)}.",
        f"Surplus of {ans_str}: Debit Creditors Control {ans_str}; Credit Trading Stock {ans_str}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory Record", "Amount", "Significance"],
        [
            ["Physical Count on Shelves", rand_fmt(actual_count), "Actual stock found"],
            ["Book Balance in Ledger", rand_fmt(book_val), "Recorded stock"],
            ["Trading Stock Surplus", ans_str, "Physical stock exceeds book record"],
        ],
    )
    worked = (
        f"**Trading Stock Surplus for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Surplus = Physical Count − Book Balance = {rand_fmt(actual_count)} − {rand_fmt(book_val)} = **{ans_str}**.\n"
        "- **Adjusting Entry:**\n"
        f"  • **Debit:** Trading Stock (Asset +) {ans_str}\n"
        f"  • **Credit:** Trading Stock Surplus (Operating Income) {ans_str}"
    )
    hints = make_hints(
        "What happens when the physical count exceeds the ledger book balance?",
        "The asset Trading Stock must be debited to increase it to the physical count.",
        f"Evaluate Surplus carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, perpetual_stock=actual_count)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_19(seed: int | None = None) -> Dict[str, Any]:
    """19_stock_theft_concealment_in_periodic_system."""
    r = random.Random(seed)
    sub = "19_stock_theft_concealment_in_periodic_system"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    stolen_val = r.choice([25000, 35000, 50000, 65000])

    q = (
        f"An audit at {firm} reveals that inventory worth {rand_fmt(stolen_val)} was stolen by employees during the year. "
        "The business used the **Periodic Inventory System**. "
        "How did this stock theft impact the year-end Cost of Sales and Gross Profit in the financial statements?"
    )
    correct = (
        f"The stolen stock of {rand_fmt(stolen_val)} was absent from the closing physical count, "
        f"which automatically inflated Cost of Sales by {rand_fmt(stolen_val)} and decreased reported Gross Profit by {rand_fmt(stolen_val)}."
    )
    wrongs = [
        f"The stolen stock was separately reported as a Trading Stock Deficit of {rand_fmt(stolen_val)} in the Profit and Loss statement.",
        f"Cost of Sales decreased by {rand_fmt(stolen_val)}, resulting in an overstated Gross Profit.",
        "The theft had zero impact on Cost of Sales or Gross Profit because periodic systems ignore stolen items.",
        f"The stolen stock was debited directly to the SARS VAT input account for a full tax refund of {rand_fmt(stolen_val)}.",
        f"The stolen stock increased the closing stock valuation by {rand_fmt(stolen_val)} on the Balance Sheet.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Concealment of Stock Theft in Periodic System for {firm}:**\n\n"
        "- In the **Periodic System**: Cost of Sales = Opening Stock + Purchases − Closing Stock.\n"
        f"- When {rand_fmt(stolen_val)} of stock is stolen, it is missing during the year-end physical count.\n"
        f"- Therefore, **Closing Stock is lower by {rand_fmt(stolen_val)}**.\n"
        f"- Subtracting a smaller closing stock figure causes **Cost of Sales to increase by {rand_fmt(stolen_val)}**.\n"
        f"- Consequently, **Gross Profit is understated by {rand_fmt(stolen_val)}**, and the theft is never identified as a separate loss."
    )
    hints = make_hints(
        "If stolen goods are not on the shelf at year-end, what happens to the closing stock figure?",
        "A lower closing stock in the periodic formula results in a higher Cost of Sales.",
        "Stolen stock inflates Cost of Sales and depresses Gross Profit without being detected.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_20(seed: int | None = None) -> Dict[str, Any]:
    """20_internal_control_over_inventory_safeguarding."""
    r = random.Random(seed)
    sub = "20_internal_control_over_inventory_safeguarding"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} experiences repeated stock shortages in its warehouse. "
        "Which set of internal control measures should management implement to safeguard trading stock effectively?"
    )
    correct = (
        "Segregation of duties between storekeepers and accounting clerks, restricted warehouse access with security checks, "
        "pre-numbered stock requisition forms, and surprise interim stock counts."
    )
    wrongs = [
        "Allowing delivery drivers full unmonitored access to the storeroom after hours to speed up deliveries.",
        "Discontinuing all physical stocktaking to prevent staff from knowing how much stock is missing.",
        "Allowing warehouse packers to write off damaged stock without manager authorization.",
        "Storing high-value electronic goods in open display bins outside the shop entrance.",
        "Eliminating goods received notes (GRN) to reduce paper administration in the warehouse.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Inventory Internal Control Best Practices for {firm}:**\n\n"
        "1. **Segregation of Duties:** The person who orders and receives stock must not be the person who maintains inventory ledgers.\n"
        "2. **Physical Security:** Locked storerooms, CCTV surveillance, and security exit gates.\n"
        "3. **Documentation:** Pre-numbered Goods Received Notes (GRN) and internal stock requisitions.\n"
        "4. **Regular Monitoring:** Periodic surprise physical stock audits against system book records."
    )
    hints = make_hints(
        "How can management prevent unauthorized removal of inventory?",
        "Look for separation of duties, restricted access, and documentation controls.",
        "Segregation of duties + physical access restrictions + regular surprise counts.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_21(seed: int | None = None) -> Dict[str, Any]:
    """21_fifo_valuation_closing_stock_calculation."""
    r = random.Random(seed)
    sub = "21_fifo_valuation_closing_stock_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    # Batches:
    # Opening: 100 units @ R80
    # May: 200 units @ R90
    # Sept: 150 units @ R100
    # Total available = 450 units.
    # Closing stock = 180 units.
    # FIFO: 180 units come from Sept (150 @ R100) + May (30 @ R90)
    p_sept = 150
    c_sept = 100
    p_may = 200
    c_may = 90
    closing_units = 180
    from_sept = 150 * c_sept  # 15000
    from_may = (closing_units - 150) * c_may  # 30 * 90 = 2700
    fifo_closing_val = from_sept + from_may  # 17700

    q = (
        f"{firm} uses the **FIFO (First-In, First-Out)** method to value its inventory. "
        "The following purchases were made during the year:\n"
        f"• Opening Stock (1 March): 100 units @ R80\n"
        f"• Purchases in May: {p_may} units @ R{c_may}\n"
        f"• Purchases in September: {p_sept} units @ R{c_sept}\n"
        f"A physical count on 28 February reveals **{closing_units} units** on hand. "
        "Calculate the value of Closing Stock using the FIFO method."
    )
    ans_str = rand_fmt(fifo_closing_val)
    wrongs = [
        rand_fmt(closing_units * 80),  # using opening price
        rand_fmt(closing_units * c_sept),  # all at latest price
        rand_fmt(fifo_closing_val + 2500),
        rand_fmt(fifo_closing_val - 1800),
        rand_fmt(int(closing_units * ((100 * 80 + p_may * c_may + p_sept * c_sept) / 450))),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Batch Origin", "Units Available", "Units in Closing Stock", "Unit Cost", "Closing Valuation"],
        [
            ["September Purchases (Latest)", f"{p_sept} units", "150 units", rand_fmt(c_sept), rand_fmt(from_sept)],
            ["May Purchases (Second Latest)", f"{p_may} units", "30 units", rand_fmt(c_may), rand_fmt(from_may)],
            ["Total Closing Stock", "--", f"{closing_units} units", "--", ans_str],
        ],
    )
    worked = (
        f"**FIFO Closing Stock Valuation for {firm}:**\n\n"
        f"{table}\n\n"
        "- **FIFO Principle:** Goods purchased first are assumed to be sold first. "
        "Therefore, unsold closing inventory consists of the **most recently purchased goods**.\n"
        f"- We need {closing_units} units:\n"
        f"  1. From September batch: {p_sept} units @ R{c_sept} = {rand_fmt(from_sept)}\n"
        f"  2. From May batch: {closing_units - p_sept} units @ R{c_may} = {rand_fmt(from_may)}\n"
        f"- **Total FIFO Closing Stock:** {rand_fmt(from_sept)} + {rand_fmt(from_may)} = **{ans_str}**."
    )
    hints = make_hints(
        "Under FIFO, which batch of purchases remains in stock at year-end?",
        "Value the 180 units from the most recent purchases (Sept: 150 units, May: 30 units).",
        f"Evaluate Closing Stock = (150 × R{c_sept}) + (30 × R{c_may}) carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, closing_qty=closing_units, closing_val=fifo_closing_val)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_22(seed: int | None = None) -> Dict[str, Any]:
    """22_fifo_valuation_cost_of_sales_calculation."""
    r = random.Random(seed)
    sub = "22_fifo_valuation_cost_of_sales_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_units = 100
    open_cost = 80
    purch_units = 350
    total_cost_avail = 100 * 80 + 200 * 90 + 150 * 100  # 8000 + 18000 + 15000 = 41000
    closing_val = 17700
    cos = total_cost_avail - closing_val  # 23300

    q = (
        f"At {firm}, the Total Cost of Goods Available for Sale (Opening Stock + Purchases) during the year was {rand_fmt(total_cost_avail)}. "
        f"Closing Stock was valued under the **FIFO** method at {rand_fmt(closing_val)}. "
        "Calculate the **Cost of Sales** for the financial year under the FIFO method."
    )
    ans_str = rand_fmt(cos)
    wrongs = [
        rand_fmt(total_cost_avail),
        rand_fmt(closing_val),
        rand_fmt(total_cost_avail + closing_val),
        rand_fmt(cos + 3500),
        rand_fmt(cos - 2800),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Inventory Metric", "Calculation", "Amount"],
        [
            ["Cost of Goods Available for Sale", "Opening Stock + Net Purchases", rand_fmt(total_cost_avail)],
            ["Less: Closing Stock (FIFO Valuation)", "Unsold inventory at year-end", f"({rand_fmt(closing_val)})"],
            ["Cost of Sales (FIFO)", "Available − Closing", ans_str],
        ],
    )
    worked = (
        f"**Cost of Sales under FIFO for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Cost of Sales = Total Cost of Goods Available − Closing Stock Valuation\n"
        f"= {rand_fmt(total_cost_avail)} − {rand_fmt(closing_val)} = **{ans_str}**."
    )
    hints = make_hints(
        "Subtract the FIFO closing stock valuation from total goods available for sale.",
        f"{rand_fmt(total_cost_avail)} − {rand_fmt(closing_val)}.",
        f"Evaluate Cost of Sales carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, closing_val=closing_val)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_23(seed: int | None = None) -> Dict[str, Any]:
    """23_weighted_average_cost_per_unit_calculation."""
    r = random.Random(seed)
    sub = "23_weighted_average_cost_per_unit_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_u = 120
    open_c = 50
    p1_u = 200
    p1_c = 60
    p2_u = 180
    p2_c = 70

    total_u = open_u + p1_u + p2_u  # 500
    total_cost = open_u * open_c + p1_u * p1_c + p2_u * p2_c  # 6000 + 12000 + 12600 = 30600
    weighted_avg = total_cost / total_u  # 61.20

    q = (
        f"{firm} applies the **Weighted Average Cost (WAC)** method to value its homogeneous stock of cement bags:\n"
        f"• Opening Stock: {open_u} bags @ R{open_c} each\n"
        f"• Purchases in April: {p1_u} bags @ R{p1_c} each\n"
        f"• Purchases in August: {p2_u} bags @ R{p2_c} each\n"
        "Calculate the Weighted Average Cost per bag for the financial year."
    )
    ans_str = f"R{weighted_avg:.2f}".replace(".", ",")
    simple_avg = (open_c + p1_c + p2_c) / 3  # 60.00
    wrongs = [
        f"R{simple_avg:.2f}".replace(".", ","),
        f"R{open_c:.2f}".replace(".", ","),
        f"R{p2_c:.2f}".replace(".", ","),
        f"R{weighted_avg + 4.5:.2f}".replace(".", ","),
        f"R{weighted_avg - 3.8:.2f}".replace(".", ","),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Batch", "Units", "Cost per Unit", "Total Cost"],
        [
            ["Opening Stock", f"{open_u} bags", rand_fmt(open_c), rand_fmt(open_u * open_c)],
            ["April Purchases", f"{p1_u} bags", rand_fmt(p1_c), rand_fmt(p1_u * p1_c)],
            ["August Purchases", f"{p2_u} bags", rand_fmt(p2_c), rand_fmt(p2_u * p2_c)],
            ["Totals Available for Sale", f"**{total_u} bags**", "--", f"**{rand_fmt(total_cost)}**"],
        ],
    )
    worked = (
        f"**Weighted Average Cost Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Weighted Average Cost per Unit = Total Cost of Available Stock ÷ Total Units Available\n"
        f"= {rand_fmt(total_cost)} ÷ {total_u} bags = **{ans_str} per bag**.\n"
        "- Note: A simple average ((R50 + R60 + R70) ÷ 3 = R60) is mathematically incorrect because batch sizes differ."
    )
    hints = make_hints(
        "Divide Total Cost of all goods by Total Units available.",
        f"{rand_fmt(total_cost)} ÷ {total_u} bags.",
        f"Evaluate Weighted average cost carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="WEIGHTED AVERAGE METHOD")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_24(seed: int | None = None) -> Dict[str, Any]:
    """24_weighted_average_closing_stock_and_cost_of_sales."""
    r = random.Random(seed)
    sub = "24_weighted_average_closing_stock_and_cost_of_sales"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    total_cost = 45000
    total_units = 600
    wac_per_unit = total_cost / total_units  # R75.00
    close_units = 140
    closing_val = int(close_units * wac_per_unit)  # 10500
    cos = total_cost - closing_val  # 34500

    q = (
        f"During the year, {firm} had 600 units of stock available for sale costing a total of {rand_fmt(total_cost)} "
        f"(giving a Weighted Average Cost of {rand_fmt(wac_per_unit)} per unit). "
        f"At year-end, {close_units} units remain unsold. "
        "Calculate (1) the value of Closing Stock and (2) Cost of Sales using the Weighted Average method."
    )
    ans_str = f"Closing Stock: {rand_fmt(closing_val)} | Cost of Sales: {rand_fmt(cos)}"
    wrongs = [
        f"Closing Stock: {rand_fmt(cos)} | Cost of Sales: {rand_fmt(closing_val)}",
        f"Closing Stock: {rand_fmt(closing_val + 2000)} | Cost of Sales: {rand_fmt(cos - 2000)}",
        f"Closing Stock: {rand_fmt(closing_val)} | Cost of Sales: {rand_fmt(total_cost)}",
        f"Closing Stock: {rand_fmt(int(close_units * 65))} | Cost of Sales: {rand_fmt(total_cost - int(close_units * 65))}",
        f"Closing Stock: {rand_fmt(0)} | Cost of Sales: {rand_fmt(total_cost)}",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Component", "Formula", "Calculation", "Amount"],
        [
            ["Closing Stock Valuation", "Closing Units × WAC", f"{close_units} units × {rand_fmt(wac_per_unit)}", rand_fmt(closing_val)],
            ["Cost of Sales", "Total Cost Available − Closing Stock", f"{rand_fmt(total_cost)} − {rand_fmt(closing_val)}", rand_fmt(cos)],
        ],
    )
    worked = (
        f"**WAC Closing Stock and Cost of Sales for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. **Closing Stock:** {close_units} units × {rand_fmt(wac_per_unit)} = **{rand_fmt(closing_val)}**.\n"
        f"2. **Cost of Sales:** {rand_fmt(total_cost)} − {rand_fmt(closing_val)} = **{rand_fmt(cos)}**."
    )
    hints = make_hints(
        f"Multiply unsold units ({close_units}) by the unit cost ({rand_fmt(wac_per_unit)}).",
        f"Subtract closing stock from total cost ({rand_fmt(total_cost)}) to find Cost of Sales.",
        f"{ans_str}.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, closing_qty=close_units, closing_val=closing_val)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_25(seed: int | None = None) -> Dict[str, Any]:
    """25_specific_identification_method_application."""
    r = random.Random(seed)
    sub = "25_specific_identification_method_application"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    # Motor dealership / luxury goods
    cars = [
        ("Toyota Hilux (VIN #8821)", 320000, "Sold"),
        ("Ford Ranger (VIN #9410)", 350000, "Unsold"),
        ("Isuzu D-Max (VIN #4112)", 290000, "Sold"),
        ("VW Amarok (VIN #6733)", 380000, "Unsold"),
    ]
    closing_val = 350000 + 380000  # 730000
    cos = 320000 + 290000  # 610000

    q = (
        f"{firm} operates an executive pre-owned vehicle dealership. Inventory is tracked using the "
        "**Specific Identification Method**. Vehicles in stock during the year:\n"
        f"• {cars[0][0]}: Cost {rand_fmt(cars[0][1])} (Status: {cars[0][2]})\n"
        f"• {cars[1][0]}: Cost {rand_fmt(cars[1][1])} (Status: {cars[1][2]})\n"
        f"• {cars[2][0]}: Cost {rand_fmt(cars[2][1])} (Status: {cars[2][2]})\n"
        f"• {cars[3][0]}: Cost {rand_fmt(cars[3][1])} (Status: {cars[3][2]})\n"
        "Calculate the closing inventory value and state why Specific Identification is the most suitable method for this business."
    )
    ans_str = rand_fmt(closing_val)
    correct = (
        f"{ans_str}; Specific Identification is suitable because each vehicle is unique, high in unit value, "
        "and individually identifiable by chassis/VIN number."
    )
    wrongs = [
        f"{rand_fmt(cos)}; Specific Identification is only permitted for low-value mass-produced items like bolts and nuts.",
        f"{rand_fmt(closing_val + cos)}; Vehicles must be valued at retail selling price including future profit.",
        f"{ans_str}; Vehicles must be averaged across all dealerships nationally under the weighted average method.",
        f"{rand_fmt(closing_val - 50000)}; Vehicles must be depreciated by 50% immediately upon arrival.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Vehicle Model & VIN", "Cost Price", "Status at Year-End", "Valuation Treatment"],
        [
            [cars[0][0], rand_fmt(cars[0][1]), cars[0][2], "Cost of Sales"],
            [cars[1][0], rand_fmt(cars[1][1]), cars[1][2], "**Closing Stock**"],
            [cars[2][0], rand_fmt(cars[2][1]), cars[2][2], "Cost of Sales"],
            [cars[3][0], rand_fmt(cars[3][1]), cars[3][2], "**Closing Stock**"],
            ["Total Closing Stock", "--", "--", ans_str],
        ],
    )
    worked = (
        f"**Specific Identification Valuation for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Unsold vehicles: {cars[1][0]} ({rand_fmt(cars[1][1])}) + {cars[3][0]} ({rand_fmt(cars[3][1])}) = **{ans_str}**.\n"
        "- **Suitability:** Specific Identification directly matches the actual cost of a specific unique item with its sale. "
        "It is ideal for high-cost, low-volume, serialized merchandise (motor vehicles, original artworks, custom jewellery)."
    )
    hints = make_hints(
        "Identify the unsold vehicles and add their specific individual purchase costs.",
        f"Evaluate {rand_fmt(cars[1][1])} + {rand_fmt(cars[3][1])} carefully and verify the Rand or percentage value.",
        f"Evaluate Closing Stock carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="SPECIFIC IDENTIFICATION", closing_val=closing_val)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_01_25: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "01_perpetual_vs_periodic_fundamental_comparison": arch_01,
    "02_perpetual_system_merchandise_purchase_recording": arch_02,
    "03_periodic_system_merchandise_purchase_recording": arch_03,
    "04_perpetual_system_sale_dual_entry_cost_of_sales": arch_04,
    "05_periodic_system_sale_single_entry_no_cost_of_sales": arch_05,
    "06_carriage_on_purchases_perpetual_vs_periodic_treatment": arch_06,
    "07_customs_and_import_duties_treatment": arch_07,
    "08_creditors_allowances_and_goods_returned_to_suppliers": arch_08,
    "09_owner_merchandise_drawings_adjustment": arch_09,
    "10_trading_stock_donations_and_advertising_samples": arch_10,
    "11_trade_discount_vs_cash_settlement_discount_on_purchases": arch_11,
    "12_trading_account_structure_in_periodic_system": arch_12,
    "13_cost_of_sales_calculation_formula_periodic_system": arch_13,
    "14_advantages_and_disadvantages_perpetual_inventory": arch_14,
    "15_advantages_and_disadvantages_periodic_inventory": arch_15,
    "16_physical_stock_take_purpose_and_procedure": arch_16,
    "17_trading_stock_deficit_calculation_perpetual": arch_17,
    "18_trading_stock_surplus_calculation_perpetual": arch_18,
    "19_stock_theft_concealment_in_periodic_system": arch_19,
    "20_internal_control_over_inventory_safeguarding": arch_20,
    "21_fifo_valuation_closing_stock_calculation": arch_21,
    "22_fifo_valuation_cost_of_sales_calculation": arch_22,
    "23_weighted_average_cost_per_unit_calculation": arch_23,
    "24_weighted_average_closing_stock_and_cost_of_sales": arch_24,
    "25_specific_identification_method_application": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

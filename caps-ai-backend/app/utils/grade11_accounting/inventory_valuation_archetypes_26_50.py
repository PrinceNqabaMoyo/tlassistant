"""Grade 11 Accounting Term 4 Topic 16: Inventory systems — Archetypes 26 to 50.

Subskills:
26: 26_fifo_vs_weighted_average_inflationary_impact_gross_profit
27: 27_fifo_vs_weighted_average_closing_stock_balance_sheet_impact
28: 28_fifo_vs_weighted_average_taxable_income_consequences
29: 29_suitability_criteria_fifo_vs_weighted_average_vs_specific_id
30: 30_changing_inventory_valuation_method_consistency_principle
31: 31_rate_of_stock_turnover_calculation
32: 32_stock_turnover_interpretation_and_benchmarking
33: 33_stock_holding_period_in_days_calculation
34: 34_stock_holding_period_in_months_calculation
35: 35_evaluating_slow_moving_and_overstocked_inventory
36: 36_lower_of_cost_and_net_realisable_value_prudence_concept
37: 37_stock_write_down_to_net_realisable_value_recording
38: 38_damaged_and_obsolete_stock_adjustment
39: 39_insurance_claim_for_destroyed_stock_reconstruction
40: 40_interim_stock_estimation_using_gross_profit_markup
41: 41_carriage_on_purchases_allocation_to_unit_cost
42: 42_customs_duty_and_clearing_costs_landed_cost_calculation
43: 43_reconstructing_missing_purchases_from_creditors_and_bank
44: 44_reconstructing_sales_from_debtors_and_markup
45: 45_ethical_issues_in_inventory_management
46: 46_year_end_closing_stock_financial_statement_presentation
47: 47_trading_account_closing_transfer_entries_periodic
48: 48_comprehensive_periodic_cost_of_sales_and_gross_profit
49: 49_inventory_internal_control_deficiencies_audit_case
50: 50_master_comprehensive_inventory_valuation_case_study
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List, Tuple

from app.utils.grade11_accounting.inventory_valuation_common import (
    BUSINESS_NAMES,
    build_inventory_turnover_flow_svg,
    build_perpetual_vs_periodic_comparison_svg,
    build_stock_card_valuation_svg,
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
# ARCHETYPES 26–30: VALUATION METHODS COMPARATIVE EFFECTS & POLICIES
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


def arch_26(seed: int | None = None) -> Dict[str, Any]:
    """26_fifo_vs_weighted_average_inflationary_impact_gross_profit."""
    r = random.Random(seed)
    sub = "26_fifo_vs_weighted_average_inflationary_impact_gross_profit"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} experiences steady inflation where merchandise purchase prices rise consistently throughout the year. "
        "How does using the FIFO method compared to the Weighted Average method affect reported Cost of Sales and Gross Profit?"
    )
    correct = (
        "FIFO assigns older, lower purchase costs to Cost of Sales, resulting in a lower Cost of Sales and a "
        "higher reported Gross Profit than the Weighted Average method."
    )
    wrongs = [
        "FIFO assigns recent, higher purchase costs to Cost of Sales, resulting in a higher Cost of Sales and lower Gross Profit.",
        "Both methods produce identical Cost of Sales and Gross Profit because total units sold are the same.",
        "FIFO completely eliminates Cost of Sales, converting all sales revenue into pure net profit.",
        "The Weighted Average method always yields higher Gross Profit regardless of whether prices rise or fall.",
        "FIFO results in a lower Gross Profit because closing stock is valued at historical scrap value.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Inflationary Impact of Inventory Methods for {firm}:**\n\n"
        "- In periods of **rising prices (inflation)**:\n"
        "  • **FIFO:** Assumes earliest (cheapest) goods were sold first. "
        "Cost of Sales is lower, which produces a **higher Gross Profit**.\n"
        "  • **Weighted Average:** Blends cheaper early purchases with expensive later purchases. "
        "Cost of Sales is higher than under FIFO, resulting in a **lower Gross Profit**."
    )
    hints = make_hints(
        "If prices are rising, are older goods cheaper or more expensive than newer goods?",
        "FIFO sends the older, cheaper goods into Cost of Sales.",
        "Older cheaper goods in Cost of Sales = lower Cost of Sales and higher Gross Profit.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="FIFO VS WEIGHTED AVERAGE")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_27(seed: int | None = None) -> Dict[str, Any]:
    """27_fifo_vs_weighted_average_closing_stock_balance_sheet_impact."""
    r = random.Random(seed)
    sub = "27_fifo_vs_weighted_average_closing_stock_balance_sheet_impact"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"In an inflationary economy with rising replacement costs, how does {firm}'s choice of inventory valuation method "
        "impact the **Balance Sheet (Statement of Financial Position)** valuation of current assets?"
    )
    correct = (
        "FIFO values closing stock at the most recent, higher purchase prices, presenting inventory closer to current market "
        "replacement value, resulting in a higher current asset figure than Weighted Average."
    )
    wrongs = [
        "Weighted Average produces a higher closing stock asset value because it adds interest on inventory.",
        "FIFO results in an inventory value of zero on the Balance Sheet because all stock is assumed to be sold.",
        "Both methods yield identical current assets because Balance Sheets ignore inventory valuation rules.",
        "FIFO understates current assets by valuing unsold stock at original historical opening prices.",
        "Weighted Average triples the value of total fixed assets on the Balance Sheet.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Balance Sheet Impact of FIFO for {firm}:**\n\n"
        "- Under **FIFO**, unsold inventory on hand at year-end represents the **most recent purchase batches**.\n"
        "- During inflation, recent batches have the highest cost.\n"
        "- Hence, **FIFO yields a higher Closing Stock asset value** on the Statement of Financial Position, "
        "reflecting more realistic recent replacement costs."
    )
    hints = make_hints(
        "Which batch of goods remains on hand at year-end under FIFO?",
        "Under FIFO, remaining stock is from the latest, most recent purchases.",
        "Latest purchases have higher prices in inflation -> higher Balance Sheet asset value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="BALANCE SHEET IMPACT")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_28(seed: int | None = None) -> Dict[str, Any]:
    """28_fifo_vs_weighted_average_taxable_income_consequences."""
    r = random.Random(seed)
    sub = "28_fifo_vs_weighted_average_taxable_income_consequences"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    gp_fifo = 180000
    gp_wac = 155000
    tax_rate = 27  # corporate / business rate

    diff = gp_fifo - gp_wac  # 25000
    tax_diff = int(diff * tax_rate / 100)

    q = (
        f"{firm} calculates that its Gross Profit under FIFO would be {rand_fmt(gp_fifo)}, compared to {rand_fmt(gp_wac)} "
        f"under the Weighted Average method during an inflationary year. Assuming a business tax rate of {tax_rate}%, "
        "what is the income tax consequence of adopting FIFO instead of Weighted Average?"
    )
    ans_str = rand_fmt(tax_diff)
    correct = (
        f"FIFO increases taxable income by {rand_fmt(diff)}, resulting in {ans_str} MORE income tax payable to SARS."
    )
    wrongs = [
        f"FIFO decreases taxable income by {rand_fmt(diff)}, resulting in {ans_str} LESS income tax payable to SARS.",
        f"FIFO results in zero tax liability because inventory methods are exempt from SARS taxation.",
        f"Weighted Average increases tax by {ans_str} because it produces a lower Cost of Sales.",
        f"FIFO increases tax by {rand_fmt(int(diff * 0.5))} due to automatic capital gains tax surcharges.",
        f"Both methods result in the exact same tax liability of {ans_str}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory Method", "Reported Gross Profit", "Taxable Income Impact", f"Tax at {tax_rate}%"],
        [
            ["FIFO Method", rand_fmt(gp_fifo), f"+{rand_fmt(diff)} higher profit", rand_fmt(int(gp_fifo * tax_rate / 100))],
            ["Weighted Average Method", rand_fmt(gp_wac), "Lower reported profit", rand_fmt(int(gp_wac * tax_rate / 100))],
            ["Difference (FIFO Tax Burden)", rand_fmt(diff), "--", ans_str],
        ],
    )
    worked = (
        f"**Tax Consequences of FIFO for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Difference in Gross Profit = {rand_fmt(gp_fifo)} − {rand_fmt(gp_wac)} = {rand_fmt(diff)}.\n"
        f"- Additional Tax Payable = {rand_fmt(diff)} × {tax_rate}% = **{ans_str}**.\n"
        "- **Managerial Insight:** While FIFO reports a healthier profit margin to banks, it accelerates cash outflows "
        "via higher income tax payments to SARS."
    )
    hints = make_hints(
        "Does higher net profit lead to higher or lower income tax?",
        f"Calculate the difference in profit ({rand_fmt(diff)}) and multiply by {tax_rate}%.",
        f"Evaluate Additional tax = {rand_fmt(diff)} × {tax_rate}% carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="TAX IMPACT OF FIFO")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_29(seed: int | None = None) -> Dict[str, Any]:
    """29_suitability_criteria_fifo_vs_weighted_average_vs_specific_id."""
    r = random.Random(seed)
    sub = "29_suitability_criteria_fifo_vs_weighted_average_vs_specific_id"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm} retails three distinct categories of goods: (1) Fresh dairy and bakery produce, "
        "(2) Bulk sand, gravel and cement, and (3) Custom designer diamond rings. "
        "Which combination correctly pairs each product category with its most suitable inventory valuation method?"
    )
    correct = (
        "(1) Fresh produce: FIFO; (2) Bulk sand and cement: Weighted Average; (3) Diamond rings: Specific Identification."
    )
    wrongs = [
        "(1) Fresh produce: Specific Identification; (2) Bulk sand: FIFO; (3) Diamond rings: Weighted Average.",
        "(1) Fresh produce: Weighted Average; (2) Bulk sand: Specific Identification; (3) Diamond rings: FIFO.",
        "All three product lines must legally use FIFO under South African curriculum standards.",
        "All three product lines must use the Periodic retail inventory method without distinction.",
        "(1) Fresh produce: Specific Identification; (2) Bulk sand: Weighted Average; (3) Diamond rings: FIFO.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Method Suitability Framework for {firm}:**\n\n"
        "1. **FIFO (First-In, First-Out):** Essential for **perishable goods** (dairy, bread) and fashion apparel "
        "to reflect the physical flow where oldest items must be sold first before spoiling.\n"
        "2. **Weighted Average Cost:** Ideal for **homogeneous, indistinguishable bulk commodities** (sand, grain, fuel) "
        "where individual unit batches cannot be separated physically.\n"
        "3. **Specific Identification:** Required for **unique, high-value, serialized items** (motor vehicles, diamonds, works of art) "
        "where each unit has a distinct identifiable cost."
    )
    hints = make_hints(
        "Which method prevents selling rotten food by assuming oldest goods leave first?",
        "Can you distinguish one grain of sand from another?",
        "Perishable = FIFO; Homogeneous bulk = Weighted Average; Unique high-value = Specific Identification.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="SUITABILITY FRAMEWORK")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_30(seed: int | None = None) -> Dict[str, Any]:
    """30_changing_inventory_valuation_method_consistency_principle."""
    r = random.Random(seed)
    sub = "30_changing_inventory_valuation_method_consistency_principle"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"In an effort to show a higher net profit to secure a bank loan, {firm} decides to switch its inventory valuation "
        "method from Weighted Average to FIFO for the current year. "
        "Which GAAP accounting principle is at risk, and what disclosure requirement must the business fulfill?"
    )
    correct = (
        "The Consistency Principle; Management must disclose the change in an accounting policy note, "
        "state the justification, and quantify the monetary effect on profit and inventory."
    )
    wrongs = [
        "The Business Entity Principle; Management is legally barred from preparing financial statements for 3 years.",
        "The Prudence Principle; Management must revalue all inventory to zero and write off all bank loans.",
        "The Historical Cost Principle; Switching methods is completely prohibited under all circumstances.",
        "The Matching Principle; Management must refund all customer sales receipts from the previous year.",
        "Zero disclosure is required because managers are free to change accounting methods every month.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Consistency Principle & Accounting Policy Disclosure for {firm}:**\n\n"
        "- **Consistency Principle:** Accounting methods must be applied consistently from one financial year to the next "
        "to ensure financial statements remain comparable over time.\n"
        "- An enterprise may only change its inventory method if the change results in a more reliable and relevant presentation.\n"
        "- **Mandatory Note Disclosure:**\n"
        "  1. Reason for the policy change.\n"
        "  2. Monetary effect on closing stock, Cost of Sales, Gross Profit, and taxation."
    )
    hints = make_hints(
        "Which principle requires financial methods to stay the same year after year for comparability?",
        "Recall the Consistency Principle and the need to disclose changes in the notes.",
        "Consistency Principle; must disclose reasons and monetary effect in financial notes.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="CONSISTENCY PRINCIPLE")
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 31–45: TURNOVER, HOLDING PERIOD, NRV & RECONSTRUCTIONS
# =====================================================================


def arch_31(seed: int | None = None) -> Dict[str, Any]:
    """31_rate_of_stock_turnover_calculation."""
    r = random.Random(seed)
    sub = "31_rate_of_stock_turnover_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_stock = r.choice([30000, 40000, 50000])
    close_stock = r.choice([34000, 44000, 54000])
    avg_stock = (open_stock + close_stock) / 2

    # Choose a clean multiplier for turnover
    multiplier = r.choice([8, 10, 12, 14, 15])
    cos = int(avg_stock * multiplier)
    turnover = cos / avg_stock

    q = (
        f"The records of {firm} reflect the following for the year ended 28 February:\n"
        f"• Opening Stock: {rand_fmt(open_stock)}\n"
        f"• Closing Stock: {rand_fmt(close_stock)}\n"
        f"• Cost of Sales: {rand_fmt(cos)}\n"
        "Calculate the **Rate of Stock Turnover** for the year."
    )
    ans_str = f"{turnover:.1f}".replace(".", ",") + " times"
    wrongs = [
        f"{cos / open_stock:.1f}".replace(".", ",") + " times",
        f"{cos / close_stock:.1f}".replace(".", ",") + " times",
        f"{turnover + 2.5:.1f}".replace(".", ",") + " times",
        f"{max(1.0, turnover - 2.8):.1f}".replace(".", ",") + " times",
        f"{avg_stock / cos * 365:.1f}".replace(".", ",") + " days",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Step", "Formula", "Calculation", "Result"],
        [
            ["1. Average Stock", "½ × (Opening + Closing Stock)", f"½ × ({rand_fmt(open_stock)} + {rand_fmt(close_stock)})", rand_fmt(avg_stock)],
            ["2. Rate of Stock Turnover", "Cost of Sales ÷ Average Stock", f"{rand_fmt(cos)} ÷ {rand_fmt(avg_stock)}", ans_str],
        ],
    )
    worked = (
        f"**Rate of Stock Turnover for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Rate of Stock Turnover = Cost of Sales ÷ Average Stock\n"
        f"= {rand_fmt(cos)} ÷ {rand_fmt(avg_stock)} = **{ans_str}**.\n"
        f"- The business replaced/turned over its average inventory {ans_str} during the year."
    )
    hints = make_hints(
        "Calculate Average Stock first: (Opening + Closing) ÷ 2.",
        f"Divide Cost of Sales ({rand_fmt(cos)}) by Average Stock ({rand_fmt(avg_stock)}).",
        f"Evaluate Turnover carefully and verify the Rand or percentage value.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm, cos=cos, avg_stock=int(avg_stock), turnover_rate=turnover)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_32(seed: int | None = None) -> Dict[str, Any]:
    """32_stock_turnover_interpretation_and_benchmarking."""
    r = random.Random(seed)
    sub = "32_stock_turnover_interpretation_and_benchmarking"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"{firm}'s stock turnover rate dropped from 12,5 times last year to 5,2 times this year, "
        "while the industry benchmark is 10,0 times. "
        "What does this decline indicate to management, and what is the primary liquidity risk?"
    )
    correct = (
        "Stock is selling significantly more slowly than last year and industry standards, indicating over-stocking, "
        "poor customer demand, or obsolete merchandise, which ties up critical working capital."
    )
    wrongs = [
        "Stock is selling twice as fast as before, creating an immediate danger of inventory stock-outs.",
        "The business is earning twice as much gross profit per day because inventory is aging like fine wine.",
        "The rate of stock turnover has zero relationship with liquidity or working capital management.",
        "Suppliers have offered a 50% cash discount, artificially slowing down warehouse logistics.",
        "The business has permanently transitioned from retail trade to professional consulting services.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Turnover Benchmarking Analysis for {firm}:**\n\n"
        "- **Decline from 12,5 times to 5,2 times:**\n"
        "  1. Inventory is sitting on shelves more than twice as long.\n"
        "  2. Working capital is trapped in unsold stock, impairing the firm's ability to pay creditors on time.\n"
        "  3. Substantial risks of **spoilage, obsolescence, damage, and storage cost escalation**.\n"
        "- **Management Action:** Clear slow-moving lines via price markdowns, reduce purchase order quantities, and align inventory with customer demand."
    )
    hints = make_hints(
        "Is a lower turnover rate good or bad for a trading business?",
        "Lower turnover means goods are taking longer to sell.",
        "Lower turnover indicates slow-moving or obsolete stock tying up cash.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm, turnover_rate=5.2, holding_days=70)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_33(seed: int | None = None) -> Dict[str, Any]:
    """33_stock_holding_period_in_days_calculation."""
    r = random.Random(seed)
    sub = "33_stock_holding_period_in_days_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cos = 365000
    avg_stock = r.choice([30000, 45000, 60000, 75000])
    holding_days = int(round((avg_stock / cos) * 365))

    q = (
        f"At {firm}, Cost of Sales for the 365-day year is {rand_fmt(cos)} and Average Stock is {rand_fmt(avg_stock)}. "
        "Calculate the **Stock Holding Period in Days**."
    )
    ans_str = f"{holding_days} days"
    wrongs = [
        f"{int(round(cos / avg_stock))} days",
        f"{holding_days + 15} days",
        f"{max(5, holding_days - 12)} days",
        f"{int(round((avg_stock / cos) * 12))} days",
        f"{int(round(avg_stock / 100))} days",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Metric", "Value", "Holding Period Formula", "Result"],
        [
            ["Cost of Sales", rand_fmt(cos), "(Average Stock ÷ Cost of Sales) × 365 days", ans_str],
            ["Average Stock", rand_fmt(avg_stock), f"({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 365", ans_str],
        ],
    )
    worked = (
        f"**Stock Holding Period in Days for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Stock Holding Period = (Average Stock ÷ Cost of Sales) × 365\n"
        f"= ({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 365 = **{ans_str}**.\n"
        f"- On average, merchandise remains in the warehouse for {ans_str} before being sold."
    )
    hints = make_hints(
        "Divide Average Stock by Cost of Sales, then multiply by 365 days.",
        f"({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 365.",
        f"Evaluate Holding Period carefully and verify the Rand or percentage value.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm, cos=cos, avg_stock=avg_stock, holding_days=holding_days)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_34(seed: int | None = None) -> Dict[str, Any]:
    """34_stock_holding_period_in_months_calculation."""
    r = random.Random(seed)
    sub = "34_stock_holding_period_in_months_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cos = 240000
    avg_stock = r.choice([40000, 60000, 80000])
    months = (avg_stock / cos) * 12

    q = (
        f"{firm} has Cost of Sales of {rand_fmt(cos)} and maintains an Average Stock holding of {rand_fmt(avg_stock)}. "
        "Calculate the **Stock Holding Period in Months**."
    )
    ans_str = f"{months:.1f}".replace(".", ",") + " months"
    wrongs = [
        f"{(cos / avg_stock):.1f}".replace(".", ",") + " months",
        f"{months + 1.5:.1f}".replace(".", ",") + " months",
        f"{max(0.5, months - 1.2):.1f}".replace(".", ",") + " months",
        f"{(months * 30):.0f} months",
        f"{(avg_stock / 10000):.1f}".replace(".", ",") + " months",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Calculation Element", "Formula", "Computation", "Result"],
        [
            ["Average Stock", "Given", rand_fmt(avg_stock), "--"],
            ["Cost of Sales", "Given", rand_fmt(cos), "--"],
            ["Holding Period in Months", "(Average Stock ÷ Cost of Sales) × 12", f"({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 12", ans_str],
        ],
    )
    worked = (
        f"**Stock Holding Period in Months for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Holding Period in Months = (Average Stock ÷ Cost of Sales) × 12\n"
        f"= ({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 12 = **{ans_str}**."
    )
    hints = make_hints(
        "Divide Average Stock by Cost of Sales, then multiply by 12 months.",
        f"({rand_fmt(avg_stock)} ÷ {rand_fmt(cos)}) × 12.",
        f"Evaluate Holding Period carefully and verify the Rand or percentage value.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm, cos=cos, avg_stock=avg_stock)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_35(seed: int | None = None) -> Dict[str, Any]:
    """35_evaluating_slow_moving_and_overstocked_inventory."""
    r = random.Random(seed)
    sub = "35_evaluating_slow_moving_and_overstocked_inventory"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"An analysis of {firm}'s stock sheets reveals that Winter Parkas have a holding period of 180 days (6 months) "
        "going into Spring, while the firm's target holding period is 30 days. "
        "Which corrective management strategy should be implemented?"
    )
    correct = (
        "Offer an immediate seasonal clearance sale with promotional price discounts to liquidate stock and free up cash, "
        "and cancel or postpone future purchase orders for winter apparel."
    )
    wrongs = [
        "Increase the selling price by 100% to compensate for the slow inventory turnover.",
        "Store the parkas in an unlocked outdoor yard to save warehouse floor space.",
        "Order an additional 500 units of winter parkas to take advantage of supplier bulk discounts.",
        "Write off the entire batch as an insurance fire loss without reporting to the police.",
        "Convert the parkas into partner drawings and record them at full retail value.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Management Strategy for Slow-Moving Inventory for {firm}:**\n\n"
        "- **Identified Risk:** Holding winter stock (180 days) into warm seasons risks total obsolescence and capital blockage.\n"
        "- **Corrective Steps:**\n"
        "  1. Run targeted seasonal clearance promotions (e.g. 'Buy one, get one 50% off').\n"
        "  2. Freeze new purchase orders until existing inventory reaches safe buffer levels.\n"
        "  3. Convert idle stock back into liquid cash to pay operational obligations."
    )
    hints = make_hints(
        "What do retailers do when seasonal stock remains unsold at the end of the season?",
        "Look for clearance promotions and halting future orders.",
        "Run clearance discounts to release working capital and halt new orders.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_36(seed: int | None = None) -> Dict[str, Any]:
    """36_lower_of_cost_and_net_realisable_value_prudence_concept."""
    r = random.Random(seed)
    sub = "36_lower_of_cost_and_net_realisable_value_prudence_concept"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cost_price = r.choice([45000, 60000, 75000])
    est_selling = cost_price - r.choice([8000, 12000, 15000])
    selling_costs = 2000
    nrv = est_selling - selling_costs

    q = (
        f"{firm} holds stock of damaged electronics that originally cost {rand_fmt(cost_price)}. "
        f"Management estimates these items can now only be sold for {rand_fmt(est_selling)}, "
        f"with repair and repackaging costs of {rand_fmt(selling_costs)} required to complete the sale. "
        "According to the **Prudence Concept (Lower of Cost and Net Realisable Value)**, at what value must this stock be shown in the Balance Sheet?"
    )
    ans_str = rand_fmt(nrv)
    wrongs = [
        rand_fmt(cost_price),
        rand_fmt(est_selling),
        rand_fmt(cost_price - nrv),
        rand_fmt(cost_price + selling_costs),
        rand_fmt(0),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Valuation Metric", "Calculation", "Amount"],
        [
            ["Historical Cost Price", "Original purchase price", rand_fmt(cost_price)],
            ["Estimated Selling Price", "Reduced market price", rand_fmt(est_selling)],
            ["Less: Completion & Selling Costs", "Repairs and repackaging", f"({rand_fmt(selling_costs)})"],
            ["Net Realisable Value (NRV)", f"{rand_fmt(est_selling)} − {rand_fmt(selling_costs)}", ans_str],
            ["Balance Sheet Valuation", "Lower of Cost and NRV", ans_str],
        ],
    )
    worked = (
        f"**Lower of Cost and NRV for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Net Realisable Value (NRV) = Estimated Selling Price − Completion Costs = {rand_fmt(est_selling)} − {rand_fmt(selling_costs)} = **{ans_str}**.\n"
        f"- Historical Cost: {rand_fmt(cost_price)}.\n"
        f"- Since NRV ({ans_str}) is lower than Cost ({rand_fmt(cost_price)}), "
        f"the stock must be written down to **{ans_str}** under the **Prudence (Conservatism) Principle**."
    )
    hints = make_hints(
        "Calculate Net Realisable Value: Estimated Selling Price minus Selling Costs.",
        f"Compare Net Realisable Value against historical Cost ({rand_fmt(cost_price)}) and apply the prudence rule.",
        f"Evaluate Valuation carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, method_name="PRUDENCE — LOWER OF COST & NRV")
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_37(seed: int | None = None) -> Dict[str, Any]:
    """37_stock_write_down_to_net_realisable_value_recording."""
    r = random.Random(seed)
    sub = "37_stock_write_down_to_net_realisable_value_recording"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cost_val = 50000
    nrv_val = 38000
    write_down = cost_val - nrv_val  # 12000

    q = (
        f"{firm} identifies inventory with an original cost of {rand_fmt(cost_val)} that has an NRV of {rand_fmt(nrv_val)}. "
        f"Calculate the required write-down of {rand_fmt(write_down)} and state the General Journal entry under the Perpetual system."
    )
    ans_str = rand_fmt(write_down)
    correct = (
        f"Write-down of {ans_str}: Debit Trading Stock Write-Down (Expense / Profit & Loss) {ans_str}; "
        f"Credit Trading Stock {ans_str}."
    )
    wrongs = [
        f"Write-down of {ans_str}: Debit Trading Stock {ans_str}; Credit Trading Stock Write-Down {ans_str}.",
        f"Write-down of {ans_str}: Debit Cost of Sales {ans_str}; Credit Bank {ans_str}.",
        f"Write-down of {rand_fmt(nrv_val)}: Debit Profit and Loss {rand_fmt(nrv_val)}; Credit Trading Stock {rand_fmt(nrv_val)}.",
        f"Write-down of {ans_str}: Debit Drawings {ans_str}; Credit Trading Stock {ans_str}.",
        f"Write-down of {rand_fmt(cost_val)}: Debit Trading Stock Deficit {rand_fmt(cost_val)}; Credit Bank {rand_fmt(cost_val)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Inventory Write-Down Entry for {firm}:**\n\n"
        f"- Write-Down Amount = Cost − NRV = {rand_fmt(cost_val)} − {rand_fmt(nrv_val)} = **{ans_str}**.\n"
        "- **General Journal Entry:**\n"
        f"  • **Debit:** Trading Stock Write-Down (Operating expense in Profit and Loss) {ans_str}\n"
        f"  • **Credit:** Trading Stock (Reduces inventory asset on Balance Sheet to NRV) {ans_str}"
    )
    hints = make_hints(
        "How much must the stock asset be reduced to equal NRV?",
        f"Evaluate Cost ({rand_fmt(cost_val)}) − NRV ({rand_fmt(nrv_val)}) carefully and verify the Rand or percentage value.",
        f"Debit Trading Stock Write-Down {ans_str}; Credit Trading Stock {ans_str}.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, closing_val=nrv_val)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_38(seed: int | None = None) -> Dict[str, Any]:
    """38_damaged_and_obsolete_stock_adjustment."""
    r = random.Random(seed)
    sub = "38_damaged_and_obsolete_stock_adjustment"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cost_val = r.choice([6000, 8500, 11000, 14000])

    q = (
        f"During stocktaking at {firm}, goods costing {rand_fmt(cost_val)} were found to be completely water-damaged, "
        "possessing nil scrap value. How is this total write-off recorded in the General Ledger under the Perpetual system?"
    )
    correct = (
        f"Debit Trading Stock Deficit / Loss on Damaged Goods {rand_fmt(cost_val)}; Credit Trading Stock {rand_fmt(cost_val)}."
    )
    wrongs = [
        f"Debit Trading Stock {rand_fmt(cost_val)}; Credit Loss on Damaged Goods {rand_fmt(cost_val)}.",
        f"Debit Cost of Sales {rand_fmt(cost_val)}; Credit Sales {rand_fmt(cost_val)}.",
        f"Debit Bank {rand_fmt(cost_val)}; Credit Trading Stock {rand_fmt(cost_val)}.",
        f"Debit Creditors Control {rand_fmt(cost_val)}; Credit Trading Stock {rand_fmt(cost_val)}.",
        f"Debit Drawings {rand_fmt(cost_val)}; Credit Donations {rand_fmt(cost_val)}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Damaged Stock Write-Off for {firm}:**\n\n"
        f"- Water-damaged goods with zero value: **{rand_fmt(cost_val)}**.\n"
        "- **General Journal Entry:**\n"
        f"  • **Debit:** Trading Stock Deficit / Loss on Damaged Goods (Expense in Profit & Loss) {rand_fmt(cost_val)}\n"
        f"  • **Credit:** Trading Stock (Removes destroyed stock from inventory asset) {rand_fmt(cost_val)}"
    )
    hints = make_hints(
        "Does writing off damaged goods increase or decrease the Trading Stock asset?",
        "Trading Stock is credited to remove the damaged goods.",
        f"Debit Loss on Damaged Goods {rand_fmt(cost_val)}; Credit Trading Stock {rand_fmt(cost_val)}.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_39(seed: int | None = None) -> Dict[str, Any]:
    """39_insurance_claim_for_destroyed_stock_reconstruction."""
    r = random.Random(seed)
    sub = "39_insurance_claim_for_destroyed_stock_reconstruction"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    # Periodic system: store destroyed by fire
    open_stock = 120000
    purchases = 760000
    customs = 20000
    total_avail = open_stock + purchases + customs  # 900000
    saved_stock = 94000
    sales = 980000
    markup = 100  # 100% on cost -> cos = 50% of sales = 490000

    cos_normal = int(sales * 100 / (100 + markup))  # 490000
    # Expected closing stock if no fire: Total avail - cos_normal = 900000 - 490000 = 410000
    destroyed_stock = (total_avail - cos_normal) - saved_stock  # 410000 - 94000 = 316000

    q = (
        f"{firm} uses the Periodic system with a {markup}% profit mark-up on cost. "
        "A fire destroyed the warehouse. Records show:\n"
        f"• Opening Stock: {rand_fmt(open_stock)} | Purchases: {rand_fmt(purchases)} | Customs Duties: {rand_fmt(customs)}\n"
        f"• Total Sales prior to fire: {rand_fmt(sales)}\n"
        f"• Undamaged stock saved from the fire: {rand_fmt(saved_stock)}\n"
        "Determine the cost value of inventory destroyed in the fire for the insurance claim."
    )
    ans_str = rand_fmt(destroyed_stock)
    wrongs = [
        rand_fmt(total_avail - saved_stock),
        rand_fmt(cos_normal),
        rand_fmt(destroyed_stock + 25000),
        rand_fmt(destroyed_stock - 30000),
        rand_fmt(total_avail - cos_normal),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Step", "Calculation Component", "Computation", "Amount"],
        [
            ["1", "Total Goods Available at Cost", f"{rand_fmt(open_stock)} + {rand_fmt(purchases)} + {rand_fmt(customs)}", rand_fmt(total_avail)],
            ["2", f"Normal Cost of Sales ({markup}% markup)", f"{rand_fmt(sales)} × 100/200", rand_fmt(cos_normal)],
            ["3", "Expected Stock on Hand before Fire", f"{rand_fmt(total_avail)} − {rand_fmt(cos_normal)}", rand_fmt(total_avail - cos_normal)],
            ["4", "Less: Undamaged Stock Saved", "Given physical count", f"({rand_fmt(saved_stock)})"],
            ["5", "Stock Destroyed (Insurance Claim)", f"{rand_fmt(total_avail - cos_normal)} − {rand_fmt(saved_stock)}", ans_str],
        ],
    )
    worked = (
        f"**Fire Loss Stock Reconstruction for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. Total goods available = {rand_fmt(total_avail)}.\n"
        f"2. Cost of Sales for goods sold = {rand_fmt(sales)} × 100/200 = {rand_fmt(cos_normal)}.\n"
        f"3. Expected closing stock = {rand_fmt(total_avail)} − {rand_fmt(cos_normal)} = {rand_fmt(total_avail - cos_normal)}.\n"
        f"4. **Inventory Destroyed:** {rand_fmt(total_avail - cos_normal)} − {rand_fmt(saved_stock)} = **{ans_str}**."
    )
    hints = make_hints(
        "Calculate normal Cost of Sales using the markup percentage: Sales × 100/200.",
        "Expected stock on hand = Total goods available minus Cost of Sales.",
        f"Evaluate Destroyed stock = Expected stock minus saved stock carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_40(seed: int | None = None) -> Dict[str, Any]:
    """40_interim_stock_estimation_using_gross_profit_markup."""
    r = random.Random(seed)
    sub = "40_interim_stock_estimation_using_gross_profit_markup"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_stock = r.choice([50000, 65000, 80000])
    purchases = r.choice([180000, 220000, 250000])
    sales = r.choice([300000, 350000, 400000])
    markup_pct = 25  # cost of sales = sales / 1.25

    cos = int(sales * 100 / 125)
    est_stock = open_stock + purchases - cos

    q = (
        f"At {firm}, management wants to prepare interim quarterly accounts without conducting a physical stocktake. "
        f"The business maintains a consistent markup of {markup_pct}% on cost. Records for the quarter:\n"
        f"• Opening Stock: {rand_fmt(open_stock)} | Purchases: {rand_fmt(purchases)} | Sales: {rand_fmt(sales)}\n"
        "Estimate the value of Trading Stock on hand at the end of the quarter using the Gross Profit Method."
    )
    ans_str = rand_fmt(est_stock)
    wrongs = [
        rand_fmt(open_stock + purchases),
        rand_fmt(cos),
        rand_fmt(est_stock + 15000),
        rand_fmt(est_stock - 12000),
        rand_fmt(sales - purchases),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Calculation Step", "Formula", "Computation", "Amount"],
        [
            ["1. Cost of Sales", f"Sales × 100/(100 + {markup_pct})", f"{rand_fmt(sales)} × 100/125", rand_fmt(cos)],
            ["2. Goods Available", "Opening Stock + Purchases", f"{rand_fmt(open_stock)} + {rand_fmt(purchases)}", rand_fmt(open_stock + purchases)],
            ["3. Estimated Stock on Hand", "Goods Available − Cost of Sales", f"{rand_fmt(open_stock + purchases)} − {rand_fmt(cos)}", ans_str],
        ],
    )
    worked = (
        f"**Interim Stock Estimation for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. Cost of Sales = {rand_fmt(sales)} × 100/125 = {rand_fmt(cos)}.\n"
        f"2. Total goods available = {rand_fmt(open_stock)} + {rand_fmt(purchases)} = {rand_fmt(open_stock + purchases)}.\n"
        f"3. **Estimated Inventory:** {rand_fmt(open_stock + purchases)} − {rand_fmt(cos)} = **{ans_str}**."
    )
    hints = make_hints(
        f"Find Cost of Sales: Sales ({rand_fmt(sales)}) × 100/125.",
        "Subtract Cost of Sales from total stock available (Opening + Purchases).",
        f"Evaluate Estimated Stock carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_41(seed: int | None = None) -> Dict[str, Any]:
    """41_carriage_on_purchases_allocation_to_unit_cost."""
    r = random.Random(seed)
    sub = "41_carriage_on_purchases_allocation_to_unit_cost"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    units = r.choice([200, 250, 400, 500])
    base_unit_cost = r.choice([60, 80, 100, 120])
    total_invoice = units * base_unit_cost
    carriage_total = r.choice([3000, 4000, 5000, 6000])

    carriage_per_unit = carriage_total / units
    landed_unit_cost = base_unit_cost + carriage_per_unit

    q = (
        f"{firm} purchased {units} units of merchandise at an invoice price of {rand_fmt(base_unit_cost)} each "
        f"(total {rand_fmt(total_invoice)}). The freight carrier charged {rand_fmt(carriage_total)} for delivery. "
        "Calculate the true landed cost per unit including carriage on purchases."
    )
    ans_str = f"R{landed_unit_cost:.2f}".replace(".", ",")
    wrongs = [
        rand_fmt(base_unit_cost),
        f"R{base_unit_cost + carriage_total:.2f}".replace(".", ","),
        f"R{landed_unit_cost + 4.5:.2f}".replace(".", ","),
        f"R{landed_unit_cost - 3.8:.2f}".replace(".", ","),
        f"R{carriage_per_unit:.2f}".replace(".", ","),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Cost Element", "Total Amount", "Units", "Cost per Unit"],
        [
            ["Invoice Purchase Price", rand_fmt(total_invoice), f"{units} units", rand_fmt(base_unit_cost)],
            ["Carriage on Purchases", rand_fmt(carriage_total), f"{units} units", f"R{carriage_per_unit:.2f}".replace(".", ",")],
            ["Total Landed Inventory Cost", rand_fmt(total_invoice + carriage_total), f"{units} units", ans_str],
        ],
    )
    worked = (
        f"**Landed Unit Cost Calculation for {firm}:**\n\n"
        f"{table}\n\n"
        f"- Freight cost per unit = {rand_fmt(carriage_total)} ÷ {units} units = R{carriage_per_unit:.2f}.\n"
        f"- True Landed Cost per Unit = Base Invoice Cost + Freight per Unit = R{base_unit_cost} + R{carriage_per_unit:.2f} = **{ans_str}**."
    )
    hints = make_hints(
        f"Divide total carriage ({rand_fmt(carriage_total)}) by the number of units ({units}).",
        f"Add the carriage per unit to the base invoice cost of {rand_fmt(base_unit_cost)}.",
        f"Evaluate Landed Cost carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_42(seed: int | None = None) -> Dict[str, Any]:
    """42_customs_duty_and_clearing_costs_landed_cost_calculation."""
    r = random.Random(seed)
    sub = "42_customs_duty_and_clearing_costs_landed_cost_calculation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    invoice_cost = r.choice([150000, 200000, 250000])
    customs_duty = int(invoice_cost * 0.15)  # 15%
    freight_clearing = r.choice([18000, 24000, 30000])
    total_landed = invoice_cost + customs_duty + freight_clearing

    q = (
        f"{firm} imported commercial merchandise from Germany: Supplier invoice {rand_fmt(invoice_cost)}, "
        f"SARS Customs Duties {rand_fmt(customs_duty)}, and Maritime Freight & Port Clearing charges {rand_fmt(freight_clearing)}. "
        "Calculate the total landed cost of this inventory acquisition."
    )
    ans_str = rand_fmt(total_landed)
    wrongs = [
        rand_fmt(invoice_cost),
        rand_fmt(invoice_cost + customs_duty),
        rand_fmt(total_landed + 15000),
        rand_fmt(total_landed - 18000),
        rand_fmt(customs_duty + freight_clearing),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Cost Component", "Description", "Amount"],
        [
            ["Invoice Purchase Cost", "Agreed supplier price", rand_fmt(invoice_cost)],
            ["Customs Import Duties", "Statutory SARS tariff", rand_fmt(customs_duty)],
            ["Freight & Clearing", "Maritime shipping and harbour clearing", rand_fmt(freight_clearing)],
            ["Total Landed Inventory Cost", "Sum of all capitalized costs", ans_str],
        ],
    )
    worked = (
        f"**Total Landed Cost for {firm}:**\n\n"
        f"{table}\n\n"
        f"Formula: Landed Cost = Invoice Price + Customs Duties + Freight/Clearing\n"
        f"= {rand_fmt(invoice_cost)} + {rand_fmt(customs_duty)} + {rand_fmt(freight_clearing)} = **{ans_str}**.\n"
        "- All costs incurred to bring goods into saleable condition are included in inventory cost."
    )
    hints = make_hints(
        "Add together invoice cost, customs duties, and freight/clearing fees.",
        f"{rand_fmt(invoice_cost)} + {rand_fmt(customs_duty)} + {rand_fmt(freight_clearing)}.",
        f"Evaluate Total Landed Cost carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, periodic_purchases=total_landed)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_43(seed: int | None = None) -> Dict[str, Any]:
    """43_reconstructing_missing_purchases_from_creditors_and_bank."""
    r = random.Random(seed)
    sub = "43_reconstructing_missing_purchases_from_creditors_and_bank"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    cred_open = 96000
    cred_close = 103000
    paid_cred = 424570
    returns = 320
    drawings = 12000

    # Credit Purchases = Paid (424570) + Closing (103000) - Opening (96000) + Returns (320) + Drawings (12000)
    # Let's simplify: Creditors Control Account:
    # Dr Bank (424570) + Returns (320) + Balance c/d (103000) = 527890
    # Cr Balance b/d (96000) + Credit Purchases (?)
    credit_purchases = (paid_cred + returns + cred_close) - cred_open  # 527890 - 96000 = 431890

    q = (
        f"From the records of {firm}, determine the total **Credit Purchases** for the year using the Creditors Control account:\n"
        f"• Creditors Control balance on 1 March: {rand_fmt(cred_open)}\n"
        f"• Total payments made to creditors during the year: {rand_fmt(paid_cred)}\n"
        f"• Goods returned to creditors (Debit Notes): {rand_fmt(returns)}\n"
        f"• Creditors Control balance on 28 February: {rand_fmt(cred_close)}"
    )
    ans_str = rand_fmt(credit_purchases)
    wrongs = [
        rand_fmt(paid_cred),
        rand_fmt((paid_cred + cred_open) - cred_close),
        rand_fmt(credit_purchases + 20000),
        rand_fmt(credit_purchases - 15000),
        rand_fmt(paid_cred + returns),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Debit Leg (Payments & Reductions)", "Amount", "Credit Leg (Liabilities & Additions)", "Amount"],
        [
            ["Payments to Creditors (Bank)", rand_fmt(paid_cred), "Opening Balance (1 March)", rand_fmt(cred_open)],
            ["Returns (Creditors Allowances)", rand_fmt(returns), "**Credit Purchases (Balancing Figure)**", ans_str],
            ["Closing Balance (28 Feb)", rand_fmt(cred_close), "--", "--"],
            ["Total Debit", rand_fmt(paid_cred + returns + cred_close), "Total Credit", rand_fmt(paid_cred + returns + cred_close)],
        ],
    )
    worked = (
        f"**Reconstructing Credit Purchases for {firm}:**\n\n"
        f"{table}\n\n"
        "Formula: Credit Purchases = Payments to Creditors + Returns + Closing Balance − Opening Balance\n"
        f"= {rand_fmt(paid_cred)} + {rand_fmt(returns)} + {rand_fmt(cred_close)} − {rand_fmt(cred_open)}\n"
        f"= {rand_fmt(paid_cred + returns + cred_close)} − {rand_fmt(cred_open)} = **{ans_str}**."
    )
    hints = make_hints(
        "Draw up the Creditors Control account in your head: Dr Payments, Returns, Closing Balance; Cr Opening Balance.",
        f"Sum of debits ({rand_fmt(paid_cred + returns + cred_close)}) minus opening balance ({rand_fmt(cred_open)}).",
        f"Evaluate Credit Purchases carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, periodic_purchases=credit_purchases)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_44(seed: int | None = None) -> Dict[str, Any]:
    """44_reconstructing_sales_from_debtors_and_markup."""
    r = random.Random(seed)
    sub = "44_reconstructing_sales_from_debtors_and_markup"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    debtors_open = 160000
    debtors_close = 145000
    receipts_debtors = 615000
    returns_debtors = 20000
    cash_sales = 500000

    # Credit Sales = Receipts (615000) + Returns (20000) + Closing (145000) - Opening (160000) = 620000
    credit_sales = (receipts_debtors + returns_debtors + debtors_close) - debtors_open
    total_sales = cash_sales + credit_sales

    q = (
        f"From the accounting records of {firm}:\n"
        f"• Debtors Control on 1 June: {rand_fmt(debtors_open)} | Debtors Control on 31 May: {rand_fmt(debtors_close)}\n"
        f"• Cash collected from debtors: {rand_fmt(receipts_debtors)} | Goods returned by debtors: {rand_fmt(returns_debtors)}\n"
        f"• Cash sales for the year: {rand_fmt(cash_sales)}\n"
        "Calculate the **Total Sales** (Cash + Credit Sales) for the financial year."
    )
    ans_str = rand_fmt(total_sales)
    wrongs = [
        rand_fmt(credit_sales),
        rand_fmt(cash_sales + receipts_debtors),
        rand_fmt(total_sales + 35000),
        rand_fmt(total_sales - 25000),
        rand_fmt(total_sales - returns_debtors),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Sales Stream", "Computation / Source", "Amount"],
        [
            ["Reconstructed Credit Sales", f"{rand_fmt(receipts_debtors)} + {rand_fmt(returns_debtors)} + {rand_fmt(debtors_close)} − {rand_fmt(debtors_open)}", rand_fmt(credit_sales)],
            ["Cash Sales", "Cash Register / CRJ receipts", rand_fmt(cash_sales)],
            ["Total Annual Sales", "Credit Sales + Cash Sales", ans_str],
        ],
    )
    worked = (
        f"**Reconstructing Total Sales for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. Credit Sales from Debtors Control = {rand_fmt(receipts_debtors)} + {rand_fmt(returns_debtors)} + {rand_fmt(debtors_close)} − {rand_fmt(debtors_open)} = {rand_fmt(credit_sales)}.\n"
        f"2. Total Sales = Cash Sales ({rand_fmt(cash_sales)}) + Credit Sales ({rand_fmt(credit_sales)}) = **{ans_str}**."
    )
    hints = make_hints(
        "Reconstruct credit sales first using the Debtors Control account formula.",
        f"Evaluate Credit Sales carefully and verify the Rand or percentage value.",
        f"Evaluate Total Sales carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_45(seed: int | None = None) -> Dict[str, Any]:
    """45_ethical_issues_in_inventory_management."""
    r = random.Random(seed)
    sub = "45_ethical_issues_in_inventory_management"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"Prior to year-end tax assessment, the managing partner of {firm} instructs the storekeeper to deliberately "
        "omit an entire storage room of trading stock worth R150 000 from the physical stocktaking sheets. "
        "What is the ethical violation, and how does this fraudulent manipulation affect the financial statements?"
    )
    correct = (
        "Tax evasion fraud; Understating closing stock artificially inflates Cost of Sales, resulting in an understated "
        "Gross Profit and lower taxable income reported to SARS."
    )
    wrongs = [
        "Conservative prudence; It is legally endorsed by GAAP to protect the enterprise from future price declines.",
        "Understating closing stock increases reported Gross Profit, causing the business to overpay VAT.",
        "It constitutes a legitimate trade discount strategy authorized by the Companies Act.",
        "The manipulation has zero impact on financial statements because stock counts are purely statistical.",
        "It creates an illegal surplus that increases partner capital accounts without tax consequences.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Ethical Governance & Stock Count Fraud for {firm}:**\n\n"
        "- **The Manipulation:** Deliberately hiding R150 000 of stock during the physical count.\n"
        "- **Financial Impact:**\n"
        "  • Closing Stock is understated by R150 000.\n"
        "  • In the formula (Cost of Sales = Opening + Purchases − Closing), Cost of Sales is **artificially inflated by R150 000**.\n"
        "  • Gross Profit and Net Profit are **understated by R150 000**.\n"
        "- **Ethical / Legal Verdict:** This constitutes fraudulent misrepresentation and tax evasion under the Tax Administration Act."
    )
    hints = make_hints(
        "What happens to Cost of Sales when Closing Stock is made artificially smaller?",
        "Smaller closing stock = bigger Cost of Sales = smaller profit = less tax paid to SARS.",
        "Deliberately hiding stock understates profit to evade tax (fraudulent tax evasion).",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


# =====================================================================
# ARCHETYPES 46–50: FINANCIAL STATEMENTS, CLOSING ENTRIES & MASTER CASE
# =====================================================================


def arch_46(seed: int | None = None) -> Dict[str, Any]:
    """46_year_end_closing_stock_financial_statement_presentation."""
    r = random.Random(seed)
    sub = "46_year_end_closing_stock_financial_statement_presentation"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    close_merch = r.choice([145000, 180000, 215000])
    cons_stores = r.choice([4500, 6200, 8000])
    total_inventories = close_merch + cons_stores

    q = (
        f"At financial year-end, {firm} has Trading Stock of {rand_fmt(close_merch)} on hand and unconsumed Consumable Stores "
        f"of {rand_fmt(cons_stores)}. How are these presented in the Statement of Financial Position (Balance Sheet)?"
    )
    ans_str = rand_fmt(total_inventories)
    correct = (
        f"Under Current Assets in Note 5 (Inventories) as {ans_str}: "
        f"Trading Stock {rand_fmt(close_merch)} + Consumable Stores on hand {rand_fmt(cons_stores)}."
    )
    wrongs = [
        f"Trading Stock {rand_fmt(close_merch)} under Non-Current Assets; Consumable Stores {rand_fmt(cons_stores)} under Current Liabilities.",
        f"Both items are deducted from Trade and Other Payables as a net liability offset of {ans_str}.",
        f"Only Trading Stock of {rand_fmt(close_merch)} is shown; consumable stores must be completely written off.",
        f"Under Equity as an adjustment to Partners' Capital of {ans_str}.",
        f"Under Current Assets under Trade and Other Receivables as {ans_str}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Inventory Component", "Accounting Classification", "Amount"],
        [
            ["Trading Stock on Hand", "Merchandise inventory held for resale", rand_fmt(close_merch)],
            ["Consumable Stores on Hand", "Unused packing materials / stationery asset", rand_fmt(cons_stores)],
            ["Total Inventories Note (Current Assets)", "Sum presented on Balance Sheet", ans_str],
        ],
    )
    worked = (
        f"**Balance Sheet Presentation for {firm}:**\n\n"
        f"{table}\n\n"
        "- In the **Statement of Financial Position**, all stock categories are grouped under **Current Assets -> Inventories (Note 5)**.\n"
        f"- Total Inventories = Trading Stock ({rand_fmt(close_merch)}) + Consumables on Hand ({rand_fmt(cons_stores)}) = **{ans_str}**."
    )
    hints = make_hints(
        "Where does inventory appear on the Balance Sheet?",
        "Both trading stock and unused consumable stores are grouped under Current Assets: Inventories.",
        f"Evaluate Total Inventories Note carefully and verify the Rand or percentage value.",
    )
    diag = build_stock_card_valuation_svg(r, firm_name=firm, closing_val=total_inventories)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_47(seed: int | None = None) -> Dict[str, Any]:
    """47_trading_account_closing_transfer_entries_periodic."""
    r = random.Random(seed)
    sub = "47_trading_account_closing_transfer_entries_periodic"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    open_stock = 45000
    purchases = 280000
    carriage = 12000
    total_dr = open_stock + purchases + carriage  # 337000

    q = (
        f"In the Periodic system, {firm} closes off its cost accounts to the Trading Account at year-end:\n"
        f"• Opening Stock: {rand_fmt(open_stock)} | Purchases: {rand_fmt(purchases)} | Carriage on Purchases: {rand_fmt(carriage)}\n"
        "What is the composite General Journal entry to close off these debit balances to the Trading Account?"
    )
    ans_str = rand_fmt(total_dr)
    correct = (
        f"Debit Trading Account {ans_str};\n"
        f"Credit Opening Stock {rand_fmt(open_stock)}, Credit Purchases {rand_fmt(purchases)}, "
        f"Credit Carriage on Purchases {rand_fmt(carriage)}."
    )
    wrongs = [
        f"Debit Opening Stock {rand_fmt(open_stock)}, Debit Purchases {rand_fmt(purchases)}, Debit Carriage {rand_fmt(carriage)};\n"
        f"Credit Trading Account {ans_str}.",
        f"Debit Profit and Loss {ans_str}; Credit Trading Account {ans_str}.",
        f"Debit Bank {ans_str}; Credit Trading Stock {ans_str}.",
        f"Debit Cost of Sales {ans_str}; Credit Trading Account {ans_str}.",
        f"Debit Trading Account {ans_str}; Credit Sales {ans_str}.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    table = md_table(
        ["Account to Close Off", "Normal Balance", "Closing Action", "Credit Amount"],
        [
            ["Opening Stock", "Debit", "Credit to zero balance", rand_fmt(open_stock)],
            ["Purchases", "Debit", "Credit to zero balance", rand_fmt(purchases)],
            ["Carriage on Purchases", "Debit", "Credit to zero balance", rand_fmt(carriage)],
            ["Trading Account (Transferee)", "--", "Debit with sum of costs", ans_str],
        ],
    )
    worked = (
        f"**Closing Transfer Entries for {firm}:**\n\n"
        f"{table}\n\n"
        "- Nominal cost accounts have debit balances.\n"
        f"- To close them off, **credit each account** and **debit the Trading Account** with the total: **{ans_str}**."
    )
    hints = make_hints(
        "To close an account with a debit balance, do you debit or credit it?",
        "Credit the individual cost accounts and debit the Trading Account.",
        f"Debit Trading Account {ans_str}; Credit Opening Stock, Purchases, Carriage.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_48(seed: int | None = None) -> Dict[str, Any]:
    """48_comprehensive_periodic_cost_of_sales_and_gross_profit."""
    r = random.Random(seed)
    sub = "48_comprehensive_periodic_cost_of_sales_and_gross_profit"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    sales = 550000
    debtors_allow = 15000
    net_sales = sales - debtors_allow  # 535000

    open_stock = 60000
    purchases = 320000
    returns = 10000
    drawings = 8000
    net_purch = purchases - returns - drawings  # 302000
    carriage = 14000
    customs = 9000
    close_stock = 70000

    cos = open_stock + net_purch + carriage + customs - close_stock  # 60k + 302k + 14k + 9k - 70k = 315000
    gp = net_sales - cos  # 535000 - 315000 = 220000

    q = (
        f"From {firm}'s Periodic system records for the financial year:\n"
        f"• Gross Sales: {rand_fmt(sales)} | Debtors Allowances: {rand_fmt(debtors_allow)}\n"
        f"• Opening Stock: {rand_fmt(open_stock)} | Purchases: {rand_fmt(purchases)}\n"
        f"• Returns to Creditors: {rand_fmt(returns)} | Owner Drawings of Stock: {rand_fmt(drawings)}\n"
        f"• Carriage on Purchases: {rand_fmt(carriage)} | Customs Duties: {rand_fmt(customs)}\n"
        f"• Closing Stock (physical count): {rand_fmt(close_stock)}\n"
        "Calculate the **Gross Profit** earned for the year."
    )
    ans_str = rand_fmt(gp)
    wrongs = [
        rand_fmt(cos),
        rand_fmt(net_sales - (open_stock + purchases - close_stock)),  # ignoring carriage/returns
        rand_fmt(gp + 18000),
        rand_fmt(gp - 15000),
        rand_fmt(net_sales),
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Component", "Computation", "Amount"],
        [
            ["Net Sales", f"{rand_fmt(sales)} − {rand_fmt(debtors_allow)}", rand_fmt(net_sales)],
            ["Opening Stock", "Given", rand_fmt(open_stock)],
            ["Net Purchases", f"{rand_fmt(purchases)} − {rand_fmt(returns)} − {rand_fmt(drawings)}", rand_fmt(net_purch)],
            ["Carriage on Purchases", "Freight costs", rand_fmt(carriage)],
            ["Customs Duties", "Import tariffs", rand_fmt(customs)],
            ["Less: Closing Stock", "Physical inventory on hand", f"({rand_fmt(close_stock)})"],
            ["Cost of Sales", "Goods available − Closing stock", rand_fmt(cos)],
            ["Gross Profit", "Net Sales − Cost of Sales", ans_str],
        ],
    )
    worked = (
        f"**Comprehensive Periodic Gross Profit for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. Net Sales = {rand_fmt(sales)} − {rand_fmt(debtors_allow)} = {rand_fmt(net_sales)}.\n"
        f"2. Net Purchases = {rand_fmt(purchases)} − {rand_fmt(returns)} − {rand_fmt(drawings)} = {rand_fmt(net_purch)}.\n"
        f"3. Cost of Sales = {rand_fmt(open_stock)} + {rand_fmt(net_purch)} + {rand_fmt(carriage)} + {rand_fmt(customs)} − {rand_fmt(close_stock)} = {rand_fmt(cos)}.\n"
        f"4. **Gross Profit:** {rand_fmt(net_sales)} − {rand_fmt(cos)} = **{ans_str}**."
    )
    hints = make_hints(
        "Deduct returns and owner drawings from purchases to get Net Purchases.",
        f"Evaluate Cost of Sales = {rand_fmt(open_stock)} + {rand_fmt(net_purch)} + {rand_fmt(carriage)} + {rand_fmt(customs)} − {rand_fmt(close_stock)} carefully and verify the Rand or percentage value.",
        f"Evaluate Gross Profit = Net Sales ({rand_fmt(net_sales)}) − Cost of Sales ({rand_fmt(cos)}) carefully and verify the Rand or percentage value.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm, periodic_purchases=net_purch)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_49(seed: int | None = None) -> Dict[str, Any]:
    """49_inventory_internal_control_deficiencies_audit_case."""
    r = random.Random(seed)
    sub = "49_inventory_internal_control_deficiencies_audit_case"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    q = (
        f"An internal audit of {firm}'s warehouse operations identifies that: (1) Goods are received without verifying against "
        "purchase orders, (2) Damaged goods are tossed into an open skip without write-off authorization, and "
        "(3) The storekeeper maintains the inventory ledger alone. "
        "Which remediation step represents the most urgent internal control priority?"
    )
    correct = (
        "Enforce strict segregation of duties by assigning stock record-keeping to an independent accounts clerk, "
        "and mandate formal Goods Received Notes (GRN) cross-checked against authorized purchase orders before accepting deliveries."
    )
    wrongs = [
        "Abolish all delivery documentation and allow suppliers to deliver goods directly onto shop shelves without counting.",
        "Authorize the storekeeper to sign supplier cheques personally to speed up creditor payments.",
        "Stop writing down damaged goods and sell them to customers as brand new premium items.",
        "Eliminate physical stocktaking permanently to avoid uncovering warehouse discrepancies.",
        "Pay storekeepers bonuses based on the total number of credit purchases they order personally.",
    ]
    opts, idx = shuffle_options(r, correct, wrongs)
    worked = (
        f"**Audit Remediation Plan for {firm}:**\n\n"
        "1. **Segregation of Duties:** The storekeeper who physically holds goods must never have custody of the stock records.\n"
        "2. **Goods Inwards Control:** Every delivery must be inspected and recorded on a **Goods Received Note (GRN)** signed by both the driver and the receiver.\n"
        "3. **Damaged Stock Protocol:** Damaged stock must be isolated in a secure pen and inspected by management before an authorized write-off journal is passed."
    )
    hints = make_hints(
        "Why shouldn't the person holding the physical stock also be the one writing the ledger?",
        "Segregation of duties prevents undetected theft and fraudulent record alterations.",
        "Segregation of duties + mandatory Goods Received Notes cross-checked with orders.",
    )
    diag = build_perpetual_vs_periodic_comparison_svg(r, firm_name=firm)
    return finish(sub, q, opts, idx, worked, hints, diag)


def arch_50(seed: int | None = None) -> Dict[str, Any]:
    """50_master_comprehensive_inventory_valuation_case_study."""
    r = random.Random(seed)
    sub = "50_master_comprehensive_inventory_valuation_case_study"
    firm, owner, city = pick(r, BUSINESS_NAMES)

    # Master case: Sun hat retailers (Smith Sun Hat Retailers)
    # Opening Stock: 250 units @ R80 = R20 000
    # Purchases:
    # Nov: 400 units @ R90 = R36 000
    # Feb: 350 units @ R100 = R35 000
    # Total units avail = 1000 units. Total cost = R91 000.
    # Sales: 720 units.
    # Closing stock: 280 units.
    # Under FIFO: 280 units come from Feb (280 @ R100) = R28 000.
    # Cost of Sales under FIFO = 91 000 - 28 000 = R63 000.
    # Average stock = (20 000 + 28 000) / 2 = R24 000.
    # Stock turnover = 63 000 / 24 000 = 2.625 times -> 2,6 times.
    fifo_close = 280 * 100  # 28000
    cos_fifo = 91000 - fifo_close  # 63000
    avg_stock = (20000 + fifo_close) / 2  # 24000
    turnover = cos_fifo / avg_stock  # 2.625 -> 2.6

    q = (
        f"{firm} ({city}) presents the following inventory data for its financial year ended 28 February:\n"
        "• Opening Stock (1 March): 250 units @ R80 (R20 000)\n"
        "• Purchases in November: 400 units @ R90 (R36 000)\n"
        "• Purchases in February: 350 units @ R100 (R35 000)\n"
        "• Total units sold during the year: 720 units | Closing stock on hand: 280 units\n"
        "Using the **FIFO** method, determine (1) the Closing Stock Valuation, (2) the Cost of Sales, "
        "and (3) the Rate of Stock Turnover (to 1 decimal place)."
    )
    ans_str = (
        f"Closing Stock: {rand_fmt(fifo_close)} | Cost of Sales: {rand_fmt(cos_fifo)} | Turnover: {turnover:.1f}".replace(".", ",") + " times"
    )
    wrongs = [
        f"Closing Stock: {rand_fmt(280 * 80)} | Cost of Sales: {rand_fmt(91000 - 280 * 80)} | Turnover: 3,0 times",
        f"Closing Stock: {rand_fmt(cos_fifo)} | Cost of Sales: {rand_fmt(fifo_close)} | Turnover: 1,5 times",
        f"Closing Stock: {rand_fmt(fifo_close + 3500)} | Cost of Sales: {rand_fmt(cos_fifo - 3500)} | Turnover: 2,8 times",
        f"Closing Stock: {rand_fmt(fifo_close)} | Cost of Sales: {rand_fmt(cos_fifo)} | Turnover: 4,2 times",
        f"Closing Stock: {rand_fmt(25480)} | Cost of Sales: {rand_fmt(65520)} | Turnover: 2,9 times",
    ]
    opts, idx = shuffle_options(r, ans_str, wrongs)
    table = md_table(
        ["Inventory Metric", "Methodology / Formula", "Calculation", "Result"],
        [
            ["1. Closing Stock (FIFO)", "280 units from latest Feb batch", "280 units × R100", rand_fmt(fifo_close)],
            ["2. Cost of Sales (FIFO)", "Total Cost Available − Closing Stock", f"{rand_fmt(91000)} − {rand_fmt(fifo_close)}", rand_fmt(cos_fifo)],
            ["3. Average Stock", "½ × (Opening + Closing Stock)", f"½ × ({rand_fmt(20000)} + {rand_fmt(fifo_close)})", rand_fmt(avg_stock)],
            ["4. Rate of Stock Turnover", "Cost of Sales ÷ Average Stock", f"{rand_fmt(cos_fifo)} ÷ {rand_fmt(avg_stock)}", f"{turnover:.1f}".replace(".", ",") + " times"],
        ],
    )
    worked = (
        f"**Master Inventory Valuation Case Study for {firm}:**\n\n"
        f"{table}\n\n"
        f"1. **FIFO Closing Stock:** All 280 units come from the latest February batch @ R100 = **{rand_fmt(fifo_close)}**.\n"
        f"2. **Cost of Sales:** Total cost ({rand_fmt(91000)}) − Closing stock ({rand_fmt(fifo_close)}) = **{rand_fmt(cos_fifo)}**.\n"
        f"3. **Average Stock:** ½ × ({rand_fmt(20000)} + {rand_fmt(fifo_close)}) = {rand_fmt(avg_stock)}.\n"
        f"4. **Stock Turnover:** {rand_fmt(cos_fifo)} ÷ {rand_fmt(avg_stock)} = **{turnover:.1f} times**."
    )
    hints = make_hints(
        "Value closing stock using the most recent February purchase price: 280 × R100.",
        f"Evaluate Cost of Sales = Total Cost ({rand_fmt(91000)}) − Closing Stock ({rand_fmt(fifo_close)}) carefully and verify the Rand or percentage value.",
        f"Evaluate Turnover = Cost of Sales ÷ Average Stock carefully and verify the Rand or percentage value.",
    )
    diag = build_inventory_turnover_flow_svg(r, firm_name=firm, cos=cos_fifo, avg_stock=int(avg_stock), turnover_rate=turnover)
    return finish(sub, q, opts, idx, worked, hints, diag)


BUILDERS_26_50: Dict[str, Callable[[int | None], Dict[str, Any]]] = {
    "26_fifo_vs_weighted_average_inflationary_impact_gross_profit": arch_26,
    "27_fifo_vs_weighted_average_closing_stock_balance_sheet_impact": arch_27,
    "28_fifo_vs_weighted_average_taxable_income_consequences": arch_28,
    "29_suitability_criteria_fifo_vs_weighted_average_vs_specific_id": arch_29,
    "30_changing_inventory_valuation_method_consistency_principle": arch_30,
    "31_rate_of_stock_turnover_calculation": arch_31,
    "32_stock_turnover_interpretation_and_benchmarking": arch_32,
    "33_stock_holding_period_in_days_calculation": arch_33,
    "34_stock_holding_period_in_months_calculation": arch_34,
    "35_evaluating_slow_moving_and_overstocked_inventory": arch_35,
    "36_lower_of_cost_and_net_realisable_value_prudence_concept": arch_36,
    "37_stock_write_down_to_net_realisable_value_recording": arch_37,
    "38_damaged_and_obsolete_stock_adjustment": arch_38,
    "39_insurance_claim_for_destroyed_stock_reconstruction": arch_39,
    "40_interim_stock_estimation_using_gross_profit_markup": arch_40,
    "41_carriage_on_purchases_allocation_to_unit_cost": arch_41,
    "42_customs_duty_and_clearing_costs_landed_cost_calculation": arch_42,
    "43_reconstructing_missing_purchases_from_creditors_and_bank": arch_43,
    "44_reconstructing_sales_from_debtors_and_markup": arch_44,
    "45_ethical_issues_in_inventory_management": arch_45,
    "46_year_end_closing_stock_financial_statement_presentation": arch_46,
    "47_trading_account_closing_transfer_entries_periodic": arch_47,
    "48_comprehensive_periodic_cost_of_sales_and_gross_profit": arch_48,
    "49_inventory_internal_control_deficiencies_audit_case": arch_49,
    "50_master_comprehensive_inventory_valuation_case_study": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

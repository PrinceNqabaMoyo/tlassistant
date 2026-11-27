"""Informal or Indigenous Bookkeeping Systems - Archetypes 26 to 50
Credit Notebooks, Bulk-Breaking Economics, Pricing, Formalization Transition, and Master Problem.

Strictly aligned with South African South African National Curriculum Standards for Grade 10 Accounting Term 4 Topic 3.
6-Pillar Generator Contract compliance. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_accounting.indigenous_bookkeeping_common import (
    STOKVEL_NAMES,
    T,
    TRADER_PROFILES,
    build_bulk_breaking_economics_svg,
    build_informal_cash_cycle_svg,
    build_informal_to_formal_bridge_svg,
    build_single_entry_cash_book_svg,
    finish,
    pct_fmt,
    pick,
    rand_fmt,
)


def b26_simple_stock_card_tally_sheet(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    open_qty = r.randint(15, 30)
    bought_qty = r.randint(40, 80)
    sold_qty = r.randint(35, open_qty + bought_qty - 10)
    expected_remain = open_qty + bought_qty - sold_qty

    q = (
        f"{name} maintains a handwritten stock tally sheet for 2-litre bottles of cooking oil:\n"
        f"- Morning opening stock: {open_qty} bottles\n"
        f"- Purchased from wholesale cash-and-carry: {bought_qty} bottles\n"
        f"- Cash sales tally marks recorded during the day: {sold_qty} bottles\n\n"
        f"Calculate the expected closing stock that should remain in the stall at the end of the day."
    )
    c = f"{expected_remain} bottles"
    d = [
        f"{expected_remain + 5} bottles",
        f"{open_qty + bought_qty} bottles",
        f"{sold_qty} bottles",
    ]
    exp = (
        f"Stock Tally Calculation:\n"
        f"Opening Stock ({open_qty}) + Purchases ({bought_qty}) - Sales ({sold_qty}) = {expected_remain} bottles.\n"
        f"If a physical count reveals only {expected_remain - 2} bottles, the vendor immediately detects a stock deficit of 2 bottles (shoplifting or unrecorded sales)."
    )
    hint = "Opening stock + purchases - units sold = expected closing stock."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, 200, 20, 15, 100))
    return finish(seed, 26, "26_simple_stock_card_tally_sheet", item, "single_choice", ["misconception_adding_sold_units_to_closing_stock"])


def b27_customer_credit_notebook_ibhuku(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, location = pick(r, TRADER_PROFILES)
    debtor = "Babu Dladla"
    old_bal = r.randint(40, 90)
    new_goods = r.randint(50, 110)
    paid_cash = r.choice([30, 40, 50])
    current_due = old_bal + new_goods - paid_cash

    q = (
        f"In the credit notebook ('ibhuku') of {name}'s spaza in {location}, the page for {debtor} shows:\n"
        f"- Unpaid balance brought forward from last week: {rand_fmt(old_bal)}\n"
        f"- Groceries taken on credit this Tuesday: {rand_fmt(new_goods)}\n"
        f"- Cash paid on account this Thursday: {rand_fmt(paid_cash)}\n\n"
        f"Calculate the current outstanding balance owed by {debtor}."
    )
    c = rand_fmt(current_due)
    d = [
        rand_fmt(old_bal + new_goods + paid_cash),
        rand_fmt(new_goods - paid_cash),
        rand_fmt(current_due + 20),
    ]
    exp = (
        f"Customer Credit Notebook ('Ibhuku') Ledger:\n"
        f"Previous Debt ({rand_fmt(old_bal)}) + New Credit Purchases ({rand_fmt(new_goods)}) "
        f"- Cash Payment Received ({rand_fmt(paid_cash)}) = {rand_fmt(current_due)}."
    )
    hint = "Previous balance + new credit purchases - cash paid = current balance owed."
    table = {
        "headers": ["Transaction Date", "Details", "Credit Added (+)", "Cash Paid (-)", "Balance Owed"],
        "rows": [
            [{"value": "1 October", "type": "given"}, {"value": "Opening Unpaid Balance", "type": "given"}, {"value": "-", "type": "given"}, {"value": "-", "type": "given"}, {"value": rand_fmt(old_bal), "type": "given"}],
            [{"value": "3 October", "type": "given"}, {"value": "Maize meal & sugar on credit", "type": "given"}, {"value": rand_fmt(new_goods), "type": "given"}, {"value": "-", "type": "given"}, {"value": rand_fmt(old_bal + new_goods), "type": "given"}],
            [{"value": "5 October", "type": "given"}, {"value": "Cash payment on account", "type": "given"}, {"value": "-", "type": "given"}, {"value": rand_fmt(paid_cash, bracket_negative=True), "type": "given"}, {"value": rand_fmt(current_due), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Credit", 100, paid_cash, 0, 100 + paid_cash), table)
    return finish(seed, 27, "27_customer_credit_notebook_ibhuku", item, "tabular_calculation", ["misconception_adding_customer_payments_to_debt_balance"])


def b28_controlling_bad_debts_informal_credit(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    ceiling_limit = r.choice([100, 150, 200])

    q = (
        f"To prevent bad debts and cash flow collapse, {name} establishes a strict informal credit policy: "
        f"No customer may exceed a credit ceiling of {rand_fmt(ceiling_limit)}, and all existing 'tick' must be settled in full before new credit is granted. "
        f"Why is setting credit ceilings an indispensable internal control for informal traders?"
    )
    c = "It protects scarce working capital from being permanently wiped out by uncollectable debts and forces customers to settle accounts regularly on pension or pay days."
    d = [
        "It is required by the South African Reserve Bank under the National Credit Act.",
        "It guarantees that all informal customers receive free groceries each month.",
        "It allows the trader to charge 100% compound interest per week.",
    ]
    exp = (
        f"Informal micro-traders operate with limited working capital. If customer debts accumulate without limits, "
        f"uncollectable debts (bad debts) will consume the trader's cash float, leaving no money to purchase wholesale stock."
    )
    hint = "Credit limits prevent uncollectable customer debts from wiping out the trader's working capital."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Credit"))
    return finish(seed, 28, "28_controlling_bad_debts_informal_credit", item, "multiple_choice", ["misconception_allowing_unlimited_informal_credit"])


def b29_physical_security_over_cash(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"Trading in high-traffic commuter areas in {location}, what practical cash security measures "
        f"should {name} adopt to safeguard the day's cash takings?"
    )
    c = "Keeping cash in a secure concealed waist pouch (or lockable metal till tin out of public view), banking surplus cash daily using mobile deposits or retail supermarket deposit points, and avoiding carrying large cash sums home on public transport."
    d = [
        "Leaving all paper banknotes in an open cardboard box on the display table so passing customers can easily see available change.",
        "Hiding daily cash takings inside empty vegetable sacks left unattended overnight on the municipal sidewalk beside the stall.",
        "Lending all daily cash sales takings to passing commuters on the street without recording their names or contact numbers.",
    ]
    exp = (
        f"Street vendors face acute robbery and theft risks. Practical security involves:\n"
        f"1. Body-worn money pouches or concealed lockable tins\n"
        f"2. Removing high-denomination notes (R100, R200) from the till float\n"
        f"3. Regular daily banking via nearby retail money counters (e.g. Shoprite/Pick n Pay till points or ATMs)."
    )
    hint = "Use body-worn pouches, hide lockable cash boxes, and bank surplus cash daily."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Early Morning Cash"))
    return finish(seed, 29, "29_physical_security_over_cash", item, "multiple_choice", ["misconception_leaving_informal_cash_unsecured_in_public_view"])


def b30_mobile_money_and_digital_payments(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"{name} recently adopted a smartphone card-tap device and printed a mobile QR code on the display stall. "
        f"What dual advantages does digital payment technology provide to an informal trader?"
    )
    c = "It reduces robbery risks by decreasing physical cash held at the stall, captures sales from cashless commuter customers, and creates an automatic digital transaction trail useful for future bank loan applications."
    d = [
        "It eliminates all wholesale inventory purchase costs and supplier delivery fees permanently for the informal trader.",
        "It prevents municipal environmental health inspectors from checking fresh produce quality and trading permits at the stall.",
        "It forces daily commuter customers to pay triple the normal retail selling price for basic household groceries.",
    ]
    exp = (
        f"Digital payments (SnapScan, Zapper, card tap machines, mobile e-wallets) modernize informal trade:\n"
        f"1. Crime reduction: less physical cash in the till tin reduces armed robbery risks.\n"
        f"2. Revenue growth: caters to customers carrying debit cards or smartphones instead of coins.\n"
        f"3. Financial inclusion: creates a verifiable transaction footprint that enables formal micro-finance access."
    )
    hint = "Digital payments reduce robbery risk, capture cashless sales, and build a verifiable banking record."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Banking & SME"))
    return finish(seed, 30, "30_mobile_money_and_digital_payments", item, "multiple_choice", ["misconception_assuming_informal_trade_must_remain_100_percent_cash"])


def b31_bulk_breaking_mathematical_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    sack_weight_kg = r.choice([10, 20])
    sack_cost = r.choice([80, 100, 120, 140])
    packet_weight_kg = 1
    packets_yielded = sack_weight_kg // packet_weight_kg
    selling_price_pkt = r.choice([8, 10, 12])
    tot_sales = packets_yielded * selling_price_pkt
    profit = tot_sales - sack_cost

    q = (
        f"{name} purchases a {sack_weight_kg} kg sack of potatoes at the municipal fresh market for {rand_fmt(sack_cost)}. "
        f"{name} repackages the entire sack into {packets_yielded} individual {packet_weight_kg} kg retail packets "
        f"and sells each packet for {rand_fmt(selling_price_pkt)}. "
        f"Calculate total sales revenue, total profit earned, and the profit earned per packet."
    )
    profit_per_pkt = profit // packets_yielded
    c = f"Total Sales = {rand_fmt(tot_sales)}; Total Profit = {rand_fmt(profit)}; Profit per packet = {rand_fmt(profit_per_pkt)}."
    d = [
        f"Total Sales = {rand_fmt(tot_sales + 20)}; Total Profit = {rand_fmt(profit + 20)}; Profit per packet = {rand_fmt(profit_per_pkt + 2)}.",
        f"Total Sales = {rand_fmt(sack_cost)}; Total Profit = R0; Profit per packet = R0.",
        f"Total Sales = {rand_fmt(tot_sales)}; Total Profit = {rand_fmt(sack_cost)}; Profit per packet = {rand_fmt(sack_cost // packets_yielded)}.",
    ]
    exp = (
        f"Bulk-Breaking Economics:\n"
        f"Total Sales Revenue = {packets_yielded} packets x {rand_fmt(selling_price_pkt)} = {rand_fmt(tot_sales)}.\n"
        f"Total Profit = Total Sales ({rand_fmt(tot_sales)}) - Bulk Sack Cost ({rand_fmt(sack_cost)}) = {rand_fmt(profit)}.\n"
        f"Profit per packet = Total Profit ({rand_fmt(profit)}) / {packets_yielded} packets = {rand_fmt(profit_per_pkt)} per packet."
    )
    hint = "Total sales = packets x unit price; profit = total sales - bulk cost."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, sack_cost, packets_yielded, selling_price_pkt, profit))
    return finish(seed, 31, "31_bulk_breaking_mathematical_calculation", item, "multiple_choice", ["misconception_dividing_bulk_cost_by_selling_price"])


def b32_packaging_cost_integration(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    sack_cost = r.choice([100, 120, 140])
    packets = 20
    bags_cost = 15  # 20 plastic bags
    twist_ties = 5  # fasteners
    tot_input_cost = sack_cost + bags_cost + twist_ties
    cost_per_pkt = tot_input_cost / packets

    q = (
        f"In repackaging a bulk vegetable sack costing {rand_fmt(sack_cost)} into {packets} packets, "
        f"{name} uses a pack of plastic bags costing {rand_fmt(bags_cost)} and wire twist-ties costing {rand_fmt(twist_ties)}. "
        f"Calculate the true total cost of preparing the {packets} packets and the accurate cost per packet."
    )
    c = f"Total Cost = {rand_fmt(tot_input_cost)}; Cost per packet = R{cost_per_pkt:.2f}."
    d = [
        f"Total Cost = {rand_fmt(sack_cost)}; Cost per packet = {rand_fmt(sack_cost // packets)}.",
        f"Total Cost = {rand_fmt(tot_input_cost + 20)}; Cost per packet = R{(tot_input_cost + 20) / packets:.2f}.",
        f"Total Cost = {rand_fmt(bags_cost + twist_ties)}; Cost per packet = R1.00.",
    ]
    exp = (
        f"True Unit Cost Calculation:\n"
        f"Total Input Cost = Bulk Stock ({rand_fmt(sack_cost)}) + Plastic Bags ({rand_fmt(bags_cost)}) + Twist-ties ({rand_fmt(twist_ties)}) = {rand_fmt(tot_input_cost)}.\n"
        f"True Cost per packet = {rand_fmt(tot_input_cost)} / {packets} packets = R{cost_per_pkt:.2f}.\n"
        f"Failing to include packaging underestimates product cost and reduces realized profit."
    )
    hint = "Add the cost of packaging to bulk stock cost before dividing by packet count."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, sack_cost, packets, 10, 40))
    return finish(seed, 32, "32_packaging_cost_integration", item, "multiple_choice", ["misconception_omitting_packaging_costs_from_unit_product_cost"])


def b33_transport_cost_allocation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    taxi_fare = r.choice([40, 50, 60])  # Return trip
    cargo_sacks = r.choice([4, 5, 6])
    cost_per_sack = taxi_fare // cargo_sacks

    q = (
        f"{name} takes a minibus taxi to the municipal fresh produce market, paying a return passenger and luggage fare "
        f"of {rand_fmt(taxi_fare)} to transport {cargo_sacks} bulk sacks of vegetables back to the stall. "
        f"Calculate the transport cost that must be allocated to each individual bulk sack."
    )
    c = f"{rand_fmt(cost_per_sack)} per sack"
    d = [
        f"{rand_fmt(taxi_fare)} per sack",
        f"{rand_fmt(cost_per_sack + 5)} per sack",
        f"R0 per sack (taxi fares are personal expenses)",
    ]
    exp = (
        f"Transport Allocation Calculation:\n"
        f"Transport Cost per Sack = Total Taxi Fare ({rand_fmt(taxi_fare)}) / Sacks Transported ({cargo_sacks}) = {rand_fmt(cost_per_sack)} per sack.\n"
        f"Under GAAP matching, carriage on purchases (transport) is added directly to cost of stock."
    )
    hint = "Divide total taxi fare by the number of sacks transported."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Transport"))
    return finish(seed, 33, "33_transport_cost_allocation", item, "single_choice", ["misconception_treating_stock_transport_as_personal_living_expense"])


def b34_competitive_local_market_pricing(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)
    supermarket_price = 15
    vendor_cost = 8
    target_price = r.choice([12, 13])

    q = (
        f"A nearby chain supermarket in {location} sells 1 kg bags of carrots for {rand_fmt(supermarket_price)}. "
        f"{name}'s cost to purchase and package a 1 kg bag is {rand_fmt(vendor_cost)}. "
        f"If {name} prices the bag at {rand_fmt(target_price)}, explain the competitive pricing rationale."
    )
    c = f"Pricing at {rand_fmt(target_price)} undercuts the supermarket by {rand_fmt(supermarket_price - target_price)} while still securing a healthy profit margin of {rand_fmt(target_price - vendor_cost)} per bag, attracting price-sensitive commuter pedestrians."
    d = [
        f"Pricing at {rand_fmt(target_price)} is an illegal trade breach that leads to immediate arrest.",
        f"Pricing at {rand_fmt(target_price)} causes a financial loss of {rand_fmt(vendor_cost)} per bag.",
        f"Supermarkets and street stalls are required by law to charge identical prices.",
    ]
    exp = (
        f"Informal Pricing Strategy:\n"
        f"Street vendors leverage convenience and lean overheads to undercut supermarket prices while remaining profitable: "
        f"Selling Price ({rand_fmt(target_price)}) - Cost ({rand_fmt(vendor_cost)}) = Profit of {rand_fmt(target_price - vendor_cost)} per bag ({pct_fmt(((target_price - vendor_cost) / vendor_cost) * 100)} mark-up)."
    )
    hint = "Street vendors price below formal supermarkets while maintaining a profitable margin."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, 80, 10, target_price, (target_price - vendor_cost) * 10))
    return finish(seed, 34, "34_competitive_local_market_pricing", item, "multiple_choice", ["misconception_assuming_street_vendors_must_match_supermarket_prices"])


def b35_clearance_pricing_wilted_produce(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    cost_per_pkt = 10
    normal_price = 16
    clearance_price = 7
    units_left = r.choice([8, 10, 12])
    salvage_cash = units_left * clearance_price

    q = (
        f"At 17:00, {name} has {units_left} packets of ripe bananas remaining (cost price was {rand_fmt(cost_per_pkt)} each; normal price {rand_fmt(normal_price)}). "
        f"By tomorrow morning, the bananas will turn black and be unsellable. "
        f"{name} sells all {units_left} packets at a clearance discount price of {rand_fmt(clearance_price)} each. "
        f"Evaluate the financial wisdom of selling below cost price."
    )
    c = f"It is financially sound: recovering {rand_fmt(salvage_cash)} cash salvage value is far superior to letting the bananas spoil overnight, which would result in a total loss of {rand_fmt(units_left * cost_per_pkt)}."
    d = [
        f"It is catastrophic: selling below cost price is legally prohibited under South African GAAP.",
        f"It is foolish: {name} should hold the bananas until next week to demand {rand_fmt(normal_price)}.",
        f"It has zero effect because fresh bananas never lose their commercial value.",
    ]
    exp = (
        f"Salvage / Cash Recovery Logic:\n"
        f"Selling at {rand_fmt(clearance_price)} generates {rand_fmt(salvage_cash)} immediate cash to reinvest in tomorrow's market stock. "
        f"Refusing to discount would leave the vendor with rotten fruit worth R0 and a {rand_fmt(units_left * cost_per_pkt)} dead loss."
    )
    hint = "Recovering some cash is better than throwing away completely rotten stock."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 35, "35_clearance_pricing_wilted_produce", item, "multiple_choice", ["misconception_preferring_total_spoilage_over_discount_clearance"])


def b36_bundle_pricing_multi_buy_incentives(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    single_price = 4
    bundle_qty = 3
    bundle_price = 10
    unit_cost = 2

    q = (
        f"{name} sells sweet oranges individually at {rand_fmt(single_price)} each, or in a multi-buy bundle of {bundle_qty} for {rand_fmt(bundle_price)}. "
        f"The wholesale cost to {name} is {rand_fmt(unit_cost)} per orange. "
        f"Calculate the profit earned on a bundle of {bundle_qty} oranges and explain why bundle pricing accelerates daily stock turnover."
    )
    bundle_cost = bundle_qty * unit_cost
    bundle_profit = bundle_price - bundle_cost

    c = f"Bundle Profit = {rand_fmt(bundle_profit)}; it provides a perceived saving to customers (R10 vs R12), stimulating higher sales volume and faster inventory turnover."
    d = [
        f"Bundle Profit = {rand_fmt(bundle_profit + 5)}; bundles are exempt from purchase costs.",
        f"Bundle Profit = R0; discounts always eliminate all profit.",
        f"Bundle Profit = {rand_fmt(bundle_price)}; oranges cost nothing wholesale.",
    ]
    exp = (
        f"Multi-Buy Bundle Economics:\n"
        f"Cost for {bundle_qty} oranges = {bundle_qty} x {rand_fmt(unit_cost)} = {rand_fmt(bundle_cost)}.\n"
        f"Bundle Revenue = {rand_fmt(bundle_price)}.\n"
        f"Profit on Bundle = {rand_fmt(bundle_price)} - {rand_fmt(bundle_cost)} = {rand_fmt(bundle_profit)}.\n"
        f"Even though unit margin drops slightly, higher volume clears stock quickly before it spoils."
    )
    hint = "Bundle revenue minus total cost of items in bundle = bundle profit."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, 60, 30, 4, 60))
    return finish(seed, 36, "36_bundle_pricing_multi_buy_incentives", item, "multiple_choice", ["misconception_assuming_volume_discounts_eliminate_profit"])


def b37_percentage_profit_markup_on_cost(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    cost_price = r.choice([10, 20, 25, 40])
    selling_price = int(cost_price * r.choice([1.25, 1.50, 1.60, 1.75]))
    profit = selling_price - cost_price
    markup_pct = (profit / cost_price) * 100

    q = (
        f"{name} buys packets of roasted groundnuts for {rand_fmt(cost_price)} and sells them for {rand_fmt(selling_price)}. "
        f"Calculate the percentage mark-up on cost achieved."
    )
    c = pct_fmt(markup_pct)
    d = [
        pct_fmt(round((profit / selling_price) * 100, 1)),
        pct_fmt(markup_pct + 15),
        pct_fmt(markup_pct - 10),
    ]
    exp = (
        f"Percentage Mark-up on Cost:\n"
        f"Profit = Selling Price ({rand_fmt(selling_price)}) - Cost ({rand_fmt(cost_price)}) = {rand_fmt(profit)}.\n"
        f"Mark-up % = (Profit / Cost Price) x 100 = ({rand_fmt(profit)} / {rand_fmt(cost_price)}) x 100 = {pct_fmt(markup_pct)}."
    )
    hint = "Mark-up % = (Profit / Cost Price) x 100."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, cost_price * 10, 10, selling_price, profit * 10))
    return finish(seed, 37, "37_percentage_profit_markup_on_cost", item, "single_choice", ["misconception_calculating_markup_on_selling_price_instead_of_cost"])


def b38_gross_profit_margin_on_sales_revenue(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    cost = 30
    sp = 50
    profit = sp - cost
    margin_pct = (profit / sp) * 100

    q = (
        f"At {name}'s clothing stall, a pair of knitted baby booties sells for {rand_fmt(sp)} (cost was {rand_fmt(cost)}). "
        f"Calculate the Gross Profit Margin percentage on sales revenue."
    )
    c = pct_fmt(margin_pct)
    d = [
        pct_fmt(round((profit / cost) * 100, 1)),
        pct_fmt(margin_pct + 10),
        pct_fmt(100.0 - margin_pct),
    ]
    exp = (
        f"Gross Profit Margin on Sales:\n"
        f"Gross Profit = Selling Price ({rand_fmt(sp)}) - Cost ({rand_fmt(cost)}) = {rand_fmt(profit)}.\n"
        f"Margin % = (Gross Profit / Selling Price) x 100 = ({rand_fmt(profit)} / {rand_fmt(sp)}) x 100 = {pct_fmt(margin_pct)}."
    )
    hint = "Gross margin % = (Gross Profit / Selling Price) x 100."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, cost * 10, 10, sp, profit * 10))
    return finish(seed, 38, "38_gross_profit_margin_on_sales_revenue", item, "single_choice", ["misconception_confusing_gross_margin_with_markup"])


def b39_break_even_volume_informal_vendor(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    daily_fixed = r.choice([60, 75, 90])  # taxi fare + permit fee
    sp_pkt = 10
    vc_pkt = 5
    cm_pkt = sp_pkt - vc_pkt
    bep_pkts = daily_fixed // cm_pkt

    q = (
        f"{name}'s daily fixed operating costs (taxi fare and municipal permit) total {rand_fmt(daily_fixed)}. "
        f"Each packet of fruit sells for {rand_fmt(sp_pkt)} and has a variable stock/packaging cost of {rand_fmt(vc_pkt)}. "
        f"Calculate the minimum number of packets {name} must sell each day to break even."
    )
    c = f"{bep_pkts} packets"
    d = [
        f"{daily_fixed // sp_pkt} packets",
        f"{bep_pkts + 5} packets",
        f"{daily_fixed} packets",
    ]
    exp = (
        f"Informal Break-Even Calculation:\n"
        f"Contribution per packet = Selling Price ({rand_fmt(sp_pkt)}) - Variable Cost ({rand_fmt(vc_pkt)}) = {rand_fmt(cm_pkt)}.\n"
        f"Break-Even Volume = Daily Fixed Overheads ({rand_fmt(daily_fixed)}) / Contribution per packet ({rand_fmt(cm_pkt)}) = {bep_pkts} packets.\n"
        f"The first {bep_pkts} packets sold cover fixed costs; every packet sold thereafter generates net profit."
    )
    hint = "Break-even packets = Daily fixed overheads / Contribution margin per packet."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, daily_fixed, bep_pkts, sp_pkt, 0))
    return finish(seed, 39, "39_break_even_volume_informal_vendor", item, "single_choice", ["misconception_dividing_fixed_costs_by_selling_price_for_break_even"])


def b40_municipal_bylaws_and_confiscation_risks(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"In operating a roadside stall in {location}, why is obtaining an official municipal informal trading permit "
        f"vital for the financial protection of {name}'s business?"
    )
    c = "It allocates a designated legal trading bay and protects the vendor from having their inventory stock confiscated or being fined by municipal law enforcement officers."
    d = [
        f"It guarantees that the municipality will pay all of {name}'s supplier invoices.",
        "It entitles the vendor to free electricity and air-conditioning from the city council.",
        "It exempts the business from following food safety standards.",
    ]
    exp = (
        f"Municipal informal trading bylaws regulate pavement trading. Trading without a valid permit risks goods confiscation by municipal police, "
        f"which can result in the instantaneous loss of 100% of the vendor's working capital."
    )
    hint = "A trading permit secures a legal stall bay and prevents fines or stock confiscation."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Street Stall"))
    return finish(seed, 40, "40_municipal_bylaws_and_confiscation_risks", item, "multiple_choice", ["misconception_ignoring_regulatory_risks_in_informal_trade"])


def b41_contrasting_informal_and_formal_accounting(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"Contrast the fundamental principles of Informal Bookkeeping with Formal Accounting for {biz_type}."
    )
    c = "Informal Bookkeeping uses single-entry cash-basis recording in notebooks for immediate cash tracking; Formal Accounting uses double-entry accrual-basis recording with ledger accounts, trial balances, and standardized GAAP financial statements."
    d = [
        "Informal Bookkeeping uses computerized cloud accounting software; Formal Accounting is strictly handwritten on cardboard.",
        "Informal Bookkeeping is strictly regulated by IFRS for SMEs; Formal Accounting follows no standardized GAAP rules.",
        "Both Informal Bookkeeping and Formal Accounting use identical General Ledgers and full double-entry debits and credits.",
    ]
    exp = (
        f"Key Structural Contrasts:\n"
        f"- Informal Bookkeeping: Single entry (Cash in / Cash out), cash basis, unstandardized notebooks, internal survival focus.\n"
        f"- Formal Accounting: Double entry (Debits = Credits), accrual basis (matching), standardized GAAP/IFRS statements, external audit trail."
    )
    hint = "Informal is single-entry cash basis; formal is double-entry accrual basis under GAAP."
    table = {
        "headers": ["Feature", "Informal Bookkeeping", "Formal Accounting"],
        "rows": [
            [{"value": "Recording Method", "type": "given"}, {"value": "Single-entry cash record", "type": "required"}, {"value": "Double-entry debit & credit", "type": "required"}],
            [{"value": "Accounting Timing", "type": "given"}, {"value": "Cash basis (when cash moves)", "type": "required"}, {"value": "Accrual basis (when incurred)", "type": "required"}],
            [{"value": "Governing Rules", "type": "given"}, {"value": "Flexible trader convention", "type": "required"}, {"value": "Strict GAAP / IFRS standards", "type": "required"}],
            [{"value": "Primary Output", "type": "given"}, {"value": "Daily till summary & ibhuku", "type": "required"}, {"value": "Income Statement & Balance Sheet", "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Notebook"), table)
    return finish(seed, 41, "41_contrasting_informal_and_formal_accounting", item, "tabular_calculation", ["misconception_confusing_single_entry_with_double_entry"])


def b42_importance_of_consistency_and_policies(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)

    q = (
        f"Even in an informal single-entry notebook, why is it essential that {name} consistently records transactions "
        f"every single day without skipping days?"
    )
    c = "Consistency ensures that cash receipts and outlays are completely accounted for, prevents forgotten credit debts ('tick'), and provides reliable figures to assess whether the stall is truly profitable."
    d = [
        "Because missing one day triggers an automatic criminal prosecution by the High Court.",
        "Because commercial banks cancel bank notes if they are not recorded within 24 hours.",
        "Because notebook entries automatically generate electronic tax refunds from SARS.",
    ]
    exp = (
        f"The Consistency Principle in informal trade ensures reliable memory: \n"
        f"Skipping record-keeping leads to unrecorded cash leakage, forgotten customer debts in 'ibhuku', "
        f"and inability to detect stock theft, resulting in sudden cash deficits."
    )
    hint = "Daily consistent recording prevents cash leakage, forgotten debts, and undetected theft."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Daily"))
    return finish(seed, 42, "42_importance_of_consistency_and_policies", item, "multiple_choice", ["misconception_assuming_intermittent_bookkeeping_is_adequate"])


def b43_opening_formal_sme_bank_account(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"{name} decides to open a dedicated SME commercial business bank account. "
        f"What major operational advantages does formal banking offer compared to storing cash in a tin at home?"
    )
    c = "Eliminates household cash theft risks, generates verifiable bank statements showing commercial turnover, and enables electronic payments to suppliers via EFT without carrying dangerous cash."
    d = [
        f"Guarantees that the commercial bank will double {name}'s money every month.",
        "Exempts the business from all municipal health and safety bylaws.",
        "Provides free airline travel for the trader's family.",
    ]
    exp = (
        f"Transitioning to a formal SME bank account provides physical safety against burglaries, "
        f"produces official bank statements reflecting trading volume, and opens access to card-payment facilities."
    )
    hint = "Bank accounts eliminate home cash theft, provide proof of turnover, and allow EFT payments."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Banking & SME"))
    return finish(seed, 43, "43_opening_formal_sme_bank_account", item, "multiple_choice", ["misconception_fearing_bank_accounts_due_to_unsubstantiated_myths"])


def b44_benefits_of_formal_record_keeping(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"{name} wishes to apply for a small business development grant from SEDA (Small Enterprise Development Agency) "
        f"and a micro-loan from SEFA (Small Enterprise Finance Agency). "
        f"Why is formal record-keeping mandatory to access these development funds?"
    )
    c = "Lending institutions and government agencies require documented evidence of historical turnover, profitability, and cash flow to verify business viability and evaluate loan repayment capability."
    d = [
        "Government agencies only give grants to informal traders who have no written records.",
        "SEDA requires all applicants to hand over 100% of their daily stock to the state.",
        "Grants are awarded exclusively through lucky lottery draws regardless of records.",
    ]
    exp = (
        f"Formal financial records demonstrate creditworthiness. Without structured accounting records or bank statements, "
        f"development finance institutions cannot verify if the business is a genuine ongoing enterprise capable of servicing debt."
    )
    hint = "Development agencies require written financial records to prove business viability and loan repayment ability."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Banking & SME"))
    return finish(seed, 44, "44_benefits_of_formal_record_keeping", item, "multiple_choice", ["misconception_believing_grants_are_available_without_financial_records"])


def b45_transitioning_to_subsidiary_journals_and_ledger(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"As {name}'s {biz_type} expands to employ two assistants and sell R15 000 of goods monthly, "
        f"explain the progression from a single-entry notebook to formal subsidiary journals (CRJ & CPJ) and the General Ledger."
    )
    c = "Cash receipts are grouped into a Cash Receipts Journal (CRJ) with analysis columns (Sales, Sundry), payments into a Cash Payments Journal (CPJ), and monthly totals are posted to double-entry General Ledger accounts to compile a Trial Balance."
    d = [
        "The single-entry notebook is destroyed and replaced exclusively with unrecorded oral agreements with customers and suppliers.",
        "The micro-enterprise switches immediately to multinational foreign currency trading on the Johannesburg Stock Exchange.",
        "The expanding business stops accepting South African Rand cash and conducts all future transactions solely by livestock barter.",
    ]
    exp = (
        f"Accounting Progression Trajectory:\n"
        f"Stage 1: Informal single-entry cash notes -> \n"
        f"Stage 2: Standard subsidiary journals (CRJ for cash sales takings, CPJ for stock purchases and expenses) -> \n"
        f"Stage 3: General Ledger double-entry posting (Debits = Credits) -> \n"
        f"Stage 4: Trial Balance and formal Financial Statements."
    )
    hint = "Progress from single-entry to CRJ and CPJ, then post to General Ledger accounts."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Formal GAAP"))
    return finish(seed, 45, "45_transitioning_to_subsidiary_journals_and_ledger", item, "multiple_choice", ["misconception_jumping_to_complex_systems_without_subsidiary_journals"])


def b46_tax_compliance_turnover_tax_micro_business(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    annual_turnover = r.choice([200000, 250000, 300000])

    q = (
        f"South Africa's SARS tax framework includes a simplified 'Turnover Tax' system for micro-businesses "
        f"with annual turnover under R1 million. Explain the advantage of Turnover Tax for a developing informal trader."
    )
    c = "It replaces complex income tax, provisional tax, capital gains tax, and VAT calculations with a single, low-rate tax calculated directly on gross turnover, eliminating the need for expensive bookkeeping audits."
    d = [
        "It forces all micro-traders to pay 45% of their daily sales directly to municipal police.",
        "It gives the trader free access to gold bullion reserves at the Reserve Bank.",
        "It exempts all customers from paying for goods in cash.",
    ]
    exp = (
        f"SARS Turnover Tax is tailored to micro-enterprises (turnover < R1 million). \n"
        f"The first R335 000 of annual turnover is taxed at 0% (tax-free threshold), and modest tax rates apply thereafter, "
        f"drastically lowering administrative compliance barriers for formalizing township entrepreneurs."
    )
    hint = "Turnover tax simplifies tax compliance with a single low rate on turnover and zero tax on the first tier."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Formal GAAP"))
    return finish(seed, 46, "46_tax_compliance_turnover_tax_micro_business", item, "multiple_choice", ["misconception_assuming_all_businesses_face_complex_corporate_taxation"])


def b47_unemployment_insurance_fund_and_worker_rights(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    worker_wage = r.choice([3000, 3500, 4000])
    uif_contrib = int(worker_wage * 0.01)  # 1% employee + 1% employer

    q = (
        f"{name} hires a full-time assistant working more than 24 hours per month for a monthly wage of {rand_fmt(worker_wage)}. "
        f"What statutory obligation does South African labour law impose regarding the Unemployment Insurance Fund (UIF)?"
    )
    c = f"{name} must register the worker for UIF and contribute 2% of the wage monthly (1% deducted from employee [{rand_fmt(uif_contrib)}] + 1% paid by employer [{rand_fmt(uif_contrib)}])."
    d = [
        f"{name} must pay 50% of monthly sales to the Department of Labour.",
        f"Informal employers are legally banned from ever paying wages to workers.",
        f"The worker must pay R1 000 per month directly to the commercial bank.",
    ]
    exp = (
        f"UIF Compliance Standard:\n"
        f"Any employee working > 24 hours per month must be registered for UIF. \n"
        f"1% is deducted from the worker's salary ({rand_fmt(uif_contrib)}) and matched by 1% from the employer ({rand_fmt(uif_contrib)}), "
        f"providing the worker with safety-net insurance against unemployment, illness, or maternity."
    )
    hint = "1% from the worker plus 1% from the employer = 2% total UIF contribution."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Formal GAAP"))
    return finish(seed, 47, "47_unemployment_insurance_fund_and_worker_rights", item, "multiple_choice", ["misconception_assuming_informal_workers_have_no_uif_entitlement"])


def b48_consumer_protection_act_basic_standards(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"Under South Africa's Consumer Protection Act (CPA), what fundamental legal obligation applies "
        f"to {name} when selling food and household goods at a {biz_type}?"
    )
    c = "Consumers have the right to receive safe, unexpired, non-defective goods of acceptable quality that are fit for human consumption, and deceptive counterfeit goods are strictly prohibited."
    d = [
        "Traders have the right to sell expired toxic food if they offer a 50% discount.",
        "Consumers have no legal rights whatsoever when buying from informal traders.",
        "Traders are required to give all merchandise away for free on Fridays.",
    ]
    exp = (
        f"The Consumer Protection Act applies across all economic sectors. \n"
        f"Street vendors and spaza shops must ensure perishable food is safe, unexpired, and properly stored. "
        f"Selling rotten or counterfeit items breaches consumer rights and risks legal penalties."
    )
    hint = "Goods must be safe, unexpired, and fit for human consumption."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Formal GAAP"))
    return finish(seed, 48, "48_consumer_protection_act_basic_standards", item, "multiple_choice", ["misconception_believing_informal_traders_are_exempt_from_consumer_protection"])


def b49_value_chain_integration_township_economy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"How does the {biz_type} run by {name} in {location} serve as a vital economic link "
        f"in the South African national supply chain?"
    )
    c = "It serves as the vital 'last-mile' distribution link connecting commercial agricultural farmers and formal wholesale manufacturers directly with millions of township and rural consumers."
    d = [
        "It acts as an isolated economic island that has zero connection with formal agriculture or industry.",
        "It replaces the South African Reserve Bank by minting gold coins.",
        "It manufactures Boeing aircraft parts in backyard sheds.",
    ]
    exp = (
        f"Informal traders are essential value chain partners. Commercial farmers sell bulk produce to municipal fresh markets; "
        f"informal traders buy this produce and distribute it in convenient, affordable micro-quantities directly to township commuters "
        f"at train stations and taxi ranks, driving billions of Rands in economic activity."
    )
    hint = "Informal traders provide 'last-mile' distribution connecting formal producers with township consumers."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Wholesale Stocking"))
    return finish(seed, 49, "49_value_chain_integration_township_economy", item, "multiple_choice", ["misconception_viewing_informal_trade_as_disconnected_from_formal_economy"])


def b50_comprehensive_informal_bookkeeping_master_case(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    start_float = 200
    bulk_cost = r.choice([240, 280, 320])  # 2 bulk sacks of potatoes
    taxi_fare = 45
    bags_cost = 25
    daily_permit = 15

    tot_expenses = bulk_cost + taxi_fare + bags_cost + daily_permit
    packets_sold = 40
    pkt_price = 15
    tot_sales = packets_sold * pkt_price

    net_daily_profit = tot_sales - tot_expenses
    household_draw = 150
    cash_left_for_restock = (start_float + tot_sales) - (tot_expenses + household_draw)

    q = (
        f"Comprehensive Master Case for {name}'s {biz_type} in {location}:\n"
        f"- Morning cash float: {rand_fmt(start_float)}\n"
        f"- Wholesale stock purchases (2 bulk sacks): {rand_fmt(bulk_cost)}\n"
        f"- Minibus taxi fare: {rand_fmt(taxi_fare)}, Plastic bags: {rand_fmt(bags_cost)}, Trading permit: {rand_fmt(daily_permit)}\n"
        f"- Sales takings ({packets_sold} fractioned packets @ {rand_fmt(pkt_price)}): {rand_fmt(tot_sales)}\n"
        f"- Evening cash taken for household food drawings: {rand_fmt(household_draw)}\n\n"
        f"Calculate the Net Daily Profit earned and the final cash remaining in the till tin to purchase tomorrow's stock."
    )
    c = f"Net Daily Profit = {rand_fmt(net_daily_profit)}; Cash remaining for tomorrow's stock = {rand_fmt(cash_left_for_restock)}."
    d = [
        f"Net Daily Profit = {rand_fmt(tot_sales - bulk_cost)}; Cash remaining = {rand_fmt(cash_left_for_restock + 100)}.",
        f"Net Daily Profit = {rand_fmt(net_daily_profit - 50)}; Cash remaining = {rand_fmt(start_float)}.",
        f"Net Daily Profit = {rand_fmt(tot_sales)}; Cash remaining = {rand_fmt(tot_sales - household_draw)}.",
    ]
    exp = (
        f"Comprehensive Master Solution:\n"
        f"1. Total Operating & Stock Outlays = Stock ({rand_fmt(bulk_cost)}) + Taxi ({rand_fmt(taxi_fare)}) "
        f"+ Bags ({rand_fmt(bags_cost)}) + Permit ({rand_fmt(daily_permit)}) = {rand_fmt(tot_expenses)}.\n"
        f"2. Daily Net Profit = Sales Revenue ({rand_fmt(tot_sales)}) - Total Outlays ({rand_fmt(tot_expenses)}) = {rand_fmt(net_daily_profit)}.\n"
        f"3. Final Cash in Till = Opening Float ({rand_fmt(start_float)}) + Sales ({rand_fmt(tot_sales)}) "
        f"- Total Outlays ({rand_fmt(tot_expenses)}) - Household Drawings ({rand_fmt(household_draw)}) = {rand_fmt(cash_left_for_restock)} available for tomorrow's wholesale replenishment."
    )
    hint = "Net profit = Sales - (Stock + Operating expenses); Cash left = Opening float + Sales - Expenses - Drawings."
    table = {
        "headers": ["Trading Activity", "Cash Flow Calculation", "Amount"],
        "rows": [
            [{"value": "Opening Cash Float", "type": "given"}, {"value": "Float at 06:00", "type": "given"}, {"value": rand_fmt(start_float), "type": "given"}],
            [{"value": "Daily Sales Takings", "type": "given"}, {"value": f"{packets_sold} pkts x {rand_fmt(pkt_price)}", "type": "given"}, {"value": rand_fmt(tot_sales), "type": "given"}],
            [{"value": "Total Stock & Outlays", "type": "given"}, {"value": "Wholesale stock, taxi, bags & permit", "type": "given"}, {"value": rand_fmt(tot_expenses, bracket_negative=True), "type": "given"}],
            [{"value": "Daily Net Profit", "type": "required"}, {"value": f"{rand_fmt(tot_sales)} - {rand_fmt(tot_expenses)}", "type": "given"}, {"value": rand_fmt(net_daily_profit), "type": "required"}],
            [{"value": "Household Food Drawings", "type": "given"}, {"value": "Private family sustenance", "type": "given"}, {"value": rand_fmt(household_draw, bracket_negative=True), "type": "given"}],
            [{"value": "Final Cash for Tomorrow's Stock", "type": "required"}, {"value": "Remaining till cash", "type": "given"}, {"value": rand_fmt(cash_left_for_restock), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "daily", start_float, tot_sales, tot_expenses + household_draw, cash_left_for_restock), table)
    return finish(seed, 50, "50_comprehensive_informal_bookkeeping_master_case", item, "tabular_calculation", ["misconception_confusing_cash_in_till_with_net_profit", "misconception_omitting_household_drawings_from_cash_tally"])


BUILDERS_26_50: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "26_simple_stock_card_tally_sheet": b26_simple_stock_card_tally_sheet,
    "27_customer_credit_notebook_ibhuku": b27_customer_credit_notebook_ibhuku,
    "28_controlling_bad_debts_informal_credit": b28_controlling_bad_debts_informal_credit,
    "29_physical_security_over_cash": b29_physical_security_over_cash,
    "30_mobile_money_and_digital_payments": b30_mobile_money_and_digital_payments,
    "31_bulk_breaking_mathematical_calculation": b31_bulk_breaking_mathematical_calculation,
    "32_packaging_cost_integration": b32_packaging_cost_integration,
    "33_transport_cost_allocation": b33_transport_cost_allocation,
    "34_competitive_local_market_pricing": b34_competitive_local_market_pricing,
    "35_clearance_pricing_wilted_produce": b35_clearance_pricing_wilted_produce,
    "36_bundle_pricing_multi_buy_incentives": b36_bundle_pricing_multi_buy_incentives,
    "37_percentage_profit_markup_on_cost": b37_percentage_profit_markup_on_cost,
    "38_gross_profit_margin_on_sales_revenue": b38_gross_profit_margin_on_sales_revenue,
    "39_break_even_volume_informal_vendor": b39_break_even_volume_informal_vendor,
    "40_municipal_bylaws_and_confiscation_risks": b40_municipal_bylaws_and_confiscation_risks,
    "41_contrasting_informal_and_formal_accounting": b41_contrasting_informal_and_formal_accounting,
    "42_importance_of_consistency_and_policies": b42_importance_of_consistency_and_policies,
    "43_opening_formal_sme_bank_account": b43_opening_formal_sme_bank_account,
    "44_benefits_of_formal_record_keeping": b44_benefits_of_formal_record_keeping,
    "45_transitioning_to_subsidiary_journals_and_ledger": b45_transitioning_to_subsidiary_journals_and_ledger,
    "46_tax_compliance_turnover_tax_micro_business": b46_tax_compliance_turnover_tax_micro_business,
    "47_unemployment_insurance_fund_and_worker_rights": b47_unemployment_insurance_fund_and_worker_rights,
    "48_consumer_protection_act_basic_standards": b48_consumer_protection_act_basic_standards,
    "49_value_chain_integration_township_economy": b49_value_chain_integration_township_economy,
    "50_comprehensive_informal_bookkeeping_master_case": b50_comprehensive_informal_bookkeeping_master_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

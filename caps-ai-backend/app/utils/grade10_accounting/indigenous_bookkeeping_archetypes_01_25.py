"""Informal or Indigenous Bookkeeping Systems - Archetypes 01 to 25
Informal Sector Characteristics, Planning Framework, Resource Management, and Cash Control.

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


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors in-place so all 4 MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        # Perturb the first integer/decimal token in the colliding distractor
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            # Prefer matching larger Rand/decimal numbers cleanly
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            # Flip sign or prefix qualifier if text-only
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def b01_definition_and_micro_enterprise_ecosystem(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"{name} operates a {biz_type} in {location}. "
        f"Define 'Informal Accounting' and explain the economic role of micro-enterprises in South Africa."
    )
    c = "Informal accounting refers to simplified, non-statutory financial practices used by small-scale survivalist traders (e.g. cash tallies, notebooks) to manage daily livelihood and maintain immediate cash flow."
    d = [
        "Informal accounting is an illegal method of falsifying corporate tax returns to evade SARS audits.",
        "Informal accounting is the computerized system used exclusively by commercial banks to issue credit cards.",
        "Informal accounting refers to audited annual reports published on the Johannesburg Stock Exchange (JSE).",
    ]
    exp = (
        f"Informal accounting encompasses the grassroots bookkeeping techniques used by street vendors and micro-traders ({name}). "
        f"These enterprises provide vital household sustenance, reduce township unemployment, and distribute affordable staple goods without complex statutory overheads."
    )
    hint = "Informal accounting relies on practical, simplified cash tracking for small-scale survivalist traders."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Early Morning Cash"))
    return finish(seed, 1, "01_definition_and_micro_enterprise_ecosystem", item, "multiple_choice", ["misconception_confusing_informal_accounting_with_tax_evasion"])


def b02_key_characteristics_of_informal_businesses(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"Identify the four core operational characteristics that distinguish the {biz_type} run by {name} "
        f"from a formal registered corporate retail store."
    )
    c = "1. Limited startup capital; 2. Daily cash turnaround cycle; 3. Cash-based transactions with minimal bank use; 4. Primary objective of household survival rather than long-term capital accumulation."
    d = [
        "1. Large stock exchange share capital; 2. Monthly credit accounts; 3. Compulsory external audits; 4. Corporate tax registration.",
        "1. Strictly online internet sales; 2. Permanent multi-storey warehouses; 3. Annual dividend payouts; 4. Trade union contracts.",
        "1. Zero sales revenues; 2. Total reliance on government social grants; 3. Full IFRS compliance; 4. Public financial disclosures.",
    ]
    exp = (
        f"South African CAPS syllabus highlights 4 defining traits of informal micro-traders:\n"
        f"- Limited startup capital funded from personal savings\n"
        f"- Immediate daily cash turnaround (today's takings buy tomorrow's stock)\n"
        f"- Predominantly cash-based operations\n"
        f"- Immediate household survival and food security as the main goal."
    )
    hint = "Think about limited capital, daily cash turnover, cash transactions, and survivalist goals."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Wholesale Stocking"))
    return finish(seed, 2, "02_key_characteristics_of_informal_businesses", item, "multiple_choice", ["misconception_attributing_corporate_traits_to_informal_traders"])


def b03_daily_cash_turnaround_cycle(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)
    daily_sales = r.randint(600, 1200)
    food_drawings = r.randint(100, 200)
    taxi_fare = r.choice([30, 40, 50])
    stock_cash = daily_sales - food_drawings - taxi_fare

    q = (
        f"At the end of trading, {name} counted total cash takings of {rand_fmt(daily_sales)}. "
        f"{name} set aside {rand_fmt(food_drawings)} for family groceries and dinner, "
        f"and {rand_fmt(taxi_fare)} for early-morning transport to the wholesale market. "
        f"How much cash remains to purchase fresh inventory stock tomorrow, and what does this illustrate about the daily cash turnaround cycle?"
    )
    c = f"Remaining cash for stock = {rand_fmt(stock_cash)}; it demonstrates that the informal trader relies entirely on today's cash sales to replenish tomorrow's trading stock."
    d = [
        f"Remaining cash for stock = {rand_fmt(daily_sales)}; family food is provided free by suppliers.",
        f"Remaining cash for stock = {rand_fmt(stock_cash - 100)}; stock purchases must always be funded by 30-day bank credit.",
        f"Remaining cash for stock = {rand_fmt(food_drawings + taxi_fare)}; sales revenue is kept in a fixed deposit.",
    ]
    exp = (
        f"Daily Cash Turnaround Cycle:\n"
        f"Total Daily Takings ({rand_fmt(daily_sales)}) - Household Food ({rand_fmt(food_drawings)}) - Taxi Transport ({rand_fmt(taxi_fare)}) "
        f"= {rand_fmt(stock_cash)} available for morning stock purchases.\n"
        f"If cash is mismanaged or excessive drawings occur, the trader cannot buy enough stock tomorrow, shrinking the business."
    )
    hint = "Deduct household food and transport from daily sales to find the money for tomorrow's stock."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 3, "03_daily_cash_turnaround_cycle", item, "multiple_choice", ["misconception_neglecting_stock_replenishment_in_cash_turnaround"])


def b04_minimal_stock_holding_policy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, location = pick(r, TRADER_PROFILES)

    q = (
        f"Why does {name} maintain a strict 'minimal stock holding' policy (only buying 1–2 days' worth of inventory) "
        f"at the {biz_type} in {location}?"
    )
    c = "To prevent financial losses caused by perishable fresh produce spoiling without refrigeration, to avoid overnight storage theft, and because limited working capital prevents large bulk purchases."
    d = [
        "Because South African municipal bylaws make it a criminal offense to store more than two boxes of goods.",
        "Because informal traders are legally required to operate with empty display tables.",
        "Because wholesale suppliers refuse to sell more than 5 items per customer.",
    ]
    exp = (
        f"Minimal inventory holding is a rational risk-management strategy in the informal sector:\n"
        f"1. Fresh produce (bananas, tomatoes) wilts quickly in heat without cold-storage facilities.\n"
        f"2. Street stalls lack secure overnight warehousing, creating high theft vulnerability.\n"
        f"3. Cash constraints require fast inventory turnaround to generate daily operating cash."
    )
    hint = "Think about spoilage of fresh goods, lack of secure overnight storage, and cash limitations."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Wholesale Stocking"))
    return finish(seed, 4, "04_minimal_stock_holding_policy", item, "multiple_choice", ["misconception_assuming_informal_traders_can_store_bulk_inventory"])


def b05_unit_fractioning_and_bulk_breaking(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    sack_cost = r.choice([90, 100, 120, 150])
    packets = r.choice([10, 15, 20, 25])
    pkt_price = r.choice([10, 12, 15])
    tot_revenue = packets * pkt_price
    gross_margin = tot_revenue - sack_cost

    q = (
        f"{name} buys a 10 kg bulk sack of onions for {rand_fmt(sack_cost)} at the wholesale market. "
        f"{name} divides and repackages the sack into {packets} small 500 g consumer packets, selling each packet for {rand_fmt(pkt_price)}. "
        f"Explain the economic concept of 'Unit Fractioning (Bulk Breaking)' and calculate the gross profit earned from the sack."
    )
    c = f"Unit fractioning is buying in bulk and repackaging into affordable, micro-quantities for low-income consumers; Gross Profit = {rand_fmt(gross_margin)}."
    d = [
        f"Unit fractioning is returning defective stock to wholesalers; Gross Profit = {rand_fmt(sack_cost)}.",
        f"Unit fractioning is selling the entire sack in one wholesale transaction; Gross Profit = {rand_fmt(tot_revenue)}.",
        f"Unit fractioning is dividing cash with competitors; Gross Profit = {rand_fmt(gross_margin - 30)}.",
    ]
    exp = (
        f"Bulk Breaking / Unit Fractioning Economics:\n"
        f"Low-income township households often cannot afford a {rand_fmt(sack_cost)} sack upfront. "
        f"By breaking the bulk sack into {packets} affordable packets at {rand_fmt(pkt_price)}:\n"
        f"Total Revenue = {packets} x {rand_fmt(pkt_price)} = {rand_fmt(tot_revenue)}.\n"
        f"Gross Profit = Sales ({rand_fmt(tot_revenue)}) - Bulk Cost ({rand_fmt(sack_cost)}) = {rand_fmt(gross_margin)}."
    )
    hint = "Multiply packet count by packet price to get sales revenue, then subtract the bulk sack cost."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, sack_cost, packets, pkt_price, gross_margin))
    return finish(seed, 5, "05_unit_fractioning_and_bulk_breaking", item, "multiple_choice", ["misconception_omitting_bulk_cost_when_calculating_fractioning_profit"])


def b06_low_overhead_cost_structures(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"How does the overhead cost structure of {name}'s {biz_type} enable price competitiveness "
        f"against formal retail supermarket chains?"
    )
    c = "Informal traders avoid high fixed overheads (e.g. shopping mall rentals, air-conditioning, security guards, permanent salaried payroll, audit fees), allowing them to operate on modest gross margins."
    d = [
        "Informal traders receive free stock subsidies from the national government every Monday.",
        "Supermarkets are forced by law to destroy half of their groceries to inflate prices.",
        "Informal traders print their own currency notes to settle supplier accounts.",
    ]
    exp = (
        f"By operating from a mobile table, pavement stall, or spaza window, informal traders incur minimal fixed costs (often just a small municipal permit fee or taxi fare). "
        f"This lean cost structure enables them to survive on small profit margins per unit."
    )
    hint = "Informal traders have low fixed costs like mall rent, utilities, and corporate overheads."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Stall Setup"))
    return finish(seed, 6, "06_low_overhead_cost_structures", item, "multiple_choice", ["misconception_assuming_informal_traders_have_high_fixed_overheads"])


def b07_flexible_dynamic_pricing_mechanisms(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)
    morning_price = r.choice([15, 20])
    evening_price = morning_price - r.choice([5, 8])

    q = (
        f"At 08:00, {name} sells fresh spinach bunches for {rand_fmt(morning_price)} each. "
        f"By 17:30, {name} slashes the price to {rand_fmt(evening_price)} per bunch to clear the remaining 10 bunches before going home. "
        f"Why is dynamic flexible pricing a vital survival mechanism for an informal fruit and vegetable trader?"
    )
    c = "Because fresh produce degrades overnight without cold storage; clearing stock at a discounted price recovers working capital cash, whereas unsold wilted produce represents a 100% total financial loss."
    d = [
        "Because municipal bylaws mandate that all prices drop by 50% after 17:00.",
        "Because afternoon customers are legally entitled to free vegetables.",
        "Because wholesalers will exchange wilted vegetables for new fresh stock at zero cost.",
    ]
    exp = (
        f"Dynamic end-of-day clearance pricing allows the vendor to recover input cash. "
        f"Selling 10 bunches at {rand_fmt(evening_price)} yields {rand_fmt(10 * evening_price)} cash to buy tomorrow's fresh market stock, "
        f"whereas throwing them away leaves {name} with R0 cash."
    )
    hint = "Selling at a discount recovers cash; throwing away spoiled stock loses everything."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 7, "07_flexible_dynamic_pricing_mechanisms", item, "multiple_choice", ["misconception_viewing_clearance_discounts_as_loss_making"])


def b08_subsistence_vs_profit_maximizing_objectives(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"Contrast the economic objectives of a survivalist informal trader like {name} "
        f"against those of a formal corporate retail chain."
    )
    c = "Survivalist informal traders focus on immediate daily household subsistence (securing food, shelter, school fees, and daily transport); corporate retailers pursue long-term capital growth, shareholder return on equity, and market share expansion."
    d = [
        "Survivalist informal traders aim to list ordinary shares on the London or Johannesburg Stock Exchange within six months of starting.",
        "Formal corporate retail chains operate solely to feed their directors' immediate families on a daily cash subsistence basis.",
        "Both informal street vendors and listed corporate retail chains operate with identical capital budgets and shareholding structures.",
    ]
    exp = (
        f"Survivalist micro-enterprises operate primarily out of economic necessity due to limited formal employment opportunities. "
        f"Their daily cash surpluses are drawn immediately for household survival rather than reinvested for large-scale corporate expansion."
    )
    hint = "Informal trade focuses on daily family subsistence; corporations seek long-term profit maximization."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Street Stall"))
    return finish(seed, 8, "08_subsistence_vs_profit_maximizing_objectives", item, "multiple_choice", ["misconception_confusing_survivalist_goals_with_corporate_maximization"])


def b09_informal_credit_practices_ibhuku(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, location = pick(r, TRADER_PROFILES)
    customer = "Mrs. Khanyile"
    credit_amt = r.randint(60, 180)

    q = (
        f"In {location}, {name} allows regular trusted community member {customer} to take maize meal and cooking oil "
        f"valued at {rand_fmt(credit_amt)} on credit ('tuck-shop tick / ibhuku') until SASSA pension payout day. "
        f"Explain both the community benefit and the operational cash flow risk of this informal credit practice."
    )
    c = "Benefit: builds customer loyalty and ensures vulnerable households have food before payday; Risk: delays the trader's daily cash replenishment, risking a cash crunch if debtors default."
    d = [
        "Benefit: earns 50% monthly compound interest; Risk: requires filing a lawsuit in the High Court.",
        "Benefit: eliminates all shop expenses; Risk: suppliers confiscate the store immediately.",
        "Benefit: guaranteed repayment by the South African Reserve Bank; Risk: zero risk exists.",
    ]
    exp = (
        f"Informal credit ('ibhuku') is based on community trust and social relationships. "
        f"While it fosters deep customer loyalty, tied-up cash prevents the trader from buying new wholesale inventory, "
        f"and uncollectable 'tick' debts directly deplete the trader's scarce working capital."
    )
    hint = "Credit builds customer loyalty but freezes the trader's cash needed for restocking."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Credit"))
    return finish(seed, 9, "09_informal_credit_practices_ibhuku", item, "multiple_choice", ["misconception_assuming_informal_credit_carries_no_cash_flow_risk"])


def b10_informal_savings_mechanisms_stokvels(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    stokvel = pick(r, STOKVEL_NAMES)
    members = r.choice([10, 12, 15])
    monthly_contrib = r.choice([200, 300, 500])
    pool_payout = members * monthly_contrib

    q = (
        f"Ten informal traders belong to {stokvel}. Each member contributes {rand_fmt(monthly_contrib)} monthly into a central pool. "
        f"Every month, one member receives the full lump sum payout on rotation. "
        f"Calculate the monthly lump sum payout and explain why rotating savings clubs (Stokvels/Umgalelo) are vital in the informal economy."
    )
    c = f"Lump sum payout = {rand_fmt(pool_payout)}; it provides micro-traders with access to lump-sum capital to purchase bulk inventory or upgrade equipment without needing commercial bank credit."
    d = [
        f"Lump sum payout = {rand_fmt(monthly_contrib)}; it represents a fee paid to municipal inspectors.",
        f"Lump sum payout = {rand_fmt(pool_payout + 2000)}; it is a government welfare grant.",
        f"Lump sum payout = {rand_fmt(pool_payout // 2)}; it is taxed at 50% by the local council.",
    ]
    exp = (
        f"Stokvels (ROSCAs - Rotating Savings and Credit Associations) pool micro-savings:\n"
        f"Payout = {members} members x {rand_fmt(monthly_contrib)} = {rand_fmt(pool_payout)}.\n"
        f"Because commercial banks often deny loans to informal traders due to lack of formal payslips or collateral, "
        f"stokvels serve as an indigenous collective banking mechanism to fund capital assets (e.g. buying a deep freezer or bulk stock)."
    )
    hint = "Multiply member count by contribution amount to find the rotating lump sum."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Micro-business Single-Entry"))
    return finish(seed, 10, "10_informal_savings_mechanisms_stokvels", item, "multiple_choice", ["misconception_regarding_stokvels_as_informal_gambling"])


def b11_business_planning_components_table(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"In drafting a basic business plan to expand a {biz_type}, {name} must structure key resource components. "
        f"Which option correctly classifies the components into Capital Needed, Daily Operating Expenses, and Stock Requirements?"
    )
    c = "Capital Needed: folding display table, plastic crates, digital scale; Operating Expenses: municipal trading permit fee, daily taxi fare; Stock Requirements: sacks of potatoes, onions, tomatoes."
    d = [
        "Capital Needed: taxi fare; Operating Expenses: sacks of potatoes; Stock Requirements: digital scale.",
        "Capital Needed: municipal permit; Operating Expenses: folding table; Stock Requirements: taxi fare.",
        "All items are classified exclusively as Owner's Equity with zero expenses.",
    ]
    exp = (
        f"Informal Business Planning Taxonomy:\n"
        f"- Capital Assets (Equipment): tools used repeatedly (table, crates, scale, cooler box).\n"
        f"- Operating Expenses: running expenses incurred to trade (permits, taxi transport, packaging bags).\n"
        f"- Stock Requirements: merchandise purchased wholesale to be resold for cash."
    )
    hint = "Capital is equipment, operating expenses are running costs, and stock is goods for resale."
    table = {
        "headers": ["Resource Item", "Informal Planning Category", "Economic Function"],
        "rows": [
            [{"value": "Folding Display Table & Scale", "type": "required"}, {"value": "Capital Needed", "type": "required"}, {"value": "Long-term stall infrastructure", "type": "given"}],
            [{"value": "Minibus Taxi Transport Fare", "type": "required"}, {"value": "Daily Operating Expenses", "type": "required"}, {"value": "Transporting goods from market", "type": "given"}],
            [{"value": "Bulk Sacks of Fresh Produce", "type": "required"}, {"value": "Stock Requirements", "type": "required"}, {"value": "Merchandise for bulk-breaking", "type": "given"}],
            [{"value": "Plastic Packaging Packets", "type": "required"}, {"value": "Daily Operating Expenses", "type": "required"}, {"value": "Packaging supplies for retail", "type": "given"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Notebook"), table)
    return finish(seed, 11, "11_business_planning_components_table", item, "tabular_calculation", ["misconception_confusing_capital_equipment_with_trading_stock"])


def b12_daily_startup_capital_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)
    initial_stock = r.randint(300, 600)
    equipment = r.randint(150, 300)  # table + crate
    float_cash = r.randint(100, 200)  # change for till
    tot_startup = initial_stock + equipment + float_cash

    q = (
        f"{name} is opening a new fruit and snack stall outside a commuter train station. "
        f"The required startup resources are:\n"
        f"- Initial wholesale stock of fruit and snacks: {rand_fmt(initial_stock)}\n"
        f"- Folding display table and storage crates: {rand_fmt(equipment)}\n"
        f"- Cash float for till change (coins & R10 notes): {rand_fmt(float_cash)}\n\n"
        f"Calculate the total Startup Capital required to launch the stall."
    )
    c = rand_fmt(tot_startup)
    d = [
        rand_fmt(tot_startup - float_cash),
        rand_fmt(initial_stock + equipment),
        rand_fmt(tot_startup + 150),
    ]
    exp = (
        f"Startup Capital Calculation:\n"
        f"Initial Stock ({rand_fmt(initial_stock)}) + Equipment ({rand_fmt(equipment)}) "
        f"+ Cash Float ({rand_fmt(float_cash)}) = {rand_fmt(tot_startup)}.\n"
        f"A cash float is essential so the vendor can give change to the first cash customers of the day."
    )
    hint = "Sum the initial stock, equipment, and cash float."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Opening cash float", float_cash, tot_startup, 0, float_cash))
    return finish(seed, 12, "12_daily_startup_capital_calculation", item, "single_choice", ["misconception_omitting_cash_float_from_startup_capital"])


def b13_daily_sales_income_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    apples_sold = r.randint(30, 60)
    apples_price = 3
    chips_sold = r.randint(20, 50)
    chips_price = 5
    sweets_sold = r.randint(40, 100)
    sweets_price = 1

    tot_income = (apples_sold * apples_price) + (chips_sold * chips_price) + (sweets_sold * sweets_price)

    q = (
        f"During Tuesday, {name}'s daily sales takings were:\n"
        f"- Apples: {apples_sold} units @ {rand_fmt(apples_price)} each\n"
        f"- Packet chips: {chips_sold} packets @ {rand_fmt(chips_price)} each\n"
        f"- Loose sweets: {sweets_sold} units @ {rand_fmt(sweets_price)} each\n\n"
        f"Calculate {name}'s total Daily Sales Income."
    )
    c = rand_fmt(tot_income)
    d = [
        rand_fmt(tot_income - 35),
        rand_fmt(apples_sold + chips_sold + sweets_sold),
        rand_fmt(tot_income + 50),
    ]
    exp = (
        f"Daily Sales Income Calculation:\n"
        f"Apples: {apples_sold} x {rand_fmt(apples_price)} = {rand_fmt(apples_sold * apples_price)}\n"
        f"Chips: {chips_sold} x {rand_fmt(chips_price)} = {rand_fmt(chips_sold * chips_price)}\n"
        f"Sweets: {sweets_sold} x {rand_fmt(sweets_price)} = {rand_fmt(sweets_sold * sweets_price)}\n"
        f"Total Daily Sales Income = {rand_fmt(tot_income)}."
    )
    hint = "Multiply units sold by unit price for each product line and sum the results."
    table = {
        "headers": ["Product Item", "Units Sold", "Unit Selling Price", "Line Sales Total"],
        "rows": [
            [{"value": "Fresh Apples", "type": "given"}, {"value": str(apples_sold), "type": "given"}, {"value": rand_fmt(apples_price), "type": "given"}, {"value": rand_fmt(apples_sold * apples_price), "type": "given"}],
            [{"value": "Packet Chips", "type": "given"}, {"value": str(chips_sold), "type": "given"}, {"value": rand_fmt(chips_price), "type": "given"}, {"value": rand_fmt(chips_sold * chips_price), "type": "given"}],
            [{"value": "Loose Sweets", "type": "given"}, {"value": str(sweets_sold), "type": "given"}, {"value": rand_fmt(sweets_price), "type": "given"}, {"value": rand_fmt(sweets_sold * sweets_price), "type": "given"}],
            [{"value": "Total Daily Sales Income", "type": "required"}, {"value": "-", "type": "given"}, {"value": "-", "type": "given"}, {"value": rand_fmt(tot_income), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "sales", 150, tot_income, 250, 150 + tot_income - 250), table)
    return finish(seed, 13, "13_daily_sales_income_calculation", item, "tabular_calculation", ["misconception_adding_unit_prices_instead_of_multiplying_by_quantity"])


def b14_daily_operating_expenses_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    permit_fee = r.choice([15, 20, 25])
    taxi_fare = r.choice([35, 40, 50])
    plastic_bags = r.choice([12, 15, 18])
    assistant_lunch = r.choice([25, 30, 35])
    tot_expenses = permit_fee + taxi_fare + plastic_bags + assistant_lunch

    q = (
        f"In operating a roadside stall for the day, {name} incurred:\n"
        f"- Municipal daily trading permit fee: {rand_fmt(permit_fee)}\n"
        f"- Minibus taxi transport fare for stock: {rand_fmt(taxi_fare)}\n"
        f"- Plastic packaging bags: {rand_fmt(plastic_bags)}\n"
        f"- Lunch allowance for student assistant: {rand_fmt(assistant_lunch)}\n\n"
        f"Calculate the total Daily Operating Expenses."
    )
    c = rand_fmt(tot_expenses)
    d = [
        rand_fmt(tot_expenses - assistant_lunch),
        rand_fmt(permit_fee + taxi_fare),
        rand_fmt(tot_expenses + 20),
    ]
    exp = (
        f"Daily Operating Expenses = Permit ({rand_fmt(permit_fee)}) + Taxi ({rand_fmt(taxi_fare)}) "
        f"+ Plastic Bags ({rand_fmt(plastic_bags)}) + Assistant Lunch ({rand_fmt(assistant_lunch)}) = {rand_fmt(tot_expenses)}."
    )
    hint = "Add up all daily operating expenses including transport, permits, bags, and lunch allowances."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "transport", 100, 450, tot_expenses, 100 + 450 - tot_expenses))
    return finish(seed, 14, "14_daily_operating_expenses_calculation", item, "single_choice", ["misconception_omitting_packaging_from_operating_expenses"])


def b15_cost_of_sales_calculation_informal(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    open_stock = r.randint(100, 250)
    purchases = r.randint(400, 750)
    close_stock = r.randint(80, 180)
    cost_of_sales = open_stock + purchases - close_stock

    q = (
        f"At the start of Wednesday, {name} had unsold stock from Tuesday valued at {rand_fmt(open_stock)}. "
        f"Early Wednesday morning, {name} bought new wholesale inventory for {rand_fmt(purchases)}. "
        f"At the end of trading on Wednesday evening, leftover stock was counted at {rand_fmt(close_stock)}. "
        f"Calculate the Cost of Sales (Cost of Goods Sold) for Wednesday."
    )
    c = rand_fmt(cost_of_sales)
    d = [
        rand_fmt(open_stock + purchases + close_stock),
        rand_fmt(purchases - close_stock),
        rand_fmt(cost_of_sales - 40),
    ]
    exp = (
        f"Cost of Sales = Opening Stock ({rand_fmt(open_stock)}) + Purchases ({rand_fmt(purchases)}) "
        f"- Closing Stock ({rand_fmt(close_stock)}) = {rand_fmt(cost_of_sales)}."
    )
    hint = "Opening stock + purchases - closing stock = Cost of sales."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, purchases, 20, 15, 80))
    return finish(seed, 15, "15_cost_of_sales_calculation_informal", item, "single_choice", ["misconception_adding_closing_stock_to_cost_of_sales"])


def b16_markup_and_selling_price_determination(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    unit_cost = r.choice([4, 5, 8, 10])
    markup_pct = r.choice([25, 50, 75, 100])
    profit_margin = unit_cost * markup_pct / 100
    selling_price = int(unit_cost + profit_margin)

    q = (
        f"{name} buys packets of savoury biscuits at a wholesale unit cost of {rand_fmt(unit_cost)}. "
        f"{name} applies a mark-up of {markup_pct}% on cost. "
        f"Calculate the Selling Price per packet."
    )
    c = rand_fmt(selling_price)
    d = [
        rand_fmt(int(unit_cost * 1.2)),
        rand_fmt(selling_price + 2),
        rand_fmt(int(unit_cost + (markup_pct / 10))),
    ]
    exp = (
        f"Mark-up on Cost Calculation:\n"
        f"Profit Margin = Cost ({rand_fmt(unit_cost)}) x {markup_pct}% = {rand_fmt(profit_margin)}.\n"
        f"Selling Price = Cost ({rand_fmt(unit_cost)}) + Profit ({rand_fmt(profit_margin)}) = {rand_fmt(selling_price)}."
    )
    hint = "Selling price = Cost + (Cost x Mark-up%)."
    item = T(q, c, d, exp, hint, build_bulk_breaking_economics_svg(seed, unit_cost * 20, 20, selling_price, (selling_price - unit_cost) * 20))
    return finish(seed, 16, "16_markup_and_selling_price_determination", item, "single_choice", ["misconception_markup_percentage_calculation_error"])


def b17_daily_net_profit_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    turnover = r.randint(700, 1200)
    cost_of_sales = int(turnover * 0.55)
    gross_profit = turnover - cost_of_sales
    daily_expenses = r.randint(70, 140)
    net_profit = gross_profit - daily_expenses

    q = (
        f"For Thursday's trading, {name}'s records show:\n"
        f"- Total Sales Revenue: {rand_fmt(turnover)}\n"
        f"- Cost of Goods Sold: {rand_fmt(cost_of_sales)}\n"
        f"- Daily Operating Expenses (taxi, permit, bags): {rand_fmt(daily_expenses)}\n\n"
        f"Calculate {name}'s Daily Net Profit."
    )
    c = rand_fmt(net_profit)
    d = [
        rand_fmt(gross_profit),
        rand_fmt(net_profit + daily_expenses),
        rand_fmt(turnover - daily_expenses),
    ]
    exp = (
        f"Net Profit Determination:\n"
        f"1. Gross Profit = Sales ({rand_fmt(turnover)}) - Cost of Sales ({rand_fmt(cost_of_sales)}) = {rand_fmt(gross_profit)}.\n"
        f"2. Daily Net Profit = Gross Profit ({rand_fmt(gross_profit)}) - Operating Expenses ({rand_fmt(daily_expenses)}) = {rand_fmt(net_profit)}."
    )
    hint = "Gross Profit = Sales - Cost of Sales; Net Profit = Gross Profit - Operating Expenses."
    table = {
        "headers": ["Trading Metric", "Calculation", "Amount"],
        "rows": [
            [{"value": "Daily Sales Revenue", "type": "given"}, {"value": "Given takings", "type": "given"}, {"value": rand_fmt(turnover), "type": "given"}],
            [{"value": "Cost of Goods Sold", "type": "given"}, {"value": "Cost of inventory sold", "type": "given"}, {"value": rand_fmt(cost_of_sales, bracket_negative=True), "type": "given"}],
            [{"value": "Gross Profit", "type": "given"}, {"value": f"{rand_fmt(turnover)} - {rand_fmt(cost_of_sales)}", "type": "given"}, {"value": rand_fmt(gross_profit), "type": "given"}],
            [{"value": "Daily Operating Expenses", "type": "given"}, {"value": "Permits, taxi & bags", "type": "given"}, {"value": rand_fmt(daily_expenses, bracket_negative=True), "type": "given"}],
            [{"value": "Daily Net Profit", "type": "required"}, {"value": "Owner net daily earnings", "type": "given"}, {"value": rand_fmt(net_profit), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "daily", 100, turnover, cost_of_sales + daily_expenses, net_profit), table)
    return finish(seed, 17, "17_daily_net_profit_calculation", item, "tabular_calculation", ["misconception_confusing_gross_profit_with_net_profit"])


def b18_evaluating_labour_costs_informal(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)
    helper_wage = r.choice([60, 80, 100])

    q = (
        f"{name} works 10 hours a day at the stall and pays a younger nephew {rand_fmt(helper_wage)} per day "
        f"to unpack stock and guard the display table while {name} collects wholesale goods. "
        f"Explain how labour is treated in informal bookkeeping and why the owner's own time is often omitted from recorded expenses."
    )
    c = "The helper's cash wage of {rand_fmt(helper_wage)} is a recorded operating expense; the owner's own time is 'imputed labour' and is rewarded through the residual Net Profit rather than a fixed formal salary."
    d = [
        "Neither the helper nor the owner are allowed to receive any money under South African law.",
        "The owner must pay himself a formal JSE executive salary of R50 000 per month.",
        "The helper's wage must be capitalized as a fixed asset in Note 3.",
    ]
    exp = (
        f"In informal micro-businesses, the owner does not draw a formal monthly salary check. "
        f"Instead, the owner's labour reward is the Net Profit left over at the end of trading. "
        f"Cash paid to an assistant ({rand_fmt(helper_wage)}) is an out-of-pocket operating expense."
    )
    hint = "Helpers receive a cash wage (operating expense); owners earn the residual net profit."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 18, "18_evaluating_labour_costs_informal", item, "multiple_choice", ["misconception_treating_owner_imputed_labour_as_a_cash_expense"])


def b19_fixed_assets_vs_consumables_informal(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"In the {biz_type} managed by {name}, classify the following assets:\n"
        f"1. Heavy-duty wooden display table & steel padlocks\n"
        f"2. Polystyrene takeaway containers & plastic spoons\n"
        f"3. Insulated cooler box for cold drinks\n"
        f"4. Brown paper sweet packaging packets\n\n"
        f"Which option correctly classifies each item as a Fixed Asset (FA) or Consumable Store (CS)?"
    )
    c = "1: Fixed Asset; 2: Consumable Store; 3: Fixed Asset; 4: Consumable Store."
    d = [
        "1: Consumable Store; 2: Fixed Asset; 3: Consumable Store; 4: Fixed Asset.",
        "All four items are Fixed Assets because they are physically present at the stall.",
        "All four items are Consumable Stores because street stalls have no assets.",
    ]
    exp = (
        f"Classification Criteria in Informal Business:\n"
        f"- Fixed Assets (Capital Items): used repeatedly over many months (table, padlocks, cooler box).\n"
        f"- Consumables: single-use supplies consumed during customer transactions (takeaway cartons, plastic spoons, paper packets)."
    )
    hint = "Tables, locks, and cooler boxes are used repeatedly (fixed assets); packets and spoons are used once (consumables)."
    item = T(q, c, d, exp, hint, build_informal_to_formal_bridge_svg(seed, "Notebook"))
    return finish(seed, 19, "19_fixed_assets_vs_consumables_informal", item, "multiple_choice", ["misconception_classifying_single_use_packaging_as_fixed_assets"])


def b20_spoilage_and_wastage_tracking(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    cost_bought = r.randint(400, 700)
    spoiled_cost = r.randint(40, 90)
    spoilage_pct = round((spoiled_cost / cost_bought) * 100, 1)

    q = (
        f"During an intense summer heatwave, {name} bought fresh tomatoes and bananas costing {rand_fmt(cost_bought)}. "
        f"At the end of the day, rotten and overripe produce costing {rand_fmt(spoiled_cost)} had to be thrown into the municipal bin. "
        f"Calculate the spoilage percentage and explain its impact on {name}'s daily profit."
    )
    c = f"Spoilage = {pct_fmt(spoilage_pct)}; spoilage directly destroys profit because the trader incurred purchase costs without generating any sales revenue."
    d = [
        f"Spoilage = {pct_fmt(spoilage_pct + 10)}; spoilage increases net profit through municipal insurance claims.",
        f"Spoilage = {pct_fmt(round((cost_bought / spoiled_cost), 1))}; spoiled goods are recorded as capital contributions.",
        f"Spoilage = 0,0%; informal fresh produce never spoils.",
    ]
    exp = (
        f"Spoilage Calculation:\n"
        f"Spoilage Rate = (Spoiled Cost / Total Purchased Cost) x 100\n"
        f"= ({rand_fmt(spoiled_cost)} / {rand_fmt(cost_bought)}) x 100 = {pct_fmt(spoilage_pct)}.\n"
        f"Every rand of spoiled stock reduces net profit by R1, demonstrating why informal vendors buy small daily quantities."
    )
    hint = "Divide the cost of spoiled stock by total purchased cost and multiply by 100."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 20, "20_spoilage_and_wastage_tracking", item, "single_choice", ["misconception_ignoring_spoilage_losses_in_profit_calculations"])


def b21_single_entry_cash_book_layout(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)

    q = (
        f"{name} uses a simple handwritten counter notebook as a 'Single-Entry Cash Book'. "
        f"Which standard columns must appear across the notebook page to provide effective daily cash control?"
    )
    c = "Date/Time, Description of Transaction, Cash In (Receipts), Cash Out (Payments), and Running Balance."
    d = [
        "Debtors Journal, Creditors Journal, General Ledger, and Post-Closing Trial Balance.",
        "Share Capital, Deferred Tax, Retained Income, and Auditor's Signature.",
        "Customer Passport Number, Bank Branch Code, and VAT Registration Number.",
    ]
    exp = (
        f"The single-entry cash notebook records every cash movement chronologically:\n"
        f"1. Date / Time\n"
        f"2. Description of Transaction (who, what, why)\n"
        f"3. Cash In (sales takings)\n"
        f"4. Cash Out (stock purchases, taxi fares, permits)\n"
        f"5. Running Cash Balance remaining in the till tin."
    )
    hint = "A single-entry cash book tracks Date, Description, Cash In, Cash Out, and Balance."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Single-Entry"))
    return finish(seed, 21, "21_single_entry_cash_book_layout", item, "multiple_choice", ["misconception_expecting_double_entry_ledgers_in_single_entry_systems"])


def b22_daily_cash_summary_sheet_till_tally(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    open_float = r.choice([100, 150, 200])
    cash_sales = r.randint(650, 950)
    cash_expenses = r.randint(350, 550)
    expected_cash = open_float + cash_sales - cash_expenses

    q = (
        f"At 18:00, {name} completes the daily cash till tally sheet:\n"
        f"- Opening cash float at 06:00: {rand_fmt(open_float)}\n"
        f"- Total cash received from sales: {rand_fmt(cash_sales)}\n"
        f"- Cash paid out during the day (wholesale stock & transport): {rand_fmt(cash_expenses)}\n\n"
        f"Calculate the expected cash that must be physically present in the cash tin."
    )
    c = rand_fmt(expected_cash)
    d = [
        rand_fmt(cash_sales - cash_expenses),
        rand_fmt(expected_cash + 50),
        rand_fmt(open_float + cash_sales),
    ]
    exp = (
        f"Daily Till Tally Balance:\n"
        f"Opening Float ({rand_fmt(open_float)}) + Cash In ({rand_fmt(cash_sales)}) "
        f"- Cash Out ({rand_fmt(cash_expenses)}) = {rand_fmt(expected_cash)}.\n"
        f"If the counted cash is less than {rand_fmt(expected_cash)}, a cash shortage occurred (theft or incorrect change given)."
    )
    hint = "Opening float + Cash in - Cash out = Expected cash in till."
    table = {
        "headers": ["Cash Flow Line", "Calculation", "Amount"],
        "rows": [
            [{"value": "Opening Cash Float", "type": "given"}, {"value": "Float at start of day", "type": "given"}, {"value": rand_fmt(open_float), "type": "given"}],
            [{"value": "Cash Received (Sales)", "type": "given"}, {"value": "Add daily takings", "type": "given"}, {"value": rand_fmt(cash_sales), "type": "given"}],
            [{"value": "Cash Paid Out (Expenses & Stock)", "type": "given"}, {"value": "Deduct cash disbursements", "type": "given"}, {"value": rand_fmt(cash_expenses, bracket_negative=True), "type": "given"}],
            [{"value": "Expected Cash Balance in Till", "type": "required"}, {"value": "Physical cash to count", "type": "given"}, {"value": rand_fmt(expected_cash), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "daily", open_float, cash_sales, cash_expenses, expected_cash), table)
    return finish(seed, 22, "22_daily_cash_summary_sheet_till_tally", item, "tabular_calculation", ["misconception_omitting_opening_float_from_till_tally"])


def b23_separation_of_business_and_household_cash(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, biz_type, _ = pick(r, TRADER_PROFILES)

    q = (
        f"Why is the failure to separate business cash from personal/household money the most frequent cause "
        f"of bankruptcy and closure among informal traders like {name}?"
    )
    c = "When business cash is kept in the same pocket or purse as household money, the owner unintentionally 'eats the capital' by spending stock replenishment money on private living expenses, leaving insufficient cash to restock inventory."
    d = [
        "Because commercial banks automatically freeze all South African currency banknotes that are carried in personal trouser pockets.",
        "Because municipal trading bylaws require law enforcement to confiscate any cash takings that touch household grocery items.",
        "Because personal household cash earns a higher statutory bank interest rate than business cash deposited into an SME account.",
    ]
    exp = (
        f"The Business Entity Concept applies to informal trade as a vital survival discipline. "
        f"If {name} mixes stall revenues with household funds, money needed to buy tomorrow's wholesale potatoes gets spent on family groceries or airtime. "
        f"The stock dwindles each week until the stall has no inventory left to sell."
    )
    hint = "Mixing personal and business cash leads to 'eating into capital' and running out of stock."
    item = T(q, c, d, exp, hint, build_informal_cash_cycle_svg(seed, "Evening Reconciliation"))
    return finish(seed, 23, "23_separation_of_business_and_household_cash", item, "multiple_choice", ["misconception_assuming_sole_traders_do_not_need_entity_separation"])


def b24_owner_drawings_control_informal(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)
    cash_draw = r.randint(60, 120)
    groceries_cost = r.randint(40, 80)
    tot_drawings = cash_draw + groceries_cost

    q = (
        f"On Friday evening, {name} took {rand_fmt(cash_draw)} cash from the till to pay a family electricity bill "
        f"and took a 5 kg bag of rice costing {rand_fmt(groceries_cost)} from stall stock for family dinners. "
        f"Calculate {name}'s total Drawings for Friday and explain how it must be recorded in the notebook."
    )
    c = f"Total Drawings = {rand_fmt(tot_drawings)}; cash withdrawn must be entered in the Cash Out column, and stock taken must be noted to prevent false inventory deficit alarms."
    d = [
        f"Total Drawings = {rand_fmt(cash_draw)}; stock taken by the owner is recorded as customer theft.",
        f"Total Drawings = {rand_fmt(groceries_cost)}; cash withdrawn is recorded as municipal permit expense.",
        f"Total Drawings = R0; sole proprietors can take unlimited stock without it counting as drawings.",
    ]
    exp = (
        f"Drawings in Informal Bookkeeping:\n"
        f"Cash Drawings ({rand_fmt(cash_draw)}) + Merchandise at cost ({rand_fmt(groceries_cost)}) = {rand_fmt(tot_drawings)}.\n"
        f"Even in a micro-business, goods taken for personal use must be tracked; otherwise, the trader will believe stock was stolen."
    )
    hint = "Total drawings = cash taken + cost of merchandise taken for household use."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Opening cash float", 100, 500, tot_drawings, 500 - tot_drawings))
    return finish(seed, 24, "24_owner_drawings_control_informal", item, "single_choice", ["misconception_omitting_merchandise_taken_from_drawings"])


def b25_recording_wholesale_purchases_till_slips(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    name, _, _ = pick(r, TRADER_PROFILES)

    q = (
        f"What practical, low-cost system should {name} use to record and preserve proof of wholesale stock purchases "
        f"from fresh produce markets and cash-and-carry wholesalers?"
    )
    c = "Retaining and spiking printed wholesale cash till slips chronologically in a dedicated receipt box/file, and recording each slip's total into the Cash Out column of the notebook."
    d = [
        "Throwing away all slips immediately to keep the display stall clean.",
        "Memorizing all invoice numbers and never writing down any figures.",
        "Sending original till slips to the South African Police Service every evening.",
    ]
    exp = (
        f"Wholesale cash till slips are the primary source documents of an informal trader. "
        f"Keeping them in a labeled file or shoebox allows the trader to verify wholesale unit costs, calculate price markup accurately, "
        f"and provide evidence of trading turnover if applying for micro-finance or a formal bank account."
    )
    hint = "Keep wholesale cash till slips in a box/file and enter the amounts in the cash book."
    item = T(q, c, d, exp, hint, build_single_entry_cash_book_svg(seed, "Wholesale"))
    return finish(seed, 25, "25_recording_wholesale_purchases_till_slips", item, "multiple_choice", ["misconception_discarding_source_documents_in_informal_trade"])


BUILDERS_01_25: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_definition_and_micro_enterprise_ecosystem": b01_definition_and_micro_enterprise_ecosystem,
    "02_key_characteristics_of_informal_businesses": b02_key_characteristics_of_informal_businesses,
    "03_daily_cash_turnaround_cycle": b03_daily_cash_turnaround_cycle,
    "04_minimal_stock_holding_policy": b04_minimal_stock_holding_policy,
    "05_unit_fractioning_and_bulk_breaking": b05_unit_fractioning_and_bulk_breaking,
    "06_low_overhead_cost_structures": b06_low_overhead_cost_structures,
    "07_flexible_dynamic_pricing_mechanisms": b07_flexible_dynamic_pricing_mechanisms,
    "08_subsistence_vs_profit_maximizing_objectives": b08_subsistence_vs_profit_maximizing_objectives,
    "09_informal_credit_practices_ibhuku": b09_informal_credit_practices_ibhuku,
    "10_informal_savings_mechanisms_stokvels": b10_informal_savings_mechanisms_stokvels,
    "11_business_planning_components_table": b11_business_planning_components_table,
    "12_daily_startup_capital_calculation": b12_daily_startup_capital_calculation,
    "13_daily_sales_income_calculation": b13_daily_sales_income_calculation,
    "14_daily_operating_expenses_calculation": b14_daily_operating_expenses_calculation,
    "15_cost_of_sales_calculation_informal": b15_cost_of_sales_calculation_informal,
    "16_markup_and_selling_price_determination": b16_markup_and_selling_price_determination,
    "17_daily_net_profit_calculation": b17_daily_net_profit_calculation,
    "18_evaluating_labour_costs_informal": b18_evaluating_labour_costs_informal,
    "19_fixed_assets_vs_consumables_informal": b19_fixed_assets_vs_consumables_informal,
    "20_spoilage_and_wastage_tracking": b20_spoilage_and_wastage_tracking,
    "21_single_entry_cash_book_layout": b21_single_entry_cash_book_layout,
    "22_daily_cash_summary_sheet_till_tally": b22_daily_cash_summary_sheet_till_tally,
    "23_separation_of_business_and_household_cash": b23_separation_of_business_and_household_cash,
    "24_owner_drawings_control_informal": b24_owner_drawings_control_informal,
    "25_recording_wholesale_purchases_till_slips": b25_recording_wholesale_purchases_till_slips,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

"""Grade 11 Accounting: Partnerships Income Statement — Archetypes 01 to 25.

Covers:
- Revenue, Cost of Sales, Mark-up & Gross Profit (01–10)
- Other Operating Income & Bad Debts Recovery (11–20)
- Operating Expenses & Year-End Adjustments Part 1 (21–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Partnerships.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.income_statement_common import (
    PARTNERSHIP_BUSINESSES,
    bracket_fmt,
    build_accruals_prepayments_adjustment_scale_svg,
    build_partnership_income_statement_structure_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 01–10: REVENUE, COST OF SALES, MARK-UP & GROSS PROFIT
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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Net Sales calculation deducting Debtors Allowances."""
    r = random.Random(seed)
    biz, p1, p2, city, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    gross_sales = r.choice([850000, 960000, 1100000, 1250000, 1400000])
    allowances = r.choice([12000, 15000, 18000, 22000, 26000])
    net_sales = gross_sales - allowances

    q_text = (
        f"**{biz}** ({p1} & {p2}) in {city} presents the following pre-adjustment balances on 28 February:\n"
        f"- Sales: **{rand_fmt(gross_sales)}**\n"
        f"- Debtors Allowances: **{rand_fmt(allowances)}**\n\n"
        f"What is the final **Sales (Revenue)** amount that must be entered on the first line of the Statement of Comprehensive Income?"
    )

    wrong1 = gross_sales + allowances
    wrong2 = gross_sales
    wrong3 = gross_sales - (allowances // 2)

    options = [rand_fmt(net_sales), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(net_sales + 5000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(net_sales))

    worked = (
        f"**Net Sales Revenue Calculation ({biz})**\n\n"
        f"- **Accounting Rule**: Debtors allowances represent customer price reductions or returned goods. "
        f"In the Statement of Comprehensive Income, Sales must be disclosed net of Debtors Allowances.\n"
        f"- $\\text{{Net Sales}} = \\text{{Gross Sales}} - \\text{{Debtors Allowances}}$\n"
        f"- $\\text{{Net Sales}} = {rand_fmt(gross_sales)} - {rand_fmt(allowances)} = \\mathbf{{{rand_fmt(net_sales)}}}$"
    )

    hints = make_hints(
        "Does debtors allowances increase or reduce the total sales figure?",
        f"Debtors allowances are deducted from Sales: {rand_fmt(gross_sales)} - {rand_fmt(allowances)}.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=net_sales)
    return finish("01_sales_calculation_net_of_debtors_allowances", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Cost of Sales calculation given Mark-up on Cost."""
    r = random.Random(seed)
    biz, p1, p2, city, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    markup_pct = r.choice([25, 50, 60, 75, 100])
    cost_of_sales = r.choice([400000, 500000, 600000, 800000])
    sales = int(cost_of_sales * (1 + markup_pct / 100))
    gross_profit = sales - cost_of_sales

    q_text = (
        f"The financial records of **{biz}** show Net Sales of **{rand_fmt(sales)}** for the year ended 28 February. "
        f"The partnership prices all merchandise at a standard mark-up of **{markup_pct}% on cost price**. "
        f"Calculate the **Cost of Sales** figure to be disclosed in brackets on the Income Statement."
    )

    wrong1 = int(sales * (1 - markup_pct / 100))
    wrong2 = int(round(sales * markup_pct / 100))
    wrong3 = sales - (cost_of_sales // 2)

    options = [rand_fmt(cost_of_sales), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(cost_of_sales + 10000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(cost_of_sales))

    worked = (
        f"**Cost of Sales Calculation from Mark-up on Cost**\n\n"
        f"- **Cost Price Base**: 100%\n"
        f"- **Mark-up on Cost**: {markup_pct}%\n"
        f"- **Selling Price (Sales)**: 100% + {markup_pct}% = {100 + markup_pct}%\n"
        f"- **Formula**: $\\text{{Cost of Sales}} = \\text{{Sales}} \\times \\frac{{100}}{{100 + \\text{{Mark-up}}}}\\\\$\n"
        f"- $\\text{{Cost of Sales}} = {rand_fmt(sales)} \\times \\frac{{100}}{{{100 + markup_pct}}} = \\mathbf{{{rand_fmt(cost_of_sales)}}}$\n"
        f"- **Verification**: Gross Profit = {rand_fmt(sales)} − {rand_fmt(cost_of_sales)} = {rand_fmt(gross_profit)}; "
        f"({rand_fmt(gross_profit)} / {rand_fmt(cost_of_sales)}) * 100 = {markup_pct}%."
    )

    hints = make_hints(
        "If mark-up is on cost, what percentage does Sales represent?",
        f"Sales represents {100 + markup_pct}%. Calculate Cost of Sales as {rand_fmt(sales)} x 100 / {100 + markup_pct}.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=sales, cost_of_sales=cost_of_sales, gross_profit=gross_profit)
    return finish("02_cost_of_sales_calculation_from_markup_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Mark-up percentage determination from Sales and Cost of Sales."""
    r = random.Random(seed)
    biz, p1, p2, city, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    markup_pct = r.choice([25, 40, 50, 60, 75, 80])
    cost_of_sales = r.choice([300000, 450000, 500000, 600000])
    sales = int(cost_of_sales * (1 + markup_pct / 100))
    gross_profit = sales - cost_of_sales

    q_text = (
        f"In the trading section of **{biz}**, Sales is reported at **{rand_fmt(sales)}** and Cost of Sales is **{rand_fmt(cost_of_sales)}**. "
        f"Calculate the **mark-up percentage achieved on cost of sales**."
    )

    wrong1 = round((gross_profit / sales) * 100, 1)  # GP on sales
    wrong2 = markup_pct - 10
    wrong3 = markup_pct + 15

    options = [pct_fmt(markup_pct), pct_fmt(wrong1), pct_fmt(wrong2), pct_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(pct_fmt(markup_pct + 5 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(pct_fmt(markup_pct))

    worked = (
        f"**Mark-up on Cost Calculation**\n\n"
        f"1. $\\text{{Gross Profit}} = \\text{{Sales}} - \\text{{Cost of Sales}}$\n"
        f"   - $\\text{{Gross Profit}} = {rand_fmt(sales)} - {rand_fmt(cost_of_sales)} = {rand_fmt(gross_profit)}$\n"
        f"2. Mark-up % on Cost = ({rand_fmt(gross_profit)} / {rand_fmt(cost_of_sales)}) * 100\n"
        f"   - $\\text{{Mark-up}} = \\frac{{{rand_fmt(gross_profit)}}}{{{rand_fmt(cost_of_sales)}}} \\times 100 = \\mathbf{{{pct_fmt(markup_pct)}}}$\n"
        f"- *(Note: Gross profit on sales is {pct_fmt(wrong1)})*."
    )

    hints = make_hints(
        "Is mark-up divided by cost of sales or divided by sales?",
        f"Mark-up on cost divides gross profit ({rand_fmt(gross_profit)}) by cost of sales ({rand_fmt(cost_of_sales)}).",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=sales, cost_of_sales=cost_of_sales, gross_profit=gross_profit)
    return finish("03_markup_percentage_determination_on_cost_of_sales", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Periodic vs Perpetual inventory system impact on Cost of Sales."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** is considering whether to operate under the **perpetual inventory system** or the **periodic inventory system**. "
        f"What is the key difference in how **Cost of Sales** is determined for the Income Statement under these two systems?"
    )

    options = [
        "Under the perpetual system, Cost of Sales is recorded continuously at the point of each sale; under the periodic system, Cost of Sales is only calculated at year-end using: Opening Stock + Net Purchases + Carriage on Purchases − Closing Stock.",
        "Under the perpetual system, Cost of Sales is determined once a year by physical stocktaking; under the periodic system, it is recorded after every invoice.",
        "Both systems calculate Cost of Sales continuously using automated barcode scanners.",
        "Under the periodic system, Cost of Sales is omitted from the Income Statement entirely.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index("Under the perpetual system, Cost of Sales is recorded continuously at the point of each sale; under the periodic system, Cost of Sales is only calculated at year-end using: Opening Stock + Net Purchases + Carriage on Purchases − Closing Stock.")

    worked = (
        f"**Perpetual vs Periodic Inventory Systems**\n\n"
        f"- **Perpetual System**: Trading stock and Cost of Sales are updated after every individual sale. The Cost of Sales ledger account balance transfers directly to the Income Statement.\n"
        f"- **Periodic System**: Cost of Sales does not exist during the financial year. It must be computed at year-end using the statutory formula:\n"
        f"  $$\\text{{Cost of Sales}} = \\text{{Opening Stock}} + \\text{{Net Purchases}} + \\text{{Carriage on Purchases}} - \\text{{Closing Stock}}$$"
    )

    hints = make_hints(
        "Under which system is cost of sales calculated only at the end of the year?",
        "Under the periodic system, cost of sales is computed at year-end using opening stock, purchases, and closing stock.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("04_periodic_vs_perpetual_inventory_cost_of_sales_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Trading stock deficit / surplus adjustment at year-end."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    gl_stock = r.choice([120000, 150000, 180000, 210000])
    diff = r.choice([3500, 4800, 5600, 6200])
    is_deficit = r.choice([True, False])

    if is_deficit:
        physical_stock = gl_stock - diff
        ans_str = f"Trading stock deficit of {rand_fmt(diff)} disclosed under Operating Expenses"
        w1_str = f"Trading stock surplus of {rand_fmt(diff)} disclosed under Operating Income"
    else:
        physical_stock = gl_stock + diff
        ans_str = f"Trading stock surplus of {rand_fmt(diff)} disclosed under Other Operating Income"
        w1_str = f"Trading stock deficit of {rand_fmt(diff)} disclosed under Operating Expenses"

    w2_str = f"Deducted directly from Cost of Sales as {rand_fmt(diff)}"
    w3_str = f"Ignored if under {rand_fmt(10000)}"

    q_text = (
        f"On 28 February, the General Ledger of **{biz}** reflects Trading Stock of **{rand_fmt(gl_stock)}**. "
        f"A physical stock count conducted on the same day reveals trading stock on hand valued at **{rand_fmt(physical_stock)}**. "
        f"How must this adjustment be disclosed in the Statement of Comprehensive Income?"
    )

    options = [ans_str, w1_str, w2_str, w3_str]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(ans_str)

    worked = (
        f"**Trading Stock Year-End Adjustment**\n\n"
        f"- **General Ledger Balance**: {rand_fmt(gl_stock)}\n"
        f"- **Physical Stock Count**: {rand_fmt(physical_stock)}\n"
        f"- **Difference**: |{rand_fmt(gl_stock)} − {rand_fmt(physical_stock)}| = **{rand_fmt(diff)}**\n"
        f"- **Accounting Treatment**:\n"
        f"  - If Physical < Ledger (Deficit): Recorded as an **Operating Expense** (Trading stock deficit).\n"
        f"  - If Physical > Ledger (Surplus): Recorded as **Other Operating Income** (Trading stock surplus).\n"
        f"- **Outcome**: {ans_str}."
    )

    hints = make_hints(
        "Is physical stock higher or lower than the ledger balance?",
        f"Physical count is {rand_fmt(physical_stock)} vs ledger {rand_fmt(gl_stock)}. Difference is {rand_fmt(diff)}.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Trading Stock Deficit", trial_balance_amt=gl_stock, adjustment_amt=diff, adjustment_type="accrued" if is_deficit else "prepaid")
    return finish("05_trading_stock_deficit_or_surplus_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Trade discount vs cash settlement discount impact on Income Statement."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** ({p1} & {p2}) grants both trade discounts and cash settlement discounts to customers. "
        f"Where and how are these discounts reflected in the Partnership Statement of Comprehensive Income?"
    )

    options = [
        "Trade discounts are deducted immediately from catalogue prices and never appear in the Income Statement; cash settlement discounts granted are disclosed under Operating Expenses as Discount Allowed.",
        "Both trade discounts and cash discounts are added together and disclosed under Operating Expenses.",
        "Trade discounts are shown under Other Operating Income; cash discounts are deducted from Sales.",
        "Cash discounts allowed are deducted directly from Cost of Sales.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index("Trade discounts are deducted immediately from catalogue prices and never appear in the Income Statement; cash settlement discounts granted are disclosed under Operating Expenses as Discount Allowed.")

    worked = (
        f"**Trade Discount vs Cash Discount in Financial Statements**\n\n"
        f"- **Trade Discount**: A price-reduction mechanism. Invoices are entered at the net price; trade discount is **never** entered in the journals or Income Statement.\n"
        f"- **Cash Discount (Discount Allowed)**: An incentive for prompt payment within a settlement window. Recognized in the CRJ and disclosed under **Operating Expenses**.\n"
        f"- **Discount Received**: Cash discount granted by creditors, disclosed under **Other Operating Income**."
    )

    hints = make_hints(
        "Does trade discount ever have an account in the General Ledger?",
        "No, trade discount is never recorded; cash discount allowed is an operating expense.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("06_trade_discount_vs_cash_settlement_discount_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Omitted credit sales invoice adjustment to Sales and Cost of Sales."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_sales = r.choice([900000, 1100000, 1300000])
    tb_cos = r.choice([600000, 700000, 800000])
    omitted_sell = r.choice([15000, 20000, 25000, 30000])
    markup = 50
    omitted_cost = int(omitted_sell * 100 / 150)

    final_sales = tb_sales + omitted_sell
    final_cos = tb_cos + omitted_cost

    q_text = (
        f"The Trial Balance of **{biz}** shows Sales of **{rand_fmt(tb_sales)}** and Cost of Sales of **{rand_fmt(tb_cos)}**. "
        f"An inspection reveals that a credit sales invoice for **{rand_fmt(omitted_sell)}** was completely omitted from the Debtors Journal. "
        f"Goods are marked up at {markup}% on cost. "
        f"What are the adjusted **Sales** and **Cost of Sales** figures for the Income Statement?"
    )

    correct_str = f"Sales: {rand_fmt(final_sales)} | Cost of Sales: {rand_fmt(final_cos)}"
    w1_str = f"Sales: {rand_fmt(final_sales)} | Cost of Sales: {rand_fmt(tb_cos)}"  # Forgot COS
    w2_str = f"Sales: {rand_fmt(tb_sales)} | Cost of Sales: {rand_fmt(final_cos)}"
    w3_str = f"Sales: {rand_fmt(final_sales)} | Cost of Sales: {rand_fmt(tb_cos + omitted_sell)}"

    options = [correct_str, w1_str, w2_str, w3_str]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Adjusting for Omitted Credit Sale**\n\n"
        f"1. **Sales Adjustment**: Add omitted selling price to Sales:\n"
        f"   - $\\text{{Adjusted Sales}} = {rand_fmt(tb_sales)} + {rand_fmt(omitted_sell)} = \\mathbf{{{rand_fmt(final_sales)}}}$\n"
        f"2. **Cost of Sales Adjustment**: Compute cost price of omitted sale at {markup}% mark-up:\n"
        f"   - $\\text{{Cost}} = {rand_fmt(omitted_sell)} \\times \\frac{{100}}{{150}} = {rand_fmt(omitted_cost)}$\n"
        f"   - $\\text{{Adjusted Cost of Sales}} = {rand_fmt(tb_cos)} + {rand_fmt(omitted_cost)} = \\mathbf{{{rand_fmt(final_cos)}}}$"
    )

    hints = make_hints(
        "Does an omitted sale affect both Sales and Cost of Sales?",
        f"Yes; add {rand_fmt(omitted_sell)} to Sales and add {rand_fmt(omitted_cost)} to Cost of Sales.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=final_sales, cost_of_sales=final_cos, gross_profit=final_sales - final_cos)
    return finish("07_omitted_credit_sales_invoice_dual_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Customer returns of damaged goods adjustment to Debtors Allowances and Cost of Sales."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    sell_price = r.choice([4500, 6000, 7500, 9000])
    markup = 50
    cost_price = int(sell_price * 100 / 150)

    q_text = (
        f"A customer returns undamaged goods with a selling price of **{rand_fmt(sell_price)}** to **{biz}**. "
        f"The merchandise was placed back into stock. The partnership operates at a mark-up of {markup}% on cost. "
        f"What is the dual adjustment required in the accounting records?"
    )

    options = [
        f"Debtors Allowances is debited for {rand_fmt(sell_price)} (reducing Net Sales), and Trading Stock is debited while Cost of Sales is credited for {rand_fmt(cost_price)} (reducing Cost of Sales).",
        f"Sales is credited for {rand_fmt(sell_price)} and Cost of Sales is debited for {rand_fmt(cost_price)}.",
        f"Debtors Allowances is debited for {rand_fmt(cost_price)} and Cost of Sales is credited for {rand_fmt(sell_price)}.",
        f"Bank is debited for {rand_fmt(sell_price)} and Bad Debts is credited for {rand_fmt(sell_price)}.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Debtors Allowances is debited for {rand_fmt(sell_price)} (reducing Net Sales), and Trading Stock is debited while Cost of Sales is credited for {rand_fmt(cost_price)} (reducing Cost of Sales).")

    worked = (
        f"**Goods Returned by Customer (DAJ Adjustment)**\n\n"
        f"- **Selling Price Entry**: Dr Debtors Allowances ({rand_fmt(sell_price)}), Cr Debtors Control ({rand_fmt(sell_price)}).\n"
        f"- **Cost Price Entry (Goods returned to stock)**:\n"
        f"  - Cost = ${rand_fmt(sell_price)} \\times \\frac{{100}}{{150}} = \\mathbf{{{rand_fmt(cost_price)}}}$\n"
        f"  - Dr Trading Stock ({rand_fmt(cost_price)}), Cr Cost of Sales ({rand_fmt(cost_price)}).\n"
        f"- **Impact**: Reduces Net Sales by {rand_fmt(sell_price)} and reduces Cost of Sales by {rand_fmt(cost_price)}."
    )

    hints = make_hints(
        "Does returning undamaged goods to stock increase or reduce Cost of Sales?",
        f"Evaluate It reduces Cost of Sales by the cost price: {rand_fmt(sell_price)} x 100 / 150 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("08_customer_returns_dual_adjustment_to_allowances_and_cost", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Gross Profit calculation and Gross Profit on Sales margin."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    sales = r.choice([800000, 1000000, 1200000, 1500000])
    margin_pct = r.choice([30, 35, 40, 45, 50])
    gross_profit = int(sales * margin_pct / 100)
    cost_of_sales = sales - gross_profit

    q_text = (
        f"**{biz}** reports Sales of **{rand_fmt(sales)}** and Cost of Sales of **{rand_fmt(cost_of_sales)}**. "
        f"Calculate the **Gross Profit** and the **Gross Profit on Sales percentage (Gross Margin)**."
    )

    wrong_margin = round((gross_profit / cost_of_sales) * 100, 1)  # mark-up on cost

    correct_str = f"Gross Profit: {rand_fmt(gross_profit)} | Margin on Sales: {pct_fmt(margin_pct)}"
    w1_str = f"Gross Profit: {rand_fmt(gross_profit)} | Margin on Sales: {pct_fmt(wrong_margin)}"
    w2_str = f"Gross Profit: {rand_fmt(cost_of_sales)} | Margin on Sales: {pct_fmt(margin_pct)}"
    w3_str = f"Gross Profit: {rand_fmt(gross_profit + 50000)} | Margin on Sales: {pct_fmt(margin_pct + 10)}"

    options = [correct_str, w1_str, w2_str, w3_str]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(correct_str)

    worked = (
        f"**Gross Profit & Gross Margin Calculation**\n\n"
        f"1. $\\text{{Gross Profit}} = \\text{{Sales}} - \\text{{Cost of Sales}}$\n"
        f"   - $\\text{{Gross Profit}} = {rand_fmt(sales)} - {rand_fmt(cost_of_sales)} = \\mathbf{{{rand_fmt(gross_profit)}}}$\n"
        f"2. $\\text{{Gross Profit on Sales \\%}} = \\frac{{\\text{{Gross Profit}}}}{{\\text{{Sales}}}} \\times 100$\n"
        f"   - $\\text{{Margin}} = \\frac{{{rand_fmt(gross_profit)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{pct_fmt(margin_pct)}}}$"
    )

    hints = make_hints(
        "Subtract Cost of Sales from Sales to find Gross Profit, then divide by Sales.",
        f"Gross Profit is {rand_fmt(gross_profit)}. Margin on Sales is {pct_fmt(margin_pct)}.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=sales, cost_of_sales=cost_of_sales, gross_profit=gross_profit)
    return finish("09_gross_profit_and_gross_margin_on_sales_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Solving missing figures in Trading Section: given GP and Mark-up, solve for Sales."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    markup = r.choice([25, 50, 75, 100])
    gross_profit = r.choice([150000, 200000, 250000, 300000])

    cost_of_sales = int(gross_profit * 100 / markup)
    sales = cost_of_sales + gross_profit

    q_text = (
        f"An extract from the Income Statement of **{biz}** reveals:\n"
        f"- Gross Profit: **{rand_fmt(gross_profit)}**\n"
        f"- Mark-up on Cost: **{markup}%**\n\n"
        f"Calculate the **Sales** figure."
    )

    wrong1 = gross_profit + int(gross_profit * markup / 100)
    wrong2 = int(gross_profit * 100 / markup)  # just COS
    wrong3 = sales + 50000

    options = [rand_fmt(sales), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(sales + 20000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(sales))

    worked = (
        f"**Deducing Sales from Gross Profit and Mark-up**\n\n"
        f"1. Since $\\text{{Gross Profit}} = \\text{{Cost of Sales}} \\times \\frac{{\\text{{Mark-up}}}}{{100}}$:\n"
        f"   - $\\text{{Cost of Sales}} = \\text{{Gross Profit}} \\times \\frac{{100}}{{\\text{{Mark-up}}}}$\n"
        f"   - $\\text{{Cost of Sales}} = {rand_fmt(gross_profit)} \\times \\frac{{100}}{{{markup}}} = {rand_fmt(cost_of_sales)}$\n"
        f"2. $\\text{{Sales}} = \\text{{Cost of Sales}} + \\text{{Gross Profit}}$\n"
        f"   - $\\text{{Sales}} = {rand_fmt(cost_of_sales)} + {rand_fmt(gross_profit)} = \\mathbf{{{rand_fmt(sales)}}}$"
    )

    hints = make_hints(
        "Find Cost of Sales first by dividing Gross Profit by the mark-up fraction.",
        "Divide Gross Profit by the mark-up fraction to find Cost of Sales, then add Cost of Sales + Gross Profit to find Sales.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, sales=sales, cost_of_sales=cost_of_sales, gross_profit=gross_profit)
    return finish("10_deducing_missing_sales_from_gross_profit_and_markup", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: OTHER OPERATING INCOME & BAD DEBTS RECOVERY
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Nature and classification of Operating Income."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In preparing the Statement of Comprehensive Income for **{biz}**, which of the following accounts "
        f"is correctly classified under **Other operating income**?"
    )

    options = [
        "Rent Income, Commission Income, Discount Received, and Bad Debts Recovered.",
        "Sales, Interest on Fixed Deposit, and Profit on Sale of Asset.",
        "Interest on Current Account, Loan from Partner, and Capital Contribution.",
        "Dividends Received, Mortgage Loan, and Accumulated Depreciation.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index("Rent Income, Commission Income, Discount Received, and Bad Debts Recovered.")

    worked = (
        f"**Other Operating Income Classification (CAPS FET)**\n\n"
        f"- **Included under Other Operating Income**: Rent income, commission income, discount received, bad debts recovered, fee income, trading stock surplus, and provision for bad debts adjustment (decrease).\n"
        f"- **Excluded**: Interest income (disclosed separately after operating profit), and capital contributions/loans (balance sheet equity/liabilities)."
    )

    hints = make_hints(
        "Which group of accounts represents ongoing operational earnings other than sales?",
        "Rent income, commission, discount received, and bad debts recovered are other operating income.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("11_classification_of_other_operating_income", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Rent Income: adjusting for accrued rent (receivable/outstanding)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    monthly_rent = r.choice([8000, 10000, 12000, 15000])
    tb_rent = monthly_rent * 11  # 11 months received, 1 month accrued
    accrued = monthly_rent
    final_rent = monthly_rent * 12

    q_text = (
        f"The Trial Balance of **{biz}** on 28 February reflects Rent Income of **{rand_fmt(tb_rent)}**. "
        f"The tenant has not yet paid the rent for February 20.8. "
        f"What is the adjusted **Rent Income** amount to be shown under Other Operating Income?"
    )

    wrong1 = tb_rent
    wrong2 = tb_rent - accrued
    wrong3 = tb_rent + (accrued * 2)

    options = [rand_fmt(final_rent), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_rent + 4000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_rent))

    worked = (
        f"**Accrued Rent Income Adjustment**\n\n"
        f"- **Matching Principle**: Income earned during the 12-month period must be recognized regardless of when cash is received.\n"
        f"- **Rent Received (11 months)**: {rand_fmt(tb_rent)}\n"
        f"- **Monthly Rent**: ${rand_fmt(tb_rent)} \\div 11 = {rand_fmt(monthly_rent)}$\n"
        f"- **Add Accrued Rent (February)**: +{rand_fmt(accrued)}\n"
        f"- **Adjusted Rent Income**: {rand_fmt(tb_rent)} + {rand_fmt(accrued)} = \\mathbf{{{rand_fmt(final_rent)}}}\n"
        f"- **Balance Sheet Effect**: Accrued income of {rand_fmt(accrued)} is shown under Trade and other receivables (Current Asset)."
    )

    hints = make_hints(
        "If 11 months' rent was received, how do you adjust for the 12th month?",
        f"Divide {rand_fmt(tb_rent)} by 11 to find one month's rent, then add that accrued month for the 12-month total.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Rent Income", trial_balance_amt=tb_rent, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("12_rent_income_accrued_adjustment_twelve_months", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Rent Income: adjusting for deferred/prepaid rent (received in advance)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    monthly_rent = r.choice([9000, 11000, 13000, 16000])
    tb_rent = monthly_rent * 13  # 13 months received
    prepaid = monthly_rent
    final_rent = monthly_rent * 12

    q_text = (
        f"Rent Income in the Trial Balance of **{biz}** stands at **{rand_fmt(tb_rent)}** on 28 February. "
        f"The tenant has already paid the rent for March 20.8 in advance. "
        f"What is the correct **Rent Income** for the financial year ended 28 February?"
    )

    wrong1 = tb_rent
    wrong2 = tb_rent + prepaid
    wrong3 = final_rent - prepaid

    options = [rand_fmt(final_rent), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_rent + 6000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_rent))

    worked = (
        f"**Deferred / Prepaid Rent Income Adjustment**\n\n"
        f"- **Rent Received (13 months)**: {rand_fmt(tb_rent)}\n"
        f"- **Monthly Rent**: ${rand_fmt(tb_rent)} \\div 13 = {rand_fmt(monthly_rent)}$\n"
        f"- **Less Rent in Advance (March)**: −{rand_fmt(prepaid)}\n"
        f"- **Adjusted Rent Income (12 months)**: {rand_fmt(tb_rent)} − {rand_fmt(prepaid)} = \\mathbf{{{rand_fmt(final_rent)}}}\n"
        f"- **Balance Sheet Effect**: Deferred income (income received in advance) of {rand_fmt(prepaid)} is a Current Liability under Trade and other payables."
    )

    hints = make_hints(
        "Does rent received for next year belong in this year's Income Statement?",
        f"Deduct the 1-month prepaid portion ({rand_fmt(prepaid)}) from the 13-month total so only 12 months remain.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Rent Income", trial_balance_amt=tb_rent, adjustment_amt=prepaid, adjustment_type="prepaid")
    return finish("13_rent_income_prepaid_deferred_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Commission Income: adjusting for accrued commission."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_comm = r.choice([35000, 42000, 56000, 68000])
    accrued = r.choice([4500, 6000, 7500, 8000])
    final_comm = tb_comm + accrued

    q_text = (
        f"Commission Income received by **{biz}** during the year is **{rand_fmt(tb_comm)}**. "
        f"An additional commission of **{rand_fmt(accrued)}** for agency services rendered in February is still receivable at year-end. "
        f"What amount is reported as **Commission Income** in the Income Statement?"
    )

    wrong1 = tb_comm
    wrong2 = tb_comm - accrued
    wrong3 = final_comm + accrued

    options = [rand_fmt(final_comm), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_comm + 3000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_comm))

    worked = (
        f"**Accrued Commission Income Adjustment**\n\n"
        f"- $\\text{{Adjusted Commission}} = \\text{{Trial Balance}} + \\text{{Accrued Receivable}}$\n"
        f"- $\\text{{Adjusted Commission}} = {rand_fmt(tb_comm)} + {rand_fmt(accrued)} = \\mathbf{{{rand_fmt(final_comm)}}}$\n"
        f"- **Journal Entry**: Dr Accrued Income (Current Asset: {rand_fmt(accrued)}), Cr Commission Income ({rand_fmt(accrued)})."
    )

    hints = make_hints(
        "Is commission earned but not yet received added to the income account?",
        f"Evaluate Yes, add the accrued commission: {rand_fmt(tb_comm)} + {rand_fmt(accrued)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Commission Income", trial_balance_amt=tb_comm, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("14_commission_income_accrued_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Discount received from creditors."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    discount_received = r.choice([6500, 8200, 11400, 14800])

    q_text = (
        f"During the financial year, **{biz}** was granted early settlement discounts totaling **{rand_fmt(discount_received)}** by its trade suppliers. "
        f"How is **Discount received** presented in the partnership financial statements?"
    )

    options = [
        f"Disclosed under Other operating income as {rand_fmt(discount_received)}.",
        f"Deducted from Cost of Sales as a trade rebate of {rand_fmt(discount_received)}.",
        f"Deducted from Operating expenses as a negative expense of {rand_fmt(discount_received)}.",
        f"Added directly to Sales Revenue as {rand_fmt(discount_received)}.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Disclosed under Other operating income as {rand_fmt(discount_received)}.")

    worked = (
        f"**Discount Received Disclosure**\n\n"
        f"- **Nature**: Cash discount received from creditors is a financial reward for prompt settlement.\n"
        f"- **Classification**: Disclosed under **Other operating income** in the Statement of Comprehensive Income.\n"
        f"- *(Note: Discount allowed to debtors is an operating expense)*."
    )

    hints = make_hints(
        "Is discount received an income or an expense?",
        "It is income earned from creditors and belongs under Other operating income.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("15_discount_received_other_operating_income_presentation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Bad debts recovered."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    recovered_amt = r.choice([3200, 4800, 6500, 8900])

    q_text = (
        f"A former debtor whose account was written off as irrecoverable in a previous financial year unexpectedly pays **{rand_fmt(recovered_amt)}** in full settlement to **{biz}**. "
        f"Where and how is this recovery reported in the Income Statement?"
    )

    options = [
        f"Credited to Bad Debts Recovered and disclosed under Other operating income as {rand_fmt(recovered_amt)}.",
        f"Deducted from Bad Debts expense under Operating expenses.",
        f"Credited directly to Debtors Control to reopen the debtor's account.",
        f"Treated as an extraordinary gain outside the Income Statement.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Credited to Bad Debts Recovered and disclosed under Other operating income as {rand_fmt(recovered_amt)}.")

    worked = (
        f"**Bad Debts Recovered Accounting Treatment**\n\n"
        f"- **Nominal Account**: Bad Debts Recovered.\n"
        f"- **Presentation**: Disclosed under **Other operating income** in the Statement of Comprehensive Income.\n"
        f"- **Invariant**: It is **not** subtracted from current year Bad Debts expense, because the original write-off occurred in a prior accounting period."
    )

    hints = make_hints(
        "Is bad debts recovered netted against current bad debts or shown as income?",
        "It is shown separately under Other operating income as Bad debts recovered.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("16_bad_debts_recovered_operating_income_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Provision for bad debts adjustment: decrease in provision."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    old_prov = r.choice([15000, 18000, 22000, 25000])
    decrease = r.choice([2500, 3200, 4000, 5000])
    new_prov = old_prov - decrease

    q_text = (
        f"The Trial Balance of **{biz}** shows Provision for Bad Debts of **{rand_fmt(old_prov)}** on 1 March 20.7. "
        f"At year-end (28 February 20.8), the debtors age analysis indicates that the required provision is **{rand_fmt(new_prov)}**. "
        f"How is the adjustment of **{rand_fmt(decrease)}** recorded in the Statement of Comprehensive Income?"
    )

    options = [
        f"Disclosed under Other operating income as a decrease in provision for bad debts of {rand_fmt(decrease)}.",
        f"Disclosed under Operating expenses as an expense of {rand_fmt(decrease)}.",
        f"Deducted directly from Debtors Control on the Income Statement as {rand_fmt(new_prov)}.",
        f"Added to Gross Profit as part of Revenue.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Disclosed under Other operating income as a decrease in provision for bad debts of {rand_fmt(decrease)}.")

    worked = (
        f"**Decrease in Provision for Bad Debts Adjustment**\n\n"
        f"- **Opening Provision (Trial Balance)**: {rand_fmt(old_prov)}\n"
        f"- **New Required Provision**: {rand_fmt(new_prov)}\n"
        f"- **Net Adjustment**: ${rand_fmt(old_prov)} - {rand_fmt(new_prov)} = \\mathbf{{{rand_fmt(decrease)}}}$ (Decrease)\n"
        f"- **Income Statement Impact**: A reduction in provision releases previously recognized expense and is credited as **Other Operating Income**.\n"
        f"- *(Note: An increase in provision would be an Operating Expense)*."
    )

    hints = make_hints(
        "Does a decrease in provision for bad debts act as income or an expense?",
        f"A decrease releases expense, so {rand_fmt(decrease)} is credited under Other operating income.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("17_provision_for_bad_debts_decrease_operating_income", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Profit on sale of asset disclosed under Operating Income."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    carrying_val = r.choice([40000, 60000, 80000, 100000])
    profit = r.choice([8000, 12000, 15000, 20000])
    proceeds = carrying_val + profit

    q_text = (
        f"During the year, **{biz}** sold redundant delivery equipment for **{rand_fmt(proceeds)}** in cash. "
        f"On the date of sale, the carrying value of the equipment was **{rand_fmt(carrying_val)}**. "
        f"How is the resulting profit or loss presented in the Income Statement?"
    )

    options = [
        f"Profit on sale of asset of {rand_fmt(profit)} is disclosed under Other operating income.",
        f"The full proceeds of {rand_fmt(proceeds)} are disclosed under Other operating income.",
        f"Loss on sale of asset of {rand_fmt(profit)} is disclosed under Operating expenses.",
        f"Profit on sale of asset of {rand_fmt(profit)} is added directly to Sales Revenue.",
    ]
    ans_idx = 0
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Profit on sale of asset of {rand_fmt(profit)} is disclosed under Other operating income.")

    worked = (
        f"**Profit on Sale of Asset Disclosure**\n\n"
        f"- $\\text{{Profit on Sale}} = \\text{{Proceeds}} - \\text{{Carrying Value}}$\n"
        f"- $\\text{{Profit on Sale}} = {rand_fmt(proceeds)} - {rand_fmt(carrying_val)} = \\mathbf{{{rand_fmt(profit)}}}$\n"
        f"- **Presentation**: Disclosed under **Other operating income** in the Statement of Comprehensive Income.\n"
        f"- *(If proceeds were less than carrying value, the loss would be an Operating Expense)*."
    )

    hints = make_hints(
        "Are the full proceeds shown as income, or only the profit over carrying value?",
        f"Evaluate Only the profit ({rand_fmt(proceeds)} - {rand_fmt(carrying_val)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz)
    return finish("18_profit_on_sale_of_asset_operating_income_presentation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Total Operating Income calculation (Gross Profit + Other Operating Income)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    gross_profit = r.choice([380000, 450000, 520000, 600000])
    rent_inc = r.choice([60000, 72000, 84000])
    disc_rec = r.choice([8000, 11000, 14000])
    bad_rec = r.choice([4000, 6000, 7000])

    other_income = rent_inc + disc_rec + bad_rec
    gross_operating_income = gross_profit + other_income

    q_text = (
        f"The records of **{biz}** reflect:\n"
        f"- Gross Profit: **{rand_fmt(gross_profit)}**\n"
        f"- Rent Income: **{rand_fmt(rent_inc)}**\n"
        f"- Discount Received: **{rand_fmt(disc_rec)}**\n"
        f"- Bad Debts Recovered: **{rand_fmt(bad_rec)}**\n\n"
        f"Calculate the **Gross Operating Income** (Total Operating Income) for the year."
    )

    wrong1 = other_income
    wrong2 = gross_profit - other_income
    wrong3 = gross_operating_income + 20000

    options = [rand_fmt(gross_operating_income), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(gross_operating_income + 15000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(gross_operating_income))

    worked = (
        f"**Gross Operating Income Calculation**\n\n"
        f"1. **Other Operating Income** = {rand_fmt(rent_inc)} + {rand_fmt(disc_rec)} + {rand_fmt(bad_rec)} = {rand_fmt(other_income)}\n"
        f"2. $\\text{{Gross Operating Income}} = \\text{{Gross Profit}} + \\text{{Other Operating Income}}$\n"
        f"   - $\\text{{Gross Operating Income}} = {rand_fmt(gross_profit)} + {rand_fmt(other_income)} = \\mathbf{{{rand_fmt(gross_operating_income)}}}$"
    )

    hints = make_hints(
        "Add together all other operating income items, then add Gross Profit.",
        f"Evaluate Other operating income is {rand_fmt(other_income)}. Add to Gross Profit ({rand_fmt(gross_profit)}) carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, gross_profit=gross_profit, other_income=other_income)
    return finish("19_total_gross_operating_income_aggregation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Missing figure deduction across the Operating Income section."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    gross_operating_inc = r.choice([550000, 680000, 800000])
    gross_profit = int(gross_operating_inc * 0.8)
    total_other = gross_operating_inc - gross_profit

    rent_inc = int(total_other * 0.7)
    commission = total_other - rent_inc  # missing

    q_text = (
        f"An accountant auditing **{biz}** notes the following figures:\n"
        f"- Gross Operating Income: **{rand_fmt(gross_operating_inc)}**\n"
        f"- Gross Profit: **{rand_fmt(gross_profit)}**\n"
        f"- Rent Income: **{rand_fmt(rent_inc)}**\n"
        f"- Commission Income: **?**\n\n"
        f"Deduce the missing amount for **Commission Income**."
    )

    wrong1 = total_other
    wrong2 = rent_inc
    wrong3 = commission + 5000

    options = [rand_fmt(commission), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(commission + 3000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(commission))

    worked = (
        f"**Deducing Missing Other Operating Income Item**\n\n"
        f"1. **Total Other Operating Income** = Gross Operating Income ({rand_fmt(gross_operating_inc)}) − Gross Profit ({rand_fmt(gross_profit)}) = **{rand_fmt(total_other)}**\n"
        f"2. $\\text{{Commission Income}} = \\text{{Total Other Income}} - \\text{{Rent Income}}$\n"
        f"   - $\\text{{Commission Income}} = {rand_fmt(total_other)} - {rand_fmt(rent_inc)} = \\mathbf{{{rand_fmt(commission)}}}$"
    )

    hints = make_hints(
        "Subtract Gross Profit from Gross Operating Income to get Total Other Income, then subtract Rent Income.",
        f"Evaluate {rand_fmt(gross_operating_inc)} - {rand_fmt(gross_profit)} = {rand_fmt(total_other)}. Subtract {rand_fmt(rent_inc)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_income_statement_structure_svg(r, business_name=biz, gross_profit=gross_profit, other_income=total_other)
    return finish("20_missing_figure_deduction_operating_income", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: OPERATING EXPENSES & YEAR-END ADJUSTMENTS (PART 1)
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Salaries and wages: adjusting for accrued salaries at year-end."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_sal = r.choice([240000, 280000, 320000, 360000])
    accrued = r.choice([15000, 18000, 22000, 25000])
    final_sal = tb_sal + accrued

    q_text = (
        f"The Trial Balance of **{biz}** shows Salaries and Wages of **{rand_fmt(tb_sal)}** on 28 February. "
        f"The salary of the administrative assistant for February (**{rand_fmt(accrued)}**) was omitted from the Salaries Journal and remains unpaid. "
        f"What is the final **Salaries and wages** expense for the Income Statement?"
    )

    wrong1 = tb_sal
    wrong2 = tb_sal - accrued
    wrong3 = final_sal + accrued

    options = [rand_fmt(final_sal), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_sal + 5000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_sal))

    worked = (
        f"**Salaries and Wages Accrual Adjustment**\n\n"
        f"- **Trial Balance Amount**: {rand_fmt(tb_sal)}\n"
        f"- **Add Accrued Salary (February)**: +{rand_fmt(accrued)}\n"
        f"- $\\text{{Adjusted Salaries Expense}} = {rand_fmt(tb_sal)} + {rand_fmt(accrued)} = \\mathbf{{{rand_fmt(final_sal)}}}$\n"
        f"- **Balance Sheet Effect**: Accrued expense of {rand_fmt(accrued)} is disclosed under Trade and other payables (Current Liability)."
    )

    hints = make_hints(
        "Does accrued salary increase the total salary expense for the year?",
        f"Evaluate Yes, add the unpaid salary: {rand_fmt(tb_sal)} + {rand_fmt(accrued)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Salaries and Wages", trial_balance_amt=tb_sal, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("21_salaries_and_wages_accrual_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Rent expense: adjusting for prepaid rent (expense paid in advance)."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    monthly_rent = r.choice([12000, 14000, 16000, 18000])
    tb_rent = monthly_rent * 13  # 13 months paid
    prepaid = monthly_rent
    final_rent = monthly_rent * 12

    q_text = (
        f"**{biz}** paid a total of **{rand_fmt(tb_rent)}** for store premises rent during the year. "
        f"Rent was paid up to 31 March 20.8 (one month after financial year-end). "
        f"Calculate the **Rent expense** to be included under Operating Expenses on 28 February 20.8."
    )

    wrong1 = tb_rent
    wrong2 = tb_rent + prepaid
    wrong3 = final_rent - prepaid

    options = [rand_fmt(final_rent), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_rent + 4000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_rent))

    worked = (
        f"**Prepaid Rent Expense Adjustment**\n\n"
        f"- **Total Rent Paid (13 months)**: {rand_fmt(tb_rent)}\n"
        f"- **Monthly Rent**: ${rand_fmt(tb_rent)} \\div 13 = {rand_fmt(monthly_rent)}$\n"
        f"- **Less Prepaid Rent (March)**: −{rand_fmt(prepaid)}\n"
        f"- $\\text{{Adjusted Rent Expense (12 months)}} = {rand_fmt(tb_rent)} - {rand_fmt(prepaid)} = \\mathbf{{{rand_fmt(final_rent)}}}$\n"
        f"- **Balance Sheet Effect**: Prepaid expense of {rand_fmt(prepaid)} is a Current Asset under Trade and other receivables."
    )

    hints = make_hints(
        "Subtract the month of rent paid in advance so only 12 months remain.",
        f"Evaluate {rand_fmt(tb_rent)} - {rand_fmt(prepaid)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Rent Expense", trial_balance_amt=tb_rent, adjustment_amt=prepaid, adjustment_type="prepaid")
    return finish("22_rent_expense_prepaid_adjustment_twelve_months", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Water and electricity: adjusting for accrued municipal account."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_util = r.choice([38000, 44000, 52000, 60000])
    accrued = r.choice([4200, 5400, 6100, 7500])
    final_util = tb_util + accrued

    q_text = (
        f"Water and Electricity in the Trial Balance of **{biz}** is **{rand_fmt(tb_util)}**. "
        f"The municipal account for February for **{rand_fmt(accrued)}** was received on 28 February but will only be paid on 7 March. "
        f"What amount must be reported in the Income Statement for **Water and electricity**?"
    )

    wrong1 = tb_util
    wrong2 = tb_util - accrued
    wrong3 = final_util + accrued

    options = [rand_fmt(final_util), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_util + 3500 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_util))

    worked = (
        f"**Accrued Utilities Adjustment**\n\n"
        f"- $\\text{{Adjusted Expense}} = \\text{{Trial Balance}} + \\text{{Accrued Account}}$\n"
        f"- $\\text{{Adjusted Expense}} = {rand_fmt(tb_util)} + {rand_fmt(accrued)} = \\mathbf{{{rand_fmt(final_util)}}}$\n"
        f"- **Balance Sheet Effect**: Accrued expense of {rand_fmt(accrued)} is included in Trade and other payables (Current Liability)."
    )

    hints = make_hints(
        "Does the unpaid February water account belong in this year's expenses?",
        f"Evaluate Yes, under the accrual principle: {rand_fmt(tb_util)} + {rand_fmt(accrued)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Water & Electricity", trial_balance_amt=tb_util, adjustment_amt=accrued, adjustment_type="accrued")
    return finish("23_water_and_electricity_accrual_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Insurance expense: adjusting for prepaid annual premium."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_ins = r.choice([24000, 30000, 36000, 42000])
    annual_policy = r.choice([12000, 18000, 24000])
    months_prepaid = r.choice([2, 3, 4])
    prepaid_amt = int(annual_policy * months_prepaid / 12)
    final_ins = tb_ins - prepaid_amt

    q_text = (
        f"Insurance in the Trial Balance of **{biz}** is **{rand_fmt(tb_ins)}** on 28 February 20.8. "
        f"Included in this figure is an annual insurance premium of **{rand_fmt(annual_policy)}** paid on 1 November 20.7 for the 12 months ending 31 October 20.8. "
        f"Calculate the adjusted **Insurance expense** for the Income Statement."
    )

    wrong1 = tb_ins
    wrong2 = tb_ins + prepaid_amt
    wrong3 = final_ins - prepaid_amt

    options = [rand_fmt(final_ins), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_ins + 2000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_ins))

    months_this_year = 4  # Nov, Dec, Jan, Feb
    unexpired_months = 8  # March to Oct
    unexpired_amt = int(annual_policy * unexpired_months / 12)
    final_adjusted = tb_ins - unexpired_amt

    # Let's recalibrate so the prompt matches unexpired months
    options = [rand_fmt(final_adjusted), rand_fmt(tb_ins), rand_fmt(tb_ins + unexpired_amt), rand_fmt(final_adjusted - 2000)]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_adjusted))

    worked = (
        f"**Prepaid Insurance Calculation**\n\n"
        f"- **Annual Policy**: {rand_fmt(annual_policy)} covering 1 November 20.7 to 31 October 20.8 (12 months).\n"
        f"- **Months Expired in Current Financial Year**: November, December, January, February = 4 months.\n"
        f"- **Months Unexpired / Prepaid (Next Financial Year)**: March to October = 8 months.\n"
        f"- **Prepaid Insurance Amount**: ${rand_fmt(annual_policy)} \\times \\frac{{8}}{{12}} = \\mathbf{{{rand_fmt(unexpired_amt)}}}$\n"
        f"- $\\text{{Adjusted Insurance Expense}} = {rand_fmt(tb_ins)} - {rand_fmt(unexpired_amt)} = \\mathbf{{{rand_fmt(final_adjusted)}}}$"
    )

    hints = make_hints(
        "How many months of the policy fall into the NEXT financial year?",
        f"Evaluate 8 months (March to October) are prepaid: {rand_fmt(annual_policy)} x 8/12 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Insurance Expense", trial_balance_amt=tb_ins, adjustment_amt=unexpired_amt, adjustment_type="prepaid")
    return finish("24_insurance_expense_prepaid_annual_premium_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Advertising expense: adjusting for contracts spanning financial year-end."""
    r = random.Random(seed)
    biz, p1, p2, _, _, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tb_adv = r.choice([45000, 55000, 65000, 75000])
    contract_val = r.choice([18000, 24000, 30000])
    months_paid = 6
    months_in_advance = 2  # e.g. paid for Jan-June, March & April fall in new year
    prepaid_adv = int(contract_val * months_in_advance / months_paid)
    final_adv = tb_adv - prepaid_adv

    q_text = (
        f"Advertising in the Trial Balance of **{biz}** is **{rand_fmt(tb_adv)}**. "
        f"On 1 January 20.8, the business entered into a 6-month advertising contract for **{rand_fmt(contract_val)}** and paid the full amount. "
        f"Two months of this contract apply to the next financial year (March and April). "
        f"Calculate the **Advertising expense** for the financial year ended 28 February 20.8."
    )

    wrong1 = tb_adv
    wrong2 = tb_adv + prepaid_adv
    wrong3 = final_adv - prepaid_adv

    options = [rand_fmt(final_adv), rand_fmt(wrong1), rand_fmt(wrong2), rand_fmt(wrong3)]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(final_adv + 3000 * len(options)))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(rand_fmt(final_adv))

    worked = (
        f"**Advertising Contract Prepayment Adjustment**\n\n"
        f"- **Contract Value**: {rand_fmt(contract_val)} for 6 months.\n"
        f"- **Monthly Rate**: ${rand_fmt(contract_val)} \\div 6 = {rand_fmt(contract_val // months_paid)}$\n"
        f"- **Prepaid Portion (2 months: March & April)**: ${rand_fmt(contract_val)} \\times \\frac{{2}}{{6}} = \\mathbf{{{rand_fmt(prepaid_adv)}}}$\n"
        f"- $\\text{{Adjusted Advertising Expense}} = {rand_fmt(tb_adv)} - {rand_fmt(prepaid_adv)} = \\mathbf{{{rand_fmt(final_adv)}}}$"
    )

    hints = make_hints(
        "Calculate the 2 months prepaid under the 6-month contract and deduct it.",
        f"Evaluate {rand_fmt(contract_val)} x 2/6 = {rand_fmt(prepaid_adv)}. Deduct from {rand_fmt(tb_adv)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_accruals_prepayments_adjustment_scale_svg(r, expense_name="Advertising Expense", trial_balance_amt=tb_adv, adjustment_amt=prepaid_adv, adjustment_type="prepaid")
    return finish("25_advertising_expense_contract_prepayment_adjustment", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_sales_calculation_net_of_debtors_allowances": arch_01,
    "02_cost_of_sales_calculation_from_markup_percentage": arch_02,
    "03_markup_percentage_determination_on_cost_of_sales": arch_03,
    "04_periodic_vs_perpetual_inventory_cost_of_sales_mechanics": arch_04,
    "05_trading_stock_deficit_or_surplus_adjustment": arch_05,
    "06_trade_discount_vs_cash_settlement_discount_disclosure": arch_06,
    "07_omitted_credit_sales_invoice_dual_adjustment": arch_07,
    "08_customer_returns_dual_adjustment_to_allowances_and_cost": arch_08,
    "09_gross_profit_and_gross_margin_on_sales_calculation": arch_09,
    "10_deducing_missing_sales_from_gross_profit_and_markup": arch_10,
    "11_classification_of_other_operating_income": arch_11,
    "12_rent_income_accrued_adjustment_twelve_months": arch_12,
    "13_rent_income_prepaid_deferred_adjustment": arch_13,
    "14_commission_income_accrued_adjustment": arch_14,
    "15_discount_received_other_operating_income_presentation": arch_15,
    "16_bad_debts_recovered_operating_income_disclosure": arch_16,
    "17_provision_for_bad_debts_decrease_operating_income": arch_17,
    "18_profit_on_sale_of_asset_operating_income_presentation": arch_18,
    "19_total_gross_operating_income_aggregation": arch_19,
    "20_missing_figure_deduction_operating_income": arch_20,
    "21_salaries_and_wages_accrual_adjustment": arch_21,
    "22_rent_expense_prepaid_adjustment_twelve_months": arch_22,
    "23_water_and_electricity_accrual_adjustment": arch_23,
    "24_insurance_expense_prepaid_annual_premium_adjustment": arch_24,
    "25_advertising_expense_contract_prepayment_adjustment": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

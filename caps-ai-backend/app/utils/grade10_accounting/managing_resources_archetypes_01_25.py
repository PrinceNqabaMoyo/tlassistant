"""Managing Resources - Grade 10 Accounting Term 1
Archetypes 01 to 25:
01-12: Setting Selling Prices, Markups & Profit Margins
13-22: Setting Cost of Sales & Inventory Control (Stock Levels, Turnovers, Shrinkage)
23-25: Labour Costs & Basic / Overtime Wage Structure

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R380 000)
- Detailed scenario calculations and internal control diagnostics
- Zero synthetic shims.
"""

from __future__ import annotations
import random
from typing import Dict, Any, List, Callable

from app.utils.grade10_accounting.managing_resources_common import (
    T,
    pick,
    finish,
    rand_fmt,
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    PRODUCT_NAMES,
    break_even_chart_svg,
    inventory_reorder_level_svg,
    markup_vs_margin_scale_svg,
    wage_payslip_breakdown_svg,
)


# ----------------------------------------------------------------------------
# 01. Pricing: Cost-Plus Markup Calculation (Selling Price = Cost * (1 + Markup))
# ----------------------------------------------------------------------------
S01 = "01_pricing_cost_plus_markup_calculation"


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


def builder_01(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    cost = r.choice([150, 240, 320, 450, 600, 800])
    markup = r.choice([25, 40, 50, 60, 75, 100])
    profit = int(cost * (markup / 100))
    selling = cost + profit
    margin = round((profit / selling) * 100)
    
    spec = markup_vs_margin_scale_svg(r, cost, markup, margin, selling)
    
    q_text = (
        f"**{biz}** purchases **{prod}** at a cost price of **{rand_fmt(cost)}** per unit.\n"
        f"The business applies a standard cost-plus profit markup of **{markup}%** on cost.\n\n"
        f"Calculate the **Selling Price** per unit."
    )
    correct = rand_fmt(selling)
    distractors = [
        rand_fmt(cost + markup),
        rand_fmt(selling + 50),
        rand_fmt(int(cost * 1.25)),
    ]
    expl = (
        f"Cost-Plus Pricing Calculation:\n"
        f"$$Selling\\ Price = Cost\\ Price \\times (1 + \\frac{{Markup\\%}}{{100}})$$\n"
        f"$$Profit\\ Markup = {rand_fmt(cost)} \\times {markup}\\% = {rand_fmt(profit)}$$\n"
        f"$$Selling\\ Price = {rand_fmt(cost)} + {rand_fmt(profit)} = {rand_fmt(selling)}$$"
    )
    hint = f"Multiply the cost price by (1 + Markup % / 100) or calculate the Rand profit and add to cost."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 1, S01, pick(seed, v), "pricing_calculation", ["cost_plus_pricing", "selling_price_formula"])


# ----------------------------------------------------------------------------
# 02. Pricing: Calculate Cost Price from Selling Price and Markup %
# ----------------------------------------------------------------------------
S02 = "02_pricing_calculate_cost_from_selling_and_markup"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    cost = r.choice([200, 350, 400, 500, 650, 800])
    markup = r.choice([25, 50, 75, 100])
    selling = int(cost * (1 + markup / 100))
    margin = round(((selling - cost) / selling) * 100)
    
    spec = markup_vs_margin_scale_svg(r, cost, markup, margin, selling)
    
    q_text = (
        f"**{biz}** sells **{prod}** at a retail selling price of **{rand_fmt(selling)}**.\n"
        f"The business maintains a fixed markup of **{markup}%** on cost price.\n\n"
        f"Determine the **Cost Price** per unit of this merchandise."
    )
    correct = rand_fmt(cost)
    distractors = [
        rand_fmt(selling - int(selling * (markup / 100))),
        rand_fmt(cost + 75),
        rand_fmt(selling - markup),
    ]
    expl = (
        f"Cost Price Determination:\n"
        f"$$Cost\\ Price = \\frac{{Selling\\ Price}}{{1 + \\frac{{Markup\\%}}{{100}}}}$$\n"
        f"$$Cost\\ Price = \\frac{{{rand_fmt(selling)}}}{{{1 + markup / 100}}} = {rand_fmt(cost)}$$\n\n"
        f"*Common Error Warning:* Do NOT subtract {markup}% from the selling price, as markup is based on cost, not sales!"
    )
    hint = f"Divide the selling price by (1 + Markup/100) or multiply by (100 / (100 + Markup))."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 2, S02, pick(seed, v), "pricing_calculation", ["cost_price_from_selling", "markup_reverse_calculation"])


# ----------------------------------------------------------------------------
# 03. Pricing: Calculate Markup Percentage on Cost
# ----------------------------------------------------------------------------
S03 = "03_pricing_calculate_markup_percentage_on_cost"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    cost = r.choice([160, 250, 300, 400, 500])
    markup = r.choice([25, 30, 40, 50, 60, 75, 100])
    profit = int(cost * (markup / 100))
    selling = cost + profit
    margin = round((profit / selling) * 100)
    
    spec = markup_vs_margin_scale_svg(r, cost, markup, margin, selling)
    
    q_text = (
        f"A sales analysis of **{biz}** shows that **{prod}** is purchased for **{rand_fmt(cost)}** "
        f"and sold to customers for **{rand_fmt(selling)}**.\n\n"
        f"Calculate the **Markup Percentage on Cost Price**."
    )
    correct = f"{markup}%"
    distractors = [
        f"{margin}%",
        f"{markup + 15}%",
        f"{round((cost / selling) * 100)}%",
    ]
    expl = (
        f"Markup Percentage on Cost:\n"
        f"$$Gross\\ Profit = Selling\\ Price - Cost\\ Price = {rand_fmt(selling)} - {rand_fmt(cost)} = {rand_fmt(profit)}$$\n"
        f"$$Markup\\ (\\%) = \\frac{{Gross\\ Profit}}{{Cost\\ Price}} \\times 100$$\n"
        f"$$Markup\\ (\\%) = \\frac{{{rand_fmt(profit)}}}{{{rand_fmt(cost)}}} \\times 100 = {markup}\\%$$"
    )
    hint = f"Divide the gross profit (Selling - Cost) by the Cost Price, and multiply by 100."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 3, S03, pick(seed, v), "pricing_calculation", ["markup_percentage_calculation", "cost_basis_profit"])


# ----------------------------------------------------------------------------
# 04. Pricing: Gross Profit Margin % on Sales
# ----------------------------------------------------------------------------
S04 = "04_pricing_gross_profit_margin_on_sales"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    cost = r.choice([300, 400, 500, 600])
    selling = r.choice([500, 600, 750, 800, 1000])
    profit = selling - cost
    margin = round((profit / selling) * 100, 1)
    markup = round((profit / cost) * 100, 1)
    
    spec = markup_vs_margin_scale_svg(r, cost, int(markup), int(margin), selling)
    
    q_text = (
        f"**{biz}** sells **{prod}** for **{rand_fmt(selling)}**, having purchased it at a cost of **{rand_fmt(cost)}**.\n\n"
        f"Calculate the **Gross Profit Margin Percentage on Sales**."
    )
    correct = f"{margin}%"
    distractors = [
        f"{markup}%",
        f"{round(margin + 10, 1)}%",
        f"{round((cost / selling) * 100, 1)}%",
    ]
    expl = (
        f"Gross Profit Margin on Sales:\n"
        f"$$Gross\\ Profit = Selling\\ Price - Cost\\ Price = {rand_fmt(selling)} - {rand_fmt(cost)} = {rand_fmt(profit)}$$\n"
        f"$$Gross\\ Profit\\ Margin\\ (\\%) = \\frac{{Gross\\ Profit}}{{Selling\\ Price}} \\times 100$$\n"
        f"$$Gross\\ Profit\\ Margin\\ (\\%) = \\frac{{{rand_fmt(profit)}}}{{{rand_fmt(selling)}}} \\times 100 = {margin}\\%$$\n\n"
        f"*Note:* Margin expresses profit as a percentage of the selling price (revenue base)."
    )
    hint = f"Divide the gross profit (Selling - Cost) by the Selling Price, and multiply by 100."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 4, S04, pick(seed, v), "pricing_calculation", ["gross_profit_margin_on_sales", "margin_vs_markup"])


# ----------------------------------------------------------------------------
# 05. Pricing: Markup vs Margin Contrast
# ----------------------------------------------------------------------------
S05 = "05_pricing_markup_vs_margin_contrast"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    
    q_text = (
        f"In commercial retail pricing, why is the **Markup percentage on Cost** always strictly higher "
        f"than the **Gross Profit Margin percentage on Sales** for any profitable product?"
    )
    correct = (
        "Because Markup divides profit by the smaller base (Cost Price), "
        "whereas Margin divides the same profit by the larger base (Selling Price = Cost + Profit)."
    )
    distractors = [
        "Because South African tax law requires business markup to be doubled for VAT calculations.",
        "Because Margin includes delivery costs while Markup excludes all transport charges.",
        "There is no difference; markup and margin are identical percentages in accounting.",
    ]
    expl = (
        f"Mathematical Basis of Markup vs Margin:\n"
        f"- Markup divides Gross Profit by Cost: $Markup = \\frac{{Profit}}{{Cost}}$\n"
        f"- Margin divides Gross Profit by Selling Price: $Margin = \\frac{{Profit}}{{Selling}}$\n"
        f"Since Selling Price > Cost Price for any profitable item, dividing by the smaller denominator (Cost) "
        f"always yields a higher percentage than dividing by the larger denominator (Selling Price)."
    )
    hint = f"Look at the denominators: Cost is smaller than Selling Price, so dividing by Cost gives a higher percentage."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 5, S05, pick(seed, v), "pricing_theory", ["markup_vs_margin_comparison", "mathematical_basis_pricing"])


# ----------------------------------------------------------------------------
# 06. Pricing: Factors Influencing Price Setting
# ----------------------------------------------------------------------------
S06 = "06_pricing_factors_influencing_price_setting"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"When setting the retail selling prices for new stock lines at **{biz}**, "
        f"what three essential pieces of market and financial information must the business owner analyze?"
    )
    correct = (
        "1. The total cost of the product (cost floor);\n"
        "2. Competitors' prices for similar products in the local trading area;\n"
        "3. How much target customers are willing and able to pay (demand ceiling)."
    )
    distractors = [
        "1. The owner's personal mortgage bond; 2. The national petrol price; 3. The inflation rate in Europe.",
        "1. The amount of cash in the till; 2. The supplier's banking details; 3. The store's municipal rates.",
        "1. The colour of store shelving; 2. The number of till rolls used; 3. Historical depreciation on bakkies.",
    ]
    expl = (
        f"Pillars of Setting Selling Prices (CAPS Unit 3):\n"
        f"- **Cost Floor:** The price must be high enough to cover all product costs plus operating overheads to earn a net profit.\n"
        f"- **Competitor Benchmark:** Price must be low enough and competitive to attract buyers.\n"
        f"- **Customer Willingness:** Customer perceived value determines the maximum price customers will pay before switching to alternatives."
    )
    hint = f"The three pillars: Cost of product (minimum), Competitors' prices (benchmark), and Customer willingness to pay (maximum)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 6, S06, pick(seed, v), "pricing_theory", ["factors_influencing_pricing", "pricing_decision_framework"])


# ----------------------------------------------------------------------------
# 07. Pricing: Competitive Pricing Strategy
# ----------------------------------------------------------------------------
S07 = "07_pricing_competitive_pricing_strategy"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"Under what specific commercial condition can **{biz}** successfully charge a selling price "
        f"**higher than its direct competitors** without suffering a loss of market sales?"
    )
    correct = (
        "Only if the product or service offers superior quality, enhanced features, or greater convenience, "
        "and the business effectively communicates this additional benefit to customers."
    )
    distractors = [
        "If the owner simply needs extra personal drawings to pay for private holiday travel.",
        "If the business is located next to a municipal police station.",
        "Under no circumstances; charging more than competitors is strictly illegal under the Consumer Protection Act.",
    ]
    expl = (
        f"Competitive Pricing Strategy (CAPS Guidelines):\n"
        f"- If a business charges higher than the prevailing market price, customers will purchase from competitors.\n"
        f"- The only exception is when the business provides **differentiation** (superior quality, warranty, after-sales service, brand prestige) "
        f"and successfully educates the market on the added value."
    )
    hint = f"A business can charge higher only when it offers superior benefits and clearly communicates that extra value to customers."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 7, S07, pick(seed, v), "pricing_theory", ["competitive_pricing_strategy", "premium_pricing_differentiation"])


# ----------------------------------------------------------------------------
# 08. Pricing: Trade Discount Deduction
# ----------------------------------------------------------------------------
S08 = "08_pricing_trade_discount_deduction"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    catalogue_price = r.choice([1200, 1600, 2000, 2500, 3000])
    trade_disc = r.choice([10, 15, 20, 25])
    disc_amount = int(catalogue_price * (trade_disc / 100))
    net_price = catalogue_price - disc_amount
    
    cat_str = rand_fmt(catalogue_price)
    net_str = rand_fmt(net_price)
    disc_str = rand_fmt(disc_amount)
    
    q_text = (
        f"**{biz}** offers a **{trade_disc}% trade discount** on bulk purchases of **{prod}** "
        f"having a catalogue list price of **{cat_str}**.\n\n"
        f"Calculate the **Net Selling Price** to be invoiced and state how trade discount is recorded in the General Ledger."
    )
    correct = (
        f"Net Selling Price = {net_str}; trade discount ({disc_str}) is deducted directly on the invoice "
        f"and is NEVER recorded as a separate account in the General Ledger."
    )
    distractors = [
        f"Net Selling Price = {cat_str}; trade discount ({disc_str}) must be credited to Discount Received.",
        f"Net Selling Price = {net_str}; trade discount ({disc_str}) is debited to Discount Allowed in the General Ledger.",
        f"Net Selling Price = {rand_fmt(catalogue_price + disc_amount)}; trade discounts increase the selling price.",
    ]
    expl = (
        f"Trade Discount Accounting Rule:\n"
        f"- Trade discount is an immediate reduction from list price granted to traders or bulk buyers.\n"
        f"$$Net\\ Invoice\\ Price = Catalogue\\ Price \\times (1 - Trade\\ Discount\\%) = {cat_str} - {disc_str} = {net_str}$$\n"
        f"- **Crucial Accounting Rule:** Trade discount is NEVER recorded in the General Ledger; the transaction is entered strictly at the net invoiced amount ({net_str})."
    )
    hint = f"Trade discount is deducted on the invoice; only the net amount ({net_str}) is recorded in the books."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 8, S08, pick(seed, v), "pricing_calculation", ["trade_discount_deduction", "net_invoice_price_recording"])


# ----------------------------------------------------------------------------
# 09. Pricing: Cash Settlement Discount Incentive
# ----------------------------------------------------------------------------
S09 = "09_pricing_cash_settlement_discount_incentive"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"How does a **Cash Settlement Discount** (e.g. 5% within 10 days) differ fundamentally from a **Trade Discount** "
        f"in terms of purpose, timing, and recording in the accounting records of **{biz}**?"
    )
    correct = (
        "Trade discount is deducted immediately on the invoice to encourage bulk buying (never recorded in the ledger); "
        "cash discount is an incentive for prompt payment within a specified timeframe, recorded in Discount Allowed."
    )
    distractors = [
        "Trade discount is given only for cash sales; cash discount is granted only on credit purchases.",
        "Both discounts are recorded identically as operating expenses in the Cash Payments Journal.",
        "Cash discount is illegal under South African banking regulations, whereas trade discount is compulsory.",
    ]
    expl = (
        f"Trade Discount vs Cash Settlement Discount:\n"
        f"- **Trade Discount:** Granted at the point of sale for bulk buying. Deducted on the invoice; never enters the ledger.\n"
        f"- **Cash Settlement Discount:** Granted conditionally after the sale if the customer settles the account within credit terms (e.g. 30 days). Recorded as an expense (**Discount Allowed**) in the Cash Receipts Journal and General Ledger."
    )
    hint = f"Trade discount encourages bulk orders (invoice deduction); cash discount encourages fast payment (ledger entry)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 9, S09, pick(seed, v), "pricing_theory", ["trade_vs_cash_discount", "settlement_discount_terms"])


# ----------------------------------------------------------------------------
# 10. Pricing: Effect of Price Reductions and Markdowns
# ----------------------------------------------------------------------------
S10 = "10_pricing_effect_of_price_reductions_and_sales"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    prod = pick(r, PRODUCT_NAMES)
    cost = r.choice([200, 300, 400, 500])
    orig_selling = int(cost * 1.5)  # 50% markup
    markdown_pct = r.choice([20, 25, 30])
    sale_price = int(orig_selling * (1 - markdown_pct / 100))
    profit = sale_price - cost
    
    c_str = rand_fmt(cost)
    orig_str = rand_fmt(orig_selling)
    sale_str = rand_fmt(sale_price)
    prof_str = rand_fmt(profit)
    
    q_text = (
        f"**{biz}** holds slow-moving **{prod}** originally priced at **{orig_str}** (Cost price: **{c_str}**).\n"
        f"To clear stock, the owner marks down the retail price by **{markdown_pct}%**.\n\n"
        f"Calculate the **Discounted Sale Price** and the revised Gross Profit earned per unit."
    )
    correct = f"Discounted Sale Price = {sale_str}; Revised Gross Profit = {prof_str}."
    distractors = [
        f"Discounted Sale Price = {rand_fmt(orig_selling - cost)}; Revised Gross Profit = R0.",
        f"Discounted Sale Price = {sale_str}; Revised Gross Profit = {rand_fmt(orig_selling - cost)}.",
        f"Discounted Sale Price = {rand_fmt(cost)}; Revised Gross Profit = -{rand_fmt(cost // 2)}.",
    ]
    expl = (
        f"Markdown Calculation:\n"
        f"$$Sale\\ Price = Original\\ Price \\times (1 - \\frac{{Markdown\\%}}{{100}}) = {orig_str} \\times (1 - {markdown_pct / 100}) = {sale_str}$$\n"
        f"$$Revised\\ Gross\\ Profit = Sale\\ Price - Cost\\ Price = {sale_str} - {c_str} = {prof_str}$$\n\n"
        f"Markdowns reduce the profit margin per unit but accelerate inventory turnover and free up working capital."
    )
    hint = f"Subtract {markdown_pct}% from the original price to find the sale price, then subtract cost to find revised profit."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 10, S10, pick(seed, v), "pricing_calculation", ["price_markdown_calculation", "stock_clearance_margins"])


# ----------------------------------------------------------------------------
# 11. Pricing: Seasonal Promotions and Loss Leaders
# ----------------------------------------------------------------------------
S11 = "11_pricing_seasonal_promotions_and_loss_leaders"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"**{biz}** advertises 2-litre fresh milk and 2.5kg sugar at prices slightly below their wholesale cost price.\n\n"
        f"What is this marketing pricing strategy called, and what is its strategic accounting objective?"
    )
    correct = (
        "**Loss Leader strategy**: Selling high-demand staple goods below cost to attract customers into the store, "
        "anticipating that they will purchase other high-margin products that generate overall net profit."
    )
    distractors = [
        "**Price Dumping**: An illegal fraud scheme intended to avoid paying corporate income tax to SARS.",
        "**Cost-Plus Pricing**: Adding a 100% markup to all inventory lines to guarantee uniform margins.",
        "**Liquidation Pricing**: Mandatory court-ordered sale preceding bankruptcy.",
    ]
    expl = (
        f"Loss Leader Strategy:\n"
        f"- The business deliberately incurs a small loss or zero margin on a popular item (the 'leader').\n"
        f"- The objective is customer acquisition: foot traffic increases, leading customers to buy full-priced merchandise that more than offsets the loss."
    )
    hint = f"A loss leader is priced below cost to draw shoppers into the store to buy other profitable products."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 11, S11, pick(seed, v), "pricing_theory", ["loss_leader_strategy", "promotional_pricing_mechanics"])


# ----------------------------------------------------------------------------
# 12. Pricing: Target Profit and Required Sales Volume
# ----------------------------------------------------------------------------
S12 = "12_pricing_target_profit_and_required_sales_volume"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fc = r.choice([40000, 50000, 60000])
    target_profit = r.choice([20000, 30000, 40000])
    price = 100
    vc = 60
    contrib = price - vc  # R40 per unit
    req_units = (fc + target_profit) // contrib
    
    fc_str = rand_fmt(fc)
    tp_str = rand_fmt(target_profit)
    
    q_text = (
        f"**{biz}** has monthly fixed overhead costs of **{fc_str}**.\n"
        f"A product sells for **R100** per unit and has variable costs of **R60** per unit (Contribution: **R40** per unit).\n\n"
        f"How many units must the business sell in a month to achieve a **Target Operating Profit** of **{tp_str}**?"
    )
    correct = f"{req_units:,} units".replace(",", " ")
    distractors = [
        f"{fc // contrib:,} units".replace(",", " "),
        f"{(fc + target_profit) // price:,} units".replace(",", " "),
        f"{req_units + 500:,} units".replace(",", " "),
    ]
    expl = (
        f"Required Sales Volume for Target Profit:\n"
        f"$$Contribution\\ per\\ Unit = Selling\\ Price - Variable\\ Cost = R100 - R60 = R40$$\n"
        f"$$Required\\ Units = \\frac{{Fixed\\ Costs + Target\\ Profit}}{{Contribution\\ per\\ Unit}}$$\n"
        f"$$Required\\ Units = \\frac{{{fc_str} + {tp_str}}}{{R40}} = \\frac{{{rand_fmt(fc + target_profit)}}}{{R40}} = {correct}$$"
    )
    hint = f"Add Fixed Costs to Target Profit, then divide by the Unit Contribution (Selling Price - Variable Cost)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 12, S12, pick(seed, v), "pricing_calculation", ["target_profit_sales_volume", "cost_volume_profit_planning"])


# ----------------------------------------------------------------------------
# 13. Cost of Sales: Periodic Formula Calculation
# ----------------------------------------------------------------------------
S13 = "13_cost_of_sales_periodic_formula_calculation"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    open_stock = r.choice([45000, 60000, 75000])
    purchases = r.choice([180000, 220000, 260000])
    carriage = r.choice([8000, 12000, 15000])
    close_stock = r.choice([50000, 65000, 80000])
    cos = open_stock + purchases + carriage - close_stock
    
    os_str = rand_fmt(open_stock)
    p_str = rand_fmt(purchases)
    c_str = rand_fmt(carriage)
    cs_str = rand_fmt(close_stock)
    cos_str = rand_fmt(cos)
    
    q_text = (
        f"The trading figures for **{biz}** for the financial year ended 28 February 2026 are:\n"
        f"- Opening stock: **{os_str}**\n"
        f"- Net purchases: **{p_str}**\n"
        f"- Carriage on purchases (freight inwards): **{c_str}**\n"
        f"- Closing stock (physical stocktake count): **{cs_str}**\n\n"
        f"Calculate the **Cost of Sales** for the year."
    )
    correct = cos_str
    distractors = [
        rand_fmt(open_stock + purchases - close_stock),
        rand_fmt(cos + 20000),
        rand_fmt(purchases + carriage),
    ]
    expl = (
        f"Cost of Sales Equation (Periodic System):\n"
        f"$$Cost\\ of\\ Sales = Opening\\ Stock + Net\\ Purchases + Direct\\ Transport\\ Costs - Closing\\ Stock$$\n"
        f"$$Cost\\ of\\ Sales = {os_str} + {p_str} + {c_str} - {cs_str} = {cos_str}$$\n\n"
        f"Carriage on purchases is added because it is a direct acquisition expense required to bring stock to the store."
    )
    hint = f"Add Opening Stock + Purchases + Carriage on purchases, then subtract Closing Stock."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 13, S13, pick(seed, v), "cost_of_sales_calculation", ["cost_of_sales_formula", "periodic_inventory_determination"])


# ----------------------------------------------------------------------------
# 14. Inventory: Perpetual vs Periodic System
# ----------------------------------------------------------------------------
S14 = "14_inventory_perpetual_vs_periodic_system"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"When evaluating inventory control methods, what is the key operational distinction between the "
        f"**Perpetual Inventory System** and the **Periodic Inventory System** in **{biz}**?"
    )
    correct = (
        "Under the Perpetual system, inventory and Cost of Sales are updated continuously at every transaction; "
        "under the Periodic system, Cost of Sales is only calculated at year-end after a physical stock count."
    )
    distractors = [
        "Under the Perpetual system, trading stock is given away for free; under the Periodic system, customers pay cash.",
        "Under the Perpetual system, physical stocktakes are illegal; under the Periodic system, barcodes are compulsory.",
        "The Perpetual system applies only to service firms; the Periodic system applies only to multinational banks.",
    ]
    expl = (
        f"Perpetual vs Periodic Inventory:\n"
        f"- **Perpetual System:** Maintains continuous running ledger records of stock inflows and outflows. Cost of Sales is determined and debited at the exact moment each sale occurs (two-fold entry).\n"
        f"- **Periodic System:** Purchases are accumulated in a Purchases account. Cost of Sales is unknown during the year and must be computed at year-end using the formula: Opening Stock + Purchases - Closing Stock."
    )
    hint = f"Perpetual updates stock and Cost of Sales with every sale; Periodic only calculates Cost of Sales at year-end."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 14, S14, pick(seed, v), "inventory_theory", ["perpetual_vs_periodic_inventory", "stock_accounting_systems"])


# ----------------------------------------------------------------------------
# 15. Inventory: Rate of Stock Turnover Calculation
# ----------------------------------------------------------------------------
S15 = "15_inventory_rate_of_stock_turnover_calculation"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    avg_stock = r.choice([40000, 50000, 60000, 80000])
    turns = r.choice([4, 6, 8, 10, 12])
    cos = avg_stock * turns
    
    cos_str = rand_fmt(cos)
    avg_str = rand_fmt(avg_stock)
    
    q_text = (
        f"For the past financial year, **{biz}** recorded Cost of Sales of **{cos_str}** "
        f"and maintained an Average Trading Stock of **{avg_str}**.\n\n"
        f"Calculate the **Rate of Stock Turnover** (times per year)."
    )
    correct = f"{turns} times per year"
    distractors = [
        f"{turns + 3} times per year",
        f"{round(avg_stock / cos, 2)} times per year",
        f"{turns // 2} times per year",
    ]
    expl = (
        f"Rate of Stock Turnover Formula:\n"
        f"$$Stock\\ Turnover\\ Rate = \\frac{{Cost\\ of\\ Sales}}{{Average\\ Trading\\ Stock}}$$\n"
        f"$$Stock\\ Turnover\\ Rate = \\frac{{{cos_str}}}{{{avg_str}}} = {turns}\\ \\text{{times per year}}$$\n\n"
        f"This indicates that the business sold and replaced its average inventory {turns} times during the year. A higher turnover reduces holding costs."
    )
    hint = f"Divide Cost of Sales by Average Trading Stock."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 15, S15, pick(seed, v), "inventory_calculation", ["stock_turnover_rate", "inventory_velocity_analysis"])


# ----------------------------------------------------------------------------
# 16. Inventory: Holding Period (Days Stock on Hand)
# ----------------------------------------------------------------------------
S16 = "16_inventory_holding_period_days_on_hand"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cos = r.choice([365000, 730000])
    days = r.choice([30, 45, 60, 90])
    avg_stock = int((cos * days) / 365)
    
    cos_str = rand_fmt(cos)
    avg_str = rand_fmt(avg_stock)
    
    q_text = (
        f"The accounts of **{biz}** disclose Cost of Sales of **{cos_str}** "
        f"and Average Trading Stock of **{avg_str}**.\n\n"
        f"Calculate the **Stock Holding Period in Days** (days stock on hand, using 365 days)."
    )
    correct = f"{days} days"
    distractors = [
        f"{days + 20} days",
        f"{days * 2} days",
        f"{days - 10} days",
    ]
    expl = (
        f"Days Stock on Hand Formula:\n"
        f"$$Days\\ Stock\\ on\\ Hand = \\frac{{Average\\ Trading\\ Stock}}{{Cost\\ of\\ Sales}} \\times 365$$\n"
        f"$$Days\\ Stock\\ on\\ Hand = \\frac{{{avg_str}}}{{{cos_str}}} \\times 365 = {days}\\ \\text{{days}}$$\n\n"
        f"On average, goods remain in the storeroom for {days} days before being sold."
    )
    hint = f"Divide Average Stock by Cost of Sales and multiply by 365 days."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 16, S16, pick(seed, v), "inventory_calculation", ["days_stock_on_hand", "holding_period_calculation"])


# ----------------------------------------------------------------------------
# 17. Inventory Control: Minimum and Maximum Stock Levels
# ----------------------------------------------------------------------------
S17 = "17_inventory_control_minimum_and_maximum_stock_levels"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prod = pick(r, PRODUCT_NAMES)
    min_lvl = r.choice([100, 150, 200])
    max_lvl = min_lvl * r.choice([4, 5, 6])
    reorder_pt = min_lvl * 2
    spec = inventory_reorder_level_svg(r, max_lvl, reorder_pt, min_lvl)
    
    q_text = (
        f"In professional inventory control for **{prod}**, the storekeeper establishes:\n"
        f"- Minimum Stock Level: **{min_lvl} units**\n"
        f"- Maximum Stock Level: **{max_lvl} units**\n\n"
        f"What is the primary commercial danger of allowing stock to exceed the **Maximum Level**, "
        f"and what danger arises if stock falls below the **Minimum Level**?"
    )
    correct = (
        f"Exceeding Maximum ({max_lvl}): Ties up scarce working capital, increases storage costs, and risks spoilage/theft; "
        f"falling below Minimum ({min_lvl}): Risks stockouts, lost sales, and customer dissatisfaction."
    )
    distractors = [
        "Exceeding Maximum causes immediate bankruptcy; falling below Minimum creates taxable income for SARS.",
        "Exceeding Maximum violates labour union laws; falling below Minimum increases cash in the bank.",
        "There are no risks; holding infinite stock is always recommended for retail stores.",
    ]
    expl = (
        f"Stock Level Objectives (CAPS Unit 3):\n"
        f"- **Maximum Level ({max_lvl} units):** Upper threshold. Prevents over-investment in inventory, storage congestion, deterioration, and obsolescence.\n"
        f"- **Minimum Level ({min_lvl} units):** Safety buffer stock. Prevents stockout crises and lost customer goodwill during supplier delivery delays."
    )
    hint = f"Too much stock ties up cash and causes spoilage; too little stock causes stockouts and lost sales."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 17, S17, pick(seed, v), "inventory_theory", ["min_max_stock_levels", "inventory_holding_risks"])


# ----------------------------------------------------------------------------
# 18. Inventory Control: Re-order Point Calculation
# ----------------------------------------------------------------------------
S18 = "18_inventory_control_reorder_point_calculation"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    prod = pick(r, PRODUCT_NAMES)
    daily_usage = r.choice([15, 20, 25, 30])
    lead_time_days = r.choice([7, 10, 14])
    buffer_stock = r.choice([50, 80, 100])
    
    reorder_pt = (daily_usage * lead_time_days) + buffer_stock
    max_lvl = reorder_pt + 200
    spec = inventory_reorder_level_svg(r, max_lvl, reorder_pt, buffer_stock)
    
    q_text = (
        f"For **{prod}**, the warehouse manager gathers the following parameters:\n"
        f"- Maximum daily sales usage: **{daily_usage} units per day**\n"
        f"- Supplier delivery lead time: **{lead_time_days} days**\n"
        f"- Minimum safety buffer stock: **{buffer_stock} units**\n\n"
        f"Calculate the **Re-order Point (Re-order Level)** at which a new purchase order must be placed."
    )
    correct = f"{reorder_pt} units"
    distractors = [
        f"{daily_usage * lead_time_days} units",
        f"{reorder_pt + 50} units",
        f"{daily_usage * buffer_stock} units",
    ]
    expl = (
        f"Re-order Level Formula:\n"
        f"$$Re-order\\ Point = (Daily\\ Usage \\times Lead\\ Time) + Safety\\ Buffer\\ Stock$$\n"
        f"$$Lead\\ Time\\ Demand = {daily_usage} \\times {lead_time_days} = {daily_usage * lead_time_days}\\ \\text{{units}}$$\n"
        f"$$Re-order\\ Point = {daily_usage * lead_time_days} + {buffer_stock} = {reorder_pt}\\ \\text{{units}}$$\n\n"
        f"When physical stock drops to {reorder_pt} units, a new order must be placed immediately."
    )
    hint = f"Multiply daily usage by lead time days, then add the safety buffer stock."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 18, S18, pick(seed, v), "inventory_calculation", ["reorder_point_calculation", "lead_time_stock_replenishment"])


# ----------------------------------------------------------------------------
# 19. Inventory Control: Lead Time and Buffer Stock
# ----------------------------------------------------------------------------
S19 = "19_inventory_control_lead_time_and_buffer_stock"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    spec = inventory_reorder_level_svg(r, 600, 300, 100)
    
    q_text = (
        f"In managing store inventory at **{biz}**, what is the definition and function of **Lead Time**?"
    )
    correct = (
        "The time interval that elapses between placing an order with a supplier and the actual physical receipt "
        "and inspection of goods ready for sale on the store shelves."
    )
    distractors = [
        "The total time it takes for a customer to walk from the entrance of the store to the till.",
        "The number of hours store cashiers work before taking an unpaid lunch break.",
        "The warranty period during which damaged equipment can be returned to manufacturers.",
    ]
    expl = (
        f"Lead Time (CAPS Unit 3):\n"
        f"- **Definition:** The duration from order authorization to delivery and intake into the storeroom.\n"
        f"- Understanding lead time is critical because the business must maintain enough stock to satisfy customer demand during this waiting period."
    )
    hint = f"Lead time is the time between placing a purchase order and receiving the goods from the supplier."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 19, S19, pick(seed, v), "inventory_theory", ["lead_time_definition", "procurement_cycle"])


# ----------------------------------------------------------------------------
# 20. Inventory Control: Physical Stocktake and Shrinkage
# ----------------------------------------------------------------------------
S20 = "20_inventory_control_physical_stocktake_and_shrinkage"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    book_val = r.choice([85000, 120000, 160000, 210000])
    shrinkage = r.choice([3200, 4800, 6500, 8400])
    actual_val = book_val - shrinkage
    
    bv_str = rand_fmt(book_val)
    av_str = rand_fmt(actual_val)
    sh_str = rand_fmt(shrinkage)
    
    q_text = (
        f"At month-end, the perpetual inventory account of **{biz}** shows Trading Stock of **{bv_str}**.\n"
        f"A physical count of all merchandise on the shelves and storeroom reveals actual stock valued at **{av_str}**.\n\n"
        f"Calculate the **Trading Stock Deficit (Shrinkage)** and provide the double-entry adjustment required."
    )
    correct = (
        f"Trading Stock Deficit = {sh_str}; Debit: Trading Stock Deficit (Expense: -OE) | Credit: Trading Stock (Asset: -A) {sh_str}."
    )
    distractors = [
        f"Trading Stock Surplus = {sh_str}; Debit: Trading Stock | Credit: Profit on Stock {sh_str}.",
        f"Trading Stock Deficit = {sh_str}; Debit: Capital | Credit: Bank {sh_str}.",
        f"No entry is required because small theft differences are ignored under the Materiality principle.",
    ]
    expl = (
        f"Trading Stock Deficit (Shrinkage):\n"
        f"$$Deficit = Perpetual\\ Book\\ Value - Physical\\ Count\\ Value = {bv_str} - {av_str} = {sh_str}$$\n\n"
        f"Double-Entry Adjustment:\n"
        f"- **Debit:** Trading Stock Deficit (Operating Expense in Income Statement: -Owner's Equity {sh_str})\n"
        f"- **Credit:** Trading Stock (Reduces asset on Balance Sheet to match physical reality: -Assets {sh_str})."
    )
    hint = f"Subtract physical count from book value to find deficit. Debit Trading Stock Deficit (-OE), Credit Trading Stock (-A)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 20, S20, pick(seed, v), "inventory_calculation", ["trading_stock_deficit_shrinkage", "physical_stocktake_reconciliation"])


# ----------------------------------------------------------------------------
# 21. Inventory Control: Division of Duties
# ----------------------------------------------------------------------------
S21 = "21_inventory_control_internal_control_division_of_duties"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"To prevent inventory theft and stock falsification at **{biz}**, "
        f"why must the duties of **ordering goods**, **receiving goods at the delivery bay**, and **recording invoices in the ledger** "
        f"be strictly segregated among different employees?"
    )
    correct = (
        "Separation of duties ensures that no single individual controls an entire transaction from order to payment, "
        "preventing fictitious purchases, unauthorized deliveries, and fraudulent accounting cover-ups."
    )
    distractors = [
        "Because South African labour legislation forbids employees from doing more than one job per week.",
        "To ensure that delivery drivers are paid double wages for unloading trucks.",
        "Separation of duties is not necessary in retail; one trusted employee should manage all orders and cash.",
    ]
    expl = (
        f"Internal Control Principles (Division of Duties):\n"
        f"- If the same person orders, receives, and records goods, they could order goods for personal use, sign fictitious receiving notes, and hide the theft in the ledger.\n"
        f"- Segregation ensures independent checks and balances at every stage of the procurement cycle."
    )
    hint = f"Division of duties prevents fraud by ensuring no single person can order, receive, and approve payments alone."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 21, S21, pick(seed, v), "inventory_theory", ["segregation_of_duties_inventory", "fraud_prevention_controls"])


# ----------------------------------------------------------------------------
# 22. Inventory Control: Costs of Holding Stock
# ----------------------------------------------------------------------------
S22 = "22_inventory_control_costs_of_holding_stock"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    
    q_text = (
        f"What are the major **carrying (holding) costs** incurred by **{biz}** when it maintains excessively high levels of trading stock?"
    )
    correct = (
        "Warehouse storage rent, insurance premiums on stock, risk of damage and obsolescence, "
        "security costs, and opportunity cost of interest on working capital tied up in unsold inventory."
    )
    distractors = [
        "Company income tax paid to SARS and legal registration fees paid to the Companies Commission.",
        "Sales commissions paid to cashiers when goods remain unsold on shelves.",
        "Advertising costs incurred by wholesale suppliers in overseas countries.",
    ]
    expl = (
        f"Inventory Carrying Costs:\n"
        f"- **Direct Holding Costs:** Storage space, utility costs for refrigeration/lighting, stock insurance, security guards.\n"
        f"- **Risk Costs:** Breakage, pilferage, expiration of perishable goods, obsolescence.\n"
        f"- **Capital Cost:** Working capital locked in inventory cannot earn interest or be used to settle debts."
    )
    hint = f"Holding stock incurs storage rent, insurance, spoilage risks, and ties up cash that could earn interest."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 22, S22, pick(seed, v), "inventory_theory", ["costs_of_holding_stock", "working_capital_carrying_costs"])


# ----------------------------------------------------------------------------
# 23. Labour Costs: Unit of Work vs Unit of Time
# ----------------------------------------------------------------------------
S23 = "23_labour_costs_unit_of_work_vs_unit_of_time"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    
    q_text = (
        f"According to the Grade 10 Accounting curriculum (Unit 3), labour cost is analyzed from two perspectives:\n"
        f"1. **Labour cost by unit of work**\n"
        f"2. **Labour cost by unit of time**\n\n"
        f"How do these two perspectives differ in measuring employee expenses?"
    )
    correct = (
        "Labour cost by unit of work measures the total monthly expense of employing one worker; "
        "labour cost by unit of time measures the expense per effective productive hour of actual work."
    )
    distractors = [
        "Unit of work applies to salaried managers; unit of time applies exclusively to robots.",
        "Unit of work is paid in cash; unit of time is paid in trading stock vouchers.",
        "Unit of work excludes all taxes; unit of time includes only overtime bonuses.",
    ]
    expl = (
        f"Two Perspectives of Labour Cost (CAPS Unit 3):\n"
        f"- **Labour Cost by Unit of Work (Worker/Month):** Measures total monthly expense of employing a worker (basic wage + overtime + employer contributions like UIF and SDL).\n"
        f"- **Labour Cost by Unit of Time (Effective Hour):** Divides total employment cost by actual productive hours worked (excluding lunch, sick leave, and holidays) to determine true hourly productivity cost."
    )
    hint = f"Unit of work is the cost per worker per month; unit of time is the cost per productive hour of work."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 23, S23, pick(seed, v), "labour_theory", ["labour_cost_perspectives", "unit_of_work_vs_time"])


# ----------------------------------------------------------------------------
# 24. Labour Costs: Basic Wage Hourly Calculation
# ----------------------------------------------------------------------------
S24 = "24_labour_costs_basic_wage_hourly_calculation"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    rate = r.choice([35, 40, 45, 50, 60])
    hours = r.choice([160, 168, 172, 176])
    basic_wage = rate * hours
    uif = int(basic_wage * 0.01)
    net_wage = basic_wage - uif
    
    spec = wage_payslip_breakdown_svg(r, basic_wage, 0, basic_wage, uif, net_wage)
    
    q_text = (
        f"**{emp}** is employed as a general assistant at **{biz}**.\n"
        f"During March 2026, he worked **{hours} normal hours** at a basic rate of **R{rate} per hour**.\n\n"
        f"Calculate his **Normal Basic Wage** for the month."
    )
    correct = rand_fmt(basic_wage)
    distractors = [
        rand_fmt(basic_wage - 500),
        rand_fmt(basic_wage + rate * 10),
        rand_fmt(rate * 150),
    ]
    expl = (
        f"Basic Wage Calculation:\n"
        f"$$Basic\\ Wage = Normal\\ Hours\\ Worked \\times Normal\\ Hourly\\ Rate$$\n"
        f"$$Basic\\ Wage = {hours}\\ \\text{{hours}} \\times R{rate} = {rand_fmt(basic_wage)}$$"
    )
    hint = f"Multiply the normal hours worked ({hours}) by the hourly rate (R{rate})."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 24, S24, pick(seed, v), "labour_calculation", ["basic_wage_hourly_rate", "wage_register_computation"])


# ----------------------------------------------------------------------------
# 25. Labour Costs: Overtime Pay (Weekday 1.5x and Weekend 2.0x)
# ----------------------------------------------------------------------------
S25 = "25_labour_costs_overtime_pay_weekday_and_weekend"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    emp = pick(r, EMPLOYEE_NAMES)
    rate = r.choice([40, 50, 60])
    wk_hours = r.choice([10, 12, 15])
    sun_hours = r.choice([4, 6, 8])
    
    wk_pay = int(wk_hours * (rate * 1.5))
    sun_pay = int(sun_hours * (rate * 2.0))
    total_ot = wk_pay + sun_pay
    
    basic = rate * 160
    gross = basic + total_ot
    uif = int(gross * 0.01)
    net = gross - uif
    spec = wage_payslip_breakdown_svg(r, basic, total_ot, gross, uif, net)
    
    q_text = (
        f"**{emp}** earns a normal hourly wage of **R{rate}**.\n"
        f"Under South African labour law (BCEA), overtime is remunerated as follows:\n"
        f"- Normal overtime (weekdays): **1.5 times** normal rate ({wk_hours} hours worked)\n"
        f"- Sunday / Public holiday overtime: **2.0 times** normal rate ({sun_hours} hours worked)\n\n"
        f"Calculate the **Total Overtime Pay** earned by {emp}."
    )
    correct = rand_fmt(total_ot)
    distractors = [
        rand_fmt((wk_hours + sun_hours) * rate),
        rand_fmt(int((wk_hours + sun_hours) * rate * 1.5)),
        rand_fmt(total_ot + 200),
    ]
    expl = (
        f"Overtime Pay Breakdown:\n"
        f"1. Weekday Overtime (1.5x):\n"
        f"$$Rate = R{rate} \\times 1.5 = R{rate * 1.5:.0f}$$\n"
        f"$$Pay = {wk_hours}\\ \\text{{hrs}} \\times R{rate * 1.5:.0f} = {rand_fmt(wk_pay)}$$\n\n"
        f"2. Sunday Overtime (2.0x):\n"
        f"$$Rate = R{rate} \\times 2.0 = R{rate * 2.0:.0f}$$\n"
        f"$$Pay = {sun_hours}\\ \\text{{hrs}} \\times R{rate * 2.0:.0f} = {rand_fmt(sun_pay)}$$\n\n"
        f"$$Total\\ Overtime = {rand_fmt(wk_pay)} + {rand_fmt(sun_pay)} = {rand_fmt(total_ot)}$$"
    )
    hint = f"Calculate weekday overtime at rate x 1.5 and Sunday overtime at rate x 2.0, then add them together."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 25, S25, pick(seed, v), "labour_calculation", ["overtime_wage_calculation", "bcea_overtime_rates"])


# ============================================================================
# ARCHETYPES 01-25 REGISTRY MAPPING
# ============================================================================

BUILDERS_01_25: Dict[str, Callable[..., Dict[str, Any]]] = {
    S01: builder_01,
    S02: builder_02,
    S03: builder_03,
    S04: builder_04,
    S05: builder_05,
    S06: builder_06,
    S07: builder_07,
    S08: builder_08,
    S09: builder_09,
    S10: builder_10,
    S11: builder_11,
    S12: builder_12,
    S13: builder_13,
    S14: builder_14,
    S15: builder_15,
    S16: builder_16,
    S17: builder_17,
    S18: builder_18,
    S19: builder_19,
    S20: builder_20,
    S21: builder_21,
    S22: builder_22,
    S23: builder_23,
    S24: builder_24,
    S25: builder_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

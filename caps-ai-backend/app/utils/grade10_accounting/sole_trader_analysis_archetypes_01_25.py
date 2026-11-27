"""Grade 10 Accounting Term 3 Topic 1: Sole Trader Analysis - Archetypes 01 to 25.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 3/01. Analysis and Interpretation of financial statements of a sole trader.md
Subskills 01 to 25:
- 01 to 10: Profitability Ratios (Gross Profit & Mark-up)
  * 01: Percentage gross profit on sales (turnover): (Gross Profit / Sales) x 100
  * 02: Percentage gross profit on cost of sales (markup %): (Gross Profit / Cost of Sales) x 100
  * 03: Mathematical conversion between markup on cost and margin on sales
  * 04: Evaluating deviation from budgeted markup policy (discounts, clearance, shrinkage)
  * 05: Percentage operating expenses on turnover: (Operating Expenses / Sales) x 100
  * 06: Operating profit on turnover: (Operating Profit / Sales) x 100
  * 07: Net profit on turnover: (Net Profit / Sales) x 100
  * 08: Diagnostic analysis of expense percentage increases (overhead cost control)
  * 09: Comparing profitability percentages year-on-year (operational efficiency trends)
  * 10: Remedial strategies to improve profitability without sacrificing sales volume
- 11 to 20: Liquidity Ratios (Current & Acid Test)
  * 11: Definition and importance of liquidity in sole trader businesses
  * 12: Current ratio calculation: Current Assets : Current Liabilities
  * 13: Current ratio norm/benchmark (2:1 or 1.5:1) interpretation and significance
  * 14: Acid test ratio (Quick ratio) calculation: (CA - Inventory) : CL
  * 15: Acid test ratio norm (1:1) interpretation and why inventory is excluded
  * 16: Analyzing high Current ratio vs poor Acid test ratio (overstocking diagnostic)
  * 17: Impact of bank overdraft on liquidity ratios (short-term debt pressure)
  * 18: Debtors collection delays and cash starvation impact on liquidity
  * 19: Short-term strategies to improve liquidity (stock clearance, factoring, credit terms)
  * 20: Differentiating working capital (CA - CL) from liquidity ratios
- 21 to 25: Solvency Foundations
  * 21: Definition of solvency: total assets exceeding total liabilities (TA > TL)
  * 22: Solvency ratio calculation: Total Assets : Total Liabilities
  * 23: Solvency ratio benchmark/norm (> 1:1, ideally > 2:1) and risk of insolvency
  * 24: Technical insolvency vs bankruptcy: negative equity (TL > TA)
  * 25: Distinguishing Solvency (long-term viability) from Liquidity (short-term capability)
"""

from __future__ import annotations
import random
from typing import Any, Dict, List

from .sole_trader_analysis_common import (
    BUSINESS_NAMES,
    OWNER_NAMES,
    INDUSTRY_TYPES,
    QItem,
    T,
    pick,
    finish,
    rand_fmt,
    ratio_fmt,
    pct_fmt,
    build_financial_ratios_dashboard_svg,
    build_liquidity_ratios_comparison_svg,
    build_solvency_balance_scale_svg,
    build_markup_vs_margin_scale_svg,
)


# ============================================================================
# ARCHETYPES 01–10: PROFITABILITY RATIOS (GROSS PROFIT & MARK-UP)
# ============================================================================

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


def archetype_01_pct_gp_on_turnover(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales = r.randint(40, 80) * 10000
    cost_of_sales = int(sales * 0.6)
    gross_profit = sales - cost_of_sales
    gp_pct = (gross_profit / sales) * 100
    diag = build_markup_vs_margin_scale_svg(r, cost_of_sales, (gross_profit / cost_of_sales) * 100, gp_pct, sales)

    q_text = (
        f"The Income Statement of {biz} reflects the following trading results for the financial year:\n"
        f"- Sales (Turnover): {rand_fmt(sales)}\n"
        f"- Cost of Sales: {rand_fmt(cost_of_sales)}\n"
        f"- Gross Profit: {rand_fmt(gross_profit)}\n\n"
        f"Calculate the percentage Gross Profit on Turnover (Sales)."
    )
    correct = pct_fmt(gp_pct)
    distractors = [
        pct_fmt((gross_profit / cost_of_sales) * 100),
        pct_fmt(gp_pct - 10.0),
        pct_fmt((cost_of_sales / sales) * 100),
    ]
    expl = (
        f"Percentage Gross Profit on Turnover = (Gross Profit / Sales) * 100 = "
        f"({rand_fmt(gross_profit)} / {rand_fmt(sales)}) * 100 = {pct_fmt(gp_pct)}."
    )
    hint = "Divide Gross Profit by Sales (Turnover) and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 1, "01_pct_gross_profit_on_turnover", item, "mcq", ["gross_profit_on_turnover"])


def archetype_02_pct_gp_on_cost_of_sales(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost = r.randint(30, 60) * 10000
    markup = r.choice([25.0, 33.3, 50.0, 60.0, 75.0, 100.0])
    gross_profit = int(cost * (markup / 100))
    sales = cost + gross_profit
    margin_pct = (gross_profit / sales) * 100
    diag = build_markup_vs_margin_scale_svg(r, cost, markup, margin_pct, sales)

    q_text = (
        f"At {biz}, the accounting records show:\n"
        f"- Sales: {rand_fmt(sales)}\n"
        f"- Cost of Sales: {rand_fmt(cost)}\n"
        f"- Gross Profit: {rand_fmt(gross_profit)}\n\n"
        f"Calculate the percentage Gross Profit on Cost of Sales (the actual mark-up percentage achieved)."
    )
    correct = pct_fmt(markup)
    distractors = [
        pct_fmt(margin_pct),
        pct_fmt(markup - 15.0),
        pct_fmt(markup + 20.0),
    ]
    expl = (
        f"Percentage Gross Profit on Cost of Sales = (Gross Profit / Cost of Sales) * 100 = "
        f"({rand_fmt(gross_profit)} / {rand_fmt(cost)}) * 100 = {pct_fmt(markup)}."
    )
    hint = "Divide Gross Profit by Cost of Sales and multiply by 100 to determine the markup percentage."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 2, "02_pct_gross_profit_on_cost_of_sales", item, "mcq", ["markup_on_cost_of_sales"])


def archetype_03_markup_vs_margin_conversion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    markup = r.choice([25.0, 50.0, 100.0])
    margin = (markup / (100 + markup)) * 100
    diag = build_markup_vs_margin_scale_svg(r, 1000, markup, margin, int(1000 * (1 + markup / 100)))

    q_text = (
        f"{biz} applies a uniform profit mark-up of {pct_fmt(markup)} on the cost price of all merchandise.\n\n"
        f"What is the equivalent percentage Gross Profit Margin calculated on Sales (Turnover)?"
    )
    correct = f"{pct_fmt(margin)} on Sales (Turnover)"
    distractors = [
        f"{pct_fmt(markup)} on Sales (Turnover)",
        f"{pct_fmt(margin + 10.0)} on Sales (Turnover)",
        f"{pct_fmt(markup * 2)} on Sales (Turnover)",
    ]
    expl = (
        f"If markup on cost is {pct_fmt(markup)}, then for Cost = 100 and Profit = {markup:.0f}, Selling Price = {100 + markup:.0f}. "
        f"The margin on sales = ({markup:.0f} / {100 + markup:.0f}) * 100 = {pct_fmt(margin)}."
    )
    hint = "Formula: Margin on Sales = Markup / (100 + Markup) * 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 3, "03_markup_vs_margin_conversion", item, "mcq", ["markup_margin_conversion"])


def archetype_04_deviation_budgeted_markup(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    target_markup = 50.0
    actual_markup = r.choice([38.0, 41.5, 43.0])
    diag = build_markup_vs_margin_scale_svg(r, 500000, actual_markup, (actual_markup / (100 + actual_markup)) * 100, int(500000 * (1 + actual_markup / 100)))

    q_text = (
        f"{biz} maintains an official pricing policy to add a fixed {pct_fmt(target_markup)} mark-up on cost. "
        f"However, the year-end financial statements show that the actual achieved mark-up on cost was only {pct_fmt(actual_markup)}.\n\n"
        f"Which combination of operational factors explains why the actual mark-up was lower than policy?"
    )
    correct = (
        "Trade discounts granted to bulk buyers, seasonal clearance mark-downs on slow-moving inventory, "
        "and unrecorded inventory shrinkage/theft in the retail store."
    )
    distractors = [
        "A sudden reduction in commercial bank prime interest rates and lower advertising expenditure.",
        "An increase in the personal capital contributions invested by the sole proprietor.",
        "Suppliers offering higher cash settlement discounts for prompt 10-day invoice payments.",
    ]
    expl = (
        "Actual markup drops below policy when selling prices are discounted (trade discounts, seasonal promotions) "
        "or when cost of sales increases without generating sales revenue (theft, shrinkage, damaged goods write-offs)."
    )
    hint = "Discounts, promotional price reductions, and inventory shrinkage depress the actual achieved markup."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 4, "04_deviation_budgeted_markup_reasons", item, "mcq", ["markup_deviation_reasons"])


def archetype_05_pct_operating_expenses_turnover(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales = r.randint(50, 90) * 10000
    exp_pct = r.choice([16.0, 18.5, 20.0, 22.5, 25.0])
    opex = int(sales * (exp_pct / 100))
    diag = build_financial_ratios_dashboard_svg(r, 45.0, 45.0 - exp_pct, 2.1, 1.2, 2.5, 22.0)

    q_text = (
        f"At {biz}, the Income Statement reflects:\n"
        f"- Turnover (Sales): {rand_fmt(sales)}\n"
        f"- Total Operating Expenses (Rent, Salaries, Utilities, Insurance): {rand_fmt(opex)}\n\n"
        f"Calculate the percentage Operating Expenses on Turnover."
    )
    correct = pct_fmt(exp_pct)
    distractors = [
        pct_fmt(exp_pct + 8.0),
        pct_fmt(exp_pct - 5.0),
        pct_fmt(100.0 - exp_pct),
    ]
    expl = (
        f"Percentage Operating Expenses on Turnover = (Operating Expenses / Turnover) * 100 = "
        f"({rand_fmt(opex)} / {rand_fmt(sales)}) * 100 = {pct_fmt(exp_pct)}."
    )
    hint = "Divide Total Operating Expenses by Sales (Turnover) and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 5, "05_pct_operating_expenses_on_turnover", item, "mcq", ["operating_expenses_on_turnover"])


def archetype_06_pct_operating_profit_turnover(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales = r.randint(60, 100) * 10000
    gp = int(sales * 0.45)
    opex = int(sales * 0.22)
    opprof = gp - opex
    opprof_pct = (opprof / sales) * 100
    diag = build_financial_ratios_dashboard_svg(r, 45.0, opprof_pct, 2.0, 1.1, 2.8, 25.0)

    q_text = (
        f"For the year ended 28 February, the records of {biz} show:\n"
        f"- Turnover: {rand_fmt(sales)}\n"
        f"- Gross Profit: {rand_fmt(gp)}\n"
        f"- Operating Expenses: {rand_fmt(opex)}\n"
        f"- Operating Profit: {rand_fmt(opprof)}\n\n"
        f"Calculate the percentage Operating Profit on Turnover."
    )
    correct = pct_fmt(opprof_pct)
    distractors = [
        pct_fmt((gp / sales) * 100),
        pct_fmt((opex / sales) * 100),
        pct_fmt(opprof_pct - 5.0),
    ]
    expl = (
        f"Percentage Operating Profit on Turnover = (Operating Profit / Turnover) * 100 = "
        f"({rand_fmt(opprof)} / {rand_fmt(sales)}) * 100 = {pct_fmt(opprof_pct)}."
    )
    hint = "Divide Operating Profit by Turnover (Sales) and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 6, "06_pct_operating_profit_on_turnover", item, "mcq", ["operating_profit_on_turnover"])


def archetype_07_pct_net_profit_turnover(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales = r.randint(50, 90) * 10000
    net_prof_pct = r.choice([12.0, 15.0, 18.0, 21.0])
    net_profit = int(sales * (net_prof_pct / 100))
    diag = build_financial_ratios_dashboard_svg(r, 40.0, net_prof_pct, 2.2, 1.3, 3.1, 28.0)

    q_text = (
        f"The audited financial statements of {biz} indicate:\n"
        f"- Sales: {rand_fmt(sales)}\n"
        f"- Net Profit for the year: {rand_fmt(net_profit)}\n\n"
        f"Calculate the percentage Net Profit on Turnover."
    )
    correct = pct_fmt(net_prof_pct)
    distractors = [
        pct_fmt(net_prof_pct + 10.0),
        pct_fmt(net_prof_pct - 4.5),
        pct_fmt((sales / net_profit)),
    ]
    expl = (
        f"Percentage Net Profit on Turnover = (Net Profit / Sales) * 100 = "
        f"({rand_fmt(net_profit)} / {rand_fmt(sales)}) * 100 = {pct_fmt(net_prof_pct)}."
    )
    hint = "Divide Net Profit by Sales (Turnover) and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 7, "07_pct_net_profit_on_turnover", item, "mcq", ["net_profit_on_turnover"])


def archetype_08_diagnostic_expense_increase(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    y1_exp = 16.5
    y2_exp = 24.8
    diag = build_financial_ratios_dashboard_svg(r, 42.0, 42.0 - y2_exp, 1.8, 0.9, 2.2, 16.0)

    q_text = (
        f"At {biz}, the percentage Operating Expenses on Turnover increased sharply from {pct_fmt(y1_exp)} in 2023 "
        f"to {pct_fmt(y2_exp)} in 2024, causing net profit margins to decline despite higher sales.\n\n"
        f"What operational diagnosis should management draw from this indicator trend?"
    )
    correct = (
        "Operating costs (e.g. municipal electricity, commercial rent, vehicle fuel, and advertising) "
        "have escalated out of proportion to sales growth, indicating poor internal expense control."
    )
    distractors = [
        "The business has reduced its selling prices and increased its trade discounts.",
        "Credit customers are paying their accounts faster than in previous years.",
        "The sole proprietor has eliminated all personal drawings from the business.",
    ]
    expl = (
        "An increase in the operating expense percentage indicates that overhead expenses are growing faster than turnover. "
        "Management must perform variance analysis on individual expense accounts (utilities, rent, repairs) to restore control."
    )
    hint = "A rising expense percentage signals that overhead costs are growing faster than sales revenue."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 8, "08_diagnostic_expense_percentage_increase", item, "mcq", ["expense_control_diagnostic"])


def archetype_09_year_on_year_profitability(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gp1 = 38.0
    gp2 = 42.5
    np1 = 14.0
    np2 = 19.5
    diag = build_financial_ratios_dashboard_svg(r, gp2, np2, 2.2, 1.3, 3.2, 26.0)

    q_text = (
        f"Comparative financial indicators of {biz} over two consecutive years reveal:\n"
        f"- % Gross Profit on Turnover: increased from {pct_fmt(gp1)} to {pct_fmt(gp2)}\n"
        f"- % Net Profit on Turnover: increased from {pct_fmt(np1)} to {pct_fmt(gp2)}\n"
        f"- % Operating Expenses on Turnover: decreased from 24,0% to 23,0%\n\n"
        f"How should the sole proprietor evaluate this operational performance trend?"
    )
    correct = (
        "Highly favorable; the business improved gross margins while simultaneously curbing overhead expenses, "
        "reflecting superior purchasing efficiency and sound operational cost control."
    )
    distractors = [
        "Unfavorable; higher profit percentages indicate that the enterprise is nearing corporate insolvency.",
        "Neutral; profit percentages have no relationship with the financial health of a sole trader.",
        "Unfavorable; the business should maintain lower selling prices so that net profit is minimized.",
    ]
    expl = (
        "Rising gross profit and net profit percentages combined with a declining expense ratio demonstrate "
        "improving profitability and effective cost management."
    )
    hint = "Increasing gross and net margins coupled with declining expense ratios indicate excellent performance."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 9, "09_year_on_year_profitability_trends", item, "mcq", ["profitability_trends"])


def archetype_10_remedial_profitability_strategies(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_financial_ratios_dashboard_svg(r, 32.0, 8.5, 1.7, 0.8, 1.9, 11.0)

    q_text = (
        f"{biz} is facing declining profit margins in a highly competitive retail market.\n\n"
        f"Which strategic remedial action will sustainably improve business profitability without driving away price-sensitive customers?"
    )
    correct = (
        "Negotiate volume discounts and better trade terms with primary suppliers to lower Cost of Sales, "
        "and audit operating overheads (e.g. energy efficiency, reducing wastage) to trim operating expenses."
    )
    distractors = [
        "Arbitrarily raise all retail selling prices by 100% across the board without communicating added value.",
        "Cease recording cost of sales in the accounting ledger so that gross profit appears higher.",
        "Refuse to pay municipal rates and staff salaries to eliminate operating overheads.",
    ]
    expl = (
        "In competitive markets, simply raising prices leads to lost sales. Sustainable profit improvement focuses on: "
        "1. Lowering purchasing costs (better supplier terms), and 2. Eliminating internal waste and controlling overheads."
    )
    hint = "Sustainable profitability improves by negotiating better supplier costs and cutting internal operational waste."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 10, "10_remedial_profitability_strategies", item, "mcq", ["profitability_remedial_actions"])


# ============================================================================
# ARCHETYPES 11–20: LIQUIDITY RATIOS (CURRENT & ACID TEST)
# ============================================================================

def archetype_11_liquidity_concept(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 300000, 150000, 120000, 2.0, 1.2)

    q_text = (
        f"In financial analysis, what does the term 'Liquidity' evaluate regarding the financial position of {biz}?"
    )
    correct = (
        "The ability of the business to pay its short-term debts (current liabilities) promptly as they fall due "
        "using its available short-term assets (current assets)."
    )
    distractors = [
        "The total amount of money the sole proprietor has invested in long-term land and commercial buildings.",
        "The probability that the enterprise will expand operations into foreign export markets within ten years.",
        "The statutory percentage of Value Added Tax paid to the South African Revenue Service.",
    ]
    expl = (
        "Liquidity measures short-term financial strength: whether the enterprise has sufficient liquid current assets "
        "(bank, debtors, cash) to settle current obligations (creditors, overdraft, short-term debt) without delay."
    )
    hint = "Liquidity evaluates short-term debt-paying ability using short-term current assets."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 11, "11_liquidity_concept_and_importance", item, "mcq", ["liquidity_concept"])


def archetype_12_current_ratio_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cl = r.randint(15, 30) * 10000
    ratio_val = r.choice([1.8, 2.0, 2.2, 2.4, 2.5])
    ca = int(cl * ratio_val)
    stock = int(ca * 0.45)
    diag = build_liquidity_ratios_comparison_svg(r, ca, cl, stock, ratio_val, (ca - stock) / cl)

    q_text = (
        f"The Statement of Financial Position of {biz} shows the following balances on 28 February:\n"
        f"- Total Current Assets: {rand_fmt(ca)}\n"
        f"- Total Current Liabilities: {rand_fmt(cl)}\n\n"
        f"Calculate the Current Ratio for {biz}."
    )
    correct = ratio_fmt(ratio_val)
    distractors = [
        ratio_fmt(ratio_val - 0.7),
        ratio_fmt(ratio_val + 0.8),
        ratio_fmt(1.0, ratio_val),
    ]
    expl = (
        f"Current Ratio = Current Assets : Current Liabilities = "
        f"{rand_fmt(ca)} / {rand_fmt(cl)} = {ratio_fmt(ratio_val)}."
    )
    hint = "Divide Total Current Assets by Total Current Liabilities and express as x : 1."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 12, "12_current_ratio_calculation", item, "mcq", ["current_ratio_calculation"])


def archetype_13_current_ratio_benchmark(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cr_val = r.choice([2.1, 2.3])
    diag = build_liquidity_ratios_comparison_svg(r, int(100000 * cr_val), 100000, 80000, cr_val, 1.3)

    q_text = (
        f"The Current Ratio of {biz} is calculated as {ratio_fmt(cr_val)}.\n\n"
        f"How is this ratio interpreted against standard South African commercial norms?"
    )
    correct = (
        f"Favorable and compliant with the standard 2 : 1 benchmark; for every R1 of short-term debt owed, "
        f"the business possesses {rand_fmt(cr_val).replace('R', 'R')} of current assets to cover it."
    )
    distractors = [
        "Dangerous and insolvent; current assets should always be less than current liabilities.",
        "Unfavorable; sole traders are legally mandated to maintain a current ratio of exactly 10 : 1.",
        "Incomplete; the current ratio cannot be interpreted without first converting it into a percentage markup.",
    ]
    expl = (
        f"The standard commercial norm for the Current Ratio is 2 : 1 (or 1.5 : 1 in fast-turning retail). "
        f"A ratio of {ratio_fmt(cr_val)} indicates that the business has adequate working capital buffer to meet short-term commitments."
    )
    hint = "The standard benchmark norm for the Current Ratio is 2 : 1."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 13, "13_current_ratio_benchmark_interpretation", item, "mcq", ["current_ratio_benchmark"])


def archetype_14_acid_test_ratio_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cl = r.randint(20, 35) * 10000
    atr_val = r.choice([0.8, 1.0, 1.1, 1.2, 1.4])
    quick_assets = int(cl * atr_val)
    stock = r.randint(12, 22) * 10000
    ca = quick_assets + stock
    cr_val = ca / cl
    diag = build_liquidity_ratios_comparison_svg(r, ca, cl, stock, cr_val, atr_val)

    q_text = (
        f"Extract from the Balance Sheet of {biz} on 31 December:\n"
        f"- Total Current Assets: {rand_fmt(ca)}\n"
        f"- Trading Stock (Inventory): {rand_fmt(stock)}\n"
        f"- Total Current Liabilities: {rand_fmt(cl)}\n\n"
        f"Calculate the Acid Test Ratio (Quick Ratio)."
    )
    correct = ratio_fmt(atr_val)
    distractors = [
        ratio_fmt(cr_val),
        ratio_fmt(atr_val - 0.4),
        ratio_fmt(atr_val + 0.5),
    ]
    expl = (
        f"Acid Test Ratio = (Current Assets - Inventory) : Current Liabilities = "
        f"({rand_fmt(ca)} - {rand_fmt(stock)}) / {rand_fmt(cl)} = {rand_fmt(quick_assets)} / {rand_fmt(cl)} = {ratio_fmt(atr_val)}."
    )
    hint = "Subtract Trading Stock from Current Assets, then divide by Current Liabilities."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 14, "14_acid_test_ratio_calculation", item, "mcq", ["acid_test_ratio_calculation"])


def archetype_15_acid_test_norm_inventory_exclusion(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 280000, 140000, 140000, 2.0, 1.0)

    q_text = (
        f"Why is Trading Stock (Inventory) intentionally excluded from Current Assets when calculating "
        f"the Acid Test Ratio for {biz}?"
    )
    correct = (
        "Trading stock is the least liquid current asset; it must first be sold (which takes time) and cash collected "
        "from debtors, plus it carries risks of theft, damage, or obsolescence."
    )
    distractors = [
        "Trading stock is classified as a long-term non-current asset on the Balance Sheet.",
        "The South African Revenue Service prohibits counting inventory in any financial statement.",
        "Trading stock has zero monetary value under South African GAAP.",
    ]
    expl = (
        "Trading stock cannot be immediately used to settle urgent debts. It must find buyers, may have to be sold on credit, "
        "and risks damage or obsolescence. The Acid Test measures immediate liquidity without relying on future sales."
    )
    hint = "Inventory is excluded because it takes time to sell and convert into ready cash."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 15, "15_acid_test_norm_inventory_exclusion", item, "mcq", ["acid_test_inventory_exclusion"])


def archetype_16_high_current_poor_acid_test(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cr_val = 3.2
    atr_val = 0.4
    cl = 200000
    ca = int(cl * cr_val)
    stock = ca - int(cl * atr_val)
    diag = build_liquidity_ratios_comparison_svg(r, ca, cl, stock, cr_val, atr_val)

    q_text = (
        f"Financial analysis of {biz} reveals:\n"
        f"- Current Ratio: {ratio_fmt(cr_val)}\n"
        f"- Acid Test Ratio: {ratio_fmt(atr_val)}\n\n"
        f"What serious operational and liquidity problem does this stark contrast indicate?"
    )
    correct = (
        "Severe overstocking; the business has tied up excessive working capital in unsold inventory ({rand_fmt(stock)}), "
        "leaving insufficient cash and debtors to settle short-term debts."
    )
    distractors = [
        "The business has zero liabilities and should immediately borrow R5 000 000 from a commercial bank.",
        "Trade debtors are paying their accounts too quickly, creating excess cash balances in the bank.",
        "The sole proprietor has failed to declare personal income tax to SARS.",
    ]
    expl = (
        f"A strong Current Ratio ({ratio_fmt(cr_val)}) combined with an alarming Acid Test Ratio ({ratio_fmt(atr_val)}) proves that "
        f"almost all current assets are tied up in unsold trading stock. If creditors demand payment, the business faces a cash crisis."
    )
    hint = "A wide gap between Current Ratio and Acid Test Ratio indicates excessive capital locked up in inventory."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 16, "16_high_current_vs_poor_acid_test_diagnostic", item, "mcq", ["overstocking_liquidity_gap"])


def archetype_17_bank_overdraft_liquidity_impact(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    od_amt = r.randint(40, 80) * 1000
    diag = build_liquidity_ratios_comparison_svg(r, 220000, 180000, 90000, 1.2, 0.7)

    q_text = (
        f"{biz} relies on a commercial bank overdraft facility of {rand_fmt(od_amt)} to fund daily payroll.\n\n"
        f"How does an escalating bank overdraft balance affect the enterprise's liquidity indicators and risk profile?"
    )
    correct = (
        "It increases Current Liabilities, directly lowering both the Current Ratio and Acid Test Ratio, while exposing "
        "the business to high finance interest costs and immediate repayment recall risk by the bank."
    )
    distractors = [
        "It increases Non-Current Assets and improves the business's long-term solvency ratio.",
        "It converts current liabilities into permanent tax-free owner's equity.",
        "It eliminates the necessity of preparing monthly bank reconciliation statements.",
    ]
    expl = (
        "A bank overdraft is a Current Liability payable on demand. A rising overdraft inflates current liabilities, "
        "depresses liquidity ratios, drains profits via prime overdraft interest, and creates vulnerability if the bank cancels the facility."
    )
    hint = "Bank overdraft is a Current Liability that worsens liquidity ratios and carries recall risk."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 17, "17_bank_overdraft_impact_on_liquidity", item, "mcq", ["overdraft_liquidity_risk"])


def archetype_18_debtor_collection_liquidity_impact(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    debtors_bal = r.randint(15, 30) * 10000
    diag = build_liquidity_ratios_comparison_svg(r, 350000, 200000, 100000, 1.75, 1.25)

    q_text = (
        f"At {biz}, outstanding Debtors Control balances have grown to {rand_fmt(debtors_bal)}, with an average collection "
        f"period stretching to 68 days (compared to agreed 30-day terms).\n\n"
        f"How does poor debtor collection adversely impact enterprise liquidity?"
    )
    correct = (
        "It starves the business of operating cash inflows, forcing the enterprise to delay payments to trade creditors "
        "or incur expensive bank overdraft debt to meet daily obligations."
    )
    distractors = [
        "It automatically reduces Cost of Sales on the Income Statement.",
        "It increases the enterprise's physical trading stock on the warehouse shelves.",
        "It converts trade receivables into fixed property and equipment.",
    ]
    expl = (
        "When debtors take 68 days instead of 30 days to pay, cash is trapped in receivables. The business cannot pay suppliers "
        "on time, misses settlement discounts, and may be forced into an emergency overdraft."
    )
    hint = "Delayed debtor collections trap cash in receivables, starving the business of operating liquidity."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 18, "18_debtor_collection_impact_on_liquidity", item, "mcq", ["debtor_collection_liquidity"])


def archetype_19_short_term_liquidity_improvement(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 200000, 200000, 120000, 1.0, 0.4)

    q_text = (
        f"{biz} faces an immediate liquidity crunch with a Current Ratio of 1,0 : 1 and an Acid Test Ratio of 0,4 : 1.\n\n"
        f"Which combination of short-term measures will rapidly improve operating liquidity?"
    )
    correct = (
        "Launch promotional clearance sales to liquidate slow-moving stock into immediate cash, offer prompt settlement "
        "discounts to accelerate debtor collections, and negotiate extended 60-day credit terms with suppliers."
    )
    distractors = [
        "Purchase luxury delivery vehicles on cash from the retail till point to increase non-current asset collateral.",
        "Increase customer credit settlement periods from 30 days to 180 days with zero overdue interest charges.",
        "Destroy all annual physical inventory count sheets at year-end to artificially reduce reported cost of sales.",
    ]
    expl = (
        "Rapid liquidity repair requires converting stock to cash (promotional sales), accelerating debtor receipts "
        "(discounts/phone follow-ups), and slowing cash outflows by negotiating longer supplier payment windows."
    )
    hint = "Liquidate slow inventory into cash, accelerate debtor payments, and negotiate longer creditor terms."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 19, "19_short_term_liquidity_improvement_strategies", item, "mcq", ["liquidity_repair_strategies"])


def archetype_20_working_capital_vs_ratios(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    ca = r.randint(40, 70) * 10000
    cl = r.randint(20, 35) * 10000
    nwc = ca - cl
    cr = ca / cl
    diag = build_liquidity_ratios_comparison_svg(r, ca, cl, int(ca * 0.4), cr, (ca * 0.6) / cl)

    q_text = (
        f"For {biz}, Current Assets total {rand_fmt(ca)} and Current Liabilities total {rand_fmt(cl)}.\n\n"
        f"What is the mathematical and conceptual difference between Net Working Capital and the Current Ratio?"
    )
    correct = (
        f"Net Working Capital is an absolute Rand figure ({rand_fmt(nwc)} = CA - CL), whereas the Current Ratio "
        f"is a relative proportional indicator ({ratio_fmt(cr)} = CA : CL) that enables comparison across businesses of different sizes."
    )
    distractors = [
        f"Net Working Capital is a percentage markup ({pct_fmt(cr * 10)}), while the Current Ratio is a cash ledger account.",
        f"Net Working Capital is only calculated for public corporations, while Current Ratios are restricted to sole traders.",
        f"There is no difference; both indicators are identical in numerical value and presentation.",
    ]
    expl = (
        f"Net Working Capital ({rand_fmt(nwc)}) measures the Rand cushion of current assets over liabilities. "
        f"The Current Ratio ({ratio_fmt(cr)}) standardizes this relationship as a ratio, allowing meaningful benchmarking against competitors."
    )
    hint = "Working Capital is an absolute Rand amount (CA - CL); Current Ratio is a relative comparison (CA : CL)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 20, "20_working_capital_vs_liquidity_ratios", item, "mcq", ["working_capital_vs_ratios"])


# ============================================================================
# ARCHETYPES 21–25: SOLVENCY FOUNDATIONS
# ============================================================================

def archetype_21_solvency_concept(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_solvency_balance_scale_svg(r, 1200000, 400000, 800000, 3.0)

    q_text = (
        f"In financial analysis, what is the precise definition of 'Solvency' for a business like {biz}?"
    )
    correct = (
        "The financial state where the total value of all business assets exceeds the total liabilities owed to outside creditors (Total Assets > Total Liabilities)."
    )
    distractors = [
        "The state where cash in the bank account exactly equals the monthly gross payroll.",
        "The requirement that the sole proprietor must invest 100% of personal family savings into the company.",
        "The ability to pay all customer refunds within 24 hours of invoice date.",
    ]
    expl = (
        "Solvency evaluates long-term financial viability: if all assets were liquidated at fair value, would the proceeds "
        "be sufficient to pay off all external liabilities? If Total Assets > Total Liabilities, the enterprise is solvent."
    )
    hint = "A business is solvent when its Total Assets exceed its Total Liabilities."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 21, "21_solvency_concept_definition", item, "mcq", ["solvency_concept"])


def archetype_22_solvency_ratio_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    total_liab = r.randint(25, 50) * 10000
    solv_val = r.choice([2.0, 2.5, 2.8, 3.0, 3.2])
    total_assets = int(total_liab * solv_val)
    oe = total_assets - total_liab
    diag = build_solvency_balance_scale_svg(r, total_assets, total_liab, oe, solv_val)

    q_text = (
        f"The Statement of Financial Position of {biz} shows:\n"
        f"- Total Assets (Tangible Assets + Financial Assets + Current Assets): {rand_fmt(total_assets)}\n"
        f"- Total Liabilities (Mortgage Loan + Current Liabilities): {rand_fmt(total_liab)}\n\n"
        f"Calculate the Solvency Ratio for {biz}."
    )
    correct = ratio_fmt(solv_val)
    distractors = [
        ratio_fmt(solv_val - 1.1),
        ratio_fmt(solv_val + 1.2),
        ratio_fmt(1.0, solv_val),
    ]
    expl = (
        f"Solvency Ratio = Total Assets : Total Liabilities = "
        f"{rand_fmt(total_assets)} / {rand_fmt(total_liab)} = {ratio_fmt(solv_val)}."
    )
    hint = "Divide Total Assets by Total Liabilities and express as x : 1."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 22, "22_solvency_ratio_calculation", item, "mcq", ["solvency_ratio_calculation"])


def archetype_23_solvency_benchmark(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    solv_val = r.choice([2.6, 2.9, 3.1])
    diag = build_solvency_balance_scale_svg(r, int(400000 * solv_val), 400000, int(400000 * (solv_val - 1)), solv_val)

    q_text = (
        f"The Solvency Ratio of {biz} is calculated as {ratio_fmt(solv_val)}.\n\n"
        f"How should the sole proprietor interpret this result against standard commercial solvency benchmarks?"
    )
    correct = (
        f"Favorable and sound; the business comfortably exceeds the minimum 1 : 1 threshold, possessing "
        f"{rand_fmt(solv_val).replace('R', 'R')} of total assets for every R1 of debt owed to third-party creditors."
    )
    distractors = [
        "Dangerous and bankrupt; the ratio must be lower than 0.5 : 1 to be considered healthy.",
        "Unfavorable; commercial banks will immediately seize all warehouse assets because the ratio is too high.",
        "Incomplete; the solvency ratio is meaningless unless the business has zero employees.",
    ]
    expl = (
        f"A business is solvent as long as the ratio exceeds 1 : 1. A ratio of {ratio_fmt(solv_val)} represents a strong solvency position "
        f"(ideally > 2 : 1), indicating substantial asset protection for creditors."
    )
    hint = "A solvency ratio greater than 1 : 1 means the business is solvent; above 2 : 1 is considered very sound."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 23, "23_solvency_ratio_benchmark_norm", item, "mcq", ["solvency_benchmark"])


def archetype_24_technical_insolvency_vs_bankruptcy(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    ta = r.randint(50, 70) * 10000
    tl = ta + r.randint(10, 20) * 10000
    solv_val = ta / tl
    diag = build_solvency_balance_scale_svg(r, ta, tl, ta - tl, solv_val)

    q_text = (
        f"At {biz}, Total Assets stand at {rand_fmt(ta)}, while Total Liabilities have reached {rand_fmt(tl)} "
        f"(Solvency Ratio: {ratio_fmt(solv_val)}).\n\n"
        f"What is the precise legal and financial status of {biz}?"
    )
    correct = (
        f"Technically Insolvent; Total Liabilities exceed Total Assets, creating negative owner's equity (-{rand_fmt(tl - ta)}), "
        f"meaning the business would be unable to repay all creditors even if all assets were liquidated."
    )
    distractors = [
        "Highly solvent; having liabilities greater than assets proves that banks trust the business with unlimited credit.",
        "Fully profitable; negative equity automatically increases annual tax refunds from SARS.",
        "Liquid and debt-free; the business has no financial obligations to external third parties.",
    ]
    expl = (
        f"When Total Liabilities ({rand_fmt(tl)}) exceed Total Assets ({rand_fmt(ta)}), the Solvency Ratio drops below 1 : 1 "
        f"({ratio_fmt(solv_val)}). The business is technically insolvent and risks legal liquidation by creditors."
    )
    hint = "When Total Liabilities exceed Total Assets, the business is technically insolvent."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 24, "24_technical_insolvency_vs_bankruptcy", item, "mcq", ["technical_insolvency"])


def archetype_25_solvency_vs_liquidity_contrast(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_financial_ratios_dashboard_svg(r, 40.0, 15.0, 1.8, 0.9, 2.6, 20.0)

    q_text = (
        f"In financial analysis, learners often confuse Solvency with Liquidity.\n\n"
        f"Which statement correctly contrasts Solvency and Liquidity?"
    )
    correct = (
        "Liquidity evaluates short-term capability to pay immediate debts as they fall due (Current Assets vs Current Liabilities), "
        "whereas Solvency evaluates long-term viability (Total Assets vs Total Liabilities)."
    )
    distractors = [
        "Liquidity applies exclusively to public companies, while Solvency applies exclusively to sole traders.",
        "Liquidity measures profitability on sales, while Solvency measures employee overtime wage rates.",
        "Liquidity is calculated once every ten years, while Solvency is calculated on daily cash register rolls.",
    ]
    expl = (
        "Liquidity is short-term (can we pay this month's bills with current assets?). Solvency is long-term overall "
        "financial stability (do total assets exceed total liabilities?)."
    )
    hint = "Liquidity is short-term debt capability; Solvency is total long-term asset-to-debt viability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 25, "25_solvency_vs_liquidity_contrast", item, "mcq", ["solvency_vs_liquidity"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 01–25
# ============================================================================

BUILDERS_01_25: Dict[str, Any] = {
    "01_pct_gross_profit_on_turnover": archetype_01_pct_gp_on_turnover,
    "02_pct_gross_profit_on_cost_of_sales": archetype_02_pct_gp_on_cost_of_sales,
    "03_markup_vs_margin_conversion": archetype_03_markup_vs_margin_conversion,
    "04_deviation_budgeted_markup_reasons": archetype_04_deviation_budgeted_markup,
    "05_pct_operating_expenses_on_turnover": archetype_05_pct_operating_expenses_turnover,
    "06_pct_operating_profit_on_turnover": archetype_06_pct_operating_profit_turnover,
    "07_pct_net_profit_on_turnover": archetype_07_pct_net_profit_turnover,
    "08_diagnostic_expense_percentage_increase": archetype_08_diagnostic_expense_increase,
    "09_year_on_year_profitability_trends": archetype_09_year_on_year_profitability,
    "10_remedial_profitability_strategies": archetype_10_remedial_profitability_strategies,
    "11_liquidity_concept_and_importance": archetype_11_liquidity_concept,
    "12_current_ratio_calculation": archetype_12_current_ratio_calculation,
    "13_current_ratio_benchmark_interpretation": archetype_13_current_ratio_benchmark,
    "14_acid_test_ratio_calculation": archetype_14_acid_test_ratio_calculation,
    "15_acid_test_norm_inventory_exclusion": archetype_15_acid_test_norm_inventory_exclusion,
    "16_high_current_vs_poor_acid_test_diagnostic": archetype_16_high_current_poor_acid_test,
    "17_bank_overdraft_impact_on_liquidity": archetype_17_bank_overdraft_liquidity_impact,
    "18_debtor_collection_impact_on_liquidity": archetype_18_debtor_collection_liquidity_impact,
    "19_short_term_liquidity_improvement_strategies": archetype_19_short_term_liquidity_improvement,
    "20_working_capital_vs_liquidity_ratios": archetype_20_working_capital_vs_ratios,
    "21_solvency_concept_definition": archetype_21_solvency_concept,
    "22_solvency_ratio_calculation": archetype_22_solvency_ratio_calculation,
    "23_solvency_ratio_benchmark_norm": archetype_23_solvency_benchmark,
    "24_technical_insolvency_vs_bankruptcy": archetype_24_technical_insolvency_vs_bankruptcy,
    "25_solvency_vs_liquidity_contrast": archetype_25_solvency_vs_liquidity_contrast,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

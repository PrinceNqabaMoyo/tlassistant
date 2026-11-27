"""Grade 12 Accounting: Financial Indicators — Archetypes 01 to 25.

Covers:
- Profitability & Operating Efficiency Indicators (01–15)
- Liquidity Indicators & Working Capital Management (16–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 2/01. Analysis and Intepretation of financial statements.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.financial_indicators_common import (
    COMPANIES,
    build_dupont_roe_tree_svg,
    build_financial_health_radar_svg,
    build_liquidity_gearing_matrix_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
    ratio_fmt,
)


# =====================================================================
# 01–15: PROFITABILITY & OPERATING EFFICIENCY INDICATORS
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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Gross profit on sales (turnover) % calculation and interpretation."""
    r = random.Random(seed)
    company, desc, city = pick(r, COMPANIES)

    sales = r.randint(45, 85) * 100000
    cost_of_sales = int(sales * r.choice([0.55, 0.60, 0.65]))
    gross_profit = sales - cost_of_sales
    gp_pct = (gross_profit / sales) * 100

    q_text = (
        f"The audited income statement of **{company}** in {city} shows:\n\n"
        f"- Turnover (Sales): **{rand_fmt(sales)}**\n"
        f"- Cost of Sales: **{rand_fmt(cost_of_sales)}**\n"
        f"- Gross Profit: **{rand_fmt(gross_profit)}**\n\n"
        f"Calculate the **Percentage Gross Profit on Sales (Turnover)** and interpret the result."
    )

    w1_pct = (gross_profit / cost_of_sales) * 100  # markup on cost
    w2_pct = gp_pct + 4.5
    w3_pct = (cost_of_sales / sales) * 100

    options = [
        f"{pct_fmt(gp_pct)} (Every R100 of sales generates {rand_fmt(gross_profit * 100 / sales)} of gross profit)",
        f"{pct_fmt(w1_pct)} (Mark-up on cost error: used cost of sales as denominator)",
        f"{pct_fmt(w3_pct)} (Cost of sales percentage on turnover)",
        f"{pct_fmt(w2_pct)} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(gp_pct)} (Every R100 of sales generates {rand_fmt(gross_profit * 100 / sales)} of gross profit)")

    worked = (
        f"**Percentage Gross Profit on Sales Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Gross Profit}}}}{{\\text{{Sales / Turnover}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(gross_profit)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{pct_fmt(gp_pct)}}}$\n"
        f"3. **Interpretation**: For every R1 of sales, the company retains {pct_fmt(gp_pct)} in gross profit to cover operating expenses and provide net return."
    )

    hints = make_hints(
        "Gross Profit on Sales divides Gross Profit by Turnover (Sales), not Cost of Sales.",
        "(Gross Profit / Sales) x 100 = Gross Profit Margin.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("01_gross_profit_on_sales_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Mark-up percentage (Gross profit on cost of sales) calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cost_of_sales = r.randint(30, 60) * 100000
    markup = r.choice([40, 50, 60, 75])
    gross_profit = int(cost_of_sales * (markup / 100))
    sales = cost_of_sales + gross_profit

    q_text = (
        f"The trading records of **{company}** reflect:\n\n"
        f"- Cost of Sales: **{rand_fmt(cost_of_sales)}**\n"
        f"- Sales: **{rand_fmt(sales)}**\n"
        f"- Gross Profit: **{rand_fmt(gross_profit)}**\n\n"
        f"Calculate the **Percentage Mark-up on Cost of Sales** achieved by the company."
    )

    w1 = (gross_profit / sales) * 100  # margin on sales
    w2 = markup + 10.0
    w3 = (cost_of_sales / sales) * 100

    options = [
        f"{pct_fmt(markup)} (Calculated as Gross Profit {rand_fmt(gross_profit)} / Cost of Sales {rand_fmt(cost_of_sales)})",
        f"{pct_fmt(w1)} (Confused mark-up on cost with gross margin on sales)",
        f"{pct_fmt(w3)} (Cost of sales percentage)",
        f"{pct_fmt(w2)} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(markup)} (Calculated as Gross Profit {rand_fmt(gross_profit)} / Cost of Sales {rand_fmt(cost_of_sales)})")

    worked = (
        f"**Mark-up on Cost of Sales Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Gross Profit}}}}{{\\text{{Cost of Sales}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(gross_profit)}}}{{{rand_fmt(cost_of_sales)}}} \\times 100 = \\mathbf{{{pct_fmt(markup)}}}$\n"
        f"3. **Difference**: Mark-up measures pricing added to cost (denominator = Cost of Sales), whereas Gross Margin measures profitability on turnover (denominator = Sales)."
    )

    hints = make_hints(
        "Mark-up percentage uses Cost of Sales as the denominator.",
        "(Gross Profit / Cost of Sales) x 100 = Mark-up %.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("02_markup_percentage_on_cost_of_sales", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Net profit after tax on sales (turnover) % (profit margin)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 10000000
    npat = r.choice([800000, 1000000, 1200000, 1400000])
    npm = (npat / sales) * 100

    q_text = (
        f"**{company}** achieved a Turnover of **{rand_fmt(sales)}** and a "
        f"**Net Profit after Tax** of **{rand_fmt(npat)}**.\n\n"
        f"Calculate the **Percentage Net Profit after Tax on Sales** (Net Profit Margin)."
    )

    w1 = npm + 2.5
    w2 = npm * 1.5
    w3 = (npat / (sales * 0.6)) * 100

    options = [
        f"{pct_fmt(npm)}",
        f"{pct_fmt(w1)} (calculation error)",
        f"{pct_fmt(w2)} (used profit before tax)",
        f"{pct_fmt(w3)} (used cost of sales as denominator)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(npm)}")

    worked = (
        f"**Net Profit Margin Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Net Profit after Tax}}}}{{\\text{{Turnover (Sales)}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(npat)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{pct_fmt(npm)}}}$\n"
        f"3. **Meaning**: Out of every R100 earned in revenue, R{npm:.2f} is converted into final bottom-line profit for shareholders after covering all trading, operating, finance, and tax costs."
    )

    hints = make_hints(
        "Net Profit Margin = (Net Profit after Tax / Turnover) x 100.",
        "Divide NPAT by Sales and multiply by 100.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company, net_profit_margin=npm)
    return finish("03_net_profit_after_tax_on_sales_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Operating profit on sales % (operating margin)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 12000000
    operating_profit = r.choice([1800000, 2160000, 2400000])
    op_margin = (operating_profit / sales) * 100

    q_text = (
        f"The Statement of Comprehensive Income of **{company}** reflects:\n\n"
        f"- Turnover: **{rand_fmt(sales)}**\n"
        f"- Operating Profit: **{rand_fmt(operating_profit)}**\n"
        f"- Net Profit before Tax: **R1 900 000**\n\n"
        f"Calculate the **Percentage Operating Profit on Sales (Operating Margin)**."
    )

    w1 = (1900000 / sales) * 100
    w2 = op_margin + 3.0
    w3 = (operating_profit / 6000000) * 100

    options = [
        f"{pct_fmt(op_margin)}",
        f"{pct_fmt(w1)} (used Net Profit before Tax instead of Operating Profit)",
        f"{pct_fmt(w2)} (calculation error)",
        f"{pct_fmt(w3)} (used Cost of Sales)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(op_margin)}")

    worked = (
        f"**Operating Profit Margin Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Operating Profit}}}}{{\\text{{Turnover}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(operating_profit)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{pct_fmt(op_margin)}}}$\n"
        f"3. **Significance**: Evaluates pure operational trading efficiency before the impact of debt financing costs (interest) and corporate taxes."
    )

    hints = make_hints(
        "Operating Margin = (Operating Profit / Turnover) x 100.",
        "Make sure to use Operating Profit, not Net Profit before tax.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("04_operating_profit_on_sales_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Operating expenses on turnover % and expense control efficiency."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 8000000
    operating_expenses = r.randint(16, 26) * 100000
    exp_pct = (operating_expenses / sales) * 100

    q_text = (
        f"**{company}** reports Total Operating Expenses of **{rand_fmt(operating_expenses)}** "
        f"on a Turnover of **{rand_fmt(sales)}**.\n\n"
        f"Calculate the **Percentage Operating Expenses on Turnover** and evaluate expense control."
    )

    w1 = exp_pct + 5.0
    w2 = (operating_expenses / (sales - operating_expenses)) * 100

    options = [
        f"{pct_fmt(exp_pct)} (Operating expenses consume {pct_fmt(exp_pct)} of every sales Rand)",
        f"{pct_fmt(w1)} (arithmetic error)",
        f"{pct_fmt(w2)} (used net profit as denominator)",
        f"15.0% (arbitrary target norm)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(exp_pct)} (Operating expenses consume {pct_fmt(exp_pct)} of every sales Rand)")

    worked = (
        f"**Operating Expenses on Turnover Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Total Operating Expenses}}}}{{\\text{{Turnover}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(operating_expenses)}}}{{{rand_fmt(sales)}}} \\times 100 = \\mathbf{{{pct_fmt(exp_pct)}}}$\n"
        f"3. **Evaluation**: A lower percentage reflects tighter overhead control; an increasing trend indicates operational inefficiency or uncurbed inflation in administration/distribution costs."
    )

    hints = make_hints(
        "Divide Total Operating Expenses by Turnover and multiply by 100.",
        "Operating Expenses / Sales x 100.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("05_operating_expenses_on_turnover_percentage", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Analysis of specific expense escalation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales_prior = 10000000
    sales_curr = 11000000  # +10%
    sales_growth = 10.0

    elec_prior = 200000
    elec_curr = 280000    # +40%
    elec_growth = 40.0

    q_text = (
        f"An internal audit of **{company}** reveals that while Turnover grew by **{sales_growth}%** "
        f"(from {rand_fmt(sales_prior)} to {rand_fmt(sales_curr)}), Municipal Electricity costs escalated "
        f"from **{rand_fmt(elec_prior)}** to **{rand_fmt(elec_curr)}** ({elec_growth}% increase).\n\n"
        f"What is the financial implication of this trend and what managerial action should be taken?"
    )

    options = [
        f"Electricity costs outpaced sales growth significantly (40% vs 10%), eroding operating profit; management must conduct an energy audit, install solar/LED systems, and negotiate off-peak industrial tariffs.",
        f"This is a positive indicator because higher electricity bills prove that machines are operating at peak speed.",
        f"The company should increase employee salaries to match the 40% electricity increase.",
        f"Management should ignore the increase because utility tariffs are fully tax-deductible.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Electricity costs outpaced sales growth significantly (40% vs 10%), eroding operating profit; management must conduct an energy audit, install solar/LED systems, and negotiate off-peak industrial tariffs."
    )

    worked = (
        f"**Expense Escalation Analysis**\n\n"
        f"1. **Sales Growth**: ({rand_fmt(sales_curr - sales_prior)} / {rand_fmt(sales_prior)}) x 100 = **+10%**\n"
        f"2. **Electricity Growth**: ({rand_fmt(elec_curr - elec_prior)} / {rand_fmt(elec_prior)}) x 100 = **+40%**\n"
        f"3. **Financial Diagnosis**: The expense is rising at 4 times the rate of sales growth, creating an operating margin squeeze.\n"
        f"4. **Corrective Action**: Energy efficiency audits, renewable backup power (solar/inverters), and strict facility power-down schedules."
    )

    hints = make_hints(
        "Compare the percentage increase of the expense against the percentage increase of sales.",
        "When an expense grows faster than sales, it erodes the operating profit margin.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("06_analysis_of_specific_expense_escalation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Remedial measures to improve gross profit."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"The Gross Profit on Sales percentage of **{company}** in {city} dropped from **42%** to **34%** over the past year. "
        f"Which combination of strategies will effectively restore the gross profit margin?"
    )

    options = [
        "Negotiate bulk trade discounts with manufacturers, review selling prices, minimize stock theft and shrinkage via electronic tags, and eliminate unnecessary carriage on purchases.",
        "Double the CEO's annual performance remuneration and raise a large long-term secured bank loan to expand head office facilities.",
        "Delay declaring interim ordinary dividends to shareholders and defer paying provisional corporate income tax assessments to SARS.",
        "Immediately write off all overdue trade debtors as irrecoverable bad debts and convert all sales to cash-only transactions.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Negotiate bulk trade discounts with manufacturers, review selling prices, minimize stock theft and shrinkage via electronic tags, and eliminate unnecessary carriage on purchases."
    )

    worked = (
        f"**Remedial Strategies to Improve Gross Profit Margin**\n\n"
        f"1. **Cost of Sales Reduction**: Negotiating bulk discounts, sourcing cheaper quality suppliers, reducing freight/customs duties.\n"
        f"2. **Loss Prevention**: Controlling shoplifting, employee pilferage, and inventory spoilage.\n"
        f"3. **Pricing Policy**: Adjusting mark-up percentages strategically on high-demand merchandise."
    )

    hints = make_hints(
        "What factors directly affect Gross Profit?",
        "Gross Profit depends on Sales pricing and Cost of Sales (purchases, freight, discounts, stock loss).",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("07_remedial_measures_to_improve_gross_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Remedial measures to control operating overheads."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"If the Operating Expenses on Turnover percentage of **{company}** deteriorated from **18%** to **27%**, "
        f"which internal control measure would directly target and correct this operational inefficiency?"
    )

    options = [
        "Implement strict zero-based departmental budgeting, eliminate non-essential administrative travel, monitor vehicle tracking to curb fuel abuse, and automate manual document processing.",
        "Increase customer selling prices by 50% without consulting competitors.",
        "Repurchase 500 000 ordinary shares from founding directors.",
        "Reclassify operating expenses as intangible non-current assets on the Balance Sheet.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Implement strict zero-based departmental budgeting, eliminate non-essential administrative travel, monitor vehicle tracking to curb fuel abuse, and automate manual document processing."
    )

    worked = (
        f"**Controlling Operating Overheads**\n\n"
        f"- **Zero-based Budgeting**: Every expense item must be justified anew each financial cycle.\n"
        f"- **Fleet & Logistics Management**: GPS fleet tracking eliminates unauthorized vehicle usage and reduces fuel waste.\n"
        f"- **Process Automation**: Reduces paper waste, administrative processing hours, and overtime wages."
    )

    hints = make_hints(
        "How do companies reduce administrative and selling overheads?",
        "Look for budgeting controls, eliminating waste, and automating operations.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("08_remedial_measures_to_control_operating_overheads", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Comparing gross profit % and net profit % trends across two consecutive years."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    gp_y1 = 40.0
    gp_y2 = 42.0  # improved +2%
    np_y1 = 15.0
    np_y2 = 11.0  # deteriorated -4%

    q_text = (
        f"Comparative indicators for **{company}** over two consecutive financial years reflect:\n\n"
        f"- **Year 1**: Gross Profit on Sales = **{gp_y1}%** | Net Profit on Sales = **{np_y1}%**\n"
        f"- **Year 2**: Gross Profit on Sales = **{gp_y2}%** | Net Profit on Sales = **{np_y2}%**\n\n"
        f"What is the most accurate diagnostic interpretation of this diverging trend?"
    )

    options = [
        "Trading operations improved (gross profit margin expanded from 40% to 42%), but operating overheads or finance costs grew disproportionately, causing bottom-line net profit margin to drop from 15% to 11%.",
        "Both trading operations and overhead control improved significantly across Year 2.",
        "The company became insolvent because gross profit increased while net profit decreased.",
        "The company paid too much cash for share repurchases in Year 1.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Trading operations improved (gross profit margin expanded from 40% to 42%), but operating overheads or finance costs grew disproportionately, causing bottom-line net profit margin to drop from 15% to 11%."
    )

    worked = (
        f"**Comparative Trend Analysis**\n\n"
        f"1. **Gross Margin**: Rose from 40% to 42% (+2%), indicating sound pricing and good cost of sales control.\n"
        f"2. **Net Margin**: Fell from 15% to 11% (-4%).\n"
        f"3. **Diagnosis**: The divergence highlights that the gains made on trading were wiped out by uncontrolled increases in operating expenses (e.g. salaries, rent, advertising) or rising interest rates on loans."
    )

    hints = make_hints(
        "Notice that Gross Profit % went up, but Net Profit % went down.",
        "What sits between Gross Profit and Net Profit? Operating expenses and finance costs.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("09_comparing_gross_and_net_profit_trends", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Relationship between trading stock volume, price cuts, and gross profit."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"To clear slow-moving inventory, **{company}** instituted a 15% promotional discount on selling prices. "
        f"Sales volume increased by 30%, but Gross Profit on Sales % dropped from 45% to 38%. "
        f"How should management evaluate the overall commercial success of this strategy?"
    )

    options = [
        "Evaluate whether the total Rand gross profit increased due to higher sales volumes, and whether holding costs, inventory obsolescence, and storage risks were reduced.",
        "Declare the promotion an absolute failure solely because the gross profit percentage declined.",
        "Immediately fire the sales manager without reviewing total Rand earnings.",
        "Re-label all remaining inventory at triple the cost price.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Evaluate whether the total Rand gross profit increased due to higher sales volumes, and whether holding costs, inventory obsolescence, and storage risks were reduced."
    )

    worked = (
        f"**Volume vs Margin Trade-off Evaluation**\n\n"
        f"- **Percentage vs Rands**: A lower margin percentage can still yield higher absolute Rand profits if turnover volume expands sufficiently.\n"
        f"- **Working Capital**: Clearing stock unfreezes liquid cash and prevents stock obsolescence/spoilage.\n"
        f"- **Verdict**: Successful if $\\text{{Total Rand Gross Profit}}$ increased and cash flow improved."
    )

    hints = make_hints(
        "Can a lower percentage margin still produce more total money in Rands?",
        "Yes, if sales volume increases by a greater percentage.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("10_volume_vs_margin_tradeoff_evaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Impact of trade discounts granted on gross profit margin."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    list_sales = 5000000
    discount_pct = 10
    actual_sales = 4500000
    cost_of_sales = 3000000

    q_text = (
        f"**{company}** offered an immediate 10% trade discount to wholesale clients. "
        f"Goods with a total catalogue price of **{rand_fmt(list_sales)}** were sold for **{rand_fmt(actual_sales)}**. "
        f"Cost of Sales was **{rand_fmt(cost_of_sales)}**.\n\n"
        f"What was the actual **Gross Profit on Sales %** realized, and how is trade discount recorded in the ledger?"
    )

    actual_gp = actual_sales - cost_of_sales  # 1 500 000
    actual_gp_pct = (actual_gp / actual_sales) * 100  # 33.3%

    options = [
        f"{pct_fmt(actual_gp_pct)} | Trade discounts are deducted immediately on the invoice and are NOT recorded in a separate ledger account.",
        f"40.0% | Trade discounts are debited to an expense account called Trade Discount Allowed.",
        f"30.0% | Trade discounts must be credited to Output VAT.",
        f"50.0% | Trade discounts are added to Ordinary Share Capital.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{pct_fmt(actual_gp_pct)} | Trade discounts are deducted immediately on the invoice and are NOT recorded in a separate ledger account."
    )

    worked = (
        f"**Trade Discount Impact on Gross Profit**\n\n"
        f"1. **Net Sales Recorded**: {rand_fmt(actual_sales)}\n"
        f"2. **Gross Profit**: {rand_fmt(actual_sales)} - {rand_fmt(cost_of_sales)} = **{rand_fmt(actual_gp)}**\n"
        f"3. **Gross Profit % on Sales**: ({rand_fmt(actual_gp)} / {rand_fmt(actual_sales)}) x 100 = **{pct_fmt(actual_gp_pct)}**\n"
        f"4. **Ledger Rule**: Trade discount is deducted on the invoice; only net selling price enters the sales journal."
    )

    hints = make_hints(
        "Is trade discount recorded in a separate account or deducted on invoice?",
        "Trade discount is deducted on the invoice, reducing the recorded sales figure.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("11_trade_discount_impact_on_gross_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Bad debts and provision for bad debts impact on operating profit %."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 6000000
    bad_debts = 120000
    prov_adjustment = 60000  # increase in provision
    total_credit_loss = bad_debts + prov_adjustment
    impact_pct = (total_credit_loss / sales) * 100

    q_text = (
        f"During a recession, **{company}** wrote off **{rand_fmt(bad_debts)}** in bad debts and increased its "
        f"Provision for Bad Debts by **{rand_fmt(prov_adjustment)}**. Total Turnover was **{rand_fmt(sales)}**.\n\n"
        f"What was the total impact of credit losses as a **percentage of Turnover**, and how does this affect Operating Profit?"
    )

    w1 = (bad_debts / sales) * 100
    w2 = impact_pct + 1.5

    options = [
        f"{pct_fmt(impact_pct)} | Reduces Operating Profit by {rand_fmt(total_credit_loss)} under operating expenses.",
        f"{pct_fmt(w1)} | Only actual bad debts written off affect operating profit.",
        f"{pct_fmt(w2)} | Increases Operating Profit by stimulating credit sales.",
        f"1.0% | Credit losses are deducted directly from Retained Income.",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(impact_pct)} | Reduces Operating Profit by {rand_fmt(total_credit_loss)} under operating expenses.")

    worked = (
        f"**Credit Losses Impact on Operating Margin**\n\n"
        f"1. **Total Credit Loss Expense** = Bad Debts ({rand_fmt(bad_debts)}) + Provision Increase ({rand_fmt(prov_adjustment)}) = **{rand_fmt(total_credit_loss)}**\n"
        f"2. **Impact on Turnover**: ({rand_fmt(total_credit_loss)} / {rand_fmt(sales)}) x 100 = **{pct_fmt(impact_pct)}**\n"
        f"3. Both items are recognized as operating expenses in the Income Statement, directly reducing Operating Profit."
    )

    hints = make_hints(
        "Add bad debts written off and the increase in provision for bad debts.",
        "Divide total credit losses by Turnover and multiply by 100.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("12_bad_debts_impact_on_operating_profit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Depreciation and asset impairment impact on operating margin."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 9000000
    depreciation = 450000
    depr_pct = (depreciation / sales) * 100

    q_text = (
        f"**{company}** acquired specialized robotic logistics machinery. Annual depreciation amounted to "
        f"**{rand_fmt(depreciation)}** on a Turnover of **{rand_fmt(sales)}**.\n\n"
        f"Calculate **Depreciation as a percentage of Turnover** and explain its non-cash operational significance."
    )

    w1 = depr_pct + 2.0
    w2 = (depreciation / 4500000) * 100

    options = [
        f"{pct_fmt(depr_pct)} | Depreciation is a non-cash operating expense that reduces reported Operating Profit while retaining cash inside the business for asset replacement.",
        f"{pct_fmt(w1)} | Depreciation represents an immediate cash outflow from the Bank account.",
        f"{pct_fmt(w2)} | Depreciation must be added back to Sales to calculate gross profit.",
        f"2.5% | Depreciation is ignored in calculating Operating Profit.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{pct_fmt(depr_pct)} | Depreciation is a non-cash operating expense that reduces reported Operating Profit while retaining cash inside the business for asset replacement."
    )

    worked = (
        f"**Depreciation Impact on Operating Profit**\n\n"
        f"1. **Calculation**: ({rand_fmt(depreciation)} / {rand_fmt(sales)}) x 100 = **{pct_fmt(depr_pct)}**\n"
        f"2. **Non-Cash Nature**: Unlike wages or utilities, depreciation does not involve a current cash payment.\n"
        f"3. **Cash Flow Significance**: It reduces accounting profit (and taxable income), helping to preserve liquid cash for future capital re-investment."
    )

    hints = make_hints(
        "Divide Depreciation by Turnover and multiply by 100.",
        "Remember that depreciation is a non-cash expense.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("13_depreciation_impact_on_operating_margin", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Interest expense (finance costs) impact: converting Operating Profit to Net Profit before Tax."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    operating_profit = 2500000
    finance_costs = 500000
    interest_income = 100000
    npbt = operating_profit + interest_income - finance_costs  # 2 100 000

    q_text = (
        f"The records of **{company}** show:\n\n"
        f"- Operating Profit: **{rand_fmt(operating_profit)}**\n"
        f"- Interest income on fixed deposit: **{rand_fmt(interest_income)}**\n"
        f"- Finance costs (interest on bank loan): **{rand_fmt(finance_costs)}**\n\n"
        f"Calculate the **Net Profit before Tax** and state the Interest Cover ratio."
    )

    interest_cover = operating_profit / finance_costs  # 5.0 times

    options = [
        f"Net Profit before Tax: {rand_fmt(npbt)} | Interest Cover: {interest_cover:.1f} times",
        f"Net Profit before Tax: {rand_fmt(operating_profit - finance_costs)} | Interest Cover: 4.0 times (omitted interest income)",
        f"Net Profit before Tax: {rand_fmt(operating_profit + finance_costs)} | Interest Cover: {interest_cover:.1f} times",
        f"Net Profit before Tax: {rand_fmt(npbt)} | Interest Cover: 0.2 times (inverted ratio)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Net Profit before Tax: {rand_fmt(npbt)} | Interest Cover: {interest_cover:.1f} times")

    worked = (
        f"**Net Profit before Tax & Interest Cover**\n\n"
        f"1. **Net Profit before Tax** = Operating Profit ({rand_fmt(operating_profit)}) + Interest Income ({rand_fmt(interest_income)}) - Finance Costs ({rand_fmt(finance_costs)}) = **{rand_fmt(npbt)}**\n"
        f"2. **Interest Cover** = Operating Profit / Finance Costs = {rand_fmt(operating_profit)} / {rand_fmt(finance_costs)} = **{interest_cover:.1f} times**\n"
        f"3. High interest cover (> 3 times) demonstrates that the company easily covers its debt servicing obligations."
    )

    hints = make_hints(
        "Net Profit before Tax = Operating Profit + Interest Income - Finance Costs.",
        "Interest Cover = Operating Profit / Finance Costs.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("14_interest_expense_and_interest_cover_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Corporate income tax impact: effective tax rate vs statutory 27% rate."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    npbt = 2000000
    statutory_rate = 27.0
    actual_tax = 540000
    npat = npbt - actual_tax

    q_text = (
        f"**{company}** recorded a Net Profit before Tax of **{rand_fmt(npbt)}** and paid corporate income tax of "
        f"**{rand_fmt(actual_tax)}** at the statutory rate of **{statutory_rate}%**.\n\n"
        f"What percentage of Net Profit before Tax was paid in tax, and what is the resulting Net Profit after Tax?"
    )

    options = [
        f"Tax Percentage: 27.0% | Net Profit after Tax: {rand_fmt(npat)}",
        f"Tax Percentage: 28.0% | Net Profit after Tax: {rand_fmt(npbt - 560000)} (calculated at legacy 28% rate)",
        f"Tax Percentage: 15.0% | Net Profit after Tax: {rand_fmt(npbt - 300000)} (confused with VAT)",
        f"Tax Percentage: 27.0% | Net Profit after Tax: {rand_fmt(npbt + actual_tax)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Tax Percentage: 27.0% | Net Profit after Tax: {rand_fmt(npat)}")

    worked = (
        f"**Corporate Tax Impact**\n\n"
        f"1. **Tax %**: ({rand_fmt(actual_tax)} / {rand_fmt(npbt)}) x 100 = **27.0%**\n"
        f"2. **Net Profit after Tax** = {rand_fmt(npbt)} - {rand_fmt(actual_tax)} = **{rand_fmt(npat)}**\n"
        f"3. Note: Under current SARS legislation for South African companies, the statutory company tax rate is 27%."
    )

    hints = make_hints(
        "Subtract tax from Net Profit before Tax to find Net Profit after Tax.",
        "The statutory corporate tax rate is 27%.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company, net_profit_margin=(npat / 10000000) * 100)
    return finish("15_corporate_income_tax_effective_rate_impact", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 16–25: LIQUIDITY INDICATORS & WORKING CAPITAL MANAGEMENT
# =====================================================================

def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Current ratio (CA : CL) calculation, standard 2:1 norm."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cl = r.randint(12, 24) * 100000
    cr_val = r.choice([1.8, 2.1, 2.4, 2.6])
    ca = int(cl * cr_val)

    q_text = (
        f"The balance sheet of **{company}** reflects:\n\n"
        f"- Total Current Assets: **{rand_fmt(ca)}**\n"
        f"- Total Current Liabilities: **{rand_fmt(cl)}**\n\n"
        f"Calculate the **Current Ratio** and evaluate against the accepted commercial norm of **2:1**."
    )

    eval_str = "Sound liquidity: possesses a healthy working capital buffer above the 2:1 norm" if cr_val >= 2.0 else "Slightly below norm: must monitor working capital to avoid cash crunches"

    w1 = cl / ca
    w2 = cr_val + 0.5

    options = [
        f"{ratio_fmt(cr_val)} ({eval_str})",
        f"{ratio_fmt(w1)} (Inverted ratio: Current Liabilities / Current Assets)",
        f"{ratio_fmt(w2)} (Calculation error)",
        f"1.0 : 1 (Confused with acid-test norm)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{ratio_fmt(cr_val)} ({eval_str})")

    worked = (
        f"**Current Ratio Calculation**\n\n"
        f"1. **Formula**: $\\text{{Current Ratio}} = \\frac{{\\text{{Current Assets}}}}{{\\text{{Current Liabilities}}}} : 1$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(ca)}}}{{{rand_fmt(cl)}}} = \\mathbf{{{ratio_fmt(cr_val)}}}$\n"
        f"3. **Norm & Interpretation**: The accepted norm is 2:1. For every R1 of short-term debt owed within 12 months, the company has R{cr_val:.1f} of liquid/semi-liquid resources available."
    )

    hints = make_hints(
        "Current Ratio = Current Assets : Current Liabilities.",
        "Divide Current Assets by Current Liabilities and compare with 2:1 norm.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, current_ratio=cr_val)
    return finish("16_current_ratio_calculation_and_norm_evaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Acid-test ratio ((CA - Inventories) : CL), standard 1:1 norm."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cl = 2000000
    ca = 4200000
    inventory = 1800000
    quick_assets = ca - inventory  # 2 400 000
    acid_test = quick_assets / cl  # 1.2 : 1

    q_text = (
        f"**{company}** provides the following working capital data:\n\n"
        f"- Current Assets: **{rand_fmt(ca)}**\n"
        f"- Inventories (Trading Stock & Consumables): **{rand_fmt(inventory)}**\n"
        f"- Current Liabilities: **{rand_fmt(cl)}**\n\n"
        f"Calculate the **Acid-Test (Quick) Ratio** and evaluate against the **1:1 norm**."
    )

    w1 = ca / cl  # 2.1:1 current ratio
    w2 = acid_test + 0.5
    w3 = (inventory) / cl

    options = [
        f"{ratio_fmt(acid_test)} (Exceeds 1:1 norm; capable of settling debts immediately without relying on stock sales)",
        f"{ratio_fmt(w1)} (Current ratio error: failed to exclude inventory)",
        f"{ratio_fmt(w3)} (Inventory-to-debt ratio error)",
        f"{ratio_fmt(w2)} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{ratio_fmt(acid_test)} (Exceeds 1:1 norm; capable of settling debts immediately without relying on stock sales)"
    )

    worked = (
        f"**Acid-Test Ratio Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Current Assets}} - \\text{{Inventories}}}}{{\\text{{Current Liabilities}}}} : 1$\n"
        f"2. **Quick Assets**: {rand_fmt(ca)} - {rand_fmt(inventory)} = **{rand_fmt(quick_assets)}**\n"
        f"3. **Ratio**: $\\frac{{{rand_fmt(quick_assets)}}}{{{rand_fmt(cl)}}} = \\mathbf{{{ratio_fmt(acid_test)}}}$\n"
        f"4. **Norm**: 1:1. The company has R{acid_test:.1f} of highly liquid assets (debtors + cash) for every R1 of immediate debt."
    )

    hints = make_hints(
        "Subtract Inventories from Current Assets before dividing by Current Liabilities.",
        "Acid-Test Ratio = (Current Assets - Inventories) : Current Liabilities.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, current_ratio=ca / cl)
    return finish("17_acid_test_ratio_calculation_and_evaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Evaluating working capital tied up in inventory."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    ca = 5000000
    cl = 2000000
    inventory = 3500000  # 70% of CA!
    cr = ca / cl         # 2.5:1
    acid = (ca - inventory) / cl  # 0.75:1

    q_text = (
        f"An analyst reviewing **{company}** notes:\n\n"
        f"- Current Ratio: **{ratio_fmt(cr)}** (well above 2:1 norm)\n"
        f"- Acid-Test Ratio: **{ratio_fmt(acid)}** (significantly below 1:1 norm)\n"
        f"- Trading Stock on hand: **{rand_fmt(inventory)}** (70% of Current Assets)\n\n"
        f"What acute liquidity risk is highlighted by the gap between these two ratios?"
    )

    options = [
        f"The company has excessive working capital tied up in inventory (overstocking); if stock cannot be sold quickly, the business faces a severe cash squeeze and will struggle to settle immediate debts.",
        f"The company is in an exceptionally strong cash position with zero liquidity risk.",
        f"The company should double its inventory orders to increase the current ratio further.",
        f"The gap indicates that debtors are paying their accounts too quickly.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"The company has excessive working capital tied up in inventory (overstocking); if stock cannot be sold quickly, the business faces a severe cash squeeze and will struggle to settle immediate debts."
    )

    worked = (
        f"**Analysis of Inventory Bottleneck**\n\n"
        f"1. **Disparity**: Current ratio appears healthy at {ratio_fmt(cr)}, but Acid-test collapses to {ratio_fmt(acid)}.\n"
        f"2. **Diagnosis**: {rand_fmt(inventory)} is locked in unsold stock. Stock is the least liquid current asset because it must first be sold and then collected from debtors.\n"
        f"3. **Risks**: Holding costs, damage, obsolescence, theft, and inability to pay trade creditors on time."
    )

    hints = make_hints(
        "Why is there a big difference between the Current Ratio and the Acid-Test Ratio?",
        "Inventory makes up the difference. Too much inventory ties up cash.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, current_ratio=cr)
    return finish("18_working_capital_tied_up_in_inventory_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Debtors collection period in days."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    credit_sales = 7300000
    avg_debtors = 800000
    days = int(round((avg_debtors / credit_sales) * 365))  # 40 days

    q_text = (
        f"**{company}** sells goods on credit with a strict credit term of **30 days**. "
        f"For the year ended 28 February:\n\n"
        f"- Credit Sales: **{rand_fmt(credit_sales)}**\n"
        f"- Average Debtors (Trade Receivables): **{rand_fmt(avg_debtors)}**\n\n"
        f"Calculate the **Debtors Collection Period in days** and assess debtor compliance."
    )

    w1 = int(round((avg_debtors / credit_sales) * 12))  # months
    w2 = days + 15

    options = [
        f"{days} days (Debtors take 10 days longer than the agreed 30-day credit term)",
        f"{w1} days (calculation error: multiplied by 12 instead of 365)",
        f"{w2} days (calculation error)",
        f"30 days (assumed perfect compliance)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{days} days (Debtors take 10 days longer than the agreed 30-day credit term)")

    worked = (
        f"**Debtors Collection Period Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Average Debtors}}}}{{\\text{{Credit Sales}}}} \\times 365$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(avg_debtors)}}}{{{rand_fmt(credit_sales)}}} \\times 365 = \\mathbf{{{days}\\text{{ days}}}}$\n"
        f"3. **Assessment**: At {days} days, collection is sluggish compared to the 30-day term. The company is effectively granting free credit to customers at the expense of its own cash flow."
    )

    hints = make_hints(
        "Debtors Collection Period = (Average Debtors / Credit Sales) x 365.",
        "Compare the calculated days against the 30-day credit policy.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("19_debtors_collection_period_in_days", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Creditors payment period in days."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cost_of_sales = 7300000  # credit purchases proxy
    avg_creditors = 1200000
    days = int(round((avg_creditors / cost_of_sales) * 365))  # 60 days

    q_text = (
        f"The accounts payable department of **{company}** reports:\n\n"
        f"- Cost of Sales (or Total Credit Purchases): **{rand_fmt(cost_of_sales)}**\n"
        f"- Average Creditors (Trade Payables): **{rand_fmt(avg_creditors)}**\n\n"
        f"Calculate the **Creditors Payment Period in days** (using a 365-day year)."
    )

    w1 = int(round((avg_creditors / cost_of_sales) * 12))  # months
    w2 = days + 14

    options = [
        f"{days} days",
        f"{w1} days (expressed in months instead of days)",
        f"{w2} days (calculation error)",
        f"30 days (standard default term)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{days} days")

    worked = (
        f"**Creditors Payment Period Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Average Creditors}}}}{{\\text{{Cost of Sales (or Credit Purchases)}}}} \\times 365$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(avg_creditors)}}}{{{rand_fmt(cost_of_sales)}}} \\times 365 = \\mathbf{{{days}\\text{{ days}}}}$\n"
        f"3. **Commercial Strategy**: Paying suppliers within 60 days is standard provided it complies with supplier credit agreements and avoids forfeiting settlement discounts."
    )

    hints = make_hints(
        "Creditors Payment Period = (Average Creditors / Cost of Sales) x 365.",
        "Substitute average creditors and cost of sales into the formula.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("20_creditors_payment_period_in_days", q_text, options, ans_idx, worked, hints, d_spec)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Comparing Debtors Collection Period vs Creditors Payment Period."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    debtors_days = 52
    creditors_days = 30

    q_text = (
        f"**{company}** collects cash from its credit customers in **{debtors_days} days**, "
        f"but must pay its trade creditors in **{creditors_days} days**.\n\n"
        f"Evaluate the **Cash Conversion Cycle** and identify the working capital risk."
    )

    options = [
        f"Severe cash mismatch: the company pays suppliers 22 days before collecting from customers, forcing it to rely on costly bank overdrafts to bridge the liquidity gap.",
        f"Optimal liquidity: taking longer to collect from debtors is beneficial because it generates extra interest income.",
        f"No risk exists because creditors and debtors are both nominal accounts.",
        f"The company should double its credit purchases to extend payment terms automatically.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Severe cash mismatch: the company pays suppliers 22 days before collecting from customers, forcing it to rely on costly bank overdrafts to bridge the liquidity gap."
    )

    worked = (
        f"**Debtors vs Creditors Cash Gap Analysis**\n\n"
        f"1. **Debtors Collection Period**: {debtors_days} days\n"
        f"2. **Creditors Payment Period**: {creditors_days} days\n"
        f"3. **Cash Gap**: {debtors_days} - {creditors_days} = **22 days deficit**\n"
        f"4. **Financial Danger**: Paying suppliers faster than customers pay the business creates a working capital deficit that drains cash reserves and leads to overdraft interest charges."
    )

    hints = make_hints(
        "Compare debtors days with creditors days.",
        "If you pay suppliers in 30 days but collect in 52 days, who is funding the 22-day gap?",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company)
    return finish("21_debtors_vs_creditors_period_cash_gap", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Stock turnover rate (Cost of sales / Average inventory) in times per year."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cost_of_sales = 4800000
    avg_stock = 800000
    turnover_rate = cost_of_sales / avg_stock  # 6.0 times

    q_text = (
        f"The records of **{company}** reflect:\n\n"
        f"- Cost of Sales: **{rand_fmt(cost_of_sales)}**\n"
        f"- Average Trading Stock: **{rand_fmt(avg_stock)}**\n\n"
        f"Calculate the **Stock Turnover Rate (in times per year)**."
    )

    w1 = turnover_rate + 1.5
    w2 = avg_stock / cost_of_sales

    options = [
        f"{turnover_rate:.1f} times per year (Inventory is sold and replenished {turnover_rate:.1f} times annually)",
        f"{w1:.1f} times per year (calculation error)",
        f"{w2:.2f} times per year (inverted ratio)",
        f"12.0 times per year (assumed monthly turnover)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{turnover_rate:.1f} times per year (Inventory is sold and replenished {turnover_rate:.1f} times annually)"
    )

    worked = (
        f"**Stock Turnover Rate Calculation**\n\n"
        f"1. **Formula**: $\\text{{Stock Turnover Rate}} = \\frac{{\\text{{Cost of Sales}}}}{{\\text{{Average Inventory}}}}$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(cost_of_sales)}}}{{{rand_fmt(avg_stock)}}} = \\mathbf{{{turnover_rate:.1f}\\text{{ times per year}}}}$\n"
        f"3. **Meaning**: A higher turnover rate signifies efficient inventory management, fast-moving products, and reduced risk of stock obsolescence."
    )

    hints = make_hints(
        "Stock Turnover Rate = Cost of Sales / Average Inventory.",
        "Divide Cost of Sales by Average Trading Stock.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("22_stock_turnover_rate_times_per_year", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Stock holding period in days (Average inventory / Cost of sales x 365)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cost_of_sales = 7300000
    avg_stock = 1200000
    holding_days = int(round((avg_stock / cost_of_sales) * 365))  # 60 days

    q_text = (
        f"**{company}** maintains an average inventory of **{rand_fmt(avg_stock)}**. "
        f"Cost of Sales for the financial year was **{rand_fmt(cost_of_sales)}**.\n\n"
        f"Calculate the **Stock Holding Period in days** (using a 365-day year)."
    )

    w1 = int(round((avg_stock / cost_of_sales) * 12))  # months
    w2 = holding_days + 15

    options = [
        f"{holding_days} days (Stock remains on the warehouse floor for an average of {holding_days} days before being sold)",
        f"{w1} days (calculation error: calculated in months)",
        f"{w2} days (calculation error)",
        f"30 days (industry default assumption)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{holding_days} days (Stock remains on the warehouse floor for an average of {holding_days} days before being sold)"
    )

    worked = (
        f"**Stock Holding Period Calculation**\n\n"
        f"1. **Formula**: $\\frac{{\\text{{Average Stock}}}}{{\\text{{Cost of Sales}}}} \\times 365$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(avg_stock)}}}{{{rand_fmt(cost_of_sales)}}} \\times 365 = \\mathbf{{{holding_days}\\text{{ days}}}}$\n"
        f"3. **Relationship**: $\\text{{Stock Holding Days}} = \\frac{{365}}{{\\text{{Stock Turnover Rate}}}}$. At {holding_days} days, inventory turns over roughly every 2 months."
    )

    hints = make_hints(
        "Stock Holding Period = (Average Inventory / Cost of Sales) x 365.",
        "Divide average inventory by cost of sales and multiply by 365.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("23_stock_holding_period_in_days", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Remedial actions to accelerate debtor collections."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"The Debtors Collection Period of **{company}** in {city} deteriorated from 32 days to 58 days. "
        f"Which combination of credit control policies should the credit manager enforce immediately?"
    )

    options = [
        "Perform credit bureau checks before opening new accounts, offer a 5% settlement discount for payment within 10 days, charge interest on overdue accounts, and freeze credit facilities for non-compliant debtors.",
        "Immediately write off all overdue trade debtors as irrecoverable bad debts and discontinue offering credit facilities to all customers.",
        "Extend an additional 90 days of interest-free credit across all customer accounts to encourage larger bulk inventory orders.",
        "Reduce retail selling prices by 50% across all product lines exclusively for customers who already owe overdue balances.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Perform credit bureau checks before opening new accounts, offer a 5% settlement discount for payment within 10 days, charge interest on overdue accounts, and freeze credit facilities for non-compliant debtors."
    )

    worked = (
        f"**Credit Control Remedial Measures**\n\n"
        f"1. **Screening**: Vetting customer creditworthiness via TransUnion/Experian before granting limits.\n"
        f"2. **Incentives**: Prompt settlement discounts (e.g. 5% in 10 days) motivate early payments.\n"
        f"3. **Enforcement**: Levying penalty interest on overdue accounts and placing defaulting accounts on stop-supply."
    )

    hints = make_hints(
        "How can a business encourage debtors to pay faster?",
        "Look for settlement discounts, credit vetting, and charging interest on overdue balances.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("24_remedial_actions_for_debtor_collections", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Comprehensive Liquidity Profile synthesis."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    cr = 2.2
    acid = 1.1
    debtors_days = 32
    creditors_days = 45
    stock_turnover = 8.0

    q_text = (
        f"Review the liquidity dashboard for **{company}**:\n\n"
        f"- Current Ratio: **{ratio_fmt(cr)}** (Norm 2:1)\n"
        f"- Acid-Test Ratio: **{ratio_fmt(acid)}** (Norm 1:1)\n"
        f"- Debtors Collection Period: **{debtors_days} days** (Terms: 30 days)\n"
        f"- Creditors Payment Period: **{creditors_days} days** (Terms: 45 days)\n"
        f"- Stock Turnover Rate: **{stock_turnover:.1f} times/year**\n\n"
        f"Provide a comprehensive synthesis of the company's **overall liquidity health**."
    )

    options = [
        "Highly liquid and well-managed: both current and acid-test ratios beat standard norms, stock turns rapidly (8 times), and debtors are collected in 32 days, safely funding supplier payments due at 45 days without working capital stress.",
        "Illiquid and facing imminent financial distress because holding surplus cash balances in the bank reduces overall asset turnover.",
        "Weak short-term liquidity overall because the acid-test ratio of 1,1:1 is lower than the current ratio of 2,2:1 after excluding stock.",
        "Over-indebted and facing creditor stop-supply because the company utilizes its full 45-day supplier credit terms to settle trade payables.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Highly liquid and well-managed: both current and acid-test ratios beat standard norms, stock turns rapidly (8 times), and debtors are collected in 32 days, safely funding supplier payments due at 45 days without working capital stress."
    )

    worked = (
        f"**Comprehensive Liquidity Synthesis**\n\n"
        f"1. **Ratios**: Current ratio ({ratio_fmt(cr)}) and Acid-test ({ratio_fmt(acid)}) both satisfy benchmark norms.\n"
        f"2. **Working Capital Flow**: Debtors pay in {debtors_days} days, well before suppliers require payment in {creditors_days} days (favourable +13-day cash cushion).\n"
        f"3. **Inventory Efficiency**: Healthy stock turnover of {stock_turnover:.1f} times/year shows high product demand with minimal dead stock.\n"
        f"4. **Overall Verdict**: Excellent liquidity profile."
    )

    hints = make_hints(
        "Evaluate all 5 indicators against their norms.",
        "Current ratio > 2:1, Acid test > 1:1, debtors pay before creditors are due, stock turns fast.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, current_ratio=cr, acid_test=acid)
    return finish("25_comprehensive_liquidity_profile_synthesis", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_gross_profit_on_sales_percentage": arch_01,
    "02_markup_percentage_on_cost_of_sales": arch_02,
    "03_net_profit_after_tax_on_sales_percentage": arch_03,
    "04_operating_profit_on_sales_percentage": arch_04,
    "05_operating_expenses_on_turnover_percentage": arch_05,
    "06_analysis_of_specific_expense_escalation": arch_06,
    "07_remedial_measures_to_improve_gross_profit": arch_07,
    "08_remedial_measures_to_control_operating_overheads": arch_08,
    "09_comparing_gross_and_net_profit_trends": arch_09,
    "10_volume_vs_margin_tradeoff_evaluation": arch_10,
    "11_trade_discount_impact_on_gross_profit": arch_11,
    "12_bad_debts_impact_on_operating_profit": arch_12,
    "13_depreciation_impact_on_operating_margin": arch_13,
    "14_interest_expense_and_interest_cover_ratio": arch_14,
    "15_corporate_income_tax_effective_rate_impact": arch_15,
    "16_current_ratio_calculation_and_norm_evaluation": arch_16,
    "17_acid_test_ratio_calculation_and_evaluation": arch_17,
    "18_working_capital_tied_up_in_inventory_analysis": arch_18,
    "19_debtors_collection_period_in_days": arch_19,
    "20_creditors_payment_period_in_days": arch_20,
    "21_debtors_vs_creditors_period_cash_gap": arch_21,
    "22_stock_turnover_rate_times_per_year": arch_22,
    "23_stock_holding_period_in_days": arch_23,
    "24_remedial_actions_for_debtor_collections": arch_24,
    "25_comprehensive_liquidity_profile_synthesis": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

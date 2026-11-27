"""Grade 11 Accounting Term 2 Topic 9: Analysis and Interpretation of Financial Statements — Archetypes 26 to 50.

Covers:
- Solvency, Gearing & Financial Risk (26–30)
- Return on Investment & Partner Equity Performance (31–40)
- Integrated Evaluation, Financial Health & Management Reporting (41–50)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Analysis and Intepretation of financial statements.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.term2.analysis_interpretation_common import (
    BUSINESS_NAMES,
    build_liquidity_thermometer_gauge_svg,
    build_partner_equity_rope_bar_svg,
    build_profitability_cascade_waterfall_svg,
    build_solvency_gearing_gauge_svg,
    build_working_capital_cycle_timeline_svg,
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
# 26–30: SOLVENCY, GEARING & FINANCIAL RISK (CONTINUED)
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


def arch_26(seed: int, **kw: Any) -> Dict[str, Any]:
    """26: Impact of partner additional capital contribution on solvency and gearing."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    init_assets = r.randint(180, 240) * 10000
    ncl = r.randint(40, 60) * 10000
    cl = r.randint(20, 40) * 10000
    tot_liab = ncl + cl
    init_equity = init_assets - tot_liab
    cap_injection = pick(r, [100000, 150000, 200000, 250000])

    new_assets = init_assets + cap_injection
    new_equity = init_equity + cap_injection
    new_de = ncl / new_equity
    ans_str = ratio_fmt(new_de)

    q = (
        f"**{biz}** reported the following statement figures before year-end:\n"
        f"- Total Assets: {rand_fmt(init_assets)}\n"
        f"- Non-Current Liabilities (Loan from Standard Bank): {rand_fmt(ncl)}\n"
        f"- Current Liabilities: {rand_fmt(cl)}\n"
        f"- Total Partners' Equity: {rand_fmt(init_equity)}\n\n"
        f"On the final day of the financial year, partner 1 contributed **{rand_fmt(cap_injection)}** in cash as "
        f"additional capital. Assuming liabilities remained unchanged, calculate the **new Debt-Equity ratio**."
    )
    wrongs = [
        ratio_fmt(new_de + 0.3),
        ratio_fmt(max(0.1, new_de - 0.2)),
        ratio_fmt(ncl / init_equity),  # Old debt-equity
        ratio_fmt(tot_liab / new_equity),
        ratio_fmt(ncl / new_assets),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**New Debt-Equity Ratio following Additional Capital Contribution**\n\n"
        f"1. **Revised Partners' Equity**:\n"
        f"   - Initial Equity: {rand_fmt(init_equity)}\n"
        f"   - Capital Injection: +{rand_fmt(cap_injection)}\n"
        f"   - New Equity: ${rand_fmt(init_equity)} + {rand_fmt(cap_injection)} = {rand_fmt(new_equity)}$\n\n"
        f"2. **Debt-Equity Ratio**:\n"
        f"   - Formula: $\\frac{{\\text{{Non-Current Liabilities}}}}{{\\text{{Partners' Equity}}}}$\n"
        f"   - Calculation: $\\frac{{{rand_fmt(ncl)}}}{{{rand_fmt(new_equity)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"**Interpretation**: Increasing equity via direct capital contribution lowers the Debt-Equity ratio "
        f"(from {ratio_fmt(ncl / init_equity)} to {ans_str}), reducing the business's financial gearing and risk."
    )
    h = make_hints(
        "Add the additional capital to initial equity, then divide Non-Current Liabilities by the new equity.",
        f"Evaluate New Equity = {rand_fmt(init_equity)} + {rand_fmt(cap_injection)} = {rand_fmt(new_equity)}. Debt-Equity carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, new_assets / tot_liab, new_de, biz)
    return finish("26_additional_capital_contribution_impact_on_solvency_gearing", q, opts, ai, worked, h, d)


def arch_27(seed: int, **kw: Any) -> Dict[str, Any]:
    """27: Impact of securing a new mortgage loan on solvency and debt-equity ratio."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    equity = r.randint(80, 120) * 10000
    old_ncl = r.randint(20, 40) * 10000
    new_loan = pick(r, [300000, 400000, 500000])
    new_ncl = old_ncl + new_loan
    new_de = new_ncl / equity
    ans_str = ratio_fmt(new_de)

    q = (
        f"**{biz}** has Partners' Equity of {rand_fmt(equity)} and existing Non-Current Liabilities of {rand_fmt(old_ncl)}. "
        f"The partnership secures a new **{rand_fmt(new_loan)}** mortgage loan from Nedbank to finance an expansion. "
        f"Calculate the **new Debt-Equity ratio** and assess the change in financial risk."
    )
    wrongs = [
        ratio_fmt(new_de + 0.4),
        ratio_fmt(max(0.1, new_de - 0.3)),
        ratio_fmt(old_ncl / equity),
        ratio_fmt(new_loan / equity),
        ratio_fmt(new_ncl / (equity + new_loan)),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Impact of New Mortgage Loan on Debt-Equity Gearing**\n\n"
        f"- New Non-Current Liabilities = ${rand_fmt(old_ncl)} + {rand_fmt(new_loan)} = {rand_fmt(new_ncl)}$\n"
        f"- Partners' Equity = {rand_fmt(equity)}\n"
        f"- New Debt-Equity Ratio = $\\frac{{{rand_fmt(new_ncl)}}}{{{rand_fmt(equity)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"**Risk Analysis**: The debt-equity ratio increases significantly from {ratio_fmt(old_ncl / equity)} to {ans_str}. "
        f"The business is now more heavily geared, meaning it carries higher fixed interest commitments and greater financial risk."
    )
    h = make_hints(
        "Calculate total Non-Current Liabilities after the loan and divide by Partners' Equity.",
        f"Evaluate Total NCL = {rand_fmt(old_ncl)} + {rand_fmt(new_loan)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, 2.2, new_de, biz)
    return finish("27_new_mortgage_loan_impact_on_solvency_and_gearing", q, opts, ai, worked, h, d)


def arch_28(seed: int, **kw: Any) -> Dict[str, Any]:
    """28: Solvency diagnosis for a struggling partnership: distinguishing between illiquidity vs true insolvency."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    ca = r.randint(15, 25) * 10000
    cl = r.randint(28, 40) * 10000
    nca = r.randint(180, 260) * 10000
    ncl = r.randint(40, 60) * 10000

    tot_assets = nca + ca
    tot_liab = ncl + cl
    solvency = tot_assets / tot_liab
    cr = ca / cl

    q = (
        f"**{biz}** in {city} presents the following balance sheet summary:\n"
        f"- Non-Current Assets: {rand_fmt(nca)}\n"
        f"- Current Assets: {rand_fmt(ca)}\n"
        f"- Non-Current Liabilities: {rand_fmt(ncl)}\n"
        f"- Current Liabilities: {rand_fmt(cl)}\n\n"
        f"The partnership is unable to pay its supplier accounts due at month-end. "
        f"Which statement correctly diagnoses the financial condition of the business?"
    )
    ans = (
        f"The business is illiquid (Current Ratio {ratio_fmt(cr)}) but soundly solvent "
        f"(Solvency {ratio_fmt(solvency)}), meaning its total assets comfortably exceed total liabilities."
    )
    wrongs = [
        f"The business is technically insolvent because Current Liabilities exceed Current Assets.",
        f"The business is both liquid and solvent because Non-Current Assets exceed Non-Current Liabilities.",
        f"The business must undergo immediate liquidation as its Solvency ratio is below 1:1.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Solvency vs Illiquidity Diagnosis**\n\n"
        f"1. **Solvency Ratio**:\n"
        f"   - Total Assets = ${rand_fmt(nca)} + {rand_fmt(ca)} = {rand_fmt(tot_assets)}$\n"
        f"   - Total Liabilities = ${rand_fmt(ncl)} + {rand_fmt(cl)} = {rand_fmt(tot_liab)}$\n"
        f"   - Solvency = $\\frac{{{rand_fmt(tot_assets)}}}{{{rand_fmt(tot_liab)}}} = \\mathbf{{{ratio_fmt(solvency)}}}$ (Well above 1:1 norm).\n\n"
        f"2. **Liquidity Ratio**:\n"
        f"   - Current Ratio = $\\frac{{{rand_fmt(ca)}}}{{{rand_fmt(cl)}}} = \\mathbf{{{ratio_fmt(cr)}}}$ (Critical deficit below 2:1 norm).\n\n"
        f"**Conclusion**: The business has ample net worth ({rand_fmt(tot_assets - tot_liab)} equity) and is therefore "
        f"**solvent**. However, it suffers from severe **illiquidity** because its capital is locked up in fixed assets."
    )
    h = make_hints(
        "Compare Total Assets to Total Liabilities for solvency, and Current Assets to Current Liabilities for liquidity.",
        f"Total Assets ({rand_fmt(tot_assets)}) > Total Liabilities ({rand_fmt(tot_liab)}) = Solvent. Current Assets ({rand_fmt(ca)}) < Current Liabilities ({rand_fmt(cl)}) = Illiquid.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, solvency, ncl / (tot_assets - tot_liab), biz)
    return finish("28_solvency_diagnosis_illiquidity_versus_true_insolvency", q, opts, ai, worked, h, d)


def arch_29(seed: int, **kw: Any) -> Dict[str, Any]:
    """29: Tracing balance sheet figures into the solvency and debt-equity formulas."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    nca = r.randint(120, 180) * 10000
    ca = r.randint(40, 70) * 10000
    ncl = r.randint(30, 50) * 10000
    cl = r.randint(20, 30) * 10000

    tot_assets = nca + ca
    tot_liab = ncl + cl
    solv = tot_assets / tot_liab
    ans_str = ratio_fmt(solv)

    table_data = [
        ["Non-Current Assets", rand_fmt(nca)],
        ["Current Assets", rand_fmt(ca)],
        ["TOTAL ASSETS", rand_fmt(tot_assets)],
        ["Partners' Equity", rand_fmt(tot_assets - tot_liab)],
        ["Non-Current Liabilities (Loan)", rand_fmt(ncl)],
        ["Current Liabilities", rand_fmt(cl)],
        ["TOTAL LIABILITIES", rand_fmt(tot_liab)],
    ]
    md = md_table(["Balance Sheet Item", "Amount"], table_data)

    q = (
        f"Extract the relevant totals from the Balance Sheet of **{biz}** and calculate the **Solvency Ratio**:\n\n"
        f"{md}\n\n"
        f"What is the Solvency Ratio of {biz}?"
    )
    wrongs = [
        ratio_fmt(solv + 0.6),
        ratio_fmt(max(1.1, solv - 0.5)),
        ratio_fmt(nca / tot_liab),
        ratio_fmt(tot_assets / ncl),
        ratio_fmt(ca / cl),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Solvency Ratio Calculation**\n\n"
        f"- Formula: $\\frac{{\\text{{Total Assets}}}}{{\\text{{Total Liabilities}}}}$\n"
        f"- Total Assets = {rand_fmt(tot_assets)}\n"
        f"- Total Liabilities = ${rand_fmt(ncl)} + {rand_fmt(cl)} = {rand_fmt(tot_liab)}$\n"
        f"- Solvency = $\\frac{{{rand_fmt(tot_assets)}}}{{{rand_fmt(tot_liab)}}} = \\mathbf{{{ans_str}}}$\n\n"
        f"For every R1 of debt owed to all creditors, the partnership possesses {rand_fmt(solv)} of total assets."
    )
    h = make_hints(
        "Divide Total Assets by Total Liabilities (Non-Current + Current Liabilities).",
        f"Evaluate Calculation: {rand_fmt(tot_assets)} / {rand_fmt(tot_liab)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, solv, ncl / (tot_assets - tot_liab), biz)
    return finish("29_tracing_balance_sheet_figures_to_solvency_and_gearing", q, opts, ai, worked, h, d)


def arch_30(seed: int, **kw: Any) -> Dict[str, Any]:
    """30: Comparing financial risk profiles of two competing commercial partnerships."""
    r = random.Random(seed)
    de_a = pick(r, [0.2, 0.3, 0.4])
    de_b = pick(r, [1.3, 1.5, 1.8])
    rate_hike = pick(r, [1.5, 2.0, 2.5])

    q = (
        f"Two competing partnerships report the following gearing profiles:\n"
        f"- **Apex Traders**: Debt-Equity Ratio = {ratio_fmt(de_a)}, Solvency Ratio = 3,2:1\n"
        f"- **Beacon Traders**: Debt-Equity Ratio = {ratio_fmt(de_b)}, Solvency Ratio = 1,4:1\n\n"
        f"The South African Reserve Bank announces an immediate **{pct_fmt(rate_hike)} interest rate hike**. "
        f"Which firm faces greater financial risk and why?"
    )
    ans = (
        f"Beacon Traders faces significantly greater financial risk because its high gearing ({ratio_fmt(de_b)}) "
        f"means interest expenses on heavy borrowed debt will escalate sharply, severely eroding net profit."
    )
    wrongs = [
        f"Apex Traders faces greater risk because its low debt-equity ratio ({ratio_fmt(de_a)}) indicates under-utilized debt capacity.",
        f"Both firms face equal financial risk because interest rate hikes impact all registered commercial entities uniformly.",
        f"Beacon Traders is protected from interest rate risk because its solvency ratio exceeds 1:1.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Financial Risk & Gearing Analysis**\n\n"
        f"- **Apex Traders (Low Gearing)**: Debt-Equity of {ratio_fmt(de_a)} means borrowed capital is only "
        f"{int(de_a * 100)}% of own equity. An interest rate hike will have minimal impact on profitability.\n"
        f"- **Beacon Traders (High Gearing)**: Debt-Equity of {ratio_fmt(de_b)} exceeds the safe norm of 1:1. "
        f"The business relies heavily on external borrowing. A {pct_fmt(rate_hike)} rate hike drastically increases "
        f"compulsory finance charges, increasing default risk during tough economic conditions.\n\n"
        f"**Conclusion**: **Beacon Traders** carries far higher financial risk."
    )
    h = make_hints(
        "Consider which business has borrowed more debt relative to its owner's equity.",
        f"Beacon Traders has a Debt-Equity ratio of {ratio_fmt(de_b)} (well over 1:1 norm), making it highly vulnerable to rate hikes.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, 1.4, de_b, "Beacon Traders")
    return finish("30_comparative_financial_risk_profiles_competing_partnerships", q, opts, ai, worked, h, d)


# =====================================================================
# 31–40: RETURN ON INVESTMENT & PARTNER EQUITY PERFORMANCE
# =====================================================================

def arch_31(seed: int, **kw: Any) -> Dict[str, Any]:
    """31: Return on Partners' Equity (ROPE / ROE): (Net Profit for Year / Average Partners' Equity) * 100."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    open_eq = r.randint(60, 90) * 10000
    close_eq = open_eq + r.randint(5, 20) * 10000
    avg_eq = (open_eq + close_eq) / 2
    rope_target = pick(r, [12.0, 14.0, 15.0, 16.0, 18.0, 20.0])
    net_profit = int(round(avg_eq * rope_target / 100))
    actual_rope = (net_profit / avg_eq) * 100
    ans_str = pct_fmt(actual_rope)

    q = (
        f"The accounting records of **{biz}** reflect the following:\n"
        f"- Partners' Equity at beginning of financial year: {rand_fmt(open_eq)}\n"
        f"- Partners' Equity at end of financial year: {rand_fmt(close_eq)}\n"
        f"- Net Profit for the year: {rand_fmt(net_profit)}\n\n"
        f"Calculate the **% Return on Partners' Equity (ROPE)** for the year."
    )
    wrongs = [
        pct_fmt(actual_rope + 3.5),
        pct_fmt(max(2.0, actual_rope - 3.2)),
        pct_fmt((net_profit / close_eq) * 100),  # Using closing equity only
        pct_fmt((net_profit / open_eq) * 100),   # Using opening equity only
        pct_fmt(actual_rope + 5.5),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**% Return on Partners' Equity (ROPE)**\n\n"
        f"1. **Average Partners' Equity**:\n"
        f"   - $\\text{{Average Equity}} = \\frac{{{rand_fmt(open_eq)} + {rand_fmt(close_eq)}}}{{2}} = {rand_fmt(avg_eq)}$\n\n"
        f"2. **Return on Equity Formula**:\n"
        f"   - $\\text{{ROPE}} = \\frac{{\\text{{Net Profit}}}}{{\\text{{Average Partners' Equity}}}} \\times 100$\n"
        f"   - $\\text{{ROPE}} = \\frac{{{rand_fmt(net_profit)}}}{{{rand_fmt(avg_eq)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"The partners earned a return of {ans_str} on their total invested equity across the financial year."
    )
    h = make_hints(
        "Find the average partners' equity first, then divide Net Profit by that average and multiply by 100.",
        f"Evaluate Average Equity = ({rand_fmt(open_eq)} + {rand_fmt(close_eq)}) / 2 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, actual_rope, 8.5, "Partner A", actual_rope + 2.0, "Partner B", actual_rope - 2.0, biz)
    return finish("31_return_on_partners_equity_rope_calculation", q, opts, ai, worked, h, d)


def arch_32(seed: int, **kw: Any) -> Dict[str, Any]:
    """32: Return on Total Capital Employed (ROTCE): (Operating Profit / Average Capital Employed) * 100."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    eq = r.randint(70, 100) * 10000
    loan = r.randint(30, 50) * 10000
    cap_employed = eq + loan
    rotce_pct = pick(r, [14.0, 16.0, 18.0, 20.0, 22.0])
    op_profit = int(round(cap_employed * rotce_pct / 100))
    int_expense = int(loan * 0.11)
    net_profit = op_profit - int_expense
    ans_str = pct_fmt(rotce_pct)

    q = (
        f"**{biz}** presents the following financial data at year-end:\n"
        f"- Operating Profit (Profit before interest expense): {rand_fmt(op_profit)}\n"
        f"- Interest Expense (Financing costs): {rand_fmt(int_expense)}\n"
        f"- Net Profit for the year: {rand_fmt(net_profit)}\n"
        f"- Average Partners' Equity: {rand_fmt(eq)}\n"
        f"- Average Non-Current Liabilities (Loan 11% p.a.): {rand_fmt(loan)}\n\n"
        f"Calculate the **% Return on Total Capital Employed (ROTCE)**."
    )
    wrongs = [
        pct_fmt(rotce_pct + 4.2),
        pct_fmt(max(2.0, rotce_pct - 3.8)),
        pct_fmt((net_profit / cap_employed) * 100),  # Net profit instead of op profit
        pct_fmt((op_profit / eq) * 100),            # Dividing by equity only
        pct_fmt(rotce_pct + 6.5),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**% Return on Total Capital Employed (ROTCE)**\n\n"
        f"1. **Average Capital Employed**:\n"
        f"   - $\\text{{Capital Employed}} = \\text{{Partners' Equity}} + \\text{{Non-Current Liabilities}}$\n"
        f"   - $\\text{{Capital Employed}} = {rand_fmt(eq)} + {rand_fmt(loan)} = {rand_fmt(cap_employed)}$\n\n"
        f"2. **ROTCE Formula**:\n"
        f"   - $\\text{{ROTCE}} = \\frac{{\\text{{Operating Profit (Net Profit before Interest)}}}}{{\\text{{Average Capital Employed}}}} \\times 100$\n"
        f"   - $\\text{{ROTCE}} = \\frac{{{rand_fmt(op_profit)}}}{{{rand_fmt(cap_employed)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"**Note**: Because ROTCE ({ans_str}) exceeds the borrowing rate of 11%, the partnership is enjoying **positive gearing**."
    )
    h = make_hints(
        "Divide Operating Profit (before interest expense) by Total Capital Employed (Equity + Loan) and multiply by 100.",
        f"Evaluate Capital Employed = {rand_fmt(eq)} + {rand_fmt(loan)} = {rand_fmt(cap_employed)}. ROTCE = ({rand_fmt(op_profit)} / {rand_fmt(cap_employed)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, 2.3, loan / eq, biz)
    return finish("32_return_on_total_capital_employed_rotce_calculation", q, opts, ai, worked, h, d)


def arch_33(seed: int, **kw: Any) -> Dict[str, Any]:
    """33: Benchmarking ROPE against alternative low-risk investments (commercial bank fixed deposits at 8–9%)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    rope = pick(r, [14.5, 16.2, 18.0, 19.5, 21.0])
    fd_rate = pick(r, [8.0, 8.5, 9.0])
    diff = rope - fd_rate

    q = (
        f"The partners of **{biz}** earned a Return on Partners' Equity (ROPE) of **{pct_fmt(rope)}** this financial year. "
        f"Commercial banks currently offer a fixed deposit interest rate of **{pct_fmt(fd_rate)}** per annum.\n\n"
        f"How should the partners evaluate this return?"
    )
    ans = (
        f"The return is highly satisfactory because {pct_fmt(rope)} exceeds the alternative low-risk fixed deposit "
        f"rate of {pct_fmt(fd_rate)} by {pct_fmt(diff)}, adequately compensating the partners for business risk and effort."
    )
    wrongs = [
        f"The return is unsatisfactory because business return must always be at least quadruple the fixed deposit rate.",
        f"The partners should liquidate the partnership immediately and invest all funds in a bank fixed deposit.",
        f"The return cannot be compared with a fixed deposit because fixed deposits are subject to company taxation.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Benchmarking Return on Partners' Equity (ROPE)**\n\n"
        f"- Partnership ROPE: **{pct_fmt(rope)}**\n"
        f"- Alternative Low-Risk Benchmark (Bank Fixed Deposit): **{pct_fmt(fd_rate)}**\n"
        f"- Excess Return Premium: ${pct_fmt(rope)} - {pct_fmt(fd_rate)} = \\mathbf{{{pct_fmt(diff)}}}$\n\n"
        f"**Evaluation**: Investing capital in an active commercial enterprise entails operational, market, and credit risk. "
        f"Since the business earned {pct_fmt(diff)} above the risk-free benchmark, the owners' capital was utilized productively."
    )
    h = make_hints(
        "Compare the business return against the fixed deposit rate. If higher, it rewards the owners for risk.",
        f"ROPE ({pct_fmt(rope)}) is greater than Fixed Deposit ({pct_fmt(fd_rate)}) by {pct_fmt(diff)}.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, rope, fd_rate, "Partner 1", rope + 1.5, "Partner 2", rope - 1.5, biz)
    return finish("33_benchmarking_rope_against_alternative_fixed_deposits", q, opts, ai, worked, h, d)


def arch_34(seed: int, **kw: Any) -> Dict[str, Any]:
    """34: Individual partner return on equity: comparing each partner's total earnings against their average capital."""
    r = random.Random(seed)
    p1, p2 = "S. Mokoena", "L. Dlamini"
    cap1 = r.randint(40, 60) * 10000
    cap2 = r.randint(20, 35) * 10000
    earn1 = int(cap1 * pick(r, [0.15, 0.16, 0.18]))
    earn2 = int(cap2 * pick(r, [0.22, 0.24, 0.25]))

    rope1 = (earn1 / cap1) * 100
    rope2 = (earn2 / cap2) * 100
    ans_str = pct_fmt(rope1)

    table = [
        ["Partner", "Average Equity", "Salary Allowance", "Interest on Capital", "Share of Profit", "Total Earnings"],
        [p1, rand_fmt(cap1), rand_fmt(int(earn1 * 0.4)), rand_fmt(int(earn1 * 0.3)), rand_fmt(int(earn1 * 0.3)), rand_fmt(earn1)],
        [p2, rand_fmt(cap2), rand_fmt(int(earn2 * 0.5)), rand_fmt(int(earn2 * 0.2)), rand_fmt(int(earn2 * 0.3)), rand_fmt(earn2)],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"The Partnership Appropriation records of Mokoena & Dlamini Traders reveal the following individual details:\n\n"
        f"{md}\n\n"
        f"Calculate the **% Return on Equity earned by Partner {p1}**."
    )
    wrongs = [
        pct_fmt(rope1 + 4.2),
        pct_fmt(max(2.0, rope1 - 3.8)),
        pct_fmt(rope2),
        pct_fmt((earn1 / (cap1 + cap2)) * 100),
        pct_fmt(rope1 + 6.5),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Individual Partner Return on Equity ({p1})**\n\n"
        f"- Formula: $\\frac{{\\text{{Partner Total Earnings}}}}{{\\text{{Partner Average Equity}}}} \\times 100$\n"
        f"- Total Earnings = {rand_fmt(earn1)}\n"
        f"- Average Equity = {rand_fmt(cap1)}\n"
        f"- Return for {p1} = $\\frac{{{rand_fmt(earn1)}}}{{{rand_fmt(cap1)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"*(For comparison, {p2} earned {pct_fmt(rope2)} on an equity of {rand_fmt(cap2)} due to a substantial salary allowance for full-time store management.)*"
    )
    h = make_hints(
        f"Divide {p1}'s Total Earnings by {p1}'s Average Equity and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(earn1)} / {rand_fmt(cap1)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, (earn1 + earn2) / (cap1 + cap2) * 100, 8.5, p1, rope1, p2, rope2, "Mokoena & Dlamini Traders")
    return finish("34_individual_partner_return_on_equity_comparison", q, opts, ai, worked, h, d)


def arch_35(seed: int, **kw: Any) -> Dict[str, Any]:
    """35: Evaluating fairness of profit sharing when one partner contributes more capital while another contributes more working hours."""
    r = random.Random(seed)
    p_cap, p_labor = "Partner X", "Partner Y"
    cap_x = 800000
    cap_y = 100000
    profit = 400000

    q = (
        f"In a retail partnership, {p_cap} contributed **{rand_fmt(cap_x)}** capital but only works 5 hours per week. "
        f"{p_labor} contributed **{rand_fmt(cap_y)}** capital but manages the store full-time (45 hours per week). "
        f"The partnership agreement states that all net profit ({rand_fmt(profit)}) must be divided **equally (50:50)** "
        f"with no salaries or interest on capital.\n\n"
        f"Evaluate the fairness of this arrangement from an accounting perspective."
    )
    ans = (
        f"The agreement is unfair to {p_labor}. {p_labor} should receive a market-related salary allowance for full-time "
        f"management, while {p_cap} should receive interest on capital to reward the larger financial investment, before sharing the remainder."
    )
    wrongs = [
        f"The agreement is fair because equal sharing of final net profit is mandatory under South African partnership law.",
        f"The agreement is unfair to {p_cap} because {p_cap} contributed 8 times more capital and should receive 80% of all profits without exception.",
        f"{p_labor} should be converted to an ordinary salaried employee with zero entitlement to profit sharing.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Fairness of Partnership Appropriation Structure**\n\n"
        f"- **Primary Disparity**: One partner supplies primarily financial capital ({p_cap}), whereas the other "
        f"supplies vital human labor and operational leadership ({p_labor}).\n"
        f"- **Best Practice CAPS Appropriation Model**:\n"
        f"  1. Award **Partner Salaries** to reward active management time and expertise.\n"
        f"  2. Award **Interest on Capital** (e.g. 8–10% p.a.) to reward disproportionate capital contributions.\n"
        f"  3. Distribute the **remaining final profit** in an agreed ratio.\n\n"
        f"Under the current 50:50 flat split, {p_labor}'s full-time work is uncompensated, creating conflict."
    )
    h = make_hints(
        "A sound partnership agreement compensates management through salaries and capital through interest.",
        "Partner Y should receive a management salary and Partner X should receive interest on capital.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, 16.0, 8.5, p_cap, 12.0, p_labor, 24.0, "Fairness Case Study")
    return finish("35_fairness_of_profit_sharing_capital_versus_labor", q, opts, ai, worked, h, d)


def arch_36(seed: int, **kw: Any) -> Dict[str, Any]:
    """36: Impact of excessive partner drawings on return on equity and business liquidity."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    net_profit = r.randint(25, 40) * 10000
    drawings = int(net_profit * pick(r, [1.4, 1.5, 1.6]))

    q = (
        f"During the financial year, the partners of **{biz}** earned a total Net Profit of {rand_fmt(net_profit)}. "
        f"However, combined Partner Drawings for private use totaled **{rand_fmt(drawings)}**.\n\n"
        f"What is the direct accounting impact of these excessive drawings on the partnership?"
    )
    ans = (
        f"Drawings exceeded net profit by {rand_fmt(drawings - net_profit)}, directly draining bank cash reserves "
        f"(reducing liquidity) and causing partners' current accounts to become debit/overdrawn."
    )
    wrongs = [
        f"Drawings are classified as operating expenses and therefore reduced the gross profit of the business.",
        f"Excessive drawings increase the return on partners' equity because drawings count as business assets.",
        f"There is no financial impact because partners are entitled to withdraw unlimited cash at any time.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Impact of Excessive Partner Drawings**\n\n"
        f"- Total Net Profit Earned = {rand_fmt(net_profit)}\n"
        f"- Total Cash Withdrawn by Partners = {rand_fmt(drawings)}\n"
        f"- Capital Deficit / Drain = ${rand_fmt(drawings)} - {rand_fmt(net_profit)} = \\mathbf{{{rand_fmt(drawings - net_profit)}}}$\n\n"
        f"**Consequences**:\n"
        f"1. **Liquidity Drain**: Cash or bank overdraft is severely impaired to fund personal lifestyle.\n"
        f"2. **Equity Erosion**: Closing equity drops because withdrawals exceed income earned.\n"
        f"3. **Negative Current Accounts**: Partners end up owing money back to the business."
    )
    h = make_hints(
        "Compare drawings to net profit. Withdrawing more than profit depletes cash and reduces equity.",
        f"Drawings ({rand_fmt(drawings)}) exceeded profit ({rand_fmt(net_profit)}) by {rand_fmt(drawings - net_profit)}.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, 1.2, 0.6, biz)
    return finish("36_excessive_partner_drawings_impact_on_liquidity_and_rope", q, opts, ai, worked, h, d)


def arch_37(seed: int, **kw: Any) -> Dict[str, Any]:
    """37: Trend analysis: assessing 3-year performance trajectory of partner returns."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    r1 = pick(r, [22.0, 24.0, 25.0])
    r2 = r1 - pick(r, [3.0, 4.0])
    r3 = r2 - pick(r, [3.5, 4.5])
    fd = 8.5

    q = (
        f"**{biz}** recorded the following Return on Partners' Equity (ROPE) figures over three consecutive financial years:\n"
        f"- 2024: {pct_fmt(r1)}\n"
        f"- 2025: {pct_fmt(r2)}\n"
        f"- 2026: {pct_fmt(r3)}\n"
        f"The commercial bank fixed deposit rate is currently **{pct_fmt(fd)}**.\n\n"
        f"Which analysis best evaluates the 3-year performance trajectory?"
    )
    ans = (
        f"Although the return in 2026 ({pct_fmt(r3)}) remains above the fixed deposit benchmark ({pct_fmt(fd)}), "
        f"the steady downward trend indicates deteriorating profitability that requires urgent corrective management."
    )
    wrongs = [
        f"The partners should be delighted because returns have improved every year since 2024.",
        f"The business is insolvent because its ROPE dropped by more than 5% across three years.",
        f"The trend indicates the business should cease trading immediately as returns will reach 0% next year.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**3-Year Trend Analysis of ROPE**\n\n"
        f"- 2024: {pct_fmt(r1)} (Exceptional return)\n"
        f"- 2025: {pct_fmt(r2)} (Declining)\n"
        f"- 2026: {pct_fmt(r3)} (Continued decline)\n\n"
        f"**Evaluation**: The business still beats the alternative fixed deposit benchmark of {pct_fmt(fd)}. "
        f"However, the negative momentum ({pct_fmt(r3 - r1)} over two years) signals that operating profit margins "
        f"are shrinking or equity is growing without generating proportionate profit growth."
    )
    h = make_hints(
        "Observe the directional trend over time and compare the final year to the fixed deposit rate.",
        f"ROPE fell from {pct_fmt(r1)} to {pct_fmt(r3)}, which is a downward trajectory despite still beating {pct_fmt(fd)}.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, r3, fd, "Year 1", r1, "Year 2", r2, biz)
    return finish("37_three_year_trend_analysis_partner_returns", q, opts, ai, worked, h, d)


def arch_38(seed: int, **kw: Any) -> Dict[str, Any]:
    """38: Decomposing ROTCE into Profit Margin and Asset Turnover (DuPont identity applied to partnerships)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    margin_pct = pick(r, [10.0, 12.0, 15.0, 16.0])
    turnover_rate = pick(r, [1.2, 1.4, 1.5, 1.6, 2.0])
    rotce = margin_pct * turnover_rate
    ans_str = pct_fmt(rotce)

    q = (
        f"Financial analysts evaluate the Return on Total Capital Employed (ROTCE) for **{biz}** using two core drivers:\n"
        f"- Operating Profit Margin on Sales: **{pct_fmt(margin_pct)}**\n"
        f"- Capital Turnover Rate (Sales / Capital Employed): **{ratio_fmt(turnover_rate).replace(':1', ' times')}**\n\n"
        f"Using DuPont analysis, calculate the **ROTCE**."
    )
    wrongs = [
        pct_fmt(rotce + 3.8),
        pct_fmt(max(2.0, rotce - 3.2)),
        pct_fmt(margin_pct / turnover_rate),
        pct_fmt(margin_pct + turnover_rate),
        pct_fmt(rotce + 6.0),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**DuPont Decomposition of ROTCE**\n\n"
        f"- Formula: $\\text{{ROTCE}} = \\text{{Operating Profit Margin}} \\times \\text{{Capital Turnover Rate}}$\n"
        f"- $\\text{{ROTCE}} = {pct_fmt(margin_pct)} \\times {turnover_rate} = \\mathbf{{{ans_str}}}$\n\n"
        f"This decomposition proves that business return can be boosted either by raising the profit margin per rand "
        f"of sales or by turning over capital employed more rapidly."
    )
    h = make_hints(
        "Multiply the Operating Profit Margin percentage by the Capital Turnover rate.",
        f"Evaluate Calculation: {margin_pct}% x {turnover_rate} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1000000, 600000, 240000, int(1000000 * margin_pct / 100))
    return finish("38_dupont_decomposition_profit_margin_asset_turnover", q, opts, ai, worked, h, d)


def arch_39(seed: int, **kw: Any) -> Dict[str, Any]:
    """39: Evaluating the financial wisdom of retaining earnings vs distributing full profits to partners."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    profit = r.randint(30, 50) * 10000

    q = (
        f"**{biz}** earned Net Profit of {rand_fmt(profit)}. Partner 1 wishes to distribute 100% of profit as cash "
        f"drawings. Partner 2 proposes retaining 35% of profit in the business current accounts to fund next year's "
        f"inventory expansion.\n\n"
        f"Which financial argument best supports Partner 2's proposal to retain earnings?"
    )
    ans = (
        f"Retained profits provide cost-effective internal financing, preserving business liquidity and avoiding "
        f"expensive external bank loans with high interest charges."
    )
    wrongs = [
        f"Retaining profit ensures the business pays 0% value added tax on sales.",
        f"Retained profits can be hidden from SARS to eliminate income tax liabilities.",
        f"Distributing 100% of profits is required by law because partnerships are not permitted to retain funds.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Financial Merits of Retaining Partnership Profits**\n\n"
        f"- **Internal Financing**: Retaining a portion of profits strengthens the firm's working capital.\n"
        f"- **Debt Avoidance**: Relying on retained funds avoids taking commercial loans, saving finance charges and keeping gearing low.\n"
        f"- **Liquidity Protection**: Withdrawing 100% of profit can lead to cash shortages and bank overdraft penalties.\n\n"
        f"Partner 2's strategy ensures sustainable growth and safeguards solvency."
    )
    h = make_hints(
        "Consider the cost of external debt vs using internally generated profit to fund business needs.",
        "Internal retained profits reduce reliance on expensive bank borrowings and protect liquidity.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, 2.4, 0.3, biz)
    return finish("39_retaining_earnings_versus_distributing_full_profits", q, opts, ai, worked, h, d)


def arch_40(seed: int, **kw: Any) -> Dict[str, Any]:
    """40: Reconstructing opening or closing partner equity from ROPE and Net Profit data."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    rope = pick(r, [12.0, 15.0, 16.0, 20.0])
    avg_eq = r.randint(70, 110) * 10000
    net_profit = int(round(avg_eq * rope / 100))
    close_eq = avg_eq + r.randint(5, 15) * 10000
    open_eq = int(2 * avg_eq - close_eq)
    ans_str = rand_fmt(open_eq)

    q = (
        f"**{biz}** earned a Net Profit of **{rand_fmt(net_profit)}** for the year, achieving a Return on Partners' "
        f"Equity (ROPE) of **{pct_fmt(rope)}**.\n"
        f"Partners' Equity at the end of the year was **{rand_fmt(close_eq)}**.\n\n"
        f"Reconstruct the **Opening Partners' Equity** at the beginning of the year."
    )
    wrongs = [
        rand_fmt(avg_eq),
        rand_fmt(close_eq - net_profit),
        rand_fmt(open_eq + 120000),
        rand_fmt(max(100000, open_eq - 90000)),
        rand_fmt(close_eq + 50000),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Reconstruction of Opening Partners' Equity**\n\n"
        f"1. **Calculate Average Equity**:\n"
        f"   - $\\text{{ROPE}} = \\frac{{\\text{{Net Profit}}}}{{\\text{{Average Equity}}}} \\times 100$\n"
        f"   - $\\text{{Average Equity}} = \\frac{{{rand_fmt(net_profit)}}}{{{rope} / 100}} = {rand_fmt(avg_eq)}$\n\n"
        f"2. **Reconstruct Opening Equity**:\n"
        f"   - $\\text{{Average Equity}} = \\frac{{\\text{{Opening Equity}} + \\text{{Closing Equity}}}}{{2}}$\n"
        f"   - $\\text{{Opening Equity}} = 2 \\times {rand_fmt(avg_eq)} - {rand_fmt(close_eq)} = \\mathbf{{{ans_str}}}$"
    )
    h = make_hints(
        "First find Average Equity by dividing Net Profit by ROPE, then use Average = (Open + Close) / 2.",
        f"Evaluate Average Equity = {rand_fmt(net_profit)} / {rope}% = {rand_fmt(avg_eq)}. Opening = 2 x {rand_fmt(avg_eq)} - {rand_fmt(close_eq)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, rope, 8.5, "Firm Average", rope, "Target", rope, biz)
    return finish("40_reconstructing_opening_or_closing_equity_from_rope", q, opts, ai, worked, h, d)


# =====================================================================
# 41–50: INTEGRATED EVALUATION, FINANCIAL HEALTH & MANAGEMENT REPORTING
# =====================================================================

def arch_41(seed: int, **kw: Any) -> Dict[str, Any]:
    """41: Multi-ratio financial dashboard analysis for a retail partnership."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    cr = 1.3
    at = 0.5
    debtor_days = 58
    creditor_days = 30

    table = [
        ["Financial Indicator", "Result", "Standard Benchmark"],
        ["Current Ratio", ratio_fmt(cr), "2,0:1"],
        ["Acid-Test Ratio", ratio_fmt(at), "1,0:1"],
        ["Debtors Collection Period", f"{debtor_days} days", "30 days"],
        ["Creditors Payment Period", f"{creditor_days} days", "60 to 90 days"],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"The financial controller of **{biz}** ({city}) prepares the following liquidity dashboard:\n\n"
        f"{md}\n\n"
        f"Identify the **most critical working capital bottleneck** facing this business."
    )
    ans = (
        f"The business takes {debtor_days} days to collect cash from customers but pays creditors in only {creditor_days} days, "
        f"creating a {debtor_days - creditor_days}-day cash flow gap that severely strains liquidity."
    )
    wrongs = [
        f"The Current Ratio of {ratio_fmt(cr)} is excessively high and indicates idle uninvested cash.",
        f"Creditors are allowing too much credit time, causing supplier relationships to deteriorate.",
        f"The Acid-Test Ratio of {ratio_fmt(at)} is optimal and proves the business has zero excess inventory.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Working Capital Dashboard Analysis**\n\n"
        f"- **Debtors vs Creditors**: Debtors pay in {debtor_days} days (slow collection), while creditors are paid in {creditor_days} days.\n"
        f"- **Deficit Window**: The business must finance {debtor_days - creditor_days} days of operations before collecting cash.\n"
        f"- **Severe Acid-Test Deficit**: Acid-test of {ratio_fmt(at)} confirms that without selling stock, the business cannot cover short-term debts."
    )
    h = make_hints(
        "Look at the mismatch between debtor collection days and creditor payment days.",
        f"Debtors take {debtor_days} days to pay, but creditors must be paid in {creditor_days} days, creating a {debtor_days - creditor_days} day gap.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 60, debtor_days, creditor_days, biz)
    return finish("41_multi_ratio_financial_dashboard_retail_partnership", q, opts, ai, worked, h, d)


def arch_42(seed: int, **kw: Any) -> Dict[str, Any]:
    """42: Formulating strategic advice for a partnership with deteriorating liquidity."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}**'s Current Ratio deteriorated from 2,1:1 to 1,2:1, and its Acid-Test Ratio dropped from 1,1:1 to 0,5:1 over the past year. "
        f"Which combination of management strategies should the partners implement immediately?"
    )
    ans = (
        "Offer early settlement discounts to debtors to accelerate collections, conduct clearance sales to convert slow-moving "
        "stock into cash, and negotiate extended 60-day credit terms with suppliers."
    )
    wrongs = [
        "Take on an expensive short-term bank overdraft to distribute higher cash drawings to the partners.",
        "Purchase additional non-current vehicles on credit and halt all credit sales to customers.",
        "Increase selling prices by 50% across all lines to reduce inventory movement and increase markups.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Strategic Remediation for Deteriorating Liquidity**\n\n"
        f"1. **Accelerate Inflows**: Provide 5% settlement discount for debtors paying within 15 days.\n"
        f"2. **Unlock Stock**: Discount slow-moving inventory to inject liquid cash.\n"
        f"3. **Delay Outflows**: Negotiate 60–90 day terms with suppliers without incurring interest penalties.\n"
        f"4. **Restrict Drawings**: Cap partner cash withdrawals until liquidity stabilizes above 1,8:1."
    )
    h = make_hints(
        "Look for strategies that speed up cash inflows, liquidate inventory, and extend supplier credit.",
        "Speed up debtor payments, hold clearance sales for cash, and negotiate longer payment terms with suppliers.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, 1.2, 0.5, biz)
    return finish("42_strategic_advice_deteriorating_liquidity", q, opts, ai, worked, h, d)


def arch_43(seed: int, **kw: Any) -> Dict[str, Any]:
    """43: Formulating strategic advice for a partnership with declining profit margins despite rising sales."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    sales_growth = pick(r, [20, 25, 30])
    np_drop = pick(r, [15, 20, 25])

    q = (
        f"**{biz}** increased Sales Turnover by **{pct_fmt(sales_growth)}** this year, yet its Net Profit on Sales "
        f"margin declined by **{pct_fmt(np_drop)}**.\n\n"
        f"What is the most probable cause of this paradox, and what corrective action is required?"
    )
    ans = (
        "The sales growth was achieved by granting excessive trade discounts, while operating expenses (such as overtime, "
        "delivery costs, and administrative overheads) grew out of control; management must review discounting policies and enforce tight expense budgets."
    )
    wrongs = [
        "The business purchased too many fixed assets which were incorrectly expensed as advertising in the trading section.",
        "Debtors paid their accounts too quickly, depriving the business of interest income on overdue accounts.",
        "Cost of sales decreased significantly, causing gross profit to fall below zero.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Analysis of Declining Profit Margins Despite Turnover Growth**\n\n"
        f"- **The Volume Trap**: Generating higher sales turnover does not guarantee higher profit if prices are "
        f"discounted too heavily or if operating expenses scale faster than gross profit.\n"
        f"- **Corrective Steps**:\n"
        f"  1. Audit cost of sales and restore target markup percentages.\n"
        f"  2. Implement zero-based expense budgeting for utilities, consumables, and wages.\n"
        f"  3. Focus on high-margin product lines rather than sheer sales volume."
    )
    h = make_hints(
        "Consider how sales can rise while profit falls: heavy discounting and runaway operating expenses.",
        "Excessive discounts reduce gross profit per unit, and uncontrolled operating expenses erode net profit.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1200000, 800000, 320000, 80000)
    return finish("43_strategic_advice_declining_profit_margins_rising_turnover", q, opts, ai, worked, h, d)


def arch_44(seed: int, **kw: Any) -> Dict[str, Any]:
    """44: Formulating strategic advice for a partnership with excessive debtors collection periods."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    actual_days = pick(r, [58, 64, 72, 85])

    q = (
        f"The credit terms of **{biz}** require all credit customers to settle within 30 days. "
        f"However, the calculated Debtors Collection Period is **{actual_days} days**.\n\n"
        f"Which internal credit control procedure should be adopted to rectify this problem?"
    )
    ans = (
        "Screen all new applicants using credit bureaus, charge 2% monthly interest on overdue accounts, and immediately "
        "suspend credit facilities to defaulting customers until accounts are fully settled."
    )
    wrongs = [
        "Eliminate credit limits and permit customers to pay whenever they are able to.",
        "Refuse to send monthly debtor statements to avoid offending late-paying customers.",
        "Write off all debtor accounts overdue by more than 30 days as irrecoverable bad debts immediately.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Credit Control Remediation for Overdue Debtors**\n\n"
        f"- **Target Norm**: 30 days\n"
        f"- **Actual Collection**: {actual_days} days (Delay of {actual_days - 30} days)\n\n"
        f"**Recommended Internal Controls**:\n"
        f"1. **Credit Vetting**: Enforce strict background and credit bureau checks before granting credit.\n"
        f"2. **Overdue Penalties**: Charge interest on overdue accounts per South African National Credit Act guidelines.\n"
        f"3. **Credit Stop**: Freeze accounts immediately once credit limit or payment period is breached.\n"
        f"4. **Incentives**: Offer 2,5% early settlement discount for settlement within 10 days."
    )
    h = make_hints(
        "Identify standard accounting credit control measures: credit vetting, overdue interest, credit stop.",
        "Perform credit checks, charge interest on late accounts, and stop further credit to defaulters.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 45, actual_days, 60, biz)
    return finish("44_strategic_advice_excessive_debtors_collection_period", q, opts, ai, worked, h, d)


def arch_45(seed: int, **kw: Any) -> Dict[str, Any]:
    """45: Assessing the impact of inflation on comparative financial statement analysis."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    nominal_growth = pick(r, [5.0, 6.0])
    inflation_rate = pick(r, [7.5, 8.0, 8.5])

    q = (
        f"**{biz}** recorded a **{pct_fmt(nominal_growth)}** increase in Sales Turnover (from R1 000 000 to R{int(1000000 * (1 + nominal_growth / 100)):,}). "
        f"During the same period, the annual CPI inflation rate was **{pct_fmt(inflation_rate)}**.\n\n"
        f"How should the partners interpret this sales performance?"
    )
    ans = (
        f"In real economic terms, sales contracted by approximately {pct_fmt(inflation_rate - nominal_growth)}; "
        f"the apparent revenue growth was merely caused by inflationary price increases rather than an increase in physical units sold."
    )
    wrongs = [
        f"Sales grew in real terms by {pct_fmt(nominal_growth + inflation_rate)} after compounding for price elasticity.",
        f"Inflation has no bearing on sales figures because financial statements are recorded at historical cost.",
        f"The business expanded its physical market share because nominal sales grew by {pct_fmt(nominal_growth)}.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    real_diff = pct_fmt(inflation_rate - nominal_growth)
    worked = (
        f"**Impact of Inflation on Financial Statement Interpretation**\n\n"
        f"- Nominal Sales Growth: +{pct_fmt(nominal_growth)}\n"
        f"- Inflation Benchmark (CPI): +{pct_fmt(inflation_rate)}\n"
        f"- Real Growth Adjustment: ${pct_fmt(nominal_growth)} - {pct_fmt(inflation_rate)} = -{real_diff}$\n\n"
        f"**Conclusion**: If sales revenue rises by less than the rate of general inflation, the business has actually "
        f"sold fewer physical products. Managers must adjust comparative figures for inflation to avoid false optimism."
    )
    h = make_hints(
        "Compare nominal sales growth with the inflation rate. If inflation is higher, real volume declined.",
        f"Inflation ({pct_fmt(inflation_rate)}) was higher than nominal growth ({pct_fmt(nominal_growth)}), meaning real contraction.",
        worked,
    )
    d = build_profitability_cascade_waterfall_svg(r, 1060000, 650000, 260000, 150000)
    return finish("45_impact_of_inflation_on_comparative_statement_analysis", q, opts, ai, worked, h, d)


def arch_46(seed: int, **kw: Any) -> Dict[str, Any]:
    """46: Evaluating the trade-off between aggressive expansion (debt-financed) vs conservative stability."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    de = pick(r, [1.2, 1.4, 1.5])
    loan_amt = 500000

    q = (
        f"**{biz}** currently has a Debt-Equity Ratio of **{ratio_fmt(de)}** (exceeding the 1:1 norm). "
        f"The partners plan to fund a {rand_fmt(loan_amt)} warehouse expansion.\n"
        f"- **Option A**: Secure another commercial bank mortgage loan at 13% interest.\n"
        f"- **Option B**: Admit a third partner who will contribute {rand_fmt(loan_amt)} cash equity.\n\n"
        f"Which option should the partners choose to maintain financial stability?"
    )
    ans = (
        f"Option B (Admit a partner): Since the business is already highly geared ({ratio_fmt(de)}), introducing equity "
        f"will reduce gearing and avoid compulsory interest payments that could jeopardize the firm during downturns."
    )
    wrongs = [
        f"Option A (Bank loan): High gearing is always preferable because debt interest eliminates all taxable income.",
        f"Option A (Bank loan): Taking loans improves the solvency ratio and guarantees positive leverage.",
        f"Option B (Admit a partner): Partnerships are legally capped at exactly two partners in South Africa.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Gearing Evaluation: Debt Financing vs Equity Financing**\n\n"
        f"- **Current Position**: Debt-Equity of {ratio_fmt(de)} indicates high financial gearing and existing risk.\n"
        f"- **Option A Impact**: Adding {rand_fmt(loan_amt)} loan pushes debt-equity even higher, creating heavy fixed interest charges.\n"
        f"- **Option B Impact**: Adding {rand_fmt(loan_amt)} equity dilutes debt-equity, improving solvency and financial resilience.\n\n"
        f"**Recommendation**: Choose **Option B** to avoid over-gearing and insolvency risk."
    )
    h = make_hints(
        "Look at the current Debt-Equity ratio. If already above 1:1, taking more debt increases insolvency risk.",
        f"Debt-Equity is {ratio_fmt(de)} (high gearing). Equity financing (Option B) is safer.",
        worked,
    )
    d = build_solvency_gearing_gauge_svg(r, 1.5, de, biz)
    return finish("46_debt_financed_expansion_versus_conservative_stability", q, opts, ai, worked, h, d)


def arch_47(seed: int, **kw: Any) -> Dict[str, Any]:
    """47: Analyzing the ethical implications of manipulating stock valuations to inflate liquidity and profit ratios."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inflation_amt = pick(r, [100000, 150000, 200000])

    q = (
        f"Prior to submitting financial statements to the bank for an overdraft application, a partner of **{biz}** "
        f"suggests valuing closing inventory at selling price instead of cost price, artificially increasing closing "
        f"stock by **{rand_fmt(inflation_amt)}**.\n\n"
        f"Identify the accounting violation and ethical consequence of this proposal."
    )
    ans = (
        "It violates the Prudence/Historical Cost principle, artificially inflates Gross Profit, Net Profit, and the Current Ratio, "
        "and constitutes fraudulent misrepresentation to deceive the bank."
    )
    wrongs = [
        "It is standard acceptable practice because trading inventory should always be valued at projected future retail prices.",
        "It reduces the Net Profit of the business, saving the partnership substantial VAT and income tax.",
        "It only violates the Business Entity concept but has zero impact on reported profitability or liquidity.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Ethical & Accounting Analysis of Inventory Valuation Manipulation**\n\n"
        f"- **Accounting Principles Violated**:\n"
        f"  1. **Historical Cost & Prudence**: Inventories must be valued at lower of cost or net realizable value, never inflated selling price.\n"
        f"  2. **Matching Principle**: Anticipating unearned profit before sales occur distorts current period performance.\n\n"
        f"- **Financial Distortion**: Closing stock is deducted from Cost of Sales. Artificially raising closing stock by "
        f"{rand_fmt(inflation_amt)} reduces Cost of Sales by {rand_fmt(inflation_amt)}, falsely boosting Gross Profit and Current Assets.\n\n"
        f"- **Ethical Verdict**: Fraudulent window-dressing intended to mislead lenders."
    )
    h = make_hints(
        "Overstating closing stock decreases Cost of Sales and artificially boosts Gross Profit and Current Assets.",
        "It violates the Prudence principle and constitutes fraud by misrepresenting financial health to the bank.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, 1.8, 0.9, biz)
    return finish("47_ethical_implications_inventory_valuation_manipulation", q, opts, ai, worked, h, d)


def arch_48(seed: int, **kw: Any) -> Dict[str, Any]:
    """48: Identifying window-dressing techniques in financial statements near year-end."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ca_before = 400000
    cl_before = 300000
    payoff = 100000

    cr_before = ca_before / cl_before
    cr_after = (ca_before - payoff) / (cl_before - payoff)

    q = (
        f"On the day before year-end, **{biz}** had Current Assets of {rand_fmt(ca_before)} and Current Liabilities of "
        f"{rand_fmt(cl_before)} (Current Ratio = {ratio_fmt(cr_before)}). The partners used {rand_fmt(payoff)} cash to "
        f"pay off short-term creditors, resulting in a new Current Ratio of **{ratio_fmt(cr_after)}**.\n\n"
        f"What is this practice termed, and what is its true effect?"
    )
    ans = (
        f"Window-dressing: an artificial transaction executed just before the balance sheet date to create a cosmetically "
        f"superior Current Ratio ({ratio_fmt(cr_after)}) without improving the genuine operational cash flow of the business."
    )
    wrongs = [
        "Prudent debt management that permanently doubles the operating profit margin of the partnership.",
        "An illegal money laundering scheme punishable by immediate dissolution of the partnership under CAPS rules.",
        "A standard depreciation adjustment that reallocates fixed asset costs into current liabilities.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Window-Dressing Mechanism**\n\n"
        f"- **Before Payment**: $\\text{{Current Ratio}} = \\frac{{{rand_fmt(ca_before)}}}{{{rand_fmt(cl_before)}}} = {ratio_fmt(cr_before)}$\n"
        f"- **Transaction**: Paying {rand_fmt(payoff)} reduces both numerator and denominator by {rand_fmt(payoff)}.\n"
        f"- **After Payment**: $\\text{{Current Ratio}} = \\frac{{{rand_fmt(ca_before - payoff)}}}{{{rand_fmt(cl_before - payoff)}}} = \\mathbf{{{ratio_fmt(cr_after)}}}$\n\n"
        f"**Interpretation**: Although the ratio appears healthier on paper, actual liquid cash was drained by {rand_fmt(payoff)}, "
        f"leaving the business with less cash buffer for upcoming payroll and operating expenses."
    )
    h = make_hints(
        "Notice how paying a liability with cash changes both Current Assets and Current Liabilities equally.",
        f"Current Ratio jumped from {ratio_fmt(cr_before)} to {ratio_fmt(cr_after)}. This cosmetic maneuver is called window-dressing.",
        worked,
    )
    d = build_liquidity_thermometer_gauge_svg(r, cr_after, 0.7, biz)
    return finish("48_window_dressing_identification_near_year_end", q, opts, ai, worked, h, d)


def arch_49(seed: int, **kw: Any) -> Dict[str, Any]:
    """49: Comprehensive 6-indicator comparative analysis table across Partner A and Partner B."""
    r = random.Random(seed)
    p_a = "B. Khumalo"
    p_b = "J. Van Wyk"
    cap_a = 500000
    cap_b = 300000
    sal_a = 120000
    sal_b = 180000
    int_a = int(cap_a * 0.10)
    int_b = int(cap_b * 0.10)
    rem_a = 75000
    rem_b = 75000

    tot_a = sal_a + int_a + rem_a
    tot_b = sal_b + int_b + rem_b

    rope_a = (tot_a / cap_a) * 100
    rope_b = (tot_b / cap_b) * 100
    ans_str = pct_fmt(rope_b)

    table = [
        ["Appropriation Component", p_a, p_b, "Total"],
        ["Capital Contribution", rand_fmt(cap_a), rand_fmt(cap_b), rand_fmt(cap_a + cap_b)],
        ["Partner Salary Allowance", rand_fmt(sal_a), rand_fmt(sal_b), rand_fmt(sal_a + sal_b)],
        ["Interest on Capital (10%)", rand_fmt(int_a), rand_fmt(int_b), rand_fmt(int_a + int_b)],
        ["Share of Remaining Profit", rand_fmt(rem_a), rand_fmt(rem_b), rand_fmt(rem_a + rem_b)],
        ["Total Earnings", rand_fmt(tot_a), rand_fmt(tot_b), rand_fmt(tot_a + tot_b)],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"Khumalo & Van Wyk Suppliers present the following 6-indicator comparative partner table:\n\n"
        f"{md}\n\n"
        f"Calculate the **% Return on Equity earned by {p_b}**."
    )
    wrongs = [
        pct_fmt(rope_b + 4.5),
        pct_fmt(max(2.0, rope_b - 3.8)),
        pct_fmt(rope_a),
        pct_fmt(((tot_a + tot_b) / (cap_a + cap_b)) * 100),
        pct_fmt(rope_b + 6.8),
    ]
    opts, ai = shuffle_options(r, ans_str, wrongs)
    worked = (
        f"**Comparative Partner Return Calculation for {p_b}**\n\n"
        f"1. **Total Earnings for {p_b}**:\n"
        f"   - Salary: {rand_fmt(sal_b)}\n"
        f"   - Interest on Capital: {rand_fmt(int_b)}\n"
        f"   - Share of Profit: {rand_fmt(rem_b)}\n"
        f"   - Total = ${rand_fmt(sal_b)} + {rand_fmt(int_b)} + {rand_fmt(rem_b)} = {rand_fmt(tot_b)}$\n\n"
        f"2. **Return on Equity Formula**:\n"
        f"   - $\\text{{ROPE}} = \\frac{{{rand_fmt(tot_b)}}}{{{rand_fmt(cap_b)}}} \\times 100 = \\mathbf{{{ans_str}}}$\n\n"
        f"*(For comparison, {p_a} achieved a return of {pct_fmt(rope_a)} on an equity of {rand_fmt(cap_a)}.)*"
    )
    h = make_hints(
        f"Divide {p_b}'s Total Earnings ({rand_fmt(tot_b)}) by {p_b}'s Capital ({rand_fmt(cap_b)}) and multiply by 100.",
        f"Evaluate Calculation: ({rand_fmt(tot_b)} / {rand_fmt(cap_b)}) x 100 carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_partner_equity_rope_bar_svg(r, (tot_a + tot_b) / (cap_a + cap_b) * 100, 8.5, p_a, rope_a, p_b, rope_b, "Khumalo & Van Wyk Suppliers")
    return finish("49_comprehensive_six_indicator_comparative_partner_table", q, opts, ai, worked, h, d)


def arch_50(seed: int, **kw: Any) -> Dict[str, Any]:
    """50: Master Case: comprehensive 12-indicator financial health audit, comparative ratio evaluation, and executive report."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)

    table = [
        ["Financial Indicator", "2025 (Previous)", "2026 (Current)", "Industry Benchmark / Target"],
        ["% Gross Profit on Sales", "42,0%", "36,5%", "40,0%"],
        ["% Operating Expenses on Sales", "22,0%", "27,8%", "20,0% to 23,0%"],
        ["% Net Profit on Sales", "18,5%", "8,2%", "15,0%"],
        ["Current Ratio", "2,1:1", "1,2:1", "2,0:1"],
        ["Acid-Test Ratio", "1,1:1", "0,4:1", "1,0:1"],
        ["Stock Turnover Rate", "6,5 times", "3,2 times", "6,0 times per year"],
        ["Stock Holding Period", "56 days", "114 days", "60 days"],
        ["Debtors Collection Period", "32 days", "68 days", "30 days"],
        ["Creditors Payment Period", "45 days", "30 days", "60 to 90 days"],
        ["Solvency Ratio", "2,8:1", "2,1:1", "Above 2,0:1"],
        ["Debt-Equity Ratio", "0,3:1", "0,9:1", "Below 1,0:1"],
        ["Return on Partners' Equity (ROPE)", "21,5%", "9,4%", "Fixed Deposit 8,5%"],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"**MASTER CASE: EXECUTIVE FINANCIAL HEALTH AUDIT REPORT**\n\n"
        f"The partners of **{biz}** ({city}) commissioned a full 12-indicator financial audit across the last two years:\n\n"
        f"{md}\n\n"
        f"Based on this comprehensive report, which prioritized executive summary should be presented to the partners?"
    )
    ans = (
        "The business is facing an acute working capital crisis: inventory is severely overstocked (stock holding days doubled to 114 days), "
        "debtor collections have blown out to 68 days while creditors are paid prematurely in 30 days, causing the acid-test ratio to collapse to 0,4:1; "
        "management must liquidate excess inventory, enforce strict credit vetting, and curtail runaway operating expenses."
    )
    wrongs = [
        "The business has achieved outstanding financial results across all areas; profitability, liquidity, and asset turnover have all improved to record levels.",
        "The business is technically bankrupt and legally insolvent because its Solvency Ratio of 2,1:1 requires immediate liquidation by the Master of the High Court.",
        "The partners should immediately distribute all cash reserves as increased salaries because the Return on Partners' Equity remains above 5%.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Master Case Comprehensive Executive Debrief**\n\n"
        f"1. **Profitability Collapse**: Net profit margin plummeted from 18,5% to 8,2% due to shrinking gross margin (discounting) and soaring expenses (27,8% of sales).\n"
        f"2. **Severe Illiquidity**: Acid-test ratio plunged to 0,4:1 (norm 1:1). The business has only 40c of liquid assets per R1 of short-term debt.\n"
        f"3. **Inventory Lock-Up**: Stock turnover halved from 6,5 to 3,2 times; stock sits for 114 days (nearly 4 months), consuming precious cash.\n"
        f"4. **Working Capital Gap**: Debtors take 68 days to pay, but creditors are paid in 30 days. This 38-day negative window drains cash.\n"
        f"5. **Return on Equity**: ROPE collapsed from 21,5% to 9,4%, barely beating the risk-free fixed deposit (8,5%).\n\n"
        f"**Executive Action Plan**: (1) Halt inventory purchases and run clearance promotions; (2) Enforce credit limits and offer settlement discounts; (3) Freeze non-essential operating expenses."
    )
    h = make_hints(
        "Examine the trend across liquidity (acid-test 0,4:1), stock days (114 days), and debtor days (68 days vs creditor 30 days).",
        "A severe liquidity bottleneck caused by slow-moving stock and tardy debtors is choking cash flow.",
        worked,
    )
    d = build_working_capital_cycle_timeline_svg(r, 114, 68, 30, biz)
    return finish("50_master_case_financial_health_audit_and_executive_report", q, opts, ai, worked, h, d)


# =====================================================================
# REGISTRY EXPORT
# =====================================================================

_FUNCS = [
    arch_26, arch_27, arch_28, arch_29, arch_30,
    arch_31, arch_32, arch_33, arch_34, arch_35,
    arch_36, arch_37, arch_38, arch_39, arch_40,
    arch_41, arch_42, arch_43, arch_44, arch_45,
    arch_46, arch_47, arch_48, arch_49, arch_50,
]

_KEYS = [
    "26_additional_capital_contribution_impact_on_solvency_gearing",
    "27_new_mortgage_loan_impact_on_solvency_and_gearing",
    "28_solvency_diagnosis_illiquidity_versus_true_insolvency",
    "29_tracing_balance_sheet_figures_to_solvency_and_gearing",
    "30_comparative_financial_risk_profiles_competing_partnerships",
    "31_return_on_partners_equity_rope_calculation",
    "32_return_on_total_capital_employed_rotce_calculation",
    "33_benchmarking_rope_against_alternative_fixed_deposits",
    "34_individual_partner_return_on_equity_comparison",
    "35_fairness_of_profit_sharing_capital_versus_labor",
    "36_excessive_partner_drawings_impact_on_liquidity_and_rope",
    "37_three_year_trend_analysis_partner_returns",
    "38_dupont_decomposition_profit_margin_asset_turnover",
    "39_retaining_earnings_versus_distributing_full_profits",
    "40_reconstructing_opening_or_closing_equity_from_rope",
    "41_multi_ratio_financial_dashboard_retail_partnership",
    "42_strategic_advice_deteriorating_liquidity",
    "43_strategic_advice_declining_profit_margins_rising_turnover",
    "44_strategic_advice_excessive_debtors_collection_period",
    "45_impact_of_inflation_on_comparative_statement_analysis",
    "46_debt_financed_expansion_versus_conservative_stability",
    "47_ethical_implications_inventory_valuation_manipulation",
    "48_window_dressing_identification_near_year_end",
    "49_comprehensive_six_indicator_comparative_partner_table",
    "50_master_case_financial_health_audit_and_executive_report",
]

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_26_50: List[str] = list(_KEYS)

"""Grade 12 Accounting: Financial Indicators — Archetypes 26 to 50.

Covers:
- Solvency, Gearing & Financial Risk (26–35)
- Return on Investment & Shareholder Indicators (36–45)
- Strategic Evaluation, King IV Commentary & Master Case (46–50)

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
# 26–35: SOLVENCY, GEARING & FINANCIAL RISK
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Solvency ratio (TA : TL) calculation, 2:1 norm."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    tl = r.randint(25, 45) * 100000
    solv_ratio = r.choice([2.2, 2.5, 2.8, 3.1])
    ta = int(tl * solv_ratio)

    q_text = (
        f"The audited Balance Sheet of **{company}** reveals:\n\n"
        f"- Total Assets (Non-Current + Current Assets): **{rand_fmt(ta)}**\n"
        f"- Total Liabilities (Non-Current + Current Liabilities): **{rand_fmt(tl)}**\n\n"
        f"Calculate the **Solvency Ratio** and evaluate long-term financial viability against the **2:1 commercial norm**."
    )

    w1 = tl / ta
    w2 = solv_ratio + 0.6

    options = [
        f"{ratio_fmt(solv_ratio)} (Sound solvency: Total assets exceed total liabilities by a wide margin, ensuring long-term creditor safety)",
        f"{ratio_fmt(w1)} (Inverted ratio: Total Liabilities / Total Assets)",
        f"{ratio_fmt(w2)} (Calculation error)",
        f"1.0 : 1 (Confused with acid-test ratio)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{ratio_fmt(solv_ratio)} (Sound solvency: Total assets exceed total liabilities by a wide margin, ensuring long-term creditor safety)"
    )

    worked = (
        f"**Solvency Ratio Calculation**\n\n"
        f"1. **Formula**: $\\text{{Solvency Ratio}} = \\frac{{\\text{{Total Assets}}}}{{\\text{{Total Liabilities}}}} : 1$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(ta)}}}{{{rand_fmt(tl)}}} = \\mathbf{{{ratio_fmt(solv_ratio)}}}$\n"
        f"3. **Norm & Interpretation**: The standard norm is > 2:1. For every R1 of total debt owed to third parties, the company owns R{solv_ratio:.1f} of total assets, proving healthy solvency."
    )

    hints = make_hints(
        "Solvency Ratio = Total Assets : Total Liabilities.",
        "Divide Total Assets by Total Liabilities and compare against 2:1.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("26_solvency_ratio_calculation_and_evaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Net Asset Value (NAV) per share in cents (Total Equity / Number of Issued Shares)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    shares = 1000000
    share_cap = 6000000
    retained_inc = 2500000
    total_equity = share_cap + retained_inc  # 8 500 000
    nav_rands = total_equity / shares        # R8.50
    nav_cents = int(nav_rands * 100)         # 850 cents

    q_text = (
        f"The capital and reserves of **{company}** on 28 February reflect:\n\n"
        f"- Ordinary Share Capital (Note 7): **{rand_fmt(share_cap)}**\n"
        f"- Retained Income (Note 8): **{rand_fmt(retained_inc)}**\n"
        f"- Number of issued ordinary shares: **{shares:,}**\n\n"
        f"Calculate the **Net Asset Value (NAV) per share in cents**."
    )

    w1 = int((share_cap / shares) * 100)  # omitted retained income
    w2 = nav_cents + 100
    w3 = int((retained_inc / shares) * 100)

    options = [
        f"{nav_cents} cents per share (R{nav_rands:.2f})",
        f"{w1} cents per share (omitted Retained Income from total equity)",
        f"{w3} cents per share (only considered Retained Income)",
        f"{w2} cents per share (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{nav_cents} cents per share (R{nav_rands:.2f})")

    worked = (
        f"**Net Asset Value (NAV) per Share Calculation**\n\n"
        f"1. **Total Ordinary Shareholders' Equity** = Share Capital ({rand_fmt(share_cap)}) + Retained Income ({rand_fmt(retained_inc)}) = **{rand_fmt(total_equity)}**\n"
        f"2. **NAV per Share (Rands)** = $\\frac{{{rand_fmt(total_equity)}}}{{{shares:,}\\text{{ shares}}}} = \\mathbf{{R{nav_rands:.2f}}}$\n"
        f"3. **In Cents**: R{nav_rands:.2f} x 100 = **{nav_cents} cents per share**."
    )

    hints = make_hints(
        "Total Equity = Ordinary Share Capital + Retained Income.",
        "NAV per share = Total Equity / Number of Issued Shares (multiply by 100 for cents).",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company, equity_multiplier=1.4)
    return finish("27_net_asset_value_nav_per_share_in_cents", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Comparison of NAV per share against JSE market price."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    nav_cents = 750   # R7.50 book value
    market_price = r.choice([950, 1050, 1150])  # JSE market price in cents
    premium_cents = market_price - nav_cents
    premium_pct = (premium_cents / nav_cents) * 100

    q_text = (
        f"The audited financial statements of **{company}** confirm a **Net Asset Value (NAV) per share** of "
        f"**{nav_cents} cents** (R{nav_cents / 100:.2f}). The shares are actively trading on the JSE at "
        f"**{market_price} cents** (R{market_price / 100:.2f}) per share.\n\n"
        f"Why is the **market price trading at a {pct_fmt(premium_pct)} premium** above the book NAV?"
    )

    options = [
        f"Investors have strong confidence in the company's future growth, high return on equity, brand reputation, and skilled leadership, causing buyers to pay more than historical accounting book value.",
        f"The external auditor made an accounting mistake and failed to count physical inventory.",
        f"Shares are legally required to trade at double their book value under JSE listing rules.",
        f"The company owes excessive provisional tax to SARS.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Investors have strong confidence in the company's future growth, high return on equity, brand reputation, and skilled leadership, causing buyers to pay more than historical accounting book value."
    )

    worked = (
        f"**NAV vs JSE Market Price Analysis**\n\n"
        f"1. **Accounting Book Value (NAV)**: {nav_cents} cents (historical cost minus accumulated depreciation and liabilities).\n"
        f"2. **Market Price**: {market_price} cents (determined by willing buyers and sellers on the JSE).\n"
        f"3. **Premium Reason**: Book value ignores unrecorded intellectual property, loyal customer base, and future cash flow potential. A market premium indicates robust investor optimism."
    )

    hints = make_hints(
        "Why do investors pay more on the stock exchange than the accounting book value?",
        "Market price factors in future profit expectations and brand value.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("28_nav_vs_jse_market_price_comparison", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Debt-equity ratio calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    equity = 6000000
    de_ratio = r.choice([0.3, 0.4, 0.6, 0.8])
    loan = int(equity * de_ratio)

    q_text = (
        f"The capital structure of **{company}** shows:\n\n"
        f"- Non-Current Liabilities (Standard Bank Loan at 11%): **{rand_fmt(loan)}**\n"
        f"- Ordinary Shareholders' Equity: **{rand_fmt(equity)}**\n\n"
        f"Calculate the **Debt-Equity Ratio**."
    )

    w1 = equity / loan
    w2 = de_ratio + 0.3

    options = [
        f"{ratio_fmt(de_ratio)}",
        f"{ratio_fmt(w1)} (Inverted ratio: Equity / Debt)",
        f"{ratio_fmt(w2)} (Calculation error)",
        f"1.0 : 1 (Neutral assumption)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{ratio_fmt(de_ratio)}")

    worked = (
        f"**Debt-Equity Ratio Calculation**\n\n"
        f"1. **Formula**: $\\text{{Debt-Equity Ratio}} = \\frac{{\\text{{Non-Current Liabilities}}}}{{\\text{{Shareholders' Equity}}}} : 1$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(loan)}}}{{{rand_fmt(equity)}}} = \\mathbf{{{ratio_fmt(de_ratio)}}}$\n"
        f"3. **Financial Meaning**: For every R1 of equity capital provided by shareholders, the company has borrowed R{de_ratio:.1f} in long-term loans."
    )

    hints = make_hints(
        "Debt-Equity Ratio = Non-Current Liabilities : Shareholders' Equity.",
        "Divide Non-Current Liabilities by Shareholders' Equity.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, debt_equity=de_ratio)
    return finish("29_debt_equity_ratio_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Evaluating high-geared vs low-geared capital structures."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    de_val = r.choice([0.2, 0.9])  # either low geared (0.2:1) or high geared (0.9:1)
    is_high = de_val > 0.50

    q_text = (
        f"**{company}** reports a Debt-Equity Ratio of **{ratio_fmt(de_val)}**. "
        f"How should the Chief Financial Officer (CFO) classify the company's **gearing status and financial risk**?"
    )

    eval_correct = (
        f"High-Geared: The company carries significant long-term debt relative to equity, exposing it to heightened financial risk and vulnerability to rising interest rates."
        if is_high
        else f"Low-Geared: The company is conservatively financed with minimal reliance on debt, resulting in low financial risk and strong borrowing capacity."
    )

    options = [
        eval_correct,
        f"Zero-Geared: Any ratio below 1.0:1 means the company has zero financial risk.",
        f"Insolvent: A company with long-term loans is automatically classified as insolvent.",
        f"Neutral Gearing: Gearing is irrelevant provided sales increase every year.",
    ]
    r.shuffle(options)
    ans_idx = options.index(eval_correct)

    worked = (
        f"**Gearing Classification & Risk Analysis**\n\n"
        f"1. **Rule of Thumb**: A Debt-Equity ratio > 0.5:1 is generally classified as **high-geared**, while < 0.5:1 is **low-geared**.\n"
        f"2. **Current Ratio**: {ratio_fmt(de_val)}.\n"
        f"3. **Risk Profile**: {eval_correct}"
    )

    hints = make_hints(
        "Is the Debt-Equity ratio greater or less than 0.5:1?",
        "Greater than 0.5:1 is high-geared (higher risk); less than 0.5:1 is low-geared (conservative).",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, debt_equity=de_val)
    return finish("30_evaluating_high_vs_low_geared_structures", q_text, options, ans_idx, worked, hints, d_spec)


def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Positive financial gearing (ROTCE > Interest rate on borrowed funds)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    rotce = 18.5
    loan_rate = 11.0

    q_text = (
        f"An analysis of **{company}** indicates:\n\n"
        f"- Return on Total Capital Employed (ROTCE): **{pct_fmt(rotce)}**\n"
        f"- Interest rate on Nedbank long-term loan: **{pct_fmt(loan_rate)}**\n\n"
        f"Determine whether the company is experiencing **positive or negative financial gearing** and explain the effect on shareholders."
    )

    options = [
        f"Positive Gearing: The company earns {pct_fmt(rotce)} on total capital which exceeds the borrowing cost of {pct_fmt(loan_rate)}; the surplus return magnifies the return to ordinary shareholders.",
        f"Negative Gearing: The company is losing money on every Rand borrowed from the bank.",
        f"Neutral Gearing: ROTCE and loan interest cancel each other out.",
        f"Financial Distress: The company cannot afford to pay its interest expense.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Positive Gearing: The company earns {pct_fmt(rotce)} on total capital which exceeds the borrowing cost of {pct_fmt(loan_rate)}; the surplus return magnifies the return to ordinary shareholders."
    )

    worked = (
        f"**Positive Financial Gearing Test**\n\n"
        f"1. **Comparison**: $\\text{{ROTCE}} ({pct_fmt(rotce)}) > \\text{{Interest Rate}} ({pct_fmt(loan_rate)})$\n"
        f"2. **Diagnosis**: **Positive Gearing**.\n"
        f"3. **Shareholder Effect**: The business generates an excess spread of {rotce - loan_rate:.1f}% on every Rand borrowed. After paying the bank's fixed interest, the excess profit belongs entirely to ordinary shareholders, driving up ROE and EPS."
    )

    hints = make_hints(
        "Compare ROTCE with the loan interest rate.",
        "If ROTCE > Interest rate, gearing is positive (favourable).",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, rotce=rotce)
    return finish("31_positive_financial_gearing_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Negative financial gearing (ROTCE < Interest rate on borrowed funds)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    rotce = 8.5
    loan_rate = 13.0

    q_text = (
        f"During an economic slowdown, **{company}** reports:\n\n"
        f"- Return on Total Capital Employed (ROTCE): **{pct_fmt(rotce)}**\n"
        f"- Interest rate on commercial borrowings: **{pct_fmt(loan_rate)}**\n\n"
        f"Identify the financial gearing classification and advise management on the appropriate strategic response."
    )

    options = [
        f"Negative Gearing: The business earns only {pct_fmt(rotce)} on capital while paying {pct_fmt(loan_rate)} interest; management should prioritize repaying debt to reduce interest drag and de-leverage the balance sheet.",
        f"Positive Gearing: The company should borrow another R10 million immediately to increase turnover.",
        f"Acceptable Gearing: Interest payments are fully recovered from depreciation allowances.",
        f"Neutral Gearing: ROTCE is irrelevant when borrowing from commercial banks.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Negative Gearing: The business earns only {pct_fmt(rotce)} on capital while paying {pct_fmt(loan_rate)} interest; management should prioritize repaying debt to reduce interest drag and de-leverage the balance sheet."
    )

    worked = (
        f"**Negative Financial Gearing Analysis**\n\n"
        f"1. **Comparison**: $\\text{{ROTCE}} ({pct_fmt(rotce)}) < \\text{{Interest Rate}} ({pct_fmt(loan_rate)})$\n"
        f"2. **Diagnosis**: **Negative Gearing**.\n"
        f"3. **Consequences**: The company loses {loan_rate - rotce:.1f}% on every Rand borrowed. Equity shareholders are subsidizing debt costs out of their own returns, depressing ROE.\n"
        f"4. **Remedy**: Halt debt expansion and use surplus operating cash flow to retire expensive loans."
    )

    hints = make_hints(
        "Is ROTCE higher or lower than the interest rate?",
        "When ROTCE < Interest rate, gearing is negative (unfavourable) and destroys shareholder value.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, rotce=rotce)
    return finish("32_negative_financial_gearing_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Strategic decisions on funding expansion: borrowing loans vs issuing new shares."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"The Board of Directors of **{company}** debates whether to fund a R20 million expansion via a **long-term bank loan** "
        f"or by **issuing new ordinary shares** on the JSE. Which statement accurately contrasts the strategic trade-offs?"
    )

    options = [
        "A bank loan avoids equity ownership dilution and interest is tax-deductible, but creates mandatory fixed interest and repayment commitments; issuing shares carries no mandatory repayments but dilutes existing shareholders' voting control and EPS.",
        "A bank loan is permanently risk-free with flexible optional repayments, while issuing ordinary shares creates mandatory fixed annual dividend obligations.",
        "Issuing new ordinary shares on the JSE is legally prohibited under the Companies Act whenever a public company already carries long-term bank loans.",
        "Both debt financing and equity financing have identical tax, solvency, gearing, and ownership dilution consequences for existing company shareholders.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "A bank loan avoids equity ownership dilution and interest is tax-deductible, but creates mandatory fixed interest and repayment commitments; issuing shares carries no mandatory repayments but dilutes existing shareholders' voting control and EPS."
    )

    worked = (
        f"**Debt vs Equity Funding Trade-Offs**\n\n"
        f"- **Debt (Loan)**: Increases gearing and financial risk; interest must be paid regardless of profit; however, no ownership dilution occurs, and interest is tax-deductible (tax shield).\n"
        f"- **Equity (Shares)**: Strengthens solvency and liquidity; zero debt repayment stress; but dilutes ownership control and spreads future dividends across more shares."
    )

    hints = make_hints(
        "What happens to control when you issue new shares? What happens to cash commitments when you borrow?",
        "Shares dilute ownership; loans impose fixed interest repayments.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company)
    return finish("33_strategic_funding_loans_vs_share_issues", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Interest cover ratio and loan covenant safety."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    op_profit = 3600000
    finance_costs = 600000
    cover = op_profit / finance_costs  # 6.0 times

    q_text = (
        f"**{company}** reports Operating Profit of **{rand_fmt(op_profit)}** and Finance Costs of **{rand_fmt(finance_costs)}**. "
        f"The bank loan agreement mandates an **Interest Cover ratio of at least 3.5 times**.\n\n"
        f"Calculate the **Interest Cover Ratio** and evaluate compliance with the loan covenant."
    )

    w1 = cover + 1.2
    w2 = finance_costs / op_profit

    options = [
        f"{cover:.1f} times (Compliant with 3.5x covenant)",
        f"{w1:.1f} times (Calculation error)",
        f"{w2:.2f} times (Inverted ratio)",
        f"2.5 times (Non-compliant error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{cover:.1f} times (Compliant with 3.5x covenant)"
    )

    worked = (
        f"**Interest Cover Ratio Calculation**\n\n"
        f"1. **Formula**: $\\text{{Interest Cover}} = \\frac{{\\text{{Operating Profit}}}}{{\\text{{Finance Costs}}}}$\n"
        f"2. **Substitution**: $\\frac{{{rand_fmt(op_profit)}}}{{{rand_fmt(finance_costs)}}} = \\mathbf{{{cover:.1f}\\text{{ times}}}}$\n"
        f"3. **Covenant Compliance**: The covenant requires 3.5x. At {cover:.1f}x, the company has an ample earnings buffer before default risk arises."
    )

    hints = make_hints(
        "Interest Cover = Operating Profit / Finance Costs.",
        "Divide Operating Profit by Finance Costs and compare against 3.5 times.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("34_interest_cover_ratio_and_loan_covenants", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Impact of share buy-backs on the debt-equity gearing ratio and solvency."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    equity_before = 10000000
    debt = 4000000
    de_before = debt / equity_before  # 0.4:1

    buyback_payout = 2000000
    equity_after = equity_before - buyback_payout  # 8 000 000
    de_after = debt / equity_after  # 0.5:1

    q_text = (
        f"Prior to a share repurchase, **{company}** had Shareholders' Equity of **{rand_fmt(equity_before)}** "
        f"and Long-Term Debt of **{rand_fmt(debt)}** (Debt-Equity = **{ratio_fmt(de_before)}**). "
        f"The company used **{rand_fmt(buyback_payout)}** in cash to buy back shares.\n\n"
        f"Calculate the **Debt-Equity Ratio after the buy-back** and evaluate its impact on financial risk."
    )

    options = [
        f"{ratio_fmt(de_after)} (Debt-Equity increases from {ratio_fmt(de_before)} to {ratio_fmt(de_after)} because equity is reduced, raising financial gearing)",
        f"{ratio_fmt(de_before)} (Unchanged because debt remained the same)",
        f"0.2 : 1 (Gearing decreases because shares were cancelled)",
        f"1.0 : 1 (Neutral ratio)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"{ratio_fmt(de_after)} (Debt-Equity increases from {ratio_fmt(de_before)} to {ratio_fmt(de_after)} because equity is reduced, raising financial gearing)"
    )

    worked = (
        f"**Impact of Share Buy-Back on Gearing**\n\n"
        f"1. **Equity after Buy-Back**: {rand_fmt(equity_before)} - {rand_fmt(buyback_payout)} = **{rand_fmt(equity_after)}**\n"
        f"2. **Debt after Buy-Back**: Unchanged at **{rand_fmt(debt)}**\n"
        f"3. **New Debt-Equity Ratio**: $\\frac{{{rand_fmt(debt)}}}{{{rand_fmt(equity_after)}}} = \\mathbf{{{ratio_fmt(de_after)}}}$\n"
        f"4. **Risk Evaluation**: Reducing equity increases the debt-equity ratio, shifting the business closer to high gearing."
    )

    hints = make_hints(
        "Deduct the buy-back cash payment from Shareholders' Equity.",
        "Divide Debt by the new reduced Shareholders' Equity.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, debt_equity=de_after)
    return finish("35_share_buyback_impact_on_gearing_and_solvency", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 36–45: RETURN ON INVESTMENT & SHAREHOLDER INDICATORS
# =====================================================================

def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Return on Average Shareholders' Equity (ROSHE / ROE %) calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    eq_open = 4500000
    eq_close = 5500000
    avg_eq = (eq_open + eq_close) / 2  # 5 000 000
    npat = 900000
    roshe = (npat / avg_eq) * 100      # 18.0%

    q_text = (
        f"The audited accounts of **{company}** disclose:\n\n"
        f"- Ordinary Shareholders' Equity on 1 March (Opening): **{rand_fmt(eq_open)}**\n"
        f"- Ordinary Shareholders' Equity on 28 February (Closing): **{rand_fmt(eq_close)}**\n"
        f"- Net Profit after Tax for the year: **{rand_fmt(npat)}**\n\n"
        f"Calculate the **Return on Average Shareholders' Equity (ROSHE / ROE %)**."
    )

    w1 = (npat / eq_close) * 100  # closing equity error 16.36%
    w2 = roshe + 2.5
    w3 = (npat / eq_open) * 100   # opening equity error 20.0%

    options = [
        f"{pct_fmt(roshe)} (Net Profit {rand_fmt(npat)} / Average Equity {rand_fmt(avg_eq)})",
        f"{pct_fmt(w1)} (Used closing equity instead of average equity)",
        f"{pct_fmt(w3)} (Used opening equity instead of average equity)",
        f"{pct_fmt(w2)} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(roshe)} (Net Profit {rand_fmt(npat)} / Average Equity {rand_fmt(avg_eq)})")

    worked = (
        f"**Return on Average Shareholders' Equity (ROSHE)**\n\n"
        f"1. **Average Equity**: $\\frac{{{rand_fmt(eq_open)} + {rand_fmt(eq_close)}}}{{2}} = \\mathbf{{{rand_fmt(avg_eq)}}}$\n"
        f"2. **Formula**: $\\text{{ROSHE}} = \\frac{{\\text{{Net Profit after Tax}}}}{{\\text{{Average Shareholders' Equity}}}} \\times 100$\n"
        f"3. **Substitution**: $\\frac{{{rand_fmt(npat)}}}{{{rand_fmt(avg_eq)}}} \\times 100 = \\mathbf{{{pct_fmt(roshe)}}}$\n"
        f"4. **CAPS Invariant**: Always use Average Shareholders' Equity unless only one year is available."
    )

    hints = make_hints(
        "Calculate Average Shareholders' Equity: (Opening + Closing) / 2.",
        "ROSHE = (Net Profit after Tax / Average Equity) x 100.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company, net_profit_margin=roshe)
    return finish("36_return_on_average_shareholders_equity_roshe", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Evaluating ROSHE against alternative market benchmarks."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    roshe = 16.5
    fixed_dep_rate = 8.0
    inflation_rate = 5.2

    q_text = (
        f"**{company}** achieved a Return on Shareholders' Equity (ROSHE) of **{pct_fmt(roshe)}**. "
        f"In evaluating this return, financial analysts reference:\n\n"
        f"- Alternative commercial bank fixed deposit rate: **{pct_fmt(fixed_dep_rate)}**\n"
        f"- Official annual Consumer Price Index (CPI inflation): **{pct_fmt(inflation_rate)}**\n\n"
        f"How should shareholders evaluate this return?"
    )

    options = [
        f"Highly satisfactory: ROSHE of {pct_fmt(roshe)} comfortably beats both fixed deposit returns ({pct_fmt(fixed_dep_rate)}) and inflation ({pct_fmt(inflation_rate)}), rewarding equity investors with a substantial real risk premium of {roshe - fixed_dep_rate:.1f}%.",
        f"Unsatisfactory: Equity investments must always yield over 50% per year.",
        f"Unsatisfactory: The return is lower than the prime overdraft rate.",
        f"Neutral: Shareholders should sell all their shares and place funds in cash floats.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Highly satisfactory: ROSHE of {pct_fmt(roshe)} comfortably beats both fixed deposit returns ({pct_fmt(fixed_dep_rate)}) and inflation ({pct_fmt(inflation_rate)}), rewarding equity investors with a substantial real risk premium of {roshe - fixed_dep_rate:.1f}%."
    )

    worked = (
        f"**Benchmarking ROSHE Performance**\n\n"
        f"1. **Fixed Deposit Comparison**: Bank fixed deposits are risk-free (earning {pct_fmt(fixed_dep_rate)}). Since equity carries commercial risk, shareholders expect a premium above this rate.\n"
        f"2. **Real Return**: ROSHE of {pct_fmt(roshe)} delivers a {roshe - inflation_rate:.1f}% return above inflation ({pct_fmt(inflation_rate)}).\n"
        f"3. **Verdict**: Shareholders will be well satisfied with board performance."
    )

    hints = make_hints(
        "Compare the ROSHE percentage with the 8% bank fixed deposit rate.",
        "If ROSHE is significantly higher than bank interest, shareholders are well rewarded for their risk.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company, net_profit_margin=roshe)
    return finish("37_evaluating_roshe_against_market_benchmarks", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Return on Total Capital Employed (ROTCE %) calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    net_profit_before_tax = 1800000
    finance_costs = 200000
    op_profit = net_profit_before_tax + finance_costs  # 2 000 000 (profit before interest)

    cap_open = 9000000
    cap_close = 11000000
    avg_cap = (cap_open + cap_close) / 2  # 10 000 000
    rotce = (op_profit / avg_cap) * 100   # 20.0%

    q_text = (
        f"The audited accounts of **{company}** disclose:\n\n"
        f"- Net Profit before Tax: **{rand_fmt(net_profit_before_tax)}**\n"
        f"- Finance Costs: **{rand_fmt(finance_costs)}**\n"
        f"- Total Capital Employed on 1 March (Opening): **{rand_fmt(cap_open)}**\n"
        f"- Total Capital Employed on 28 February (Closing): **{rand_fmt(cap_close)}**\n\n"
        f"Calculate the **Return on Average Total Capital Employed (ROTCE %)**."
    )

    w1 = (net_profit_before_tax / avg_cap) * 100  # omitted interest 18%
    w2 = (op_profit / cap_close) * 100            # used closing capital
    w3 = rotce + 3.0

    options = [
        f"{pct_fmt(rotce)} (Net Profit before Interest {rand_fmt(op_profit)} / Average Capital {rand_fmt(avg_cap)})",
        f"{pct_fmt(w1)} (Used Net Profit before Tax instead of Net Profit before Interest)",
        f"{pct_fmt(w2)} (Used closing capital instead of average capital)",
        f"{pct_fmt(w3)} (Calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(rotce)} (Net Profit before Interest {rand_fmt(op_profit)} / Average Capital {rand_fmt(avg_cap)})")

    worked = (
        f"**Return on Total Capital Employed (ROTCE)**\n\n"
        f"1. **Net Profit before Interest**: Net Profit before Tax ({rand_fmt(net_profit_before_tax)}) + Finance Costs ({rand_fmt(finance_costs)}) = **{rand_fmt(op_profit)}**\n"
        f"2. **Average Capital Employed**: $\\frac{{{rand_fmt(cap_open)} + {rand_fmt(cap_close)}}}{{2}} = \\mathbf{{{rand_fmt(avg_cap)}}}$\n"
        f"3. **ROTCE Formula**: $\\frac{{\\text{{Net Profit before Interest}}}}{{\\text{{Average Capital Employed}}}} \\times 100$\n"
        f"4. **Calculation**: $\\frac{{{rand_fmt(op_profit)}}}{{{rand_fmt(avg_cap)}}} \\times 100 = \\mathbf{{{pct_fmt(rotce)}}}$."
    )

    hints = make_hints(
        "Numerator must be Net Profit BEFORE interest (Net Profit before tax + Finance costs).",
        "Denominator is Average Total Capital Employed (Shareholders' Equity + Non-Current Liabilities).",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, rotce=rotce)
    return finish("38_return_on_total_capital_employed_rotce", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Comparing ROTCE against borrowing interest rate."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    rotce = 16.0
    loan_interest = 11.5
    spread = rotce - loan_interest

    q_text = (
        f"The financial director of **{company}** compares:\n\n"
        f"- ROTCE: **{pct_fmt(rotce)}**\n"
        f"- Bank loan borrowing interest rate: **{pct_fmt(loan_interest)}**\n\n"
        f"What is the **gearing spread**, and what does it tell management about the company's use of debt?"
    )

    options = [
        f"Positive spread of +{pct_fmt(spread)}: The company earns more on capital than it pays to borrow; financial leverage is working effectively to the advantage of shareholders.",
        f"Negative spread of -{pct_fmt(spread)}: The company is losing money on its debt financing.",
        f"Neutral spread: Interest rate is identical to inflation.",
        f"Zero spread: Borrowed funds have no impact on operating returns.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Positive spread of +{pct_fmt(spread)}: The company earns more on capital than it pays to borrow; financial leverage is working effectively to the advantage of shareholders."
    )

    worked = (
        f"**Financial Leverage Spread**\n\n"
        f"1. **Spread**: $\\text{{ROTCE}} ({pct_fmt(rotce)}) - \\text{{Loan Interest}} ({pct_fmt(loan_interest)}) = \\mathbf{{+{pct_fmt(spread)}}}$\n"
        f"2. **Significance**: Because the return exceeds the cost of debt, the company successfully uses 'other people's money' to boost earnings per share for ordinary shareholders (positive leverage)."
    )

    hints = make_hints(
        "Subtract loan interest rate from ROTCE.",
        "A positive difference shows that borrowing money is profitable.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, rotce=rotce)
    return finish("39_comparing_rotce_against_borrowing_rate", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Earnings per Share (EPS) in cents (Net profit after tax / Number of issued shares)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1200000
    npat = 2880000
    eps_rands = npat / issued_shares  # R2.40
    eps_cents = int(eps_rands * 100)  # 240 cents

    q_text = (
        f"For the year ended 28 February, **{company}** earned a Net Profit after Tax of **{rand_fmt(npat)}**. "
        f"The company had **{issued_shares:,}** ordinary shares in issue throughout the year.\n\n"
        f"Calculate the **Earnings per Share (EPS) in cents**."
    )

    w1 = eps_cents + 30
    w2 = int((2880000 / 1000000) * 100)

    options = [
        f"{eps_cents} cents per share (R{eps_rands:.2f})",
        f"{w1} cents per share (calculation error)",
        f"{w2} cents per share (used incorrect share count)",
        f"24.0 cents per share (decimal error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{eps_cents} cents per share (R{eps_rands:.2f})")

    worked = (
        f"**Earnings per Share (EPS) Calculation**\n\n"
        f"1. **Formula**: $\\text{{EPS}} = \\frac{{\\text{{Net Profit after Tax}}}}{{\\text{{Number of Issued Ordinary Shares}}}}$\n"
        f"2. **In Rands**: $\\frac{{{rand_fmt(npat)}}}{{{issued_shares:,}\\text{{ shares}}}} = \\mathbf{{R{eps_rands:.2f}}}$\n"
        f"3. **In Cents**: R{eps_rands:.2f} x 100 = **{eps_cents} cents per share**."
    )

    hints = make_hints(
        "EPS = Net Profit after Tax / Number of Issued Shares.",
        "Multiply by 100 to state the answer in cents per share.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company)
    return finish("40_earnings_per_share_eps_in_cents", q_text, options, ans_idx, worked, hints, d_spec)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Dividends per Share (DPS) in cents (Total dividends / Number of issued shares)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1000000
    interim_div = 600000
    final_div = 800000
    total_div = interim_div + final_div  # 1 400 000
    dps_cents = int((total_div / issued_shares) * 100)  # 140 cents

    q_text = (
        f"**{company}** has **{issued_shares:,}** ordinary shares in issue. During the year, the directors declared:\n\n"
        f"- Interim dividend: **{rand_fmt(interim_div)}**\n"
        f"- Final dividend: **{rand_fmt(final_div)}**\n\n"
        f"Calculate the **Dividends per Share (DPS) in cents** for the full financial year."
    )

    w1 = int((interim_div / issued_shares) * 100)  # interim only
    w2 = int((final_div / issued_shares) * 100)    # final only

    options = [
        f"{dps_cents} cents per share (R{dps_cents / 100:.2f})",
        f"{w1} cents per share (omitted final dividend)",
        f"{w2} cents per share (omitted interim dividend)",
        f"{dps_cents + 20} cents per share (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{dps_cents} cents per share (R{dps_cents / 100:.2f})")

    worked = (
        f"**Dividends per Share (DPS) Calculation**\n\n"
        f"1. **Total Dividends**: Interim ({rand_fmt(interim_div)}) + Final ({rand_fmt(final_div)}) = **{rand_fmt(total_div)}**\n"
        f"2. **DPS**: $\\frac{{{rand_fmt(total_div)}}}{{{issued_shares:,}\\text{{ shares}}}} = \\mathbf{{R{dps_cents / 100:.2f}}}$\n"
        f"3. **In Cents**: R{dps_cents / 100:.2f} x 100 = **{dps_cents} cents per share**."
    )

    hints = make_hints(
        "Total Dividends = Interim Dividend + Final Dividend.",
        "DPS = Total Dividends / Number of Issued Shares (multiply by 100 for cents).",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company)
    return finish("41_dividends_per_share_dps_in_cents", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Dividend payout ratio % (DPS / EPS x 100) and retention policy."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    eps_cents = 250
    dps_cents = 150
    payout = (dps_cents / eps_cents) * 100  # 60%
    retention = 100 - payout                # 40%

    q_text = (
        f"For the financial year, **{company}** generated an EPS of **{eps_cents} cents** and "
        f"declared a total DPS of **{dps_cents} cents**.\n\n"
        f"Calculate the **Dividend Payout Ratio %** and state the **Retention Ratio %**."
    )

    w1 = (eps_cents / dps_cents) * 100

    options = [
        f"Payout Ratio: {pct_fmt(payout)} | Retention Ratio: {pct_fmt(retention)}",
        f"Payout Ratio: {pct_fmt(retention)} | Retention Ratio: {pct_fmt(payout)} (values inverted)",
        f"Payout Ratio: {pct_fmt(w1)} | Retention Ratio: 0% (inverted ratio)",
        f"Payout Ratio: 50.0% | Retention Ratio: 50.0% (assumed equal split)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Payout Ratio: {pct_fmt(payout)} | Retention Ratio: {pct_fmt(retention)}")

    worked = (
        f"**Dividend Payout & Retention Ratios**\n\n"
        f"1. **Payout Ratio**: $\\frac{{\\text{{DPS}}}}{{\\text{{EPS}}}} \\times 100 = \\frac{{{dps_cents}}}{{{eps_cents}}} \\times 100 = \\mathbf{{{pct_fmt(payout)}}}$\n"
        f"2. **Retention Ratio**: $100\\% - {pct_fmt(payout)} = \\mathbf{{{pct_fmt(retention)}}}$\n"
        f"3. **Interpretation**: The board distributes 60% of earnings to shareholders as cash dividends, retaining 40% in Retained Income to finance future capital projects."
    )

    hints = make_hints(
        "Payout Ratio = (DPS / EPS) x 100.",
        "Evaluate Retention Ratio carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_dupont_roe_tree_svg(r, company_name=company)
    return finish("42_dividend_payout_and_retention_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Dividend yield % (DPS / Market price per share x 100)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    market_price_cents = 2000  # R20.00
    dps_cents = 120            # R1.20
    yield_pct = (dps_cents / market_price_cents) * 100  # 6.0%

    q_text = (
        f"The shares of **{company}** trade at **{market_price_cents} cents** (R{market_price_cents / 100:.2f}) on the JSE. "
        f"The total dividend paid for the year was **{dps_cents} cents** (R{dps_cents / 100:.2f}) per share.\n\n"
        f"Calculate the **Dividend Yield %** for an investor buying shares at the current market price."
    )

    w1 = yield_pct + 1.5
    w2 = (market_price_cents / dps_cents) * 100

    options = [
        f"{pct_fmt(yield_pct)} (Cash return on current stock price)",
        f"{pct_fmt(w1)} (calculation error)",
        f"{pct_fmt(w2)} (inverted ratio)",
        f"12.0% (confused with bank prime rate)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{pct_fmt(yield_pct)} (Cash return on current stock price)")

    worked = (
        f"**Dividend Yield Calculation**\n\n"
        f"1. **Formula**: $\\text{{Dividend Yield}} = \\frac{{\\text{{DPS}}}}{{\\text{{Market Price per Share}}}} \\times 100$\n"
        f"2. **Substitution**: $\\frac{{{dps_cents}}}{{{market_price_cents}}} \\times 100 = \\mathbf{{{pct_fmt(yield_pct)}}}$\n"
        f"3. **Investment Value**: Evaluates the cash return generated per Rand invested in the share at current market value."
    )

    hints = make_hints(
        "Dividend Yield = (DPS / Market Price) x 100.",
        "Divide DPS by Market Price and multiply by 100.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("43_dividend_yield_percentage_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Earnings yield % and Price-to-Earnings (P/E) ratio."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    market_price = 24.00
    eps = 3.00
    pe_ratio = market_price / eps  # 8.0 times
    earnings_yield = (eps / market_price) * 100  # 12.5%

    q_text = (
        f"A financial sheet for **{company}** reports:\n\n"
        f"- JSE Market Price per share: **R{market_price:.2f}**\n"
        f"- Earnings per share (EPS): **R{eps:.2f}**\n\n"
        f"Calculate the **Price-Earnings (P/E) Ratio** and the **Earnings Yield %**."
    )

    options = [
        f"P/E Ratio: {pe_ratio:.1f} years/times | Earnings Yield: {pct_fmt(earnings_yield)}",
        f"P/E Ratio: {earnings_yield:.1f} times | Earnings Yield: {pct_fmt(pe_ratio)} (values swapped)",
        f"P/E Ratio: 10.0 times | Earnings Yield: 10.0%",
        f"P/E Ratio: {pe_ratio + 2:.1f} times | Earnings Yield: 8.0%",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"P/E Ratio: {pe_ratio:.1f} years/times | Earnings Yield: {pct_fmt(earnings_yield)}")

    worked = (
        f"**P/E Ratio & Earnings Yield**\n\n"
        f"1. **P/E Ratio**: $\\frac{{\\text{{Market Price}}}}{{\\text{{EPS}}}} = \\frac{{R{market_price:.2f}}}{{R{eps:.2f}}} = \\mathbf{{{pe_ratio:.1f}\\text{{ times}}}}$\n"
        f"2. **Earnings Yield**: $\\frac{{\\text{{EPS}}}}{{\\text{{Market Price}}}} \\times 100 = \\frac{{R{eps:.2f}}}{{R{market_price:.2f}}} \\times 100 = \\mathbf{{{pct_fmt(earnings_yield)}}}$\n"
        f"3. **Meaning**: Investors pay R{pe_ratio:.1f} for every R1 of current earnings; it takes {pe_ratio:.1f} years for earnings to pay back the purchase price at current profit levels."
    )

    hints = make_hints(
        "P/E Ratio = Market Price / EPS.",
        "Earnings Yield = (EPS / Market Price) x 100.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("44_pe_ratio_and_earnings_yield", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Reconstructing missing financial figures from given ratios."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    sales = 9000000
    markup = 50.0  # 50% on cost
    # Sales = Cost + 0.5 Cost = 1.5 Cost => Cost = Sales / 1.5
    cost_of_sales = int(sales / 1.5)  # 6 000 000
    gross_profit = sales - cost_of_sales  # 3 000 000

    q_text = (
        f"The income statement of **{company}** displays a Turnover of **{rand_fmt(sales)}**. "
        f"The company maintains a strict **50% mark-up on cost of sales** across all product categories.\n\n"
        f"Reconstruct the missing **Cost of Sales** and **Gross Profit**."
    )

    w1_cost = int(sales * 0.50)  # treated 50% as margin on sales
    w1_gp = sales - w1_cost

    options = [
        f"Cost of Sales: {rand_fmt(cost_of_sales)} | Gross Profit: {rand_fmt(gross_profit)}",
        f"Cost of Sales: {rand_fmt(w1_cost)} | Gross Profit: {rand_fmt(w1_gp)} (deducted 50% from sales directly)",
        f"Cost of Sales: {rand_fmt(sales)} | Gross Profit: {rand_fmt(cost_of_sales)}",
        f"Cost of Sales: {rand_fmt(cost_of_sales + 500000)} | Gross Profit: {rand_fmt(gross_profit - 500000)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Cost of Sales: {rand_fmt(cost_of_sales)} | Gross Profit: {rand_fmt(gross_profit)}")

    worked = (
        f"**Reconstructing Cost of Sales from Mark-up**\n\n"
        f"1. **Relationship**: $\\text{{Sales}} = \\text{{Cost of Sales}} \\times (1 + \\text{{Mark-up}}\\%)$\n"
        f"2. {rand_fmt(sales)} = $\\text{{Cost of Sales}} \\times 1.50$\n"
        f"3. **Cost of Sales** = $\\frac{{{rand_fmt(sales)}}}{{1.50}} = \\mathbf{{{rand_fmt(cost_of_sales)}}}$\n"
        f"4. **Gross Profit** = {rand_fmt(sales)} - {rand_fmt(cost_of_sales)} = **{rand_fmt(gross_profit)}**."
    )

    hints = make_hints(
        "Remember: Selling Price = 100% + Mark-up% = 150%.",
        "Cost of Sales = Sales x (100 / 150).",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("45_reconstructing_figures_from_financial_ratios", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 46–50: STRATEGIC EVALUATION, KING IV COMMENTARY & MASTER CASE
# =====================================================================

def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Advising the Board on dividend distribution vs capital expenditure."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"The Board of **{company}** in {city} debates whether to increase the dividend payout ratio from 40% to 80% "
        f"or retain funds to build a new R30 million automated distribution terminal. "
        f"The company has a Current Ratio of 1.4:1 and a Debt-Equity ratio of 0.7:1 (high-geared).\n\n"
        f"What strategic recommendation should the financial advisor present to the Board?"
    )

    options = [
        "Maintain or reduce the dividend payout ratio to 30%-40%; retaining profits strengthens the liquidity buffer, reduces reliance on expensive debt, and internally funds the R30m terminal without ownership dilution.",
        "Increase dividend payout to 100% immediately to please shareholders, and fund the R30m terminal via an emergency high-interest bank overdraft.",
        "Sell all delivery trucks to pay a massive special dividend to executive directors.",
        "Close down the business and distribute all company assets to trade creditors.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Maintain or reduce the dividend payout ratio to 30%-40%; retaining profits strengthens the liquidity buffer, reduces reliance on expensive debt, and internally funds the R30m terminal without ownership dilution."
    )

    worked = (
        f"**Strategic Advice: Retention vs Distribution**\n\n"
        f"1. **Current Risk Profile**: Gearing is already high (0.7:1) and liquidity is tight (1.4:1).\n"
        f"2. **Capital Expenditure**: The R30m terminal requires heavy capital.\n"
        f"3. **Recommendation**: Payout ratio should be restrained. Retained income is interest-free internal equity that bolsters solvency and prevents costly bank borrowing in a high interest rate environment."
    )

    hints = make_hints(
        "Consider the existing debt level and liquidity.",
        "When gearing is high and liquidity is tight, retaining profits is safer than paying high dividends.",
        worked,
    )

    d_spec = build_liquidity_gearing_matrix_svg(r, company_name=company, current_ratio=1.4, debt_equity=0.7)
    return finish("46_advising_board_on_dividend_vs_reinvestment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Recommendations to prospective investors based on indicators."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    roshe = 19.5
    eps_cents = 320
    dps_cents = 160
    pe = 7.5
    de = 0.35

    q_text = (
        f"An equity research firm evaluates **{company}** for institutional investors:\n\n"
        f"- ROSHE: **{pct_fmt(roshe)}** (Benchmark: 8%)\n"
        f"- EPS: **{eps_cents} cents** | DPS: **{dps_cents} cents** (50% payout ratio)\n"
        f"- P/E Ratio: **{pe:.1f} times** (Industry average: 11.0 times)\n"
        f"- Debt-Equity Ratio: **{ratio_fmt(de)}** (Low-geared)\n\n"
        f"What investment recommendation should the analyst issue to prospective share buyers?"
    )

    options = [
        f"Strong BUY: The company delivers excellent returns on equity ({pct_fmt(roshe)}), maintains low financial risk ({ratio_fmt(de)}), and trades at an attractive valuation discount (P/E of {pe:.1f}x vs 11x industry norm).",
        f"Strong SELL: The P/E ratio is too low, proving the company is on the verge of bankruptcy.",
        f"DO NOT INVEST: Low debt means the company lacks credibility with commercial banks.",
        f"HOLD: Dividends should be 100% of EPS before buying any shares.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Strong BUY: The company delivers excellent returns on equity ({pct_fmt(roshe)}), maintains low financial risk ({ratio_fmt(de)}), and trades at an attractive valuation discount (P/E of {pe:.1f}x vs 11x industry norm)."
    )

    worked = (
        f"**Investment Recommendation Analysis**\n\n"
        f"1. **Profitability**: ROSHE of {pct_fmt(roshe)} vastly outperforms the 8% risk-free rate.\n"
        f"2. **Risk**: Low gearing of {ratio_fmt(de)} indicates conservative balance sheet protection.\n"
        f"3. **Valuation**: P/E of {pe:.1f}x means the stock is cheap relative to peers (11x).\n"
        f"4. **Conclusion**: Undervalued, profitable, and secure -> **Strong BUY**."
    )

    hints = make_hints(
        "Look at profitability, risk, and valuation.",
        "High ROE + Low debt + Low P/E ratio is an attractive investment profile.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company, roshe=roshe, debt_equity=de)
    return finish("47_investor_recommendation_based_on_indicators", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Ethical dilemmas in ratio manipulation (window dressing)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"To present a more favourable Current Ratio to the bank for an upcoming loan review, "
        f"the CFO of **{company}** holds back R2 million of supplier invoices received in late February, "
        f"instructing staff to record them in March. What is this unethical accounting practice called?"
    )

    options = [
        "Window Dressing (Financial statement manipulation violating the matching concept, time-period principle, and King IV ethics).",
        "Prudent conservative accounting practice fully endorsed under International Financial Reporting Standards (IFRS).",
        "Lawful corporate tax avoidance strategy formally approved under Section 29 of the South African Companies Act.",
        "Zero-based working capital management designed to synchronize supplier payments with March cash inflows.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Window Dressing (Financial statement manipulation violating the matching concept, time-period principle, and King IV ethics)."
    )

    worked = (
        f"**Window Dressing & Ethical Violations**\n\n"
        f"- **Definition**: Intentional manipulation of year-end accounting records to temporarily present a healthier financial picture.\n"
        f"- **Violations**: Breaches the Matching Concept (expenses must be matched to the revenue period incurred) and Section 29 of the Companies Act (false/misleading statements).\n"
        f"- **Consequences**: Criminal liability, auditor qualification, and loan recall upon discovery."
    )

    hints = make_hints(
        "What do we call making financial statements look artificially good at year-end?",
        "Window Dressing.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("48_ethical_dilemmas_window_dressing_ratio_manipulation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: King IV governance evaluation: sustainability and executive remuneration."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"At the AGM of **{company}**, trade unions and minority shareholders object to a 45% increase in "
        f"executive directors' bonuses during a year when employee retrenchments occurred and net profit fell by 12%. "
        f"What does **King IV Principle 14** mandate regarding executive remuneration?"
    )

    options = [
        "Remuneration policies must promote the achievement of strategic objectives and positive outcomes in an equitable and responsible manner, requiring transparent disclosure of executive packages and advisory shareholder voting at the AGM.",
        "Executive remuneration is strictly confidential and directors are legally barred from disclosing bonus amounts to shareholders.",
        "Directors are legally entitled to receive 50% of gross turnover as a personal performance commission.",
        "King IV permits executive bonuses only when the company pays zero tax to SARS.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Remuneration policies must promote the achievement of strategic objectives and positive outcomes in an equitable and responsible manner, requiring transparent disclosure of executive packages and advisory shareholder voting at the AGM."
    )

    worked = (
        f"**King IV Remuneration Governance (Principle 14)**\n\n"
        f"1. **Fair & Responsible**: The governing body should ensure that the organisation remunerates fairly, responsibly, and transparently.\n"
        f"2. **Disclosure**: Detailed remuneration report in the integrated annual report (base pay, short-term incentives, long-term share options).\n"
        f"3. **Shareholder Voice**: Non-binding advisory votes on remuneration policy and implementation report at the AGM."
    )

    hints = make_hints(
        "What does King IV say about director pay and bonuses?",
        "Pay must be fair, responsible, and transparent with shareholder accountability.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(r, company_name=company)
    return finish("49_king_iv_executive_remuneration_governance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: complete multi-year comparative financial analysis."""
    r = random.Random(seed)
    company, desc, city = pick(r, COMPANIES)

    # Master Case Comparative Data
    sales_y1 = 8000000
    sales_y2 = 10000000
    npat_y1 = 800000
    npat_y2 = 1200000

    cr_y1 = 1.6
    cr_y2 = 2.1
    acid_y1 = 0.8
    acid_y2 = 1.2

    de_y1 = 0.6
    de_y2 = 0.4

    roshe_y1 = 14.0
    roshe_y2 = 18.0

    eps_y1 = 160
    eps_y2 = 240

    q_text = (
        f"**Comprehensive Master Case: {company} ({city})**\n\n"
        f"Audited two-year comparative performance indicators:\n"
        f"- Turnover: **{rand_fmt(sales_y1)}** (Year 1) -> **{rand_fmt(sales_y2)}** (Year 2) [+25%]\n"
        f"- Net Profit after Tax: **{rand_fmt(npat_y1)}** -> **{rand_fmt(npat_y2)}** [+50%]\n"
        f"- Current Ratio: **{ratio_fmt(cr_y1)}** -> **{ratio_fmt(cr_y2)}** (Norm 2:1)\n"
        f"- Acid-Test Ratio: **{ratio_fmt(acid_y1)}** -> **{ratio_fmt(acid_y2)}** (Norm 1:1)\n"
        f"- Debt-Equity Ratio: **{ratio_fmt(de_y1)}** -> **{ratio_fmt(de_y2)}**\n"
        f"- ROSHE: **{pct_fmt(roshe_y1)}** -> **{pct_fmt(roshe_y2)}** (Benchmark: 8%)\n"
        f"- EPS: **{eps_y1} cents** -> **{eps_y2} cents** [+50%]\n\n"
        f"Provide an overarching financial diagnosis evaluating **Profitability, Liquidity, Gearing Risk, and Shareholder Wealth Creation**."
    )

    options = [
        "Exceptional across all dimensions: Profitability expanded faster than turnover (NPAT +50% vs Sales +25%), liquidity successfully crossed both standard norms (CR 2,1:1 and Acid-test 1,2:1), financial risk was de-leveraged to a safe low-geared level (0,4:1), and shareholder wealth surged (ROSHE at 18% and EPS up 50%).",
        "Deteriorating financial condition overall because paying off long-term bank debt reduced total gearing and lowered interest tax shields below acceptable JSE norms.",
        "High financial insolvency risk because annual sales turnover exceeded R10 million without issuing additional ordinary share capital to finance working capital.",
        "Severe short-term liquidity crisis because the acid-test ratio of 1,2:1 remained lower than the overall current ratio of 2,1:1 after excluding inventory.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Exceptional across all dimensions: Profitability expanded faster than turnover (NPAT +50% vs Sales +25%), liquidity successfully crossed both standard norms (CR 2,1:1 and Acid-test 1,2:1), financial risk was de-leveraged to a safe low-geared level (0,4:1), and shareholder wealth surged (ROSHE at 18% and EPS up 50%)."
    )

    worked = (
        f"**Comprehensive Master Case Synthesis: {company}**\n\n"
        f"1. **Profitability & Efficiency**: Profit margin rose from 10% to 12%, proving excellent operating cost control during sales expansion.\n"
        f"2. **Liquidity Transformation**: Both ratios crossed from vulnerable territory (1.6:1 and 0.8:1) into solid compliance with norms (2.1:1 and 1.2:1).\n"
        f"3. **Solvency & Gearing**: Debt-equity improved from 0.6:1 (high-geared) to 0.4:1 (low-geared), reducing debt exposure.\n"
        f"4. **Shareholder Returns**: ROSHE at {pct_fmt(roshe_y2)} more than doubles the 8% bank benchmark, and EPS grew by 50%.\n"
        f"5. **Final Rating**: Stellar performance and sound corporate stewardship under King IV."
    )

    hints = make_hints(
        "Analyze each indicator from Year 1 to Year 2.",
        "Profitability up, liquidity up past norms, debt down, shareholder return way above 8%.",
        worked,
    )

    d_spec = build_financial_health_radar_svg(
        r,
        company_name=company,
        current_ratio=cr_y2,
        acid_test=acid_y2,
        debt_equity=de_y2,
        roshe=roshe_y2,
    )
    return finish("50_comprehensive_financial_indicators_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_solvency_ratio_calculation_and_evaluation": arch_26,
    "27_net_asset_value_nav_per_share_in_cents": arch_27,
    "28_nav_vs_jse_market_price_comparison": arch_28,
    "29_debt_equity_ratio_calculation": arch_29,
    "30_evaluating_high_vs_low_geared_structures": arch_30,
    "31_positive_financial_gearing_analysis": arch_31,
    "32_negative_financial_gearing_analysis": arch_32,
    "33_strategic_funding_loans_vs_share_issues": arch_33,
    "34_interest_cover_ratio_and_loan_covenants": arch_34,
    "35_share_buyback_impact_on_gearing_and_solvency": arch_35,
    "36_return_on_average_shareholders_equity_roshe": arch_36,
    "37_evaluating_roshe_against_market_benchmarks": arch_37,
    "38_return_on_total_capital_employed_rotce": arch_38,
    "39_comparing_rotce_against_borrowing_rate": arch_39,
    "40_earnings_per_share_eps_in_cents": arch_40,
    "41_dividends_per_share_dps_in_cents": arch_41,
    "42_dividend_payout_and_retention_ratio": arch_42,
    "43_dividend_yield_percentage_calculation": arch_43,
    "44_pe_ratio_and_earnings_yield": arch_44,
    "45_reconstructing_figures_from_financial_ratios": arch_45,
    "46_advising_board_on_dividend_vs_reinvestment": arch_46,
    "47_investor_recommendation_based_on_indicators": arch_47,
    "48_ethical_dilemmas_window_dressing_ratio_manipulation": arch_48,
    "49_king_iv_executive_remuneration_governance": arch_49,
    "50_comprehensive_financial_indicators_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

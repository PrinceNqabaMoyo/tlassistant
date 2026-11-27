"""Financial Information and GAAP - Grade 10 Accounting Term 1
Archetypes 01 to 25:
01-10: The Fundamental Accounting Equation (Algebraic Foundations & Ratios)
11-25: Transaction Analysis on the Accounting Equation (Assets, Owner's Equity, Liabilities)

South African CAPS aligned. Native Accounting modality:
- South African Rand formatting (space thousands separator: e.g. R380 000)
- Complete transaction table analysis
- Zero synthetic shims.
"""

from __future__ import annotations
import random
from typing import Dict, Any, List, Callable

from app.utils.grade10_accounting.financial_info_concepts_common import (
    T,
    pick,
    finish,
    rand_fmt,
    BUSINESS_NAMES,
    OWNER_NAMES,
    accounting_equation_scale_svg,
    liquidity_ladder_svg,
    transaction_equation_flow_svg,
)


# ----------------------------------------------------------------------------
# 01. Accounting Equation: Solve Missing Owner's Equity (OE = A - L)
# ----------------------------------------------------------------------------
S01 = "01_accounting_equation_solve_missing_oe"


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
    assets = r.choice([380000, 450000, 520000, 680000, 750000, 890000])
    liab = r.choice([120000, 140000, 180000, 210000, 250000, 310000])
    oe = assets - liab
    
    spec = accounting_equation_scale_svg(r, assets, oe, liab)
    
    q_text = (
        f"On 28 February 2026, the records of **{biz}** reflect Total Assets of **{rand_fmt(assets)}** "
        f"and Total Liabilities of **{rand_fmt(liab)}**.\n\n"
        f"Use the fundamental accounting equation ($Assets = Owner's\\ Equity + Liabilities$) to calculate the value of **Owner's Equity**."
    )
    correct = rand_fmt(oe)
    distractors = [
        rand_fmt(assets + liab),
        rand_fmt(assets - (liab // 2)),
        rand_fmt(oe - 40000),
    ]
    expl = (
        f"Fundamental Accounting Equation:\n"
        f"$$Assets = Owner's\\ Equity + Liabilities$$\n"
        f"$$Owner's\\ Equity = Assets - Liabilities$$\n"
        f"$$Owner's\\ Equity = {rand_fmt(assets)} - {rand_fmt(liab)} = {rand_fmt(oe)}$$"
    )
    hint = f"Rearrange the accounting equation: Owner's Equity = Assets - Liabilities."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 1, S01, pick(seed, v), "equation_calculation", ["accounting_equation_oe_calculation", "algebraic_foundations"])


# ----------------------------------------------------------------------------
# 02. Accounting Equation: Solve Missing Assets (A = OE + L)
# ----------------------------------------------------------------------------
S02 = "02_accounting_equation_solve_missing_assets"


def builder_02(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    oe = r.choice([260000, 340000, 480000, 560000, 648000, 720000])
    liab = r.choice([110000, 150000, 240000, 290000, 320000, 410000])
    assets = oe + liab
    
    spec = accounting_equation_scale_svg(r, assets, oe, liab)
    
    q_text = (
        f"The statement of financial position of **{biz}** reflects Owner's Equity of **{rand_fmt(oe)}** "
        f"and Total Liabilities of **{rand_fmt(liab)}**.\n\n"
        f"What is the total value of the business's **Assets**?"
    )
    correct = rand_fmt(assets)
    distractors = [
        rand_fmt(oe - liab),
        rand_fmt(assets + 50000),
        rand_fmt(oe + (liab // 2)),
    ]
    expl = (
        f"Fundamental Accounting Equation:\n"
        f"$$Assets = Owner's\\ Equity + Liabilities$$\n"
        f"$$Assets = {rand_fmt(oe)} + {rand_fmt(liab)} = {rand_fmt(assets)}$$"
    )
    hint = f"Assets are funded by Owner's Equity and borrowed Liabilities: Assets = OE + Liabilities."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 2, S02, pick(seed, v), "equation_calculation", ["accounting_equation_assets_calculation", "balance_sheet_equilibrium"])


# ----------------------------------------------------------------------------
# 03. Accounting Equation: Solve Missing Liabilities (L = A - OE)
# ----------------------------------------------------------------------------
S03 = "03_accounting_equation_solve_missing_liabilities"


def builder_03(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    assets = r.choice([650000, 780000, 810000, 920000, 1050000])
    oe = r.choice([390000, 460000, 520000, 590000, 680000])
    liab = assets - oe
    
    spec = accounting_equation_scale_svg(r, assets, oe, liab)
    
    q_text = (
        f"At the financial year-end, **{biz}** has Total Assets valued at **{rand_fmt(assets)}**. "
        f"The capital and reserves belonging to the owner amount to **{rand_fmt(oe)}**.\n\n"
        f"Calculate the business's **Total Liabilities** (claims of external creditors)."
    )
    correct = rand_fmt(liab)
    distractors = [
        rand_fmt(assets + oe),
        rand_fmt(liab + 60000),
        rand_fmt(assets - (oe // 2)),
    ]
    expl = (
        f"Fundamental Accounting Equation:\n"
        f"$$Assets = Owner's\\ Equity + Liabilities$$\n"
        f"$$Liabilities = Assets - Owner's\\ Equity$$\n"
        f"$$Liabilities = {rand_fmt(assets)} - {rand_fmt(oe)} = {rand_fmt(liab)}$$"
    )
    hint = f"Rearrange the equation to isolate external claims: Liabilities = Assets - Owner's Equity."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 3, S03, pick(seed, v), "equation_calculation", ["accounting_equation_liabilities_calculation", "claims_against_assets"])


# ----------------------------------------------------------------------------
# 04. Net Working Capital Calculation (Current Assets - Current Liabilities)
# ----------------------------------------------------------------------------
S04 = "04_net_working_capital_calculation"


def builder_04(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    stock = r.choice([65000, 82000, 95000, 110000])
    debtors = r.choice([42000, 53000, 61000, 74000])
    bank = r.choice([28000, 35000, 44000, 56000])
    cash_float = 3000
    current_assets = stock + debtors + bank + cash_float
    
    creditors = r.choice([48000, 59000, 68000, 77000])
    sars = r.choice([12000, 15000, 18000, 22000])
    current_liab = creditors + sars
    net_working_capital = current_assets - current_liab
    
    spec = liquidity_ladder_svg(r)
    
    q_text = (
        f"The financial ledger of **{biz}** reveals the following short-term balances on 31 March 2026:\n\n"
        f"| Account | Balance |\n"
        f"| :--- | :--- |\n"
        f"| Trading Stock | {rand_fmt(stock)} |\n"
        f"| Debtors Control | {rand_fmt(debtors)} |\n"
        f"| Bank (favourable) | {rand_fmt(bank)} |\n"
        f"| Cash Float | {rand_fmt(cash_float)} |\n"
        f"| Creditors Control | {rand_fmt(creditors)} |\n"
        f"| Short-term Creditor (SARS) | {rand_fmt(sars)} |\n\n"
        f"Calculate the **Net Working Capital** ($Current\\ Assets - Current\\ Liabilities$) of the business."
    )
    correct = rand_fmt(net_working_capital)
    distractors = [
        rand_fmt(current_assets),
        rand_fmt(current_assets + current_liab),
        rand_fmt(net_working_capital - 20000),
    ]
    expl = (
        f"1. Calculate Total Current Assets:\n"
        f"$$Current\\ Assets = Stock ({rand_fmt(stock)}) + Debtors ({rand_fmt(debtors)}) + Bank ({rand_fmt(bank)}) + Cash\\ Float ({rand_fmt(cash_float)}) = {rand_fmt(current_assets)}$$\n\n"
        f"2. Calculate Total Current Liabilities:\n"
        f"$$Current\\ Liabilities = Creditors ({rand_fmt(creditors)}) + Short-term\\ Creditor ({rand_fmt(sars)}) = {rand_fmt(current_liab)}$$\n\n"
        f"3. Calculate Net Working Capital:\n"
        f"$$Net\\ Working\\ Capital = Current\\ Assets - Current\\ Liabilities = {rand_fmt(current_assets)} - {rand_fmt(current_liab)} = {rand_fmt(net_working_capital)}$$"
    )
    hint = f"First sum all Current Assets, then sum all Current Liabilities, and subtract: CA - CL."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 4, S04, pick(seed, v), "equation_calculation", ["net_working_capital_calculation", "liquidity_management"])


# ----------------------------------------------------------------------------
# 05. Owner's Equity Composition and Closing Balance
# ----------------------------------------------------------------------------
S05 = "05_owners_equity_composition_and_closing_balance"


def builder_05(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    cap_open = r.choice([320000, 400000, 500000, 600000])
    cap_contrib = r.choice([50000, 75000, 100000])
    income = r.choice([480000, 540000, 620000])
    expenses = r.choice([310000, 360000, 410000])
    net_profit = income - expenses
    drawings = r.choice([45000, 60000, 75000])
    
    oe_close = cap_open + cap_contrib + net_profit - drawings
    
    q_text = (
        f"During the current financial year, **{owner}**, sole proprietor of **{biz}**, provided the following figures:\n\n"
        f"- Capital (1 March 2025): **{rand_fmt(cap_open)}**\n"
        f"- Additional capital contributed during year: **{rand_fmt(cap_contrib)}**\n"
        f"- Total operating income earned: **{rand_fmt(income)}**\n"
        f"- Total operating expenses incurred: **{rand_fmt(expenses)}**\n"
        f"- Total drawings taken during the year: **{rand_fmt(drawings)}**\n\n"
        f"Determine the **Closing Owner's Equity** balance on 28 February 2026."
    )
    correct = rand_fmt(oe_close)
    distractors = [
        rand_fmt(oe_close + drawings),
        rand_fmt(cap_open + net_profit),
        rand_fmt(oe_close - cap_contrib),
    ]
    expl = (
        f"1. Calculate Net Profit:\n"
        f"$$Net\\ Profit = Income - Expenses = {rand_fmt(income)} - {rand_fmt(expenses)} = {rand_fmt(net_profit)}$$\n\n"
        f"2. Calculate Closing Owner's Equity:\n"
        f"$$Closing\\ OE = Opening\\ Capital + Capital\\ Contribution + Net\\ Profit - Drawings$$\n"
        f"$$Closing\\ OE = {rand_fmt(cap_open)} + {rand_fmt(cap_contrib)} + {rand_fmt(net_profit)} - {rand_fmt(drawings)} = {rand_fmt(oe_close)}$$"
    )
    hint = f"Net profit increases Owner's Equity, while Drawings decrease Owner's Equity."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 5, S05, pick(seed, v), "equation_calculation", ["owners_equity_composition", "closing_capital_determination"])


# ----------------------------------------------------------------------------
# 06. Solvency Ratio and Solvency Test (Total Assets : Total Liabilities)
# ----------------------------------------------------------------------------
S06 = "06_solvency_ratio_and_solvency_test"


def builder_06(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    liab = r.choice([200000, 250000, 300000, 400000])
    factor = r.choice([1.8, 2.2, 2.5, 3.0])
    assets = int(liab * factor)
    
    ratio_str = f"{factor:.1f} : 1"
    
    q_text = (
        f"The audited financial report of **{biz}** discloses Total Assets of **{rand_fmt(assets)}** "
        f"and Total Liabilities of **{rand_fmt(liab)}**.\n\n"
        f"Calculate the business's **Solvency Ratio** and state whether the business is solvent."
    )
    correct = f"Solvency ratio is {ratio_str}; the business is solvent because Total Assets exceed Total Liabilities."
    distractors = [
        f"Solvency ratio is {ratio_str}; the business is insolvent because liabilities must exceed assets.",
        f"Solvency ratio is 1 : {factor:.1f}; the business is insolvent.",
        f"Solvency ratio is 1 : 1; the business is in danger of immediate liquidation.",
    ]
    expl = (
        f"Solvency Formula:\n"
        f"$$Solvency\\ Ratio = Total\\ Assets : Total\\ Liabilities$$\n"
        f"$$Solvency\\ Ratio = {rand_fmt(assets)} : {rand_fmt(liab)} = {factor:.1f} : 1$$\n\n"
        f"Solvency Rule: A business is solvent if Total Assets > Total Liabilities. Since {rand_fmt(assets)} > {rand_fmt(liab)}, the business is solvent."
    )
    hint = f"Divide Total Assets by Total Liabilities to express the ratio as X : 1. A business is solvent if Assets > Liabilities."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 6, S06, pick(seed, v), "financial_ratio_analysis", ["solvency_ratio_calculation", "solvency_test_interpretation"])


# ----------------------------------------------------------------------------
# 07. Current Ratio Liquidity Benchmark (Current Assets : Current Liabilities)
# ----------------------------------------------------------------------------
S07 = "07_current_ratio_liquidity_benchmark"


def builder_07(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cl = r.choice([50000, 80000, 100000, 120000])
    factor = r.choice([1.6, 2.0, 2.4, 2.8])
    ca = int(cl * factor)
    
    spec = liquidity_ladder_svg(r)
    ratio_str = f"{factor:.1f} : 1"
    
    q_text = (
        f"At year-end, **{biz}** has Current Assets amounting to **{rand_fmt(ca)}** "
        f"and Current Liabilities of **{rand_fmt(cl)}**.\n\n"
        f"Calculate the **Current Ratio** and compare it with the accepted South African business norm of **2 : 1**."
    )
    evaluation = "satisfactory / healthy" if factor >= 2.0 else "below the accepted norm of 2 : 1"
    correct = f"Current Ratio = {ratio_str}; liquidity is {evaluation}."
    distractors = [
        f"Current Ratio = 1 : {factor:.1f}; liquidity is dangerously compromised.",
        f"Current Ratio = {factor * 10:.0f} %; the business cannot settle short-term debts.",
        f"Current Ratio = {ratio_str}; current assets must strictly equal zero for optimal liquidity.",
    ]
    expl = (
        f"Current Ratio Formula:\n"
        f"$$Current\\ Ratio = Current\\ Assets : Current\\ Liabilities$$\n"
        f"$$Current\\ Ratio = {rand_fmt(ca)} : {rand_fmt(cl)} = {factor:.1f} : 1$$\n\n"
        f"Accepted standard norm: 2 : 1. The business has {rand_fmt(factor)} of current assets for every R1 of short-term debt."
    )
    hint = f"Divide Current Assets by Current Liabilities to calculate the ratio as X : 1. Standard norm is 2 : 1."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 7, S07, pick(seed, v), "financial_ratio_analysis", ["current_ratio_liquidity", "working_capital_benchmarks"])


# ----------------------------------------------------------------------------
# 08. Acid-Test Ratio Excluding Inventory (Quick Ratio)
# ----------------------------------------------------------------------------
S08 = "08_acid_test_ratio_excluding_inventory"


def builder_08(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cl = r.choice([60000, 80000, 100000, 120000])
    quick_assets = int(cl * r.choice([0.8, 1.1, 1.3, 1.5]))
    stock = r.choice([40000, 60000, 80000])
    ca = quick_assets + stock
    
    factor = round(quick_assets / cl, 1)
    ratio_str = f"{factor:.1f} : 1"
    spec = liquidity_ladder_svg(r)
    
    q_text = (
        f"The books of **{biz}** reflect:\n"
        f"- Current Assets: **{rand_fmt(ca)}** (including Trading Stock of **{rand_fmt(stock)}**)\n"
        f"- Current Liabilities: **{rand_fmt(cl)}**\n\n"
        f"Calculate the **Acid-Test (Quick) Ratio** and evaluate against the standard commercial norm of **1 : 1**."
    )
    eval_text = "meets or exceeds the 1 : 1 benchmark" if factor >= 1.0 else "falls short of the 1 : 1 benchmark, indicating potential reliance on stock sales"
    correct = f"Acid-test ratio is {ratio_str}; the business {eval_text}."
    distractors = [
        f"Acid-test ratio is {round(ca / cl, 1)} : 1; trading stock should never be subtracted.",
        f"Acid-test ratio is 1 : {factor:.1f}; the business has no liquid funds.",
        f"Acid-test ratio is {ratio_str}; the acid-test norm is strictly 5 : 1.",
    ]
    expl = (
        f"Acid-Test Ratio Formula:\n"
        f"$$Acid-Test\\ Ratio = (Current\\ Assets - Trading\\ Stock) : Current\\ Liabilities$$\n"
        f"$$Quick\\ Assets = {rand_fmt(ca)} - {rand_fmt(stock)} = {rand_fmt(quick_assets)}$$\n"
        f"$$Acid-Test\\ Ratio = {rand_fmt(quick_assets)} : {rand_fmt(cl)} = {ratio_str}$$\n\n"
        f"Standard norm: 1 : 1. Trading stock is excluded because it is the least liquid current asset and must be sold before cash is realized."
    )
    hint = f"Subtract Trading Stock from Current Assets to find Quick Assets, then divide by Current Liabilities."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 8, S08, pick(seed, v), "financial_ratio_analysis", ["acid_test_ratio_calculation", "immediate_liquidity_test"])


# ----------------------------------------------------------------------------
# 09. Return on Owner's Equity (ROE) Calculation
# ----------------------------------------------------------------------------
S09 = "09_return_on_owners_equity_roe_calculation"


def builder_09(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    avg_oe = r.choice([250000, 300000, 400000, 500000])
    pct = r.choice([14, 18, 22, 25])
    net_profit = int(avg_oe * (pct / 100))
    fixed_dep_rate = 8.5
    
    q_text = (
        f"For the financial year ended 28 February 2026, **{biz}** earned a Net Profit of **{rand_fmt(net_profit)}** "
        f"on an Average Owner's Equity of **{rand_fmt(avg_oe)}**.\n\n"
        f"Calculate the **Return on Owner's Equity (ROE %)** and compare it with an alternative commercial bank fixed deposit rate of **{fixed_dep_rate}%**."
    )
    correct = f"ROE = {pct}%; this return exceeds the alternative bank deposit rate of {fixed_dep_rate}%, indicating a worthwhile investment."
    distractors = [
        f"ROE = {round(avg_oe / net_profit, 1)}%; the investment failed to generate profits.",
        f"ROE = {pct}%; the owner should close the business and put all funds into a fixed deposit.",
        f"ROE = {pct // 2}%; the return is below commercial bank interest rates.",
    ]
    expl = (
        f"Return on Owner's Equity Formula:\n"
        f"$$ROE\\ (\\%) = \\frac{{Net\\ Profit}}{{Average\\ Owner's\\ Equity}} \\times 100$$\n"
        f"$$ROE\\ (\\%) = \\frac{{{rand_fmt(net_profit)}}}{{{rand_fmt(avg_oe)}}} \\times 100 = {pct}\\%$$\n\n"
        f"Comparison: {pct}% > {fixed_dep_rate}%, confirming that the business generates a higher return than risk-free bank interest."
    )
    hint = f"Divide Net Profit by Average Owner's Equity and multiply by 100 to get percentage return."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 9, S09, pick(seed, v), "financial_ratio_analysis", ["return_on_equity_calculation", "profitability_evaluation"])


# ----------------------------------------------------------------------------
# 10. Multi-Period Accounting Equation Equilibrium at Year-End
# ----------------------------------------------------------------------------
S10 = "10_multi_period_equation_equilibrium_year_end"


def builder_10(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    a_init = 750000
    oe_init = 450000
    l_init = 300000
    
    sales_cash = 180000
    cost_sales = 100000
    expenses_paid = 45000
    equipment_credit = 60000
    drawings_cash = 25000
    
    # Net changes:
    # Assets: +180000 (sales) -100000 (stock) -45000 (expenses) +60000 (equip) -25000 (drawings) = +70000
    # OE: +180000 (sales) -100000 (cos) -45000 (exp) -25000 (draw) = +10000
    # L: +60000 (creditor equip)
    # Check: ΔA = +70000, ΔOE + ΔL = +10000 + 60000 = +70000 -> EQUILIBRIUM HOLDS!
    
    delta_a = sales_cash - cost_sales - expenses_paid + equipment_credit - drawings_cash
    delta_oe = sales_cash - cost_sales - expenses_paid - drawings_cash
    delta_l = equipment_credit
    
    spec = accounting_equation_scale_svg(r, a_init + delta_a, oe_init + delta_oe, l_init + delta_l)
    
    q_text = (
        f"At the start of the trading period, **{biz}** had: Assets = **{rand_fmt(a_init)}**, "
        f"Owner's Equity = **{rand_fmt(oe_init)}**, and Liabilities = **{rand_fmt(l_init)}**.\n\n"
        f"During the month, the following consolidated transactions occurred:\n"
        f"1. Cash sales of merchandise: **{rand_fmt(sales_cash)}** (Cost of sales: **{rand_fmt(cost_sales)}**)\n"
        f"2. Operating expenses paid by EFT: **{rand_fmt(expenses_paid)}**\n"
        f"3. Bought new store equipment on credit from Creditor: **{rand_fmt(equipment_credit)}**\n"
        f"4. Owner withdrew cash for personal use: **{rand_fmt(drawings_cash)}**\n\n"
        f"Calculate the net change in Assets (ΔA), Owner's Equity (ΔOE), and Liabilities (ΔL)."
    )
    correct = (
        f"ΔAssets = {rand_fmt(delta_a)}; ΔOwner's Equity = {rand_fmt(delta_oe)}; ΔLiabilities = {rand_fmt(delta_l)}."
    )
    distractors = [
        f"ΔAssets = {rand_fmt(delta_a + 50000)}; ΔOwner's Equity = {rand_fmt(delta_oe)}; ΔLiabilities = {rand_fmt(delta_l - 20000)}.",
        f"ΔAssets = {rand_fmt(delta_a)}; ΔOwner's Equity = {rand_fmt(delta_oe + 25000)}; ΔLiabilities = R0.",
        f"ΔAssets = {rand_fmt(delta_a - 40000)}; ΔOwner's Equity = {rand_fmt(delta_oe)}; ΔLiabilities = {rand_fmt(delta_l)}.",
    ]
    expl = (
        f"1. Net Change in Assets (ΔA):\n"
        f"$$+Bank\\ ({rand_fmt(sales_cash)}) - Stock\\ ({rand_fmt(cost_sales)}) - Bank\\ ({rand_fmt(expenses_paid)}) + Equipment\\ ({rand_fmt(equipment_credit)}) - Bank\\ ({rand_fmt(drawings_cash)}) = {rand_fmt(delta_a)}$$\n\n"
        f"2. Net Change in Owner's Equity (ΔOE):\n"
        f"$$+Sales\\ ({rand_fmt(sales_cash)}) - Cost\\ of\\ Sales\\ ({rand_fmt(cost_sales)}) - Expenses\\ ({rand_fmt(expenses_paid)}) - Drawings\\ ({rand_fmt(drawings_cash)}) = {rand_fmt(delta_oe)}$$\n\n"
        f"3. Net Change in Liabilities (ΔL):\n"
        f"$$+Creditors\\ Control\\ ({rand_fmt(equipment_credit)}) = {rand_fmt(delta_l)}$$\n\n"
        f"Equilibrium check: ΔA ({rand_fmt(delta_a)}) = ΔOE ({rand_fmt(delta_oe)}) + ΔL ({rand_fmt(delta_l)})."
    )
    hint = f"Track cash in/out, inventory out, equipment in, and calculate net profit minus drawings for Owner's Equity."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 10, S10, pick(seed, v), "equation_calculation", ["consolidated_equation_equilibrium", "comprehensive_period_reconciliation"])


# ----------------------------------------------------------------------------
# 11. Transaction Analysis: Capital Contribution in Cash
# ----------------------------------------------------------------------------
S11 = "11_transaction_analysis_capital_contribution_cash"


def builder_11(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    amt = r.choice([80000, 100000, 150000, 200000, 250000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Receipt / Bank Statement", "Bank", "Capital", f"+{amt_str}", f"+{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"The owner, **{owner}**, deposited **{amt_str}** directly into the business bank account of **{biz}** as an additional capital contribution.\n\n"
        f"Analyze this transaction on the accounting equation:\n"
        f"- Source document\n"
        f"- Account Debited and Account Credited\n"
        f"- Effect on Assets (A), Owner's Equity (OE), and Liabilities (L)"
    )
    correct = (
        f"Source: Receipt / Bank Statement | Debit: Bank | Credit: Capital | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Cash Invoice | Debit: Capital | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Receipt | Debit: Bank | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}",
        f"Source: Cheque Counterfoil | Debit: Drawings | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Source document:** Receipt or Bank Statement (EFT confirmation)\n"
        f"- **Account Debited:** Bank (Asset increases -> Debit)\n"
        f"- **Account Credited:** Capital (Owner's Equity increases -> Credit)\n"
        f"- **Equation Impact:** Assets increase by {amt_str} (+{amt_str}); Owner's Equity increases by {amt_str} (+{amt_str}); Liabilities are unaffected (0)."
    )
    hint = f"Bank is an asset receiving funds (Debit +A); Capital is owner's equity invested (Credit +OE)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 11, S11, pick(seed, v), "transaction_analysis", ["capital_contribution_cash", "accounting_equation_analysis"])


# ----------------------------------------------------------------------------
# 12. Transaction Analysis: Capital Contribution of Fixed Asset
# ----------------------------------------------------------------------------
S12 = "12_transaction_analysis_capital_contribution_asset"


def builder_12(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    biz = pick(r, BUSINESS_NAMES)
    asset_name = r.choice(["delivery vehicle", "office computer equipment", "store shelving and counters"])
    acc_name = "Vehicles" if "vehicle" in asset_name else "Equipment"
    amt = r.choice([120000, 160000, 220000, 280000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Internal Voucher / Agreement", acc_name, "Capital", f"+{amt_str}", f"+{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{owner}** contributed a personal {asset_name} valued at **{amt_str}** to **{biz}** for permanent business use.\n\n"
        f"How is this transaction recorded on the accounting equation?"
    )
    correct = (
        f"Source: Internal Voucher | Debit: {acc_name} | Credit: Capital | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Cheque Counterfoil | Debit: {acc_name} | Credit: Bank | Assets: 0 | Owner's Equity: 0 | Liabilities: 0",
        f"Source: Invoice | Debit: Capital | Credit: {acc_name} | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Internal Voucher | Debit: {acc_name} | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Source document:** Internal Journal Voucher / Transfer Agreement\n"
        f"- **Account Debited:** {acc_name} (Non-current Asset increases -> Debit)\n"
        f"- **Account Credited:** Capital (Owner's Equity increases -> Credit)\n"
        f"- **Equation Impact:** Assets increase (+{amt_str}); Owner's Equity increases (+{amt_str}); Liabilities = 0."
    )
    hint = f"Non-current asset increases (+A); Owner contributes it, increasing Capital (+OE). No cash moves."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 12, S12, pick(seed, v), "transaction_analysis", ["capital_contribution_asset", "non_current_asset_capitalization"])


# ----------------------------------------------------------------------------
# 13. Transaction Analysis: Cash Purchase of Fixed Asset
# ----------------------------------------------------------------------------
S13 = "13_transaction_analysis_cash_purchase_fixed_asset"


def builder_13(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    asset_type = r.choice(["store refrigeration equipment", "electronic cash registers", "delivery bakkie"])
    acc_name = "Vehicles" if "bakkie" in asset_type else "Equipment"
    amt = r.choice([45000, 68000, 92000, 140000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "EFT Receipt / Cheque Counterfoil", acc_name, "Bank", f"+/- {amt_str} (0)", "0", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{biz}** purchased {asset_type} for **{amt_str}**, paying by electronic funds transfer (EFT).\n\n"
        f"What is the double-entry recording and accounting equation effect?"
    )
    correct = (
        f"Source: EFT Payment Advice | Debit: {acc_name} | Credit: Bank | Assets: +{amt_str} / -{amt_str} (Net 0) | Owner's Equity: 0 | Liabilities: 0"
    )
    distractors = [
        f"Source: Invoice | Debit: Bank | Credit: {acc_name} | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: EFT Payment Advice | Debit: {acc_name} Expense | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Receipt | Debit: {acc_name} | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Account Debited:** {acc_name} (Fixed Asset increases -> Debit +{amt_str})\n"
        f"- **Account Credited:** Bank (Current Asset decreases -> Credit -{amt_str})\n"
        f"- **Equation Impact:** Assets experience an internal shift: +{amt_str} ({acc_name}) and -{amt_str} (Bank) = Net change 0. Owner's Equity is 0; Liabilities is 0."
    )
    hint = f"One asset increases ({acc_name}) and another asset decreases (Bank). Total Assets remain unchanged."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 13, S13, pick(seed, v), "transaction_analysis", ["cash_purchase_fixed_asset", "asset_swap_equilibrium"])


# ----------------------------------------------------------------------------
# 14. Transaction Analysis: Cash Purchase of Trading Stock
# ----------------------------------------------------------------------------
S14 = "14_transaction_analysis_cash_purchase_trading_stock"


def builder_14(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    amt = r.choice([24000, 36000, 48000, 62000, 75000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Cash Invoice / EFT Confirmation", "Trading Stock", "Bank", f"+/- {amt_str} (0)", "0", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{biz}** purchased trading stock for **{amt_str}** cash from a supplier, paying via debit card.\n\n"
        f"Record this purchase on the accounting equation."
    )
    correct = (
        f"Source: Cash Invoice / Receipt | Debit: Trading Stock | Credit: Bank | Assets: +{amt_str} / -{amt_str} (Net 0) | Owner's Equity: 0 | Liabilities: 0"
    )
    distractors = [
        f"Source: Cash Invoice | Debit: Cost of Sales | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Duplicate Invoice | Debit: Bank | Credit: Trading Stock | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: Credit Note | Debit: Trading Stock | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Debit:** Trading Stock (Asset increases -> Debit +{amt_str})\n"
        f"- **Credit:** Bank (Asset decreases -> Credit -{amt_str})\n"
        f"- **Equation Impact:** One asset increases (Trading Stock +{amt_str}) while another decreases (Bank -{amt_str}). Net change on Assets is 0. OE = 0, L = 0."
    )
    hint = f"Purchasing stock for cash is an exchange of assets: Trading Stock increases (+A), Bank decreases (-A)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 14, S14, pick(seed, v), "transaction_analysis", ["cash_purchase_trading_stock", "inventory_acquisition"])


# ----------------------------------------------------------------------------
# 15. Transaction Analysis: Cash Sales of Merchandise (Two-Fold Entry)
# ----------------------------------------------------------------------------
S15 = "15_transaction_analysis_cash_sales_with_cost_of_sales"


def builder_15(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost = r.choice([20000, 30000, 40000, 50000])
    markup = r.choice([25, 50, 75, 100])
    selling = int(cost * (1 + markup / 100))
    
    c_str = rand_fmt(cost)
    s_str = rand_fmt(selling)
    profit = selling - cost
    p_str = rand_fmt(profit)
    
    q_text = (
        f"**Transaction:**\n"
        f"**{biz}** sold merchandise for cash according to the cash register roll for **{s_str}**.\n"
        f"The business applies a profit mark-up of **{markup}%** on cost price (Cost of sales: **{c_str}**).\n\n"
        f"What is the complete two-fold impact of this cash sale on the accounting equation?"
    )
    correct = (
        f"Assets: +{s_str} (Bank) and -{c_str} (Trading Stock) [Net Assets: +{p_str}] | "
        f"Owner's Equity: +{s_str} (Sales) and -{c_str} (Cost of Sales) [Net OE: +{p_str}] | "
        f"Liabilities: 0"
    )
    distractors = [
        f"Assets: +{s_str} (Bank) | Owner's Equity: +{s_str} (Sales) | Liabilities: 0 (Cost of sales omitted)",
        f"Assets: -{c_str} (Trading Stock) | Owner's Equity: -{c_str} (Cost of Sales) | Liabilities: 0",
        f"Assets: +{p_str} | Owner's Equity: 0 | Liabilities: -{p_str}",
    ]
    expl = (
        f"Every sales transaction has TWO distinct entries under the perpetual inventory system:\n\n"
        f"1. **Selling Price Entry (Cash received):**\n"
        f"- Debit: Bank (+Assets {s_str})\n"
        f"- Credit: Sales (+Owner's Equity {s_str})\n\n"
        f"2. **Cost Price Entry (Stock outflow):**\n"
        f"- Debit: Cost of Sales (-Owner's Equity {c_str})\n"
        f"- Credit: Trading Stock (-Assets {c_str})\n\n"
        f"**Net Equation Effect:**\n"
        f"$$\\Delta Assets = +{s_str} - {c_str} = +{p_str}$$\n"
        f"$$\\Delta Owner's\\ Equity = +{s_str} - {c_str} = +{p_str}$$\n"
        f"$$\\Delta Liabilities = 0$$"
    )
    hint = f"Under the perpetual inventory system, a cash sale requires two entries: one for selling price and one for cost price."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 15, S15, pick(seed, v), "transaction_analysis", ["cash_sales_two_fold_entry", "perpetual_inventory_cost_of_sales"])


# ----------------------------------------------------------------------------
# 16. Transaction Analysis: Credit Sales to Debtor
# ----------------------------------------------------------------------------
S16 = "16_transaction_analysis_credit_sales_to_debtor"


def builder_16(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["J. Sithole", "P. Pillay", "K. Van Zyl", "N. Mthembu"])
    cost = r.choice([12000, 16000, 24000, 32000])
    selling = int(cost * 1.5)
    profit = selling - cost
    
    c_str = rand_fmt(cost)
    s_str = rand_fmt(selling)
    p_str = rand_fmt(profit)
    
    q_text = (
        f"**Transaction:**\n"
        f"Issued a credit invoice of **{s_str}** to debtor **{debtor}** for merchandise sold on account.\n"
        f"The goods had a cost price of **{c_str}**.\n\n"
        f"Analyze this credit sale transaction on the accounting equation."
    )
    correct = (
        f"Source: Duplicate Invoice | Debit: Debtors Control (+A {s_str}) & Cost of Sales (-OE {c_str}) | "
        f"Credit: Sales (+OE {s_str}) & Trading Stock (-A {c_str}) | Net ΔA: +{p_str} | Net ΔOE: +{p_str} | L: 0"
    )
    distractors = [
        f"Source: Original Invoice | Debit: Bank | Credit: Sales | Assets: +{s_str} | Owner's Equity: +{s_str} | Liabilities: 0",
        f"Source: Duplicate Invoice | Debit: Debtors Control | Credit: Creditors Control | Assets: +{s_str} | Owner's Equity: 0 | Liabilities: +{s_str}",
        f"Source: Credit Note | Debit: Sales | Credit: Debtors Control | Assets: -{s_str} | Owner's Equity: -{s_str} | Liabilities: 0",
    ]
    expl = (
        f"Credit Sale Analysis (Two-fold recording):\n"
        f"1. Selling Price: Debit Debtors Control (+Assets {s_str}), Credit Sales (+Owner's Equity {s_str})\n"
        f"2. Cost Price: Debit Cost of Sales (-Owner's Equity {c_str}), Credit Trading Stock (-Assets {c_str})\n"
        f"Net Change: Assets increase by gross profit (+{p_str}); Owner's Equity increases by gross profit (+{p_str}); Liabilities = 0."
    )
    hint = f"Credit sales increase Debtors Control (Asset +) instead of Bank, while stock outflow reduces Trading Stock (Asset -)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 16, S16, pick(seed, v), "transaction_analysis", ["credit_sales_debtors_control", "two_fold_credit_entry"])


# ----------------------------------------------------------------------------
# 17. Transaction Analysis: Credit Purchase of Trading Stock
# ----------------------------------------------------------------------------
S17 = "17_transaction_analysis_credit_purchase_trading_stock"


def builder_17(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    creditor = r.choice(["Metro Wholesalers", "National Suppliers", "Apex Distributors"])
    amt = r.choice([35000, 48000, 62000, 78000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Original Credit Invoice", "Trading Stock", "Creditors Control", f"+{amt_str}", "0", f"+{amt_str}")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{biz}** received an original credit invoice from **{creditor}** for trading stock purchased on account for **{amt_str}**.\n\n"
        f"Record this credit purchase on the accounting equation."
    )
    correct = (
        f"Source: Original Invoice | Debit: Trading Stock | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}"
    )
    distractors = [
        f"Source: Duplicate Invoice | Debit: Creditors Control | Credit: Trading Stock | Assets: -{amt_str} | Owner's Equity: 0 | Liabilities: -{amt_str}",
        f"Source: Cheque Counterfoil | Debit: Trading Stock | Credit: Bank | Assets: +{amt_str} / -{amt_str} | Owner's Equity: 0 | Liabilities: 0",
        f"Source: Original Invoice | Debit: Purchases Expense | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Source document:** Original Invoice (received from creditor)\n"
        f"- **Account Debited:** Trading Stock (Current Asset increases -> Debit +{amt_str})\n"
        f"- **Account Credited:** Creditors Control (Current Liability increases -> Credit +{amt_str})\n"
        f"- **Equation Impact:** Assets increase (+{amt_str}); Owner's Equity is 0; Liabilities increase (+{amt_str})."
    )
    hint = f"Purchasing stock on credit increases Trading Stock (Assets +) and increases Creditors Control (Liabilities +)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 17, S17, pick(seed, v), "transaction_analysis", ["credit_purchase_trading_stock", "creditors_control_liability"])


# ----------------------------------------------------------------------------
# 18. Transaction Analysis: Credit Purchase of Equipment
# ----------------------------------------------------------------------------
S18 = "18_transaction_analysis_credit_purchase_equipment"


def builder_18(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    supplier = r.choice(["Office Mart", "Display World", "Tech Solutions"])
    amt = r.choice([28000, 42000, 56000, 74000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Original Invoice", "Equipment", "Creditors Control", f"+{amt_str}", "0", f"+{amt_str}")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{biz}** bought new office computers and printers on credit from **{supplier}** for **{amt_str}**.\n\n"
        f"What is the double-entry and accounting equation effect?"
    )
    correct = (
        f"Source: Original Invoice | Debit: Equipment | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}"
    )
    distractors = [
        f"Source: Cheque Counterfoil | Debit: Equipment | Credit: Bank | Assets: 0 | Owner's Equity: 0 | Liabilities: 0",
        f"Source: Original Invoice | Debit: Equipment Expense | Credit: Creditors Control | Assets: 0 | Owner's Equity: -{amt_str} | Liabilities: +{amt_str}",
        f"Source: Internal Voucher | Debit: Creditors Control | Credit: Equipment | Assets: -{amt_str} | Owner's Equity: 0 | Liabilities: -{amt_str}",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Account Debited:** Equipment (Fixed Asset increases -> Debit +{amt_str})\n"
        f"- **Account Credited:** Creditors Control (Liability increases -> Credit +{amt_str})\n"
        f"- **Equation Impact:** Assets increase by {amt_str} (+{amt_str}); Owner's Equity is 0; Liabilities increase by {amt_str} (+{amt_str})."
    )
    hint = f"Equipment is an asset (Debit +A); buying on credit creates a debt obligation in Creditors Control (Credit +L)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 18, S18, pick(seed, v), "transaction_analysis", ["credit_purchase_fixed_asset", "creditors_control_equipment"])


# ----------------------------------------------------------------------------
# 19. Transaction Analysis: Operating Expense Payment
# ----------------------------------------------------------------------------
S19 = "19_transaction_analysis_operating_expense_payment"


def builder_19(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    expense_type = r.choice(["Rent expense", "Salaries and wages", "Water and electricity", "Insurance"])
    amt = r.choice([14000, 18000, 24000, 32000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "EFT Advice / Cheque Counterfoil", expense_type, "Bank", f"-{amt_str}", f"-{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"Paid the monthly **{expense_type.lower()}** of **{amt_str}** via electronic bank transfer (EFT).\n\n"
        f"Show how this transaction affects the accounting equation."
    )
    correct = (
        f"Source: Bank Statement / EFT Confirmation | Debit: {expense_type} | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Receipt | Debit: Bank | Credit: {expense_type} | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: EFT Confirmation | Debit: {expense_type} | Credit: Creditors Control | Assets: 0 | Owner's Equity: -{amt_str} | Liabilities: +{amt_str}",
        f"Source: Cheque Counterfoil | Debit: Drawings | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Debit:** {expense_type} (Expense increases -> decreases Net Profit -> reduces Owner's Equity -{amt_str})\n"
        f"- **Credit:** Bank (Current Asset decreases -> Credit -{amt_str})\n"
        f"- **Equation Impact:** Assets decrease (-{amt_str}); Owner's Equity decreases (-{amt_str}); Liabilities = 0."
    )
    hint = f"Expenses always reduce Owner's Equity (-OE); paying by EFT reduces Bank (-A)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 19, S19, pick(seed, v), "transaction_analysis", ["operating_expense_payment", "expense_owners_equity_reduction"])


# ----------------------------------------------------------------------------
# 20. Transaction Analysis: Operating Income Receipt
# ----------------------------------------------------------------------------
S20 = "20_transaction_analysis_operating_income_receipt"


def builder_20(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    inc_type = r.choice(["Rent income", "Commission income", "Current income (services rendered)"])
    amt = r.choice([8500, 12000, 16500, 21000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Duplicate Receipt / Bank Statement", "Bank", inc_type, f"+{amt_str}", f"+{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"Received **{amt_str}** via EFT for **{inc_type.lower()}**.\n\n"
        f"Analyze this income transaction on the accounting equation."
    )
    correct = (
        f"Source: Duplicate Receipt / Bank Statement | Debit: Bank | Credit: {inc_type} | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Cash Invoice | Debit: {inc_type} | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Receipt | Debit: Bank | Credit: Capital | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: Bank Statement | Debit: Bank | Credit: Creditors Control | Assets: +{amt_str} | Owner's Equity: 0 | Liabilities: +{amt_str}",
    ]
    expl = (
        f"Transaction Analysis:\n"
        f"- **Debit:** Bank (Current Asset increases -> Debit +{amt_str})\n"
        f"- **Credit:** {inc_type} (Income increases -> increases Net Profit -> increases Owner's Equity +{amt_str})\n"
        f"- **Equation Impact:** Assets increase (+{amt_str}); Owner's Equity increases (+{amt_str}); Liabilities = 0."
    )
    hint = f"Receiving cash increases Bank (+A); operating income increases Net Profit and Owner's Equity (+OE)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 20, S20, pick(seed, v), "transaction_analysis", ["operating_income_receipt", "revenue_owners_equity_increase"])


# ----------------------------------------------------------------------------
# 21. Transaction Analysis: Receipt from Debtor with Discount Allowed
# ----------------------------------------------------------------------------
S21 = "21_transaction_analysis_receipt_from_debtor_discount_allowed"


def builder_21(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    debtor = r.choice(["T. Cele", "M. Van der Merwe", "R. Moodley", "S. Zulu"])
    total_due = r.choice([10000, 15000, 20000, 25000])
    discount = int(total_due * 0.05)
    cash_rec = total_due - discount
    
    t_str = rand_fmt(total_due)
    d_str = rand_fmt(discount)
    c_str = rand_fmt(cash_rec)
    
    q_text = (
        f"**Transaction:**\n"
        f"Received an EFT payment of **{c_str}** from debtor **{debtor}** in full settlement of his account of **{t_str}**.\n"
        f"A discount of **{d_str}** (5%) was allowed for prompt payment.\n\n"
        f"What is the accurate entry and accounting equation effect?"
    )
    correct = (
        f"Source: Duplicate Receipt | Debit: Bank (+A {c_str}) & Discount Allowed (-OE {d_str}) | "
        f"Credit: Debtors Control (-A {t_str}) | Net ΔA: -{d_str} | Net ΔOE: -{d_str} | L: 0"
    )
    distractors = [
        f"Source: Receipt | Debit: Bank (+A {t_str}) | Credit: Debtors Control (-A {t_str}) | Net ΔA: 0 | OE: 0 | L: 0",
        f"Source: Invoice | Debit: Debtors Control (+A {t_str}) | Credit: Bank (-A {c_str}) | OE: +{d_str} | L: 0",
        f"Source: Credit Note | Debit: Discount Allowed (-OE {d_str}) | Credit: Bank (-A {d_str}) | ΔA: -{d_str} | ΔOE: -{d_str} | L: 0",
    ]
    expl = (
        f"Analysis of Debtor Settlement with Discount:\n"
        f"1. Cash received: Debit Bank (+Assets {c_str})\n"
        f"2. Debt cleared: Credit Debtors Control (-Assets {t_str})\n"
        f"3. Discount allowed is an expense to the business: Debit Discount Allowed (-Owner's Equity {d_str})\n\n"
        f"**Equation Reconciliation:**\n"
        f"$$\\Delta Assets = +{c_str} - {t_str} = -{d_str}$$\n"
        f"$$\\Delta Owner's\\ Equity = -{d_str}$$\n"
        f"$$\\Delta Liabilities = 0$$"
    )
    hint = f"Debtors Control decreases by full debt ({t_str}); Bank increases by cash received ({c_str}); difference is Discount Allowed (-OE {d_str})."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 21, S21, pick(seed, v), "transaction_analysis", ["debtor_receipt_discount_allowed", "compound_transaction_analysis"])


# ----------------------------------------------------------------------------
# 22. Transaction Analysis: Payment to Creditor with Discount Received
# ----------------------------------------------------------------------------
S22 = "22_transaction_analysis_payment_to_creditor_discount_received"


def builder_22(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    creditor = r.choice(["Makro Supplies", "Bidvest Wholesale", "Game Stores"])
    total_debt = r.choice([20000, 30000, 40000, 50000])
    discount = int(total_debt * 0.10)
    paid = total_debt - discount
    
    t_str = rand_fmt(total_debt)
    d_str = rand_fmt(discount)
    p_str = rand_fmt(paid)
    
    q_text = (
        f"**Transaction:**\n"
        f"Settled the account of creditor **{creditor}** of **{t_str}** by EFT payment of **{p_str}**, "
        f"having received **{d_str}** discount for early settlement.\n\n"
        f"How does this payment affect the accounting equation?"
    )
    correct = (
        f"Source: Remittance Advice / Bank Statement | Debit: Creditors Control (-L {t_str}) | "
        f"Credit: Bank (-A {p_str}) & Discount Received (+OE {d_str}) | Assets: -{p_str} | OE: +{d_str} | Liabilities: -{t_str}"
    )
    distractors = [
        f"Source: Cheque Counterfoil | Debit: Creditors Control (-L {p_str}) | Credit: Bank (-A {p_str}) | Assets: -{p_str} | OE: 0 | Liabilities: -{p_str}",
        f"Source: Invoice | Debit: Bank (+A {p_str}) | Credit: Creditors Control (+L {p_str}) | Assets: +{p_str} | OE: 0 | Liabilities: +{p_str}",
        f"Source: Receipt | Debit: Creditors Control (-L {t_str}) | Credit: Discount Received (-OE {d_str}) | Assets: 0 | OE: -{d_str} | Liabilities: -{t_str}",
    ]
    expl = (
        f"Analysis of Creditor Payment with Discount:\n"
        f"1. Liability cancelled: Debit Creditors Control (-Liabilities {t_str})\n"
        f"2. Cash paid: Credit Bank (-Assets {p_str})\n"
        f"3. Discount received is an income: Credit Discount Received (+Owner's Equity {d_str})\n\n"
        f"**Equation Verification:**\n"
        f"$$\\Delta Assets = -{p_str}$$\n"
        f"$$\\Delta OE + \\Delta Liabilities = +{d_str} - {t_str} = -{p_str}$$ (Equilibrium maintained!)"
    )
    hint = f"Creditors Control decreases by total debt (-L); Bank decreases by amount paid (-A); Discount Received is income (+OE)."
    
    v = [T(q_text, correct, distractors, expl, hint)]
    return finish(seed, 22, S22, pick(seed, v), "transaction_analysis", ["creditor_payment_discount_received", "discount_received_income"])


# ----------------------------------------------------------------------------
# 23. Transaction Analysis: Owner Drawings of Cash
# ----------------------------------------------------------------------------
S23 = "23_transaction_analysis_owner_drawings_cash"


def builder_23(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    amt = r.choice([5000, 8500, 12000, 15000, 20000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Cheque Counterfoil / Bank Statement", "Drawings", "Bank", f"-{amt_str}", f"-{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"The owner, **{owner}**, withdrew **{amt_str}** cash from the business bank account to pay for his child's personal school fees.\n\n"
        f"Record this drawings transaction on the accounting equation."
    )
    correct = (
        f"Source: Cheque Counterfoil / Bank Statement | Debit: Drawings | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Invoice | Debit: School Fees Expense | Credit: Bank | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0",
        f"Source: Receipt | Debit: Bank | Credit: Drawings | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: Internal Voucher | Debit: Drawings | Credit: Capital | Assets: 0 | Owner's Equity: 0 | Liabilities: 0",
    ]
    expl = (
        f"Transaction Analysis (Business Entity Rule):\n"
        f"- The owner's personal expenses must never be classified as business operating expenses.\n"
        f"- **Debit:** Drawings (Contra-equity account reducing Owner's Equity -{amt_str})\n"
        f"- **Credit:** Bank (Current Asset decreases -{amt_str})\n"
        f"- **Equation Impact:** Assets decrease (-{amt_str}); Owner's Equity decreases (-{amt_str}); Liabilities = 0."
    )
    hint = f"Personal withdrawals are debited to Drawings (reducing OE: -OE) and credited to Bank (reducing Assets: -A)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 23, S23, pick(seed, v), "transaction_analysis", ["owner_drawings_cash", "business_entity_rule"])


# ----------------------------------------------------------------------------
# 24. Transaction Analysis: Owner Drawings of Trading Stock
# ----------------------------------------------------------------------------
S24 = "24_transaction_analysis_owner_drawings_trading_stock"


def builder_24(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    owner = pick(r, OWNER_NAMES)
    cost = r.choice([3200, 4500, 6000, 8500])
    selling = int(cost * 1.5)
    c_str = rand_fmt(cost)
    s_str = rand_fmt(selling)
    
    spec = transaction_equation_flow_svg(r, "Internal Journal Voucher", "Drawings", "Trading Stock", f"-{c_str}", f"-{c_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"**{owner}** took merchandise from the business store for personal domestic use.\n"
        f"The merchandise had a cost price of **{c_str}** and a retail selling price of **{s_str}**.\n\n"
        f"At what value and with which double-entry is this transaction recorded on the accounting equation?"
    )
    correct = (
        f"Source: Internal Voucher | Debit: Drawings (at Cost Price: {c_str}) | Credit: Trading Stock ({c_str}) | Assets: -{c_str} | Owner's Equity: -{c_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Duplicate Invoice | Debit: Drawings (at Selling Price: {s_str}) | Credit: Sales ({s_str}) | Assets: 0 | Owner's Equity: 0 | Liabilities: 0",
        f"Source: Cheque Counterfoil | Debit: Cost of Sales ({c_str}) | Credit: Trading Stock ({c_str}) | Assets: -{c_str} | Owner's Equity: -{c_str} | Liabilities: 0",
        f"Source: Internal Voucher | Debit: Trading Stock ({c_str}) | Credit: Drawings ({c_str}) | Assets: +{c_str} | Owner's Equity: +{c_str} | Liabilities: 0",
    ]
    expl = (
        f"Drawings of Trading Stock:\n"
        f"- Under GAAP (Historical Cost Rule), the business cannot make a profit from itself; goods drawn by the owner are recorded strictly at **cost price ({c_str})**, not selling price.\n"
        f"- **Debit:** Drawings (-Owner's Equity {c_str})\n"
        f"- **Credit:** Trading Stock (-Assets {c_str})\n"
        f"- **Equation Impact:** Assets decrease by {c_str}; Owner's Equity decreases by {c_str}; Liabilities = 0."
    )
    hint = f"Stock taken by the owner is recorded strictly at COST price (not selling price), reducing Trading Stock and Owner's Equity."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 24, S24, pick(seed, v), "transaction_analysis", ["drawings_trading_stock_cost_price", "historical_cost_stock_drawings"])


# ----------------------------------------------------------------------------
# 25. Transaction Analysis: Bad Debts Written Off
# ----------------------------------------------------------------------------
S25 = "25_transaction_analysis_bad_debt_written_off"


def builder_25(seed: int, mode: str = "practice") -> Dict[str, Any]:
    r = random.Random(seed)
    debtor = r.choice(["B. Dube", "K. Jacobs", "L. Botha", "M. Khanyile"])
    amt = r.choice([2500, 4200, 5800, 7500, 9000])
    amt_str = rand_fmt(amt)
    
    spec = transaction_equation_flow_svg(r, "Internal Journal Voucher", "Bad Debts", "Debtors Control", f"-{amt_str}", f"-{amt_str}", "0")
    
    q_text = (
        f"**Transaction:**\n"
        f"Debtor **{debtor}** was declared insolvent by a court. His outstanding balance of **{amt_str}** "
        f"must be written off as irrecoverable bad debts.\n\n"
        f"Record the write-off of this bad debt on the accounting equation."
    )
    correct = (
        f"Source: Internal Journal Voucher | Debit: Bad Debts | Credit: Debtors Control | Assets: -{amt_str} | Owner's Equity: -{amt_str} | Liabilities: 0"
    )
    distractors = [
        f"Source: Credit Note | Debit: Debtors Control | Credit: Bad Debts | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: Bank Statement | Debit: Bank | Credit: Bad Debts Recovered | Assets: +{amt_str} | Owner's Equity: +{amt_str} | Liabilities: 0",
        f"Source: Invoice | Debit: Bad Debts | Credit: Creditors Control | Assets: 0 | Owner's Equity: -{amt_str} | Liabilities: +{amt_str}",
    ]
    expl = (
        f"Bad Debt Written Off:\n"
        f"- **Debit:** Bad Debts (Operating Expense -> decreases Net Profit -> reduces Owner's Equity -{amt_str})\n"
        f"- **Credit:** Debtors Control (Asset decreases as debt is eliminated -> Credit -{amt_str})\n"
        f"- **Equation Impact:** Assets decrease (-{amt_str}); Owner's Equity decreases (-{amt_str}); Liabilities = 0."
    )
    hint = f"Bad Debts is an expense (Debit -OE); Debtors Control is an asset being written off (Credit -A)."
    
    v = [T(q_text, correct, distractors, expl, hint, spec)]
    return finish(seed, 25, S25, pick(seed, v), "transaction_analysis", ["bad_debts_written_off", "prudence_debtor_adjustment"])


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

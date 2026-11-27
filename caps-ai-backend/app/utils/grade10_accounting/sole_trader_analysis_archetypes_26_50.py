"""Grade 10 Accounting Term 3 Topic 1: Sole Trader Analysis - Archetypes 26 to 50.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 3/01. Analysis and Interpretation of financial statements of a sole trader.md
Subskills 26 to 50:
- 26 to 30: Solvency Continued & Financial Risk
  * 26: Solvent business facing liquidation due to severe cash/liquidity crisis
  * 27: Liquid business facing long-term insolvency
  * 28: Long-term mortgage loans and debt obligations effect on solvency
  * 29: Impact of fixed asset depreciation and market revaluations on solvency
  * 30: Measures to restore solvency: owner capital injection, debt restructuring
- 31 to 40: Return on Investment & Financial Gearing
  * 31: Return on Owner's Equity (ROE) formula: (Net Profit / Average Owner's Equity) x 100
  * 32: Calculating Average Owner's Equity: (Opening Equity + Closing Equity) / 2
  * 33: Comparing ROE to alternative investments: fixed deposit (7-9%), inflation (5-6%)
  * 34: Evaluating whether owner should be satisfied with ROE as reward for risk
  * 35: Impact of excessive owner drawings on Owner's Equity and ROE denominator
  * 36: Additional capital contribution during the financial year and effect on ROE
  * 37: Financial gearing: debt-to-equity ratio (Non-current Liabilities : Owner's Equity)
  * 38: Positive gearing (favourable leverage): borrowing at low interest to earn higher ROE
  * 39: Negative gearing (unfavourable leverage): borrowing cost exceeds return on capital
  * 40: Evaluating financial risk of borrowing to expand a sole proprietorship
- 41 to 50: Comprehensive Diagnostic Interpretation, Trends & Remedial Actions
  * 41: Horizontal analysis: percentage changes in turnover, gross profit, expenses over time
  * 42: Vertical analysis: common-size Income Statement expressing items as % of turnover
  * 43: Identifying causes of declining net profit despite rising sales (margin compression)
  * 44: Cash flow vs Profit paradox: explaining how a profitable business can have an overdraft
  * 45: Impact of credit terms granted to debtors vs received from creditors (mismatch)
  * 46: Evaluating inventory holding: risks of obsolete, damaged, or slow-moving stock
  * 47: Advisory report for sole trader: diagnosing strengths, weaknesses, and pricing
  * 48: Advisory report for commercial bank loan application: assessing liquidity & solvency
  * 49: Evaluating trade-off between aggressive sales expansion and working capital depletion
  * 50: Comprehensive Financial Statement Analysis Master Case: multi-ratio scorecard & memo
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
    build_dupont_roe_waterfall_svg,
)


# ============================================================================
# ARCHETYPES 26–30: SOLVENCY CONTINUED & FINANCIAL RISK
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


def archetype_26_solvent_liquidity_crisis(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    solv = 3.2
    cr = 0.6
    atr = 0.2
    diag = build_solvency_balance_scale_svg(r, 1600000, 500000, 1100000, solv)

    q_text = (
        f"A diagnostic audit of {biz} reveals the following puzzling scenario:\n"
        f"- Solvency Ratio: {ratio_fmt(solv)} (Total Assets {rand_fmt(1600000)} vs Total Liabilities {rand_fmt(500000)})\n"
        f"- Current Ratio: {ratio_fmt(cr)}\n"
        f"- Acid Test Ratio: {ratio_fmt(atr)}\n\n"
        f"How can a business with high solvency face immediate legal liquidation by trade creditors?"
    )
    correct = (
        "The enterprise is asset-rich but cash-poor; most assets are locked in non-current land, buildings, "
        "and machinery, leaving insufficient liquid cash to pay immediate trade creditors and overdrafts as they fall due."
    )
    distractors = [
        "The business is legally prohibited from trading on weekdays under municipal bylaws.",
        "The commercial bank has automatically converted all tangible fixed assets into corporate shares.",
        "High solvency automatically causes immediate bankruptcy under South African commercial law.",
    ]
    expl = (
        f"Even though Total Assets far exceed Total Liabilities ({ratio_fmt(solv)}), the enterprise has acute liquidity failure "
        f"({ratio_fmt(cr)} and {ratio_fmt(atr)}). If immediate creditors are unpaid, they can apply for a court winding-up order."
    )
    hint = "An asset-rich business can collapse if its assets are illiquid and cannot pay immediate short-term debts."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 26, "26_solvent_business_liquidation_crisis", item, "mcq", ["solvent_liquidity_crisis"])


def archetype_27_liquid_insolvent_business(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cr = 2.4
    solv = 0.75
    diag = build_solvency_balance_scale_svg(r, 900000, 1200000, -300000, solv)

    q_text = (
        f"At {biz}, the Current Ratio is a healthy {ratio_fmt(cr)}, with plenty of cash in the bank to pay monthly suppliers. "
        f"However, the Solvency Ratio is an alarming {ratio_fmt(solv)} (Total Assets {rand_fmt(900000)} vs Total Liabilities {rand_fmt(1200000)}).\n\n"
        f"What is the long-term prognosis for this business?"
    )
    correct = (
        "The business has short-term cash flow but is technically insolvent; heavy long-term debts (mortgage/loans) "
        "exceed total asset value, meaning the business will eventually fail unless owner equity is injected or debts restructured."
    )
    distractors = [
        "The business is in the best possible financial health and should immediately borrow an additional R10 000 000.",
        "The enterprise is legally exempt from paying back long-term bank loans.",
        "The sole proprietor should immediately withdraw all remaining cash as personal drawings.",
    ]
    expl = (
        f"Having cash today ({ratio_fmt(cr)} current ratio) does not compensate for long-term insolvency ({ratio_fmt(solv)}). "
        f"Over time, massive loan interest and principal repayments will overwhelm cash flow, leading to ultimate failure."
    )
    hint = "Short-term liquidity cannot save a business whose total liabilities permanently exceed total assets."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 27, "27_liquid_business_long_term_insolvency", item, "mcq", ["liquid_insolvent_diagnostic"])


def archetype_28_long_term_loans_solvency(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    ta = r.randint(12, 18) * 100000
    cl = r.randint(15, 25) * 10000
    new_loan = r.randint(4, 8) * 100000
    diag = build_solvency_balance_scale_svg(r, ta, cl + new_loan, ta - (cl + new_loan), ta / (cl + new_loan))

    q_text = (
        f"{biz} is considering securing a 10-year mortgage loan of {rand_fmt(new_loan)} to purchase commercial premises.\n\n"
        f"How will acquiring this long-term loan immediately affect the enterprise's Solvency Ratio and balance sheet structure?"
    )
    correct = (
        f"Total Liabilities will increase by {rand_fmt(new_loan)} (Non-Current Liabilities), while Total Assets increase "
        f"by the cost of the property acquired; the Solvency Ratio will decline if borrowing approaches total asset value."
    )
    distractors = [
        "The loan will be classified as a Current Asset and increase operating gross profit by 50%.",
        "The loan will have zero effect on liabilities because bank loans are classified as owner's equity.",
        "The loan will convert all trade creditors into long-term commercial debtors.",
    ]
    expl = (
        "Taking a long-term loan increases Non-Current Liabilities. While the acquired property increases Land and Buildings (Assets), "
        "the added debt increases financial gearing and lowers the solvency safety cushion."
    )
    hint = "Long-term loans increase Non-Current Liabilities, increasing financial risk and lowering solvency margins."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 28, "28_long_term_loans_impact_on_solvency", item, "mcq", ["long_term_debt_solvency"])


def archetype_29_depreciation_revaluations_solvency(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    dep_val = r.randint(6, 14) * 10000
    diag = build_solvency_balance_scale_svg(r, 800000 - dep_val, 350000, 450000 - dep_val, (800000 - dep_val) / 350000)

    q_text = (
        f"At financial year-end, {biz} records annual depreciation of {rand_fmt(dep_val)} on its vehicle fleet and machinery.\n\n"
        f"What direct impact does this non-cash depreciation expense have on the enterprise's Solvency Ratio?"
    )
    correct = (
        f"It reduces the carrying value of Tangible Fixed Assets (reducing Total Assets by {rand_fmt(dep_val)}), "
        f"which lowers the Solvency Ratio, while liabilities remain unchanged."
    )
    distractors = [
        f"It increases Current Liabilities by {rand_fmt(dep_val)} and creates a bank overdraft.",
        f"It has zero impact on Total Assets because depreciation is ignored under South African accounting standards.",
        f"It increases the enterprise's gross cash balance in the commercial bank account.",
    ]
    expl = (
        f"Depreciation writes down the carrying value of fixed assets (Credit Accumulated Depreciation), reducing Total Assets. "
        f"Because liabilities do not change, the ratio of Total Assets to Total Liabilities declines."
    )
    hint = "Depreciation reduces the book value of tangible assets, lowering the Solvency Ratio numerator."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 29, "29_depreciation_revaluations_solvency_impact", item, "mcq", ["depreciation_solvency_impact"])


def archetype_30_restoring_solvency_measures(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    diag = build_solvency_balance_scale_svg(r, 600000, 550000, 50000, 1.09)

    q_text = (
        f"{biz} has seen its Solvency Ratio deteriorate to a borderline 1,09 : 1 due to accumulated trading losses.\n\n"
        f"Which strategic financial measure can {owner} implement to fundamentally restore the solvency of the business?"
    )
    correct = (
        "Inject additional permanent private capital into the business (or convert private property into business assets) "
        "and use the funds to repay interest-bearing liabilities."
    )
    distractors = [
        "Take substantial additional cash drawings out of the business to buy private personal assets.",
        "Double the trade credit periods offered to high-risk customers who have defaulted in the past.",
        "Stop preparing annual financial statements so that creditors cannot observe the debt levels.",
    ]
    expl = (
        "Restoring solvency requires strengthening the equity base: the owner injecting fresh capital (increasing Assets/Equity) "
        "and using those funds to pay down debt (reducing Liabilities), expanding the asset-to-liability safety ratio."
    )
    hint = "Injecting fresh capital and repaying debt directly restores the solvency ratio."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 30, "30_restoring_solvency_remedial_measures", item, "mcq", ["restoring_solvency"])


# ============================================================================
# ARCHETYPES 31–40: RETURN ON INVESTMENT & FINANCIAL GEARING
# ============================================================================

def archetype_31_roe_formula(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    np_amt = r.randint(12, 25) * 10000
    avg_oe = r.randint(40, 70) * 10000
    roe_val = (np_amt / avg_oe) * 100
    diag = build_dupont_roe_waterfall_svg(r, np_amt, avg_oe, roe_val, 8.0)

    q_text = (
        f"At {biz}, the Net Profit for the year is {rand_fmt(np_amt)} and the Average Owner's Equity is {rand_fmt(avg_oe)}.\n\n"
        f"Calculate the percentage Return on Average Owner's Equity (ROE)."
    )
    correct = pct_fmt(roe_val)
    distractors = [
        pct_fmt(roe_val - 8.5),
        pct_fmt(roe_val + 12.0),
        pct_fmt((avg_oe / np_amt)),
    ]
    expl = (
        f"Return on Average Owner's Equity (ROE) = (Net Profit / Average Owner's Equity) * 100 = "
        f"({rand_fmt(np_amt)} / {rand_fmt(avg_oe)}) * 100 = {pct_fmt(roe_val)}."
    )
    hint = "Divide Net Profit by Average Owner's Equity and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 31, "31_return_on_owners_equity_formula", item, "mcq", ["roe_calculation"])


def archetype_32_average_owners_equity(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    open_oe = r.randint(35, 55) * 10000
    close_oe = open_oe + r.randint(10, 20) * 10000
    avg_oe = (open_oe + close_oe) // 2
    diag = build_dupont_roe_waterfall_svg(r, int(avg_oe * 0.25), avg_oe, 25.0, 8.0)

    q_text = (
        f"The Balance Sheet extracts of {biz} show:\n"
        f"- Owner's Equity on 1 March 2023 (Opening): {rand_fmt(open_oe)}\n"
        f"- Owner's Equity on 28 February 2024 (Closing): {rand_fmt(close_oe)}\n\n"
        f"Calculate the Average Owner's Equity used to evaluate return on investment."
    )
    correct = rand_fmt(avg_oe)
    distractors = [
        rand_fmt(close_oe),
        rand_fmt(open_oe + close_oe),
        rand_fmt(open_oe),
    ]
    expl = (
        f"Average Owner's Equity = (Opening Equity + Closing Equity) / 2 = "
        f"({rand_fmt(open_oe)} + {rand_fmt(close_oe)}) / 2 = {rand_fmt(avg_oe)}."
    )
    hint = "Add the opening and closing owner's equity balances and divide by 2."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 32, "32_average_owners_equity_calculation", item, "mcq", ["average_equity_calculation"])


def archetype_33_roe_vs_alternative_investments(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    roe_val = r.choice([26.5, 31.0, 34.5])
    fd_rate = 8.5
    inf_rate = 5.5
    diag = build_dupont_roe_waterfall_svg(r, 200000, 600000, roe_val, fd_rate)

    q_text = (
        f"The percentage Return on Average Owner's Equity for {biz} is {pct_fmt(roe_val)}. "
        f"Commercial banks offer fixed deposit interest rates of {pct_fmt(fd_rate)}, and the annual inflation rate is {pct_fmt(inf_rate)}.\n\n"
        f"How should {owner} evaluate whether remaining in business is worthwhile compared to alternative investments?"
    )
    correct = (
        f"The return is exceptionally favorable; {pct_fmt(roe_val)} significantly outperforms safe bank fixed deposits ({pct_fmt(fd_rate)}) "
        f"and beats inflation ({pct_fmt(inf_rate)}), earning a substantial risk premium for entrepreneurial effort."
    )
    distractors = [
        f"Unfavorable; the owner should immediately close the business and put all money in fixed deposits earning {pct_fmt(fd_rate)}.",
        "Unfavorable; any business earning more than 10% is penalized with double taxation by SARS.",
        "Neutral; sole proprietors should never compare business returns with bank interest rates.",
    ]
    expl = (
        f"An ROE of {pct_fmt(roe_val)} delivers a massive premium over fixed deposits ({pct_fmt(fd_rate)}) and beats inflation ({pct_fmt(inf_rate)}). "
        f"This rewards the owner handsomely for the operational risks of running a private enterprise."
    )
    hint = "Compare the business ROE against the risk-free fixed deposit rate and inflation rate."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 33, "33_roe_vs_alternative_investments", item, "mcq", ["roe_vs_alternatives"])


def archetype_34_evaluating_owner_satisfaction(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    roe_val = r.choice([4.5, 6.0])
    fd_rate = 8.0
    diag = build_dupont_roe_waterfall_svg(r, 30000, 500000, roe_val, fd_rate)

    q_text = (
        f"At {biz}, the Return on Owner's Equity is only {pct_fmt(roe_val)}, while prime fixed deposits yield {pct_fmt(fd_rate)} "
        f"with zero risk. What advice should a financial consultant give to {owner}?"
    )
    correct = (
        f"The owner should be dissatisfied; earning {pct_fmt(roe_val)} does not compensate for business risk when safe "
        f"bank deposits yield {pct_fmt(fd_rate)}; the owner should either restructure operations to improve profits or consider selling."
    )
    distractors = [
        "The owner should be delighted because low returns reduce the likelihood of employees asking for pay raises.",
        "The return is excellent because small businesses are legally barred from earning more than 5%.",
        "The owner should ignore the figures because accounting returns have no bearing on business value.",
    ]
    expl = (
        f"When ROE ({pct_fmt(roe_val)}) falls below safe bank interest ({pct_fmt(fd_rate)}), the owner is working without "
        f"compensation for entrepreneurial risk. The owner would earn more money by simply putting the capital in the bank."
    )
    hint = "If ROE is lower than safe bank interest, the owner is not being rewarded for business risk."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 34, "34_evaluating_owner_satisfaction_with_roe", item, "mcq", ["owner_satisfaction_roe"])


def archetype_35_drawings_impact_on_roe(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    diag = build_dupont_roe_waterfall_svg(r, 180000, 500000, 36.0, 8.0)

    q_text = (
        f"During the financial year, {owner} withdrew substantial amounts of cash and trading merchandise for private use.\n\n"
        f"How do excessive owner Drawings affect closing Owner's Equity and the resulting ROE calculation?"
    )
    correct = (
        "Drawings reduce closing Owner's Equity (and the average equity denominator), which can mathematically inflate "
        "the calculated ROE percentage while simultaneously depleting the business's actual operating capital and liquidity."
    )
    distractors = [
        "Drawings increase closing Owner's Equity because personal withdrawals are treated as additional capital contributions.",
        "Drawings have zero effect on Owner's Equity because private withdrawals are funded directly by commercial banks.",
        "Drawings are added to Gross Sales on the Income Statement, increasing both Net Profit and Owner's Equity.",
    ]
    expl = (
        "Drawings directly reduce Owner's Equity. While this shrinks the denominator in the ROE formula (sometimes making ROE "
        "appear artificially high), it strips working capital out of the business, endangering liquidity."
    )
    hint = "Drawings reduce equity; this shrinks the denominator of ROE and drains business cash."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 35, "35_drawings_impact_on_roe", item, "mcq", ["drawings_roe_impact"])


def archetype_36_additional_capital_roe(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    new_cap = r.randint(15, 30) * 10000
    diag = build_dupont_roe_waterfall_svg(r, 150000, 700000, 21.4, 8.0)

    q_text = (
        f"Midway through the financial year, {owner} invested an additional capital contribution of {rand_fmt(new_cap)} "
        f"in cash into {biz}.\n\n"
        f"How does this additional capital injection impact the calculation of Average Owner's Equity and ROE?"
    )
    correct = (
        "It increases closing Owner's Equity, which raises the Average Owner's Equity base; if net profits do not rise "
        "proportionately, the calculated percentage ROE will experience dilution."
    )
    distractors = [
        "It is treated as an operating expense in the Income Statement and reduces gross profit.",
        "It increases Current Liabilities and reduces the business's Current Ratio.",
        "It has zero effect because capital additions are ignored until the business is liquidated.",
    ]
    expl = (
        "Additional capital increases Owner's Equity. Expanding the capital base increases the average equity denominator. "
        "Management must generate higher earnings from the new capital to maintain or improve the ROE percentage."
    )
    hint = "Adding capital expands the equity denominator, requiring higher net profit to maintain the ROE rate."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 36, "36_additional_capital_contributions_roe", item, "mcq", ["capital_addition_roe"])


def archetype_37_debt_to_equity_gearing(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    ncl = r.randint(20, 45) * 10000
    oe = r.randint(40, 80) * 10000
    gear_val = ncl / oe
    diag = build_solvency_balance_scale_svg(r, ncl + oe + 100000, ncl + 100000, oe, (ncl + oe + 100000) / (ncl + 100000))

    q_text = (
        f"At {biz}, the Balance Sheet reflects:\n"
        f"- Non-Current Liabilities (Mortgage Loan): {rand_fmt(ncl)}\n"
        f"- Owner's Equity: {rand_fmt(oe)}\n\n"
        f"Calculate the Debt-to-Equity (Gearing) Ratio."
    )
    correct = ratio_fmt(gear_val)
    distractors = [
        ratio_fmt(gear_val + 0.6),
        ratio_fmt(gear_val - 0.3),
        ratio_fmt(1.0, gear_val),
    ]
    expl = (
        f"Debt-to-Equity Ratio = Non-Current Liabilities : Owner's Equity = "
        f"{rand_fmt(ncl)} / {rand_fmt(oe)} = {ratio_fmt(gear_val)}."
    )
    hint = "Divide Non-Current Liabilities by Owner's Equity and express as x : 1."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 37, "37_debt_to_equity_gearing_ratio", item, "mcq", ["debt_to_equity_gearing"])


def archetype_38_positive_gearing_favourable(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    loan_rate = 9.0
    return_on_capital = 22.0
    diag = build_dupont_roe_waterfall_svg(r, 180000, 600000, 30.0, loan_rate)

    q_text = (
        f"{biz} borrows funds via a commercial mortgage at an interest rate of {pct_fmt(loan_rate)} per annum. "
        f"Using these borrowed funds to expand inventory and sales, the enterprise earns an overall return on capital "
        f"of {pct_fmt(return_on_capital)}.\n\n"
        f"What is this financial phenomenon called, and why is it considered favourable?"
    )
    correct = (
        f"Positive Gearing (Favourable Financial Leverage); the business earns a higher return ({pct_fmt(return_on_capital)}) "
        f"than the cost of borrowing ({pct_fmt(loan_rate)}), boosting the return earned on the owner's own equity."
    )
    distractors = [
        "Negative Gearing; borrowing money always harms the owner's financial return regardless of profit.",
        "Technical Insolvency; paying interest to a commercial bank violates South African accounting principles.",
        "Unfavourable Leverage; the business is losing money on every Rand borrowed from the bank.",
    ]
    expl = (
        f"Positive gearing occurs when the rate of return on capital employed ({pct_fmt(return_on_capital)}) exceeds "
        f"the borrowing cost ({pct_fmt(loan_rate)}). The surplus profit magnifies the Return on Owner's Equity."
    )
    hint = "Positive gearing occurs when the return earned on borrowed money exceeds the interest rate paid."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 38, "38_positive_gearing_favourable_leverage", item, "mcq", ["positive_gearing"])


def archetype_39_negative_gearing_unfavourable(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    loan_rate = 13.5
    return_rate = 7.0
    diag = build_dupont_roe_waterfall_svg(r, 45000, 600000, 7.5, loan_rate)

    q_text = (
        f"{biz} carries an extensive bank loan at an interest rate of {pct_fmt(loan_rate)}. "
        f"Due to poor trading conditions, the business only earns an operational return of {pct_fmt(return_rate)} on invested funds.\n\n"
        f"What is the consequence of this 'Negative Gearing' on the sole proprietor?"
    )
    correct = (
        f"Unfavourable Leverage (Negative Gearing); borrowing costs ({pct_fmt(loan_rate)}) exceed the returns generated ({pct_fmt(return_rate)}), "
        f"draining operating profits and severely depressing the return on the owner's equity."
    )
    distractors = [
        "Favourable Leverage; borrowing at high rates increases the market valuation of the business.",
        "Zero effect; interest expense is refunded by the South African Reserve Bank.",
        "Higher profitability; negative gearing guarantees tax-free earnings for the sole trader.",
    ]
    expl = (
        f"When borrowing cost ({pct_fmt(loan_rate)}) exceeds the return on assets ({pct_fmt(return_rate)}), the shortfall "
        f"must be subsidized from the owner's share of profits, reducing ROE and threatening solvency."
    )
    hint = "Negative gearing occurs when interest rates paid exceed the operational return earned on the capital."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 39, "39_negative_gearing_unfavourable_leverage", item, "mcq", ["negative_gearing"])


def archetype_40_financial_risk_borrowing(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_solvency_balance_scale_svg(r, 800000, 650000, 150000, 1.23)

    q_text = (
        f"{biz} has a debt-to-equity ratio of 1,8 : 1 (highly geared, relying heavily on loans).\n\n"
        f"What primary financial risk does this capital structure pose to the sole proprietorship during an economic recession?"
    )
    correct = (
        "High fixed interest and capital repayment commitments must be paid regardless of whether sales drop; "
        "if trading revenue falls, the business may be unable to service debt, leading to repossession and bankruptcy."
    )
    distractors = [
        "The commercial bank will seize the business's trade inventory and distribute it free of charge to competitors.",
        "The sole proprietor is legally required to convert the business into a public company within 30 days.",
        "The South African Revenue Service will double the Value Added Tax rate charged to customers.",
    ]
    expl = (
        "High gearing creates heavy fixed debt servicing commitments. In recessions when sales contract, fixed interest "
        "and loan installments cannot be reduced, rapidly driving highly geared businesses into liquidation."
    )
    hint = "Debt requires mandatory interest and principal repayments even when sales drop during recessions."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 40, "40_financial_risk_borrowing_to_expand", item, "mcq", ["gearing_financial_risk"])


# ============================================================================
# ARCHETYPES 41–50: COMPREHENSIVE INTERPRETATION, TRENDS & ACTIONS
# ============================================================================

def archetype_41_horizontal_analysis_trends(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales_y1 = 800000
    sales_y2 = 1000000
    sales_pct_inc = ((sales_y2 - sales_y1) / sales_y1) * 100
    diag = build_financial_ratios_dashboard_svg(r, 42.0, 18.0, 2.1, 1.2, 2.8, 26.0)

    q_text = (
        f"In performing Horizontal Analysis across two consecutive financial years for {biz}:\n"
        f"- Sales 2023: {rand_fmt(sales_y1)}\n"
        f"- Sales 2024: {rand_fmt(sales_y2)}\n\n"
        f"Calculate the percentage increase in Sales from 2023 to 2024."
    )
    correct = pct_fmt(sales_pct_inc)
    distractors = [
        pct_fmt(sales_pct_inc - 5.0),
        pct_fmt(sales_pct_inc + 10.0),
        pct_fmt((sales_y1 / sales_y2) * 100),
    ]
    expl = (
        f"Horizontal Analysis Percentage Change = ((Year 2 - Year 1) / Year 1) * 100 = "
        f"(({rand_fmt(sales_y2)} - {rand_fmt(sales_y1)}) / {rand_fmt(sales_y1)}) * 100 = "
        f"({rand_fmt(sales_y2 - sales_y1)} / {rand_fmt(sales_y1)}) * 100 = {pct_fmt(sales_pct_inc)}."
    )
    hint = "Subtract the base year from the current year, divide by the base year, and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 41, "41_horizontal_analysis_trend_percentages", item, "mcq", ["horizontal_analysis"])


def archetype_42_vertical_analysis_common_size(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    turnover = r.randint(80, 120) * 10000
    rent_exp = int(turnover * 0.08)
    diag = build_financial_ratios_dashboard_svg(r, 40.0, 16.0, 2.0, 1.1, 2.5, 22.0)

    q_text = (
        f"In Vertical Analysis (common-size financial statements) of {biz}:\n"
        f"- Turnover (Sales): {rand_fmt(turnover)} (100%)\n"
        f"- Rent Expense: {rand_fmt(rent_exp)}\n\n"
        f"Calculate Rent Expense expressed as a common-size percentage of Turnover."
    )
    correct = "8,0%"
    distractors = [
        "12,5%",
        "15,0%",
        "5,0%",
    ]
    expl = (
        f"Vertical Analysis expresses each Income Statement item as a percentage of Turnover: "
        f"({rand_fmt(rent_exp)} / {rand_fmt(turnover)}) * 100 = 8,0%."
    )
    hint = "Divide the specific expense by total Turnover and multiply by 100."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 42, "42_vertical_analysis_common_size_percentages", item, "mcq", ["vertical_analysis"])


def archetype_43_declining_profit_rising_sales(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_financial_ratios_dashboard_svg(r, 34.0, 7.5, 1.6, 0.7, 1.8, 9.5)

    q_text = (
        f"At {biz}, annual Sales increased by 25%, but Net Profit simultaneously dropped by 18%.\n\n"
        f"Which dual accounting factors explain this profit erosion despite strong sales volume growth?"
    )
    correct = (
        "Cost of Sales grew faster than sales (margin compression due to unrecovered supplier cost hikes) "
        "and operating overheads (e.g. delivery fuel, overtime wages, utilities) escalated out of control."
    )
    distractors = [
        "The business paid too many settlement discounts to trade debtors who paid within 30 days.",
        "The sole proprietor invested excess personal capital into the commercial bank account.",
        "The commercial bank lowered the prime lending rate on the enterprise's mortgage.",
    ]
    expl = (
        "Sales growth does not guarantee profit growth. If supplier costs rise without corresponding price adjustments "
        "(shrinking gross margin) or if overhead expenses balloon, net profits will decline even as sales expand."
    )
    hint = "Profit drops when cost of sales grows faster than revenue and overhead expenses spiral."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 43, "43_declining_net_profit_despite_rising_sales", item, "mcq", ["profit_erosion_diagnostic"])


def archetype_44_cash_flow_vs_profit_paradox(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_prof = r.randint(20, 40) * 10000
    diag = build_liquidity_ratios_comparison_svg(r, 450000, 350000, 200000, 1.3, 0.7)

    q_text = (
        f"{biz} earned an impressive Net Profit of {rand_fmt(net_prof)} for the year, yet the business has a "
        f"bank overdraft of {rand_fmt(120000)} and is struggling to pay weekly wages on time.\n\n"
        f"How can a highly profitable business experience an acute cash shortage (the 'Cash vs Profit Paradox')?"
    )
    correct = (
        "Profit is calculated on an accrual basis (including uncollected credit sales and credit purchases), "
        "whereas cash was tied up in slow-moving inventory, large uncollected debtor balances, or spent on cash fixed asset purchases."
    )
    distractors = [
        "Commercial banks automatically confiscate 100% of the profits earned by private sole traders.",
        "Profits shown on the Income Statement are purely fictional figures created for marketing brochures.",
        "The South African Revenue Service requires businesses to burn half their cash takings at year-end.",
    ]
    expl = (
        "Profit does not equal cash. A business can report R300 000 net profit, but if that profit is sitting in uncollected "
        "debtors, unsold warehouse inventory, or was spent buying machinery for cash, the bank account can be heavily overdrawn."
    )
    hint = "Profit is recognized on accrual, while cash can be tied up in debtors, stock, or capital equipment."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 44, "44_cash_flow_vs_profit_paradox", item, "mcq", ["cash_vs_profit_paradox"])


def archetype_45_credit_terms_mismatch(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 400000, 250000, 150000, 1.6, 1.0)

    q_text = (
        f"{biz} grants trade customers 60 days to settle their debtor accounts, but the business's suppliers "
        f"demand payment strictly within 30 days.\n\n"
        f"What serious working capital imbalance does this credit terms mismatch produce?"
    )
    correct = (
        "A chronic liquidity gap; the business must pay suppliers 30 days before receiving cash from its customers, "
        "forcing the enterprise to fund the 30-day deficit via bank overdrafts or emergency debt."
    )
    distractors = [
        "A huge cash surplus that causes commercial bank interest rates to drop to zero.",
        "An immediate increase in the enterprise's annual tax depreciation allowance.",
        "The automatic cancellation of all trade supplier debts under South African contract law.",
    ]
    expl = (
        "When debtor terms (60 days) exceed creditor terms (30 days), there is a 30-day working capital gap. The business "
        "must pay suppliers long before customer cash arrives, straining liquidity."
    )
    hint = "Paying suppliers in 30 days while collecting from debtors in 60 days creates a 30-day cash funding deficit."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 45, "45_credit_terms_mismatch_debtors_creditors", item, "mcq", ["credit_terms_mismatch"])


def archetype_46_inventory_holding_risks(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 500000, 200000, 350000, 2.5, 0.75)

    q_text = (
        f"At {biz}, inventory accounts for 70% of total Current Assets.\n\n"
        f"What specific financial and operational risks arise from holding excessive levels of trading stock?"
    )
    correct = (
        "Working capital is tied up in non-liquid inventory, storage and insurance costs escalate, and the risk of "
        "damage, pilferage, deterioration, and obsolescence rises substantially."
    )
    distractors = [
        "The business is forced to close its bank accounts and operate entirely in cash.",
        "Trade creditors will refuse to accept payments made via electronic funds transfer.",
        "The sole proprietor is legally barred from taking annual personal leave.",
    ]
    expl = (
        "Holding excessive inventory ties up cash, incurs warehousing and insurance expenses, and exposes the business "
        "to stock losses from physical damage, theft, and goods becoming obsolete or out of fashion."
    )
    hint = "Excess inventory locks up cash, increases holding costs, and carries spoilage/obsolescence risks."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 46, "46_evaluating_inventory_holding_risks", item, "mcq", ["inventory_holding_risks"])


def archetype_47_advisory_report_sole_trader(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    diag = build_financial_ratios_dashboard_svg(r, 35.0, 9.0, 1.4, 0.6, 1.8, 12.0)

    q_text = (
        f"An accountant compiles an advisory report for {owner}, the sole proprietor of {biz}:\n"
        f"- Mark-up achieved: 35% (budgeted policy: 50%)\n"
        f"- Current Ratio: 1,4 : 1  |  Acid Test Ratio: 0,6 : 1\n"
        f"- Solvency Ratio: 1,8 : 1  |  ROE: 12%\n\n"
        f"Which strategic recommendation should the accountant prioritize?"
    )
    correct = (
        "Enforce strict controls over discounts and stock shrinkage to bring mark-up closer to 50%, "
        "and accelerate debtor collections to strengthen the Acid Test Ratio to the 1 : 1 norm."
    )
    distractors = [
        "Double the owner's personal cash drawings and cease paying monthly trade creditors.",
        "Apply for a massive 20-year mortgage loan to purchase luxury imported office furniture.",
        "Dismiss all sales staff and stop advertising products in the local community.",
    ]
    expl = (
        "The diagnostic reveals markup slippage (35% vs 50% policy) and weak quick liquidity (0.6 : 1 vs 1 : 1 norm). "
        "Restoring pricing discipline and accelerating collections directly solves the root weaknesses."
    )
    hint = "Prioritize fixing the markup slippage and improving the weak quick liquidity ratio."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 47, "47_advisory_report_sole_trader_management", item, "mcq", ["advisory_report_management"])


def archetype_48_bank_loan_review(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_financial_ratios_dashboard_svg(r, 42.0, 16.0, 2.2, 1.3, 3.1, 24.0)

    q_text = (
        f"{biz} applies to a commercial bank for a {rand_fmt(500000)} business expansion loan. The bank inspects:\n"
        f"- Solvency Ratio: 3,1 : 1\n"
        f"- Current Ratio: 2,2 : 1  |  Acid Test Ratio: 1,3 : 1\n"
        f"- Debt-to-Equity Ratio: 0,3 : 1  |  ROE: 24%\n\n"
        f"How will the commercial bank loan credit committee evaluate this application?"
    )
    correct = (
        "Approved; the business demonstrates outstanding solvency (3,1 : 1), strong liquidity (CR 2,2 : 1, ATR 1,3 : 1), "
        "low existing debt risk (0,3 : 1 gearing), and healthy profitability to service loan repayments."
    )
    distractors = [
        "Rejected; banks only lend money to businesses that have a Current Ratio below 0,5 : 1.",
        "Rejected; earning an ROE of 24% violates commercial bank credit regulations in South Africa.",
        "Approved only if the sole proprietor agrees to sign over 100% of business profits to the bank teller.",
    ]
    expl = (
        "The business exhibits exemplary financial health: robust asset security (Solvency 3.1 : 1), reliable short-term "
        "liquidity (Acid Test 1.3 : 1), very low existing debt gearing (0.3 : 1), and strong cash generation."
    )
    hint = "Strong solvency, robust liquidity, low gearing, and high profitability ensure bank loan approval."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 48, "48_commercial_bank_loan_application_review", item, "mcq", ["bank_loan_credit_review"])


def archetype_49_overtrading_expansion_risk(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_liquidity_ratios_comparison_svg(r, 320000, 360000, 240000, 0.88, 0.22)

    q_text = (
        f"In financial analysis, 'Overtrading' occurs when a sole trader expands sales rapidly without sufficient long-term capital.\n\n"
        f"What are the classic financial symptoms of overtrading evident in {biz}'s financial statements?"
    )
    correct = (
        "Rapidly increasing sales revenue accompanied by depleted cash, ballooning trade creditors, an exhausted "
        "bank overdraft limit, and sharply deteriorating Current and Acid Test ratios."
    )
    distractors = [
        "Sales revenue dropping to zero while cash balances accumulate in high-interest bank accounts.",
        "The sole proprietor refusing to accept credit cards from retail customers.",
        "A sudden legal conversion of all current liabilities into permanent government grants.",
    ]
    expl = (
        "Overtrading is expanding beyond financial capacity. Higher sales require more inventory and more credit to debtors; "
        "without new equity capital, the business relies on suppliers and overdrafts until liquidity collapses."
    )
    hint = "Overtrading exhibits booming sales alongside depleted cash, maxed-out overdrafts, and collapsing liquidity."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 49, "49_overtrading_rapid_expansion_risk", item, "mcq", ["overtrading_expansion_risk"])


def archetype_50_master_financial_analysis_case(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sales = 1200000
    cos = 750000
    gp = sales - cos
    opex = 270000
    np_val = gp - opex
    ca = 360000
    stock = 180000
    cl = 180000
    ta = 1200000
    tl = 400000
    avg_oe = 800000

    gp_pct = (gp / sales) * 100
    np_pct = (np_val / sales) * 100
    cr = ca / cl
    atr = (ca - stock) / cl
    solv = ta / tl
    roe = (np_val / avg_oe) * 100
    diag = build_financial_ratios_dashboard_svg(r, gp_pct, np_pct, cr, atr, solv, roe)

    q_text = (
        f"Comprehensive Annual Financial Scorecard for {biz}:\n"
        f"- Turnover: {rand_fmt(sales)}  |  Cost of Sales: {rand_fmt(cos)}  |  Gross Profit: {rand_fmt(gp)}\n"
        f"- Operating Expenses: {rand_fmt(opex)}  |  Net Profit: {rand_fmt(np_val)}\n"
        f"- Current Assets: {rand_fmt(ca)} (including Inventory {rand_fmt(stock)})\n"
        f"- Current Liabilities: {rand_fmt(cl)}  |  Total Assets: {rand_fmt(ta)}  |  Total Liabilities: {rand_fmt(tl)}\n"
        f"- Average Owner's Equity: {rand_fmt(avg_oe)}\n\n"
        f"Which set correctly reflects the complete scorecard of key financial indicators for {biz}?"
    )
    correct = (
        f"Gross Margin: {pct_fmt(gp_pct)}  |  Net Margin: {pct_fmt(np_pct)}  |  "
        f"Current Ratio: {ratio_fmt(cr)}  |  Acid Test: {ratio_fmt(atr)}  |  "
        f"Solvency: {ratio_fmt(solv)}  |  ROE: {pct_fmt(roe)}."
    )
    distractors = [
        f"Gross Margin: 50,0%  |  Net Margin: 25,0%  |  Current Ratio: 1,0 : 1  |  Acid Test: 0,5 : 1  |  Solvency: 1,5 : 1  |  ROE: 10,0%.",
        f"Gross Margin: 25,0%  |  Net Margin: 10,0%  |  Current Ratio: 3,0 : 1  |  Acid Test: 2,0 : 1  |  Solvency: 4,0 : 1  |  ROE: 15,0%.",
        f"Gross Margin: {pct_fmt(gp_pct)}  |  Net Margin: {pct_fmt(np_pct)}  |  Current Ratio: 1,5 : 1  |  Acid Test: 0,8 : 1  |  Solvency: 2,0 : 1  |  ROE: 35,0%.",
    ]
    expl = (
        f"Calculations:\n"
        f"1. Gross Margin = ({rand_fmt(gp)} / {rand_fmt(sales)}) * 100 = {pct_fmt(gp_pct)}.\n"
        f"2. Net Margin = ({rand_fmt(np_val)} / {rand_fmt(sales)}) * 100 = {pct_fmt(np_pct)}.\n"
        f"3. Current Ratio = {rand_fmt(ca)} / {rand_fmt(cl)} = {ratio_fmt(cr)}.\n"
        f"4. Acid Test = ({rand_fmt(ca)} - {rand_fmt(stock)}) / {rand_fmt(cl)} = {ratio_fmt(atr)}.\n"
        f"5. Solvency = {rand_fmt(ta)} / {rand_fmt(tl)} = {ratio_fmt(solv)}.\n"
        f"6. ROE = ({rand_fmt(np_val)} / {rand_fmt(avg_oe)}) * 100 = {pct_fmt(roe)}."
    )
    hint = "Calculate Gross Margin, Net Margin, Current Ratio, Acid Test, Solvency, and ROE."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 50, "50_comprehensive_financial_analysis_master_case", item, "mcq", ["master_financial_analysis"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 26–50
# ============================================================================

BUILDERS_26_50: Dict[str, Any] = {
    "26_solvent_business_liquidation_crisis": archetype_26_solvent_liquidity_crisis,
    "27_liquid_business_long_term_insolvency": archetype_27_liquid_insolvent_business,
    "28_long_term_loans_impact_on_solvency": archetype_28_long_term_loans_solvency,
    "29_depreciation_revaluations_solvency_impact": archetype_29_depreciation_revaluations_solvency,
    "30_restoring_solvency_remedial_measures": archetype_30_restoring_solvency_measures,
    "31_return_on_owners_equity_formula": archetype_31_roe_formula,
    "32_average_owners_equity_calculation": archetype_32_average_owners_equity,
    "33_roe_vs_alternative_investments": archetype_33_roe_vs_alternative_investments,
    "34_evaluating_owner_satisfaction_with_roe": archetype_34_evaluating_owner_satisfaction,
    "35_drawings_impact_on_roe": archetype_35_drawings_impact_on_roe,
    "36_additional_capital_contributions_roe": archetype_36_additional_capital_roe,
    "37_debt_to_equity_gearing_ratio": archetype_37_debt_to_equity_gearing,
    "38_positive_gearing_favourable_leverage": archetype_38_positive_gearing_favourable,
    "39_negative_gearing_unfavourable_leverage": archetype_39_negative_gearing_unfavourable,
    "40_financial_risk_borrowing_to_expand": archetype_40_financial_risk_borrowing,
    "41_horizontal_analysis_trend_percentages": archetype_41_horizontal_analysis_trends,
    "42_vertical_analysis_common_size_percentages": archetype_42_vertical_analysis_common_size,
    "43_declining_net_profit_despite_rising_sales": archetype_43_declining_profit_rising_sales,
    "44_cash_flow_vs_profit_paradox": archetype_44_cash_flow_vs_profit_paradox,
    "45_credit_terms_mismatch_debtors_creditors": archetype_45_credit_terms_mismatch,
    "46_evaluating_inventory_holding_risks": archetype_46_inventory_holding_risks,
    "47_advisory_report_sole_trader_management": archetype_47_advisory_report_sole_trader,
    "48_commercial_bank_loan_application_review": archetype_48_bank_loan_review,
    "49_overtrading_rapid_expansion_risk": archetype_49_overtrading_expansion_risk,
    "50_comprehensive_financial_analysis_master_case": archetype_50_master_financial_analysis_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

"""Grade 12 Accounting: Budgets — Archetypes 01 to 25.

Covers:
- 01–03: Budgeting Principles & Distinctions (Planning, Cash Budget vs Projected Income Statement, Non-Cash exclusions).
- 04–12: Sales Forecasting & Debtors' Collection Schedule (Cash vs credit split, time-lag collections, discounts, bad debts).
- 13–21: Purchases Policies & Creditors' Payment Schedule (Mark-up, fixed base stock, credit purchases, discounts).
- 22–25: Other Operating Receipts (Rent escalation, fixed deposit interest, capital maturities, sundry receipts).

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 3/01. Budgets.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .budgets_common import (
    COMPANIES,
    MONTHS_TRIPLETS,
    build_cash_budget_waterfall_svg,
    build_debtors_collection_schedule_svg,
    build_projected_bank_trajectory_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 01–03: BUDGETING PRINCIPLES & DISTINCTIONS
# =====================================================================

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
    """01: Core functions of budgeting: Planning, Control, Coordination, Performance Evaluation."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The board of directors of **{company}** in {city} is preparing the annual budget for the upcoming "
        f"financial year. Which statement best synthesizes the primary managerial functions of budgeting?"
    )

    options = [
        "Budgeting forces management to plan future cash flows, coordinates departmental activities towards corporate objectives, and establishes quantitative benchmarks for internal control and performance evaluation.",
        "Budgeting eliminates the need for external financial auditing and guarantees corporate profitability.",
        "Budgeting is primarily an administrative formality required by SARS for filing company income tax returns.",
        "Budgeting replaces standard double-entry bookkeeping and General Ledger T-accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Core Functions of Budgeting:**\n"
        f"1. **Planning:** Quantifies future strategic goals and operational roadmaps.\n"
        f"2. **Coordination:** Integrates procurement, sales, human resources, and finance so all departments work coherently.\n"
        f"3. **Control & Evaluation:** Provides measurable financial benchmarks against which actual performance is monitored, "
        f"identifying adverse variances for corrective intervention."
    )

    hints = make_hints(
        "Budgeting looks forward: planning, coordinating, controlling, and evaluating.",
        "Budgets set benchmarks to control actual spending.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("01_budget_purpose_and_management_roles", q_text, options, ans_idx, worked, hints, diag)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Distinction between Cash Budget vs Projected Income Statement."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The financial accountant of **{company}** is preparing both a **Cash Budget** and a "
        f"**Projected Income Statement** for the upcoming quarter.\n\n"
        f"What is the fundamental accounting distinction between these two planning instruments?"
    )

    options = [
        "The Cash Budget forecasts actual cash inflows and outflows on a cash basis to manage liquidity, whereas the Projected Income Statement forecasts operating profit on an accrual basis, including non-cash revenues and expenses.",
        "The Cash Budget includes non-cash depreciation, while the Projected Income Statement excludes it.",
        "The Cash Budget reports historical transactions, whereas the Projected Income Statement reports future forecasts.",
        "The Projected Income Statement includes capital loan repayments and proceeds from new share issues.",
    ]
    ans_idx = 0

    worked = (
        f"**Cash Budget vs Projected Income Statement:**\n"
        f"• **Cash Budget:** Measures timing of actual cash inflows (Receipts) and cash outflows (Payments). Focuses on **solvency and liquidity**.\n"
        f"• **Projected Income Statement:** Applies the **accrual concept** (revenue earned minus expenses incurred) to forecast **profitability**.\n"
        f"• Items like depreciation and bad debts affect profit but involve zero cash flow."
    )

    hints = make_hints(
        "Cash Budget = physical cash received and paid.",
        "Projected Income Statement = revenues and expenses on the accrual basis.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("02_cash_budget_vs_projected_income_statement", q_text, options, ans_idx, worked, hints, diag)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Identifying non-cash items excluded from Cash Budget."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The trainee bookkeeper of **{company}** included the following items in the draft Cash Budget:\n"
        f"1. Depreciation on delivery vehicles\n"
        f"2. Anticipated bad debts written off\n"
        f"3. Increase in Provision for Bad Debts\n"
        f"4. Payment to trade creditors\n"
        f"5. Cash purchase of new equipment\n\n"
        f"Which of these items must be **strictly excluded** from the Cash Budget because they do not involve physical cash movement?"
    )

    options = [
        "Items 1, 2, and 3 only (Depreciation, Bad debts, and Provision for bad debts are non-cash accounting adjustments).",
        "Items 4 and 5 only (Payments to creditors and equipment purchases).",
        "Item 1 only (Depreciation is the only non-cash item).",
        "All five items must be excluded under the cash basis convention.",
    ]
    ans_idx = 0

    worked = (
        f"**Non-Cash Items Exclusion Invariant:**\n"
        f"• **Depreciation:** An allocation of past capital cost; zero cash leaves the bank.\n"
        f"• **Bad debts written off:** Uncollectible credit sales; no cash inflow or outflow occurs when writing them off.\n"
        f"• **Provision for Bad Debts adjustment:** An estimated book reserve.\n"
        f"• Consequently, **Items 1, 2, and 3** must be excluded from the Cash Budget. They appear solely in the Projected Income Statement."
    )

    hints = make_hints(
        "Does writing a cheque or processing an EFT occur when an asset depreciates or a debt goes bad?",
        "Non-cash expenses are excluded from the Cash Budget.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("03_non_cash_items_exclusion_rule", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 04–12: SALES FORECASTING & DEBTORS' COLLECTION SCHEDULE
# =====================================================================

def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Forecasting sales revenue: Cash sales vs Credit sales split."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    month = r.choice(["July", "August", "September", "October"])

    total_sales = r.randint(8, 16) * 100000
    credit_pct = r.choice([30, 40, 50, 60])
    cash_pct = 100 - credit_pct

    cash_sales = int(round(total_sales * (cash_pct / 100.0)))
    credit_sales = total_sales - cash_sales

    q_text = (
        f"**{company}** projects total sales of **{rand_fmt(total_sales)}** for {month} 2026. "
        f"Past sales patterns show that **{cash_pct}% of sales are for cash**, with the remaining **{credit_pct}% on credit**.\n\n"
        f"Calculate the **Cash Sales** figure to be entered under Cash Receipts for {month}, and the **Credit Sales** "
        f"to be transferred to the Debtors' Collection Schedule."
    )

    options = [
        f"Cash Sales: {rand_fmt(cash_sales)} | Credit Sales: {rand_fmt(credit_sales)}",
        f"Cash Sales: {rand_fmt(credit_sales)} | Credit Sales: {rand_fmt(cash_sales)}",
        f"Cash Sales: {rand_fmt(total_sales)} | Credit Sales: R0",
        f"Cash Sales: {rand_fmt(cash_sales)} | Credit Sales: {rand_fmt(total_sales)}",
    ]
    ans_idx = 0

    worked = (
        f"**Sales Split Calculation:**\n"
        f"• Total Projected Sales = {rand_fmt(total_sales)}\n"
        f"• **Cash Sales ({cash_pct}%):** {rand_fmt(total_sales)} × {cash_pct}% = **{rand_fmt(cash_sales)}** (banked in {month}).\n"
        f"• **Credit Sales ({credit_pct}%):** {rand_fmt(total_sales)} × {credit_pct}% = **{rand_fmt(credit_sales)}** (collected in future months according to debtor pattern)."
    )

    hints = make_hints(
        "Cash sales = Total sales × Cash %.",
        "Credit sales = Total sales × Credit %.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, receipts=cash_sales + 500000)
    return finish("04_sales_split_cash_vs_credit", q_text, options, ans_idx, worked, hints, diag)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Analyzing historical collection patterns."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"An analysis of credit customer payment trends for **{company}** reveals:\n"
        f"• 40% settle within the month of sale, earning a 5% prompt settlement discount.\n"
        f"• 35% settle in the month following the sale (30 days).\n"
        f"• 20% settle in the second month following the sale (60 days).\n"
        f"• The remaining 5% of debts are uncollectible and written off as bad debts.\n\n"
        f"What percentage of credit sales generates actual cash collections for the business across the entire cycle?"
    )

    # 40% * 0.95 = 38%
    # 35% = 35%
    # 20% = 20%
    # Total collected = 38 + 35 + 20 = 93%
    total_cash_pct = 40.0 * 0.95 + 35.0 + 20.0

    options = [
        f"{pct_fmt(total_cash_pct)} (93,0% of original credit sales converted to cash; 2,0% sacrificed in discounts, 5,0% lost to bad debts).",
        "100,0% (All credit sales are fully recovered eventually).",
        "95,0% (Only the 5% bad debts reduce cash receipts).",
        "40,0% (Only the prompt settlement cohort is banked).",
    ]
    ans_idx = 0

    worked = (
        f"**Collection Percentage Analysis:**\n"
        f"1. Month of sale: 40% × 95% (after 5% discount) = **38,0% cash**.\n"
        f"2. Month 1 (30 days): **35,0% cash**.\n"
        f"3. Month 2 (60 days): **20,0% cash**.\n"
        f"4. **Total Cash Realized** = 38,0% + 35,0% + 20,0% = **{pct_fmt(total_cash_pct)}**.\n"
        f"5. The remaining 7,0% comprises 2,0% discounts allowed and 5,0% bad debts."
    )

    hints = make_hints(
        "Subtract the 5% discount from the 40% prompt cohort: 40% × 0.95 = 38%.",
        "Sum 38% + 35% + 20%.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company, m1_pct=38.0, m2_pct=35.0, m3_pct=20.0, bad_pct=7.0)
    return finish("05_debtors_collection_pattern_analysis", q_text, options, ans_idx, worked, hints, diag)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Current month collection calculation factoring in early settlement discount."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    month = "July"

    credit_sales = r.randint(4, 9) * 100000
    prompt_pct = 40
    disc_rate = 5

    gross_collected = int(round(credit_sales * (prompt_pct / 100.0)))
    discount_allowed = int(round(gross_collected * (disc_rate / 100.0)))
    net_cash = gross_collected - discount_allowed

    q_text = (
        f"In {month} 2026, **{company}** projects credit sales of **{rand_fmt(credit_sales)}**. "
        f"According to policy, **{prompt_pct}%** of debtors pay in the month of sale to claim a **{disc_rate}% "
        f"prompt settlement discount**.\n\n"
        f"Calculate the **actual cash collected from this cohort in {month}** to be recorded in the Cash Budget."
    )

    correct_str = rand_fmt(net_cash)
    dist_1 = rand_fmt(gross_collected)
    dist_2 = rand_fmt(discount_allowed)
    dist_3 = rand_fmt(credit_sales - discount_allowed)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Prompt Collection Calculation:**\n"
        f"• Credit sales for {month}: {rand_fmt(credit_sales)}\n"
        f"• Gross debtors paying in {month} ({prompt_pct}%): {rand_fmt(credit_sales)} × {prompt_pct}% = {rand_fmt(gross_collected)}\n"
        f"• Less: Prompt settlement discount ({disc_rate}%): {rand_fmt(gross_collected)} × {disc_rate}% = ({rand_fmt(discount_allowed)})\n"
        f"• **Actual Cash Received** = {rand_fmt(gross_collected)} - {rand_fmt(discount_allowed)} = **{correct_str}**.\n\n"
        f"*(Shortcut: {rand_fmt(credit_sales)} × 40% × 95% = {correct_str}).* "
    )

    hints = make_hints(
        "Calculate 40% of credit sales, then deduct the 5% discount.",
        "Evaluate Cash collected carefully and verify the Rand or percentage value.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("06_debtors_current_month_prompt_discount", q_text, options, ans_idx, worked, hints, diag)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Calculating 30 days / 1 month lag collections from prior month's credit sales."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    july_credit_sales = r.randint(5, 10) * 100000
    lag_pct = 35
    august_collection = int(round(july_credit_sales * (lag_pct / 100.0)))

    q_text = (
        f"Credit sales for **July** for **{company}** were **{rand_fmt(july_credit_sales)}**. "
        f"Historical trends indicate that **{lag_pct}%** of credit customers pay in the month following the sale (30 days), "
        f"with zero discount granted.\n\n"
        f"How much cash will be collected in **August** from July credit sales?"
    )

    correct_str = rand_fmt(august_collection)
    dist_1 = rand_fmt(int(round(july_credit_sales * 0.40)))
    dist_2 = rand_fmt(july_credit_sales)
    dist_3 = rand_fmt(int(round(july_credit_sales * 0.20)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**30 Days Lag Collection:**\n"
        f"• July credit sales = {rand_fmt(july_credit_sales)}\n"
        f"• Expected collection in August (30 days) = {lag_pct}%\n"
        f"• **Cash Collected in August** = {rand_fmt(july_credit_sales)} × {lag_pct}% = **{correct_str}**."
    )

    hints = make_hints(
        "Multiply July credit sales by 35%.",
        "Debts paid in the following month do not receive early settlement discounts.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("07_debtors_30_days_lag_collection", q_text, options, ans_idx, worked, hints, diag)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Calculating 60 days / 2 month lag collections from two months prior credit sales."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    june_credit_sales = r.randint(4, 9) * 100000
    lag_pct = 20
    august_collection = int(round(june_credit_sales * (lag_pct / 100.0)))

    q_text = (
        f"In compiling the Cash Budget for **August 2026**, the accountant of **{company}** refers to "
        f"**June credit sales of {rand_fmt(june_credit_sales)}**. "
        f"Credit policy analysis reflects that **{lag_pct}%** of debtors settle in the second month following the sale (60 days).\n\n"
        f"What amount from June sales is budgeted to be collected in **August**?"
    )

    correct_str = rand_fmt(august_collection)
    dist_1 = rand_fmt(int(round(june_credit_sales * 0.35)))
    dist_2 = rand_fmt(int(round(june_credit_sales * 0.40)))
    dist_3 = rand_fmt(june_credit_sales)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**60 Days Lag Collection:**\n"
        f"• Sales origin: June credit sales = {rand_fmt(june_credit_sales)}\n"
        f"• Time lag: 2 months (June sales collected in August) = {lag_pct}%\n"
        f"• **Cash Collected in August** = {rand_fmt(june_credit_sales)} × {lag_pct}% = **{correct_str}**."
    )

    hints = make_hints(
        "60 days lag means sales from two months prior (June collected in August).",
        "Multiply June credit sales by 20%.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("08_debtors_60_days_lag_collection", q_text, options, ans_idx, worked, hints, diag)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Estimating bad debts written off at the end of collection cycle."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    credit_sales = r.randint(5, 12) * 100000
    bad_pct = 5
    bad_debt_loss = int(round(credit_sales * (bad_pct / 100.0)))

    q_text = (
        f"**{company}** wrote off **{bad_pct}%** of credit sales as irrecoverable bad debts after 60 days. "
        f"Credit sales for the quarter totalled **{rand_fmt(credit_sales)}**.\n\n"
        f"What is the projected bad debts expense for the Projected Income Statement, and what amount appears "
        f"in the Cash Budget for bad debts?"
    )

    options = [
        f"Projected Income Statement: {rand_fmt(bad_debt_loss)} (Operating Expense) | Cash Budget: R0 (Non-cash item excluded entirely).",
        f"Projected Income Statement: R0 | Cash Budget: {rand_bracket_fmt(bad_debt_loss)} (Cash Payment).",
        f"Projected Income Statement: {rand_fmt(bad_debt_loss)} | Cash Budget: {rand_bracket_fmt(bad_debt_loss)}.",
        f"Projected Income Statement: R0 | Cash Budget: R0.",
    ]
    ans_idx = 0

    worked = (
        f"**Bad Debts Dual Treatment:**\n"
        f"1. **Projected Income Statement:** Bad debts = {rand_fmt(credit_sales)} × {bad_pct}% = **{rand_fmt(bad_debt_loss)}**. "
        f"Included as an operating expense on the accrual basis.\n"
        f"2. **Cash Budget:** Bad debts represent cash that was **never received**. Writing off a bad debt involves no cash outflow. "
        f"Therefore, it is **R0** in the Cash Budget."
    )

    hints = make_hints(
        "Does writing off a bad debt involve writing a cheque?",
        "Bad debts appear in the Income Statement, but are R0 in the Cash Budget.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("09_debtors_bad_debts_writeoff_budget", q_text, options, ans_idx, worked, hints, diag)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Compiling a single month's total collections from multiple previous sales cohorts."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    # Sales: June, July, August
    cs_june = 500000
    cs_july = 600000
    cs_august = 700000

    # Pattern: 40% current (5% disc = 38% net), 35% 30d, 20% 60d
    from_august = int(round(cs_august * 0.40 * 0.95))  # 700000 * 0.38 = 266 000
    from_july = int(round(cs_july * 0.35))             # 600000 * 0.35 = 210 000
    from_june = int(round(cs_june * 0.20))             # 500000 * 0.20 = 100 000

    total_august_cash = from_august + from_july + from_june  # 576 000

    q_text = (
        f"**{company}** projects the following credit sales:\n"
        f"• June: {rand_fmt(cs_june)}\n"
        f"• July: {rand_fmt(cs_july)}\n"
        f"• August: {rand_fmt(cs_august)}\n\n"
        f"Debtors collection pattern:\n"
        f"• 40% in month of sale subject to a 5% discount\n"
        f"• 35% in the month following the sale (30 days)\n"
        f"• 20% in the second month following the sale (60 days)\n\n"
        f"Calculate the **total cash expected to be collected from debtors in August**."
    )

    correct_str = rand_fmt(total_august_cash)
    dist_1 = rand_fmt(int(round(cs_august * 0.40)) + from_july + from_june)
    dist_2 = rand_fmt(int(round(cs_august * 0.38)))
    dist_3 = rand_fmt(from_july + from_june)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**August Total Collections Calculation:**\n"
        f"1. From August sales ({rand_fmt(cs_august)}): 40% × 95% = **{rand_fmt(from_august)}**\n"
        f"2. From July sales ({rand_fmt(cs_july)}): 35% = **{rand_fmt(from_july)}**\n"
        f"3. From June sales ({rand_fmt(cs_june)}): 20% = **{rand_fmt(from_june)}**\n"
        f"4. **Total Collections in August** = {rand_fmt(from_august)} + {rand_fmt(from_july)} + {rand_fmt(from_june)} = **{correct_str}**."
    )

    hints = make_hints(
        "Calculate collections from all 3 months that arrive in August.",
        "August cohort (38%) + July cohort (35%) + June cohort (20%).",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("10_debtors_collection_schedule_full_month", q_text, options, ans_idx, worked, hints, diag)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Reconstructing a 3-month Debtors' Collection Schedule across time lags."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"In preparing the three-month Debtors' Collection Schedule for **{company}** for July, August, and September, "
        f"which prior months' credit sales are strictly required to compute collections for **July**?"
    )

    options = [
        "May credit sales (for the 60-day lag cohort) and June credit sales (for the 30-day lag cohort), in addition to July credit sales.",
        "July credit sales only, as past sales have zero influence on current budgeting.",
        "December credit sales from the previous financial year.",
        "Budgeted sales for October and November of the following period.",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Schedule Requirements for July:**\n"
        f"1. Current month cohort: July sales (collected in July).\n"
        f"2. 30 days prior cohort: **June sales** (collected in July).\n"
        f"3. 60 days prior cohort: **May sales** (collected in July).\n"
        f"4. Therefore, actual/estimated sales for **May and June** are essential prerequisites."
    )

    hints = make_hints(
        "Look at the time lag: debtors pay up to 60 days after the sale.",
        "To know July cash, you need sales from May (60d) and June (30d).",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("11_multi_month_debtors_collection_matrix", q_text, options, ans_idx, worked, hints, diag)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Deducing missing credit sales or collection percentages from schedule figures."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    credit_sales = r.randint(4, 8) * 100000
    prompt_pct = 40
    disc = 5
    collected = int(round(credit_sales * 0.40 * 0.95))

    q_text = (
        f"In the Debtors' Collection Schedule of **{company}**, cash collected from current month credit sales "
        f"is entered as **{rand_fmt(collected)}** after deducting a 5% prompt settlement discount on 40% of sales.\n\n"
        f"Reconstruct and calculate the original **total Credit Sales** for the month."
    )

    correct_str = rand_fmt(credit_sales)
    dist_1 = rand_fmt(int(round(collected / 0.40)))
    dist_2 = rand_fmt(collected)
    dist_3 = rand_fmt(int(round(credit_sales * 1.20)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Reconstructing Credit Sales:**\n"
        f"1. Let Credit Sales = $S$.\n"
        f"2. Gross cohort = $0.40 \\times S$.\n"
        f"3. Net cash collected = $0.40 \\times S \\times 0.95 = 0.38 \\times S = {rand_fmt(collected)}$.\n"
        f"4. **Credit Sales** = {rand_fmt(collected)} ÷ 0.38 = **{correct_str}**."
    )

    hints = make_hints(
        "Net cash collected = Credit Sales × 40% × 95% = Credit Sales × 0.38.",
        "Divide the net cash by 0.38.",
        worked,
    )

    diag = build_debtors_collection_schedule_svg(r, company)
    return finish("12_reconstructing_missing_sales_from_collection", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 13–21: PURCHASES POLICIES & CREDITORS' PAYMENT SCHEDULE
# =====================================================================

def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Using mark-up % on cost to calculate projected Cost of Sales from Sales."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    sales = r.randint(12, 24) * 100000
    markup = r.choice([50, 60, 75, 100])
    # Cost of sales = sales / (1 + markup/100)
    cos = int(round(sales / (1.0 + markup / 100.0)))

    q_text = (
        f"**{company}** projects total sales of **{rand_fmt(sales)}** for September. "
        f"The business maintains a uniform mark-up of **{markup}% on cost** on all merchandise.\n\n"
        f"Calculate the projected **Cost of Sales** for September."
    )

    correct_str = rand_fmt(cos)
    dist_1 = rand_fmt(int(round(sales * (markup / 100.0))))
    dist_2 = rand_fmt(int(round(sales * (1.0 - markup / 100.0))))
    dist_3 = rand_fmt(sales - 100000)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Cost of Sales Calculation (Mark-up on Cost):**\n"
        f"• Selling Price % = 100% + Mark-up ({markup}%) = {100 + markup}%\n"
        f"• **Cost of Sales** = Total Sales × (100 ÷ {100 + markup})\n"
        f"  = {rand_fmt(sales)} × (100 ÷ {100 + markup}) = **{correct_str}**."
    )

    hints = make_hints(
        "Cost of Sales = Sales × (100 ÷ [100 + Mark-up %]).",
        f"Divide sales by {1.0 + markup / 100.0:.2f}.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("13_mark_up_percentage_on_cost_of_sales", q_text, options, ans_idx, worked, hints, diag)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Applying fixed base stock policy: Stock purchases at cost = Cost of sales."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    sales = 1600000
    markup = 60
    cos = int(round(sales / 1.60))  # 1 000 000

    q_text = (
        f"**{company}** operates on a **fixed base stock policy**, meaning that stock sold in any month "
        f"is replaced at the end of that same month to maintain constant inventory levels. "
        f"Projected sales for the month are **{rand_fmt(sales)}** at a **{markup}% mark-up on cost**.\n\n"
        f"What is the total value of merchandise to be purchased at cost during the month?"
    )

    correct_str = rand_fmt(cos)
    dist_1 = rand_fmt(sales)
    dist_2 = rand_fmt(int(round(sales * 0.60)))
    dist_3 = rand_fmt(cos + 200000)

    options = [
        f"{correct_str} — Under a fixed stock base, purchases equal Cost of Sales ({rand_fmt(sales)} ÷ 1.60).",
        f"{dist_1} — Purchases equal total sales value.",
        f"{dist_2} — Purchases equal the mark-up profit margin.",
        f"{dist_3} — Purchases equal closing stock plus gross profit.",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Base Stock Principle:**\n"
        f"1. Fixed base stock means: **Purchases = Cost of Sales**.\n"
        f"2. Cost of Sales = {rand_fmt(sales)} ÷ (1 + 0.60) = {rand_fmt(sales)} ÷ 1.60 = **{rand_fmt(cos)}**.\n"
        f"3. Therefore, exactly **{correct_str}** worth of stock must be purchased at cost."
    )

    hints = make_hints(
        "Under a fixed base stock policy, Purchases = Cost of Sales.",
        "Calculate Cost of Sales: Sales ÷ 1.60.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("14_stock_replacement_fixed_base_policy", q_text, options, ans_idx, worked, hints, diag)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Calculating stock purchases when inventory levels are planned to increase / decrease."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    cos = r.randint(6, 12) * 100000
    stock_increase = r.randint(8, 20) * 10000
    purchases = cos + stock_increase

    q_text = (
        f"For the month of December, **{company}** anticipates Cost of Sales of **{rand_fmt(cos)}**. "
        f"Due to heavy festive season demand, directors decide to **increase closing inventory by {rand_fmt(stock_increase)}** "
        f"above opening inventory levels.\n\n"
        f"Calculate the total **Merchandise Purchases** required at cost for December."
    )

    correct_str = rand_fmt(purchases)
    dist_1 = rand_fmt(cos - stock_increase)
    dist_2 = rand_fmt(cos)
    dist_3 = rand_fmt(stock_increase)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Inventory Purchases Formula:**\n"
        f"• Purchases = Cost of Sales + Planned Stock Increase (or - Stock Decrease)\n"
        f"• Purchases = {rand_fmt(cos)} + {rand_fmt(stock_increase)} = **{correct_str}**.\n"
        f"• To both replace goods sold ({rand_fmt(cos)}) and expand inventory ({rand_fmt(stock_increase)}), "
        f"total purchases must be {correct_str}."
    )

    hints = make_hints(
        "Purchases = Cost of Sales + Increase in Inventory.",
        "Add the planned stock increase to the Cost of Sales.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("15_stock_expansion_replacement_policy", q_text, options, ans_idx, worked, hints, diag)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Forecasting merchandise purchases: Cash purchases % vs Credit purchases %."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    total_purchases = r.randint(8, 15) * 100000
    credit_pct = 80
    cash_pct = 20

    cash_purch = int(round(total_purchases * 0.20))
    credit_purch = total_purchases - cash_purch

    q_text = (
        f"Total merchandise purchases for **{company}** for August are budgeted at **{rand_fmt(total_purchases)}**. "
        f"The company buys **{cash_pct}% of stock for cash** and **{credit_pct}% on credit**.\n\n"
        f"Determine the **Cash Purchases** to be paid in August, and the **Credit Purchases** to be transferred "
        f"to the Creditors' Payment Schedule."
    )

    options = [
        f"Cash Purchases: {rand_fmt(cash_purch)} | Credit Purchases: {rand_fmt(credit_purch)}",
        f"Cash Purchases: {rand_fmt(credit_purch)} | Credit Purchases: {rand_fmt(cash_purch)}",
        f"Cash Purchases: {rand_fmt(total_purchases)} | Credit Purchases: R0",
        f"Cash Purchases: R0 | Credit Purchases: {rand_fmt(total_purchases)}",
    ]
    ans_idx = 0

    worked = (
        f"**Purchases Split:**\n"
        f"• Total Purchases = {rand_fmt(total_purchases)}\n"
        f"• **Cash Purchases (20%):** {rand_fmt(total_purchases)} × 20% = **{rand_fmt(cash_purch)}** (paid in August).\n"
        f"• **Credit Purchases (80%):** {rand_fmt(total_purchases)} × 80% = **{rand_fmt(credit_purch)}** (paid in September under 30-day terms)."
    )

    hints = make_hints(
        "Cash purchases = 20% of total purchases.",
        "Evaluate Credit purchases carefully and verify the Rand or percentage value.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company, payments=cash_purch + 600000)
    return finish("16_purchases_split_cash_vs_credit", q_text, options, ans_idx, worked, hints, diag)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Budgeting cash purchases of merchandise for immediate payment in cash budget."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    purchases = r.randint(6, 12) * 100000
    cash_portion = int(round(purchases * 0.25))

    q_text = (
        f"**{company}** budgets total merchandise purchases of {rand_fmt(purchases)} in July. "
        f"25% of purchases are paid for in cash upon delivery to secure cash settlement discounts.\n\n"
        f"How is this transaction presented in the **Cash Payments** section of the July Cash Budget?"
    )

    correct_str = rand_bracket_fmt(cash_portion)

    options = [
        f"Cash purchases of merchandise: {correct_str} (cash outflow in July)",
        f"Cash purchases: {rand_fmt(purchases)} (full purchases as an outflow in July)",
        f"Cash purchases: {correct_str} (under Operating Inflows)",
        f"Creditors payments: {correct_str} (in August)",
    ]
    ans_idx = 0

    worked = (
        f"**Cash Purchases in Cash Budget:**\n"
        f"• Cash purchases = {rand_fmt(purchases)} × 25% = **{rand_fmt(cash_portion)}**.\n"
        f"• Recorded directly under **Cash Payments** in the month of purchase (July) as an outflow: **{correct_str}**."
    )

    hints = make_hints(
        "Cash purchases are paid immediately in the month of purchase.",
        "Record 25% of purchases under Cash Payments in July.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("17_cash_purchases_immediate_payment", q_text, options, ans_idx, worked, hints, diag)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Budgeting creditors payments under 30 days terms."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    july_credit_purchases = r.randint(6, 11) * 100000

    q_text = (
        f"**{company}** buys merchandise on credit with standard terms of **30 days net** (payment in the "
        f"month following the purchase). Credit purchases in **July** are budgeted at **{rand_fmt(july_credit_purchases)}**.\n\n"
        f"In which month and at what amount will payments for these July credit purchases appear in the Cash Budget?"
    )

    correct_str = rand_bracket_fmt(july_credit_purchases)

    options = [
        f"August Cash Budget: Payments to creditors of {correct_str}",
        f"July Cash Budget: Payments to creditors of {correct_str}",
        f"September Cash Budget: Payments to creditors of {correct_str}",
        f"August Cash Budget: Payment of R0 (creditors are non-cash)",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors 30-Day Payment Lag:**\n"
        f"1. Credit purchases made in July are payable 30 days later (in **August**).\n"
        f"2. Therefore, the payment of **{correct_str}** appears as a cash outflow under Payments in the **August Cash Budget**."
    )

    hints = make_hints(
        "Under 30 days terms, July purchases are paid in August.",
        "Cash leaves the bank in August.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("18_creditors_payment_terms_30_days", q_text, options, ans_idx, worked, hints, diag)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Calculating creditors payments factoring in supplier early settlement discounts."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    credit_purch = r.randint(5, 10) * 100000
    disc_rate = 2.5  # 2.5% discount
    disc_val = int(round(credit_purch * (disc_rate / 100.0)))
    net_paid = credit_purch - disc_val

    q_text = (
        f"Suppliers offer **{company}** a **{pct_fmt(disc_rate)} discount** for payment within 30 days. "
        f"The company always takes advantage of this discount. Credit purchases for the month are **{rand_fmt(credit_purch)}**.\n\n"
        f"Calculate the **actual cash paid to creditors** in the following month."
    )

    correct_str = rand_bracket_fmt(net_paid)
    dist_1 = rand_bracket_fmt(credit_purch)
    dist_2 = rand_fmt(disc_val)
    dist_3 = rand_bracket_fmt(credit_purch + disc_val)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Creditors Discount Calculation:**\n"
        f"• Credit purchases: {rand_fmt(credit_purch)}\n"
        f"• Less: Settlement discount ({pct_fmt(disc_rate)}): {rand_fmt(credit_purch)} × {pct_fmt(disc_rate)} = ({rand_fmt(disc_val)})\n"
        f"• **Net Cash Paid to Creditors** = {rand_fmt(credit_purch)} - {rand_fmt(disc_val)} = **{correct_str}**."
    )

    hints = make_hints(
        "Calculate discount: Purchases × 2.5%.",
        "Subtract discount from credit purchases to find actual cash paid.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("19_creditors_prompt_settlement_discount", q_text, options, ans_idx, worked, hints, diag)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Budgeting creditors payments under extended 60 days terms."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    july_credit_purchases = r.randint(4, 9) * 100000

    q_text = (
        f"**{company}** negotiated extended credit terms of **60 days** with its main supplier. "
        f"Credit purchases in **July** were **{rand_fmt(july_credit_purchases)}**.\n\n"
        f"In which month will the cash payment for July purchases be made?"
    )

    options = [
        f"September (2 months after purchase).",
        f"August (1 month after purchase).",
        f"July (in the same month).",
        f"October (3 months after purchase).",
    ]
    ans_idx = 0

    worked = (
        f"**60-Day Creditors Terms:**\n"
        f"• Purchases in July + 60 days = **September**.\n"
        f"• Cash outflow of {rand_fmt(july_credit_purchases)} will be paid in September."
    )

    hints = make_hints(
        "Count 2 months forward from July: August (30d), September (60d).",
        "60 days terms defer payment to September.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("20_creditors_extended_terms_60_days", q_text, options, ans_idx, worked, hints, diag)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Compiling a 3-month Creditors' Payment Schedule."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    cp_july = 400000
    cp_aug = 500000
    cp_sept = 600000

    q_text = (
        f"**{company}** budgets credit purchases: July {rand_fmt(cp_july)}, August {rand_fmt(cp_aug)}, "
        f"September {rand_fmt(cp_sept)}. All creditors are paid in full in the month following purchase (30 days).\n\n"
        f"What are the payments to creditors for **August** and **September** respectively?"
    )

    options = [
        f"August: {rand_bracket_fmt(cp_july)} | September: {rand_bracket_fmt(cp_aug)}",
        f"August: {rand_bracket_fmt(cp_aug)} | September: {rand_bracket_fmt(cp_sept)}",
        f"August: {rand_bracket_fmt(cp_sept)} | September: {rand_bracket_fmt(cp_aug)}",
        f"August: {rand_bracket_fmt(cp_july)} | September: {rand_bracket_fmt(cp_sept)}",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors Payment Schedule:**\n"
        f"• August payment settles July purchases: **{rand_bracket_fmt(cp_july)}**\n"
        f"• September payment settles August purchases: **{rand_bracket_fmt(cp_aug)}**\n"
        f"• (September purchases of {rand_fmt(cp_sept)} will be paid in October)."
    )

    hints = make_hints(
        "August pays July purchases.",
        "September pays August purchases.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("21_multi_month_creditors_payment_schedule", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 22–25: OTHER OPERATING RECEIPTS
# =====================================================================

def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Forecasting rent income receipts with annual escalation %."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    base_rent = r.randint(12, 24) * 1000
    esc_rate = r.choice([8, 10, 12])
    esc_rent = int(round(base_rent * (1.0 + esc_rate / 100.0)))

    q_text = (
        f"**{company}** rents out surplus warehouse premises for **{rand_fmt(base_rent)} per month**. "
        f"According to the signed lease agreement, the rent increases by **{esc_rate}% annually effective from 1 September 2026**.\n\n"
        f"What amounts should be budgeted for **Rent Income** in August and September respectively?"
    )

    options = [
        f"August: {rand_fmt(base_rent)} | September: {rand_fmt(esc_rent)} (reflecting the {esc_rate}% escalation)",
        f"August: {rand_fmt(esc_rent)} | September: {rand_fmt(esc_rent)}",
        f"August: {rand_fmt(base_rent)} | September: {rand_fmt(base_rent)}",
        f"August: {rand_fmt(base_rent)} | September: {rand_fmt(base_rent + esc_rate * 100)}",
    ]
    ans_idx = 0

    worked = (
        f"**Rent Income Escalation:**\n"
        f"• August Rent = {rand_fmt(base_rent)} (pre-escalation).\n"
        f"• September Rent = {rand_fmt(base_rent)} × (1 + {esc_rate}%) = {rand_fmt(base_rent)} × {1.0 + esc_rate/100:.2f} = **{rand_fmt(esc_rent)}**."
    )

    hints = make_hints(
        "August has the old rent.",
        f"September increases by {esc_rate}%: Base rent × (1 + {esc_rate/100:.2f}).",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("22_rent_income_forecasting_with_escalation", q_text, options, ans_idx, worked, hints, diag)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Forecasting monthly interest receipts on fixed deposits."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    deposit_val = r.randint(4, 9) * 100000
    interest_rate = r.choice([8.0, 9.0, 10.0])
    monthly_interest = int(round(deposit_val * (interest_rate / 100.0) / 12.0))

    q_text = (
        f"**{company}** holds a Fixed Deposit of **{rand_fmt(deposit_val)}** at Standard Bank earning interest "
        f"at **{pct_fmt(interest_rate)} p.a.** Interest is credited monthly into the company's current bank account.\n\n"
        f"Calculate the **monthly interest receipt** to be included under Cash Receipts in the Cash Budget."
    )

    correct_str = rand_fmt(monthly_interest)
    dist_1 = rand_fmt(int(round(deposit_val * (interest_rate / 100.0))))
    dist_2 = rand_fmt(monthly_interest * 2)
    dist_3 = rand_fmt(monthly_interest // 2)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Monthly Fixed Deposit Interest:**\n"
        f"• Capital: {rand_fmt(deposit_val)}\n"
        f"• Annual interest rate: {pct_fmt(interest_rate)}\n"
        f"• **Monthly Interest** = {rand_fmt(deposit_val)} × {pct_fmt(interest_rate)} ÷ 12 = **{correct_str}**."
    )

    hints = make_hints(
        "Interest = Principal × Rate ÷ 12.",
        "Calculate the interest for one month.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("23_fixed_deposit_interest_receipts", q_text, options, ans_idx, worked, hints, diag)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Recording capital cash inflow from a maturing fixed deposit."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    maturing_val = r.randint(25, 50) * 10000

    q_text = (
        f"A fixed deposit of **{rand_fmt(maturing_val)}** with Nedbank will mature on 30 September 2026. "
        f"Directors decided not to reinvest the funds, transferring the capital directly into the operational bank account.\n\n"
        f"How is this transaction recorded in the September Cash Budget and Projected Income Statement respectively?"
    )

    options = [
        f"Cash Budget: Cash Receipt of {rand_fmt(maturing_val)} in September | Projected Income Statement: Excluded (capital movement, not revenue).",
        f"Cash Budget: Excluded | Projected Income Statement: Operating Income of {rand_fmt(maturing_val)}.",
        f"Cash Budget: Cash Payment of {rand_bracket_fmt(maturing_val)} | Projected Income Statement: Excluded.",
        f"Cash Budget: Cash Receipt of {rand_fmt(maturing_val)} | Projected Income Statement: Operating Income of {rand_fmt(maturing_val)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Fixed Deposit Maturity Treatment:**\n"
        f"1. **Cash Budget:** The principal capital ({rand_fmt(maturing_val)}) is banked in September, creating a cash inflow under **Cash Receipts**.\n"
        f"2. **Projected Income Statement:** Only interest earned is income. The return of original capital is an asset transfer (Credit Fixed Deposit, Debit Bank), "
        f"with **zero impact on profit**."
    )

    hints = make_hints(
        "Is the return of your own deposited capital a profit or a cash transfer?",
        "It enters the Cash Budget as a receipt, but does not enter the Income Statement.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("24_fixed_deposit_maturity_cash_inflow", q_text, options, ans_idx, worked, hints, diag)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Budgeting sundry operational cash inflows."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    scrap_val = r.randint(15, 35) * 1000

    q_text = (
        f"**{company}** anticipates receiving **{rand_fmt(scrap_val)} in cash** during October from the sale of "
        f"waste timber and recycled packaging scrap.\n\n"
        f"How is this budgeted in the October Cash Budget?"
    )

    correct_str = rand_fmt(scrap_val)

    options = [
        f"Under Cash Receipts: Sundry income / scrap sales of {correct_str}",
        f"Under Cash Payments: Waste removal cost of {rand_bracket_fmt(scrap_val)}",
        f"Under Capital Inflows: Issue of ordinary shares of {correct_str}",
        f"Excluded from the Cash Budget because scrap is non-operational",
    ]
    ans_idx = 0

    worked = (
        f"**Sundry Cash Receipts:**\n"
        f"• Any operational transaction that generates physical cash into the bank account belongs under **Cash Receipts**.\n"
        f"• Scrap sales of {correct_str} are recorded as **Sundry Income / Other Receipts** in October."
    )

    hints = make_hints(
        "Money received from scrap is an inflow.",
        "Include under Cash Receipts.",
        worked,
    )

    diag = build_cash_budget_waterfall_svg(r, company)
    return finish("25_sundry_operational_cash_receipts", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_budget_purpose_and_management_roles": arch_01,
    "02_cash_budget_vs_projected_income_statement": arch_02,
    "03_non_cash_items_exclusion_rule": arch_03,
    "04_sales_split_cash_vs_credit": arch_04,
    "05_debtors_collection_pattern_analysis": arch_05,
    "06_debtors_current_month_prompt_discount": arch_06,
    "07_debtors_30_days_lag_collection": arch_07,
    "08_debtors_60_days_lag_collection": arch_08,
    "09_debtors_bad_debts_writeoff_budget": arch_09,
    "10_debtors_collection_schedule_full_month": arch_10,
    "11_multi_month_debtors_collection_matrix": arch_11,
    "12_reconstructing_missing_sales_from_collection": arch_12,
    "13_mark_up_percentage_on_cost_of_sales": arch_13,
    "14_stock_replacement_fixed_base_policy": arch_14,
    "15_stock_expansion_replacement_policy": arch_15,
    "16_purchases_split_cash_vs_credit": arch_16,
    "17_cash_purchases_immediate_payment": arch_17,
    "18_creditors_payment_terms_30_days": arch_18,
    "19_creditors_prompt_settlement_discount": arch_19,
    "20_creditors_extended_terms_60_days": arch_20,
    "21_multi_month_creditors_payment_schedule": arch_21,
    "22_rent_income_forecasting_with_escalation": arch_22,
    "23_fixed_deposit_interest_receipts": arch_23,
    "24_fixed_deposit_maturity_cash_inflow": arch_24,
    "25_sundry_operational_cash_receipts": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

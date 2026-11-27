"""Financial Statements of a Sole Trader - Archetypes 01 to 25
Statement of Comprehensive Income, Balance Sheet Architecture, and Tangible Assets Note 3.

Strictly aligned with South African South African National Curriculum Standards for Grade 10 Accounting Term 3 Topic 4.
6-Pillar Generator Contract compliance. Zero synthetic shims.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade10_accounting.sole_trader_financial_statements_common import (
    BUSINESS_NAMES,
    FINANCIAL_YEARS,
    OWNER_NAMES,
    T,
    build_balance_sheet_structure_svg,
    build_income_statement_waterfall_svg,
    build_tangible_assets_note_grid_svg,
    build_working_capital_breakdown_svg,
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


def b01_income_statement_concept_and_purpose(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    yr_end, yr_start = pick(r, FINANCIAL_YEARS)

    q = (
        f"In the financial accounting cycle of {biz}, explain the primary objective and accounting period "
        f"covered by the Statement of Comprehensive Income (Income Statement) ending {yr_end}."
    )
    c = "It measures the financial performance (gross profit, operating profit, and net profit or loss) of the business over a specific financial period of 12 months."
    d = [
        "It reflects the financial position, assets owned, and liabilities owed at a specific single point in time.",
        "It details the cash receipts and cash payments journals to balance the bank account on that date.",
        "It records the personal assets and personal drawings of the owner independent of the business entity.",
    ]
    exp = (
        f"The Statement of Comprehensive Income reflects financial performance by matching revenue earned against expenses incurred "
        f"over an accounting period of 12 months (here from {yr_start} to {yr_end}), adhering to the GAAP matching principle."
    )
    hint = "Recall the difference between financial performance (over time) and financial position (at a point in time)."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Turnover", 450000, 180000, 88000, 76000))
    return finish(seed, 1, "01_income_statement_concept_and_purpose", item, "multiple_choice", ["misconception_confusing_income_statement_with_balance_sheet"])


def b02_sales_turnover_net_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gross_sales = r.randint(400, 750) * 1000
    debtors_allow = r.randint(8, 25) * 1000
    cash_sales = int(gross_sales * r.choice([0.4, 0.5, 0.6]))
    credit_sales = gross_sales - cash_sales
    net_sales = gross_sales - debtors_allow

    q = (
        f"The Pre-Adjustment Trial Balance of {biz} reflects Cash Sales of {rand_fmt(cash_sales)}, "
        f"Credit Sales of {rand_fmt(credit_sales)}, and Debtors Allowances of {rand_fmt(debtors_allow)}. "
        f"Calculate the net Turnover (Sales) amount to be disclosed in the Statement of Comprehensive Income."
    )
    c = rand_fmt(net_sales)
    d = [
        rand_fmt(gross_sales),
        rand_fmt(gross_sales + debtors_allow),
        rand_fmt(credit_sales - debtors_allow),
    ]
    exp = (
        f"Turnover in the Income Statement represents Net Sales:\n"
        f"Gross Sales = Cash Sales ({rand_fmt(cash_sales)}) + Credit Sales ({rand_fmt(credit_sales)}) = {rand_fmt(gross_sales)}.\n"
        f"Turnover = Gross Sales ({rand_fmt(gross_sales)}) - Debtors Allowances ({rand_fmt(debtors_allow)}) = {rand_fmt(net_sales)}."
    )
    hint = "Gross sales comprises cash and credit sales; debtors allowances represent goods returned and rebates."
    table = {
        "headers": ["Account Details", "Pre-Adjustment Balance", "Net Turnover Disclosure"],
        "rows": [
            [{"value": "Gross Sales (Cash + Credit)", "type": "given"}, {"value": rand_fmt(gross_sales), "type": "given"}, {"value": "", "type": "must_be_empty"}],
            [{"value": "Less: Debtors Allowances", "type": "given"}, {"value": rand_fmt(debtors_allow, bracket_negative=True), "type": "given"}, {"value": "", "type": "must_be_empty"}],
            [{"value": "Net Sales / Turnover", "type": "required"}, {"value": "", "type": "must_be_empty"}, {"value": rand_fmt(net_sales), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Turnover", net_sales, int(net_sales * 0.4), int(net_sales * 0.2), int(net_sales * 0.15)), table)
    return finish(seed, 2, "02_sales_turnover_net_calculation", item, "tabular_calculation", ["misconception_adding_debtors_allowances", "misconception_omitting_cash_sales"])


def b03_cost_of_sales_and_markup_relationship(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    markup_pct = r.choice([25, 33.333333, 50, 60, 75, 100])
    cost_base = r.randint(150, 300) * 1000
    if markup_pct == 33.333333:
        sales_val = int(cost_base * (4 / 3))
        markup_label = "33⅓%"
    else:
        sales_val = int(cost_base * (1 + markup_pct / 100))
        markup_label = f"{int(markup_pct)}%"

    cost_of_sales = cost_base

    q = (
        f"{biz} prices its merchandise at a uniform mark-up of {markup_label} on cost. "
        f"For the current financial year, total net Sales amounted to {rand_fmt(sales_val)}. "
        f"Calculate the Cost of Sales to be recorded in the Statement of Comprehensive Income."
    )
    c = rand_fmt(cost_of_sales)
    d = [
        rand_fmt(int(sales_val * (1 - (markup_pct if markup_pct != 33.333333 else 33.3) / 100))),
        rand_fmt(int(sales_val * 0.8)),
        rand_fmt(sales_val - int(cost_base * 0.2)),
    ]
    exp = (
        f"Mark-up is on cost: Sales = Cost of Sales x (100% + Mark-up%).\n"
        f"Cost of Sales = Sales / (100% + Mark-up%) = {rand_fmt(sales_val)} / (1 + {markup_label}) = {rand_fmt(cost_of_sales)}."
    )
    hint = "Remember that mark-up is on cost of sales, meaning Sales represents (100 + mark-up)%."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Cost of Sales", sales_val, sales_val - cost_of_sales, int(sales_val * 0.18), int(sales_val * 0.12)))
    return finish(seed, 3, "03_cost_of_sales_and_markup_relationship", item, "single_choice", ["misconception_markup_on_sales_vs_cost"])


def b04_gross_profit_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    turnover = r.randint(350, 650) * 1000
    cos_pct = r.choice([0.55, 0.60, 0.65, 0.70])
    cost_of_sales = int(turnover * cos_pct)
    gross_profit = turnover - cost_of_sales

    q = (
        f"The accounting records of {biz} show Turnover of {rand_fmt(turnover)} and Cost of Sales of {rand_fmt(cost_of_sales)}. "
        f"Calculate the Gross Profit to be transferred from the Trading Account to the Profit and Loss section."
    )
    c = rand_fmt(gross_profit)
    d = [
        rand_fmt(turnover + cost_of_sales),
        rand_fmt(int(turnover * (1 - cos_pct) * 0.8)),
        rand_fmt(int(cost_of_sales * 0.5)),
    ]
    exp = (
        f"Gross Profit is the trading margin earned before accounting for operating overheads:\n"
        f"Gross Profit = Turnover ({rand_fmt(turnover)}) - Cost of Sales ({rand_fmt(cost_of_sales)}) = {rand_fmt(gross_profit)}."
    )
    hint = "Gross Profit = Sales minus Cost of Sales."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Gross Profit", turnover, gross_profit, int(gross_profit * 0.45), int(gross_profit * 0.35)))
    return finish(seed, 4, "04_gross_profit_calculation", item, "single_choice", ["misconception_adding_cost_of_sales"])


def b05_other_operating_income_recognition(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    rent_inc = r.randint(24, 60) * 1000
    comm_inc = r.randint(8, 22) * 1000
    disc_rec = r.randint(3, 9) * 1000
    bad_debt_rec = r.randint(2, 6) * 1000
    interest_on_fd = r.randint(5, 14) * 1000  # Finance income, NOT operating income!

    tot_operating_income = rent_inc + comm_inc + disc_rec + bad_debt_rec

    q = (
        f"The bookkeeper of {biz} extracted the following revenue items from the general ledger:\n"
        f"- Rent Income: {rand_fmt(rent_inc)}\n"
        f"- Commission Income: {rand_fmt(comm_inc)}\n"
        f"- Discount Received: {rand_fmt(disc_rec)}\n"
        f"- Bad Debts Recovered: {rand_fmt(bad_debt_rec)}\n"
        f"- Interest on Fixed Deposit: {rand_fmt(interest_on_fd)}\n\n"
        f"Calculate the total 'Other Operating Income' to be presented in the Statement of Comprehensive Income."
    )
    c = rand_fmt(tot_operating_income)
    d = [
        rand_fmt(tot_operating_income + interest_on_fd),
        rand_fmt(tot_operating_income - bad_debt_rec),
        rand_fmt(rent_inc + comm_inc),
    ]
    exp = (
        f"Other Operating Income includes operational auxiliary gains: Rent Income ({rand_fmt(rent_inc)}) + Commission Income ({rand_fmt(comm_inc)}) "
        f"+ Discount Received ({rand_fmt(disc_rec)}) + Bad Debts Recovered ({rand_fmt(bad_debt_rec)}) = {rand_fmt(tot_operating_income)}.\n"
        f"Note: Interest on Fixed Deposit ({rand_fmt(interest_on_fd)}) is finance income and must be shown separately after Operating Profit."
    )
    hint = "Interest on investments is classified as finance income, not operating income."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Turnover", 500000, 200000, 110000, 95000))
    return finish(seed, 5, "05_other_operating_income_recognition", item, "single_choice", ["misconception_including_interest_income_in_operating_income"])


def b06_gross_operating_income_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gross_profit = r.randint(180, 320) * 1000
    other_inc = r.randint(35, 75) * 1000
    gross_operating_income = gross_profit + other_inc

    q = (
        f"In the draft Income Statement of {biz}, Gross Profit is determined as {rand_fmt(gross_profit)} "
        f"and total Other Operating Income is {rand_fmt(other_inc)}. "
        f"Determine the Gross Operating Income."
    )
    c = rand_fmt(gross_operating_income)
    d = [
        rand_fmt(gross_profit - other_inc),
        rand_fmt(gross_operating_income + 15000),
        rand_fmt(gross_profit),
    ]
    exp = (
        f"Gross Operating Income = Gross Profit + Other Operating Income\n"
        f"= {rand_fmt(gross_profit)} + {rand_fmt(other_inc)} = {rand_fmt(gross_operating_income)}."
    )
    hint = "Add other operating income to gross profit to find gross operating income."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Gross Profit", 600000, gross_profit, int(gross_operating_income * 0.4), int(gross_operating_income * 0.3)))
    return finish(seed, 6, "06_gross_operating_income_calculation", item, "single_choice", ["misconception_subtracting_operating_income"])


def b07_operating_expenses_classification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    salaries = r.randint(80, 150) * 1000
    rent_exp = r.randint(36, 72) * 1000
    advertising = r.randint(12, 28) * 1000
    depreciation = r.randint(15, 35) * 1000
    consumables = r.randint(8, 16) * 1000
    water_elec = r.randint(14, 30) * 1000
    interest_on_loan = r.randint(12, 25) * 1000  # Finance expense, NOT operating expense!

    tot_opex = salaries + rent_exp + advertising + depreciation + consumables + water_elec

    q = (
        f"The trial balance of {biz} contains the following expense balances:\n"
        f"- Salaries and Wages: {rand_fmt(salaries)}\n"
        f"- Rent Expense: {rand_fmt(rent_exp)}\n"
        f"- Advertising: {rand_fmt(advertising)}\n"
        f"- Depreciation: {rand_fmt(depreciation)}\n"
        f"- Consumable Stores: {rand_fmt(consumables)}\n"
        f"- Water and Electricity: {rand_fmt(water_elec)}\n"
        f"- Interest on Mortgage Loan: {rand_fmt(interest_on_loan)}\n\n"
        f"Calculate the total Operating Expenses to be deducted in the Statement of Comprehensive Income."
    )
    c = rand_fmt(tot_opex)
    d = [
        rand_fmt(tot_opex + interest_on_loan),
        rand_fmt(tot_opex - depreciation),
        rand_fmt(salaries + rent_exp + advertising),
    ]
    exp = (
        f"Operating Expenses are operational running costs: Salaries ({rand_fmt(salaries)}) + Rent ({rand_fmt(rent_exp)}) "
        f"+ Advertising ({rand_fmt(advertising)}) + Depreciation ({rand_fmt(depreciation)}) + Consumables ({rand_fmt(consumables)}) "
        f"+ Water & Electricity ({rand_fmt(water_elec)}) = {rand_fmt(tot_opex)}.\n"
        f"Note: Interest on Mortgage Loan ({rand_fmt(interest_on_loan)}) is a finance cost and must be shown separately after Operating Profit."
    )
    hint = "Interest paid on loans is a finance cost and must not be lumped into operating expenses."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Operating Profit", 650000, 260000, 85000, 72000))
    return finish(seed, 7, "07_operating_expenses_classification", item, "single_choice", ["misconception_including_interest_expense_in_operating_expenses", "misconception_omitting_depreciation"])


def b08_operating_profit_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    goi = r.randint(260, 420) * 1000
    opex = r.randint(140, 240) * 1000
    op_profit = goi - opex

    q = (
        f"{biz} recorded Gross Operating Income of {rand_fmt(goi)} and total Operating Expenses of {rand_fmt(opex)}. "
        f"Calculate the Operating Profit for the financial year."
    )
    c = rand_fmt(op_profit)
    d = [
        rand_fmt(goi + opex),
        rand_fmt(op_profit - 10000),
        rand_fmt(int(goi * 0.3)),
    ]
    exp = (
        f"Operating Profit = Gross Operating Income - Operating Expenses\n"
        f"= {rand_fmt(goi)} - {rand_fmt(opex)} = {rand_fmt(op_profit)}."
    )
    hint = "Deduct operating expenses from gross operating income."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Operating Profit", 550000, int(goi * 0.8), op_profit, int(op_profit * 0.85)))
    return finish(seed, 8, "08_operating_profit_calculation", item, "single_choice", ["misconception_adding_operating_expenses"])


def b09_interest_income_and_interest_expense_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    op_profit = r.randint(90, 160) * 1000
    int_income = r.randint(3, 12) * 1000
    int_expense = r.randint(8, 24) * 1000

    q = (
        f"For the year ended 28 February, {biz} achieved Operating Profit of {rand_fmt(op_profit)}. "
        f"Interest Income earned on investments was {rand_fmt(int_income)} and Interest Expense on borrowed capital was {rand_fmt(int_expense)}. "
        f"Which statement correctly describes how these finance items are presented in the Income Statement?"
    )
    c = f"Interest income ({rand_fmt(int_income)}) is added to Operating profit to get Profit before interest expense, and Interest expense ({rand_fmt(int_expense)}) is deducted to arrive at Net profit."
    d = [
        f"Both Interest income and Interest expense are netted off inside Other Operating Income.",
        f"Interest expense ({rand_fmt(int_expense)}) is listed under Operating expenses, and Interest income is credited to Capital directly.",
        f"Both items are recorded in the Balance Sheet under Non-Current Liabilities and excluded from the Income Statement.",
    ]
    exp = (
        f"CAPS Presentation Standard:\n"
        f"Operating Profit ({rand_fmt(op_profit)}) + Interest Income ({rand_fmt(int_income)}) = Profit before interest expense ({rand_fmt(op_profit + int_income)}).\n"
        f"Profit before interest expense - Interest Expense ({rand_fmt(int_expense)}) = Net Profit ({rand_fmt(op_profit + int_income - int_expense)})."
    )
    hint = "Interest income increases profit before interest expense; interest expense is deducted to reach net profit."
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Net Profit for Year", 480000, 200000, op_profit, op_profit + int_income - int_expense))
    return finish(seed, 9, "09_interest_income_and_interest_expense_disclosure", item, "multiple_choice", ["misconception_netting_interest_in_operating_expenses"])


def b10_net_profit_for_the_year_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    op_profit = r.randint(110, 210) * 1000
    int_inc = r.randint(4, 15) * 1000
    int_exp = r.randint(10, 30) * 1000
    net_profit = op_profit + int_inc - int_exp

    q = (
        f"The accounts of {biz} report:\n"
        f"- Operating Profit: {rand_fmt(op_profit)}\n"
        f"- Interest Income: {rand_fmt(int_inc)}\n"
        f"- Interest Expense: {rand_fmt(int_exp)}\n\n"
        f"Calculate the final Net Profit for the year to be transferred to the Capital account in Note 7."
    )
    c = rand_fmt(net_profit)
    d = [
        rand_fmt(op_profit - int_inc + int_exp),
        rand_fmt(op_profit + int_inc + int_exp),
        rand_fmt(op_profit - int_exp),
    ]
    exp = (
        f"Net Profit for the year = Operating Profit + Interest Income - Interest Expense\n"
        f"= {rand_fmt(op_profit)} + {rand_fmt(int_inc)} - {rand_fmt(int_exp)} = {rand_fmt(net_profit)}."
    )
    hint = "Add interest income and subtract interest expense from operating profit."
    table = {
        "headers": ["Line Item", "Calculation", "Amount"],
        "rows": [
            [{"value": "Operating Profit", "type": "given"}, {"value": "Given", "type": "given"}, {"value": rand_fmt(op_profit), "type": "given"}],
            [{"value": "Interest Income", "type": "given"}, {"value": "Add", "type": "given"}, {"value": rand_fmt(int_inc), "type": "given"}],
            [{"value": "Profit before interest expense", "type": "given"}, {"value": f"{rand_fmt(op_profit)} + {rand_fmt(int_inc)}", "type": "given"}, {"value": rand_fmt(op_profit + int_inc), "type": "given"}],
            [{"value": "Interest Expense", "type": "given"}, {"value": "Less", "type": "given"}, {"value": rand_fmt(int_exp, bracket_negative=True), "type": "given"}],
            [{"value": "Net Profit for the year", "type": "required"}, {"value": "Final Net Surplus", "type": "given"}, {"value": rand_fmt(net_profit), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_income_statement_waterfall_svg(seed, "Net Profit for Year", 520000, 220000, op_profit, net_profit), table)
    return finish(seed, 10, "10_net_profit_for_the_year_calculation", item, "tabular_calculation", ["misconception_adding_interest_expense"])


def b11_balance_sheet_concept_and_purpose(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    yr_end, _ = pick(r, FINANCIAL_YEARS)

    q = (
        f"Explain the primary objective of preparing the Balance Sheet (Statement of Financial Position) "
        f"for {biz} on {yr_end}."
    )
    c = "To present the financial position (assets owned, liabilities owed, and owner's net worth) of the business at a specific point in time."
    d = [
        "To calculate whether the business made an overall operating profit or net loss during the past 12 months.",
        "To list every journal transaction and cash flow payment made by the enterprise throughout the financial year.",
        "To provide SARS with a breakdown of VAT output and VAT input on trading inventory.",
    ]
    exp = (
        f"A Balance Sheet (Statement of Financial Position) shows what the business owns (Assets), "
        f"what it owes to external parties (Liabilities), and the residual interest of the proprietor (Owner's Equity) "
        f"at a specific date ({yr_end})."
    )
    hint = "The Balance Sheet is a snapshot of financial position at a single point in time."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Assets", 320000, 160000, 310000, 100000, 70000))
    return finish(seed, 11, "11_balance_sheet_concept_and_purpose", item, "multiple_choice", ["misconception_confusing_balance_sheet_with_income_statement"])


def b12_fundamental_accounting_equation_in_balance_sheet(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    tot_assets = r.randint(450, 750) * 1000
    liabilities = r.randint(120, 250) * 1000
    equity = tot_assets - liabilities

    q = (
        f"At the financial year-end of {biz}, Total Assets are established as {rand_fmt(tot_assets)} "
        f"and Total Liabilities (Non-Current + Current) equal {rand_fmt(liabilities)}. "
        f"Applying the fundamental accounting equation on the Balance Sheet, calculate Owner's Equity."
    )
    c = rand_fmt(equity)
    d = [
        rand_fmt(tot_assets + liabilities),
        rand_fmt(equity - 25000),
        rand_fmt(tot_assets),
    ]
    exp = (
        f"Accounting Equation on the Balance Sheet:\n"
        f"Assets = Owner's Equity + Liabilities => Owner's Equity = Assets - Liabilities\n"
        f"= {rand_fmt(tot_assets)} - {rand_fmt(liabilities)} = {rand_fmt(equity)}."
    )
    hint = "Assets = Owner's Equity + Liabilities, so Equity = Assets - Liabilities."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Equity", int(tot_assets * 0.65), int(tot_assets * 0.35), equity, int(liabilities * 0.6), int(liabilities * 0.4)))
    return finish(seed, 12, "12_fundamental_accounting_equation_in_balance_sheet", item, "single_choice", ["misconception_adding_liabilities_to_assets"])


def b13_non_current_assets_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    tangible_cv = r.randint(300, 520) * 1000
    fixed_dep_24m = r.randint(40, 100) * 1000
    fixed_dep_6m = r.randint(20, 50) * 1000  # Maturing within 12 months -> Current Asset!
    nca_total = tangible_cv + fixed_dep_24m

    q = (
        f"The accounting records of {biz} list the following asset balances:\n"
        f"- Tangible (Fixed) Assets at carrying value (Note 3): {rand_fmt(tangible_cv)}\n"
        f"- Fixed Deposit at Nedbank (maturing in 24 months): {rand_fmt(fixed_dep_24m)}\n"
        f"- Fixed Deposit at Investec (maturing in 6 months): {rand_fmt(fixed_dep_6m)}\n\n"
        f"Calculate the total Non-Current Assets to be disclosed on the face of the Balance Sheet."
    )
    c = rand_fmt(nca_total)
    d = [
        rand_fmt(nca_total + fixed_dep_6m),
        rand_fmt(tangible_cv),
        rand_fmt(nca_total - 20000),
    ]
    exp = (
        f"Non-Current Assets comprise Tangible Assets ({rand_fmt(tangible_cv)}) plus Financial Assets maturing after 12 months ({rand_fmt(fixed_dep_24m)}) = {rand_fmt(nca_total)}.\n"
        f"The fixed deposit maturing in 6 months ({rand_fmt(fixed_dep_6m)}) is a Current Asset (Cash and cash equivalents or short-term investment)."
    )
    hint = "Financial assets maturing within 12 months are classified under Current Assets."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Assets", nca_total, 150000, int(nca_total * 0.7), int(nca_total * 0.2), int(nca_total * 0.1)))
    return finish(seed, 13, "13_non_current_assets_disclosure", item, "single_choice", ["misconception_including_short_term_fixed_deposit_in_non_current_assets"])


def b14_current_assets_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    inventories = r.randint(45, 95) * 1000
    receivables = r.randint(35, 75) * 1000
    cash_equiv = r.randint(15, 45) * 1000
    total_ca = inventories + receivables + cash_equiv

    q = (
        f"From the financial statement notes of {biz}, the following note totals are extracted:\n"
        f"- Note 4: Inventories: {rand_fmt(inventories)}\n"
        f"- Note 5: Trade and other receivables: {rand_fmt(receivables)}\n"
        f"- Note 6: Cash and cash equivalents: {rand_fmt(cash_equiv)}\n\n"
        f"Calculate the total Current Assets to be disclosed on the face of the Balance Sheet."
    )
    c = rand_fmt(total_ca)
    d = [
        rand_fmt(total_ca - cash_equiv),
        rand_fmt(total_ca + 15000),
        rand_fmt(inventories + receivables),
    ]
    exp = (
        f"Current Assets = Inventories (Note 4) + Trade and other receivables (Note 5) + Cash and cash equivalents (Note 6)\n"
        f"= {rand_fmt(inventories)} + {rand_fmt(receivables)} + {rand_fmt(cash_equiv)} = {rand_fmt(total_ca)}."
    )
    hint = "Sum Notes 4, 5, and 6 to get Total Current Assets."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, total_ca, int(total_ca * 0.5), inventories, receivables, cash_equiv))
    return finish(seed, 14, "14_current_assets_disclosure", item, "single_choice", ["misconception_omitting_cash_and_equivalents"])


def b15_total_assets_calculation_and_validation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    nca = r.randint(350, 600) * 1000
    ca = r.randint(120, 250) * 1000
    tot_assets = nca + ca

    q = (
        f"In compiling the Balance Sheet for {biz}, Non-Current Assets are calculated at {rand_fmt(nca)} "
        f"and Current Assets at {rand_fmt(ca)}. "
        f"Determine Total Assets."
    )
    c = rand_fmt(tot_assets)
    d = [
        rand_fmt(nca - ca),
        rand_fmt(tot_assets + 25000),
        rand_fmt(int(nca * 1.2)),
    ]
    exp = (
        f"Total Assets = Non-Current Assets + Current Assets\n"
        f"= {rand_fmt(nca)} + {rand_fmt(ca)} = {rand_fmt(tot_assets)}."
    )
    hint = "Total Assets is the sum of Non-Current Assets and Current Assets."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Assets", nca, ca, int(tot_assets * 0.6), int(tot_assets * 0.25), int(tot_assets * 0.15)))
    return finish(seed, 15, "15_total_assets_calculation_and_validation", item, "single_choice", ["misconception_subtracting_current_assets"])


def b16_owners_equity_section_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    cap_start = r.randint(250, 450) * 1000
    add_cap = r.randint(20, 60) * 1000
    net_profit = r.randint(60, 140) * 1000
    drawings = r.randint(25, 55) * 1000
    closing_equity = cap_start + add_cap + net_profit - drawings

    q = (
        f"{owner}, the sole proprietor of {biz}, had an opening Capital balance of {rand_fmt(cap_start)}. "
        f"During the year, additional capital of {rand_fmt(add_cap)} was contributed, Net Profit was {rand_fmt(net_profit)}, "
        f"and Drawings totaled {rand_fmt(drawings)}. "
        f"Calculate the Owner's Equity figure that appears on the face of the Balance Sheet (Note 7)."
    )
    c = rand_fmt(closing_equity)
    d = [
        rand_fmt(cap_start + add_cap + net_profit + drawings),
        rand_fmt(cap_start + net_profit - drawings),
        rand_fmt(cap_start + add_cap - net_profit),
    ]
    exp = (
        f"Owner's Equity (Note 7) Movement:\n"
        f"Opening Capital ({rand_fmt(cap_start)}) + Additional Capital ({rand_fmt(add_cap)}) "
        f"+ Net Profit ({rand_fmt(net_profit)}) - Drawings ({rand_fmt(drawings)}) = {rand_fmt(closing_equity)}."
    )
    hint = "Drawings reduce owner's equity; net profit and capital additions increase it."
    table = {
        "headers": ["Item (Note 7)", "Details", "Amount"],
        "rows": [
            [{"value": "Balance at beginning of year", "type": "given"}, {"value": "Given", "type": "given"}, {"value": rand_fmt(cap_start), "type": "given"}],
            [{"value": "Additional capital contributed", "type": "given"}, {"value": "Add", "type": "given"}, {"value": rand_fmt(add_cap), "type": "given"}],
            [{"value": "Net profit for the year", "type": "given"}, {"value": "Add", "type": "given"}, {"value": rand_fmt(net_profit), "type": "given"}],
            [{"value": "Drawings", "type": "given"}, {"value": "Less", "type": "given"}, {"value": rand_fmt(drawings, bracket_negative=True), "type": "given"}],
            [{"value": "Balance at end of year", "type": "required"}, {"value": "Final Equity", "type": "given"}, {"value": rand_fmt(closing_equity), "type": "required"}],
        ],
    }
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Equity", 400000, 180000, closing_equity, 100000, 80000), table)
    return finish(seed, 16, "16_owners_equity_section_disclosure", item, "tabular_calculation", ["misconception_adding_drawings_to_capital"])


def b17_non_current_liabilities_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    total_loan = r.randint(180, 320) * 1000
    repay_next_yr = r.randint(30, 60) * 1000
    ncl_amount = total_loan - repay_next_yr

    q = (
        f"On 28 February, {biz} has a Mortgage Loan of {rand_fmt(total_loan)} from Standard Bank. "
        f"Under the loan contract, principal repayments of {rand_fmt(repay_next_yr)} will be paid over the next 12 months. "
        f"What amount must be disclosed under Non-Current Liabilities in the Balance Sheet?"
    )
    c = rand_fmt(ncl_amount)
    d = [
        rand_fmt(total_loan),
        rand_fmt(repay_next_yr),
        rand_fmt(total_loan + repay_next_yr),
    ]
    exp = (
        f"Reclassification of long-term debt:\n"
        f"The portion of the loan repayable within the next 12 months ({rand_fmt(repay_next_yr)}) is a Current Liability (short-term portion).\n"
        f"Non-Current Liabilities = Total Loan ({rand_fmt(total_loan)}) - Short-term portion ({rand_fmt(repay_next_yr)}) = {rand_fmt(ncl_amount)}."
    )
    hint = "Principal repayments due within the next 12 months must be transferred to Current Liabilities."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Non-Current Liabilities", 420000, 160000, 340000, ncl_amount, 80000 + repay_next_yr))
    return finish(seed, 17, "17_non_current_liabilities_disclosure", item, "single_choice", ["misconception_omitting_loan_short_term_portion_reclassification"])


def b18_current_liabilities_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    trade_payables = r.randint(40, 80) * 1000
    bank_overdraft = r.randint(15, 45) * 1000
    short_term_loan = r.randint(20, 50) * 1000
    tot_cl = trade_payables + bank_overdraft + short_term_loan

    q = (
        f"At the financial year-end of {biz}, the ledger reveals:\n"
        f"- Note 8: Trade and other payables: {rand_fmt(trade_payables)}\n"
        f"- Bank Overdraft (unfavourable bank balance): {rand_fmt(bank_overdraft)}\n"
        f"- Current portion of long-term loan: {rand_fmt(short_term_loan)}\n\n"
        f"Calculate total Current Liabilities to be presented on the Balance Sheet."
    )
    c = rand_fmt(tot_cl)
    d = [
        rand_fmt(trade_payables),
        rand_fmt(trade_payables + bank_overdraft),
        rand_fmt(tot_cl - bank_overdraft),
    ]
    exp = (
        f"Current Liabilities comprise short-term debts payable within 12 months:\n"
        f"Trade and other payables ({rand_fmt(trade_payables)}) + Bank overdraft ({rand_fmt(bank_overdraft)}) "
        f"+ Short-term portion of loan ({rand_fmt(short_term_loan)}) = {rand_fmt(tot_cl)}."
    )
    hint = "Bank overdraft and the current portion of a loan are both current liabilities."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, int(tot_cl * 1.8), tot_cl, int(tot_cl * 0.9), int(tot_cl * 0.6), int(tot_cl * 0.3)))
    return finish(seed, 18, "18_current_liabilities_disclosure", item, "single_choice", ["misconception_omitting_bank_overdraft_from_current_liabilities"])


def b19_total_equity_and_liabilities_calculation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    oe = r.randint(280, 480) * 1000
    ncl = r.randint(90, 180) * 1000
    cl = r.randint(50, 120) * 1000
    tot_eq_liab = oe + ncl + cl

    q = (
        f"In the completed Balance Sheet draft of {biz}, Owner's Equity is {rand_fmt(oe)}, "
        f"Non-Current Liabilities equal {rand_fmt(ncl)}, and Current Liabilities equal {rand_fmt(cl)}. "
        f"Calculate Total Equity and Liabilities and state the required value of Total Assets for the balance sheet to balance."
    )
    c = f"Total Equity and Liabilities = {rand_fmt(tot_eq_liab)}; Total Assets must also equal {rand_fmt(tot_eq_liab)}."
    d = [
        f"Total Equity and Liabilities = {rand_fmt(oe + ncl)}; Total Assets must equal {rand_fmt(oe + ncl)}.",
        f"Total Equity and Liabilities = {rand_fmt(tot_eq_liab + 25000)}; Total Assets must equal {rand_fmt(tot_eq_liab)}.",
        f"Total Equity and Liabilities = {rand_fmt(oe - cl)}; Total Assets must equal {rand_fmt(oe)}.",
    ]
    exp = (
        f"Under the accounting equation, Total Assets must identically match Total Equity and Liabilities:\n"
        f"Total Equity & Liabilities = Owner's Equity ({rand_fmt(oe)}) + Non-Current Liabilities ({rand_fmt(ncl)}) "
        f"+ Current Liabilities ({rand_fmt(cl)}) = {rand_fmt(tot_eq_liab)}."
    )
    hint = "Total Equity and Liabilities = Owner's Equity + Non-Current Liabilities + Current Liabilities."
    item = T(q, c, d, exp, hint, build_balance_sheet_structure_svg(seed, "Equity & Liabilities", int(tot_eq_liab * 0.65), int(tot_eq_liab * 0.35), oe, ncl, cl))
    return finish(seed, 19, "19_total_equity_and_liabilities_calculation", item, "multiple_choice", ["misconception_excluding_current_liabilities_from_total_equity_and_liabilities"])


def b20_working_capital_calculation_and_concept(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    ca = r.randint(140, 260) * 1000
    cl = r.randint(70, 130) * 1000
    wc = ca - cl

    q = (
        f"{biz} reports Current Assets of {rand_fmt(ca)} and Current Liabilities of {rand_fmt(cl)}. "
        f"Calculate the business's Working Capital (Net Current Assets) and interpret its operational importance."
    )
    c = f"Working Capital = {rand_fmt(wc)}; it represents operating liquidity available to finance day-to-day trade obligations."
    d = [
        f"Working Capital = {rand_fmt(ca + cl)}; it represents the total short-term resources and liabilities combined.",
        f"Working Capital = {rand_fmt(ca)}; it represents the cash readily available without considering creditors.",
        f"Working Capital = {rand_fmt(wc - 20000)}; it represents long-term investments in plant and equipment.",
    ]
    exp = (
        f"Working Capital (Net Current Assets) = Current Assets ({rand_fmt(ca)}) - Current Liabilities ({rand_fmt(cl)}) = {rand_fmt(wc)}.\n"
        f"A positive working capital cushion confirms that short-term liquid assets comfortably exceed debts due within 12 months."
    )
    hint = "Working Capital = Current Assets minus Current Liabilities."
    item = T(q, c, d, exp, hint, build_working_capital_breakdown_svg(seed, ca, cl, int(ca * 0.45), int(ca * 0.35), int(ca * 0.2)))
    return finish(seed, 20, "20_working_capital_calculation_and_concept", item, "multiple_choice", ["misconception_adding_current_liabilities_to_current_assets"])


def b21_note_3_tangible_assets_format_and_columns(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)

    q = (
        f"In preparing Note 3 (Tangible / Fixed Assets) for {biz}, which asset classes must be shown in "
        f"distinct columns according to standard South African CAPS practice?"
    )
    c = "Land and buildings, Vehicles, Equipment, and Total."
    d = [
        "Trading stock, Debtors control, Bank, and Total.",
        "Mortgage loan, Creditors control, Capital, and Total.",
        "Consumable stores, Petty cash, Retained income, and Total.",
    ]
    exp = (
        f"Note 3 to the financial statements details tangible non-current asset movements across the columns: "
        f"Land and buildings, Vehicles, Equipment, and Total."
    )
    hint = "Tangible assets are physical, long-term productive assets."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Vehicles", 250000, 160000, 48000, 85000, 25000))
    return finish(seed, 21, "21_note_3_tangible_assets_format_and_columns", item, "multiple_choice", ["misconception_confusing_tangible_assets_with_inventories"])


def b22_tangible_assets_opening_carrying_value(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    veh_cost = r.randint(180, 280) * 1000
    veh_acc_depr = r.randint(40, 90) * 1000
    veh_cv = veh_cost - veh_acc_depr

    q = (
        f"At the start of the financial year (1 March), the Vehicles account of {biz} had a cost balance "
        f"of {rand_fmt(veh_cost)} and Accumulated Depreciation on Vehicles stood at {rand_fmt(veh_acc_depr)}. "
        f"Calculate the Opening Carrying Value of Vehicles to enter into Note 3."
    )
    c = rand_fmt(veh_cv)
    d = [
        rand_fmt(veh_cost + veh_acc_depr),
        rand_fmt(veh_cost),
        rand_fmt(veh_acc_depr),
    ]
    exp = (
        f"Carrying Value at beginning of year = Cost Price ({rand_fmt(veh_cost)}) - Accumulated Depreciation ({rand_fmt(veh_acc_depr)}) "
        f"= {rand_fmt(veh_cv)}."
    )
    hint = "Carrying Value = Cost minus Accumulated Depreciation."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Vehicles", 200000, veh_cost, veh_acc_depr, 70000, 20000))
    return finish(seed, 22, "22_tangible_assets_opening_carrying_value", item, "single_choice", ["misconception_adding_accumulated_depreciation"])


def b23_tangible_assets_additions_at_cost(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cash_eq = r.randint(25, 65) * 1000
    credit_eq = r.randint(15, 45) * 1000
    tot_additions = cash_eq + credit_eq

    q = (
        f"During the financial year, {biz} bought new computer equipment for {rand_fmt(cash_eq)} paid by EFT (CPJ) "
        f"and office printers for {rand_fmt(credit_eq)} on account from Digital Mart (Creditors Journal). "
        f"What total amount must be recorded as 'Additions at cost' for Equipment in Note 3?"
    )
    c = rand_fmt(tot_additions)
    d = [
        rand_fmt(cash_eq),
        rand_fmt(credit_eq),
        rand_fmt(tot_additions - 5000),
    ]
    exp = (
        f"Additions to tangible assets include all capital acquisitions during the year at cost price, "
        f"whether purchased for cash ({rand_fmt(cash_eq)}) or on credit ({rand_fmt(credit_eq)}) = {rand_fmt(tot_additions)}."
    )
    hint = "Include all asset purchases during the year, cash and credit, at cost price."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Equipment", 220000, 140000, 40000, tot_additions + 50000, 15000))
    return finish(seed, 23, "23_tangible_assets_additions_at_cost", item, "single_choice", ["misconception_omitting_credit_additions_from_tangible_assets"])


def b24_tangible_assets_disposals_at_carrying_value(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cost_disp = r.randint(60, 120) * 1000
    acc_depr_disp = r.randint(25, 55) * 1000
    cv_disp = cost_disp - acc_depr_disp

    q = (
        f"On 31 August, {biz} sold an old delivery bakkie. The vehicle had an original cost of {rand_fmt(cost_disp)} "
        f"and total accumulated depreciation up to the date of disposal was {rand_fmt(acc_depr_disp)}. "
        f"Calculate the amount to record under 'Disposals at carrying value' in Note 3 (Tangible Assets)."
    )
    c = rand_fmt(cv_disp)
    d = [
        rand_fmt(cost_disp),
        rand_fmt(acc_depr_disp),
        rand_fmt(cost_disp + acc_depr_disp),
    ]
    exp = (
        f"Under South African GAAP/CAPS, Note 3 reflects asset disposals at carrying value on disposal date:\n"
        f"Carrying Value = Cost Price ({rand_fmt(cost_disp)}) - Accumulated Depreciation to date ({rand_fmt(acc_depr_disp)}) "
        f"= {rand_fmt(cv_disp)}."
    )
    hint = "Disposals in the movement section of Note 3 are recorded at carrying value."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Vehicles", 260000, 180000, 60000, 75000, 22000))
    return finish(seed, 24, "24_tangible_assets_disposals_at_carrying_value", item, "single_choice", ["misconception_entering_disposals_at_cost_in_note_3"])


def b25_tangible_assets_depreciation_expense(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    eq_cost = r.randint(80, 160) * 1000
    rate_pct = r.choice([10, 15, 20])
    depr_cost = int(eq_cost * rate_pct / 100)

    q = (
        f"{biz} owns office equipment with a cost of {rand_fmt(eq_cost)}. Depreciation is calculated at "
        f"{rate_pct}% per annum on the straight-line (cost price) method. "
        f"No equipment was bought or sold during the financial year. "
        f"Calculate the depreciation expense for the year to enter into Note 3 and the Income Statement."
    )
    c = rand_fmt(depr_cost)
    d = [
        rand_fmt(int(depr_cost * 0.8)),
        rand_fmt(int(depr_cost * 1.2)),
        rand_fmt(int(eq_cost * 0.05)),
    ]
    exp = (
        f"Straight-line (cost price) depreciation:\n"
        f"Depreciation = Cost ({rand_fmt(eq_cost)}) x {rate_pct}% = {rand_fmt(depr_cost)}.\n"
        f"This is recorded as an operating expense in the Income Statement and subtracted in Note 3."
    )
    hint = "Straight-line depreciation = Cost price x rate percentage."
    item = T(q, c, d, exp, hint, build_tangible_assets_note_grid_svg(seed, "Equipment", 240000, 150000, 45000, eq_cost, depr_cost))
    return finish(seed, 25, "25_tangible_assets_depreciation_expense", item, "single_choice", ["misconception_calculating_straight_line_depreciation_on_carrying_value"])


BUILDERS_01_25: Dict[str, Callable[[int, str], Dict[str, Any]]] = {
    "01_income_statement_concept_and_purpose": b01_income_statement_concept_and_purpose,
    "02_sales_turnover_net_calculation": b02_sales_turnover_net_calculation,
    "03_cost_of_sales_and_markup_relationship": b03_cost_of_sales_and_markup_relationship,
    "04_gross_profit_calculation": b04_gross_profit_calculation,
    "05_other_operating_income_recognition": b05_other_operating_income_recognition,
    "06_gross_operating_income_calculation": b06_gross_operating_income_calculation,
    "07_operating_expenses_classification": b07_operating_expenses_classification,
    "08_operating_profit_calculation": b08_operating_profit_calculation,
    "09_interest_income_and_interest_expense_disclosure": b09_interest_income_and_interest_expense_disclosure,
    "10_net_profit_for_the_year_calculation": b10_net_profit_for_the_year_calculation,
    "11_balance_sheet_concept_and_purpose": b11_balance_sheet_concept_and_purpose,
    "12_fundamental_accounting_equation_in_balance_sheet": b12_fundamental_accounting_equation_in_balance_sheet,
    "13_non_current_assets_disclosure": b13_non_current_assets_disclosure,
    "14_current_assets_disclosure": b14_current_assets_disclosure,
    "15_total_assets_calculation_and_validation": b15_total_assets_calculation_and_validation,
    "16_owners_equity_section_disclosure": b16_owners_equity_section_disclosure,
    "17_non_current_liabilities_disclosure": b17_non_current_liabilities_disclosure,
    "18_current_liabilities_disclosure": b18_current_liabilities_disclosure,
    "19_total_equity_and_liabilities_calculation": b19_total_equity_and_liabilities_calculation,
    "20_working_capital_calculation_and_concept": b20_working_capital_calculation_and_concept,
    "21_note_3_tangible_assets_format_and_columns": b21_note_3_tangible_assets_format_and_columns,
    "22_tangible_assets_opening_carrying_value": b22_tangible_assets_opening_carrying_value,
    "23_tangible_assets_additions_at_cost": b23_tangible_assets_additions_at_cost,
    "24_tangible_assets_disposals_at_carrying_value": b24_tangible_assets_disposals_at_carrying_value,
    "25_tangible_assets_depreciation_expense": b25_tangible_assets_depreciation_expense,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

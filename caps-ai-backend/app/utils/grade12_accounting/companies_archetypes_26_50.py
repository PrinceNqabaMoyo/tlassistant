"""Grade 12 Accounting: Companies & Corporate Governance — Archetypes 26 to 50.

Covers:
- Share Capital Schedules & Analysis (26–30)
- Income Tax & Dividends Accounting, Notes 7 & 8 (31–45)
- Corporate Governance, King IV Code & Master Case (46–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 1/01. Companies.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.companies_common import (
    COMPANIES,
    build_audit_opinions_pyramid_svg,
    build_note_7_8_equity_bridge_svg,
    build_share_buyback_split_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 26–30: SHARE CAPITAL SCHEDULES & ANALYSIS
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


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Note 7 Ordinary Share Capital format compilation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    auth_shares = 2000000
    open_shares = 1000000
    open_val = 5000000  # R5.00 avg

    issued_shares = 250000
    issue_price = 7.00
    issue_val = int(issued_shares * issue_price)  # 1 750 000

    tot_before_bb = open_shares + issued_shares   # 1 250 000
    tot_val_before_bb = open_val + issue_val       # 6 750 000
    avg_price = tot_val_before_bb / tot_before_bb  # R5.40

    repurchased_shares = 50000
    repurchased_val = int(repurchased_shares * avg_price)  # 270 000

    close_shares = tot_before_bb - repurchased_shares     # 1 200 000
    close_val = tot_val_before_bb - repurchased_val        # 6 480 000

    q_text = (
        f"**{company}** provided the following share capital details for Note 7 of the financial statements:\n\n"
        f"- Authorised: **{auth_shares:,}** ordinary shares\n"
        f"- Issued on 1 March: **{open_shares:,}** shares valued at **{rand_fmt(open_val)}**\n"
        f"- 1 June: Issued **{issued_shares:,}** new shares at **R{issue_price:.2f}** each ({rand_fmt(issue_val)})\n"
        f"- 1 December: Repurchased **{repurchased_shares:,}** shares at R8.00 each (average issue price **R{avg_price:.2f}**)\n\n"
        f"What are the final **Closing Number of Issued Shares** and **Ordinary Share Capital value** "
        f"to be shown on the Balance Sheet under Note 7?"
    )

    w1_val = tot_val_before_bb - (repurchased_shares * 8.00)  # deducted at R8.00
    w2_val = tot_val_before_bb

    options = [
        f"Issued Shares: {close_shares:,} | Share Capital: {rand_fmt(close_val)}",
        f"Issued Shares: {close_shares:,} | Share Capital: {rand_fmt(w1_val)} (deducted buy-back at market price R8.00)",
        f"Issued Shares: {tot_before_bb:,} | Share Capital: {rand_fmt(w2_val)} (omitted share buy-back)",
        f"Issued Shares: {close_shares:,} | Share Capital: {rand_fmt(close_val + 50000)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Issued Shares: {close_shares:,} | Share Capital: {rand_fmt(close_val)}")

    worked = (
        f"**Compilation of Note 7: Ordinary Share Capital**\n\n"
        f"1. **Authorised**: {auth_shares:,} ordinary shares of no par value\n"
        f"2. **Issued at beginning**: {open_shares:,} shares = {rand_fmt(open_val)}\n"
        f"3. **Issued during year**: +{issued_shares:,} shares @ R{issue_price:.2f} = +{rand_fmt(issue_val)}\n"
        f"4. **Subtotal before buy-back**: {tot_before_bb:,} shares = {rand_fmt(tot_val_before_bb)} (Average = R{avg_price:.2f})\n"
        f"5. **Repurchased during year**: -{repurchased_shares:,} shares @ R{avg_price:.2f} = -{rand_fmt(repurchased_val)}\n"
        f"6. **Issued at end of year**: **{close_shares:,}** shares = **{rand_fmt(close_val)}**."
    )

    hints = make_hints(
        "Deduct the repurchased shares at their weighted average issue price.",
        "Closing Capital = Opening + New Issues - Repurchased at Average.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=close_val)
    return finish("26_note_7_ordinary_share_capital_format", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Multi-tranche share issues and weighted average calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    t1_shares = 400000
    t1_price = 4.00
    t1_val = int(t1_shares * t1_price)  # 1 600 000

    t2_shares = 300000
    t2_price = 6.00
    t2_val = int(t2_shares * t2_price)  # 1 800 000

    t3_shares = 300000
    t3_price = 7.00
    t3_val = int(t3_shares * t3_price)  # 2 100 000

    total_shares = t1_shares + t2_shares + t3_shares  # 1 000 000
    total_val = t1_val + t2_val + t3_val              # 5 500 000
    weighted_avg = total_val / total_shares           # R5.50

    q_text = (
        f"Over three successive capital expansion tranches, **{company}** issued shares as follows:\n\n"
        f"- Tranche 1 (Founding): **{t1_shares:,}** shares at **R{t1_price:.2f}** ({rand_fmt(t1_val)})\n"
        f"- Tranche 2 (Year 2): **{t2_shares:,}** shares at **R{t2_price:.2f}** ({rand_fmt(t2_val)})\n"
        f"- Tranche 3 (Year 4): **{t3_shares:,}** shares at **R{t3_price:.2f}** ({rand_fmt(t3_val)})\n\n"
        f"Calculate the cumulative **Weighted Average Issue Price per share** across all issued shares."
    )

    w1 = (t1_price + t2_price + t3_price) / 3  # simple average R5.67
    w2 = weighted_avg + 0.30
    w3 = t3_price

    options = [
        f"R{weighted_avg:.2f} per share (Total capital {rand_fmt(total_val)} / {total_shares:,} shares)",
        f"R{w1:.2f} per share (Simple arithmetic average error)",
        f"R{w3:.2f} per share (Latest tranche issue price error)",
        f"R{w2:.2f} per share (Rounding error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"R{weighted_avg:.2f} per share (Total capital {rand_fmt(total_val)} / {total_shares:,} shares)")

    worked = (
        f"**Multi-Tranche Weighted Average Calculation**\n\n"
        f"1. **Total Capital** = {rand_fmt(t1_val)} + {rand_fmt(t2_val)} + {rand_fmt(t3_val)} = **{rand_fmt(total_val)}**\n"
        f"2. **Total Shares** = {t1_shares:,} + {t2_shares:,} + {t3_shares:,} = **{total_shares:,}** shares\n"
        f"3. **Weighted Average Issue Price** = {rand_fmt(total_val)} / {total_shares:,} = **R{weighted_avg:.2f} per share**."
    )

    hints = make_hints(
        "Sum the Rand value of all tranches and divide by the total number of shares.",
        "Total Rand Capital / Total Number of Shares = Weighted Average.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, avg_issue_price=weighted_avg)
    return finish("27_multi_tranche_share_issues_weighted_average", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Solvency test calculation: Fair Value of Assets > Liabilities."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    assets_before = r.randint(120, 160) * 100000
    liabilities = r.randint(45, 65) * 100000
    buyback_payout = r.randint(15, 25) * 100000

    assets_after = assets_before - buyback_payout
    solvency_margin = assets_after - liabilities
    is_solvent = solvency_margin > 0

    q_text = (
        f"The directors of **{company}** propose a share buy-back requiring a total cash payout of **{rand_fmt(buyback_payout)}**. "
        f"The company's audited balance sheet reveals:\n\n"
        f"- Fair value of Total Assets: **{rand_fmt(assets_before)}**\n"
        f"- Total Liabilities (Current and Non-Current): **{rand_fmt(liabilities)}**\n\n"
        f"Evaluate the **Solvency Test** under Section 4 of the Companies Act after accounting for the buy-back payout."
    )

    ans_str = (
        f"Solvent: Assets after payout ({rand_fmt(assets_after)}) exceed Liabilities ({rand_fmt(liabilities)}) by a margin of {rand_fmt(solvency_margin)}."
        if is_solvent
        else f"Insolvent: Liabilities ({rand_fmt(liabilities)}) exceed Assets after payout ({rand_fmt(assets_after)})."
    )

    options = [
        ans_str,
        f"Insolvent: Total liabilities exceed the buy-back payout.",
        f"Solvent: Solvency is evaluated before deducting the buy-back cash payment.",
        f"Solvent: Any company listed on the JSE is automatically deemed solvent by law.",
    ]
    r.shuffle(options)
    ans_idx = options.index(ans_str)

    worked = (
        f"**Solvency Test Evaluation (Section 4, Companies Act)**\n\n"
        f"1. **Assets after Payout**: {rand_fmt(assets_before)} - {rand_fmt(buyback_payout)} = **{rand_fmt(assets_after)}**\n"
        f"2. **Total Liabilities**: **{rand_fmt(liabilities)}**\n"
        f"3. **Solvency Margin**: {rand_fmt(assets_after)} - {rand_fmt(liabilities)} = **{rand_fmt(solvency_margin)}**\n"
        f"4. **Conclusion**: Since assets after the distribution exceed liabilities, the company satisfies the statutory Solvency Test."
    )

    hints = make_hints(
        "Subtract the buy-back cash payment from total assets.",
        "Compare remaining assets against total liabilities.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=solvency_margin)
    return finish("28_solvency_test_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Liquidity test calculation: 12-month cash obligations feasibility."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    operating_cashflow = r.randint(35, 55) * 100000
    cash_balance = r.randint(15, 25) * 100000
    total_liquidity = operating_cashflow + cash_balance

    current_debts_12m = r.randint(25, 40) * 100000
    buyback_payout = r.randint(10, 18) * 100000
    total_commitments = current_debts_12m + buyback_payout
    surplus_liquidity = total_liquidity - total_commitments

    q_text = (
        f"In evaluating the **Liquidity Test** for a share repurchase of **{rand_fmt(buyback_payout)}**, **{company}** forecasts:\n\n"
        f"- Current cash and bank balance: **{rand_fmt(cash_balance)}**\n"
        f"- Forecasted operating cash inflows over next 12 months: **{rand_fmt(operating_cashflow)}**\n"
        f"- Trade debts, taxes, and loan repayments falling due within 12 months: **{rand_fmt(current_debts_12m)}**\n\n"
        f"Determine if the company satisfies the statutory **Liquidity Test**."
    )

    ans_str = f"Satisfied: Total available funds ({rand_fmt(total_liquidity)}) exceed 12-month obligations and buy-back ({rand_fmt(total_commitments)}) with a safety buffer of {rand_fmt(surplus_liquidity)}."

    options = [
        ans_str,
        f"Failed: The buy-back must be funded purely from cash on hand without considering operating cash inflows.",
        f"Failed: The company must hold at least double its annual liabilities in liquid gold reserves.",
        f"Satisfied: Liquidity tests are required only when issuing new shares, not when repurchasing shares.",
    ]
    r.shuffle(options)
    ans_idx = options.index(ans_str)

    worked = (
        f"**Liquidity Test Evaluation**\n\n"
        f"1. **Total Available Cash Resources**: Cash Balance ({rand_fmt(cash_balance)}) + Forecasted 12m Cash Inflows ({rand_fmt(operating_cashflow)}) = **{rand_fmt(total_liquidity)}**\n"
        f"2. **Total 12-Month Commitments**: Operational Debts ({rand_fmt(current_debts_12m)}) + Buy-Back Payout ({rand_fmt(buyback_payout)}) = **{rand_fmt(total_commitments)}**\n"
        f"3. **Liquidity Buffer**: {rand_fmt(total_liquidity)} - {rand_fmt(total_commitments)} = **+{rand_fmt(surplus_liquidity)}**\n"
        f"4. The company will be able to pay its debts in the ordinary course of business for 12 months."
    )

    hints = make_hints(
        "Add existing cash to forecasted cash inflows.",
        "Compare total cash resources against 12-month debt commitments plus the buyback payout.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company)
    return finish("29_liquidity_test_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Effect of share buy-back on Net Asset Value (NAV) per share and EPS."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    net_profit = 2400000
    shares_before = 1000000
    eps_before = net_profit / shares_before  # R2.40

    shares_repurchased = 200000
    shares_after = shares_before - shares_repurchased  # 800 000
    eps_after = net_profit / shares_after  # R3.00

    q_text = (
        f"**{company}** earned a steady Net Profit after Tax of **{rand_fmt(net_profit)}**. "
        f"The company had **{shares_before:,}** issued shares. To optimize its capital structure, "
        f"the company repurchased **{shares_repurchased:,}** shares on the first day of the new financial year.\n\n"
        f"Assuming net profit remains unchanged at {rand_fmt(net_profit)}, calculate the **Earnings Per Share (EPS)** "
        f"before and after the share buy-back."
    )

    w1_eps = eps_before - 0.40
    w2_eps = eps_after + 1.00

    options = [
        f"Before Buy-Back: R{eps_before:.2f} per share | After Buy-Back: R{eps_after:.2f} per share (EPS increases by 25%)",
        f"Before Buy-Back: R{eps_after:.2f} per share | After Buy-Back: R{eps_before:.2f} per share (EPS decreases)",
        f"Before Buy-Back: R{eps_before:.2f} per share | After Buy-Back: R{w1_eps:.2f} per share (Calculation error)",
        f"Before Buy-Back: R{eps_before:.2f} per share | After Buy-Back: R{eps_before:.2f} per share (EPS is unaffected by share quantity)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Before Buy-Back: R{eps_before:.2f} per share | After Buy-Back: R{eps_after:.2f} per share (EPS increases by 25%)"
    )

    worked = (
        f"**Effect of Share Buy-Back on EPS**\n\n"
        f"1. **EPS Before**: Net Profit ({rand_fmt(net_profit)}) / {shares_before:,} shares = **R{eps_before:.2f} per share**\n"
        f"2. **EPS After**: Net Profit ({rand_fmt(net_profit)}) / {shares_after:,} shares = **R{eps_after:.2f} per share**\n"
        f"3. **Financial Rationale**: Reducing the share count concentrates earnings among fewer remaining shares, boosting EPS and return on equity (ROE)."
    )

    hints = make_hints(
        "Earnings Per Share (EPS) = Net Profit after Tax / Number of Issued Shares.",
        "When shares are repurchased, the denominator decreases, causing EPS to rise.",
        worked,
    )

    d_spec = build_share_buyback_split_svg(r, company_name=company, shares_repurchased=shares_repurchased)
    return finish("30_share_buyback_effect_on_eps_and_nav", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–45: INCOME TAX & DIVIDENDS ACCOUNTING, NOTES 7 & 8
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Income tax for companies: standard 27% corporate tax rate calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    net_profit_before_tax = r.randint(15, 35) * 100000
    tax_rate = 27  # South African statutory corporate tax rate
    tax_expense = int(net_profit_before_tax * (tax_rate / 100))
    net_profit_after_tax = net_profit_before_tax - tax_expense

    q_text = (
        f"The audited draft Statement of Comprehensive Income of **{company}** shows a "
        f"**Net Profit before Tax** of **{rand_fmt(net_profit_before_tax)}** for the year ended 28 February. "
        f"The statutory corporate income tax rate is **{tax_rate}%**.\n\n"
        f"Calculate the **Income Tax Expense for the year** and the resulting **Net Profit after Tax**."
    )

    w1_tax = int(net_profit_before_tax * 0.28)  # old 28% rate
    w2_tax = tax_expense + 15000

    options = [
        f"Income Tax Expense: {rand_fmt(tax_expense)} | Net Profit after Tax: {rand_fmt(net_profit_after_tax)}",
        f"Income Tax Expense: {rand_fmt(w1_tax)} | Net Profit after Tax: {rand_fmt(net_profit_before_tax - w1_tax)} (calculated at legacy 28% rate)",
        f"Income Tax Expense: {rand_fmt(net_profit_after_tax)} | Net Profit after Tax: {rand_fmt(tax_expense)} (values inverted)",
        f"Income Tax Expense: {rand_fmt(w2_tax)} | Net Profit after Tax: {rand_fmt(net_profit_after_tax - 15000)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Income Tax Expense: {rand_fmt(tax_expense)} | Net Profit after Tax: {rand_fmt(net_profit_after_tax)}")

    worked = (
        f"**Calculation of Corporate Income Tax**\n\n"
        f"1. **Income Tax Expense**: {rand_fmt(net_profit_before_tax)} x {tax_rate}% = **{rand_fmt(tax_expense)}**\n"
        f"2. **Net Profit after Tax**: {rand_fmt(net_profit_before_tax)} - {rand_fmt(tax_expense)} = **{rand_fmt(net_profit_after_tax)}**\n"
        f"3. **Journal Entry**: Debit Income Tax Expense {rand_fmt(tax_expense)} | Credit SARS: Income Tax {rand_fmt(tax_expense)}."
    )

    hints = make_hints(
        "Multiply Net Profit before Tax by the 27% tax rate.",
        "Subtract tax expense from Net Profit before Tax to find Net Profit after Tax.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=net_profit_after_tax)
    return finish("31_income_tax_expense_corporate_rate_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Provisional tax payments (1st provisional August, 2nd provisional February)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    p1 = r.randint(25, 45) * 10000
    p2 = r.randint(30, 50) * 10000
    total_provisional = p1 + p2

    q_text = (
        f"In compliance with the Tax Administration Act, **{company}** made two provisional tax payments to SARS:\n\n"
        f"- 1st Provisional Tax payment (31 August): **{rand_fmt(p1)}**\n"
        f"- 2nd Provisional Tax payment (28 February): **{rand_fmt(p2)}**\n\n"
        f"What is the **Total Provisional Tax** paid during the year and what is its ledger classification "
        f"in the **SARS: Income Tax** account?"
    )

    options = [
        f"Total: {rand_fmt(total_provisional)} | Debited to the SARS: Income Tax account via Cash Payments Journal (reducing tax liability).",
        f"Total: {rand_fmt(total_provisional)} | Credited to the SARS: Income Tax account as an expense.",
        f"Total: {rand_fmt(p1)} | Only the 1st provisional payment is recorded in the General Ledger.",
        f"Total: {rand_fmt(total_provisional)} | Debited directly to Ordinary Share Capital.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Total: {rand_fmt(total_provisional)} | Debited to the SARS: Income Tax account via Cash Payments Journal (reducing tax liability)."
    )

    worked = (
        f"**Provisional Tax Payments to SARS**\n\n"
        f"1. **Total Provisional Tax Paid**: {rand_fmt(p1)} + {rand_fmt(p2)} = **{rand_fmt(total_provisional)}**\n"
        f"2. **Ledger Treatment**:\n"
        f"   - Payment is made via CPJ: **Credit Bank** (cash outflow)\n"
        f"   - **Debit SARS: Income Tax** (settling tax obligation in advance)\n"
        f"3. Provisional tax is an advance installment, not an expense itself; it is matched against the annual assessed tax expense."
    )

    hints = make_hints(
        "Add the two provisional tax payments together.",
        "Paying cash to SARS reduces Bank and debits the SARS Income Tax account.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("32_provisional_tax_payments_and_ledger_entry", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Year-end assessed income tax expense calculation."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_owing_to_sars = 15000  # credit balance
    provisional_paid = 380000   # debit Bank
    actual_tax_expense = 420000 # credit SARS Income Tax
    net_owing_end = actual_tax_expense + open_owing_to_sars - provisional_paid  # 55 000

    q_text = (
        f"The records of **{company}** for the financial year reflect:\n\n"
        f"- Balance owed to SARS on 1 March (Opening credit balance): **{rand_fmt(open_owing_to_sars)}**\n"
        f"- Total provisional tax payments made during the year: **{rand_fmt(provisional_paid)}**\n"
        f"- Assessed income tax expense for the year per Income Statement: **{rand_fmt(actual_tax_expense)}**\n\n"
        f"Calculate the **Final Balance owed to SARS** on 28 February to be disclosed under Trade and Other Payables."
    )

    w1 = actual_tax_expense - provisional_paid  # omitted opening balance
    w2 = actual_tax_expense + provisional_paid
    w3 = net_owing_end + 10000

    options = [
        f"{rand_fmt(net_owing_end)} (Owed to SARS — Current Liability)",
        f"{rand_fmt(w1)} (omitted opening tax balance owing)",
        f"{rand_fmt(w2)} (added payments to expense)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(net_owing_end)} (Owed to SARS — Current Liability)")

    worked = (
        f"**SARS: Income Tax Balance Reconciliation**\n\n"
        f"1. **Opening Balance (Cr - Owed)**: {rand_fmt(open_owing_to_sars)}\n"
        f"2. **Add: Income Tax Expense for Year (Cr)**: +{rand_fmt(actual_tax_expense)}\n"
        f"3. **Total Tax Obligation**: {rand_fmt(open_owing_to_sars + actual_tax_expense)}\n"
        f"4. **Less: Provisional Tax Payments (Dr - Bank)**: -{rand_fmt(provisional_paid)}\n"
        f"5. **Closing Balance (Cr)** = **{rand_fmt(net_owing_end)}** (Current Liability in Note 9)."
    )

    hints = make_hints(
        "Credit SARS with opening liability and current year tax expense.",
        "Debit SARS with provisional tax payments made.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("33_year_end_assessed_income_tax_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: SARS Income Tax General Ledger T-account (opening balance, provisional payments, assessed expense, closing balance)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_refund_due = 12000  # debit balance (SARS owed company)
    prov_payments = 280000   # debit Bank
    tax_expense = 260000     # credit Income Tax
    close_refund_due = (open_refund_due + prov_payments) - tax_expense  # 32 000 (debit balance)

    q_text = (
        f"In the General Ledger of **{company}**, the **SARS: Income Tax** account shows:\n\n"
        f"- 1 March: Debit balance (refund due from SARS): **{rand_fmt(open_refund_due)}**\n"
        f"- Provisional tax payments made during the year (Bank): **{rand_fmt(prov_payments)}**\n"
        f"- Income tax expense assessed for the year: **{rand_fmt(tax_expense)}**\n\n"
        f"Determine the **Closing Balance** of the SARS: Income Tax account and its Balance Sheet disclosure."
    )

    w1 = tax_expense - prov_payments
    w2 = close_refund_due + 10000
    w3 = prov_payments - tax_expense

    options = [
        f"Debit balance of {rand_fmt(close_refund_due)} (Current Asset under Trade and Other Receivables — refund due from SARS)",
        f"Credit balance of {rand_fmt(close_refund_due)} (Current Liability under Trade and Other Payables)",
        f"Credit balance of {rand_fmt(w1)} (omitted opening debit balance)",
        f"Debit balance of {rand_fmt(w3)} (omitted opening refund balance)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Debit balance of {rand_fmt(close_refund_due)} (Current Asset under Trade and Other Receivables — refund due from SARS)"
    )

    worked = (
        f"**SARS: Income Tax Ledger Account (Debit Balance)**\n\n"
        f"1. **Debit side (Payments & Prior Refund)**:\n"
        f"   - Opening balance (Dr): {rand_fmt(open_refund_due)}\n"
        f"   - Bank (Provisional payments Dr): {rand_fmt(prov_payments)}\n"
        f"   - Total Debit side: {rand_fmt(open_refund_due + prov_payments)}\n"
        f"2. **Credit side (Tax Expense Incurred)**:\n"
        f"   - Income Tax expense (Cr): {rand_fmt(tax_expense)}\n"
        f"3. **Closing Balance**: {rand_fmt(open_refund_due + prov_payments)} - {rand_fmt(tax_expense)} = **{rand_fmt(close_refund_due)} (Debit Balance)**\n"
        f"4. **Disclosure**: Current Asset in Note 6 (Trade and other receivables)."
    )

    hints = make_hints(
        "A debit balance in SARS Income Tax means the company has overpaid tax.",
        "Overpaid tax is an asset (receivable from SARS).",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("34_sars_income_tax_ledger_taccount_debit_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: SARS Income Tax closing classification: Current Asset vs Current Liability."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"At financial year-end, under what precise circumstances will the **SARS: Income Tax** balance be classified as a "
        f"**Current Asset (Trade and Other Receivables - Note 6)** versus a **Current Liability (Trade and Other Payables - Note 9)**?"
    )

    options = [
        "If provisional tax payments made exceed the final assessed income tax liability, SARS owes the company a refund (Debit balance = Current Asset); if assessed tax exceeds payments made, the company owes SARS (Credit balance = Current Liability).",
        "It is always classified as a Current Liability under Trade and Other Payables because corporate taxes can never be an asset under IFRS.",
        "It is classified as a Non-Current Tangible Asset in Note 3 whenever the company plans to settle its final assessment in the next financial year.",
        "It is deducted directly from Ordinary Share Capital in Note 7 to reduce issued shareholders' equity at the end of the financial year.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "If provisional tax payments made exceed the final assessed income tax liability, SARS owes the company a refund (Debit balance = Current Asset); if assessed tax exceeds payments made, the company owes SARS (Credit balance = Current Liability)."
    )

    worked = (
        f"**SARS: Income Tax Balance Classification**\n\n"
        f"- **Debit Balance (Current Asset)**: Total provisional tax payments > Total tax liability. SARS owes the company a refund -> Note 6 (Trade & other receivables).\n"
        f"- **Credit Balance (Current Liability)**: Total tax liability > Total payments made. Company owes SARS -> Note 9 (Trade & other payables).\n"
        f"- CAPS Rule: Must be clearly disclosed on the face of the Balance Sheet or in the relevant note."
    )

    hints = make_hints(
        "Who owes whom? If SARS owes the company, it's an asset.",
        "If the company owes SARS, it's a liability.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("35_sars_income_tax_closing_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Difference between Accounting Profit before tax and Taxable Income."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    accounting_profit = 1500000
    disallowed_fines = 50000     # add back
    tax_exempt_dividend = 80000  # deduct
    taxable_income = accounting_profit + disallowed_fines - tax_exempt_dividend  # 1 470 000
    tax_at_27 = int(taxable_income * 0.27)

    q_text = (
        f"In preparing tax returns for **{company}**, the tax accountant notes:\n\n"
        f"- Net Accounting Profit before Tax: **{rand_fmt(accounting_profit)}**\n"
        f"- Traffic and environmental fines (disallowed expense by SARS): **{rand_fmt(disallowed_fines)}**\n"
        f"- Local dividend income received (exempt from corporate income tax): **{rand_fmt(tax_exempt_dividend)}**\n\n"
        f"Calculate the **Taxable Income** and the resulting **Income Tax at 27%**."
    )

    w1_taxable = accounting_profit + disallowed_fines + tax_exempt_dividend
    w2_taxable = accounting_profit - disallowed_fines

    options = [
        f"Taxable Income: {rand_fmt(taxable_income)} | Tax @ 27%: {rand_fmt(tax_at_27)}",
        f"Taxable Income: {rand_fmt(w1_taxable)} | Tax @ 27%: {rand_fmt(int(w1_taxable * 0.27))} (added exempt income)",
        f"Taxable Income: {rand_fmt(w2_taxable)} | Tax @ 27%: {rand_fmt(int(w2_taxable * 0.27))} (deducted fines)",
        f"Taxable Income: {rand_fmt(accounting_profit)} | Tax @ 27%: {rand_fmt(int(accounting_profit * 0.27))} (no tax adjustments)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Taxable Income: {rand_fmt(taxable_income)} | Tax @ 27%: {rand_fmt(tax_at_27)}")

    worked = (
        f"**Reconciliation of Accounting Profit to Taxable Income**\n\n"
        f"1. **Accounting Profit before Tax**: {rand_fmt(accounting_profit)}\n"
        f"2. **Add back: Disallowed Expenses (Fines)**: +{rand_fmt(disallowed_fines)}\n"
        f"3. **Deduct: Exempt Income (Dividends)**: -{rand_fmt(tax_exempt_dividend)}\n"
        f"4. **Taxable Income** = **{rand_fmt(taxable_income)}**\n"
        f"5. **Tax at 27%** = {rand_fmt(taxable_income)} x 27% = **{rand_fmt(tax_at_27)}**."
    )

    hints = make_hints(
        "Fines are not tax deductible, so they are added back.",
        "Dividend income is tax-exempt in South Africa, so it is deducted.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("36_accounting_profit_vs_taxable_income_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Interim dividends declared and paid during the financial year."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1200000
    interim_dps_cents = r.choice([25, 30, 40, 50])
    interim_div_total = int(issued_shares * (interim_dps_cents / 100))

    q_text = (
        f"On 31 August, the Board of Directors of **{company}** declared and paid an **interim dividend** of "
        f"**{interim_dps_cents} cents per share** on all **{issued_shares:,}** issued ordinary shares.\n\n"
        f"What was the total interim dividend paid, and how is it disclosed in the financial statements?"
    )

    options = [
        f"Total: {rand_fmt(interim_div_total)} | Disclosed as a deduction under Ordinary Dividends in Note 8 (Retained Income) and an outflow under Operating Activities in the Cash Flow Statement.",
        f"Total: {rand_fmt(interim_div_total)} | Disclosed as an operating expense under Administration costs in the Income Statement.",
        f"Total: {rand_fmt(interim_div_total)} | Disclosed as a Non-Current Liability on the Balance Sheet.",
        f"Total: {rand_fmt(interim_div_total * 2)} | Disclosed as an addition to Ordinary Share Capital in Note 7.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Total: {rand_fmt(interim_div_total)} | Disclosed as a deduction under Ordinary Dividends in Note 8 (Retained Income) and an outflow under Operating Activities in the Cash Flow Statement."
    )

    worked = (
        f"**Accounting for Interim Dividends**\n\n"
        f"1. **Calculation**: {issued_shares:,} shares x R{interim_dps_cents / 100:.2f} = **{rand_fmt(interim_div_total)}**\n"
        f"2. **Double Entry on Payment**:\n"
        f"   - **Debit**: Ordinary Dividends (transferred to Retained Income Note 8)\n"
        f"   - **Credit**: Bank (cash paid)\n"
        f"3. Dividends are distributions of profit, NOT business operating expenses."
    )

    hints = make_hints(
        "Multiply the number of shares by the dividend in Rands (cents / 100).",
        "Dividends reduce Retained Income; they are not Income Statement expenses.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=interim_div_total * 3)
    return finish("37_interim_dividends_calculation_and_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Final dividends recommended by directors and declared at year-end."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1500000
    final_dps_cents = r.choice([35, 45, 55, 60])
    final_div_total = int(issued_shares * (final_dps_cents / 100))

    q_text = (
        f"At the financial year-end on 28 February, the directors of **{company}** declared a **final ordinary dividend** of "
        f"**{final_dps_cents} cents per share** on the **{issued_shares:,}** issued shares. The dividend will be paid on 15 April.\n\n"
        f"Calculate the **Final Dividend Declared** and state its double entry in the General Ledger on 28 February."
    )

    options = [
        f"Total: {rand_fmt(final_div_total)} | Debit Ordinary Dividends (Note 8 Retained Income) {rand_fmt(final_div_total)} | Credit Shareholders for Dividends (Current Liability) {rand_fmt(final_div_total)}.",
        f"Total: {rand_fmt(final_div_total)} | Debit Bank {rand_fmt(final_div_total)} | Credit Ordinary Dividends {rand_fmt(final_div_total)}.",
        f"Total: {rand_fmt(final_div_total)} | Debit Income Statement {rand_fmt(final_div_total)} | Credit Trade Creditors {rand_fmt(final_div_total)}.",
        f"No entry is made until the cash is physically paid on 15 April.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Total: {rand_fmt(final_div_total)} | Debit Ordinary Dividends (Note 8 Retained Income) {rand_fmt(final_div_total)} | Credit Shareholders for Dividends (Current Liability) {rand_fmt(final_div_total)}."
    )

    worked = (
        f"**Final Dividend Declared at Year-End**\n\n"
        f"1. **Calculation**: {issued_shares:,} shares x R{final_dps_cents / 100:.2f} = **{rand_fmt(final_div_total)}**\n"
        f"2. **Accrual Double Entry on 28 February**:\n"
        f"   - **Debit**: Ordinary Dividends (reduces Retained Income in Note 8): {rand_fmt(final_div_total)}\n"
        f"   - **Credit**: Shareholders for Dividends (Current Liability in Note 9): {rand_fmt(final_div_total)}\n"
        f"3. Obligation exists at year-end because the declaration creates a legally binding liability."
    )

    hints = make_hints(
        "Multiply the number of shares by the final dividend per share.",
        "Credit Shareholders for Dividends because the dividend is declared but unpaid at year-end.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=final_div_total * 4)
    return finish("38_final_dividends_declared_accrual_entry", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Shareholders for Dividends General Ledger T-account (opening, declared, paid, closing liability)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_owing = 180000   # credit balance (prior final dividend unpaid at start)
    final_declared = 320000 # credit Ordinary Dividends
    interim_declared = 200000
    # During the year, the opening dividend was paid plus the interim dividend was paid
    div_paid = open_owing + interim_declared  # 380 000 (Dr Shareholders for Dividends, Cr Bank)
    close_owing = final_declared  # 320 000

    q_text = (
        f"The records of **{company}** reflect the following dividend information:\n\n"
        f"- Balance of Shareholders for Dividends on 1 March: **{rand_fmt(open_owing)}**\n"
        f"- Interim dividend paid during the year: **{rand_fmt(interim_declared)}**\n"
        f"- Final dividend declared at year-end on 28 February: **{rand_fmt(final_declared)}**\n"
        f"- The opening dividend owing on 1 March was settled in full during the year.\n\n"
        f"What was the **Total Cash Paid for Dividends** during the year and the **Closing Balance of Shareholders for Dividends**?"
    )

    w1_paid = open_owing + final_declared
    w2_paid = interim_declared + final_declared

    options = [
        f"Cash Paid: {rand_fmt(div_paid)} | Closing Liability: {rand_fmt(close_owing)}",
        f"Cash Paid: {rand_fmt(w1_paid)} | Closing Liability: {rand_fmt(interim_declared)}",
        f"Cash Paid: {rand_fmt(w2_paid)} | Closing Liability: {rand_fmt(open_owing)}",
        f"Cash Paid: {rand_fmt(final_declared)} | Closing Liability: {rand_fmt(open_owing)}",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"Cash Paid: {rand_fmt(div_paid)} | Closing Liability: {rand_fmt(close_owing)}")

    worked = (
        f"**Shareholders for Dividends Ledger Reconciliation**\n\n"
        f"1. **Cash Paid during Year**:\n"
        f"   - Prior year final dividend settled: {rand_fmt(open_owing)}\n"
        f"   - Current year interim dividend paid: {rand_fmt(interim_declared)}\n"
        f"   - **Total Dividends Paid in Cash** = {rand_fmt(div_paid)} (reflected in Cash Flow Statement)\n"
        f"2. **Closing Liability at Year-End**:\n"
        f"   - Represents only the unpaid **Final Dividend Declared** = **{rand_fmt(close_owing)}** (disclosed in Note 9 Trade and Other Payables)."
    )

    hints = make_hints(
        "Cash paid = Prior year final dividend + Current year interim dividend.",
        "Closing liability = Unpaid final dividend declared at year-end.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("39_shareholders_for_dividends_ledger_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Shareholders for Dividends closing balance classification (Current Liability)."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    div_owing = r.randint(25, 65) * 10000

    q_text = (
        f"At financial year-end, the credit balance of **Shareholders for Dividends** is **{rand_fmt(div_owing)}**. "
        f"Where and under what classification must this amount be disclosed in the **Statement of Financial Position (Balance Sheet)**?"
    )

    options = [
        f"Disclosed as a Current Liability under Trade and Other Payables (Note 9) because it is a statutory obligation payable within 12 months.",
        f"Disclosed as an addition to Retained Income under Shareholders' Equity (Note 8).",
        f"Disclosed as a Current Asset under Trade and Other Receivables (Note 6).",
        f"Disclosed as a Non-Current Liability under Long-Term Borrowings.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Disclosed as a Current Liability under Trade and Other Payables (Note 9) because it is a statutory obligation payable within 12 months."
    )

    worked = (
        f"**Balance Sheet Disclosure of Shareholders for Dividends**\n\n"
        f"- **Nature**: Declaring a dividend creates an enforceable debt owing to shareholders.\n"
        f"- **Timing**: Typically paid out within 30 to 60 days following the financial year-end.\n"
        f"- **Classification**: **Current Liability** in Note 9 (Trade and Other Payables).\n"
        f"- **Impact**: Reduces working capital (Net Current Assets)."
    )

    hints = make_hints(
        "Is declared but unpaid dividend an asset or a liability?",
        "It is money owed to shareholders payable within 12 months, so it is a Current Liability.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("40_shareholders_for_dividends_closing_classification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Dividends per share (DPS) calculation and dividend payout ratio."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    issued_shares = 1000000
    eps = 4.00  # R4.00 earnings per share
    interim_div = 1.00
    final_div = 1.40
    total_dps = interim_div + final_div  # R2.40
    payout_ratio = (total_dps / eps) * 100  # 60.0%

    q_text = (
        f"For the financial year ended 28 February, **{company}** reports:\n\n"
        f"- Earnings per share (EPS): **R{eps:.2f}**\n"
        f"- Interim dividend paid: **R{interim_div:.2f}** per share\n"
        f"- Final dividend declared: **R{final_div:.2f}** per share\n\n"
        f"Calculate the **Dividends Per Share (DPS)** and the **Dividend Payout Ratio**."
    )

    w1_dps = interim_div
    w2_ratio = (eps / total_dps) * 100

    options = [
        f"DPS: R{total_dps:.2f} per share | Dividend Payout Ratio: {pct_fmt(payout_ratio)}",
        f"DPS: R{w1_dps:.2f} per share | Dividend Payout Ratio: 25.0% (omitted final dividend)",
        f"DPS: R{total_dps:.2f} per share | Dividend Payout Ratio: {pct_fmt(w2_ratio)} (inverted ratio)",
        f"DPS: R{final_div:.2f} per share | Dividend Payout Ratio: 35.0% (omitted interim dividend)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"DPS: R{total_dps:.2f} per share | Dividend Payout Ratio: {pct_fmt(payout_ratio)}")

    worked = (
        f"**DPS and Dividend Payout Ratio**\n\n"
        f"1. **Dividends Per Share (DPS)** = Interim (R{interim_div:.2f}) + Final (R{final_div:.2f}) = **R{total_dps:.2f} per share**\n"
        f"2. **Dividend Payout Ratio** = (DPS / EPS) x 100 = (R{total_dps:.2f} / R{eps:.2f}) x 100 = **{pct_fmt(payout_ratio)}**\n"
        f"3. **Interpretation**: The company returns {pct_fmt(payout_ratio)} of its net profits to shareholders as dividends, retaining the remaining {100 - payout_ratio:.0f}% for reinvestment."
    )

    hints = make_hints(
        "DPS = Interim Dividend per share + Final Dividend per share.",
        "Payout Ratio = (DPS / EPS) x 100.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("41_dividends_per_share_and_payout_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Compiling Note 8 Retained Income format."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_ri = 1200000
    npat = 1850000
    interim_div = 400000
    final_div = 600000
    total_div = interim_div + final_div  # 1 000 000
    buyback_premium = 150000
    close_ri = open_ri + npat - total_div - buyback_premium  # 1 900 000

    q_text = (
        f"**{company}** extracts the following figures to compile **Note 8: Retained Income** on 28 February:\n\n"
        f"- Retained Income balance on 1 March: **{rand_fmt(open_ri)}**\n"
        f"- Net Profit after Tax for the year: **{rand_fmt(npat)}**\n"
        f"- Interim dividend paid: **{rand_fmt(interim_div)}**\n"
        f"- Final dividend declared: **{rand_fmt(final_div)}**\n"
        f"- Share buy-back premium above weighted average issue price: **{rand_fmt(buyback_premium)}**\n\n"
        f"Calculate the **Closing Balance of Retained Income** to be disclosed on the Balance Sheet."
    )

    w1 = open_ri + npat - total_div  # omitted buyback premium
    w2 = open_ri + npat - interim_div - buyback_premium  # omitted final dividend
    w3 = close_ri + 20000

    options = [
        f"{rand_fmt(close_ri)}",
        f"{rand_fmt(w1)} (omitted share buy-back premium deduction)",
        f"{rand_fmt(w2)} (omitted final dividend declaration)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(close_ri)}")

    worked = (
        f"**Compilation of Note 8: Retained Income**\n\n"
        f"- Balance at beginning of year: {rand_fmt(open_ri)}\n"
        f"- Add: Net Profit after Tax: +{rand_fmt(npat)}\n"
        f"- Less: Ordinary Dividends: -{rand_fmt(total_div)}\n"
        f"  * Interim dividend: {rand_fmt(interim_div)}\n"
        f"  * Final dividend: {rand_fmt(final_div)}\n"
        f"- Less: Share buy-back premium: -{rand_fmt(buyback_premium)}\n"
        f"- **Balance at end of year** = **{rand_fmt(close_ri)}**."
    )

    hints = make_hints(
        "Add Net Profit after Tax to opening Retained Income.",
        "Deduct total dividends (interim + final) and the share buy-back premium.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=close_ri)
    return finish("42_note_8_retained_income_format_compilation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Relationship between Income Statement profit and Note 8 Retained Income."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"How does the **Net Profit after Tax** from the Statement of Comprehensive Income (Income Statement) "
        f"integrate with **Note 8: Retained Income** and the **Balance Sheet** of **{company}**?"
    )

    options = [
        "Net Profit after Tax is transferred as an addition to Note 8 (Retained Income), increasing shareholders' equity; after deducting ordinary dividends and buy-back premiums, the remaining retained profit strengthens the company's capital base.",
        "Net Profit after Tax is credited directly to the Bank ledger account as an immediate cash deposit available for operating expenses.",
        "Net Profit after Tax is added to Non-Current Liabilities on the Balance Sheet as a long-term statutory debt owed to the JSE.",
        "Net Profit after Tax is closed off to zero in the Income Statement and has zero cumulative effect on Shareholders' Equity.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Net Profit after Tax is transferred as an addition to Note 8 (Retained Income), increasing shareholders' equity; after deducting ordinary dividends and buy-back premiums, the remaining retained profit strengthens the company's capital base."
    )

    worked = (
        f"**Profit Flow into Retained Income & Balance Sheet**\n\n"
        f"1. **Income Statement**: Calculates Net Profit after Tax (Revenue - Expenses - Tax).\n"
        f"2. **Note 8 (Retained Income)**: Receives Net Profit after Tax as an inflow (+).\n"
        f"3. **Appropriation**: Directors distribute part as dividends and retain the balance.\n"
        f"4. **Balance Sheet**: Closing Retained Income is summed with Share Capital to form Total Shareholders' Equity."
    )

    hints = make_hints(
        "Where does the profit go after taxes are calculated?",
        "Profit flows into Retained Income (equity), where dividends are deducted.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company)
    return finish("43_profit_flow_income_statement_to_retained_income", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Reconstructing missing figures in Note 8 Retained Income."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    open_ri = 1500000
    close_ri = 2200000
    total_div = 850000
    buyback_prem = 150000

    # close_ri = open_ri + NPAT - total_div - buyback_prem
    # NPAT = close_ri - open_ri + total_div + buyback_prem
    npat = close_ri - open_ri + total_div + buyback_prem  # 1 700 000
    npbt = int(npat / 0.73)  # at 27% tax rate

    q_text = (
        f"An incomplete Note 8 for **{company}** reveals:\n\n"
        f"- Retained Income on 1 March: **{rand_fmt(open_ri)}**\n"
        f"- Net Profit after Tax: **?**\n"
        f"- Ordinary dividends (interim and final): **{rand_bracket_fmt(total_div)}**\n"
        f"- Buy-back of ordinary shares (premium): **{rand_bracket_fmt(buyback_prem)}**\n"
        f"- Retained Income on 28 February (Closing): **{rand_fmt(close_ri)}**\n\n"
        f"Reconstruct the missing **Net Profit after Tax (NPAT)** for the financial year."
    )

    w1 = close_ri - open_ri  # 700 000
    w2 = npat - 150000
    w3 = npat + total_div

    options = [
        f"{rand_fmt(npat)}",
        f"{rand_fmt(w1)} (omitted dividends and buy-back deductions)",
        f"{rand_fmt(w2)} (omitted buy-back premium)",
        f"{rand_fmt(w3)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(npat)}")

    worked = (
        f"**Reconstructing Missing Net Profit after Tax**\n\n"
        f"1. **Equation**: $\\text{{Closing RI}} = \\text{{Opening RI}} + \\text{{NPAT}} - \\text{{Dividends}} - \\text{{Buy-Back Premium}}$\n"
        f"2. {rand_fmt(close_ri)} = {rand_fmt(open_ri)} + NPAT - {rand_fmt(total_div)} - {rand_fmt(buyback_prem)}\n"
        f"3. $\\text{{NPAT}} = {rand_fmt(close_ri)} - {rand_fmt(open_ri)} + {rand_fmt(total_div)} + {rand_fmt(buyback_prem)}$\n"
        f"4. $\\text{{NPAT}} = {rand_fmt(close_ri - open_ri)} + {rand_fmt(total_div + buyback_prem)} = **{rand_fmt(npat)}**$."
    )

    hints = make_hints(
        "Work backwards from Closing Retained Income.",
        "Add back dividends and buy-back premium, then subtract opening Retained Income.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, retained_income=close_ri)
    return finish("44_reconstructing_missing_figures_note_8", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Statement of Changes in Equity for Companies: Share Capital + Retained Income."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    osc = r.randint(45, 75) * 100000
    ri = r.randint(18, 35) * 100000
    total_equity = osc + ri

    q_text = (
        f"At financial year-end, the trial balance of **{company}** shows:\n\n"
        f"- Ordinary Share Capital (Note 7): **{rand_fmt(osc)}**\n"
        f"- Retained Income (Note 8): **{rand_fmt(ri)}**\n"
        f"- Long-term Loan from Investec Bank: **R2 500 000**\n"
        f"- Trade Creditors: **R800 000**\n\n"
        f"Calculate the **Total Ordinary Shareholders' Equity** to be presented in the Statement of Financial Position."
    )

    w1 = total_equity + 2500000  # included loan
    w2 = total_equity + 3300000  # included loan and creditors
    w3 = osc

    options = [
        f"{rand_fmt(total_equity)} (Ordinary Share Capital {rand_fmt(osc)} + Retained Income {rand_fmt(ri)})",
        f"{rand_fmt(w1)} (incorrectly included long-term loan as equity)",
        f"{rand_fmt(w2)} (total capital employed including liabilities)",
        f"{rand_fmt(w3)} (omitted Retained Income)",
    ]
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_equity)} (Ordinary Share Capital {rand_fmt(osc)} + Retained Income {rand_fmt(ri)})")

    worked = (
        f"**Total Shareholders' Equity Calculation**\n\n"
        f"1. **Ordinary Share Capital (Note 7)**: {rand_fmt(osc)}\n"
        f"2. **Retained Income (Note 8)**: {rand_fmt(ri)}\n"
        f"3. **Total Ordinary Shareholders' Equity** = {rand_fmt(osc)} + {rand_fmt(ri)} = **{rand_fmt(total_equity)}**\n\n"
        f"*Note*: Loans and trade creditors are liabilities, not part of equity."
    )

    hints = make_hints(
        "Shareholders' Equity consists of Ordinary Share Capital plus Retained Income.",
        "Do not include liabilities (loans, creditors) in equity.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(r, company_name=company, share_capital=osc, retained_income=ri)
    return finish("45_total_shareholders_equity_calculation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 46–50: CORPORATE GOVERNANCE, KING IV CODE & MASTER CASE
# =====================================================================

def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Audit report opinions: Unqualified opinion vs Qualified opinion."""
    r = random.Random(seed)
    company, _, city = pick(r, COMPANIES)

    q_text = (
        f"PricewaterhouseCoopers (PwC) concluded the statutory audit for **{company}** in {city}. "
        f"What is the critical distinction between an **Unqualified Audit Opinion (Clean Report)** "
        f"and a **Qualified Audit Opinion ('Except For' Report)**?"
    )

    options = [
        "An Unqualified Opinion confirms financial statements fairly present in all material respects according to IFRS; a Qualified Opinion states that except for a specific material issue (e.g. unverified inventory), the statements present fairly.",
        "An Unqualified Opinion means the auditor was fired; a Qualified Opinion means the company owes zero income tax.",
        "An Unqualified Opinion indicates massive fraud; a Qualified Opinion indicates perfect accounting.",
        "Both opinions mean the company must be liquidated immediately by CIPC.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "An Unqualified Opinion confirms financial statements fairly present in all material respects according to IFRS; a Qualified Opinion states that except for a specific material issue (e.g. unverified inventory), the statements present fairly."
    )

    worked = (
        f"**Unqualified vs Qualified Audit Opinion**\n\n"
        f"- **Unqualified Opinion (Clean)**: Highest assurance. The independent auditor concludes that the financial statements present fairly, in all material respects, the financial position and performance in accordance with IFRS and Companies Act.\n"
        f"- **Qualified Opinion ('Except For')**: Auditor identifies a specific material misstatement or scope limitation that is material but **not pervasive**."
    )

    hints = make_hints(
        "Unqualified means clean with no reservations.",
        "Qualified means clean 'except for' a specific limitation.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("46_unqualified_vs_qualified_audit_opinion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Audit report opinions: Disclaimer of opinion vs Adverse opinion."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"When would an independent external auditor issue a **Disclaimer of Opinion** versus an **Adverse Opinion** "
        f"for **{company}**?"
    )

    options = [
        "Disclaimer: Issued when the auditor cannot obtain sufficient appropriate audit evidence and the effects could be both material and pervasive (e.g. lost accounting records); Adverse: Issued when misstatements are both material and pervasive, rendering the statements fundamentally misleading.",
        "Disclaimer: Issued whenever annual company net profits exceed R10 million; Adverse: Issued whenever interim ordinary dividends are delayed by the board.",
        "Disclaimer: Issued when a public company registers a name change with CIPC; Adverse: Issued when ordinary shares trade above R100 on the JSE.",
        "Both Disclaimer and Adverse audit opinions are issued exclusively to unincorporated sole traders rather than public companies under the Companies Act.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Disclaimer: Issued when the auditor cannot obtain sufficient appropriate audit evidence and the effects could be both material and pervasive (e.g. lost accounting records); Adverse: Issued when misstatements are both material and pervasive, rendering the statements fundamentally misleading."
    )

    worked = (
        f"**Disclaimer of Opinion vs Adverse Opinion**\n\n"
        f"- **Disclaimer of Opinion**: Inability to obtain audit evidence (scope limitation) that is both **material and pervasive**. The auditor states: 'We do not express an opinion'.\n"
        f"- **Adverse Opinion**: The auditor has obtained evidence showing that misstatements are both **material and pervasive**, meaning the financial statements do NOT fairly present financial reality."
    )

    hints = make_hints(
        "Disclaimer means 'we cannot form an opinion due to lack of evidence'.",
        "Adverse means 'the accounts are fundamentally misleading'.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("47_disclaimer_vs_adverse_audit_opinion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Impact of audit report opinion on share price, investor sentiment, and borrowing rates."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"If the external auditor of **{company}** issues a **Qualified Audit Opinion** detailing unresolved inventory theft "
        f"and missing documentation, how will this opinion impact the company's stakeholders and market position?"
    )

    options = [
        "JSE share price will likely decline due to loss of investor confidence, credit rating agencies may downgrade debt, and commercial banks may increase interest rates or demand additional loan collateral.",
        "Shareholders will immediately receive double dividends as compensation.",
        "The company is granted automatic exemption from paying corporate income tax to SARS.",
        "The JSE will immediately double the company's market capitalization.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "JSE share price will likely decline due to loss of investor confidence, credit rating agencies may downgrade debt, and commercial banks may increase interest rates or demand additional loan collateral."
    )

    worked = (
        f"**Market & Stakeholder Consequences of Audit Qualifications**\n\n"
        f"1. **Shareholders / Investors**: Loss of trust in board governance leading to share sell-offs and plunging market value.\n"
        f"2. **Lenders / Banks**: Increased perceived default risk; banks may tighten covenants, hike lending rates, or freeze credit lines.\n"
        f"3. **Suppliers**: May demand cash on delivery (COD) instead of granting 30-day or 60-day credit terms."
    )

    hints = make_hints(
        "How do investors and lenders react when an auditor finds problems?",
        "Confidence drops, share prices fall, and borrowing becomes more expensive.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("48_market_impact_of_audit_report_opinion", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Executive remuneration ethics, director bonuses, conflict of interest, and insider trading."""
    r = random.Random(seed)
    company, _, _ = pick(r, COMPANIES)

    q_text = (
        f"An executive director of **{company}**, knowing confidential unreleased figures showing massive annual losses, "
        f"quietly sells their personal shares on the JSE a week before the annual report is published, while simultaneously "
        f"authorising an unapproved R5 million executive performance bonus for themselves.\n\n"
        f"What legal and ethical violations have been committed under the Companies Act and King IV?"
    )

    options = [
        "Illegal Insider Trading under the Financial Markets Act, self-dealing, and a gross breach of fiduciary duties under King IV; the director faces criminal prosecution, forfeiture of profits, and civil liability.",
        "Legitimate executive wealth management under the Companies Act provided the unapproved performance bonus is declared to SARS on the director's personal tax return.",
        "Acceptable corporate governance practice because executive directors carry the highest personal legal risk and deserve priority access to share-price information.",
        "The director has committed no statutory or ethical offence because trading listed company shares on the JSE is strictly a private personal matter.",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        "Illegal Insider Trading under the Financial Markets Act, self-dealing, and a gross breach of fiduciary duties under King IV; the director faces criminal prosecution, forfeiture of profits, and civil liability."
    )

    worked = (
        f"**Corporate Governance & Legal Violations**\n\n"
        f"1. **Insider Trading**: Trading securities using material, non-public price-sensitive information is a severe criminal offense under the Financial Markets Act 19 of 2012.\n"
        f"2. **Fiduciary Breach**: Directors cannot use their position for personal enrichment at the expense of shareholders.\n"
        f"3. **Remuneration Governance**: Under King IV, executive pay and bonuses must be recommended by an independent Remuneration Committee and approved by shareholders via an advisory vote."
    )

    hints = make_hints(
        "Is trading shares using secret company information legal?",
        "No, it is illegal insider trading and violates King IV corporate governance.",
        worked,
    )

    d_spec = build_audit_opinions_pyramid_svg(r, company_name=company)
    return finish("49_ethics_executive_remuneration_insider_trading", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: Share issues, buy-back with premium, tax, dividends, Notes 7 and 8."""
    r = random.Random(seed)
    company, desc, city = pick(r, COMPANIES)

    # Master Case Parameters
    open_shares = 1000000
    open_share_cap = 6000000   # R6.00 avg
    open_retained_inc = 1400000

    new_shares = 200000
    new_price = 9.00
    new_cap = int(new_shares * new_price)  # 1 800 000

    tot_shares_mid = open_shares + new_shares  # 1 200 000
    tot_cap_mid = open_share_cap + new_cap     # 7 800 000
    avg_price = tot_cap_mid / tot_shares_mid   # R6.50

    repurchased_shares = 100000
    buyback_price = 10.00
    osc_reduction = int(repurchased_shares * avg_price)      # 650 000
    ri_premium = int(repurchased_shares * (buyback_price - avg_price))  # 350 000

    close_shares = tot_shares_mid - repurchased_shares  # 1 100 000
    close_share_cap = tot_cap_mid - osc_reduction        # 7 150 000

    net_profit_before_tax = 3000000
    tax_expense = int(net_profit_before_tax * 0.27)     # 810 000
    npat = net_profit_before_tax - tax_expense          # 2 190 000

    interim_div = 500000
    final_div = 600000
    total_div = interim_div + final_div                 # 1 100 000

    close_retained_inc = open_retained_inc + npat - total_div - ri_premium  # 2 140 000
    total_equity = close_share_cap + close_retained_inc                      # 9 290 000

    q_text = (
        f"**Comprehensive Master Case: {company} ({city})**\n\n"
        f"Audited figures for the financial year ended 28 February:\n"
        f"1. **Share Capital on 1 March**: **{open_shares:,}** shares valued at **{rand_fmt(open_share_cap)}**.\n"
        f"2. **New Issue (1 July)**: Issued **{new_shares:,}** shares at **R{new_price:.2f}** each ({rand_fmt(new_cap)}).\n"
        f"3. **Share Buy-Back (1 November)**: Repurchased **{repurchased_shares:,}** shares at **R{buyback_price:.2f}** each.\n"
        f"4. **Financial Results**: Net Profit before Tax of **{rand_fmt(net_profit_before_tax)}** (Income Tax rate 27%).\n"
        f"5. **Dividends**: Interim dividend paid **{rand_fmt(interim_div)}**; Final dividend declared **{rand_fmt(final_div)}**.\n"
        f"6. **Retained Income on 1 March**: **{rand_fmt(open_retained_inc)}**.\n\n"
        f"Determine the **Closing Ordinary Share Capital (Note 7)**, **Closing Retained Income (Note 8)**, "
        f"and **Total Ordinary Shareholders' Equity** on 28 February."
    )

    w1_osc = close_share_cap
    w1_ri = close_retained_inc + ri_premium  # omitted buyback premium
    w1_eq = w1_osc + w1_ri

    options = [
        f"Note 7: {rand_fmt(close_share_cap)} | Note 8: {rand_fmt(close_retained_inc)} | Total Equity: {rand_fmt(total_equity)}",
        f"Note 7: {rand_fmt(close_share_cap)} | Note 8: {rand_fmt(w1_ri)} | Total Equity: {rand_fmt(w1_eq)} (omitted buy-back premium from Note 8)",
        f"Note 7: {rand_fmt(tot_cap_mid)} | Note 8: {rand_fmt(close_retained_inc)} | Total Equity: {rand_fmt(tot_cap_mid + close_retained_inc)} (omitted buy-back from Note 7)",
        f"Note 7: {rand_fmt(close_share_cap)} | Note 8: {rand_fmt(close_retained_inc)} | Total Equity: {rand_fmt(total_equity + 500000)} (calculation error)",
    ]
    r.shuffle(options)
    ans_idx = options.index(
        f"Note 7: {rand_fmt(close_share_cap)} | Note 8: {rand_fmt(close_retained_inc)} | Total Equity: {rand_fmt(total_equity)}"
    )

    worked = (
        f"**Comprehensive Master Case Solution: {company}**\n\n"
        f"1. **Note 7: Ordinary Share Capital**:\n"
        f"   - Opening Capital: {rand_fmt(open_share_cap)} ({open_shares:,} shares)\n"
        f"   - New Issue: +{rand_fmt(new_cap)} ({new_shares:,} shares @ R{new_price:.2f})\n"
        f"   - Total before Buy-Back: {rand_fmt(tot_cap_mid)} ({tot_shares_mid:,} shares) -> **Average = R{avg_price:.2f}**\n"
        f"   - Less: Repurchase: -{rand_fmt(osc_reduction)} ({repurchased_shares:,} shares @ R{avg_price:.2f})\n"
        f"   - **Closing Ordinary Share Capital** = **{rand_fmt(close_share_cap)}** ({close_shares:,} shares)\n\n"
        f"2. **Note 8: Retained Income**:\n"
        f"   - Opening Retained Income: {rand_fmt(open_retained_inc)}\n"
        f"   - Add: Net Profit after Tax ({rand_fmt(net_profit_before_tax)} - 27% tax {rand_fmt(tax_expense)}): +{rand_fmt(npat)}\n"
        f"   - Less: Total Dividends ({rand_fmt(interim_div)} + {rand_fmt(final_div)}): -{rand_fmt(total_div)}\n"
        f"   - Less: Buy-Back Premium ({repurchased_shares:,} shares x R{buyback_price - avg_price:.2f}): -{rand_fmt(ri_premium)}\n"
        f"   - **Closing Retained Income** = **{rand_fmt(close_retained_inc)}**\n\n"
        f"3. **Total Shareholders' Equity**:\n"
        f"   - Share Capital ({rand_fmt(close_share_cap)}) + Retained Income ({rand_fmt(close_retained_inc)}) = **{rand_fmt(total_equity)}**."
    )

    hints = make_hints(
        "Calculate Note 7 first: find weighted average price before deducting repurchased shares.",
        "In Note 8, deduct total dividends and the buy-back premium above average price.",
        worked,
    )

    d_spec = build_note_7_8_equity_bridge_svg(
        r,
        company_name=company,
        share_capital=close_share_cap,
        retained_income=close_retained_inc,
    )
    return finish("50_comprehensive_companies_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_note_7_ordinary_share_capital_format": arch_26,
    "27_multi_tranche_share_issues_weighted_average": arch_27,
    "28_solvency_test_calculation": arch_28,
    "29_liquidity_test_calculation": arch_29,
    "30_share_buyback_effect_on_eps_and_nav": arch_30,
    "31_income_tax_expense_corporate_rate_calculation": arch_31,
    "32_provisional_tax_payments_and_ledger_entry": arch_32,
    "33_year_end_assessed_income_tax_reconciliation": arch_33,
    "34_sars_income_tax_ledger_taccount_debit_balance": arch_34,
    "35_sars_income_tax_closing_classification": arch_35,
    "36_accounting_profit_vs_taxable_income_reconciliation": arch_36,
    "37_interim_dividends_calculation_and_disclosure": arch_37,
    "38_final_dividends_declared_accrual_entry": arch_38,
    "39_shareholders_for_dividends_ledger_reconciliation": arch_39,
    "40_shareholders_for_dividends_closing_classification": arch_40,
    "41_dividends_per_share_and_payout_ratio": arch_41,
    "42_note_8_retained_income_format_compilation": arch_42,
    "43_profit_flow_income_statement_to_retained_income": arch_43,
    "44_reconstructing_missing_figures_note_8": arch_44,
    "45_total_shareholders_equity_calculation": arch_45,
    "46_unqualified_vs_qualified_audit_opinion": arch_46,
    "47_disclaimer_vs_adverse_audit_opinion": arch_47,
    "48_market_impact_of_audit_report_opinion": arch_48,
    "49_ethics_executive_remuneration_insider_trading": arch_49,
    "50_comprehensive_companies_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

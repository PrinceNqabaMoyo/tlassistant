"""Grade 12 Accounting: Cash Flow Statement — Subskills 26 to 50.

Covers:
- 26–32: Financing Activities (Share Issues, Share Buy-Backs, Loan Inflows, Capital Repayments, Net Financing Cash Flow).
- 33–38: Cash and Cash Equivalents Reconciliation & Note 2 Trajectory (Net Change O+I+F, Opening/Closing Balances, Overdrafts).
- 39–46: Diagnostic Analysis, Quality of Earnings, Solvency & Gearing, Internal Controls & King IV Governance.
- 47–50: Multi-Section Reconstruction, Forensic Audit, Strategic Advisory & Comprehensive Master Cases.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .cash_flow_statement_common import (
    COMPANIES,
    build_cash_flow_waterfall_svg,
    build_cash_position_trajectory_svg,
    build_operating_reconciliation_flow_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# SUBSKILLS 26 TO 32: FINANCING ACTIVITIES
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


def subskill_26_shares_issued_cash_inflow(r: random.Random) -> Dict[str, Any]:
    """Subskill 26: Proceeds from New Ordinary Shares Issued Inflow Calculation."""
    company, sector, city = pick(r, COMPANIES)
    new_shares = r.randint(150, 450) * 1000
    issue_price = round(r.uniform(6.0, 14.0), 2)
    proceeds = int(round(new_shares * issue_price))

    q_text = (
        f"During the financial year ended 28 February 2026, **{company}** issued **{new_shares:,}** "
        f"new ordinary shares to the public at an issue price of **R{issue_price:.2f}** per share. "
        f"All subscription monies were deposited directly into the company's bank account.\n\n"
        f"What amount is reported under **Cash Flow from Financing Activities** as **Proceeds from shares issued**?"
    )

    correct_str = rand_fmt(proceeds)
    dist_1 = rand_bracket_fmt(proceeds)
    dist_2 = rand_fmt(new_shares)
    dist_3 = rand_fmt(int(round(new_shares * (issue_price - 1.0))))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Financing Activity Calculation:**\n"
        f"• Number of new shares issued = {new_shares:,}\n"
        f"• Issue price per share = R{issue_price:.2f}\n"
        f"• **Proceeds from shares issued (Cash inflow)** = {new_shares:,} × R{issue_price:.2f} = **{rand_fmt(proceeds)}**.\n\n"
        f"*(This cash inflow is recorded as a positive figure under Cash Flow from Financing Activities).* "
    )

    hints = make_hints(
        "Proceeds from share issues = Number of shares issued × Issue price per share.",
        "Share capital raised represents a financing cash inflow (positive, no brackets).",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=proceeds)
    return finish("26_shares_issued_cash_inflow", q_text, options, ans_idx, worked, hints, diag)


def subskill_27_share_buyback_total_cash_outflow(r: random.Random) -> Dict[str, Any]:
    """Subskill 27: Cash Outflow from Repurchase of Shares (Total consideration paid)."""
    company, sector, city = pick(r, COMPANIES)
    shares_bought = r.randint(40, 120) * 1000
    buyback_price = round(r.uniform(8.50, 16.00), 2)
    total_outflow = int(round(shares_bought * buyback_price))

    q_text = (
        f"The board of directors of **{company}** repurchased and cancelled **{shares_bought:,}** ordinary "
        f"shares from dissatisfied shareholders at an agreed market price of **R{buyback_price:.2f}** per share.\n\n"
        f"What is the total cash outflow to be recorded under **Cash Flow from Financing Activities** as "
        f"**Payment for repurchase of shares**?"
    )

    correct_str = rand_bracket_fmt(total_outflow)
    dist_1 = rand_fmt(total_outflow)
    dist_2 = rand_bracket_fmt(shares_bought)
    dist_3 = rand_bracket_fmt(int(round(shares_bought * 5.00)))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Share Buy-Back Cash Flow Rule:**\n"
        f"1. On the face of the Cash Flow Statement, the **entire cash consideration paid** to the shareholders "
        f"is recorded as a financing outflow in brackets.\n"
        f"2. Total cash paid = {shares_bought:,} shares × R{buyback_price:.2f} = **{rand_bracket_fmt(total_outflow)}**.\n"
        f"3. Note: Although this payment is split between Ordinary Share Capital (at average price) and Retained Income "
        f"(premium) on the Balance Sheet, the Cash Flow Statement records the **gross cash outflow**."
    )

    hints = make_hints(
        "Gross cash paid to buy back shares = Shares repurchased × Buy-back price.",
        "Repurchasing shares reduces company cash, so show it as a negative outflow in brackets.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=-total_outflow)
    return finish("27_share_buyback_total_cash_outflow", q_text, options, ans_idx, worked, hints, diag)


def subskill_28_share_buyback_split_note_reconciliation(r: random.Random) -> Dict[str, Any]:
    """Subskill 28: Deducing Share Buyback Cash Flow from OSC & Retained Income Notes."""
    company, sector, city = pick(r, COMPANIES)
    osc_reduction = r.randint(240, 560) * 1000
    retained_income_premium = r.randint(60, 180) * 1000
    total_paid = osc_reduction + retained_income_premium

    q_text = (
        f"In examining the financial statement notes of **{company}**, an auditor observes:\n"
        f"• Note 7 (Ordinary Share Capital): Deduction for shares repurchased at average price: {rand_bracket_fmt(osc_reduction)}\n"
        f"• Note 8 (Retained Income): Premium paid on repurchase of ordinary shares: {rand_bracket_fmt(retained_income_premium)}\n\n"
        f"What was the total cash paid by the company to repurchase these shares to be reflected in the Cash Flow Statement?"
    )

    correct_str = rand_bracket_fmt(total_paid)
    dist_1 = rand_bracket_fmt(osc_reduction)
    dist_2 = rand_bracket_fmt(retained_income_premium)
    dist_3 = rand_fmt(total_paid)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Reconciliation of Share Buy-Back Cash Flow:**\n"
        f"• Amount debited to Ordinary Share Capital (average price portion): {rand_fmt(osc_reduction)}\n"
        f"• Amount debited to Retained Income (premium portion): {rand_fmt(retained_income_premium)}\n"
        f"• **Total cash consideration paid (Credit Bank)** = {rand_fmt(osc_reduction)} + {rand_fmt(retained_income_premium)} = **{rand_bracket_fmt(total_paid)}**."
    )

    hints = make_hints(
        "The total cheque paid to shareholders is the sum of the average share capital portion plus the retained income premium.",
        "Add both portions together and enclose in brackets as an outflow.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("28_share_buyback_split_note_reconciliation", q_text, options, ans_idx, worked, hints, diag)


def subskill_29_long_term_loan_proceeds_inflow(r: random.Random) -> Dict[str, Any]:
    """Subskill 29: Proceeds from New Borrowings / Mortgage Inflow."""
    company, sector, city = pick(r, COMPANIES)
    loan_open = r.randint(500, 1200) * 1000
    new_borrowing = r.randint(300, 750) * 1000
    loan_close = loan_open + new_borrowing

    q_text = (
        f"**{company}** expanded its manufacturing facilities and secured an additional mortgage loan from ABSA Bank.\n"
        f"• Loan balance on 1 March 2025: {rand_fmt(loan_open)}\n"
        f"• Loan balance on 28 February 2026: {rand_fmt(loan_close)}\n"
        f"*(No capital repayments were made during the year; all interest was expensed in cash).*\n\n"
        f"How is this change reported under **Cash Flow from Financing Activities**?"
    )

    correct_str = rand_fmt(new_borrowing)

    options = [
        f"Proceeds from long-term borrowings: {correct_str} (positive financing cash inflow)",
        f"Repayments of long-term borrowings: {rand_bracket_fmt(new_borrowing)} (financing cash outflow)",
        f"Mortgage loan addition: {rand_fmt(loan_close)} (closing balance under Operating Activities)",
        f"Capital additions: {rand_bracket_fmt(new_borrowing)} (investing cash outflow)",
    ]
    ans_idx = 0

    worked = (
        f"**Financing Activity Analysis:**\n"
        f"• Previous loan liability: {rand_fmt(loan_open)}\n"
        f"• Current loan liability: {rand_fmt(loan_close)}\n"
        f"• Net increase in loan = {rand_fmt(loan_close)} - {rand_fmt(loan_open)} = **{rand_fmt(new_borrowing)}**.\n"
        f"• When a business takes out a new bank loan, cash is deposited into its bank account, representing a **financing cash inflow**."
    )

    hints = make_hints(
        "Borrowing money from a bank increases the bank balance (cash inflow).",
        "Financing inflow is positive (no brackets).",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=new_borrowing)
    return finish("29_long_term_loan_proceeds_inflow", q_text, options, ans_idx, worked, hints, diag)


def subskill_30_long_term_loan_repayments_outflow(r: random.Random) -> Dict[str, Any]:
    """Subskill 30: Repayments of Long-Term Loans Outflow."""
    company, sector, city = pick(r, COMPANIES)
    loan_open = r.randint(800, 1600) * 1000
    repayment = r.randint(150, 380) * 1000
    loan_close = loan_open - repayment

    q_text = (
        f"The Non-Current Liabilities section of **{company}**'s Balance Sheets reveals:\n"
        f"• Mortgage Loan: First National Bank (28 Feb 2025): {rand_fmt(loan_open)}\n"
        f"• Mortgage Loan: First National Bank (28 Feb 2026): {rand_fmt(loan_close)}\n\n"
        f"Assuming no new loans were negotiated, what amount is recorded under **Cash Flow from Financing Activities** "
        f"for **Repayment of long-term borrowings**?"
    )

    correct_str = rand_bracket_fmt(repayment)
    dist_1 = rand_fmt(repayment)
    dist_2 = rand_bracket_fmt(loan_close)
    dist_3 = rand_bracket_fmt(loan_open)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Loan Repayment Calculation:**\n"
        f"• Opening loan balance: {rand_fmt(loan_open)}\n"
        f"• Closing loan balance: {rand_fmt(loan_close)}\n"
        f"• Capital reduction = {rand_fmt(loan_open)} - {rand_fmt(loan_close)} = **{rand_fmt(repayment)}**.\n"
        f"• Settling long-term debt uses cash, so it is presented as an outflow in brackets: **{rand_bracket_fmt(repayment)}**."
    )

    hints = make_hints(
        "When long-term loans decrease, cash was paid to reduce the principal balance.",
        "Repayment is an outflow, so use brackets under Financing Activities.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=-repayment)
    return finish("30_long_term_loan_repayments_outflow", q_text, options, ans_idx, worked, hints, diag)


def subskill_31_net_borrowings_movement_reconciliation(r: random.Random) -> Dict[str, Any]:
    """Subskill 31: Net Borrowings Movement from Loan Statement Balance Changes."""
    company, sector, city = pick(r, COMPANIES)
    # Total loan opening = non-current + current portion
    nc_open = r.randint(600, 1100) * 1000
    cp_open = r.randint(80, 160) * 1000
    total_open = nc_open + cp_open

    # Repaid during year
    repaid = cp_open
    # New borrowing taken
    new_borrowing = r.randint(200, 450) * 1000
    total_close = total_open - repaid + new_borrowing

    net_movement = new_borrowing - repaid
    net_str = rand_fmt(net_movement) if net_movement >= 0 else rand_bracket_fmt(net_movement)

    q_text = (
        f"A review of the borrowing facilities of **{company}** for the financial year shows:\n"
        f"• New capital borrowed during the year: {rand_fmt(new_borrowing)}\n"
        f"• Capital repayments made on existing loans: {rand_bracket_fmt(repaid)}\n\n"
        f"What is the **Net change in long-term borrowings** under Financing Activities?"
    )

    dist_1 = rand_fmt(new_borrowing + repaid)
    dist_2 = rand_bracket_fmt(abs(net_movement))
    dist_3 = rand_fmt(new_borrowing)

    options = [
        net_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Net Borrowings Movement:**\n"
        f"• Inflow from new borrowings: +{rand_fmt(new_borrowing)}\n"
        f"• Outflow for capital repayments: -{rand_fmt(repaid)}\n"
        f"• **Net movement in borrowings** = +{rand_fmt(new_borrowing)} - {rand_fmt(repaid)} = **{net_str}**."
    )

    hints = make_hints(
        "Net financing from loans = New loans received - Capital repayments made.",
        "Combine the positive borrowing inflow and negative repayment outflow.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("31_net_borrowings_movement_reconciliation", q_text, options, ans_idx, worked, hints, diag)


def subskill_32_net_cash_financing_activities_total(r: random.Random) -> Dict[str, Any]:
    """Subskill 32: Total Cash Flow from Financing Activities."""
    company, sector, city = pick(r, COMPANIES)
    shares_issued = r.randint(400, 900) * 1000
    shares_repurchased = r.randint(120, 280) * 1000
    loans_repaid = r.randint(150, 350) * 1000

    net_financing = shares_issued - shares_repurchased - loans_repaid
    net_str = rand_fmt(net_financing) if net_financing >= 0 else rand_bracket_fmt(net_financing)

    q_text = (
        f"**{company}** recorded the following financing transactions:\n"
        f"• Proceeds from new shares issued: {rand_fmt(shares_issued)}\n"
        f"• Payment for repurchase of ordinary shares: {rand_bracket_fmt(shares_repurchased)}\n"
        f"• Capital repayments on mortgage bond: {rand_bracket_fmt(loans_repaid)}\n\n"
        f"Calculate the **Net cash flow from financing activities**."
    )

    correct_val = net_str
    dist_1 = rand_fmt(shares_issued + shares_repurchased + loans_repaid)
    dist_2 = rand_bracket_fmt(abs(net_financing))
    dist_3 = rand_fmt(shares_issued - shares_repurchased)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Financing Activities Total:**\n"
        f"• Proceeds from shares issued: +{rand_fmt(shares_issued)}\n"
        f"• Payment for share buy-back: -{rand_fmt(shares_repurchased)}\n"
        f"• Repayment of long-term borrowings: -{rand_fmt(loans_repaid)}\n"
        f"• **Net cash from financing activities** = {rand_fmt(shares_issued)} - {rand_fmt(shares_repurchased)} - {rand_fmt(loans_repaid)} = **{net_str}**."
    )

    hints = make_hints(
        "Net Financing Cash = Shares issued - Shares repurchased - Loans repaid.",
        "Add inflows and subtract outflows.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=net_financing)
    return finish("32_net_cash_financing_activities_total", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# SUBSKILLS 33 TO 38: CASH AND CASH EQUIVALENTS RECONCILIATION
# =====================================================================

def subskill_33_net_change_cash_equivalents_total(r: random.Random) -> Dict[str, Any]:
    """Subskill 33: Net Change in Cash and Cash Equivalents (O + I + F)."""
    company, sector, city = pick(r, COMPANIES)
    op_cf = r.randint(950, 1800) * 1000
    inv_cf = -r.randint(600, 1300) * 1000
    fin_cf = r.choice([-1, 1]) * r.randint(100, 450) * 1000

    net_change = op_cf + inv_cf + fin_cf
    net_str = rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)

    q_text = (
        f"The summary totals for the three main sections of **{company}**'s Cash Flow Statement are:\n"
        f"• Cash Flow from Operating Activities: {rand_fmt(op_cf)}\n"
        f"• Cash Flow from Investing Activities: {rand_bracket_fmt(abs(inv_cf))}\n"
        f"• Cash Flow from Financing Activities: {rand_fmt(fin_cf) if fin_cf >= 0 else rand_bracket_fmt(abs(fin_cf))}\n\n"
        f"What is the **Net change in cash and cash equivalents** for the year?"
    )

    correct_val = net_str
    dist_1 = rand_fmt(op_cf + abs(inv_cf) + abs(fin_cf))
    dist_2 = rand_bracket_fmt(abs(net_change)) if net_change >= 0 else rand_fmt(abs(net_change))
    dist_3 = rand_fmt(op_cf - abs(inv_cf))

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Net Change in Cash Calculation:**\n"
        f"• Operating cash flow: {rand_fmt(op_cf)}\n"
        f"• Investing cash flow: {rand_bracket_fmt(abs(inv_cf))}\n"
        f"• Financing cash flow: {rand_fmt(fin_cf) if fin_cf >= 0 else rand_bracket_fmt(abs(fin_cf))}\n"
        f"• **Net Change** = Operating ({op_cf}) + Investing ({inv_cf}) + Financing ({fin_cf}) = **{net_str}**."
    )

    hints = make_hints(
        "Net change in cash = Operating Activities + Investing Activities + Financing Activities.",
        "Observe signs: positive inflows add, bracketed outflows subtract.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=op_cf, investing_cf=inv_cf, financing_cf=fin_cf)
    return finish("33_net_change_cash_equivalents_total", q_text, options, ans_idx, worked, hints, diag)


def subskill_34_cash_equivalents_opening_balance(r: random.Random) -> Dict[str, Any]:
    """Subskill 34: Note 2 Cash and cash equivalents opening balance composition."""
    company, sector, city = pick(r, COMPANIES)
    bank_open = r.randint(45, 120) * 1000
    petty_cash = r.randint(2, 6) * 1000
    cash_float = r.randint(3, 8) * 1000
    total_opening = bank_open + petty_cash + cash_float

    q_text = (
        f"On 1 March 2025 (start of the financial year), **{company}** held the following cash balances:\n"
        f"• Bank Account (favourable debit balance): {rand_fmt(bank_open)}\n"
        f"• Petty cash on hand: {rand_fmt(petty_cash)}\n"
        f"• Cash float in cash registers: {rand_fmt(cash_float)}\n\n"
        f"What is the starting **Cash and cash equivalents at beginning of year** to be disclosed in Note 2?"
    )

    correct_str = rand_fmt(total_opening)
    dist_1 = rand_fmt(bank_open)
    dist_2 = rand_fmt(bank_open - petty_cash - cash_float)
    dist_3 = rand_bracket_fmt(total_opening)

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Note 2 Opening Balance Calculation:**\n"
        f"• Favourable Bank balance: {rand_fmt(bank_open)}\n"
        f"• Petty cash: {rand_fmt(petty_cash)}\n"
        f"• Cash float: {rand_fmt(cash_float)}\n"
        f"• **Cash and cash equivalents at beginning of year** = {rand_fmt(bank_open)} + {rand_fmt(petty_cash)} + {rand_fmt(cash_float)} = **{rand_fmt(total_opening)}**."
    )

    hints = make_hints(
        "Cash and cash equivalents comprise Bank, Petty Cash, and Cash Float.",
        "Sum all three components at the start of the year.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=total_opening, net_change=150000)
    return finish("34_cash_equivalents_opening_balance", q_text, options, ans_idx, worked, hints, diag)


def subskill_35_cash_equivalents_closing_balance(r: random.Random) -> Dict[str, Any]:
    """Subskill 35: Note 2 Cash and cash equivalents closing balance verification."""
    company, sector, city = pick(r, COMPANIES)
    opening_cash = r.randint(80, 220) * 1000
    net_change = r.choice([-1, 1]) * r.randint(30, 95) * 1000
    closing_cash = opening_cash + net_change

    q_text = (
        f"**{company}**'s Cash Flow Statement shows:\n"
        f"• Cash and cash equivalents at beginning of year: {rand_fmt(opening_cash)}\n"
        f"• Net change in cash and cash equivalents: {rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)}\n\n"
        f"What must be the verified figure for **Cash and cash equivalents at end of year**?"
    )

    correct_str = rand_fmt(closing_cash) if closing_cash >= 0 else rand_bracket_fmt(closing_cash)
    dist_1 = rand_fmt(opening_cash - net_change)
    dist_2 = rand_fmt(opening_cash)
    dist_3 = rand_bracket_fmt(abs(closing_cash))

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Equilibrium Formula for Cash Flow Statement:**\n"
        f"• Opening Cash & Equivalents: {rand_fmt(opening_cash)}\n"
        f"• Net Change in Cash: {rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)}\n"
        f"• **Closing Cash & Equivalents** = Opening ({rand_fmt(opening_cash)}) + Net Change ({net_change}) = **{correct_str}**.\n\n"
        f"*(This must agree exactly with the combined total of Bank, Petty Cash, and Cash Float on the closing Balance Sheet).* "
    )

    hints = make_hints(
        "Closing Cash = Opening Cash + Net Change in Cash.",
        "Add net increase or subtract net decrease.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=opening_cash, net_change=net_change)
    return finish("35_cash_equivalents_closing_balance", q_text, options, ans_idx, worked, hints, diag)


def subskill_36_bank_overdraft_impact_cash_equivalents(r: random.Random) -> Dict[str, Any]:
    """Subskill 36: Bank Overdraft as Negative Cash Equivalent Movement."""
    company, sector, city = pick(r, COMPANIES)
    open_bank_fav = r.randint(50, 110) * 1000
    close_overdraft = r.randint(40, 95) * 1000
    # Net change = (-close_overdraft) - (open_bank_fav) = -(close_overdraft + open_bank_fav)
    net_drop = open_bank_fav + close_overdraft

    q_text = (
        f"The comparative Balance Sheets of **{company}** reflect:\n"
        f"• 1 March 2025: Bank balance (Current Asset): {rand_fmt(open_bank_fav)}\n"
        f"• 28 February 2026: Bank overdraft (Current Liability): {rand_bracket_fmt(close_overdraft)}\n"
        f"*(Assume zero petty cash and float)*.\n\n"
        f"What was the net change in cash and cash equivalents over the year, and how is it explained?"
    )

    correct_str = rand_bracket_fmt(net_drop)

    options = [
        f"Net decrease of {correct_str} — The bank balance fell from a positive {rand_fmt(open_bank_fav)} to a negative overdraft of {rand_bracket_fmt(close_overdraft)}",
        f"Net increase of {rand_fmt(close_overdraft - open_bank_fav)} — Overdraft provided additional working capital",
        f"Net decrease of {rand_bracket_fmt(open_bank_fav)} — Lost the initial cash reserve",
        f"Net decrease of {rand_bracket_fmt(close_overdraft)} — Overdraft level only",
    ]
    ans_idx = 0

    worked = (
        f"**Overdraft Accounting Treatment:**\n"
        f"• Opening cash: +{rand_fmt(open_bank_fav)}\n"
        f"• Closing cash: -{rand_fmt(close_overdraft)} (overdraft is negative cash)\n"
        f"• **Net Change** = Closing (-{rand_fmt(close_overdraft)}) - Opening (+{rand_fmt(open_bank_fav)})\n"
        f"  = -{rand_fmt(close_overdraft)} - {rand_fmt(open_bank_fav)} = **{rand_bracket_fmt(net_drop)}**.\n\n"
        f"The company depleted its positive cash reserve of {rand_fmt(open_bank_fav)} and borrowed a further {rand_fmt(close_overdraft)} on overdraft, giving a total cash drain of {rand_bracket_fmt(net_drop)}."
    )

    hints = make_hints(
        "A bank overdraft is treated as a NEGATIVE cash equivalent.",
        "Change = Closing (-overdraft) minus Opening (+favourable cash).",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=open_bank_fav, net_change=-net_drop)
    return finish("36_bank_overdraft_impact_cash_equivalents", q_text, options, ans_idx, worked, hints, diag)


def subskill_37_cash_float_petty_cash_inclusion(r: random.Random) -> Dict[str, Any]:
    """Subskill 37: Note 2 Cash Float, Petty Cash & Bank Reconciliation."""
    company, sector, city = pick(r, COMPANIES)
    bank_prev = r.randint(60, 140) * 1000
    bank_curr = r.randint(90, 190) * 1000
    float_const = 5000
    petty_const = 3000

    tot_prev = bank_prev + float_const + petty_const
    tot_curr = bank_curr + float_const + petty_const
    net_diff = tot_curr - tot_prev  # equals bank_curr - bank_prev

    q_text = (
        f"**{company}** maintains an imprest petty cash float of R3 000 and till floats of R5 000 throughout the year.\n"
        f"• Bank balance (2025): {rand_fmt(bank_prev)}\n"
        f"• Bank balance (2026): {rand_fmt(bank_curr)}\n\n"
        f"In compiling Note 2 (Cash and cash equivalents), what are the total opening and closing figures, "
        f"and why must petty cash and cash float be included?"
    )

    options = [
        f"Opening: {rand_fmt(tot_prev)} | Closing: {rand_fmt(tot_curr)} | They are liquid cash assets immediately available to settle everyday operational expenses.",
        f"Opening: {rand_fmt(bank_prev)} | Closing: {rand_fmt(bank_curr)} | Floats are immaterial and must be excluded under the materiality principle.",
        f"Opening: {rand_fmt(tot_prev)} | Closing: {rand_fmt(tot_curr)} | Floats are classified as investing activities.",
        f"Opening: {rand_fmt(float_const + petty_const)} | Closing: {rand_fmt(float_const + petty_const)} | Only cash in hand is counted as cash equivalents.",
    ]
    ans_idx = 0

    worked = (
        f"**Note 2 Specification:**\n"
        f"• **Opening Total** = Bank ({rand_fmt(bank_prev)}) + Cash float (R5 000) + Petty cash (R3 000) = **{rand_fmt(tot_prev)}**.\n"
        f"• **Closing Total** = Bank ({rand_fmt(bank_curr)}) + Cash float (R5 000) + Petty cash (R3 000) = **{rand_fmt(tot_curr)}**.\n"
        f"• Both petty cash and till floats are part of **Cash and cash equivalents** because they represent physical legal tender ready for immediate disbursement."
    )

    hints = make_hints(
        "Add Bank + Petty cash + Till float for both years.",
        "Cash equivalents include all immediate liquid cash on hand and at bank.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=tot_prev, net_change=net_diff)
    return finish("37_cash_float_petty_cash_inclusion", q_text, options, ans_idx, worked, hints, diag)


def subskill_38_cash_equivalents_equilibrium_proof(r: random.Random) -> Dict[str, Any]:
    """Subskill 38: Reconciliation of Net Change to Opening vs Closing Balances (mathematical equilibrium)."""
    company, sector, city = pick(r, COMPANIES)
    open_c = r.randint(90, 210) * 1000
    close_c = r.randint(140, 290) * 1000
    net_c = close_c - open_c

    q_text = (
        f"During an internal audit of **{company}**, an assistant prepared Note 2 showing:\n"
        f"• Opening Cash & Equivalents: {rand_fmt(open_c)}\n"
        f"• Closing Cash & Equivalents: {rand_fmt(close_c)}\n\n"
        f"If the summary on the face of the Cash Flow Statement reflects a Net Change in cash of **{rand_fmt(net_c)}**, "
        f"how does the auditor verify mathematical equilibrium?"
    )

    options = [
        f"The Net Change ({rand_fmt(net_c)}) added to Opening Cash ({rand_fmt(open_c)}) equals Closing Cash ({rand_fmt(close_c)}); this confirms internal arithmetic equilibrium.",
        f"The Net Change must be multiplied by the corporate tax rate of 27% to reconcile with closing bank balances.",
        f"The Net Change must equal the Operating Cash Flow divided by total tangible assets.",
        f"The Closing Cash must equal the Net Profit after Tax shown in the Income Statement.",
    ]
    ans_idx = 0

    worked = (
        f"**Equilibrium Proof:**\n"
        f"• Opening balance: {rand_fmt(open_c)}\n"
        f"• Plus Net change during the year: +{rand_fmt(net_c)}\n"
        f"• Equals Closing balance: **{rand_fmt(close_c)}**.\n"
        f"• {rand_fmt(open_c)} + {rand_fmt(net_c)} = {rand_fmt(close_c)}. The statement balances perfectly."
    )

    hints = make_hints(
        "Mathematical proof: Opening Cash + Net Change = Closing Cash.",
        "Check that both sides of the equation balance.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=open_c, net_change=net_c)
    return finish("38_cash_equivalents_equilibrium_proof", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# SUBSKILLS 39 TO 46: DIAGNOSTICS, QUALITY OF EARNINGS & GOVERNANCE
# =====================================================================

def subskill_39_operating_cash_flow_ratio_analysis(r: random.Random) -> Dict[str, Any]:
    """Subskill 39: Operating Cash Flow to Net Profit Ratio (Quality of Earnings)."""
    company, sector, city = pick(r, COMPANIES)
    net_profit = r.randint(800, 1500) * 1000
    # Scenario: Quality of earnings is high (e.g. 1.25) or low (e.g. 0.60)
    is_high_quality = r.choice([True, False])
    factor = round(r.uniform(1.15, 1.45), 2) if is_high_quality else round(r.uniform(0.40, 0.70), 2)
    operating_cf = int(round(net_profit * factor))
    ratio = round(operating_cf / net_profit, 2)

    q_text = (
        f"**{company}** achieved a Net Profit after Tax of {rand_fmt(net_profit)}, while its Cash Flow "
        f"Statement reflects Net Cash from Operating Activities of {rand_fmt(operating_cf)}.\n\n"
        f"Calculate the **Operating Cash Flow to Net Profit ratio** and evaluate the **quality of earnings**."
    )

    correct_val = f"{ratio:.2f} : 1"
    quality_desc = (
        "High quality of earnings: The company converts more than 100% of its accounting profits into hard operational cash."
        if is_high_quality else
        "Poor quality of earnings: Accounting profits are not being converted into cash, indicating cash is locked in debtors or slow-moving stock."
    )

    short_q = "High quality of earnings" if is_high_quality else "Poor quality of earnings"
    options = [
        f"{correct_val} — {short_q}",
        f"{1.00 / ratio:.2f} : 1 — Inverted ratio formula",
        f"{ratio * 10:.1f}% — Expressed as gross margin percentage",
        f"1.00 : 1 — Standard baseline assumption",
    ]
    ans_idx = 0

    worked = (
        f"**Quality of Earnings Analysis:**\n"
        f"• Ratio = Cash from Operating Activities ÷ Net Profit after Tax\n"
        f"  = {rand_fmt(operating_cf)} ÷ {rand_fmt(net_profit)} = **{ratio:.2f} : 1**.\n"
        f"• Evaluation: {quality_desc}"
    )

    hints = make_hints(
        "Ratio = Operating Cash Flow ÷ Net Profit.",
        "A ratio above 1.0:1 indicates robust cash conversion (high quality).",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=operating_cf)
    return finish("39_operating_cash_flow_ratio_analysis", q_text, options, ans_idx, worked, hints, diag)


def subskill_40_cash_flow_adequacy_ratio(r: random.Random) -> Dict[str, Any]:
    """Subskill 40: Cash Flow Adequacy Ratio (Operating Cash vs Capex + Debt Repayments)."""
    company, sector, city = pick(r, COMPANIES)
    op_cf = r.randint(1200, 2200) * 1000
    capex = r.randint(600, 1100) * 1000
    debt_repaid = r.randint(250, 500) * 1000
    commitments = capex + debt_repaid

    ratio = round(op_cf / commitments, 2)
    is_adequate = ratio >= 1.0

    q_text = (
        f"The management of **{company}** is reviewing their cash commitments for the year:\n"
        f"• Net cash from operating activities: {rand_fmt(op_cf)}\n"
        f"• Purchase of replacement plant and machinery (Capex): {rand_fmt(capex)}\n"
        f"• Long-term loan principal repaid: {rand_fmt(debt_repaid)}\n\n"
        f"Calculate the **Cash Flow Adequacy Ratio** (Operating Cash ÷ [Capex + Debt Repayments]) and state its significance."
    )

    correct_str = f"{ratio:.2f}"
    sig = (
        "Operating cash flow is adequate (>= 1.0), meaning the business can fully self-fund its asset purchases and debt repayments without external borrowing."
        if is_adequate else
        "Operating cash flow is inadequate (< 1.0), forcing the business to rely on new debt or share issues to fund capital replacement."
    )

    short_sig = "Adequate self-funding cash flow (>= 1.0)" if is_adequate else "Inadequate cash flow (< 1.0)"
    options = [
        f"{correct_str} — {short_sig}",
        f"{round(commitments / op_cf, 2):.2f} — Inverted coverage ratio",
        f"{rand_fmt(op_cf - commitments)} — Absolute surplus/deficit figure",
        f"1.00 — Fixed statutory threshold",
    ]
    ans_idx = 0

    worked = (
        f"**Adequacy Ratio Calculation:**\n"
        f"• Total commitments = Capex ({rand_fmt(capex)}) + Debt repayments ({rand_fmt(debt_repaid)}) = {rand_fmt(commitments)}\n"
        f"• **Cash Flow Adequacy Ratio** = {rand_fmt(op_cf)} ÷ {rand_fmt(commitments)} = **{ratio:.2f}**.\n"
        f"• Significance: {sig}"
    )

    hints = make_hints(
        "Formula = Operating Cash Flow ÷ (Capex + Debt Repayments).",
        "Evaluate A ratio > carefully and verify the Rand amount.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=op_cf, investing_cf=-capex, financing_cf=-debt_repaid)
    return finish("40_cash_flow_adequacy_ratio", q_text, options, ans_idx, worked, hints, diag)


def subskill_41_cash_reinvestment_ratio(r: random.Random) -> Dict[str, Any]:
    """Subskill 41: Cash Reinvestment Ratio."""
    company, sector, city = pick(r, COMPANIES)
    op_cf = r.randint(1400, 2600) * 1000
    capex = r.randint(450, 1100) * 1000

    pct = round((capex / op_cf) * 100, 1)

    q_text = (
        f"**{company}** generated {rand_fmt(op_cf)} in Net Cash from Operating Activities and invested "
        f"{rand_fmt(capex)} in the purchase of modern equipment and technology.\n\n"
        f"Calculate the **percentage of operating cash flow reinvested in capital assets** and explain its strategic purpose."
    )

    correct_str = pct_fmt(pct)

    options = [
        f"{correct_str} — Maintains capacity without new debt",
        f"{pct_fmt(100.0 - pct)} — Uninvested cash reserve ratio",
        f"{pct_fmt(round((op_cf / capex) * 100, 1))} — Inverted ratio",
        f"50,0% — Standard corporate benchmark",
    ]
    ans_idx = 0

    worked = (
        f"**Reinvestment Calculation:**\n"
        f"• Reinvestment Percentage = (Capex ÷ Operating Cash Flow) × 100\n"
        f"  = ({rand_fmt(capex)} ÷ {rand_fmt(op_cf)}) × 100 = **{pct_fmt(pct)}**.\n"
        f"• Strategic Insight: Reinvesting operational cash into productive equipment ensures long-term competitiveness without increasing financial gearing."
    )

    hints = make_hints(
        "Calculate (Capex ÷ Operating Cash Flow) × 100.",
        "High reinvestment from cash operations supports growth without debt risk.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=op_cf, investing_cf=-capex)
    return finish("41_cash_reinvestment_ratio", q_text, options, ans_idx, worked, hints, diag)


def subskill_42_financing_structure_gearing_diagnosis(r: random.Random) -> Dict[str, Any]:
    """Subskill 42: Evaluation of Financing Mix: Debt Reliance vs Equity Funding."""
    company, sector, city = pick(r, COMPANIES)
    new_shares = r.randint(200, 600) * 1000
    new_debt = r.randint(800, 1800) * 1000
    debt_equity_ratio = round(new_debt / (new_shares + 2000000), 2)

    q_text = (
        f"During the year, **{company}** funded a major factory expansion by raising {rand_fmt(new_shares)} "
        f"from issuing shares and {rand_fmt(new_debt)} from an 11% long-term bank loan. "
        f"Operating cash flow remained flat.\n\n"
        f"What financial risk does this financing strategy introduce, and how should directors monitor it?"
    )

    options = [
        "Heavy reliance on long-term debt increases financial gearing and interest commitments; if operating cash flow falters, the company risks defaulting on fixed finance costs.",
        "Issuing shares creates mandatory fixed interest liabilities that must be settled monthly regardless of profitability.",
        "Taking out bank loans automatically reduces the gross profit margin on merchandise sales.",
        "Financing expansion through debt eliminates income tax obligations permanently.",
    ]
    ans_idx = 0

    worked = (
        f"**Financial Risk Evaluation:**\n"
        f"1. Debt capital ({rand_fmt(new_debt)}) carries mandatory fixed contractual interest charges and capital repayment schedules.\n"
        f"2. Unlike dividends (which are discretionary), loan interest cannot be skipped during trading downturns.\n"
        f"3. High financial gearing significantly elevates liquidity and insolvency risk if operating cash flows do not grow proportionally."
    )

    hints = make_hints(
        "What is the key difference between issuing shares and taking out loans?",
        "Loans involve compulsory interest and repayments, increasing financial risk.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, financing_cf=new_shares + new_debt)
    return finish("42_financing_structure_gearing_diagnosis", q_text, options, ans_idx, worked, hints, diag)


def subskill_43_liquidity_crisis_early_warning(r: random.Random) -> Dict[str, Any]:
    """Subskill 43: Diagnosing Cash Bleed / Liquidity Crisis Despite Accounting Profits."""
    company, sector, city = pick(r, COMPANIES)
    profit = r.randint(700, 1400) * 1000
    debtor_increase = r.randint(500, 950) * 1000
    stock_increase = r.randint(400, 800) * 1000

    q_text = (
        f"**{company}** reported record Net Profit of {rand_fmt(profit)}. However, its bank balance plunged "
        f"into an overdraft of {rand_bracket_fmt(350000)}. Investigation reveals:\n"
        f"• Trade receivables increased by {rand_bracket_fmt(debtor_increase)} (relaxed credit terms to 90 days).\n"
        f"• Inventories increased by {rand_bracket_fmt(stock_increase)} (massive bulk buying).\n\n"
        f"What is the primary cause of this liquidity crisis ('overtrading'), and what corrective action is required?"
    )

    options = [
        "Cash bleed caused by overtrading: Profits are trapped in uncollected receivables and unsold stock; management must tighten credit terms, enforce debt collection, and implement lean inventory controls.",
        "Depreciation was calculated using the straight-line method instead of diminishing balance.",
        "The company failed to issue sufficient bonus shares to settle supplier invoices.",
        "Operating expenses were understated on the Income Statement.",
    ]
    ans_idx = 0

    worked = (
        f"**Overtrading Analysis:**\n"
        f"1. Accounting profits ({rand_fmt(profit)}) were consumed by massive working capital outflows: "
        f"Debtors (+{rand_fmt(debtor_increase)} tied up) and Stock (+{rand_fmt(stock_increase)} tied up).\n"
        f"2. Without liquid cash, the company had to rely on a costly bank overdraft to survive day-to-day.\n"
        f"3. **Corrective Action:** Enforce 30-day debtor collection, offer early settlement discounts, and stop bulk inventory purchases."
    )

    hints = make_hints(
        "Where did all the profit go? Look at the increase in debtors and stock.",
        "When cash is locked up in working capital assets, the business suffers a cash bleed.",
        worked,
    )

    diag = build_operating_reconciliation_flow_svg(r, company, net_profit_before_tax=profit, wc_changes=-(debtor_increase + stock_increase))
    return finish("43_liquidity_crisis_early_warning", q_text, options, ans_idx, worked, hints, diag)


def subskill_44_dividend_sustainability_evaluation(r: random.Random) -> Dict[str, Any]:
    """Subskill 44: Assessing Dividend Payout Sustainability from Operating Cash Flows."""
    company, sector, city = pick(r, COMPANIES)
    op_cf = r.randint(300, 600) * 1000
    div_paid = r.randint(700, 1200) * 1000
    new_loan = div_paid - op_cf + r.randint(50, 150) * 1000

    q_text = (
        f"In the financial year under review, the directors of **{company}** declared and paid total dividends "
        f"of {rand_bracket_fmt(div_paid)}. However, Net Cash from Operating Activities was only {rand_fmt(op_cf)}. "
        f"To pay the dividend, the company increased its long-term bank loan by {rand_fmt(new_loan)}.\n\n"
        f"How should an investment analyst evaluate this dividend decision?"
    )

    options = [
        "Highly unsustainable and irresponsible: Borrowing money to pay dividends drains future liquidity, increases debt servicing costs, and violates sound financial governance.",
        "Prudent and commendable: Directors must maintain dividend consistency regardless of whether cash is generated from operations or borrowed.",
        "Tax-efficient: Debt-funded dividends are completely exempt from Dividend Withholding Tax under SARS regulations.",
        "Neutral: Financing cash inflows are legally identical to operating cash inflows on the balance sheet.",
    ]
    ans_idx = 0

    worked = (
        f"**Dividend Sustainability Evaluation:**\n"
        f"1. Dividends should be paid out of free cash flow generated by operational trading ({rand_fmt(op_cf)}).\n"
        f"2. Paying dividends of {rand_bracket_fmt(div_paid)} exceeded operating cash flow and necessitated taking on {rand_fmt(new_loan)} in new debt.\n"
        f"3. Borrowing to pay dividends weakens the Balance Sheet, increases interest expense, and endangers the company's going concern status."
    )

    hints = make_hints(
        "Is it wise for a company to take out a bank loan just to pay money to its shareholders?",
        "Dividends must be funded by operating cash generation, not bank borrowings.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, operating_cf=op_cf, financing_cf=new_loan)
    return finish("44_dividend_sustainability_evaluation", q_text, options, ans_idx, worked, hints, diag)


def subskill_45_internal_control_cash_governance(r: random.Random) -> Dict[str, Any]:
    """Subskill 45: Internal Controls over Cash Disbursements & Capital Expenditure Approval."""
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"An internal control review of **{company}** revealed that the procurement manager purchased specialized "
        f"machinery for R850 000 without prior tender adjudication or dual executive sign-off.\n\n"
        f"Which internal control measure must be implemented to prevent unauthorized capital expenditure cash outflows?"
    )

    options = [
        "Implement a formal delegation of authority policy requiring multi-quote competitive bidding, independent board approval for major capex, and dual-authorization electronic bank transfers.",
        "Eliminate all investing activities and only lease equipment on verbal contracts.",
        "Delegate all capital expenditure authorizations exclusively to the warehouse foreman.",
        "Record all fixed asset purchases as operating expenses in the cash petty cash book.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Control Best Practice:**\n"
        f"1. Capital expenditure involves substantial cash outflows that impact long-term corporate liquidity.\n"
        f"2. **Controls required:**\n"
        f"   • Mandatory 3-quote competitive tender procedure for purchases over threshold amounts.\n"
        f"   • Formal Board / Capex Committee approval before contracts are signed.\n"
        f"   • Segregation of duties: Person authorizing purchase cannot be the sole signatory releasing the bank EFT."
    )

    hints = make_hints(
        "Consider separation of duties and dual authorization for large payments.",
        "Independent approval and competitive bidding protect company cash.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("45_internal_control_cash_governance", q_text, options, ans_idx, worked, hints, diag)


def subskill_46_king_iv_ethical_capital_allocation(r: random.Random) -> Dict[str, Any]:
    """Subskill 46: King IV Ethical Capital Allocation & Stakeholder Transparency."""
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"Under the **King IV Code on Corporate Governance**, the governing body of **{company}** is responsible "
        f"for overseeing the allocation of financial capital.\n\n"
        f"How does transparent Cash Flow Statement disclosure support the King IV principles of **Accountability** "
        f"and **Transparency** towards stakeholders?"
    )

    options = [
        "It provides clear, unambiguous visibility into how cash generated from stakeholders was deployed—balancing reinvestment in the business, debt reduction, supplier settlements, and shareholder returns.",
        "It guarantees that shareholders receive a minimum annual cash return of 15% on their original investment.",
        "It exempts executive directors from disclosing their annual performance bonuses in the audited financial statements.",
        "It restricts external auditors from examining banking statements or loan covenants.",
    ]
    ans_idx = 0

    worked = (
        f"**King IV Governance Principles:**\n"
        f"1. King IV emphasizes ethical leadership, value creation, and transparent reporting across all capitals.\n"
        f"2. The Cash Flow Statement provides factual evidence of capital stewardship: Did management generate cash honestly? "
        f"Did they pay tax and staff commitments? Did they reinvest for sustainability, or extract cash for short-term payouts?\n"
        f"3. Full disclosure demonstrates accountability to shareholders, employees, suppliers, and the broader community."
    )

    hints = make_hints(
        "King IV promotes accountability, transparency, and sustainable value creation.",
        "Stakeholders need to see how cash was actually generated and spent.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company)
    return finish("46_king_iv_ethical_capital_allocation", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# SUBSKILLS 47 TO 50: MULTI-SECTION RECONSTRUCTION & MASTER CASES
# =====================================================================

def subskill_47_reconstructing_complete_cash_flow_statement(r: random.Random) -> Dict[str, Any]:
    """Subskill 47: Multi-Section Extraction & Full Cash Flow Statement Compilation."""
    company, sector, city = pick(r, COMPANIES)
    op_cf = r.randint(1100, 1900) * 1000
    inv_cf = -r.randint(600, 1200) * 1000
    fin_cf = r.choice([-1, 1]) * r.randint(150, 400) * 1000

    net_change = op_cf + inv_cf + fin_cf
    open_cash = r.randint(80, 200) * 1000
    close_cash = open_cash + net_change

    q_text = (
        f"**{company}** completed its annual financial audit. The three activity cash flows are:\n"
        f"• Net cash flow from operating activities: {rand_fmt(op_cf)}\n"
        f"• Net cash flow from investing activities: {rand_bracket_fmt(abs(inv_cf))}\n"
        f"• Net cash flow from financing activities: {rand_fmt(fin_cf) if fin_cf >= 0 else rand_bracket_fmt(abs(fin_cf))}\n"
        f"• Cash and cash equivalents at 1 March 2025 (Opening): {rand_fmt(open_cash)}\n\n"
        f"Determine the **Net change in cash and cash equivalents** and the **Closing cash and cash equivalents** at 28 February 2026."
    )

    net_str = rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)
    close_str = rand_fmt(close_cash) if close_cash >= 0 else rand_bracket_fmt(close_cash)

    options = [
        f"Net Change: {net_str} | Closing Cash: {close_str}",
        f"Net Change: {rand_fmt(op_cf + abs(inv_cf))} | Closing Cash: {rand_fmt(open_cash + op_cf)}",
        f"Net Change: {close_str} | Closing Cash: {net_str}",
        f"Net Change: {rand_bracket_fmt(abs(net_change))} | Closing Cash: {rand_bracket_fmt(abs(close_cash))}",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Statement Compilation:**\n"
        f"1. Net Change = Operating ({rand_fmt(op_cf)}) + Investing ({rand_bracket_fmt(abs(inv_cf))}) + Financing ({fin_cf})\n"
        f"   = **{net_str}**.\n"
        f"2. Closing Cash = Opening ({rand_fmt(open_cash)}) + Net Change ({net_change})\n"
        f"   = **{close_str}**."
    )

    hints = make_hints(
        "Net change = Operating + Investing + Financing.",
        "Closing cash = Opening cash + Net change.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company, opening_cash=open_cash, net_change=net_change)
    return finish("47_reconstructing_complete_cash_flow_statement", q_text, options, ans_idx, worked, hints, diag)


def subskill_48_forensic_audit_cash_flow_reconciliation(r: random.Random) -> Dict[str, Any]:
    """Subskill 48: Forensic Reconciliation of Discrepancies between Balance Sheet & CFS."""
    company, sector, city = pick(r, COMPANIES)
    discrepancy = r.randint(45, 120) * 1000

    q_text = (
        f"During a forensic audit of **{company}**, the auditor noted that the net change in cash on the "
        f"Cash Flow Statement did not reconcile with the movement between the opening and closing bank balances "
        f"by **{rand_fmt(discrepancy)}**.\n\n"
        f"Which of the following unrecorded transactions could account for this exact cash discrepancy?"
    )

    options = [
        f"An unrecorded direct EFT payment of {rand_fmt(discrepancy)} made to a major trade supplier that was omitted from the Cash Payments Journal and Cash Flow Statement.",
        f"Depreciation expense of {rand_fmt(discrepancy)} calculated on office buildings.",
        f"A bad debt of {rand_fmt(discrepancy)} written off against an insolvent debtor.",
        f"A credit purchase of trading inventory amounting to {rand_fmt(discrepancy)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Forensic Audit Analysis:**\n"
        f"1. Non-cash entries like depreciation and bad debts write-offs do not cause bank balance discrepancies.\n"
        f"2. Credit purchases on their own do not touch the bank account until settled.\n"
        f"3. An **unrecorded cash payment (EFT)** of {rand_fmt(discrepancy)} omitted from the accounting journals "
        f"creates an immediate discrepancy between the bank statement and the Cash Flow Statement records."
    )

    hints = make_hints(
        "Which option represents an actual physical movement of cash through the bank?",
        "Only cash transactions create discrepancies between cash statements and bank balances.",
        worked,
    )

    diag = build_cash_position_trajectory_svg(r, company)
    return finish("48_forensic_audit_cash_flow_reconciliation", q_text, options, ans_idx, worked, hints, diag)


def subskill_49_strategic_advisory_directors_expansion(r: random.Random) -> Dict[str, Any]:
    """Subskill 49: Advisory Memo to Directors on Financing Fixed Asset Expansion."""
    company, sector, city = pick(r, COMPANIES)
    capex_required = r.randint(2500, 5000) * 1000
    free_cash = r.randint(1200, 2000) * 1000
    shortfall = capex_required - free_cash

    q_text = (
        f"The board of **{company}** intends to undertake a capital expansion costing **{rand_fmt(capex_required)}**. "
        f"Current operations generate **{rand_fmt(free_cash)}** in surplus cash after dividends and working capital. "
        f"The current debt-equity ratio is 0.7 : 1.\n\n"
        f"What financing strategy should the Chief Financial Officer (CFO) recommend to fund the {rand_fmt(shortfall)} shortfall?"
    )

    options = [
        f"Fund {rand_fmt(free_cash)} from internal operating cash reserves, and raise the remaining {rand_fmt(shortfall)} through a rights issue of ordinary shares to prevent excessive debt gearing.",
        f"Finance the entire {rand_fmt(capex_required)} through a short-term bank overdraft with immediate daily interest.",
        f"Halt all supplier payments for 180 days to accumulate the cash needed for the factory expansion.",
        f"Borrow {rand_fmt(capex_required)} from a commercial bank at prime plus 4% without utilizing any internal cash.",
    ]
    ans_idx = 0

    worked = (
        f"**Strategic Advisory Recommendation:**\n"
        f"1. **Internal equity utilization:** First deploy surplus operating cash of {rand_fmt(free_cash)} (cheapest source of capital, zero debt risk).\n"
        f"2. **Funding the shortfall:** With an existing debt-equity ratio of 0.7 : 1, taking on more debt would elevate financial risk.\n"
        f"3. Raising {rand_fmt(shortfall)} via an issue of ordinary shares protects the company's solvency and maintains conservative gearing."
    )

    hints = make_hints(
        "Deploy internal cash first, then consider the debt-equity ratio.",
        "If debt is already high, issuing shares is safer than borrowing more.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(r, company, investing_cf=-capex_required, financing_cf=shortfall)
    return finish("49_strategic_advisory_directors_expansion", q_text, options, ans_idx, worked, hints, diag)


def subskill_50_comprehensive_cash_flow_master_case(r: random.Random) -> Dict[str, Any]:
    """Subskill 50: Comprehensive Master Case: Complete Note 1, Note 2 & Cash Flow Statement integration."""
    company, sector, city = pick(r, COMPANIES)
    # Master integrated parameters:
    net_profit_before_tax = r.randint(1100, 1800) * 1000
    deprec = r.randint(140, 260) * 1000
    interest_exp = r.randint(45, 90) * 1000
    op_profit_before_wc = net_profit_before_tax + deprec + interest_exp

    wc_net = -r.randint(60, 140) * 1000
    cash_gen_ops = op_profit_before_wc + wc_net

    interest_paid = interest_exp
    tax_paid = r.randint(280, 480) * 1000
    div_paid = r.randint(180, 360) * 1000
    net_operating_cf = cash_gen_ops - interest_paid - tax_paid - div_paid

    capex = r.randint(700, 1300) * 1000
    disposal_proceeds = r.randint(100, 250) * 1000
    net_investing_cf = -capex + disposal_proceeds

    shares_issued = r.randint(400, 800) * 1000
    loan_repaid = r.randint(150, 300) * 1000
    net_financing_cf = shares_issued - loan_repaid

    net_change = net_operating_cf + net_investing_cf + net_financing_cf
    open_cash = r.randint(100, 250) * 1000
    close_cash = open_cash + net_change

    q_text = (
        f"**Comprehensive Master Case — {company}**\n"
        f"You are presented with audited financial summary data for the year ended 28 February 2026:\n"
        f"• Operating profit before working capital changes: {rand_fmt(op_profit_before_wc)}\n"
        f"• Net working capital changes: {rand_bracket_fmt(abs(wc_net))}\n"
        f"• Total operating outflows (Interest paid {rand_bracket_fmt(interest_paid)}, Taxation paid {rand_bracket_fmt(tax_paid)}, Dividends paid {rand_bracket_fmt(div_paid)}): {rand_bracket_fmt(interest_paid + tax_paid + div_paid)}\n"
        f"• Net cash from investing activities: {rand_bracket_fmt(abs(net_investing_cf))}\n"
        f"• Net cash from financing activities: {rand_fmt(net_financing_cf)}\n"
        f"• Cash and cash equivalents on 1 March 2025: {rand_fmt(open_cash)}\n\n"
        f"Calculate the **Net cash from operating activities**, **Net change in cash**, and **Closing cash and cash equivalents**."
    )

    op_str = rand_fmt(net_operating_cf)
    net_str = rand_fmt(net_change) if net_change >= 0 else rand_bracket_fmt(net_change)
    close_str = rand_fmt(close_cash) if close_cash >= 0 else rand_bracket_fmt(close_cash)

    options = [
        f"Net Operating Cash: {op_str} | Net Change: {net_str} | Closing Cash: {close_str}",
        f"Net Operating Cash: {rand_fmt(cash_gen_ops)} | Net Change: {close_str} | Closing Cash: {net_str}",
        f"Net Operating Cash: {op_str} | Net Change: {rand_fmt(abs(net_change))} | Closing Cash: {rand_fmt(open_cash)}",
        f"Net Operating Cash: {rand_bracket_fmt(net_operating_cf)} | Net Change: {net_str} | Closing Cash: {close_str}",
    ]
    ans_idx = 0

    worked = (
        f"**Master Case Step-by-Step Solution:**\n"
        f"1. **Cash Generated from Operations** = Operating Profit ({rand_fmt(op_profit_before_wc)}) + WC ({rand_bracket_fmt(abs(wc_net))}) = {rand_fmt(cash_gen_ops)}.\n"
        f"2. **Net Cash from Operating Activities** = {rand_fmt(cash_gen_ops)} - {rand_fmt(interest_paid + tax_paid + div_paid)} = **{op_str}**.\n"
        f"3. **Net Change in Cash** = Operating ({op_str}) + Investing ({rand_bracket_fmt(abs(net_investing_cf))}) + Financing ({rand_fmt(net_financing_cf)})\n"
        f"   = **{net_str}**.\n"
        f"4. **Closing Cash and Cash Equivalents** = Opening ({rand_fmt(open_cash)}) + Net Change ({net_change}) = **{close_str}**."
    )

    hints = make_hints(
        "Step 1: Cash from operations minus interest, tax, and dividends = Net operating cash.",
        "Step 2: Sum Operating + Investing + Financing = Net change in cash.",
        worked,
    )

    diag = build_cash_flow_waterfall_svg(
        r, company,
        operating_cf=net_operating_cf,
        investing_cf=net_investing_cf,
        financing_cf=net_financing_cf,
    )
    return finish("50_comprehensive_cash_flow_master_case", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_shares_issued_cash_inflow": lambda seed, **kw: subskill_26_shares_issued_cash_inflow(random.Random(seed)),
    "27_share_buyback_total_cash_outflow": lambda seed, **kw: subskill_27_share_buyback_total_cash_outflow(random.Random(seed)),
    "28_share_buyback_split_note_reconciliation": lambda seed, **kw: subskill_28_share_buyback_split_note_reconciliation(random.Random(seed)),
    "29_long_term_loan_proceeds_inflow": lambda seed, **kw: subskill_29_long_term_loan_proceeds_inflow(random.Random(seed)),
    "30_long_term_loan_repayments_outflow": lambda seed, **kw: subskill_30_long_term_loan_repayments_outflow(random.Random(seed)),
    "31_net_borrowings_movement_reconciliation": lambda seed, **kw: subskill_31_net_borrowings_movement_reconciliation(random.Random(seed)),
    "32_net_cash_financing_activities_total": lambda seed, **kw: subskill_32_net_cash_financing_activities_total(random.Random(seed)),
    "33_net_change_cash_equivalents_total": lambda seed, **kw: subskill_33_net_change_cash_equivalents_total(random.Random(seed)),
    "34_cash_equivalents_opening_balance": lambda seed, **kw: subskill_34_cash_equivalents_opening_balance(random.Random(seed)),
    "35_cash_equivalents_closing_balance": lambda seed, **kw: subskill_35_cash_equivalents_closing_balance(random.Random(seed)),
    "36_bank_overdraft_impact_cash_equivalents": lambda seed, **kw: subskill_36_bank_overdraft_impact_cash_equivalents(random.Random(seed)),
    "37_cash_float_petty_cash_inclusion": lambda seed, **kw: subskill_37_cash_float_petty_cash_inclusion(random.Random(seed)),
    "38_cash_equivalents_equilibrium_proof": lambda seed, **kw: subskill_38_cash_equivalents_equilibrium_proof(random.Random(seed)),
    "39_operating_cash_flow_ratio_analysis": lambda seed, **kw: subskill_39_operating_cash_flow_ratio_analysis(random.Random(seed)),
    "40_cash_flow_adequacy_ratio": lambda seed, **kw: subskill_40_cash_flow_adequacy_ratio(random.Random(seed)),
    "41_cash_reinvestment_ratio": lambda seed, **kw: subskill_41_cash_reinvestment_ratio(random.Random(seed)),
    "42_financing_structure_gearing_diagnosis": lambda seed, **kw: subskill_42_financing_structure_gearing_diagnosis(random.Random(seed)),
    "43_liquidity_crisis_early_warning": lambda seed, **kw: subskill_43_liquidity_crisis_early_warning(random.Random(seed)),
    "44_dividend_sustainability_evaluation": lambda seed, **kw: subskill_44_dividend_sustainability_evaluation(random.Random(seed)),
    "45_internal_control_cash_governance": lambda seed, **kw: subskill_45_internal_control_cash_governance(random.Random(seed)),
    "46_king_iv_ethical_capital_allocation": lambda seed, **kw: subskill_46_king_iv_ethical_capital_allocation(random.Random(seed)),
    "47_reconstructing_complete_cash_flow_statement": lambda seed, **kw: subskill_47_reconstructing_complete_cash_flow_statement(random.Random(seed)),
    "48_forensic_audit_cash_flow_reconciliation": lambda seed, **kw: subskill_48_forensic_audit_cash_flow_reconciliation(random.Random(seed)),
    "49_strategic_advisory_directors_expansion": lambda seed, **kw: subskill_49_strategic_advisory_directors_expansion(random.Random(seed)),
    "50_comprehensive_cash_flow_master_case": lambda seed, **kw: subskill_50_comprehensive_cash_flow_master_case(random.Random(seed)),
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

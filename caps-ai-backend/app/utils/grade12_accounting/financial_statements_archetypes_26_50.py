"""Grade 12 Accounting Term 1 Topic 3: Companies: Financial Statements and Notes.
Archetypes 26 through 50 (Pillars 2, 3 & 4: Asset notes, Equity Notes 7 & 8, Liability Note 9, Equilibrium & Master Cases).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.financial_statements_common import (
    make_financial_statements_question,
    num_fmt,
    pct_fmt,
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


def _b26_sars_prepaid_asset(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    assessed_tax = rng.randint(20, 45) * 10_000
    provisional_paid = assessed_tax + rng.randint(5, 18) * 1_000
    overpayment = provisional_paid - assessed_tax

    prompt = (
        f"During the financial year ended 28 February 2024, Alexandra Holdings Ltd made provisional income tax payments "
        f"totaling {rand_fmt(provisional_paid)} to SARS. The final income tax assessment for the year was {rand_fmt(assessed_tax)}.\n\n"
        f"Refer to the balance sheet structure. How must the balance on the SARS (Income Tax) account be classified on the "
        f"Statement of Financial Position on 28 February 2024?"
    )
    correct = f"Current Asset under Trade and Other Receivables of {rand_fmt(overpayment)}"
    distractors = [
        f"Current Liability under Trade and Other Payables of {rand_fmt(overpayment)}",
        f"Operating Expense in the Income Statement of {rand_fmt(provisional_paid)}",
        f"Non-Current Asset under Financial Assets of {rand_fmt(overpayment)}",
    ]
    sol = [
        f"Provisional tax payments: {rand_fmt(provisional_paid)} (Debit side of SARS account).",
        f"Assessed income tax: {rand_fmt(assessed_tax)} (Credit side of SARS account).",
        f"Because provisional payments exceed the assessment, SARS owes the company: {rand_fmt(provisional_paid)} - {rand_fmt(assessed_tax)} = {rand_fmt(overpayment)}.",
        f"This is a Debit balance and is classified as a {correct}.",
    ]
    hints = [
        "When provisional tax payments exceed the assessed tax, the company has overpaid SARS.",
        "An overpayment is an amount receivable from SARS (a Current Asset).",
        f"The difference is {rand_fmt(provisional_paid)} - {rand_fmt(assessed_tax)} = {rand_fmt(overpayment)}.",
    ]
    return make_financial_statements_question(
        "26_trade_and_other_receivables_note_6_sars_income_tax_prepaid",
        "SARS Income Tax Prepaid Asset Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(assessed_tax * 5, assessed_tax * 3, assessed_tax * 2),
        misconception_tags=["sars_tax_asset_vs_liability_reversal", "note_6_sars_prepayment"],
    )


def _b27_receivables_full_schedule(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    net_debtors = rng.randint(20, 45) * 10_000
    prepaid_exp = rng.randint(6, 18) * 1_000
    accrued_inc = rng.randint(8, 24) * 1_000
    sars_asset = rng.randint(5, 15) * 1_000
    total_note_6 = net_debtors + prepaid_exp + accrued_inc + sars_asset

    prompt = (
        f"Compile Note 6 Trade and Other Receivables for Mpumalanga Timber Ltd on 30 June 2024 from the following verified balances:\n\n"
        f"- Net Trade Debtors: {rand_fmt(net_debtors)}\n"
        f"- Prepaid Advertising: {rand_fmt(prepaid_exp)}\n"
        f"- Accrued Rent Income: {rand_fmt(accrued_inc)}\n"
        f"- SARS (Income Tax - provisional overpayment): {rand_fmt(sars_asset)}\n\n"
        f"Calculate the total Trade and Other Receivables to be disclosed on the Balance Sheet."
    )
    correct = rand_fmt(total_note_6)
    distractors = [
        rand_fmt(net_debtors + prepaid_exp + accrued_inc),
        rand_fmt(net_debtors),
        rand_fmt(total_note_6 + 10_000),
    ]
    sol = [
        f"Note 6 Schedule Aggregation:\n"
        f"Net Trade Debtors: {rand_fmt(net_debtors)}\n"
        f"+ Prepaid Advertising: {rand_fmt(prepaid_exp)}\n"
        f"+ Accrued Rent Income: {rand_fmt(accrued_inc)}\n"
        f"+ SARS (Income Tax): {rand_fmt(sars_asset)}\n"
        f"Total Note 6 = {correct}.",
    ]
    hints = [
        "Include all four components: net debtors, prepayments, accrued income, and SARS tax receivable.",
        "Sum all four receivable lines.",
        f"{rand_fmt(net_debtors)} + {rand_fmt(prepaid_exp)} + {rand_fmt(accrued_inc)} + {rand_fmt(sars_asset)} = {correct}.",
    ]
    return make_financial_statements_question(
        "27_trade_and_other_receivables_note_6_full_schedule",
        "Note 6 Trade and Other Receivables Schedule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_note_6 * 4, total_note_6 * 3, total_note_6),
        misconception_tags=["note_6_schedule_omission", "receivables_components_aggregation"],
    )


def _b28_cash_and_cash_equivalents(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bank_favourable = rng.randint(30, 80) * 10_000
    petty_cash = rng.randint(2, 6) * 1_000
    cash_float = rng.randint(1, 4) * 1_000
    short_term_fd = rng.randint(5, 15) * 10_000
    total_cash = bank_favourable + petty_cash + cash_float + short_term_fd

    prompt = (
        f"The cash and liquid balances of Durban Marine Ltd on 28 February 2024 include:\n\n"
        f"- Favourable bank account balance: {rand_fmt(bank_favourable)}\n"
        f"- Petty cash imprest amount: {rand_fmt(petty_cash)}\n"
        f"- Cash float in till drawers: {rand_fmt(cash_float)}\n"
        f"- Fixed deposit at Investec maturing in April 2024: {rand_fmt(short_term_fd)}\n\n"
        f"Calculate the total Cash and Cash Equivalents to be presented on the Statement of Financial Position."
    )
    correct = rand_fmt(total_cash)
    distractors = [
        rand_fmt(bank_favourable + petty_cash + cash_float),
        rand_fmt(bank_favourable),
        rand_fmt(total_cash - petty_cash),
    ]
    sol = [
        f"Cash and Cash Equivalents combines all immediately accessible cash and short-term investments maturing within 12 months.",
        f"Bank ({rand_fmt(bank_favourable)}) + Petty Cash ({rand_fmt(petty_cash)}) + Cash Float ({rand_fmt(cash_float)}) + Maturing Fixed Deposit ({rand_fmt(short_term_fd)}) = {correct}.",
    ]
    hints = [
        "Include the short-term fixed deposit maturing within 12 months as a cash equivalent.",
        "Add all four liquid cash and investment balances.",
        f"{rand_fmt(bank_favourable)} + {rand_fmt(petty_cash)} + {rand_fmt(cash_float)} + {rand_fmt(short_term_fd)} = {correct}.",
    ]
    return make_financial_statements_question(
        "28_cash_and_cash_equivalents_components",
        "Cash and Cash Equivalents Composition",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_cash * 4, total_cash * 3, total_cash),
        misconception_tags=["cash_equivalents_maturing_deposit_omission", "cash_float_classification"],
    )


def _b29_valuation_principles(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cost = rng.randint(40, 90) * 10_000
    market_val = cost + rng.randint(15, 35) * 10_000
    acc_dep = rng.randint(8, 20) * 10_000
    cv = cost - acc_dep

    prompt = (
        f"Kruger Safari Ltd purchased specialized game-viewing vehicles 3 years ago for {rand_fmt(cost)}. "
        f"Current accumulated depreciation is {rand_fmt(acc_dep)}. A certified motor vehicle appraiser recently valued the "
        f"fleet at a current replacement market value of {rand_fmt(market_val)}.\n\n"
        f"In accordance with South African GAAP/IFRS historical cost and prudence principles, at what value must the vehicles "
        f"be reflected in the Statement of Financial Position on 28 February 2024?"
    )
    correct = f"Carrying Value of {rand_fmt(cv)} (Cost of {rand_fmt(cost)} less Accumulated Depreciation of {rand_fmt(acc_dep)})"
    distractors = [
        f"Current Market Value of {rand_fmt(market_val)}",
        f"Original Historical Cost of {rand_fmt(cost)} without deducting depreciation",
        f"Net Realisable Value of {rand_fmt(market_val - acc_dep)}",
    ]
    sol = [
        f"Under GAAP/IFRS, fixed tangible assets are recorded at Historical Cost less Accumulated Depreciation (Carrying Value).",
        f"The prudence principle prevents upward revaluations of vehicles based purely on market estimates.",
        f"Carrying value = {rand_fmt(cost)} - {rand_fmt(acc_dep)} = {rand_fmt(cv)}.",
    ]
    hints = [
        "Vehicles are reflected at historical cost less accumulated depreciation (carrying value).",
        "Market value appraisals are not used to inflate asset balances on the Balance Sheet.",
        f"{rand_fmt(cost)} - {rand_fmt(acc_dep)} = {rand_fmt(cv)}.",
    ]
    return make_financial_statements_question(
        "29_carrying_value_vs_historical_cost_valuation_principles",
        "Asset Valuation GAAP Principles",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="fixed",
        fixed_vals=(cost, 0, 0, acc_dep, cv),
        misconception_tags=["market_value_balance_sheet_error", "historical_cost_prudence_violation"],
    )


def _b30_current_assets_synthesis(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    inv = rng.randint(35, 75) * 10_000
    rec = rng.randint(25, 55) * 10_000
    cash = rng.randint(10, 30) * 10_000
    total_ca = inv + rec + cash

    prompt = (
        f"The audited notes to the financial statements of Port Elizabeth Motors Ltd on 31 December 2024 indicate:\n\n"
        f"- Note 5 Inventories: {rand_fmt(inv)}\n"
        f"- Note 6 Trade and Other Receivables: {rand_fmt(rec)}\n"
        f"- Cash and Cash Equivalents: {rand_fmt(cash)}\n\n"
        f"Refer to the balance sheet structure. Calculate the Total Current Assets figure for the Statement of Financial Position."
    )
    correct = rand_fmt(total_ca)
    distractors = [
        rand_fmt(inv + rec),
        rand_fmt(total_ca - cash),
        rand_fmt(total_ca + 50_000),
    ]
    sol = [
        f"Current Assets is the sum of the three operational liquidity pillars:\n"
        f"Inventories ({rand_fmt(inv)}) + Trade and Other Receivables ({rand_fmt(rec)}) + Cash and Cash Equivalents ({rand_fmt(cash)}).",
        f"Total Current Assets = {correct}.",
    ]
    hints = [
        "Total Current Assets = Inventories + Receivables + Cash and Cash Equivalents.",
        "Add all three current asset categories.",
        f"{rand_fmt(inv)} + {rand_fmt(rec)} + {rand_fmt(cash)} = {correct}.",
    ]
    return make_financial_statements_question(
        "30_current_assets_three_pillars_synthesis",
        "Total Current Assets Three Pillars Synthesis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_ca * 2, total_ca + 200_000, total_ca - 200_000),
        misconception_tags=["current_assets_three_pillars_error", "total_current_assets_omission"],
    )


def _b31_authorized_vs_issued(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    auth_shares = rng.randint(15, 30) * 100_000
    issued_shares = rng.randint(6, 12) * 100_000
    unissued_shares = auth_shares - issued_shares

    prompt = (
        f"The Memorandum of Incorporation (MOI) of Protea Technologies Ltd authorises {num_fmt(auth_shares)} ordinary shares "
        f"of no par value. On 1 March 2023, {num_fmt(issued_shares)} ordinary shares were in issue.\n\n"
        f"In Note 7 (Ordinary Share Capital), what information must be disclosed regarding authorised and unissued shares?"
    )
    correct = f"Disclose {num_fmt(auth_shares)} authorised shares; {num_fmt(unissued_shares)} shares remain unissued under control of directors"
    distractors = [
        f"Disclose {num_fmt(auth_shares)} authorised shares with monetary Rand value as share capital",
        f"Only disclose the {num_fmt(issued_shares)} issued shares; authorised shares are omitted",
        f"Record {num_fmt(unissued_shares)} unissued shares as a non-current asset on the Balance Sheet",
    ]
    sol = [
        f"Under South African Companies Act and IFRS, ordinary shares have no par value.",
        f"Note 7 states the total authorised share capital in number of shares: {num_fmt(auth_shares)}.",
        f"The unissued shares ({num_fmt(auth_shares)} - {num_fmt(issued_shares)} = {num_fmt(unissued_shares)}) remain under the control of directors.",
    ]
    hints = [
        "Authorised shares have no Rand amount entered into financial statements; only the number of shares is disclosed.",
        "Unissued shares are the difference between authorised and issued shares.",
        f"{num_fmt(auth_shares)} - {num_fmt(issued_shares)} = {num_fmt(unissued_shares)} unissued shares.",
    ]
    return make_financial_statements_question(
        "31_ordinary_share_capital_note_7_authorized_vs_issued",
        "Authorised vs Issued Share Capital Note 7",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(1_000_000, 600_000, 400_000),
        misconception_tags=["authorised_shares_monetary_value_error", "unissued_shares_asset_misconception"],
    )


def _b32_new_share_issue(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    existing_shares = rng.randint(4, 8) * 100_000
    existing_cap = existing_shares * 5  # R5 average
    new_shares = rng.randint(1, 3) * 100_000
    issue_price = rng.choice([6, 7, 8, 9])
    new_funds = new_shares * issue_price
    total_cap = existing_cap + new_funds
    total_shares = existing_shares + new_shares

    prompt = (
        f"On 1 March 2023, Witbank Mining Ltd had {num_fmt(existing_shares)} ordinary shares in issue with a share capital "
        f"balance of {rand_fmt(existing_cap)}.\n\n"
        f"On 1 September 2023, the company issued an additional {num_fmt(new_shares)} ordinary shares at R{issue_price} each.\n\n"
        f"Calculate the total Ordinary Share Capital to be reported in Note 7 at year-end (28 February 2024)."
    )
    correct = rand_fmt(total_cap)
    distractors = [
        rand_fmt(existing_cap),
        rand_fmt(new_funds),
        rand_fmt(total_cap - new_funds // 2),
    ]
    sol = [
        f"Opening Ordinary Share Capital: {rand_fmt(existing_cap)}.",
        f"New issue proceeds: {num_fmt(new_shares)} shares × R{issue_price} = {rand_fmt(new_funds)}.",
        f"Total Ordinary Share Capital = {rand_fmt(existing_cap)} + {rand_fmt(new_funds)} = {correct}.",
    ]
    hints = [
        "New shares issued during the year are added to Ordinary Share Capital at their issue price.",
        f"Multiply {num_fmt(new_shares)} shares by R{issue_price} and add to {rand_fmt(existing_cap)}.",
        f"{rand_fmt(existing_cap)} + {rand_fmt(new_funds)} = {correct}.",
    ]
    return make_financial_statements_question(
        "32_ordinary_share_capital_note_7_new_share_issue",
        "New Share Issue Note 7 Accounting",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_cap * 2, total_cap, total_cap),
        misconception_tags=["new_share_issue_retained_income_error", "share_capital_addition"],
    )


def _b33_share_repurchase_average(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_shares = rng.randint(5, 10) * 100_000
    avg_price = rng.choice([5, 6, 7, 8])
    total_cap = total_shares * avg_price
    repurchased_shares = rng.randint(4, 9) * 10_000
    repurchase_price = avg_price + rng.choice([2, 3, 4])  # Paid more than avg

    cap_reduction = repurchased_shares * avg_price
    retained_reduction = repurchased_shares * (repurchase_price - avg_price)
    total_cash_paid = repurchased_shares * repurchase_price

    prompt = (
        f"Sun City Resort Ltd had {num_fmt(total_shares)} ordinary shares in issue with share capital of {rand_fmt(total_cap)} "
        f"(average issue price R{avg_price:.2f} per share).\n\n"
        f"On 15 January 2024, the company repurchased {num_fmt(repurchased_shares)} ordinary shares from a retiring shareholder "
        f"at R{repurchase_price:.2f} per share.\n\n"
        f"In Note 7 (Ordinary Share Capital), calculate the amount by which Share Capital is reduced for the repurchase."
    )
    correct = rand_fmt(cap_reduction)
    distractors = [
        rand_fmt(total_cash_paid),
        rand_fmt(retained_reduction),
        rand_fmt(cap_reduction + retained_reduction),
    ]
    sol = [
        f"'Under South African National Curriculum Standards, shares repurchased reduce Ordinary Share Capital at the average issue price.'",
        f"Average issue price = {rand_fmt(total_cap)} / {num_fmt(total_shares)} = R{avg_price:.2f}.",
        f"Reduction in Share Capital (Note 7) = {num_fmt(repurchased_shares)} shares × R{avg_price:.2f} = {correct}.",
        f"(The premium of {rand_fmt(retained_reduction)} is debited to Retained Income).",
    ]
    hints = [
        "In Note 7, share buy-backs are always deducted at the average issue price per share.",
        f"Multiply {num_fmt(repurchased_shares)} shares by the average price of R{avg_price:.2f}.",
        f"{num_fmt(repurchased_shares)} × R{avg_price:.2f} = {correct}.",
    ]
    return make_financial_statements_question(
        "33_ordinary_share_capital_note_7_share_repurchase_average",
        "Share Buy-Back at Average Price Note 7",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_cap * 2, total_cap, total_cap),
        misconception_tags=["repurchase_total_cash_debit_error", "average_issue_price_rule"],
    )


def _b34_share_capital_closing_schedule(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_shares = 500_000
    open_cap = open_shares * 6
    issued_shares = 100_000
    issue_price = 8
    repurchased_shares = 50_000
    # Weighted average after issue:
    shares_before_buy = open_shares + issued_shares
    cap_before_buy = open_cap + (issued_shares * issue_price)
    avg_price = cap_before_buy / shares_before_buy  # (3 000 000 + 800 000)/600 000 = R6,333...
    # For clean figures:
    open_shares = 400_000
    open_cap = 2_400_000  # R6,00
    issued_shares = 100_000
    issued_cap = 600_000  # R6,00
    repurchased_shares = 50_000
    avg_p = 6
    repurchased_cap = repurchased_shares * avg_p  # 300 000
    closing_cap = open_cap + issued_cap - repurchased_cap

    prompt = (
        f"The movements in ordinary share capital of Swartland Milling Ltd for the year ended 30 June 2024 were:\n\n"
        f"- 1 July 2023: {num_fmt(open_shares)} shares in issue: {rand_fmt(open_cap)}\n"
        f"- 1 November 2023: {num_fmt(issued_shares)} new shares issued: {rand_fmt(issued_cap)}\n"
        f"- 1 May 2024: {num_fmt(repurchased_shares)} shares bought back at average issue price: {rand_fmt(repurchased_cap)}\n\n"
        f"Calculate the closing Ordinary Share Capital balance in Note 7 on 30 June 2024."
    )
    correct = rand_fmt(closing_cap)
    distractors = [
        rand_fmt(open_cap + issued_cap),
        rand_fmt(open_cap - repurchased_cap),
        rand_fmt(closing_cap + repurchased_cap),
    ]
    sol = [
        f"Opening Ordinary Share Capital: {rand_fmt(open_cap)}.",
        f"Add new shares issued: +{rand_fmt(issued_cap)}.",
        f"Deduct shares repurchased at average issue price: -{rand_fmt(repurchased_cap)}.",
        f"Closing balance (Note 7) = {rand_fmt(open_cap)} + {rand_fmt(issued_cap)} - {rand_fmt(repurchased_cap)} = {correct}.",
    ]
    hints = [
        "Opening share capital + new shares issued - shares repurchased = closing share capital.",
        f"Evaluate {rand_fmt(open_cap)} + {rand_fmt(issued_cap)} - {rand_fmt(repurchased_cap)} carefully and verify the Rand amount.",
        "Make sure to subtract the repurchased shares.",
    ]
    return make_financial_statements_question(
        "34_ordinary_share_capital_note_7_closing_schedule",
        "Note 7 Ordinary Share Capital Schedule Closing Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(closing_cap * 2, closing_cap, closing_cap),
        misconception_tags=["note_7_closing_balance_error", "share_capital_movements"],
    )


def _b35_retained_income_opening_np(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_retained = rng.randint(25, 60) * 10_000
    np_after_tax = rng.randint(30, 70) * 10_000
    subtotal = open_retained + np_after_tax

    prompt = (
        f"Note 8 Retained Income of Richards Bay Coal Ltd on 1 March 2023 showed an opening balance of {rand_fmt(open_retained)}. "
        f"The audited Net Profit After Tax for the financial year ended 28 February 2024 was {rand_fmt(np_after_tax)}.\n\n"
        f"Before taking dividends into account, calculate the total accumulated earnings available for distribution."
    )
    correct = rand_fmt(subtotal)
    distractors = [
        rand_fmt(open_retained),
        rand_fmt(np_after_tax),
        rand_fmt(subtotal - 50_000),
    ]
    sol = [
        f"Opening Retained Income = {rand_fmt(open_retained)}.",
        f"Add Net Profit After Tax for the year = +{rand_fmt(np_after_tax)}.",
        f"Subtotal available earnings = {rand_fmt(open_retained)} + {rand_fmt(np_after_tax)} = {correct}.",
    ]
    hints = [
        "Net Profit After Tax increases the accumulated Retained Income of the company.",
        "Add the profit after tax to the opening retained income.",
        f"{rand_fmt(open_retained)} + {rand_fmt(np_after_tax)} = {correct}.",
    ]
    return make_financial_statements_question(
        "35_retained_income_note_8_opening_and_net_profit",
        "Retained Income Note 8 Profit Addition",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(subtotal * 3, subtotal, subtotal * 2),
        misconception_tags=["net_profit_before_tax_in_note_8_error", "retained_income_accumulation"],
    )


def _b36_retained_income_dividends(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interim_div = rng.randint(15, 35) * 10_000
    final_div = rng.randint(20, 45) * 10_000
    total_div = interim_div + final_div
    available = total_div + rng.randint(20, 50) * 10_000
    retained_end = available - total_div

    prompt = (
        f"At year-end 31 December 2024, Knysna Hardwoods Ltd had accumulated profits of {rand_fmt(available)} before dividends. "
        f"The directors declared and accounted for the following dividends:\n\n"
        f"- Interim dividends paid during year: {rand_fmt(interim_div)}\n"
        f"- Final dividends declared on 31 December 2024: {rand_fmt(final_div)}\n\n"
        f"Calculate the total deduction for Dividends in Note 8 (Retained Income)."
    )
    correct = rand_fmt(total_div)
    distractors = [
        rand_fmt(interim_div),
        rand_fmt(final_div),
        rand_fmt(retained_end),
    ]
    sol = [
        f"Dividends deducted in Note 8 comprises both interim dividends paid and final dividends declared.",
        f"Total dividends deducted = Interim ({rand_fmt(interim_div)}) + Final ({rand_fmt(final_div)}) = {correct}.",
    ]
    hints = [
        "In Note 8, total dividends for the year (interim paid + final declared) are deducted.",
        "Sum interim and final dividends.",
        f"{rand_fmt(interim_div)} + {rand_fmt(final_div)} = {correct}.",
    ]
    return make_financial_statements_question(
        "36_retained_income_note_8_dividends_paid_and_declared",
        "Dividends Deduction in Note 8",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(available * 2, available, available),
        misconception_tags=["final_dividend_omission_in_note_8", "total_dividends_deduction"],
    )


def _b37_repurchase_premium(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    num_shares = rng.randint(3, 8) * 10_000
    avg_price = rng.choice([5, 6, 7])
    repurchase_price = avg_price + rng.choice([2, 3, 4])
    premium_per_share = repurchase_price - avg_price
    total_premium = num_shares * premium_per_share

    prompt = (
        f"Vanderbijl Holdings Ltd repurchased {num_fmt(num_shares)} ordinary shares from a disgruntled shareholder at "
        f"R{repurchase_price:.2f} per share. The weighted average issue price on that date was R{avg_price:.2f} per share.\n\n"
        f"Calculate the amount to be debited to Retained Income (Note 8) for the premium paid above average issue price."
    )
    correct = rand_fmt(total_premium)
    distractors = [
        rand_fmt(num_shares * repurchase_price),
        rand_fmt(num_shares * avg_price),
        rand_fmt(total_premium + 10_000),
    ]
    sol = [
        f"Premium per share = Repurchase Price (R{repurchase_price:.2f}) - Average Issue Price (R{avg_price:.2f}) = R{premium_per_share:.2f}.",
        f"Amount debited to Retained Income (Note 8) = {num_fmt(num_shares)} shares × R{premium_per_share:.2f} = {correct}.",
    ]
    hints = [
        "The excess paid over the average issue price is deducted from Retained Income.",
        f"Evaluate Premium = R{repurchase_price:.2f} - R{avg_price:.2f} carefully and verify the Rand amount.",
        f"{num_fmt(num_shares)} × R{premium_per_share:.2f} = {correct}.",
    ]
    return make_financial_statements_question(
        "37_retained_income_note_8_repurchase_premium",
        "Share Buy-Back Premium Debited to Retained Income",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_premium * 10, total_premium * 5, total_premium * 5),
        misconception_tags=["buyback_premium_share_capital_error", "retained_income_buyback_debit"],
    )


def _b38_retained_income_full_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = rng.randint(20, 50) * 10_000
    np_after_tax = rng.randint(35, 75) * 10_000
    total_div = rng.randint(15, 30) * 10_000
    buyback_premium = rng.randint(2, 8) * 10_000
    closing_bal = open_bal + np_after_tax - total_div - buyback_premium

    prompt = (
        f"The Retained Income (Note 8) movements of Thohoyandou Enterprises Ltd for the year ended 28 February 2024 were:\n\n"
        f"- Balance at beginning of year: {rand_fmt(open_bal)}\n"
        f"- Net Profit after Tax: {rand_fmt(np_after_tax)}\n"
        f"- Repurchase of ordinary shares (premium over average issue price): {rand_fmt(buyback_premium)}\n"
        f"- Dividends on ordinary shares (interim and final): {rand_fmt(total_div)}\n\n"
        f"Calculate the closing balance of Retained Income to be entered on the Balance Sheet."
    )
    correct = rand_fmt(closing_bal)
    distractors = [
        rand_fmt(open_bal + np_after_tax - total_div),
        rand_fmt(open_bal + np_after_tax),
        rand_fmt(closing_bal + buyback_premium),
    ]
    sol = [
        f"Opening Retained Income: {rand_fmt(open_bal)}.",
        f"+ Net Profit after Tax: +{rand_fmt(np_after_tax)}.",
        f"- Share repurchase premium: -{rand_fmt(buyback_premium)}.",
        f"- Dividends: -{rand_fmt(total_div)}.",
        f"Closing Retained Income = {rand_fmt(open_bal)} + {rand_fmt(np_after_tax)} - {rand_fmt(buyback_premium)} - {rand_fmt(total_div)} = {correct}.",
    ]
    hints = [
        "Opening balance + Net profit after tax - Buy-back premium - Dividends = Closing balance.",
        f"Evaluate {rand_fmt(open_bal)} + {rand_fmt(np_after_tax)} - {rand_fmt(buyback_premium)} - {rand_fmt(total_div)} carefully and verify the Rand amount.",
        "Make sure to subtract both the repurchase premium and the dividends.",
    ]
    return make_financial_statements_question(
        "38_retained_income_note_8_full_schedule_reconciliation",
        "Note 8 Retained Income Full Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(closing_bal * 3, closing_bal * 2, closing_bal),
        misconception_tags=["note_8_closing_balance_error", "retained_income_movements_aggregation"],
    )


def _b39_shareholders_equity_consolidation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    share_cap = rng.randint(40, 80) * 100_000
    retained_inc = rng.randint(12, 35) * 100_000
    total_equity = share_cap + retained_inc

    prompt = (
        f"Extract from the notes to the financial statements of Bellville Logistics Ltd on 30 June 2024:\n\n"
        f"- Note 7 Ordinary Share Capital: {rand_fmt(share_cap)}\n"
        f"- Note 8 Retained Income: {rand_fmt(retained_inc)}\n\n"
        f"Refer to the balance sheet structure. Calculate the Total Shareholders' Equity to be shown on the Statement of Financial Position."
    )
    correct = rand_fmt(total_equity)
    distractors = [
        rand_fmt(share_cap),
        rand_fmt(share_cap - retained_inc),
        rand_fmt(total_equity + 100_000),
    ]
    sol = [
        f"Total Shareholders' Equity consists of Ordinary Share Capital (Note 7) and Retained Income (Note 8).",
        f"Total Equity = {rand_fmt(share_cap)} + {rand_fmt(retained_inc)} = {correct}.",
    ]
    hints = [
        "Total Shareholders' Equity = Note 7 + Note 8.",
        "Add Ordinary Share Capital and Retained Income together.",
        f"{rand_fmt(share_cap)} + {rand_fmt(retained_inc)} = {correct}.",
    ]
    return make_financial_statements_question(
        "39_shareholders_equity_total_note_7_and_8_consolidation",
        "Total Shareholders' Equity Consolidation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_equity * 2, total_equity, total_equity),
        misconception_tags=["shareholders_equity_omission", "note_7_and_8_consolidation"],
    )


def _b40_mortgage_loan_split(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_loan = rng.randint(15, 35) * 100_000
    repay_per_month = rng.randint(15, 30) * 1_000
    current_repay = repay_per_month * 12
    non_current_loan = total_loan - current_repay

    prompt = (
        f"On 28 February 2024, Grahamstown Properties Ltd has a mortgage loan from Standard Bank of {rand_fmt(total_loan)}.\n\n"
        f"Adjustment: Capital repayments of {rand_fmt(repay_per_month)} per month must be paid towards the loan during the next "
        f"financial year (ending 28 February 2025).\n\n"
        f"Calculate the Non-Current Liability amount for Mortgage Loan to be shown under Non-Current Liabilities on the Balance Sheet."
    )
    correct = rand_fmt(non_current_loan)
    distractors = [
        rand_fmt(total_loan),
        rand_fmt(current_repay),
        rand_fmt(total_loan + current_repay),
    ]
    sol = [
        f"The capital portion repayable over the next 12 months is classified as a Current Liability (Current portion of loan).",
        f"Next 12 months capital repayments = 12 × {rand_fmt(repay_per_month)} = {rand_fmt(current_repay)}.",
        f"Non-Current Loan = Total Loan ({rand_fmt(total_loan)}) - Current Portion ({rand_fmt(current_repay)}) = {correct}.",
    ]
    hints = [
        "12 months of capital repayments must be subtracted from the loan balance.",
        f"Evaluate Current portion = 12 × {rand_fmt(repay_per_month)} carefully and verify the Rand amount.",
        f"{rand_fmt(total_loan)} - {rand_fmt(current_repay)} = {correct}.",
    ]
    return make_financial_statements_question(
        "40_non_current_liabilities_mortgage_loan_split",
        "Mortgage Loan Non-Current vs Current Split",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_loan * 3, total_loan * 2, total_loan),
        misconception_tags=["current_portion_of_loan_omission", "mortgage_loan_split_error"],
    )


def _b41_trade_creditors_note_9(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    ledger_creditors = rng.randint(18, 40) * 10_000
    unrecorded_invoice = rng.randint(8, 25) * 1_000
    unrecorded_discount = rng.randint(2, 6) * 1_000
    adj_creditors = ledger_creditors + unrecorded_invoice - unrecorded_discount

    prompt = (
        f"The Creditors Control balance of Rustenburg Industrial Ltd on 31 December 2024 was {rand_fmt(ledger_creditors)}.\n\n"
        f"Year-End Adjustments:\n"
        f"1. Credit purchases invoice from Steel Corp for {rand_fmt(unrecorded_invoice)} was received late and not recorded.\n"
        f"2. A discount of {rand_fmt(unrecorded_discount)} granted by creditor Tools Ltd was omitted from the Creditors Journal.\n\n"
        f"Calculate the adjusted Trade Creditors amount for Note 9."
    )
    correct = rand_fmt(adj_creditors)
    distractors = [
        rand_fmt(ledger_creditors + unrecorded_invoice),
        rand_fmt(ledger_creditors - unrecorded_discount),
        rand_fmt(adj_creditors + unrecorded_discount),
    ]
    sol = [
        f"Unrecorded invoice increases creditors: +{rand_fmt(unrecorded_invoice)}.",
        f"Discount received reduces creditors: -{rand_fmt(unrecorded_discount)}.",
        f"Adjusted Trade Creditors = {rand_fmt(ledger_creditors)} + {rand_fmt(unrecorded_invoice)} - {rand_fmt(unrecorded_discount)} = {correct}.",
    ]
    hints = [
        "Add unrecorded purchase invoices and subtract discount received.",
        f"Evaluate {rand_fmt(ledger_creditors)} + {rand_fmt(unrecorded_invoice)} - {rand_fmt(unrecorded_discount)} carefully and verify the Rand amount.",
        "Both adjustments affect the final trade creditors balance.",
    ]
    return make_financial_statements_question(
        "41_trade_and_other_payables_note_9_trade_creditors",
        "Adjusted Trade Creditors Note 9",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(ledger_creditors * 4, ledger_creditors * 3, ledger_creditors),
        misconception_tags=["discount_received_addition_error", "unrecorded_purchases_invoice"],
    )


def _b42_shareholders_for_dividends(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    shares = rng.randint(5, 12) * 100_000
    final_cents = rng.choice([25, 30, 35, 40, 50])
    liability_rand = int(shares * (final_cents / 100))

    prompt = (
        f"On 28 February 2024, the directors of Centurion Pharmaceuticals Ltd had {num_fmt(shares)} shares in issue. "
        f"They declared a final dividend of {final_cents} cents per share, payable on 25 March 2024.\n\n"
        f"Refer to the balance sheet structure. Calculate the liability for Shareholders for Dividends to be included "
        f"in Note 9 (Trade and Other Payables) on 28 February 2024."
    )
    correct = rand_fmt(liability_rand)
    distractors = [
        rand_fmt(liability_rand // 2),
        rand_fmt(liability_rand * 2),
        rand_fmt(liability_rand + 25_000),
    ]
    sol = [
        f"Final dividend declared but unpaid at year-end is an obligation owed to shareholders.",
        f"Shareholders for Dividends = {num_fmt(shares)} shares × R{final_cents / 100:.2f} = {correct}.",
        f"This is classified as a Current Liability under Note 9 Trade and Other Payables.",
    ]
    hints = [
        "Final dividend declared represents a short-term liability payable to shareholders.",
        f"Multiply {num_fmt(shares)} shares by R{final_cents / 100:.2f}.",
        f"{num_fmt(shares)} × {final_cents} cents = {correct}.",
    ]
    return make_financial_statements_question(
        "42_trade_and_other_payables_note_9_shareholders_for_dividends",
        "Shareholders for Dividends Note 9 Liability",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(liability_rand * 6, liability_rand * 4, liability_rand * 2),
        misconception_tags=["shareholders_for_dividends_equity_error", "final_dividend_liability_classification"],
    )


def _b43_sars_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    assessed_tax = rng.randint(25, 50) * 10_000
    provisional_paid = assessed_tax - rng.randint(8, 22) * 1_000
    underpayment = assessed_tax - provisional_paid

    prompt = (
        f"During the year ended 30 June 2024, Richards Bay Engineering Ltd paid provisional income tax of {rand_fmt(provisional_paid)}. "
        f"The company's audited Income Statement reflects an Income Tax expense of {rand_fmt(assessed_tax)} for the year.\n\n"
        f"Refer to the balance sheet structure. How is the balance of the SARS (Income Tax) account classified on 30 June 2024?"
    )
    correct = f"Current Liability under Trade and Other Payables of {rand_fmt(underpayment)}"
    distractors = [
        f"Current Asset under Trade and Other Receivables of {rand_fmt(underpayment)}",
        f"Operating Expense in the Income Statement of {rand_fmt(underpayment)}",
        f"Non-Current Liability under Long-Term Borrowings of {rand_fmt(underpayment)}",
    ]
    sol = [
        f"Total tax assessed for the year: {rand_fmt(assessed_tax)}.",
        f"Provisional tax already paid: {rand_fmt(provisional_paid)}.",
        f"The tax expense exceeds provisional payments: {rand_fmt(assessed_tax)} - {rand_fmt(provisional_paid)} = {rand_fmt(underpayment)}.",
        f"Because the company owes SARS, this Credit balance is classified as a {correct}.",
    ]
    hints = [
        "When assessed tax exceeds provisional payments, the business owes money to SARS.",
        "An amount owed to SARS is a Current Liability under Note 9.",
        f"{rand_fmt(assessed_tax)} - {rand_fmt(provisional_paid)} = {rand_fmt(underpayment)}.",
    ]
    return make_financial_statements_question(
        "43_trade_and_other_payables_note_9_sars_income_tax_liability",
        "SARS Income Tax Liability Note 9",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(assessed_tax * 4, assessed_tax * 2, assessed_tax * 2),
        misconception_tags=["sars_liability_vs_asset_confusion", "note_9_sars_tax_liability"],
    )


def _b44_accruals_and_deferred_income(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    accrued_exp = rng.randint(12, 35) * 1_000
    deferred_inc = rng.randint(8, 24) * 1_000
    creditors_salaries = rng.randint(15, 40) * 1_000
    total_accrued_liab = accrued_exp + deferred_inc + creditors_salaries

    prompt = (
        f"At year-end 28 February 2024, Queenstown Traders Ltd identified the following year-end adjustments:\n\n"
        f"- Accrued electricity and water expense: {rand_fmt(accrued_exp)}\n"
        f"- Tenant rent received in advance for March 2024: {rand_fmt(deferred_inc)}\n"
        f"- Creditors for Salaries (unpaid net salaries for February): {rand_fmt(creditors_salaries)}\n\n"
        f"Calculate the total of these three items to be included in Note 9 (Trade and Other Payables)."
    )
    correct = rand_fmt(total_accrued_liab)
    distractors = [
        rand_fmt(accrued_exp + creditors_salaries),
        rand_fmt(accrued_exp + deferred_inc),
        rand_fmt(total_accrued_liab + 5_000),
    ]
    sol = [
        f"Accrued Expenses: {rand_fmt(accrued_exp)} (expense incurred, not yet paid).\n"
        f"Income Received in Advance: {rand_fmt(deferred_inc)} (unearned income received, obligation to provide service).\n"
        f"Creditors for Salaries: {rand_fmt(creditors_salaries)} (unpaid salary liability).\n"
        f"Total Note 9 Additions = {rand_fmt(accrued_exp)} + {rand_fmt(deferred_inc)} + {rand_fmt(creditors_salaries)} = {correct}.",
    ]
    hints = [
        "All three items represent current obligations payable within 12 months.",
        "Sum accrued expenses, income received in advance, and creditors for salaries.",
        f"{rand_fmt(accrued_exp)} + {rand_fmt(deferred_inc)} + {rand_fmt(creditors_salaries)} = {correct}.",
    ]
    return make_financial_statements_question(
        "44_trade_and_other_payables_note_9_accrued_expenses_and_deferred_income",
        "Accrued Expenses and Deferred Income Note 9",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_accrued_liab * 6, total_accrued_liab * 4, total_accrued_liab * 2),
        misconception_tags=["deferred_income_asset_error", "note_9_accruals_aggregation"],
    )


def _b45_note_9_full_schedule(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    trade_creditors = rng.randint(25, 55) * 10_000
    shareholders_div = rng.randint(8, 20) * 10_000
    sars_tax = rng.randint(3, 12) * 10_000
    accrued_expenses = rng.randint(4, 15) * 1_000
    total_note_9 = trade_creditors + shareholders_div + sars_tax + accrued_expenses

    prompt = (
        f"The accounting records of Tzaneen Citrus Ltd reflect the following current payable items on 30 June 2024:\n\n"
        f"- Trade Creditors Control: {rand_fmt(trade_creditors)}\n"
        f"- Shareholders for Dividends: {rand_fmt(shareholders_div)}\n"
        f"- SARS (Income Tax - owing): {rand_fmt(sars_tax)}\n"
        f"- Accrued Audit Fees: {rand_fmt(accrued_expenses)}\n\n"
        f"Refer to the balance sheet diagram. Calculate the total Trade and Other Payables to be presented in Note 9."
    )
    correct = rand_fmt(total_note_9)
    distractors = [
        rand_fmt(trade_creditors + shareholders_div),
        rand_fmt(total_note_9 - accrued_expenses),
        rand_fmt(total_note_9 + 20_000),
    ]
    sol = [
        f"Note 9 Trade and Other Payables compilation:\n"
        f"Trade Creditors: {rand_fmt(trade_creditors)}\n"
        f"+ Shareholders for Dividends: {rand_fmt(shareholders_div)}\n"
        f"+ SARS (Income Tax): {rand_fmt(sars_tax)}\n"
        f"+ Accrued Audit Fees: {rand_fmt(accrued_expenses)}\n"
        f"Total Note 9 = {correct}.",
    ]
    hints = [
        "Include all trade payables, dividend obligations, tax liabilities, and accrued expenses.",
        "Add all four current liability figures.",
        f"{rand_fmt(trade_creditors)} + {rand_fmt(shareholders_div)} + {rand_fmt(sars_tax)} + {rand_fmt(accrued_expenses)} = {correct}.",
    ]
    return make_financial_statements_question(
        "45_trade_and_other_payables_note_9_full_schedule",
        "Note 9 Trade and Other Payables Full Schedule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_note_9 * 4, total_note_9 * 3, total_note_9),
        misconception_tags=["note_9_full_schedule_omission", "current_liabilities_aggregation"],
    )


def _b46_balance_sheet_total_assets(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    nca = rng.randint(40, 80) * 100_000
    ca = rng.randint(15, 35) * 100_000
    total_assets = nca + ca

    prompt = (
        f"From the audited Statement of Financial Position of Vryheid Minerals Ltd on 28 February 2024:\n\n"
        f"- Total Non-Current Assets (Notes 3 & 4): {rand_fmt(nca)}\n"
        f"- Total Current Assets (Notes 5 & 6 + Cash): {rand_fmt(ca)}\n\n"
        f"Refer to the balance sheet structure diagram. Calculate Total Assets."
    )
    correct = rand_fmt(total_assets)
    distractors = [
        rand_fmt(nca),
        rand_fmt(nca - ca),
        rand_fmt(total_assets + 200_000),
    ]
    sol = [
        f"Total Assets = Total Non-Current Assets ({rand_fmt(nca)}) + Total Current Assets ({rand_fmt(ca)}).",
        f"Total Assets = {correct}.",
    ]
    hints = [
        "Total Assets is the sum of Non-Current Assets and Current Assets.",
        f"Add {rand_fmt(nca)} and {rand_fmt(ca)}.",
        f"{rand_fmt(nca)} + {rand_fmt(ca)} = {correct}.",
    ]
    return make_financial_statements_question(
        "46_statement_of_financial_position_total_assets",
        "Balance Sheet Total Assets Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_assets, nca, ca),
        misconception_tags=["total_assets_formula_error", "current_plus_non_current_assets"],
    )


def _b47_total_equity_and_liabilities(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    equity = rng.randint(35, 65) * 100_000
    ncl = rng.randint(10, 25) * 100_000
    cl = rng.randint(8, 20) * 100_000
    total_el = equity + ncl + cl

    prompt = (
        f"Extract from the liability and equity section of George Distillers Ltd on 31 December 2024:\n\n"
        f"- Total Shareholders' Equity (Notes 7 & 8): {rand_fmt(equity)}\n"
        f"- Non-Current Liabilities (Long-term loan): {rand_fmt(ncl)}\n"
        f"- Current Liabilities (Note 9 + bank overdraft): {rand_fmt(cl)}\n\n"
        f"Refer to the balance sheet equilibrium diagram. Calculate Total Equity and Liabilities."
    )
    correct = rand_fmt(total_el)
    distractors = [
        rand_fmt(equity + ncl),
        rand_fmt(equity + cl),
        rand_fmt(total_el - 100_000),
    ]
    sol = [
        f"Total Equity and Liabilities = Shareholders' Equity ({rand_fmt(equity)}) + Non-Current Liabilities ({rand_fmt(ncl)}) + Current Liabilities ({rand_fmt(cl)}).",
        f"Total = {correct}.",
    ]
    hints = [
        "Total Equity and Liabilities = Equity + Non-Current Liabilities + Current Liabilities.",
        "Add all three components.",
        f"{rand_fmt(equity)} + {rand_fmt(ncl)} + {rand_fmt(cl)} = {correct}.",
    ]
    return make_financial_statements_question(
        "47_statement_of_financial_position_total_equity_and_liabilities",
        "Total Equity and Liabilities Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_el, equity, ncl + cl),
        misconception_tags=["equity_and_liabilities_formula_error", "non_current_liabilities_omission"],
    )


def _b48_balance_sheet_equilibrium(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    total_assets = rng.randint(60, 110) * 100_000
    equity = rng.randint(35, 65) * 100_000
    ncl = rng.randint(10, 25) * 100_000
    # Equilibrium requires A = E + NCL + CL
    cl = total_assets - equity - ncl

    prompt = (
        f"The accountant of Secunda Petrochemicals Ltd has compiled the following sections of the Balance Sheet on 28 February 2024:\n\n"
        f"- Total Assets: {rand_fmt(total_assets)}\n"
        f"- Total Shareholders' Equity: {rand_fmt(equity)}\n"
        f"- Non-Current Liabilities: {rand_fmt(ncl)}\n\n"
        f"Refer to the balance sheet equilibrium diagram. Applying the fundamental accounting equation (A = E + L), "
        f"calculate the figure for Current Liabilities required to achieve balance sheet equilibrium."
    )
    correct = rand_fmt(cl)
    distractors = [
        rand_fmt(total_assets - equity),
        rand_fmt(equity + ncl),
        rand_fmt(cl + 50_000),
    ]
    sol = [
        f"Accounting Equation Equilibrium: Total Assets = Total Shareholders' Equity + Total Liabilities.",
        f"Total Assets = Equity + Non-Current Liabilities + Current Liabilities.",
        f"Current Liabilities = Total Assets ({rand_fmt(total_assets)}) - Equity ({rand_fmt(equity)}) - Non-Current Liabilities ({rand_fmt(ncl)}).",
        f"Current Liabilities = {correct}.",
    ]
    hints = [
        "In a balanced Balance Sheet, Total Assets must equal Total Equity plus Total Liabilities.",
        f"Subtract Equity ({rand_fmt(equity)}) and Non-Current Liabilities ({rand_fmt(ncl)}) from Total Assets ({rand_fmt(total_assets)}).",
        f"{rand_fmt(total_assets)} - {rand_fmt(equity)} - {rand_fmt(ncl)} = {correct}.",
    ]
    return make_financial_statements_question(
        "48_balance_sheet_accounting_equation_equilibrium",
        "Balance Sheet Accounting Equation Equilibrium",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="balance",
        balance_vals=(total_assets, equity, ncl + cl),
        misconception_tags=["accounting_equation_equilibrium_error", "current_liabilities_balancing_figure"],
    )


def _b49_dual_impact_adjustments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    rent_monthly = rng.randint(15, 30) * 1_000
    # 2 months unpaid (accrued expense)
    accrued_amount = rent_monthly * 2

    prompt = (
        f"On 28 February 2024, audit procedures for Newcastle Textiles Ltd reveal that the rent expense of {rand_fmt(rent_monthly)} "
        f"per month for January and February 2024 has not yet been paid or recorded (totaling {rand_fmt(accrued_amount)}).\n\n"
        f"State the dual impact of this year-end adjustment on the Statement of Comprehensive Income (Income Statement) "
        f"and the Statement of Financial Position (Balance Sheet)."
    )
    correct = f"Increase Rent Expense by {rand_fmt(accrued_amount)} (reducing Net Profit); Increase Trade and Other Payables (Note 9) by {rand_fmt(accrued_amount)}"
    distractors = [
        f"Increase Rent Expense by {rand_fmt(accrued_amount)}; Increase Trade and Other Receivables (Note 6) by {rand_fmt(accrued_amount)}",
        f"Decrease Rent Expense by {rand_fmt(accrued_amount)}; Decrease Trade and Other Payables (Note 9) by {rand_fmt(accrued_amount)}",
        f"Increase Other Operating Income by {rand_fmt(accrued_amount)}; Increase Cash and Cash Equivalents by {rand_fmt(accrued_amount)}",
    ]
    sol = [
        f"Accrued rent expense of {rand_fmt(accrued_amount)} belongs to the current period.",
        f"Income Statement effect: Rent expense increases by {rand_fmt(accrued_amount)}, which decreases operating profit and net profit.",
        f"Balance Sheet effect: An accrued expense liability of {rand_fmt(accrued_amount)} is added to Trade and Other Payables (Note 9).",
    ]
    hints = [
        "Unpaid rent incurred in the current period is an accrued expense.",
        "Expenses increase in the Income Statement, and a current liability is created in Note 9.",
        "Both sides of the double entry must balance.",
    ]
    return make_financial_statements_question(
        "49_year_end_adjustments_dual_impact_income_statement_and_balance_sheet",
        "Year-End Adjustments Dual Financial Statement Impact",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(accrued_amount * 20, accrued_amount * 8, accrued_amount * 4, accrued_amount * 2),
        misconception_tags=["accrued_expense_receivable_confusion", "dual_financial_statement_impact"],
    )


def _b50_master_comprehensive_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales = rng.randint(40, 70) * 100_000
    cos = int(sales * 0.6)  # 60%
    gp = sales - cos
    other_inc = rng.randint(8, 15) * 10_000
    opex = rng.randint(18, 28) * 10_000
    op = gp + other_inc - opex
    interest = rng.randint(2, 6) * 10_000
    np_before_tax = op - interest
    tax = int(np_before_tax * 0.27)
    np_after_tax = np_before_tax - tax

    prompt = (
        f"Master Synthesis: Comprehensive Company Accounts of Rustenburg Platinum Logistics Ltd for the year ended 28 February 2024.\n\n"
        f"Audited Figures:\n"
        f"- Turnover (Sales): {rand_fmt(sales)}\n"
        f"- Cost of Sales: {rand_fmt(cos)}\n"
        f"- Total Other Operating Income: {rand_fmt(other_inc)}\n"
        f"- Total Operating Expenses: {rand_fmt(opex)}\n"
        f"- Finance Costs: {rand_fmt(interest)}\n"
        f"- Income Tax Rate: 27%\n\n"
        f"Refer to the Income Statement flow diagram. Calculate the final Net Profit After Tax to be transferred to "
        f"Retained Income (Note 8)."
    )
    correct = rand_fmt(np_after_tax)
    distractors = [
        rand_fmt(np_before_tax),
        rand_fmt(op),
        rand_fmt(np_after_tax + tax // 2),
    ]
    sol = [
        f"1. Gross Profit = Sales ({rand_fmt(sales)}) - Cost of Sales ({rand_fmt(cos)}) = {rand_fmt(gp)}.",
        f"2. Gross Operating Income = Gross Profit ({rand_fmt(gp)}) + Other Income ({rand_fmt(other_inc)}) = {rand_fmt(gp + other_inc)}.",
        f"3. Operating Profit = Gross Operating Income - Operating Expenses ({rand_fmt(opex)}) = {rand_fmt(op)}.",
        f"4. Net Profit Before Tax = Operating Profit ({rand_fmt(op)}) - Finance Costs ({rand_fmt(interest)}) = {rand_fmt(np_before_tax)}.",
        f"5. Income Tax Expense (27%) = {rand_fmt(np_before_tax)} × 27% = {rand_fmt(tax)}.",
        f"6. Net Profit After Tax = {rand_fmt(np_before_tax)} - {rand_fmt(tax)} = {correct}.",
    ]
    hints = [
        "Follow the multi-step income statement from Sales to Net Profit After Tax.",
        f"Evaluate Operating Profit = {rand_fmt(gp)} + {rand_fmt(other_inc)} - {rand_fmt(opex)} carefully and verify the Rand amount.",
        f"Net Profit Before Tax = {rand_fmt(op)} - {rand_fmt(interest)} = {rand_fmt(np_before_tax)}, then deduct 27% tax.",
    ]
    return make_financial_statements_question(
        "50_master_comprehensive_financial_statements_and_notes_case",
        "Master Comprehensive Company Accounts Synthesis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="waterfall",
        waterfall_vals=(sales, gp, op, np_after_tax),
        misconception_tags=["master_synthesis_multi_step_error", "tax_calculation_deduction_error"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_trade_and_other_receivables_note_6_sars_income_tax_prepaid": _b26_sars_prepaid_asset,
    "27_trade_and_other_receivables_note_6_full_schedule": _b27_receivables_full_schedule,
    "28_cash_and_cash_equivalents_components": _b28_cash_and_cash_equivalents,
    "29_carrying_value_vs_historical_cost_valuation_principles": _b29_valuation_principles,
    "30_current_assets_three_pillars_synthesis": _b30_current_assets_synthesis,
    "31_ordinary_share_capital_note_7_authorized_vs_issued": _b31_authorized_vs_issued,
    "32_ordinary_share_capital_note_7_new_share_issue": _b32_new_share_issue,
    "33_ordinary_share_capital_note_7_share_repurchase_average": _b33_share_repurchase_average,
    "34_ordinary_share_capital_note_7_closing_schedule": _b34_share_capital_closing_schedule,
    "35_retained_income_note_8_opening_and_net_profit": _b35_retained_income_opening_np,
    "36_retained_income_note_8_dividends_paid_and_declared": _b36_retained_income_dividends,
    "37_retained_income_note_8_repurchase_premium": _b37_repurchase_premium,
    "38_retained_income_note_8_full_schedule_reconciliation": _b38_retained_income_full_reconciliation,
    "39_shareholders_equity_total_note_7_and_8_consolidation": _b39_shareholders_equity_consolidation,
    "40_non_current_liabilities_mortgage_loan_split": _b40_mortgage_loan_split,
    "41_trade_and_other_payables_note_9_trade_creditors": _b41_trade_creditors_note_9,
    "42_trade_and_other_payables_note_9_shareholders_for_dividends": _b42_shareholders_for_dividends,
    "43_trade_and_other_payables_note_9_sars_income_tax_liability": _b43_sars_liability,
    "44_trade_and_other_payables_note_9_accrued_expenses_and_deferred_income": _b44_accruals_and_deferred_income,
    "45_trade_and_other_payables_note_9_full_schedule": _b45_note_9_full_schedule,
    "46_statement_of_financial_position_total_assets": _b46_balance_sheet_total_assets,
    "47_statement_of_financial_position_total_equity_and_liabilities": _b47_total_equity_and_liabilities,
    "48_balance_sheet_accounting_equation_equilibrium": _b48_balance_sheet_equilibrium,
    "49_year_end_adjustments_dual_impact_income_statement_and_balance_sheet": _b49_dual_impact_adjustments,
    "50_master_comprehensive_financial_statements_and_notes_case": _b50_master_comprehensive_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

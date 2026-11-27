"""Grade 11 Accounting: Partnerships — Archetypes 26 to 50.

Covers:
- Current Accounts Note (Note 8 Part 2: Final Allocations, Drawings & Retained Equity) (26–30)
- Balance Sheet (Statement of Financial Position) Layout & Notes 3, 5, 6, 7, 8, 9 (31–40)
- Advanced Partnerships, Loan Accounts, Ownership Changes & Master Case (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Partnerships.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.partnerships_common import (
    PARTNERSHIP_BUSINESSES,
    build_note_8_current_accounts_schedule_svg,
    build_partnership_balance_sheet_structure_svg,
    build_partnership_capital_current_dual_ledger_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 26–30: CURRENT ACCOUNTS NOTE (NOTE 8 PART 2)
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


def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Note 8: Share of remaining profit or loss line disclosure."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    rem_profit = r.choice([60000, 80000, 100000, 120000])
    # Split 3:2
    p1_share = int(rem_profit * 0.6)
    p2_share = rem_profit - p1_share

    q_text = (
        f"In **Note 8: Current Accounts** for **{biz}**, the residual profit remaining after all primary allocations "
        f"is **{rand_fmt(rem_profit)}**, shared between {p1} and {p2} in the ratio **3 : 2**. "
        f"What is the amount entered on the 'Share of remaining profit' line under partner **{p1}**?"
    )

    options = [
        f"{rand_fmt(p1_share)} (3/5 of {rand_fmt(rem_profit)})",
        f"{rand_fmt(p2_share)} (2/5 of {rand_fmt(rem_profit)})",
        f"{rand_fmt(rem_profit // 2)} (equal 1/2 split)",
        f"{rand_fmt(rem_profit)} (total remaining profit)",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(p1_share)} (3/5 of {rand_fmt(rem_profit)})")

    worked = (
        f"**Note 8 Share of Remaining Profit**\n\n"
        f"- **Residual Profit**: {rand_fmt(rem_profit)}\n"
        f"- **Ratio 3:2**: Total parts = 5\n"
        f"- **Partner {p1}**: {rand_fmt(rem_profit)} x 3/5 = **{rand_fmt(p1_share)}**\n"
        f"- **Partner {p2}**: {rand_fmt(rem_profit)} x 2/5 = **{rand_fmt(p2_share)}**\n"
        f"- **TOTAL Column**: {rand_fmt(rem_profit)}."
    )

    hints = make_hints(
        "Calculate 3/5 of the remaining profit for partner 1.",
        f"Evaluate {rand_fmt(rem_profit)} x 3 / 5 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_profit=p1_share, p2_profit=p2_share)
    return finish("26_note_8_share_of_remaining_profit_line_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Note 8: Drawings line disclosure as a bracketed deduction."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    draw_p1 = r.choice([95000, 120000, 145000])
    draw_p2 = r.choice([75000, 90000, 110000])
    tot_draw = draw_p1 + draw_p2

    q_text = (
        f"During the year at **{biz}**, partner **{p1}** withdrew a total of **{rand_fmt(draw_p1)}** "
        f"and partner **{p2}** withdrew **{rand_fmt(draw_p2)}**. "
        f"How must these drawings be presented on the 'Drawings for the year' line in **Note 8**?"
    )

    options = [
        f"{p1}: {rand_bracket_fmt(draw_p1)} | {p2}: {rand_bracket_fmt(draw_p2)} | TOTAL: {rand_bracket_fmt(tot_draw)} (all in brackets as deductions from equity)",
        f"{p1}: {rand_fmt(draw_p1)} | {p2}: {rand_fmt(draw_p2)} | TOTAL: {rand_fmt(tot_draw)} (as positive additions to equity)",
        f"{p1}: {rand_bracket_fmt(draw_p1)} | {p2}: {rand_fmt(draw_p2)} | TOTAL: R0",
        f"Drawings are not disclosed in Note 8; they are deducted directly on the face of the Balance Sheet.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"{p1}: {rand_bracket_fmt(draw_p1)} | {p2}: {rand_bracket_fmt(draw_p2)} | TOTAL: {rand_bracket_fmt(tot_draw)} (all in brackets as deductions from equity)"
    )

    worked = (
        f"**Note 8 Drawings Disclosure**\n\n"
        f"- **Invariant Rule**: Drawings reduce a partner's retained earnings and equity.\n"
        f"- **Presentation**: In South African reporting standards, all deductions in notes are enclosed in parentheses/brackets:\n"
        f"  • {p1}: {rand_bracket_fmt(draw_p1)}\n"
        f"  • {p2}: {rand_bracket_fmt(draw_p2)}\n"
        f"  • TOTAL: {rand_bracket_fmt(tot_draw)}."
    )

    hints = make_hints(
        "Are drawings shown as positive figures or in brackets in Note 8?",
        "In brackets, because drawings reduce partner equity.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_draw=draw_p1, p2_draw=draw_p2)
    return finish("27_note_8_drawings_deduction_line_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Note 8: Retained income / equity change calculation for the year."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    allocated = r.choice([160000, 200000, 240000])
    drawings = allocated - r.choice([25000, 35000, 45000])
    retained = allocated - drawings

    q_text = (
        f"In **Note 8** for **{biz}**, partner **{p1}**'s total net profit allocated according to the agreement "
        f"is **{rand_fmt(allocated)}**, and total drawings for the year are **{rand_bracket_fmt(drawings)}**. "
        f"What is partner **{p1}**'s **retained income for the year**?"
    )

    options = [
        f"{rand_fmt(retained)}",
        f"{rand_fmt(allocated + drawings)}",
        f"{rand_bracket_fmt(retained)}",
        f"{rand_fmt(allocated)}",
    ]
    options = _ensure_distinct_mcq_options(options, f"{rand_fmt(retained)}")
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(retained)}")

    worked = (
        f"**Retained Income for the Year Calculation**\n\n"
        f"- **Net Profit Allocated**: {rand_fmt(allocated)}\n"
        f"- **Less Drawings**: {rand_bracket_fmt(drawings)}\n"
        f"- **Retained Income for the Year**: {rand_fmt(allocated)} - {rand_fmt(drawings)} = **{rand_fmt(retained)}**.\n\n"
        f"This positive retained income represents the net addition to partner {p1}'s current account equity for the year."
    )

    hints = make_hints(
        "Subtract drawings from net profit allocated to find retained income.",
        f"Evaluate {rand_fmt(allocated)} - {rand_fmt(drawings)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_draw=drawings)
    return finish("28_note_8_retained_income_equity_change_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Note 8: Closing balance calculation."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    open_bal = r.choice([40000, 55000, 70000])
    retained = r.choice([25000, 35000, 45000])
    close_bal = open_bal + retained

    q_text = (
        f"At **{biz}**, partner **{p1}** had an opening Current Account credit balance of **{rand_fmt(open_bal)}** "
        f"at the beginning of the year. Retained income earned during the year was **{rand_fmt(retained)}**. "
        f"What is the **closing balance** of partner **{p1}**'s Current Account at year-end in **Note 8**?"
    )

    options = [
        f"{rand_fmt(close_bal)} (Credit)",
        f"{rand_fmt(open_bal - retained)} (Credit)",
        f"{rand_bracket_fmt(close_bal)} (Debit)",
        f"{rand_fmt(open_bal * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(close_bal)} (Credit)")

    worked = (
        f"**Note 8 Closing Balance Calculation**\n\n"
        f"- **Balance at Beginning of Year**: {rand_fmt(open_bal)}\n"
        f"- **Add Retained Income for the Year**: {rand_fmt(retained)}\n"
        f"- **Balance at End of Year**: {rand_fmt(open_bal)} + {rand_fmt(retained)} = **{rand_fmt(close_bal)}**.\n\n"
        f"This closing balance is carried forward into the Owners' Equity section of the Balance Sheet."
    )

    hints = make_hints(
        "Add retained income for the year to the opening balance.",
        f"Evaluate {rand_fmt(open_bal)} + {rand_fmt(retained)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("29_note_8_closing_balance_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Note 8: Reconstructing missing figures in Current Accounts Note."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    allocated = r.choice([180000, 220000, 260000])
    open_bal = r.choice([30000, 45000, 60000])
    close_bal = open_bal + r.choice([20000, 30000, 40000])
    retained = close_bal - open_bal
    # Drawings = Allocated - Retained
    drawings = allocated - retained

    q_text = (
        f"In **Note 8: Current Accounts** for partner **{p1}** at **{biz}**, the following figures are provided:\n"
        f"- Net profit allocated per agreement: **{rand_fmt(allocated)}**\n"
        f"- Balance at beginning of year: **{rand_fmt(open_bal)}**\n"
        f"- Balance at end of year: **{rand_fmt(close_bal)}**\n"
        f"What was partner **{p1}**'s total **Drawings for the year**?"
    )

    options = [
        f"{rand_fmt(drawings)}",
        f"{rand_fmt(retained)}",
        f"{rand_fmt(allocated + retained)}",
        f"{rand_fmt(close_bal - open_bal)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(drawings)}")

    worked = (
        f"**Reconstructing Missing Drawings in Note 8**\n\n"
        f"1. **Determine Retained Income**: Closing Balance - Opening Balance\n"
        f"   {rand_fmt(close_bal)} - {rand_fmt(open_bal)} = **{rand_fmt(retained)}**\n"
        f"2. **Solve for Drawings**: Net Profit Allocated - Drawings = Retained Income\n"
        f"   Drawings = Net Profit Allocated - Retained Income\n"
        f"   Drawings = {rand_fmt(allocated)} - {rand_fmt(retained)} = **{rand_fmt(drawings)}**."
    )

    hints = make_hints(
        "Find the change in current account balance first (Closing - Opening = Retained Income).",
        f"Evaluate Retained income is {rand_fmt(retained)}. Then Drawings carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_draw=drawings)
    return finish("30_note_8_reconstructing_missing_figures_puzzle", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: BALANCE SHEET (STATEMENT OF FINANCIAL POSITION) LAYOUT & NOTES
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Full format of the Balance Sheet (Statement of Financial Position) for a Partnership."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Which outline represents the standardized layout of the **Statement of Financial Position (Balance Sheet)** "
        f"for a partnership under standard South African principles standards?"
    )

    options = [
        "ASSETS (Non-Current Assets + Current Assets) = EQUITY AND LIABILITIES (Partners' Equity + Non-Current Liabilities + Current Liabilities).",
        "REVENUE (Cash Sales + Credit Sales) - EXPENSES (Operating Expenses + Cost of Sales) = NET PROFIT.",
        "CASH FLOW (Operating Activities + Investing Activities + Financing Activities) = NET CASH CHANGE.",
        "EQUITY (Capital + Dividends) = ASSETS - DEPRECIATION.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "ASSETS (Non-Current Assets + Current Assets) = EQUITY AND LIABILITIES (Partners' Equity + Non-Current Liabilities + Current Liabilities)."
    )

    worked = (
        f"**Balance Sheet Architecture for Partnerships**\n\n"
        f"1. **ASSETS**\n"
        f"   • Non-Current Assets (Fixed assets Note 3, Financial assets)\n"
        f"   • Current Assets (Inventories, Trade receivables Note 5, Cash Note 6)\n"
        f"2. **EQUITY AND LIABILITIES**\n"
        f"   • Partners' Equity (Capital Note 7, Current accounts Note 8)\n"
        f"   • Non-Current Liabilities (Mortgage Loan)\n"
        f"   • Current Liabilities (Trade payables Note 9, Bank overdraft)\n\n"
        f"- Invariant: **Total Assets = Total Equity and Liabilities**."
    )

    hints = make_hints(
        "What are the two major sections of the Statement of Financial Position?",
        "Assets on one side; Equity and Liabilities on the other.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("31_balance_sheet_full_standard_partnership_format", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Non-Current Assets section: Tangible assets (Note 3) and Financial assets."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tangible = r.choice([750000, 920000, 1150000])
    fixed_dep = r.choice([100000, 150000, 200000])
    total_nca = tangible + fixed_dep

    q_text = (
        f"At **{biz}**, the carrying value of Tangible Assets (Note 3) is **{rand_fmt(tangible)}**, "
        f"and the firm holds a 24-month Fixed Deposit with Standard Bank of **{rand_fmt(fixed_dep)}**. "
        f"What is the total amount disclosed under **Non-Current Assets** in the Balance Sheet?"
    )

    options = [
        f"{rand_fmt(total_nca)}",
        f"{rand_fmt(tangible)}",
        f"{rand_fmt(fixed_dep)}",
        f"{rand_fmt(total_nca + 50000)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_nca)}")

    worked = (
        f"**Non-Current Assets Compilation**\n\n"
        f"- **Tangible / Fixed Assets (Note 3)**: {rand_fmt(tangible)}\n"
        f"- **Financial Assets (Fixed Deposit > 12 months)**: {rand_fmt(fixed_dep)}\n"
        f"- **Total Non-Current Assets**: {rand_fmt(tangible)} + {rand_fmt(fixed_dep)} = **{rand_fmt(total_nca)}**."
    )

    hints = make_hints(
        "Add Tangible Assets and Fixed Deposits maturing after 12 months.",
        f"Evaluate {rand_fmt(tangible)} + {rand_fmt(fixed_dep)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_assets=total_nca + 400000)
    return finish("32_balance_sheet_non_current_assets_section_note_3", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Current Assets section: Inventories, Trade receivables (Note 5), Cash (Note 6)."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    inv = r.choice([180000, 240000, 310000])
    rec = r.choice([120000, 160000, 190000])
    cash = r.choice([35000, 50000, 75000])
    total_ca = inv + rec + cash

    q_text = (
        f"The records of **{biz}** show:\n"
        f"- Inventories (Trading Stock & Consumables): **{rand_fmt(inv)}**\n"
        f"- Trade and other receivables (Note 5): **{rand_fmt(rec)}**\n"
        f"- Cash and cash equivalents (Note 6): **{rand_fmt(cash)}**\n"
        f"What is the total for **Current Assets** on the Balance Sheet?"
    )

    options = [
        f"{rand_fmt(total_ca)}",
        f"{rand_fmt(inv + rec)}",
        f"{rand_fmt(rec + cash)}",
        f"{rand_fmt(total_ca - cash)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_ca)}")

    worked = (
        f"**Current Assets Total Calculation**\n\n"
        f"- **Inventories**: {rand_fmt(inv)}\n"
        f"- **Trade and Other Receivables (Note 5)**: {rand_fmt(rec)}\n"
        f"- **Cash and Cash Equivalents (Note 6)**: {rand_fmt(cash)}\n"
        f"- **Total Current Assets**: {rand_fmt(inv)} + {rand_fmt(rec)} + {rand_fmt(cash)} = **{rand_fmt(total_ca)}**."
    )

    hints = make_hints(
        "Sum the three components of Current Assets: inventories, receivables, and cash.",
        f"Evaluate {rand_fmt(inv)} + {rand_fmt(rec)} + {rand_fmt(cash)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_assets=total_ca + 800000)
    return finish("33_balance_sheet_current_assets_section_notes_5_6", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Owners' Equity section for Partnerships: Capital (Note 7) and Current accounts (Note 8)."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap = r.choice([600000, 800000, 1000000])
    curr = r.choice([85000, 120000, 155000])
    tot_equity = cap + curr

    q_text = (
        f"In compiling the Balance Sheet for **{biz}**, Note 7 reflects total Capital of **{rand_fmt(cap)}**, "
        f"and Note 8 reflects combined net closing Current Account balances of **{rand_fmt(curr)}**. "
        f"What is the total disclosed under **Partners' Equity**?"
    )

    options = [
        f"{rand_fmt(tot_equity)} (Capital + Current Accounts)",
        f"{rand_fmt(cap)} (Capital only)",
        f"{rand_fmt(cap - curr)}",
        f"{rand_fmt(tot_equity * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_equity)} (Capital + Current Accounts)")

    worked = (
        f"**Partners' Equity Section Disclosure**\n\n"
        f"- **Capital Accounts (Note 7)**: {rand_fmt(cap)}\n"
        f"- **Current Accounts (Note 8)**: {rand_fmt(curr)}\n"
        f"- **Total Partners' Equity**: {rand_fmt(cap)} + {rand_fmt(curr)} = **{rand_fmt(tot_equity)}**.\n\n"
        f"Total equity reflects both permanent capital invested and accumulated retained earnings."
    )

    hints = make_hints(
        "Add Note 7 (Capital) and Note 8 (Current Accounts) together.",
        f"Evaluate {rand_fmt(cap)} + {rand_fmt(curr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_equity=tot_equity)
    return finish("34_balance_sheet_owners_equity_section_notes_7_8", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Non-Current Liabilities section: Long-term mortgage loans and borrowings."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    total_loan = r.choice([400000, 550000, 700000])
    current_repay = r.choice([40000, 50000, 60000])
    ncl = total_loan - current_repay

    q_text = (
        f"**{biz}** has a mortgage loan from Nedbank of **{rand_fmt(total_loan)}**. "
        f"The partnership is contractually required to repay **{rand_fmt(current_repay)}** of the principal during the next financial year. "
        f"What amount must be disclosed under **Non-Current Liabilities** on the Balance Sheet?"
    )

    options = [
        f"{rand_fmt(ncl)} (the portion maturing after 12 months)",
        f"{rand_fmt(total_loan)} (the entire loan balance)",
        f"{rand_fmt(current_repay)} (the short-term repayment portion)",
        f"{rand_fmt(ncl + current_repay * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(ncl)} (the portion maturing after 12 months)")

    worked = (
        f"**Classification of Long-Term Borrowings**\n\n"
        f"- **Total Loan Debt**: {rand_fmt(total_loan)}\n"
        f"- **Current Portion (Next 12 months)**: {rand_fmt(current_repay)} -> Disclosed under Current Liabilities (Note 9: Trade and other payables).\n"
        f"- **Non-Current Portion (> 12 months)**: {rand_fmt(total_loan)} - {rand_fmt(current_repay)} = **{rand_fmt(ncl)}** -> Disclosed under Non-Current Liabilities."
    )

    hints = make_hints(
        "Subtract the loan repayment due within the next 12 months from the total loan.",
        f"Evaluate {rand_fmt(total_loan)} - {rand_fmt(current_repay)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_liab=total_loan)
    return finish("35_balance_sheet_non_current_liabilities_mortgage_loan", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Current Liabilities section: Trade and other payables (Note 9) and Bank overdraft."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    payables = r.choice([140000, 185000, 225000])
    overdraft = r.choice([35000, 50000, 65000])
    total_cl = payables + overdraft

    q_text = (
        f"At financial year-end at **{biz}**, Note 9 reflects Trade and other payables of **{rand_fmt(payables)}**, "
        f"and the bank statement reflects an unfavourable overdraft balance of **{rand_fmt(overdraft)}**. "
        f"What is the total disclosed under **Current Liabilities** on the Balance Sheet?"
    )

    options = [
        f"{rand_fmt(total_cl)}",
        f"{rand_fmt(payables)}",
        f"{rand_fmt(overdraft)}",
        f"{rand_fmt(payables - overdraft)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_cl)}")

    worked = (
        f"**Current Liabilities Compilation**\n\n"
        f"- **Trade and Other Payables (Note 9)**: {rand_fmt(payables)}\n"
        f"- **Bank Overdraft**: {rand_fmt(overdraft)}\n"
        f"- **Total Current Liabilities**: {rand_fmt(payables)} + {rand_fmt(overdraft)} = **{rand_fmt(total_cl)}**.\n\n"
        f"Note: An overdraft is a current liability; it must never be shown as a negative cash asset."
    )

    hints = make_hints(
        "Add Trade Payables and Bank Overdraft together under Current Liabilities.",
        f"Evaluate {rand_fmt(payables)} + {rand_fmt(overdraft)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_liab=total_cl + 400000)
    return finish("36_balance_sheet_current_liabilities_note_9_overdraft", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Accounting equation proof on the face of the Balance Sheet: Assets = Equity + Liabilities."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    tot_assets = r.choice([1450000, 1800000, 2200000])
    equity = r.choice([900000, 1100000, 1350000])
    ncl = r.choice([350000, 450000, 550000])
    cl = tot_assets - equity - ncl

    q_text = (
        f"The Balance Sheet of **{biz}** reflects Total Assets of **{rand_fmt(tot_assets)}**, "
        f"Partners' Equity of **{rand_fmt(equity)}**, and Non-Current Liabilities of **{rand_fmt(ncl)}**. "
        f"What must the amount of **Current Liabilities** be for the Statement of Financial Position to balance in equilibrium?"
    )

    options = [
        f"{rand_fmt(cl)}",
        f"{rand_fmt(cl + 50000)}",
        f"{rand_fmt(tot_assets - equity)}",
        f"{rand_fmt(equity - ncl)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(cl)}")

    worked = (
        f"**Balance Sheet Equilibrium Proof**\n\n"
        f"- **Fundamental Law**: $\\text{{Total Assets}} = \\text{{Total Equity & Liabilities}}$\n"
        f"- **Total Assets**: {rand_fmt(tot_assets)}\n"
        f"- **Equity + Non-Current Liabilities**: {rand_fmt(equity)} + {rand_fmt(ncl)} = {rand_fmt(equity + ncl)}\n"
        f"- **Current Liabilities**: {rand_fmt(tot_assets)} - {rand_fmt(equity + ncl)} = **{rand_fmt(cl)}**."
    )

    hints = make_hints(
        "Subtract Equity and Non-Current Liabilities from Total Assets.",
        f"Evaluate {rand_fmt(tot_assets)} - ({rand_fmt(equity)} + {rand_fmt(ncl)}) carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_assets=tot_assets, total_equity=equity, total_liab=ncl + cl)
    return finish("37_balance_sheet_accounting_equation_equilibrium_proof", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Note 5 (Trade and other receivables) compilation."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    debtors_ctrl = r.choice([150000, 180000, 210000])
    prov_bad = r.choice([7500, 9000, 10500])
    net_debtors = debtors_ctrl - prov_bad
    prepaid = r.choice([4500, 6000, 8000])
    accrued_inc = r.choice([3500, 5000, 6500])
    total_note5 = net_debtors + prepaid + accrued_inc

    q_text = (
        f"At financial year-end, the records of **{biz}** show:\n"
        f"- Debtors Control: **{rand_fmt(debtors_ctrl)}**\n"
        f"- Provision for Bad Debts: **{rand_fmt(prov_bad)}**\n"
        f"- Prepaid Expenses: **{rand_fmt(prepaid)}**\n"
        f"- Accrued Income: **{rand_fmt(accrued_inc)}**\n"
        f"What is the total amount disclosed in **Note 5: Trade and other receivables**?"
    )

    options = [
        f"{rand_fmt(total_note5)}",
        f"{rand_fmt(debtors_ctrl + prepaid + accrued_inc)} (omitting provision deduction)",
        f"{rand_fmt(net_debtors)}",
        f"{rand_fmt(total_note5 - accrued_inc)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_note5)}")

    worked = (
        f"**Note 5 (Trade and Other Receivables) Compilation**\n\n"
        f"1. **Net Trade Debtors**: Debtors Control ({rand_fmt(debtors_ctrl)}) - Provision for Bad Debts ({rand_fmt(prov_bad)}) = **{rand_fmt(net_debtors)}**\n"
        f"2. **Add Prepaid Expenses**: {rand_fmt(prepaid)}\n"
        f"3. **Add Accrued Income**: {rand_fmt(accrued_inc)}\n"
        f"- **Total Note 5**: {rand_fmt(net_debtors)} + {rand_fmt(prepaid)} + {rand_fmt(accrued_inc)} = **{rand_fmt(total_note5)}**."
    )

    hints = make_hints(
        "Subtract the Provision for Bad Debts from Debtors Control first, then add prepaid expenses and accrued income.",
        f"Evaluate ({rand_fmt(debtors_ctrl)} - {rand_fmt(prov_bad)}) + {rand_fmt(prepaid)} + {rand_fmt(accrued_inc)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("38_note_5_trade_and_other_receivables_compilation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Note 6 (Cash and cash equivalents) compilation."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    bank_bal = r.choice([42000, 65000, 88000])
    petty_cash = r.choice([2500, 3500, 4000])
    cash_float = r.choice([1500, 2000, 2500])
    total_cash = bank_bal + petty_cash + cash_float

    q_text = (
        f"At **{biz}**, the general ledger shows the following cash accounts:\n"
        f"- Bank (favorable balance): **{rand_fmt(bank_bal)}**\n"
        f"- Petty Cash: **{rand_fmt(petty_cash)}**\n"
        f"- Cash Float: **{rand_fmt(cash_float)}**\n"
        f"What is the total disclosed in **Note 6: Cash and cash equivalents**?"
    )

    options = [
        f"{rand_fmt(total_cash)}",
        f"{rand_fmt(bank_bal)}",
        f"{rand_fmt(petty_cash + cash_float)}",
        f"{rand_fmt(total_cash * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_cash)}")

    worked = (
        f"**Note 6 (Cash and Cash Equivalents) Compilation**\n\n"
        f"- **Bank (Favourable balance)**: {rand_fmt(bank_bal)}\n"
        f"- **Petty Cash**: {rand_fmt(petty_cash)}\n"
        f"- **Cash Float**: {rand_fmt(cash_float)}\n"
        f"- **Total Note 6**: {rand_fmt(bank_bal)} + {rand_fmt(petty_cash)} + {rand_fmt(cash_float)} = **{rand_fmt(total_cash)}**."
    )

    hints = make_hints(
        "Add Bank, Petty Cash, and Cash Float together.",
        f"Evaluate {rand_fmt(bank_bal)} + {rand_fmt(petty_cash)} + {rand_fmt(cash_float)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("39_note_6_cash_and_cash_equivalents_compilation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Note 9 (Trade and other payables) compilation."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    creditors = r.choice([95000, 130000, 165000])
    accrued_exp = r.choice([8500, 12000, 15500])
    deferred_inc = r.choice([6000, 9000, 11000])
    sars_paye = r.choice([14000, 18000, 22000])
    total_note9 = creditors + accrued_exp + deferred_inc + sars_paye

    q_text = (
        f"At financial year-end at **{biz}**, the accounting records indicate:\n"
        f"- Creditors Control: **{rand_fmt(creditors)}**\n"
        f"- Accrued Expenses: **{rand_fmt(accrued_exp)}**\n"
        f"- Income Received in Advance (Deferred Income): **{rand_fmt(deferred_inc)}**\n"
        f"- SARS (PAYE & UIF owed): **{rand_fmt(sars_paye)}**\n"
        f"What is the total disclosed in **Note 9: Trade and other payables**?"
    )

    options = [
        f"{rand_fmt(total_note9)}",
        f"{rand_fmt(creditors + accrued_exp)}",
        f"{rand_fmt(total_note9 - sars_paye)}",
        f"{rand_fmt(creditors)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_note9)}")

    worked = (
        f"**Note 9 (Trade and Other Payables) Compilation**\n\n"
        f"1. **Trade Creditors (Creditors Control)**: {rand_fmt(creditors)}\n"
        f"2. **Accrued Expenses**: {rand_fmt(accrued_exp)}\n"
        f"3. **Income Received in Advance**: {rand_fmt(deferred_inc)}\n"
        f"4. **SARS (PAYE / UIF)**: {rand_fmt(sars_paye)}\n"
        f"- **Total Note 9**: {rand_fmt(creditors)} + {rand_fmt(accrued_exp)} + {rand_fmt(deferred_inc)} + {rand_fmt(sars_paye)} = **{rand_fmt(total_note9)}**."
    )

    hints = make_hints(
        "Add Creditors, Accrued Expenses, Deferred Income, and SARS liabilities together.",
        f"Evaluate {rand_fmt(creditors)} + {rand_fmt(accrued_exp)} + {rand_fmt(deferred_inc)} + {rand_fmt(sars_paye)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("40_note_9_trade_and_other_payables_compilation", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: ADVANCED PARTNERSHIPS, CHANGES IN OWNERSHIP & MASTER CASE
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Partner loan accounts: distinguishing between Loan FROM Partner vs Loan TO Partner."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loan_amt = r.choice([150000, 200000, 250000])

    q_text = (
        f"Partner **{p1}** advances **{rand_fmt(loan_amt)}** as a long-term loan to **{biz}** to finance an expansion. "
        f"How must this loan be classified and disclosed on the partnership Balance Sheet?"
    )

    options = [
        f"As a Liability (Non-Current Liability under 'Loan from Partner {p1}' if repayable after 12 months), kept strictly distinct from Capital and Current accounts.",
        f"As an increase in the Capital Account of partner {p1}.",
        "As a Current Asset because loans generate interest revenue for the firm.",
        "As an operating expense in the Income Statement.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"As a Liability (Non-Current Liability under 'Loan from Partner {p1}' if repayable after 12 months), kept strictly distinct from Capital and Current accounts."
    )

    worked = (
        f"**Partner Loan Accounting Classification**\n\n"
        f"- **Loan FROM Partner (Liability)**: Money lent by a partner to the business is a creditor debt of the firm, not equity.\n"
        f"- **Balance Sheet Disclosure**: Reported under Non-Current Liabilities (or Current Liabilities if repayable within 12 months).\n"
        f"- **Liquidation Priority**: In insolvency, a partner loan ranks ahead of partner capital for repayment."
    )

    hints = make_hints(
        "Is a loan from a partner considered equity or a liability of the business?",
        "It is a liability (borrowing), not part of equity.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_liab=loan_amt + 300000)
    return finish("41_partner_loan_accounts_distinguishing_asset_vs_liability", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Interest on partner loans: treated as a financing expense in Income Statement."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    loan_amt = r.choice([100000, 150000, 200000])
    rate = r.choice([9, 10, 12])
    interest = int(loan_amt * rate / 100)

    q_text = (
        f"Partner **{p2}** granted a loan of **{rand_fmt(loan_amt)}** to **{biz}** at **{rate}%** per annum. "
        f"How should the annual interest of **{rand_fmt(interest)}** be treated in the partnership financial accounts?"
    )

    options = [
        f"Treated as a Finance Cost (operating expense) in the Income Statement, reducing Net Profit before any profit appropriation among partners.",
        "Treated as an appropriation of profit in the Appropriation Account alongside interest on capital.",
        f"Debited directly to partner {p2}'s Drawings account.",
        f"Credited directly to the Capital Account of partner {p1}.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Treated as a Finance Cost (operating expense) in the Income Statement, reducing Net Profit before any profit appropriation among partners."
    )

    worked = (
        f"**Interest on Partner Loan vs Interest on Capital**\n\n"
        f"- **Partner Loan Interest (Expense)**: Loan interest ({rand_fmt(interest)}) is a cost of borrowing external finance. It must be debited to **Interest Expense** in the Income Statement.\n"
        f"- **Contrast with Interest on Capital (Appropriation)**: Interest on capital is not an expense; it is a distribution of net profit.\n"
        f"- **Payment Entry**: Debit Interest Expense | Credit Current Account: {p2} (or Bank)."
    )

    hints = make_hints(
        "Is interest on a partner loan an operating expense or a profit appropriation?",
        "It is a finance cost expense in the Income Statement, not an appropriation.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p2)
    return finish("42_interest_on_partner_loans_financing_expense_rule", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Admission of a new partner: revaluation of existing assets and capital introduced."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    new_partner = "T. Mthembu"
    old_land = r.choice([500000, 700000])
    new_land = old_land + r.choice([150000, 200000, 250000])
    reval_surplus = new_land - old_land
    new_cap = r.choice([300000, 400000])

    q_text = (
        f"Partners {p1} and {p2} admit **{new_partner}** as a third partner in **{biz}**. "
        f"Prior to admission, the land and buildings are revalued from **{rand_fmt(old_land)}** to **{rand_fmt(new_land)}**, "
        f"and {new_partner} contributes **{rand_fmt(new_cap)}** cash as capital. "
        f"How is the revaluation surplus of **{rand_fmt(reval_surplus)}** shared?"
    )

    options = [
        f"Credited exclusively to the Capital Accounts of original partners {p1} and {p2} in their existing profit-sharing ratio before {new_partner} is admitted.",
        f"Credited equally among all three partners ({p1}, {p2}, and {new_partner}).",
        f"Recorded as taxable revenue in the Income Statement.",
        f"Transferred to the South African Reserve Bank as a stamp duty deposit.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Credited exclusively to the Capital Accounts of original partners {p1} and {p2} in their existing profit-sharing ratio before {new_partner} is admitted."
    )

    worked = (
        f"**Admission of New Partner & Asset Revaluation**\n\n"
        f"- **Pre-Admission Revaluation**: Any gain ({rand_fmt(reval_surplus)}) on assets existing before admission belongs solely to existing partners {p1} and {p2}.\n"
        f"- **New Capital**: {new_partner}'s contribution ({rand_fmt(new_cap)}) is debited to Bank and credited to Capital: {new_partner}.\n"
        f"- **Goodwill Principle**: Ensures the incoming partner does not gain an unearned share of historical asset appreciation."
    )

    hints = make_hints(
        "Do incoming new partners share in the revaluation profit made before they joined?",
        "No; the revaluation surplus belongs entirely to the existing founding partners.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("43_admission_of_new_partner_goodwill_and_revaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Retirement or death of a partner: settling the partner's equity."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap = r.choice([350000, 450000, 550000])
    curr = r.choice([40000, 60000, 80000])
    total_due = cap + curr

    q_text = (
        f"Partner **{p2}** formally retires from **{biz}**. At the date of retirement, {p2}'s Capital balance "
        f"is **{rand_fmt(cap)}** (Credit) and Current Account balance is **{rand_fmt(curr)}** (Credit). "
        f"What is the total payout settlement due to partner **{p2}** from the partnership?"
    )

    options = [
        f"{rand_fmt(total_due)} (Capital plus Current Account balance)",
        f"{rand_fmt(cap)} (Capital only)",
        f"{rand_fmt(curr)} (Current Account only)",
        f"{rand_fmt(cap - curr)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_due)} (Capital plus Current Account balance)")

    worked = (
        f"**Settlement on Retirement of a Partner**\n\n"
        f"- **Total Partner Equity**: Capital ({rand_fmt(cap)}) + Current Account ({rand_fmt(curr)}) = **{rand_fmt(total_due)}**.\n"
        f"- **Settlement Options**: May be paid in cash immediately (Bank credited) or converted into a long-term liability ('Loan to Retiring Partner {p2}').\n"
        f"- **Dissolution**: The old partnership dissolves upon the retirement of any partner."
    )

    hints = make_hints(
        "Add the retiring partner's Capital balance and Current Account balance.",
        f"Evaluate {rand_fmt(cap)} + {rand_fmt(curr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p2, capital_amt=cap, current_amt=curr)
    return finish("44_retirement_or_death_of_partner_settling_equity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Converting a partnership into a private company (Pty Ltd): reasons and equity restructuring."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Partners {p1} and {p2} decide to convert **{biz}** into a Private Company (**(Pty) Ltd**). "
        f"What is the primary legal and financial advantage of converting from a partnership to a private company?"
    )

    options = [
        "The owners obtain limited liability protection (shielding personal private assets from company creditors) and the business gains perpetual legal succession.",
        "The business is exempt from paying Value-Added Tax (VAT) and PAYE.",
        "The owners no longer require annual audited or reviewed financial statements.",
        "The company is legally permitted to issue public shares on the Johannesburg Stock Exchange (JSE).",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "The owners obtain limited liability protection (shielding personal private assets from company creditors) and the business gains perpetual legal succession."
    )

    worked = (
        f"**Conversion to Private Company ((Pty) Ltd)**\n\n"
        f"- **Limited Liability**: Shareholders are not personally liable for company debts beyond their share capital.\n"
        f"- **Perpetual Succession**: The company continues to exist even if shareholders die or sell their shares.\n"
        f"- **Capital Structure**: Partners' equity (Capital + Current accounts) is converted into ordinary share capital."
    )

    hints = make_hints(
        "What is the biggest protection a private company offers compared to a partnership?",
        "Limited liability for owners and perpetual succession.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("45_converting_partnership_into_private_company", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Balancing the Balance Sheet with missing figures: solving for omitted bank balance."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    total_eq_liab = 1800000
    nca = 1100000
    inv = 320000
    rec = 250000
    other_ca = inv + rec
    # Bank = Total Assets - NCA - Other CA
    bank = total_eq_liab - nca - other_ca

    q_text = (
        f"The accountant of **{biz}** is finalizing the Balance Sheet. The following verified totals are available:\n"
        f"- Total Equity and Liabilities: **{rand_fmt(total_eq_liab)}**\n"
        f"- Non-Current Assets: **{rand_fmt(nca)}**\n"
        f"- Inventories: **{rand_fmt(inv)}**\n"
        f"- Trade and other receivables: **{rand_fmt(rec)}**\n"
        f"Assuming there is no petty cash or cash float, what is the **Bank balance** in Cash and cash equivalents?"
    )

    options = [
        f"{rand_fmt(bank)}",
        f"{rand_fmt(bank + 50000)}",
        f"{rand_fmt(other_ca)}",
        f"{rand_fmt(total_eq_liab - nca)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(bank)}")

    worked = (
        f"**Solving for Missing Bank Balance**\n\n"
        f"1. **Total Assets must equal Total Equity & Liabilities**: {rand_fmt(total_eq_liab)}\n"
        f"2. **Total Current Assets needed**: {rand_fmt(total_eq_liab)} - {rand_fmt(nca)} = **{rand_fmt(total_eq_liab - nca)}**\n"
        f"3. **Bank Balance**: {rand_fmt(total_eq_liab - nca)} - ({rand_fmt(inv)} + {rand_fmt(rec)}) = **{rand_fmt(bank)}**."
    )

    hints = make_hints(
        "Total Assets must equal Total Equity and Liabilities (R1 800 000). Subtract Non-Current Assets, Inventories, and Receivables.",
        f"Evaluate {rand_fmt(total_eq_liab)} - {rand_fmt(nca)} - {rand_fmt(inv)} - {rand_fmt(rec)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_assets=total_eq_liab)
    return finish("46_balancing_balance_sheet_solving_missing_figures", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Interpreting the Balance Sheet structure: working capital adequacy."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    ca = r.choice([400000, 500000, 600000])
    cl = r.choice([200000, 250000, 300000])
    wc = ca - cl

    q_text = (
        f"The Statement of Financial Position of **{biz}** reveals Current Assets of **{rand_fmt(ca)}** "
        f"and Current Liabilities of **{rand_fmt(cl)}**. "
        f"What is the partnership's **Net Working Capital** and how is it evaluated?"
    )

    options = [
        f"Net Working Capital is {rand_fmt(wc)} (Current Assets minus Current Liabilities), indicating a healthy positive buffer to settle short-term obligations as they fall due.",
        f"Net Working Capital is {rand_fmt(ca + cl)}, which indicates excessive short-term borrowing.",
        f"Net Working Capital is {rand_fmt(cl)}, showing that the business is insolvent.",
        f"Net Working Capital is R0 because current assets must always equal current liabilities.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Net Working Capital is {rand_fmt(wc)} (Current Assets minus Current Liabilities), indicating a healthy positive buffer to settle short-term obligations as they fall due."
    )

    worked = (
        f"**Net Working Capital Calculation**\n\n"
        f"- **Formula**: $\\text{{Working Capital}} = \\text{{Current Assets}} - \\text{{Current Liabilities}}$\n"
        f"- **Calculation**: {rand_fmt(ca)} - {rand_fmt(cl)} = **{rand_fmt(wc)}**\n"
        f"- **Interpretation**: A positive working capital of {rand_fmt(wc)} ensures liquidity and protects the firm from default."
    )

    hints = make_hints(
        "Subtract Current Liabilities from Current Assets.",
        f"Evaluate {rand_fmt(ca)} - {rand_fmt(cl)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("47_interpreting_balance_sheet_working_capital_and_gearing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Financial statement note cross-referencing: tracing figures into the Balance Sheet."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In preparing the final published Balance Sheet of **{biz}**, which note number corresponds "
        f"to the disclosure of **Current Accounts** and which corresponds to **Trade and other receivables**?"
    )

    options = [
        "Note 8 discloses Current Accounts; Note 5 discloses Trade and other receivables.",
        "Note 3 discloses Current Accounts; Note 9 discloses Trade and other receivables.",
        "Note 6 discloses Current Accounts; Note 7 discloses Trade and other receivables.",
        "Note 7 discloses Current Accounts; Note 8 discloses Trade and other receivables.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Note 8 discloses Current Accounts; Note 5 discloses Trade and other receivables."
    )

    worked = (
        f"**Standard Note Numbering in CAPS Accounting**\n\n"
        f"- **Note 3**: Tangible / Fixed Assets\n"
        f"- **Note 4**: Financial Assets (Fixed Deposits)\n"
        f"- **Note 5**: Trade and other receivables\n"
        f"- **Note 6**: Cash and cash equivalents\n"
        f"- **Note 7**: Capital\n"
        f"- **Note 8**: Current accounts\n"
        f"- **Note 9**: Trade and other payables."
    )

    hints = make_hints(
        "Which note number is for partner Current Accounts?",
        "Note 8 is for Current Accounts, and Note 5 is for Trade and other receivables.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("48_financial_statement_note_cross_referencing", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Comparative partner balance sheet evaluation across 2 financial years."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    eq_yr1 = r.choice([750000, 850000, 950000])
    eq_yr2 = eq_yr1 + r.choice([120000, 160000, 200000])
    increase = eq_yr2 - eq_yr1

    q_text = (
        f"A comparative review of the Statement of Financial Position of **{biz}** indicates that Total Partners' Equity "
        f"rose from **{rand_fmt(eq_yr1)}** in Year 1 to **{rand_fmt(eq_yr2)}** in Year 2. "
        f"What is the primary factor explaining this net equity increase of **{rand_fmt(increase)}**?"
    )

    options = [
        f"Partners retained {rand_fmt(increase)} of net profit in the business (total net profit allocated exceeded total drawings withdrawn).",
        f"The partnership took out a new long-term mortgage loan of {rand_fmt(increase)} from a commercial bank.",
        f"The business increased trade credit purchases from wholesale suppliers.",
        f"The bookkeeper omitted depreciation charges on fixed delivery vehicles.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Partners retained {rand_fmt(increase)} of net profit in the business (total net profit allocated exceeded total drawings withdrawn)."
    )

    worked = (
        f"**Comparative Equity Evaluation**\n\n"
        f"- **Equity Growth**: {rand_fmt(eq_yr2)} - {rand_fmt(eq_yr1)} = **{rand_fmt(increase)}**\n"
        f"- **Underlying Cause**: When partners withdraw less than they earn in profits, the difference is retained in the business, strengthening the firm's equity foundation and solvency."
    )

    hints = make_hints(
        "Why does partner equity grow from year to year?",
        "Because net profit allocated exceeds drawings taken, leaving retained profit in the business.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_equity=eq_yr2)
    return finish("49_comparative_partner_balance_sheet_evaluation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: complete partnership Balance Sheet in full equilibrium."""
    r = random.Random(seed)
    biz, p1, p2, city = pick(r, PARTNERSHIP_BUSINESSES)
    nca = 1200000
    inv = 350000
    rec = 250000
    cash = 100000
    tot_assets = nca + inv + rec + cash  # 1 900 000
    cap = 1000000
    curr = 300000
    tot_equity = cap + curr             # 1 300 000
    loan = 400000                       # NCL
    payables = tot_assets - tot_equity - loan # 200 000 CL

    q_text = (
        f"**Master Case**: You are conducting the final audit review of **{biz}** in {city}.\n"
        f"- Non-Current Assets (Note 3 & 4): **{rand_fmt(nca)}**\n"
        f"- Current Assets (Inventories {rand_fmt(inv)} + Receivables {rand_fmt(rec)} + Cash {rand_fmt(cash)}): **{rand_fmt(inv + rec + cash)}**\n"
        f"- Partners' Equity (Capital {rand_fmt(cap)} + Current Accounts {rand_fmt(curr)}): **{rand_fmt(tot_equity)}**\n"
        f"- Non-Current Liabilities (Mortgage Loan): **{rand_fmt(loan)}**\n"
        f"To establish complete Balance Sheet equilibrium, what must be the verified figure for **Current Liabilities**?"
    )

    options = [
        f"{rand_fmt(payables)}",
        f"{rand_fmt(payables + 50000)}",
        f"{rand_fmt(tot_assets - tot_equity)}",
        f"{rand_fmt(tot_equity - loan)}",
    ]
    options = _ensure_distinct_mcq_options(options, f"{rand_fmt(payables)}")
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(payables)}")

    worked = (
        f"**Master Balance Sheet Equilibrium Audit**\n\n"
        f"1. **Total Assets**: {rand_fmt(nca)} (NCA) + {rand_fmt(inv + rec + cash)} (CA) = **{rand_fmt(tot_assets)}**\n"
        f"2. **Total Equity & Liabilities must equal Total Assets**: **{rand_fmt(tot_assets)}**\n"
        f"3. **Solve for Current Liabilities**:\n"
        f"   $\\text{{Current Liabilities}} = \\text{{Total Assets}} - \\text{{Partners' Equity}} - \\text{{Non-Current Liabilities}}$\n"
        f"   {rand_fmt(tot_assets)} - {rand_fmt(tot_equity)} - {rand_fmt(loan)} = **{rand_fmt(payables)}**.\n\n"
        f"- Invariant: Total Assets ({rand_fmt(tot_assets)}) = Total Equity & Liabilities ({rand_fmt(tot_assets)})."
    )

    hints = make_hints(
        "Calculate Total Assets first (NCA + CA), then subtract Equity and Non-Current Liabilities.",
        f"Evaluate {rand_fmt(tot_assets)} - {rand_fmt(tot_equity)} - {rand_fmt(loan)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_assets=tot_assets, total_equity=tot_equity, total_liab=loan + payables)
    return finish("50_master_case_full_partnership_balance_sheet_equilibrium", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_note_8_share_of_remaining_profit_line_disclosure": arch_26,
    "27_note_8_drawings_deduction_line_disclosure": arch_27,
    "28_note_8_retained_income_equity_change_calculation": arch_28,
    "29_note_8_closing_balance_calculation": arch_29,
    "30_note_8_reconstructing_missing_figures_puzzle": arch_30,
    "31_balance_sheet_full_standard_partnership_format": arch_31,
    "32_balance_sheet_non_current_assets_section_note_3": arch_32,
    "33_balance_sheet_current_assets_section_notes_5_6": arch_33,
    "34_balance_sheet_owners_equity_section_notes_7_8": arch_34,
    "35_balance_sheet_non_current_liabilities_mortgage_loan": arch_35,
    "36_balance_sheet_current_liabilities_note_9_overdraft": arch_36,
    "37_balance_sheet_accounting_equation_equilibrium_proof": arch_37,
    "38_note_5_trade_and_other_receivables_compilation": arch_38,
    "39_note_6_cash_and_cash_equivalents_compilation": arch_39,
    "40_note_9_trade_and_other_payables_compilation": arch_40,
    "41_partner_loan_accounts_distinguishing_asset_vs_liability": arch_41,
    "42_interest_on_partner_loans_financing_expense_rule": arch_42,
    "43_admission_of_new_partner_goodwill_and_revaluation": arch_43,
    "44_retirement_or_death_of_partner_settling_equity": arch_44,
    "45_converting_partnership_into_private_company": arch_45,
    "46_balancing_balance_sheet_solving_missing_figures": arch_46,
    "47_interpreting_balance_sheet_working_capital_and_gearing": arch_47,
    "48_financial_statement_note_cross_referencing": arch_48,
    "49_comparative_partner_balance_sheet_evaluation": arch_49,
    "50_master_case_full_partnership_balance_sheet_equilibrium": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

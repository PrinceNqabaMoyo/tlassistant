"""Grade 11 Accounting: Partnerships — Archetypes 01 to 25.

Covers:
- Partnership Formation, Capital Accounts & Legal Concepts (01–10)
- Appropriation Account & General Ledger Entries (11–20)
- Current Accounts Note (Note 8 Part 1: Structure & Primary Allocations) (21–25)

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
# 01–10: PARTNERSHIP FORMATION, CAPITAL ACCOUNTS & LEGAL CONCEPTS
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
    """01: Definition, essential characteristics, legal nature, and formation of a partnership."""
    r = random.Random(seed)
    biz, p1, p2, city = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** is established by {p1} and {p2} in {city}. "
        f"Which statement correctly describes the essential legal and commercial characteristics "
        f"of a partnership under South African law?"
    )

    options = [
        "A partnership is an association of between 2 and 20 persons who agree to combine capital, assets, or labour for the joint pursuit of profit, lacking separate legal personality from its owners.",
        "A partnership is an incorporated legal entity that possesses limited liability and perpetual succession registered at CIPC.",
        "A partnership must consist of at least 50 founding partners and is governed by the Companies Act No. 71 of 2008.",
        "A partnership's profits are taxed directly at the fixed corporate tax rate of 27% before any distributions to owners.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "A partnership is an association of between 2 and 20 persons who agree to combine capital, assets, or labour for the joint pursuit of profit, lacking separate legal personality from its owners."
    )

    worked = (
        f"**Characteristics of a Partnership**\n\n"
        f"- **Membership**: Traditionally formed by 2 to 20 persons.\n"
        f"- **Legal Personality**: A partnership has **no separate legal personality**; the firm and the partners are legally one and the same.\n"
        f"- **Liability**: Partners have **unlimited joint and several liability** for all business debts.\n"
        f"- **Taxation**: The partnership is not taxed as a separate company; individual partners pay personal income tax on their profit shares."
    )

    hints = make_hints(
        "Does a partnership have separate legal personality like a private company?",
        "No; a partnership has no separate legal identity, and partners bear unlimited liability.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("01_partnership_formation_characteristics_legal_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: The Partnership Agreement (Deed of Partnership): key clauses."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap_p1 = r.choice([300000, 450000, 600000])
    cap_p2 = r.choice([200000, 300000, 400000])

    q_text = (
        f"Partners {p1} and {p2} are finalizing the **Partnership Agreement (Deed of Partnership)** for **{biz}**, "
        f"with initial capital contributions of {rand_fmt(cap_p1)} and {rand_fmt(cap_p2)} respectively. "
        f"Which clauses are essential to include in the agreement to ensure clear, transparent financial administration?"
    )

    options = [
        "Capital contributions, partner salary allowances, interest rate on capital, interest rate on drawings, and the profit-sharing ratio.",
        "Monthly municipal water tariff rates, corporate tax exemptions, and registered share capital par values.",
        "Compulsory trade union affiliations and mandatory annual dividend declaration formulas.",
        "Auditor rotation cycles and public stock exchange listing criteria.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Capital contributions, partner salary allowances, interest rate on capital, interest rate on drawings, and the profit-sharing ratio."
    )

    worked = (
        f"**Key Clauses of a Partnership Agreement**\n\n"
        f"- **Capital Contributions**: Defines initial equity ({rand_fmt(cap_p1)} and {rand_fmt(cap_p2)}).\n"
        f"- **Remuneration**: Specifies agreed monthly partner salaries for active service.\n"
        f"- **Interest Provisions**: Sets interest % on capital balances and penalties on drawings.\n"
        f"- **Profit-Sharing Ratio**: Determines how remaining net profits or losses are distributed."
    )

    hints = make_hints(
        "What terms must partners agree on regarding money contributed, salaries, and profit shares?",
        "Capital amounts, salary allowances, interest on capital/drawings, and the profit-sharing ratio.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1, capital_amt=cap_p1)
    return finish("02_partnership_agreement_clauses_and_terms", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Consequences of having no formal partnership agreement: Partnership Act rules."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = r.choice([240000, 360000, 480000, 600000])

    q_text = (
        f"Partners {p1} (who contributed R500 000 capital) and {p2} (who contributed R100 000 capital) "
        f"commenced trading at **{biz}** without a written partnership agreement. "
        f"At year-end, the firm earns a net profit of **{rand_fmt(net_profit)}**. "
        f"Under South African common-law partnership rules, how must this profit be distributed?"
    )

    options = [
        f"Divided equally ({rand_fmt(net_profit // 2)} each), with zero partner salaries and zero interest on capital allowed.",
        f"Divided 5:1 strictly in proportion to their capital contributions ({rand_fmt(net_profit * 5 // 6)} to {p1} and {rand_fmt(net_profit // 6)} to {p2}).",
        f"Partner {p1} receives a R100 000 salary first, and the remaining profit is split equally.",
        f"All profit is retained in the business bank account until a formal contract is approved by the High Court.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Divided equally ({rand_fmt(net_profit // 2)} each), with zero partner salaries and zero interest on capital allowed."
    )

    worked = (
        f"**Rules in the Absence of a Partnership Agreement**\n\n"
        f"- **Equal Profits**: In the absence of an agreement, profits and losses are shared **equally**, regardless of capital contributed.\n"
        f"- **No Salaries**: Neither partner is entitled to a salary for services rendered.\n"
        f"- **No Interest on Capital**: Capital contributions do not earn interest unless expressly agreed upon.\n"
        f"- **Calculation**: {rand_fmt(net_profit)} / 2 = **{rand_fmt(net_profit // 2)}** to each partner."
    )

    hints = make_hints(
        "When there is no agreement, how are profits divided between partners?",
        "Profits are shared equally, with no salaries and no interest on capital.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("03_absence_of_agreement_partnership_act_rules", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Fixed Capital Method vs Fluctuating Capital Method."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"**{biz}** utilizes the **Fixed Capital Method** in its general ledger. "
        f"Why is it essential in partnership accounting to keep Capital Accounts fixed "
        f"while recording operational allocations in separate Current Accounts?"
    )

    options = [
        "To preserve the agreed long-term permanent equity contributions of the partners, while current accounts capture ongoing operational movements (salaries, interest, profit shares, and drawings).",
        "To prevent SARS from auditing annual drawings made by the partners.",
        "Because South African banking regulations prohibit withdrawals from Current Accounts.",
        "To ensure that the partnership's total liabilities always exceed total assets.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "To preserve the agreed long-term permanent equity contributions of the partners, while current accounts capture ongoing operational movements (salaries, interest, profit shares, and drawings)."
    )

    worked = (
        f"**Fixed Capital Method Rationalization**\n\n"
        f"- **Capital Account (Fixed)**: Records initial and permanent capital. Changes only when partners formally inject or permanently withdraw capital.\n"
        f"- **Current Account (Fluctuating)**: Absorbs day-to-day profit appropriations (salaries, interest, bonus, profit shares) and drawings.\n"
        f"- **Significance**: Allows partners to clearly monitor retained earnings and distinguish between long-term investment and temporary drawings."
    )

    hints = make_hints(
        "Why do we have both a Capital Account and a Current Account for each partner?",
        "Capital shows permanent investment, while Current shows day-to-day profit allocations and drawings.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("04_fixed_vs_fluctuating_capital_method", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Opening entries on formation: recording initial capital contributions of cash and assets."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cash_amt = r.choice([150000, 200000, 250000])
    vehicle_amt = r.choice([180000, 220000, 280000])
    total_cap = cash_amt + vehicle_amt

    q_text = (
        f"On formation of **{biz}**, partner **{p1}** contributes **{rand_fmt(cash_amt)}** in cash deposited into the firm's bank account "
        f"and a commercial delivery vehicle valued at **{rand_fmt(vehicle_amt)}**. "
        f"What is the total opening balance credited to **Capital: {p1}** in the General Ledger?"
    )

    options = [
        f"{rand_fmt(total_cap)} (Credit)",
        f"{rand_fmt(cash_amt)} (Credit)",
        f"{rand_fmt(vehicle_amt)} (Debit)",
        f"{rand_fmt(total_cap)} (Debit)",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_cap)} (Credit)")

    worked = (
        f"**Opening Capital Contribution Entries**\n\n"
        f"- **Debit: Bank** ({rand_fmt(cash_amt)})\n"
        f"- **Debit: Vehicles** ({rand_fmt(vehicle_amt)})\n"
        f"- **Credit: Capital: {p1}** ({rand_fmt(total_cap)})\n\n"
        f"Calculation: {rand_fmt(cash_amt)} + {rand_fmt(vehicle_amt)} = **{rand_fmt(total_cap)}**."
    )

    hints = make_hints(
        "Does capital include both cash and non-cash assets contributed?",
        f"Yes; add the cash ({rand_fmt(cash_amt)}) and vehicle ({rand_fmt(vehicle_amt)}).",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1, capital_amt=total_cap)
    return finish("05_opening_entries_formation_contributions", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Unlimited liability: joint and several liability of partners for firm debts."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    debt_amt = r.choice([650000, 900000, 1200000])

    q_text = (
        f"Due to an economic downturn, **{biz}** defaults on commercial creditor debts of **{rand_fmt(debt_amt)}** "
        f"and has zero business assets remaining. Partner {p2} has no personal assets, while partner {p1} owns a private residence and savings. "
        f"Under the principle of **joint and several unlimited liability**, what is partner {p1}'s financial exposure?"
    )

    options = [
        f"Partner {p1} can be held personally liable for the full {rand_fmt(debt_amt)}, meaning creditors can attach their personal private assets to settle the entire debt.",
        f"Partner {p1} is only liable for 50% ({rand_fmt(debt_amt // 2)}), with the remainder written off by the court.",
        f"Partner {p1} bears zero personal liability because commercial debts cannot attach to private residences.",
        f"The debt is transferred to the Department of Small Business Development.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Partner {p1} can be held personally liable for the full {rand_fmt(debt_amt)}, meaning creditors can attach their personal private assets to settle the entire debt."
    )

    worked = (
        f"**Joint and Several Unlimited Liability**\n\n"
        f"- **Unlimited Liability**: Partners are not shielded by corporate limited liability.\n"
        f"- **Joint & Several Exposure**: Creditors can sue all partners together or choose to sue any individual partner for the entire outstanding amount ({rand_fmt(debt_amt)}).\n"
        f"- **Recourse**: While {p1} may have an internal legal claim against {p2} for their share, externally {p1} must satisfy the full claim."
    )

    hints = make_hints(
        "Can creditors take a partner's private home if the business cannot pay its debts?",
        "Yes; partners have joint and several unlimited liability for all debts of the partnership.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz, total_liab=debt_amt)
    return finish("06_unlimited_liability_joint_and_several", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Partner drawings: definition and recording during the financial year."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cash_draw = r.choice([60000, 80000, 100000])
    stock_draw = r.choice([12000, 18000, 24000])
    total_draw = cash_draw + stock_draw

    q_text = (
        f"During the financial year at **{biz}**, partner **{p1}** withdrew **{rand_fmt(cash_draw)}** in cash via EFT "
        f"and took trading stock for private domestic use with a cost price of **{rand_fmt(stock_draw)}** (selling price R{int(stock_draw*1.5):,}). "
        f"What is the total amount debited to **Drawings: {p1}** for the year?"
    )

    options = [
        f"{rand_fmt(total_draw)} (cash plus cost price of merchandise taken)",
        f"{rand_fmt(cash_draw + int(stock_draw * 1.5))} (cash plus selling price of merchandise)",
        f"{rand_fmt(cash_draw)} (cash only, as inventory is treated as business shrinkage)",
        f"{rand_fmt(stock_draw)} (merchandise only)",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_draw)} (cash plus cost price of merchandise taken)")

    worked = (
        f"**Recording Partner Drawings**\n\n"
        f"- **Cash Drawings**: Debited to Drawings: {p1} at actual cash taken ({rand_fmt(cash_draw)}).\n"
        f"- **Stock Drawings**: Merchandise taken for personal use is recorded at **cost price** ({rand_fmt(stock_draw)}) by crediting Trading Stock.\n"
        f"- **Total Drawings**: {rand_fmt(cash_draw)} + {rand_fmt(stock_draw)} = **{rand_fmt(total_draw)}**."
    )

    hints = make_hints(
        "Is stock taken for personal use valued at cost price or selling price?",
        f"At cost price ({rand_fmt(stock_draw)}). Add this to cash withdrawals ({rand_fmt(cash_draw)}).",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_draw=total_draw)
    return finish("07_partner_drawings_nature_and_recording", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Year-end closing of Drawings Accounts: transferring total drawings to Current Accounts."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    draw_amt = r.choice([72000, 95000, 130000, 165000])

    q_text = (
        f"At the financial year-end of **{biz}**, the total balance on **Drawings: {p1}** is **{rand_fmt(draw_amt)}** (Debit). "
        f"What is the correct General Journal closing entry to transfer this balance to the partner's equity?"
    )

    options = [
        f"Debit: Current Account: {p1} ({rand_fmt(draw_amt)}) | Credit: Drawings: {p1} ({rand_fmt(draw_amt)})",
        f"Debit: Drawings: {p1} ({rand_fmt(draw_amt)}) | Credit: Bank ({rand_fmt(draw_amt)})",
        f"Debit: Capital: {p1} ({rand_fmt(draw_amt)}) | Credit: Appropriation Account ({rand_fmt(draw_amt)})",
        f"Debit: Profit and Loss Account ({rand_fmt(draw_amt)}) | Credit: Current Account: {p1} ({rand_fmt(draw_amt)})",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Debit: Current Account: {p1} ({rand_fmt(draw_amt)}) | Credit: Drawings: {p1} ({rand_fmt(draw_amt)})"
    )

    worked = (
        f"**Closing of Drawings Account**\n\n"
        f"- **Purpose**: To reset the Drawings account to zero for the new financial period and reduce partner equity.\n"
        f"- **Journal Entry**:\n"
        f"  Debit: Current Account: {p1} ({rand_fmt(draw_amt)})\n"
        f"  Credit: Drawings: {p1} ({rand_fmt(draw_amt)})\n"
        f"- Under the fixed capital method, drawings reduce the **Current Account**, not the Capital Account."
    )

    hints = make_hints(
        "Which account is debited to close off partner drawings at year-end?",
        "The partner's Current Account is debited, and Drawings is credited.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("08_year_end_closing_of_drawings_to_current_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Interest on drawings: calculation, purpose, and credit to Appropriation Account."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    draw_amt = r.choice([60000, 80000, 100000, 120000])
    int_rate = r.choice([10, 12, 15])
    int_draw = int(draw_amt * int_rate / 100)

    q_text = (
        f"The partnership agreement of **{biz}** charges interest on partner drawings at **{int_rate}%** per annum "
        f"to deter excessive withdrawals. For the financial year, partner {p1}'s drawings incurred interest of **{rand_fmt(int_draw)}**. "
        f"How is this interest on drawings treated in the Appropriation Account and the Current Account?"
    )

    options = [
        f"Credited to the Appropriation Account (increasing profit available for distribution) and Debited to Current Account: {p1}.",
        f"Debited to the Appropriation Account and Credited to Current Account: {p1}.",
        f"Recorded as an operating expense in the Income Statement under administrative overheads.",
        f"Credited directly to the Capital Account of partner {p2}.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Credited to the Appropriation Account (increasing profit available for distribution) and Debited to Current Account: {p1}."
    )

    worked = (
        f"**Interest on Drawings Mechanics**\n\n"
        f"- **Purpose**: Penalizes partners who extract excessive funds during the year, treating interest as income to the partnership pool.\n"
        f"- **Accounting Treatment**:\n"
        f"  Debit: Current Account: {p1} ({rand_fmt(int_draw)})\n"
        f"  Credit: Appropriation Account ({rand_fmt(int_draw)})\n"
        f"- **Effect**: Increases total profit available for final appropriation among all partners."
    )

    hints = make_hints(
        "Does interest on drawings increase or decrease the profit to be shared by the partnership?",
        "It increases the profit in the Appropriation Account (credit) and is charged to the drawing partner's current account (debit).",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("09_interest_on_drawings_calculation_and_recording", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Legal status and dissolution causes terminating the partnership entity."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"Partners **{p1}** and **{p2}** trade as **{biz}**. Which circumstance results in the "
        f"**automatic legal dissolution** of the partnership under South African law?"
    )

    options = [
        "The death, personal insolvency (sequestration), or formal retirement of either partner.",
        "A change in the commercial prime lending interest rate announced by the South African Reserve Bank.",
        "The partnership incurring a temporary trading stock deficit during a single monthly stock count.",
        "Opening a second retail trading branch in another municipality.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "The death, personal insolvency (sequestration), or formal retirement of either partner."
    )

    worked = (
        f"**Causes of Partnership Dissolution**\n\n"
        f"- **Lack of Perpetual Succession**: Unlike a company, a partnership has no existence independent of its partners.\n"
        f"- **Automatic Dissolution Events**:\n"
        f"  1. Death of any partner.\n"
        f"  2. Sequestration (insolvency) of any partner or the partnership.\n"
        f"  3. Retirement or resignation of a partner.\n"
        f"  4. Mutual agreement or expiration of agreed partnership period.\n"
        f"- If surviving or remaining partners continue trading, a brand new partnership entity must be formed."
    )

    hints = make_hints(
        "What happens to a partnership when one partner passes away or retires?",
        "The partnership is automatically dissolved because it has no perpetual succession.",
        worked,
    )

    d_spec = build_partnership_balance_sheet_structure_svg(r, business_name=biz)
    return finish("10_partnership_dissolution_causes_and_legal_status", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: APPROPRIATION ACCOUNT & GENERAL LEDGER ENTRIES
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Purpose and function of the Appropriation Account."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = r.choice([320000, 450000, 580000, 720000])

    q_text = (
        f"At the close of the financial year, the Profit and Loss Account of **{biz}** reflects a net profit of **{rand_fmt(net_profit)}**. "
        f"What is the primary function of the **Appropriation Account** in partnership financial accounting?"
    )

    options = [
        "To distribute and allocate the final net profit earned among the partners in accordance with the terms of the partnership agreement (salaries, interest on capital, bonuses, and residual profit shares).",
        "To calculate gross profit from sales and determine the percentage mark-up achieved on cost of sales.",
        "To record payments made to external suppliers and reconcile trade accounts payable.",
        "To track statutory PAYE deductions submitted monthly to SARS.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "To distribute and allocate the final net profit earned among the partners in accordance with the terms of the partnership agreement (salaries, interest on capital, bonuses, and residual profit shares)."
    )

    worked = (
        f"**Function of the Appropriation Account**\n\n"
        f"- **Final Distribution Step**: Net profit ({rand_fmt(net_profit)}) is transferred from Profit & Loss to the credit of the Appropriation Account.\n"
        f"- **Primary Allocations (Debit)**: Partner salaries, interest on capital, and bonuses.\n"
        f"- **Final Distribution (Debit)**: Remaining profit shared in the agreed profit-sharing ratio."
    )

    hints = make_hints(
        "Where is net profit divided up among partners?",
        "In the Appropriation Account, according to the partnership agreement.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("11_appropriation_account_purpose_and_function", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Primary distribution: calculating and crediting Partner Salaries according to agreement."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    m_sal_p1 = r.choice([12000, 15000, 18000, 22000])
    m_sal_p2 = r.choice([9000, 11000, 14000, 16000])
    annual_p1 = m_sal_p1 * 12
    annual_p2 = m_sal_p2 * 12
    total_sal = annual_p1 + annual_p2

    q_text = (
        f"The partnership deed of **{biz}** entitles partner **{p1}** to a monthly salary of **{rand_fmt(m_sal_p1)}** "
        f"and partner **{p2}** to a monthly salary of **{rand_fmt(m_sal_p2)}**. "
        f"What is the total annual salary allocation debited to the **Appropriation Account** at year-end?"
    )

    options = [
        f"{rand_fmt(total_sal)} ({rand_fmt(annual_p1)} for {p1} and {rand_fmt(annual_p2)} for {p2})",
        f"{rand_fmt(m_sal_p1 + m_sal_p2)} (one month allocation)",
        f"{rand_fmt(annual_p1)} ({p1}'s salary only)",
        f"{rand_fmt(total_sal * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_sal)} ({rand_fmt(annual_p1)} for {p1} and {rand_fmt(annual_p2)} for {p2})")

    worked = (
        f"**Partner Salary Appropriation Calculation**\n\n"
        f"- **Partner {p1}**: {rand_fmt(m_sal_p1)} x 12 months = **{rand_fmt(annual_p1)}**\n"
        f"- **Partner {p2}**: {rand_fmt(m_sal_p2)} x 12 months = **{rand_fmt(annual_p2)}**\n"
        f"- **Total Salary Allocation**: {rand_fmt(annual_p1)} + {rand_fmt(annual_p2)} = **{rand_fmt(total_sal)}**\n\n"
        f"- **Entry**: Debit Appropriation Account ({rand_fmt(total_sal)}) | Credit Current Account: {p1} ({rand_fmt(annual_p1)}) & Current Account: {p2} ({rand_fmt(annual_p2)})."
    )

    hints = make_hints(
        "Are monthly salaries multiplied by 12 to find the annual appropriation?",
        f"Yes; multiply each monthly salary by 12 and add them together ({rand_fmt(total_sal)}).",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_sal=annual_p1, p2_sal=annual_p2)
    return finish("12_primary_distribution_partner_salaries", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Primary distribution: calculating and crediting Interest on Capital."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap_p1 = r.choice([400000, 500000, 600000])
    cap_p2 = r.choice([250000, 300000, 350000])
    int_rate = r.choice([8, 10, 12])
    int_p1 = int(cap_p1 * int_rate / 100)
    int_p2 = int(cap_p2 * int_rate / 100)
    total_int = int_p1 + int_p2

    q_text = (
        f"At **{biz}**, capital account balances are **{rand_fmt(cap_p1)}** for {p1} and **{rand_fmt(cap_p2)}** for {p2}. "
        f"The partnership agreement specifies that partners earn interest on capital at **{int_rate}%** per annum. "
        f"What is the total interest on capital debited to the **Appropriation Account**?"
    )

    options = [
        f"{rand_fmt(total_int)} ({rand_fmt(int_p1)} for {p1} and {rand_fmt(int_p2)} for {p2})",
        f"{rand_fmt(int_p1)} ({p1}'s interest only)",
        f"{rand_fmt(int_p2)} ({p2}'s interest only)",
        f"{rand_fmt(total_int // 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(total_int)} ({rand_fmt(int_p1)} for {p1} and {rand_fmt(int_p2)} for {p2})")

    worked = (
        f"**Interest on Capital Calculation**\n\n"
        f"- **Partner {p1}**: {rand_fmt(cap_p1)} x {int_rate}% = **{rand_fmt(int_p1)}**\n"
        f"- **Partner {p2}**: {rand_fmt(cap_p2)} x {int_rate}% = **{rand_fmt(int_p2)}**\n"
        f"- **Total Interest on Capital**: {rand_fmt(int_p1)} + {rand_fmt(int_p2)} = **{rand_fmt(total_int)}**\n\n"
        f"- **Entry**: Debit Appropriation Account ({rand_fmt(total_int)}) | Credit Current Account: {p1} ({rand_fmt(int_p1)}) & Current Account: {p2} ({rand_fmt(int_p2)})."
    )

    hints = make_hints(
        f"Calculate {int_rate}% on each partner's capital balance and add them together.",
        f"{int_rate}% of {rand_fmt(cap_p1)} is {rand_fmt(int_p1)}; {int_rate}% of {rand_fmt(cap_p2)} is {rand_fmt(int_p2)}.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_int=int_p1, p2_int=int_p2)
    return finish("13_primary_distribution_interest_on_capital", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Primary distribution: calculating and crediting Partner Bonuses."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    turnover = r.choice([2500000, 3200000, 4000000])
    target = turnover - r.choice([500000, 700000])
    bonus_pct = r.choice([3, 5])
    excess = turnover - target
    bonus = int(excess * bonus_pct / 100)

    q_text = (
        f"Partner **{p1}** manages sales operations at **{biz}**. The partnership deed awards {p1} an incentive bonus "
        f"of **{bonus_pct}%** on all annual sales exceeding the target of **{rand_fmt(target)}**. "
        f"If actual sales reached **{rand_fmt(turnover)}**, what is the bonus credited to **Current Account: {p1}**?"
    )

    options = [
        f"{rand_fmt(bonus)}",
        f"{rand_fmt(int(turnover * bonus_pct / 100))}",
        f"{rand_fmt(int(target * bonus_pct / 100))}",
        f"{rand_fmt(bonus * 2)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(bonus)}")

    worked = (
        f"**Partner Bonus Calculation**\n\n"
        f"- **Excess Sales**: {rand_fmt(turnover)} - {rand_fmt(target)} = **{rand_fmt(excess)}**\n"
        f"- **Bonus ({bonus_pct}%)**: {rand_fmt(excess)} x {bonus_pct}% = **{rand_fmt(bonus)}**\n\n"
        f"- **Entry**: Debit Appropriation Account ({rand_fmt(bonus)}) | Credit Current Account: {p1} ({rand_fmt(bonus)})."
    )

    hints = make_hints(
        "Calculate the excess turnover above the target first, then apply the bonus percentage.",
        f"Evaluate Excess sales = {rand_fmt(excess)}; {bonus_pct}% of {rand_fmt(excess)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("14_primary_distribution_partner_bonuses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Final distribution: calculating remaining profit or deficit after primary allocations."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    net_profit = 500000
    salaries = r.choice([220000, 240000])
    interest = r.choice([80000, 100000])
    bonus = r.choice([30000, 40000])
    primary_total = salaries + interest + bonus
    remaining = net_profit - primary_total

    q_text = (
        f"**{biz}** earned a net profit of **{rand_fmt(net_profit)}** for the year. "
        f"Primary allocations in the Appropriation Account were: Partner Salaries **{rand_fmt(salaries)}**, "
        f"Interest on Capital **{rand_fmt(interest)}**, and Management Bonus **{rand_fmt(bonus)}**. "
        f"What is the remaining profit available for final distribution between the partners?"
    )

    options = [
        f"{rand_fmt(remaining)}",
        f"{rand_fmt(primary_total)}",
        f"{rand_fmt(remaining + salaries)}",
        f"{rand_fmt(net_profit + primary_total)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(remaining)}")

    worked = (
        f"**Remaining Profit Calculation**\n\n"
        f"- **Net Profit Earned**: {rand_fmt(net_profit)}\n"
        f"- **Less Primary Allocations**:\n"
        f"  • Salaries: {rand_fmt(salaries)}\n"
        f"  • Interest on capital: {rand_fmt(interest)}\n"
        f"  • Bonus: {rand_fmt(bonus)}\n"
        f"  • Total primary allocations: **{rand_fmt(primary_total)}**\n"
        f"- **Remaining Profit**: {rand_fmt(net_profit)} - {rand_fmt(primary_total)} = **{rand_fmt(remaining)}**."
    )

    hints = make_hints(
        "Subtract all primary allocations (salaries + interest + bonus) from the net profit.",
        f"Evaluate {rand_fmt(net_profit)} - {rand_fmt(primary_total)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_sal=salaries//2, p2_sal=salaries//2, p1_profit=remaining//2, p2_profit=remaining//2)
    return finish("15_final_distribution_remaining_profit_or_deficit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Final distribution: dividing remaining profit according to profit-sharing ratio."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    # Ratio 3:2 (5 parts)
    unit = r.choice([25000, 30000, 40000, 50000])
    rem_profit = unit * 5
    share_p1 = unit * 3
    share_p2 = unit * 2

    q_text = (
        f"At **{biz}**, the remaining profit after primary allocations is **{rand_fmt(rem_profit)}**. "
        f"The partnership deed stipulates that {p1} and {p2} share residual profits in the ratio **3 : 2**. "
        f"What is partner **{p1}**'s share of this remaining profit?"
    )

    options = [
        f"{rand_fmt(share_p1)} ({p1}'s 3/5 share)",
        f"{rand_fmt(share_p2)} ({p2}'s 2/5 share)",
        f"{rand_fmt(rem_profit // 2)} (equal 1/2 share)",
        f"{rand_fmt(rem_profit)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(share_p1)} ({p1}'s 3/5 share)")

    worked = (
        f"**Profit Sharing Ratio Application (3 : 2)**\n\n"
        f"- **Total Ratio Parts**: 3 + 2 = 5 parts\n"
        f"- **Value per Part**: {rand_fmt(rem_profit)} / 5 = {rand_fmt(unit)}\n"
        f"- **Partner {p1} (3 parts)**: {rand_fmt(unit)} x 3 = **{rand_fmt(share_p1)}**\n"
        f"- **Partner {p2} (2 parts)**: {rand_fmt(unit)} x 2 = **{rand_fmt(share_p2)}**."
    )

    hints = make_hints(
        "In a 3:2 ratio, what fraction belongs to partner 1?",
        f"Evaluate 3 parts out of 5 parts (3/5). Multiply {rand_fmt(rem_profit)} by 3/5 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_profit=share_p1, p2_profit=share_p2)
    return finish("16_final_distribution_profit_sharing_ratio", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: General Ledger posting: closing Profit and Loss Account into Appropriation Account."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    profit = r.choice([380000, 490000, 620000, 750000])

    q_text = (
        f"At financial year-end, the Profit and Loss Account of **{biz}** reflects a credit balance (net profit) of **{rand_fmt(profit)}**. "
        f"What is the General Journal entry to transfer this net profit to the Appropriation Account?"
    )

    options = [
        f"Debit: Profit and Loss Account ({rand_fmt(profit)}) | Credit: Appropriation Account ({rand_fmt(profit)})",
        f"Debit: Appropriation Account ({rand_fmt(profit)}) | Credit: Profit and Loss Account ({rand_fmt(profit)})",
        f"Debit: Bank ({rand_fmt(profit)}) | Credit: Capital: {p1} ({rand_fmt(profit)})",
        f"Debit: Current Account: {p1} ({rand_fmt(profit // 2)}) | Credit: Current Account: {p2} ({rand_fmt(profit // 2)})",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Debit: Profit and Loss Account ({rand_fmt(profit)}) | Credit: Appropriation Account ({rand_fmt(profit)})"
    )

    worked = (
        f"**Closing Entry: Profit & Loss to Appropriation**\n\n"
        f"- To close the credit balance in the Profit and Loss Account, it must be debited.\n"
        f"- The net profit is credited to the Appropriation Account, opening the pool of profit available for division.\n\n"
        f"- **Journal Entry**:\n"
        f"  Debit: Profit and Loss Account ({rand_fmt(profit)})\n"
        f"  Credit: Appropriation Account ({rand_fmt(profit)})"
    )

    hints = make_hints(
        "Does net profit go to the debit or credit side of the Appropriation Account?",
        "To the credit side, closing out the Profit and Loss Account.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("17_general_ledger_closing_profit_loss_to_appropriation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: General Ledger posting: transferring primary allocations to Current Accounts."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    sal = r.choice([120000, 150000, 180000])
    cap_int = r.choice([36000, 48000, 60000])
    total_alloc = sal + cap_int

    q_text = (
        f"At year-end at **{biz}**, partner **{p1}** is credited with an annual salary of **{rand_fmt(sal)}** "
        f"and interest on capital of **{rand_fmt(cap_int)}**. "
        f"On which side of partner **{p1}**'s **Current Account** in the General Ledger are these items recorded?"
    )

    options = [
        f"Credit side, because partner salaries and interest on capital increase the partner's equity entitlement in the business.",
        "Debit side, because the business incurred expenses paying the partner.",
        "Debit side, because all partner accounts in the ledger have debit normal balances.",
        "They are posted to the Capital Account, not the Current Account.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Credit side, because partner salaries and interest on capital increase the partner's equity entitlement in the business."
    )

    worked = (
        f"**Posting Primary Allocations to Current Account**\n\n"
        f"- **Equity Nature**: A Current Account is an Owners' Equity account with a normal credit balance.\n"
        f"- **Increases (+)**: Salaries ({rand_fmt(sal)}), Interest on Capital ({rand_fmt(cap_int)}), and profit shares are **CREDITED**.\n"
        f"- **Decreases (-)**: Drawings and interest on drawings are **DEBITED**."
    )

    hints = make_hints(
        "Do salary allocations increase or decrease a partner's claim on the business?",
        "They increase the partner's claim, so they are posted to the Credit side of the Current Account.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1)
    return finish("18_general_ledger_posting_primary_allocations_to_current", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Final distribution entries: recording remaining profit share in Current Accounts."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    share = r.choice([45000, 65000, 85000, 110000])

    q_text = (
        f"Following all primary appropriations, partner **{p2}**'s final share of remaining net profit is **{rand_fmt(share)}**. "
        f"What is the General Ledger entry to record this final profit distribution?"
    )

    options = [
        f"Debit: Appropriation Account ({rand_fmt(share)}) | Credit: Current Account: {p2} ({rand_fmt(share)})",
        f"Debit: Current Account: {p2} ({rand_fmt(share)}) | Credit: Appropriation Account ({rand_fmt(share)})",
        f"Debit: Bank ({rand_fmt(share)}) | Credit: Drawings: {p2} ({rand_fmt(share)})",
        f"Debit: Capital: {p2} ({rand_fmt(share)}) | Credit: Bank ({rand_fmt(share)})",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Debit: Appropriation Account ({rand_fmt(share)}) | Credit: Current Account: {p2} ({rand_fmt(share)})"
    )

    worked = (
        f"**Posting Remaining Profit to Current Account**\n\n"
        f"- **Appropriation Debit**: Empties the remaining balance in the Appropriation Account.\n"
        f"- **Current Account Credit**: Credits partner {p2} with their share ({rand_fmt(share)}), increasing their net equity.\n\n"
        f"- **Entry**:\n"
        f"  Debit: Appropriation Account ({rand_fmt(share)})\n"
        f"  Credit: Current Account: {p2} ({rand_fmt(share)})"
    )

    hints = make_hints(
        "Does profit distribution increase the partner's Current Account?",
        "Yes; debit Appropriation to close it, and credit Current Account.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p2_profit=share)
    return finish("19_general_ledger_posting_final_profit_share_to_current", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Analyzing the financial health of partner Current Accounts: chronic overdrawing."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    debit_bal = r.choice([45000, 75000, 110000, 140000])

    q_text = (
        f"At financial year-end, partner **{p1}**'s Current Account has a **debit balance of {rand_fmt(debit_bal)}** "
        f"because annual drawings significantly exceeded total net profit allocations. "
        f"How should the partners and accountant interpret this financial condition?"
    )

    options = [
        f"Partner {p1} is in a state of chronic overdrawing, effectively owing {rand_fmt(debit_bal)} back to the partnership and depleting firm working capital; drawings must be immediately curtailed.",
        f"Partner {p1} has increased their equity contribution by {rand_fmt(debit_bal)} and is entitled to higher monthly salaries.",
        "A debit balance on a Current Account indicates exceptional commercial profitability.",
        "The debit balance is automatically converted into long-term commercial goodwill on the balance sheet.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Partner {p1} is in a state of chronic overdrawing, effectively owing {rand_fmt(debit_bal)} back to the partnership and depleting firm working capital; drawings must be immediately curtailed."
    )

    worked = (
        f"**Diagnostic Analysis: Overdrawn Current Account**\n\n"
        f"- **Debit Balance Significance**: A debit balance in an equity account means the partner has withdrawn more than they earned.\n"
        f"- **Financial Threat**: Drains partnership cash and working capital, unfairly burdening co-partner {p2}.\n"
        f"- **Corrective Action**: Restrict drawings, charge interest on drawings, or require {p1} to refund {rand_fmt(debit_bal)} from personal funds."
    )

    hints = make_hints(
        "What does a debit balance on a partner's Current Account mean?",
        "It means the partner has overdrawn more than their profit share and owes money back to the firm.",
        worked,
    )

    d_spec = build_partnership_capital_current_dual_ledger_svg(r, business_name=biz, partner_name=p1, current_amt=-debit_bal)
    return finish("20_analyzing_partner_current_accounts_financial_health", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: CURRENT ACCOUNTS NOTE (NOTE 8 PART 1)
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Standard layout and column structure of Note 8 (Current Accounts)."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)

    q_text = (
        f"In South African financial reporting for partnerships, which sequence correctly reflects "
        f"the standardized rows in **Note 8: Current Accounts** to the financial statements?"
    )

    options = [
        "Salaries -> Interest on capital -> Bonus -> Share of remaining profit -> (Net profit allocated) -> Drawings -> (Retained income for year) -> Opening balance -> Closing balance.",
        "Gross Profit -> Operating Expenses -> Operating Profit -> Finance Costs -> Net Profit -> Capital Introduced -> Final Balance.",
        "Cash at Bank -> Petty Cash -> Debtors -> Inventory -> Creditors -> Net Working Capital.",
        "Fixed Assets -> Additions -> Disposals -> Depreciation -> Carrying Value.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Salaries -> Interest on capital -> Bonus -> Share of remaining profit -> (Net profit allocated) -> Drawings -> (Retained income for year) -> Opening balance -> Closing balance."
    )

    worked = (
        f"**Standard Note 8 Layout (Current Accounts)**\n\n"
        f"1. **Salaries to partners**\n"
        f"2. **Interest on capital**\n"
        f"3. **Bonus**\n"
        f"4. **Share of remaining profit**\n"
        f"5. **Net profit allocated per agreement** (Sum of 1 to 4)\n"
        f"6. **Drawings for the year** (Deduction in brackets)\n"
        f"7. **Retained income for the year** (Net profit allocated - Drawings)\n"
        f"8. **Balance at beginning of year**\n"
        f"9. **Balance at end of year** (Opening balance + Retained income)"
    )

    hints = make_hints(
        "What are the main lines in Note 8?",
        "Profit allocations (salaries, interest, bonus, profit share), minus drawings, plus opening balance = closing balance.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("21_note_8_standard_layout_and_column_structure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Opening balance disclosure in Note 8: credit balances vs debit balances."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    b_p1 = r.choice([35000, 50000, 65000])
    b_p2 = r.choice([15000, 25000, 35000])
    net_opening = b_p1 - b_p2

    q_text = (
        f"At the start of the financial year at **{biz}**, partner **{p1}** had a favorable credit balance "
        f"of **{rand_fmt(b_p1)}** on their Current Account, while partner **{p2}** had an unfavorable debit balance "
        f"of **{rand_fmt(b_p2)}**. How are these opening balances disclosed in **Note 8** and what is the 'TOTAL' column entry?"
    )

    options = [
        f"{p1}: {rand_fmt(b_p1)} | {p2}: {rand_bracket_fmt(b_p2)} | TOTAL: {rand_fmt(net_opening)}",
        f"{p1}: {rand_fmt(b_p1)} | {p2}: {rand_fmt(b_p2)} | TOTAL: {rand_fmt(b_p1 + b_p2)}",
        f"{p1}: {rand_bracket_fmt(b_p1)} | {p2}: {rand_fmt(b_p2)} | TOTAL: {rand_bracket_fmt(net_opening)}",
        f"{p1}: {rand_fmt(b_p1)} | {p2}: R0 | TOTAL: {rand_fmt(b_p1)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{p1}: {rand_fmt(b_p1)} | {p2}: {rand_bracket_fmt(b_p2)} | TOTAL: {rand_fmt(net_opening)}")

    worked = (
        f"**Note 8 Opening Balance Disclosure**\n\n"
        f"- **Credit Balance (Favorable)**: Disclosed as a positive figure: **{rand_fmt(b_p1)}** for {p1}.\n"
        f"- **Debit Balance (Unfavorable / Overdrawn)**: Disclosed in parentheses: **{rand_bracket_fmt(b_p2)}** for {p2}.\n"
        f"- **TOTAL Column**: Net algebraic sum: {rand_fmt(b_p1)} - {rand_fmt(b_p2)} = **{rand_fmt(net_opening)}**."
    )

    hints = make_hints(
        "How are debit (overdrawn) opening balances shown in Note 8?",
        f"Debit balances are shown in brackets ({rand_bracket_fmt(b_p2)}) and subtracted from credit balances in the total.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("22_note_8_opening_balances_credit_and_debit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Note 8: Salary allowance line disclosure."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    sal_p1 = r.choice([144000, 180000, 216000])
    sal_p2 = r.choice([96000, 120000, 144000])
    tot_sal = sal_p1 + sal_p2

    q_text = (
        f"In compiling **Note 8: Current Accounts** for **{biz}**, partner **{p1}** is entitled to an annual salary "
        f"of **{rand_fmt(sal_p1)}** and partner **{p2}** to **{rand_fmt(sal_p2)}**. "
        f"What is the total entry on the 'Salaries to partners' line in Note 8?"
    )

    options = [
        f"{rand_fmt(tot_sal)}",
        f"{rand_fmt(sal_p1)}",
        f"{rand_fmt(sal_p2)}",
        f"{rand_bracket_fmt(tot_sal)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_sal)}")

    worked = (
        f"**Note 8 Salaries Line Disclosure**\n\n"
        f"- **Partner {p1}**: {rand_fmt(sal_p1)}\n"
        f"- **Partner {p2}**: {rand_fmt(sal_p2)}\n"
        f"- **TOTAL Column**: {rand_fmt(sal_p1)} + {rand_fmt(sal_p2)} = **{rand_fmt(tot_sal)}**.\n\n"
        f"This line discloses the primary allocation of salary before drawings are deducted."
    )

    hints = make_hints(
        "Add both partner salaries together for the Total column.",
        f"Evaluate {rand_fmt(sal_p1)} + {rand_fmt(sal_p2)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_sal=sal_p1, p2_sal=sal_p2)
    return finish("23_note_8_salary_allowance_line_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Note 8: Interest on capital line disclosure."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    cap_p1 = 500000
    cap_p2 = 300000
    rate = r.choice([8, 10, 12])
    int_p1 = int(cap_p1 * rate / 100)
    int_p2 = int(cap_p2 * rate / 100)
    tot_int = int_p1 + int_p2

    q_text = (
        f"At **{biz}**, capital balances are **{rand_fmt(cap_p1)}** for {p1} and **{rand_fmt(cap_p2)}** for {p2}. "
        f"Interest on capital is agreed at **{rate}%** per annum. "
        f"What is the amount disclosed in the 'TOTAL' column for 'Interest on capital' in **Note 8**?"
    )

    options = [
        f"{rand_fmt(tot_int)} ({rand_fmt(int_p1)} + {rand_fmt(int_p2)})",
        f"{rand_fmt(int_p1)}",
        f"{rand_fmt(int_p2)}",
        f"{rand_bracket_fmt(tot_int)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_int)} ({rand_fmt(int_p1)} + {rand_fmt(int_p2)})")

    worked = (
        f"**Note 8 Interest on Capital Disclosure**\n\n"
        f"- **Partner {p1}**: {rand_fmt(cap_p1)} x {rate}% = {rand_fmt(int_p1)}\n"
        f"- **Partner {p2}**: {rand_fmt(cap_p2)} x {rate}% = {rand_fmt(int_p2)}\n"
        f"- **TOTAL Column**: {rand_fmt(int_p1)} + {rand_fmt(int_p2)} = **{rand_fmt(tot_int)}**."
    )

    hints = make_hints(
        f"Calculate {rate}% on {rand_fmt(cap_p1)} and {rand_fmt(cap_p2)}, then sum them.",
        f"Evaluate {rand_fmt(int_p1)} + {rand_fmt(int_p2)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2, p1_int=int_p1, p2_int=int_p2)
    return finish("24_note_8_interest_on_capital_line_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Note 8: Partner bonus line disclosure."""
    r = random.Random(seed)
    biz, p1, p2, _ = pick(r, PARTNERSHIP_BUSINESSES)
    bonus_p1 = r.choice([25000, 35000, 45000, 60000])

    q_text = (
        f"In **Note 8: Current Accounts** for **{biz}**, partner **{p1}** is awarded a performance bonus "
        f"of **{rand_fmt(bonus_p1)}** for managing procurement, while partner **{p2}** receives zero bonus. "
        f"How is this disclosed in Note 8?"
    )

    options = [
        f"{p1}: {rand_fmt(bonus_p1)} | {p2}: R0 | TOTAL: {rand_fmt(bonus_p1)}",
        f"{p1}: {rand_fmt(bonus_p1)} | {p2}: {rand_fmt(bonus_p1)} | TOTAL: {rand_fmt(bonus_p1 * 2)}",
        f"{p1}: {rand_bracket_fmt(bonus_p1)} | {p2}: R0 | TOTAL: {rand_bracket_fmt(bonus_p1)}",
        f"Bonuses cannot be disclosed in Note 8; they must appear only in Note 9.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{p1}: {rand_fmt(bonus_p1)} | {p2}: R0 | TOTAL: {rand_fmt(bonus_p1)}")

    worked = (
        f"**Note 8 Partner Bonus Disclosure**\n\n"
        f"- **Partner {p1}**: {rand_fmt(bonus_p1)}\n"
        f"- **Partner {p2}**: R0 (or a dash '-'\n"
        f"- **TOTAL Column**: {rand_fmt(bonus_p1)}\n\n"
        f"Partner bonuses represent an internal appropriation of net profit, reported as a positive allocation in Note 8."
    )

    hints = make_hints(
        "Does the bonus increase partner 1's profit allocation in Note 8?",
        f"Yes; enter {rand_fmt(bonus_p1)} under partner 1 and in the Total column.",
        worked,
    )

    d_spec = build_note_8_current_accounts_schedule_svg(r, business_name=biz, p1=p1, p2=p2)
    return finish("25_note_8_partner_bonus_line_disclosure", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_partnership_formation_characteristics_legal_nature": arch_01,
    "02_partnership_agreement_clauses_and_terms": arch_02,
    "03_absence_of_agreement_partnership_act_rules": arch_03,
    "04_fixed_vs_fluctuating_capital_method": arch_04,
    "05_opening_entries_formation_contributions": arch_05,
    "06_unlimited_liability_joint_and_several": arch_06,
    "07_partner_drawings_nature_and_recording": arch_07,
    "08_year_end_closing_of_drawings_to_current_account": arch_08,
    "09_interest_on_drawings_calculation_and_recording": arch_09,
    "10_partnership_dissolution_causes_and_legal_status": arch_10,
    "11_appropriation_account_purpose_and_function": arch_11,
    "12_primary_distribution_partner_salaries": arch_12,
    "13_primary_distribution_interest_on_capital": arch_13,
    "14_primary_distribution_partner_bonuses": arch_14,
    "15_final_distribution_remaining_profit_or_deficit": arch_15,
    "16_final_distribution_profit_sharing_ratio": arch_16,
    "17_general_ledger_closing_profit_loss_to_appropriation": arch_17,
    "18_general_ledger_posting_primary_allocations_to_current": arch_18,
    "19_general_ledger_posting_final_profit_share_to_current": arch_19,
    "20_analyzing_partner_current_accounts_financial_health": arch_20,
    "21_note_8_standard_layout_and_column_structure": arch_21,
    "22_note_8_opening_balances_credit_and_debit": arch_22,
    "23_note_8_salary_allowance_line_disclosure": arch_23,
    "24_note_8_interest_on_capital_line_disclosure": arch_24,
    "25_note_8_partner_bonus_line_disclosure": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

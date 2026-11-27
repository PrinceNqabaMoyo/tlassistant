"""Grade 11 Accounting: Non-Profit Organisations & Clubs — Archetypes 01 to 25.

Covers:
- Nature, Purpose, Legal Status & Receipts & Payments Statement (01–15)
- Membership Fees Ledger Account & Revenue Adjustments (16–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 4/01. Non profit Organisations or Clubs.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.clubs_nonprofit_common import (
    CLUBS,
    build_accumulated_fund_balance_sheet_svg,
    build_membership_fees_taccount_svg,
    build_receipts_payments_flow_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 01–15: NATURE, PURPOSE, LEGAL STATUS & RECEIPTS AND PAYMENTS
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
    """01: Nature, purpose, and legal status of clubs/NPOs vs commercial firms."""
    r = random.Random(seed)
    club, desc, city = pick(r, CLUBS)

    q_text = (
        f"**{club}** in {city} is an unincorporated non-profit sporting club providing facilities for {desc}. "
        f"Which statement best explains the fundamental financial objective and legal nature of an NPO "
        f"compared to a commercial trading partnership or company?"
    )

    options = [
        "A club/NPO operates primarily to provide social, recreational, or cultural services to its members without the motive of distributing profits; any operating surplus earned is retained in the Accumulated Fund rather than paid out as dividends.",
        "A club/NPO is legally required to distribute all annual surpluses to its registered members as cash dividends.",
        "A club/NPO operates under the Companies Act and is taxed at the standard corporate income tax rate of 27% on gross receipts.",
        "A club/NPO cannot legally own land, buildings, or sports equipment.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "A club/NPO operates primarily to provide social, recreational, or cultural services to its members without the motive of distributing profits; any operating surplus earned is retained in the Accumulated Fund rather than paid out as dividends."
    )

    worked = (
        f"**Nature and Purpose of Clubs / NPOs**\n\n"
        f"- **Primary Motive**: Rendering service and providing facilities to members, not commercial profit-making.\n"
        f"- **Surplus vs Profit**: When income exceeds expenditure, it is termed a **Surplus** (not profit) and is retained in the **Accumulated Fund** to finance future club activities.\n"
        f"- **Ownership**: Members do not hold individual shares that can be sold for private gain."
    )

    hints = make_hints(
        "Does a sporting club exist to pay cash profits to its members or to provide sports facilities?",
        "To provide sports facilities; any surplus is kept in the Accumulated Fund to improve the club.",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club)
    return finish("01_npo_purpose_legal_status_vs_commercial_firms", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Club constitution and AGM: role of the executive committee."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"At the Annual General Meeting (AGM) of **{club}**, members adopt a formal **Club Constitution**. "
        f"What is the role of the Constitution in governing the club's financial administration?"
    )

    options = [
        "The Constitution acts as the supreme founding document that defines the club's objectives, membership admission rules, fee structures, voting powers, and the financial powers of the elected Management Committee.",
        "The Constitution is a tax return document submitted annually to SARS for VAT exemptions.",
        "The Constitution specifies the retail selling prices of beverages sold in the clubhouse bar.",
        "The Constitution guarantees that the local municipality will cover all annual operational deficits.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "The Constitution acts as the supreme founding document that defines the club's objectives, membership admission rules, fee structures, voting powers, and the financial powers of the elected Management Committee."
    )

    worked = (
        f"**Role of the Club Constitution**\n\n"
        f"- **Governing Charter**: The Constitution sets out the rules of operation agreed upon by members at the AGM.\n"
        f"- **Financial Governance**: Establishes who may sign bank transactions, sets subscription fee guidelines, defines the terms of office for committee members, and outlines procedures for the annual audit."
    )

    hints = make_hints(
        "What is the founding set of rules that governs a club called?",
        "The Club Constitution, which sets the rules for management, elections, and finances.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("02_club_constitution_and_agm_governance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Role of the club treasurer: custody of funds and financial reporting."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"An honorary treasurer is elected at **{club}**. What are the primary accounting responsibilities "
        f"and fiduciary duties of the **Club Treasurer**?"
    )

    options = [
        "Maintaining accurate accounting records (Cash Book and General Ledger), issuing receipts for all subscriptions received, banking takings promptly, preparing monthly financial reports for the committee, and drafting annual financial statements for the AGM.",
        "Coaching junior sports teams, selecting tournament squads, and maintaining the grass playing fields.",
        "Personally paying for all club equipment repairs and tournament travel out of private personal savings.",
        "Setting municipal property valuation rates and utility tariffs for the surrounding community sports grounds.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Maintaining accurate accounting records (Cash Book and General Ledger), issuing receipts for all subscriptions received, banking takings promptly, preparing monthly financial reports for the committee, and drafting annual financial statements for the AGM."
    )

    worked = (
        f"**Fiduciary Duties of the Club Treasurer**\n\n"
        f"1. Custody and banking of all club funds (subscriptions, bar takings, donations).\n"
        f"2. Preparing the **Receipts and Payments Statement** (Cash summary).\n"
        f"3. Compiling the **Income and Expenditure Statement** and **Balance Sheet**.\n"
        f"4. Presenting audited accounts to members at the AGM."
    )

    hints = make_hints(
        "What does a treasurer do in a club?",
        "Keeps the books, banks the money, issues receipts, and prepares financial statements.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("03_role_and_duties_of_club_treasurer", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Membership fees / subscriptions structure: setting annual dues."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    ord_fee = r.choice([600, 800, 1000, 1200])
    jun_fee = ord_fee // 2
    ord_members = r.choice([150, 200, 250])
    jun_members = r.choice([40, 60, 80])
    tot_revenue = (ord_members * ord_fee) + (jun_members * jun_fee)

    q_text = (
        f"**{club}** has two categories of membership: Ordinary Members (annual fee: **R{ord_fee}**) "
        f"and Junior Members (annual fee: **R{jun_fee}**). "
        f"During the year, the club had **{ord_members}** ordinary members and **{jun_members}** junior members. "
        f"What was the total membership fee revenue earned for the financial year?"
    )

    options = [
        f"{rand_fmt(tot_revenue)} ({ord_members} x R{ord_fee} + {jun_members} x R{jun_fee})",
        f"{rand_fmt((ord_members + jun_members) * ord_fee)}",
        f"{rand_fmt(tot_revenue // 2)}",
        f"{rand_fmt(ord_members * ord_fee)} (ordinary only)",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_revenue)} ({ord_members} x R{ord_fee} + {jun_members} x R{jun_fee})")

    worked = (
        f"**Membership Fee Revenue Calculation**\n\n"
        f"- **Ordinary Members**: {ord_members} x R{ord_fee} = **{rand_fmt(ord_members * ord_fee)}**\n"
        f"- **Junior Members**: {jun_members} x R{jun_fee} = **{rand_fmt(jun_members * jun_fee)}**\n"
        f"- **Total Revenue Earned**: {rand_fmt(ord_members * ord_fee)} + {rand_fmt(jun_members * jun_fee)} = **{rand_fmt(tot_revenue)}**.\n\n"
        f"This amount is credited to the Income and Expenditure Statement as membership fees earned."
    )

    hints = make_hints(
        f"Calculate ordinary ({ord_members} x R{ord_fee}) and junior ({jun_members} x R{jun_fee}), then add them.",
        f"Evaluate {rand_fmt(ord_members * ord_fee)} + {rand_fmt(jun_members * jun_fee)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, inc_exp_transfer=tot_revenue)
    return finish("04_membership_fees_structure_and_annual_dues", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Receipts and Payments Statement: definition and nature."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"Which statement correctly describes the nature, basis of accounting, and function "
        f"of the **Receipts and Payments Statement** prepared by **{club}**?"
    )

    options = [
        "It is a summarized record of all actual cash receipts and cash payments flowing through the club's bank account during the financial year, prepared strictly on the cash basis without adjusting for accruals or prepayments.",
        "It is an accrual-basis statement that determines whether the club made an operating surplus or deficit.",
        "It replaces the Balance Sheet by tracking long-term assets and liabilities.",
        "It records only non-cash depreciation adjustments and member write-offs.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "It is a summarized record of all actual cash receipts and cash payments flowing through the club's bank account during the financial year, prepared strictly on the cash basis without adjusting for accruals or prepayments."
    )

    worked = (
        f"**Nature of the Receipts & Payments Statement**\n\n"
        f"- **Basis**: 100% **Cash Basis** (summary of the Cash Book / Bank Account).\n"
        f"- **Contents**: All cash received (capital and revenue) and all cash paid out (capital and revenue).\n"
        f"- **Exclusions**: Non-cash items (depreciation, bad debts) and unreceived accruals are omitted."
    )

    hints = make_hints(
        "Is the Receipts & Payments Statement based on cash or accrual accounting?",
        "Strictly cash basis; it summarizes actual cash entering and leaving the bank account.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("05_receipts_and_payments_statement_definition_and_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Capital vs revenue receipts in clubs."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"In compiling the accounting records for **{club}**, how does the treasurer distinguish "
        f"between a **Capital Receipt** and a **Revenue Receipt**?"
    )

    options = [
        "A revenue receipt arises from recurring operational activities (annual membership fees, bar sales, interest on investments), whereas a capital receipt is a non-recurring inflow that alters the long-term capital structure (bank loans, bequests for building projects, sale of clubhouse assets).",
        "A revenue receipt is always paid in physical cash coins, whereas a capital receipt must be settled by bank cheque.",
        "A revenue receipt is recorded directly in the Balance Sheet equity section, whereas a capital receipt is recorded in the Income & Expenditure Statement.",
        "A capital receipt occurs regularly every month from member subscriptions, while revenue receipts occur once every five years.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "A revenue receipt arises from recurring operational activities (annual membership fees, bar sales, interest on investments), whereas a capital receipt is a non-recurring inflow that alters the long-term capital structure (bank loans, bequests for building projects, sale of clubhouse assets)."
    )

    worked = (
        f"**Capital vs Revenue Receipts**\n\n"
        f"- **Revenue Receipts**: Regular, recurring inflows from ongoing services (Membership fees, bar revenue, competition entry fees). Credited to Income & Expenditure.\n"
        f"- **Capital Receipts**: Non-recurring inflows affecting equity or liabilities (Capitalized entrance fees, building fund donations, bank mortgage loans, proceeds from selling old equipment)."
    )

    hints = make_hints(
        "Are regular membership fees a revenue receipt or a capital receipt?",
        "Regular fees are Revenue Receipts; one-off loans or building bequests are Capital Receipts.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("06_capital_vs_revenue_receipts_in_clubs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Capital vs revenue payments in clubs."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    equip_cost = r.choice([45000, 60000, 75000])
    repair_cost = r.choice([8000, 12000, 15000])

    q_text = (
        f"During the year, **{club}** spent **{rand_fmt(equip_cost)}** to purchase new permanent sports equipment "
        f"and **{rand_fmt(repair_cost)}** to service and repair existing equipment. "
        f"How are these payments classified and reported in the financial statements?"
    )

    options = [
        f"Equipment purchase ({rand_fmt(equip_cost)}) is a Capital Payment (Non-Current Asset on Balance Sheet), while maintenance ({rand_fmt(repair_cost)}) is a Revenue Payment (Operating expense in Income & Expenditure); both appear in Receipts & Payments.",
        f"Both items are Revenue Payments expensed in full in the Income and Expenditure Statement.",
        f"Both items are Capital Payments capitalized into the Clubhouse asset account.",
        f"Neither payment appears in the Receipts and Payments statement.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Equipment purchase ({rand_fmt(equip_cost)}) is a Capital Payment (Non-Current Asset on Balance Sheet), while maintenance ({rand_fmt(repair_cost)}) is a Revenue Payment (Operating expense in Income & Expenditure); both appear in Receipts & Payments."
    )

    worked = (
        f"**Capital vs Revenue Payments**\n\n"
        f"- **Capital Payment ({rand_fmt(equip_cost)})**: Acquires an asset with a multi-year lifespan. Debited to Sports Equipment (Balance Sheet).\n"
        f"- **Revenue Payment ({rand_fmt(repair_cost)})**: Routine maintenance to keep assets operational. Debited to Maintenance Expense (Income & Expenditure).\n"
        f"- **Receipts & Payments**: Both represent actual cash outflows, so both appear in the cash Receipts & Payments statement."
    )

    hints = make_hints(
        "Is buying new equipment an asset (capital) or a daily expense (revenue)?",
        "Buying equipment is a Capital payment; routine repairs are Revenue payments.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("07_capital_vs_revenue_payments_in_clubs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Compiling the Receipts and Payments Statement: calculating closing bank balance."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    open_bank = r.choice([35000, 48000, 62000])
    rec_fees = r.choice([160000, 190000, 220000])
    rec_bar = r.choice([80000, 100000, 120000])
    pay_bar = r.choice([55000, 70000, 85000])
    pay_honor = r.choice([25000, 30000, 35000])
    pay_util = r.choice([18000, 24000, 30000])
    tot_rec = rec_fees + rec_bar
    tot_pay = pay_bar + pay_honor + pay_util
    close_bank = open_bank + tot_rec - tot_pay

    q_text = (
        f"At **{club}**, the cash records show:\n"
        f"- Bank balance at 1 January: **{rand_fmt(open_bank)}**\n"
        f"- Total cash received (Subscriptions {rand_fmt(rec_fees)} + Bar takings {rand_fmt(rec_bar)}): **{rand_fmt(tot_rec)}**\n"
        f"- Total cash paid (Bar purchases {rand_fmt(pay_bar)} + Honorarium {rand_fmt(pay_honor)} + Utilities {rand_fmt(pay_util)}): **{rand_fmt(tot_pay)}**\n"
        f"What is the **closing Bank balance** at 31 December in the Receipts and Payments Statement?"
    )

    options = [
        f"{rand_fmt(close_bank)}",
        f"{rand_fmt(tot_rec - tot_pay)} (net cash change only)",
        f"{rand_fmt(open_bank + tot_rec)}",
        f"{rand_fmt(close_bank + 20000)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(close_bank)}")

    worked = (
        f"**Receipts & Payments Closing Bank Balance**\n\n"
        f"1. **Opening Bank Balance**: {rand_fmt(open_bank)}\n"
        f"2. **Add Total Cash Receipts**: +{rand_fmt(tot_rec)}\n"
        f"   Total cash available: {rand_fmt(open_bank + tot_rec)}\n"
        f"3. **Less Total Cash Payments**: {rand_bracket_fmt(tot_pay)}\n"
        f"4. **Closing Bank Balance**: {rand_fmt(open_bank)} + {rand_fmt(tot_rec)} - {rand_fmt(tot_pay)} = **{rand_fmt(close_bank)}**."
    )

    hints = make_hints(
        "Opening Bank + Total Receipts - Total Payments = Closing Bank.",
        f"Evaluate {rand_fmt(open_bank)} + {rand_fmt(tot_rec)} - {rand_fmt(tot_pay)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club, open_bank=open_bank, total_receipts=tot_rec, total_payments=tot_pay)
    return finish("08_compiling_receipts_and_payments_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Items excluded from Receipts & Payments Statement: non-cash items."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"When compiling the **Receipts and Payments Statement** for **{club}**, "
        f"which item must be **strictly excluded**?"
    )

    options = [
        "Depreciation on sports equipment and club pavilion (because it is a non-cash accounting adjustment).",
        "Cash proceeds received from selling an old lawnmower.",
        "Cash donations deposited into the club bank account.",
        "Annual honorarium payments made by EFT to the treasurer.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Depreciation on sports equipment and club pavilion (because it is a non-cash accounting adjustment)."
    )

    worked = (
        f"**Non-Cash Exclusions in Receipts & Payments**\n\n"
        f"- **Rule**: The Receipts and Payments Statement only records actual movements of money into and out of the bank account.\n"
        f"- **Non-Cash Items Excluded**: Depreciation, bad debts written off, accrued income, accrued expenses, and inventory adjustments.\n"
        f"- These items are recorded in the **Income and Expenditure Statement**, not Receipts and Payments."
    )

    hints = make_hints(
        "Does depreciation involve paying physical cash from the bank?",
        "No; depreciation is a non-cash entry, so it never appears in Receipts and Payments.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("09_items_excluded_from_receipts_and_payments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Membership register reconciliation: opening members + new - resignations - expulsions."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    open_m = r.choice([280, 320, 360])
    new_m = r.choice([25, 35, 45])
    resigned = r.choice([8, 12, 16])
    expelled = r.choice([3, 5, 7])
    close_m = open_m + new_m - resigned - expelled

    q_text = (
        f"The membership register of **{club}** shows the following movements during the year:\n"
        f"- Active members at 1 January: **{open_m} members**\n"
        f"- New members admitted during the year: **{new_m} members**\n"
        f"- Members who formally resigned mid-year: **{resigned} members**\n"
        f"- Defaulting members expelled for non-payment: **{expelled} members**\n"
        f"How many active members were registered at 31 December?"
    )

    options = [
        f"{close_m} members",
        f"{open_m + new_m} members",
        f"{close_m + expelled} members",
        f"{close_m - 10} members",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{close_m} members")

    worked = (
        f"**Membership Register Reconciliation**\n\n"
        f"1. Members at start: {open_m}\n"
        f"2. Add New members: +{new_m}\n"
        f"3. Less Resignations: -{resigned}\n"
        f"4. Less Expulsions: -{expelled}\n"
        f"5. **Total Members at Year-End**: {open_m} + {new_m} - {resigned} - {expelled} = **{close_m} members**."
    )

    hints = make_hints(
        "Start with opening members, add new members, and subtract resignations and expulsions.",
        f"Evaluate {open_m} + {new_m} - {resigned} - {expelled} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club)
    return finish("10_membership_register_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Membership fee income earned calculation: active members x annual fee."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    members = r.choice([250, 300, 350])
    annual_fee = r.choice([500, 650, 800])
    tot_income = members * annual_fee

    q_text = (
        f"At **{club}**, the membership register confirms **{members} active members** for the full year, "
        f"each liable for an annual subscription fee of **R{annual_fee}**. "
        f"Regardless of cash timing, what is the total membership fee income earned "
        f"transferred to the **Income and Expenditure Statement**?"
    )

    options = [
        f"{rand_fmt(tot_income)} ({members} members x R{annual_fee})",
        f"{rand_fmt(tot_income // 2)}",
        f"{rand_fmt(tot_income + 25000)}",
        f"{rand_fmt(annual_fee * 100)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_income)} ({members} members x R{annual_fee})")

    worked = (
        f"**Membership Fee Income Earned (Accrual Basis)**\n\n"
        f"- **Core Accounting Invariant**: Under accrual accounting, income earned equals the number of active members multiplied by the annual fee.\n"
        f"- **Calculation**: {members} members x R{annual_fee} = **{rand_fmt(tot_income)}**\n"
        f"- **Ledger Entry**: Debit Membership Fees Account | Credit Income & Expenditure Statement ({rand_fmt(tot_income)})."
    )

    hints = make_hints(
        f"Multiply the number of active members ({members}) by the annual fee (R{annual_fee}).",
        f"Evaluate {members} x R{annual_fee} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, inc_exp_transfer=tot_income)
    return finish("11_membership_fee_income_earned_calculation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Subscriptions received in cash: analyzing cash receipts split across years."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    past = r.choice([3500, 5000, 6500])
    curr = r.choice([140000, 175000, 210000])
    future = r.choice([4500, 6000, 8000])
    tot_cash = past + curr + future

    q_text = (
        f"The Cash Receipts Journal of **{club}** records the following subscription collections:\n"
        f"- Subscriptions received for previous year (arrears settled): **{rand_fmt(past)}**\n"
        f"- Subscriptions received for current year: **{rand_fmt(curr)}**\n"
        f"- Subscriptions received in advance for next year: **{rand_fmt(future)}**\n"
        f"What is the total cash debited to Bank and credited to the **Membership Fees Account**?"
    )

    options = [
        f"{rand_fmt(tot_cash)} (sum of all cash received regardless of financial year)",
        f"{rand_fmt(curr)} (current year cash only)",
        f"{rand_fmt(curr + future)}",
        f"{rand_fmt(tot_cash - past)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot_cash)} (sum of all cash received regardless of financial year)")

    worked = (
        f"**Cash Receipts Analysis in Membership Fees**\n\n"
        f"- **Bank Debit**: All actual money collected ({rand_fmt(tot_cash)}) is deposited into the bank.\n"
        f"- **Membership Fees Credit**: The entire cash total ({rand_fmt(past)} + {rand_fmt(curr)} + {rand_fmt(future)} = **{rand_fmt(tot_cash)}**) is credited to the Membership Fees account.\n"
        f"- Year-end adjustments will later remove past arrears and future prepayments to isolate current revenue."
    )

    hints = make_hints(
        "Add together all cash received for past, current, and future years.",
        f"Evaluate {rand_fmt(past)} + {rand_fmt(curr)} + {rand_fmt(future)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, bank_receipts=tot_cash)
    return finish("12_subscriptions_received_in_cash_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Accrued subscriptions in arrears at year-end: treated as a Current Asset."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    members_owing = r.choice([6, 8, 10, 12])
    fee = r.choice([500, 600, 750])
    arrears = members_owing * fee

    q_text = (
        f"At financial year-end at **{club}**, **{members_owing} members** have not yet paid their annual subscription "
        f"of **R{fee}** each. How is this total outstanding amount of **{rand_fmt(arrears)}** classified and presented on the Balance Sheet?"
    )

    options = [
        f"Classified as Accrued Income (Subscriptions in Arrears) and presented under Current Assets (Trade and other receivables).",
        "Classified as Income Received in Advance and presented under Current Liabilities.",
        "Deducted directly from the Accumulated Fund as a capital deficit.",
        "Classified as a Non-Current Liability owed to the members.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Classified as Accrued Income (Subscriptions in Arrears) and presented under Current Assets (Trade and other receivables)."
    )

    worked = (
        f"**Subscriptions in Arrears Accounting Treatment**\n\n"
        f"- **Nature**: Revenue earned by the club but not yet received in cash.\n"
        f"- **Accounting Concept**: **Accrued Income**.\n"
        f"- **Balance Sheet Disclosure**: Reported under **Current Assets** (Note 5: Trade and other receivables) as an amount owed to the club ({rand_fmt(arrears)})."
    )

    hints = make_hints(
        "Is money owed by members to the club an asset or a liability?",
        "It is a Current Asset (Accrued Income / Subscriptions in Arrears).",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club)
    return finish("13_accrued_subscriptions_in_arrears_asset_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Prepaid subscriptions in advance at year-end: treated as a Current Liability."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    members_advance = r.choice([7, 9, 11, 14])
    fee = r.choice([600, 700, 850])
    advance = members_advance * fee

    q_text = (
        f"Prior to year-end, **{members_advance} members** of **{club}** paid their subscription fees "
        f"for the forthcoming financial year in advance (annual fee: **R{fee}**). "
        f"How is this total advance payment of **{rand_fmt(advance)}** disclosed on the Balance Sheet?"
    )

    options = [
        f"Classified as Income Received in Advance (Subscriptions in Advance) and presented under Current Liabilities (Trade and other payables).",
        "Classified as Accrued Income under Current Assets.",
        "Added directly to the Accumulated Fund as permanent member equity.",
        "Expensed in the Income and Expenditure Statement as membership refunds.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Classified as Income Received in Advance (Subscriptions in Advance) and presented under Current Liabilities (Trade and other payables)."
    )

    worked = (
        f"**Subscriptions in Advance Accounting Treatment**\n\n"
        f"- **Nature**: Money received in cash for which the club has not yet rendered the service (belongs to next year).\n"
        f"- **Accounting Concept**: **Income Received in Advance (Deferred Income)**.\n"
        f"- **Balance Sheet Disclosure**: Reported under **Current Liabilities** (Trade and other payables) as an obligation to provide facilities next year ({rand_fmt(advance)})."
    )

    hints = make_hints(
        "If members pay next year's fees in advance, is it an asset or a liability for the club?",
        "It is a Current Liability (Income Received in Advance / Deferred Income).",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club, total_liab=advance + 30000)
    return finish("14_prepaid_subscriptions_in_advance_liability_nature", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Membership fee refunds to members who relocate or resign early."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    fee = r.choice([600, 800, 1000])
    members_refunded = r.choice([2, 3, 4])
    refund_pct = 50  # 50% refund
    tot_refund = members_refunded * int(fee * 0.5)

    q_text = (
        f"At **{club}**, **{members_refunded} members** who paid the full annual fee of **R{fee}** "
        f"relocated to another province mid-year. The committee approved a 50% refund to each member. "
        f"What is the total refund paid, and what is the General Ledger entry to record this transaction?"
    )

    options = [
        f"Total refund: {rand_fmt(tot_refund)} | Debit: Membership Fees Account | Credit: Bank",
        f"Total refund: {rand_fmt(tot_refund)} | Debit: Bank | Credit: Membership Fees Account",
        f"Total refund: {rand_fmt(members_refunded * fee)} | Debit: Accumulated Fund | Credit: Bank",
        f"Total refund: {rand_fmt(tot_refund)} | Debit: Bad Debts | Credit: Debtors Control",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Total refund: {rand_fmt(tot_refund)} | Debit: Membership Fees Account | Credit: Bank")

    worked = (
        f"**Membership Fee Refunds Procedure**\n\n"
        f"1. **Calculation**: {members_refunded} members x (R{fee} x 50%) = **{rand_fmt(tot_refund)}**\n"
        f"2. **Journal Entry**:\n"
        f"   • Debit: Membership Fees Account ({rand_fmt(tot_refund)}) [reduces subscription revenue]\n"
        f"   • Credit: Bank ({rand_fmt(tot_refund)}) [cash leaves bank account]."
    )

    hints = make_hints(
        f"Calculate 50% of R{fee} per member, then debit Membership Fees and credit Bank.",
        f"Evaluate {members_refunded} x R{fee//2} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club)
    return finish("15_membership_refunds_accounting_treatment", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 16–25: MEMBERSHIP FEES LEDGER ACCOUNT & REVENUE ADJUSTMENTS
# =====================================================================

def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Membership fees T-account structure: debit and credit positioning."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)

    q_text = (
        f"In the General Ledger of **{club}**, on which sides of the **Membership Fees Account** "
        f"are the opening accrued subscriptions (arrears) and opening prepaid subscriptions (in advance) posted?"
    )

    options = [
        "Opening Arrears (Accrued Income) is debited; Opening Advance (Income in Advance) is credited.",
        "Opening Arrears is credited; Opening Advance is debited.",
        "Both opening balances are debited.",
        "Both opening balances are credited.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Opening Arrears (Accrued Income) is debited; Opening Advance (Income in Advance) is credited."
    )

    worked = (
        f"**Membership Fees Account Opening Balances**\n\n"
        f"- **Opening Arrears (Accrued Income)**: As a current asset, its opening reverse entry is posted on the **DEBIT** side.\n"
        f"- **Opening Advance (Prepaid Income)**: As a current liability, its opening reverse entry is posted on the **CREDIT** side.\n"
        f"- This correctly positions past receivables to be cleared against cash received in the new year."
    )

    hints = make_hints(
        "Are assets normally on the debit side and liabilities on the credit side?",
        "Yes; opening arrears (asset) goes to Debit, and opening advance (liability) goes to Credit.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club)
    return finish("16_membership_fees_taccount_ledger_structure", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Writing off irrecoverable subscriptions: accounting treatment of defaulting members."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    fee = r.choice([600, 750, 900])
    defaulters = r.choice([3, 4, 5])
    bad_debt = defaulters * fee

    q_text = (
        f"At **{club}**, the committee expels **{defaulters} members** who have failed to pay their subscription "
        f"of **R{fee}** each for the past year, deciding to write off the amounts as irrecoverable. "
        f"What is the General Ledger entry to record this write-off?"
    )

    options = [
        f"Debit: Bad Debts / Subscriptions Written Off ({rand_fmt(bad_debt)}) | Credit: Membership Fees Account ({rand_fmt(bad_debt)})",
        f"Debit: Membership Fees Account ({rand_fmt(bad_debt)}) | Credit: Bank ({rand_fmt(bad_debt)})",
        f"Debit: Bank ({rand_fmt(bad_debt)}) | Credit: Accumulated Fund ({rand_fmt(bad_debt)})",
        f"Debit: Current Liabilities ({rand_fmt(bad_debt)}) | Credit: Bad Debts ({rand_fmt(bad_debt)})",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Debit: Bad Debts / Subscriptions Written Off ({rand_fmt(bad_debt)}) | Credit: Membership Fees Account ({rand_fmt(bad_debt)})"
    )

    worked = (
        f"**Writing Off Irrecoverable Subscriptions**\n\n"
        f"1. **Calculation**: {defaulters} members x R{fee} = **{rand_fmt(bad_debt)}**\n"
        f"2. **Journal Entry**:\n"
        f"   • Debit: Bad Debts / Subscriptions Written Off ({rand_fmt(bad_debt)}) [Operating Expense]\n"
        f"   • Credit: Membership Fees Account ({rand_fmt(bad_debt)}) [clears the unpaid arrears balance]\n\n"
        f"The bad debt expense is transferred to the debit of the Income and Expenditure Statement."
    )

    hints = make_hints(
        f"Multiply {defaulters} by R{fee}. Debit Bad Debts expense and credit Membership Fees.",
        f"Evaluate {defaulters} x R{fee} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, bad_debts=bad_debt)
    return finish("17_writing_off_irrecoverable_subscriptions_bad_debts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Honorarium membership fee offset: non-cash transaction."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    fee = r.choice([600, 800, 1000])
    honorarium = r.choice([15000, 20000, 25000])

    q_text = (
        f"The honorary secretary of **{club}** is entitled to an annual honorarium of **{rand_fmt(honorarium)}**. "
        f"The committee agrees to offset the secretary's annual membership fee of **R{fee}** against the honorarium, "
        f"paying the net balance by EFT. What is the General Journal entry to record this non-cash fee offset?"
    )

    options = [
        f"Debit: Honorarium Expense (R{fee}) | Credit: Membership Fees Account (R{fee})",
        f"Debit: Membership Fees Account (R{fee}) | Credit: Bank (R{fee})",
        f"Debit: Bank (R{fee}) | Credit: Honorarium Expense (R{fee})",
        f"Debit: Accumulated Fund (R{fee}) | Credit: Drawings (R{fee})",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"Debit: Honorarium Expense (R{fee}) | Credit: Membership Fees Account (R{fee})")

    worked = (
        f"**Honorarium and Membership Fee Offset**\n\n"
        f"- **Concept**: Non-cash settlement between two club nominal accounts.\n"
        f"- **Journal Entry**:\n"
        f"  • Debit: Honorarium Expense (R{fee})\n"
        f"  • Credit: Membership Fees Account (R{fee})\n"
        f"- **Cash Payment**: The remaining cash paid from Bank will be {rand_fmt(honorarium - fee)}."
    )

    hints = make_hints(
        "Does the secretary pay cash or is the fee deducted from their honorarium?",
        "Deducted from honorarium: Debit Honorarium, Credit Membership Fees.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club)
    return finish("18_honorarium_membership_fee_offset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Entrance fees: revenue income vs capitalization."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    new_m = r.choice([20, 30, 40])
    fee = r.choice([200, 300, 400])
    tot_entrance = new_m * fee

    q_text = (
        f"During the year, **{new_m} new members** joined **{club}**, each paying a non-refundable **Entrance Fee of R{fee}** "
        f"(total: **{rand_fmt(tot_entrance)}**). The club constitution specifies that all entrance fees must be **capitalized**. "
        f"How must this amount be treated in the financial statements?"
    )

    options = [
        f"Credited directly to the Accumulated Fund in the Balance Sheet as a capital addition, rather than being treated as operating income in the Income and Expenditure Statement.",
        f"Credited as operating income in the Income and Expenditure Statement.",
        f"Debited to Bad Debts as an administrative cost.",
        f"Treated as a Current Liability repayable upon member resignation.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Credited directly to the Accumulated Fund in the Balance Sheet as a capital addition, rather than being treated as operating income in the Income and Expenditure Statement."
    )

    worked = (
        f"**Capitalization of Entrance Fees**\n\n"
        f"- **Accounting Policy**: The club constitution dictates whether entrance fees are treated as operational revenue or permanent capital.\n"
        f"- **When Capitalized**: The {rand_fmt(tot_entrance)} is added directly to the **Accumulated Fund** in the Balance Sheet.\n"
        f"- **When Not Capitalized**: It is reported under Income in the Income and Expenditure Statement."
    )

    hints = make_hints(
        "If entrance fees are capitalized, do they go to Income & Expenditure or directly to the Accumulated Fund?",
        "Directly to the Accumulated Fund in the Balance Sheet.",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club, accumulated_fund=tot_entrance + 500000)
    return finish("19_entrance_fees_revenue_vs_capitalization", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Donations and bequests: general donations vs restricted building fund."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    gen_don = r.choice([25000, 35000, 45000])
    spec_bequest = r.choice([150000, 200000, 250000])

    q_text = (
        f"**{club}** receives two donations: an unconditional cash gift of **{rand_fmt(gen_don)}** "
        f"and a deceased member's bequest of **{rand_fmt(spec_bequest)}** earmarked strictly for constructing a new squash pavilion. "
        f"How are these two inflows treated in the financial accounts?"
    )

    options = [
        f"The {rand_fmt(gen_don)} is credited to Income in the Income & Expenditure Statement, while the {rand_fmt(spec_bequest)} is transferred directly to a restricted Building Fund under Non-Current Liabilities / Equity in the Balance Sheet.",
        f"Both amounts are credited as operating income in the Income and Expenditure Statement.",
        f"Both amounts are distributed equally among existing club members.",
        f"Both amounts are refunded to the estate executor.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"The {rand_fmt(gen_don)} is credited to Income in the Income & Expenditure Statement, while the {rand_fmt(spec_bequest)} is transferred directly to a restricted Building Fund under Non-Current Liabilities / Equity in the Balance Sheet."
    )

    worked = (
        f"**General Donations vs Restricted Bequests**\n\n"
        f"- **General Donations ({rand_fmt(gen_don)})**: Unrestricted operating receipts; credited to **Income and Expenditure Statement**.\n"
        f"- **Restricted Bequests ({rand_fmt(spec_bequest)})**: Ring-fenced for capital projects; credited to a **Special Purpose Fund (Building Fund)** in the Balance Sheet, not mixed with operational surplus."
    )

    hints = make_hints(
        "Can a donation earmarked for a new building be spent on daily operating expenses?",
        "No; general donations go to Income, but restricted building bequests go to a special Building Fund.",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club)
    return finish("20_donations_and_bequests_accounting_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Sponsorships and fundraising events: gross vs net presentation."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    ticket_sales = r.choice([65000, 85000, 110000])
    event_exp = r.choice([20000, 30000, 40000])
    net_profit = ticket_sales - event_exp

    q_text = (
        f"**{club}** organizes an annual charity tournament dinner. Ticket receipts and sponsorships totaled **{rand_fmt(ticket_sales)}**, "
        f"while catering, sound hire, and prizes cost **{rand_fmt(event_exp)}**. "
        f"What is the net profit from the fundraising event disclosed under Income in the Income & Expenditure Statement?"
    )

    options = [
        f"{rand_fmt(net_profit)} ({rand_fmt(ticket_sales)} receipts minus {rand_fmt(event_exp)} expenses)",
        f"{rand_fmt(ticket_sales)} (gross receipts)",
        f"{rand_fmt(ticket_sales + event_exp)}",
        f"{rand_fmt(event_exp)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(net_profit)} ({rand_fmt(ticket_sales)} receipts minus {rand_fmt(event_exp)} expenses)")

    worked = (
        f"**Fundraising Event Accounting (Net Profit)**\n\n"
        f"- **Gross Receipts**: {rand_fmt(ticket_sales)}\n"
        f"- **Less Event Expenses**: {rand_bracket_fmt(event_exp)}\n"
        f"- **Net Profit from Tournament**: {rand_fmt(ticket_sales)} - {rand_fmt(event_exp)} = **{rand_fmt(net_profit)}**\n\n"
        f"In club accounting, fundraising projects are typically reported net in the Income and Expenditure Statement."
    )

    hints = make_hints(
        "Subtract the event costs from total ticket sales.",
        f"Evaluate {rand_fmt(ticket_sales)} - {rand_fmt(event_exp)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club)
    return finish("21_sponsorships_and_fundraising_events_accounting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Interest on fixed deposits in clubs."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    dep_amt = r.choice([100000, 150000, 200000])
    rate = r.choice([8, 10, 12])
    interest = int(dep_amt * rate / 100)

    q_text = (
        f"**{club}** holds a 12-month Fixed Deposit with Absa Bank of **{rand_fmt(dep_amt)}** at **{rate}%** interest per annum. "
        f"How is the annual interest earned of **{rand_fmt(interest)}** treated in the club's financial statements?"
    )

    options = [
        f"Credited as operating income (Interest on Fixed Deposit) in the Income and Expenditure Statement.",
        f"Debited to the Accumulated Fund as a capital reduction.",
        f"Classified as a Current Liability owed to the bank.",
        f"Deducted directly from member subscriptions in the General Ledger.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        f"Credited as operating income (Interest on Fixed Deposit) in the Income and Expenditure Statement."
    )

    worked = (
        f"**Interest Income Accounting for Clubs**\n\n"
        f"- **Calculation**: {rand_fmt(dep_amt)} x {rate}% = **{rand_fmt(interest)}**\n"
        f"- **Income Statement**: Credited as **Interest Income** under operating revenues.\n"
        f"- **Balance Sheet**: If received in cash, it increases Bank; if unpaid at year-end, it is disclosed as Accrued Income under Current Assets."
    )

    hints = make_hints(
        f"Calculate {rate}% of {rand_fmt(dep_amt)}. Is it operating income for the club?",
        f"Yes; {rand_fmt(interest)} is credited as Interest Income in the Income & Expenditure Statement.",
        worked,
    )

    d_spec = build_accumulated_fund_balance_sheet_svg(r, club_name=club)
    return finish("22_interest_on_fixed_deposits_in_clubs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Deducing missing figures in Membership Fees T-account."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    open_arr = 3600
    open_adv = 5400
    inc_earned = 180000
    close_arr = 4200
    close_adv = 6000
    bad_debts = 1200
    # Bank = Open_arr + Inc_earned + Close_adv - Open_adv - Bad_debts - Close_arr
    tot_dr = open_arr + inc_earned + close_adv
    bank_cash = tot_dr - open_adv - bad_debts - close_arr

    q_text = (
        f"The **Membership Fees Account** of **{club}** has the following balances:\n"
        f"- Opening Arrears: **{rand_fmt(open_arr)}** (Debit) | Opening Advance: **{rand_fmt(open_adv)}** (Credit)\n"
        f"- Income earned (300 members x R600): **{rand_fmt(inc_earned)}** (Debit)\n"
        f"- Closing Advance: **{rand_fmt(close_adv)}** (Debit) | Closing Arrears: **{rand_fmt(close_arr)}** (Credit)\n"
        f"- Bad debts written off: **{rand_fmt(bad_debts)}** (Credit)\n"
        f"What was the total **cash received from members (Bank)** during the year?"
    )

    options = [
        f"{rand_fmt(bank_cash)}",
        f"{rand_fmt(inc_earned)}",
        f"{rand_fmt(bank_cash + open_arr)}",
        f"{rand_fmt(bank_cash - bad_debts)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(bank_cash)}")

    worked = (
        f"**Balancing the Membership Fees T-Account**\n\n"
        f"1. **Total Debits**: Opening Arrears ({rand_fmt(open_arr)}) + Income Earned ({rand_fmt(inc_earned)}) + Closing Advance ({rand_fmt(close_adv)}) = **{rand_fmt(tot_dr)}**\n"
        f"2. **Total Credits must equal Total Debits**: **{rand_fmt(tot_dr)}**\n"
        f"3. **Solve for Bank**: {rand_fmt(tot_dr)} - Opening Advance ({rand_fmt(open_adv)}) - Bad Debts ({rand_fmt(bad_debts)}) - Closing Arrears ({rand_fmt(close_arr)}) = **{rand_fmt(bank_cash)}**."
    )

    hints = make_hints(
        "Sum all debits in the T-account, then subtract the credit items to find Bank.",
        f"Evaluate {rand_fmt(tot_dr)} - {rand_fmt(open_adv)} - {rand_fmt(bad_debts)} - {rand_fmt(close_arr)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, bank_receipts=bank_cash, inc_exp_transfer=inc_earned)
    return finish("23_deducing_missing_figures_in_membership_fees_taccount", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Multi-year subscription collections schedule."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    yr1 = 4500
    yr2 = 165000
    yr3 = 7500
    tot = yr1 + yr2 + yr3

    q_text = (
        f"The Cash Receipts Journal of **{club}** details subscriptions collected:\n"
        f"- For 2022 (previous year arrears): **{rand_fmt(yr1)}**\n"
        f"- For 2023 (current year subscriptions): **{rand_fmt(yr2)}**\n"
        f"- For 2024 (prepaid subscriptions in advance): **{rand_fmt(yr3)}**\n"
        f"Which amount represents the cash inflow from members in the **Receipts and Payments Statement**?"
    )

    options = [
        f"{rand_fmt(tot)} (all cash received during the financial year)",
        f"{rand_fmt(yr2)} (only current year subscriptions)",
        f"{rand_fmt(yr1 + yr2)}",
        f"{rand_fmt(yr2 + yr3)}",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(f"{rand_fmt(tot)} (all cash received during the financial year)")

    worked = (
        f"**Multi-Year Cash Collections Presentation**\n\n"
        f"- **Receipts & Payments Rule**: The statement reflects all cash physically deposited into the bank account during the 12-month period, regardless of which year it belongs to.\n"
        f"- **Total Inflow**: {rand_fmt(yr1)} + {rand_fmt(yr2)} + {rand_fmt(yr3)} = **{rand_fmt(tot)}**."
    )

    hints = make_hints(
        "Does the Receipts and Payments statement include all cash collected during the year?",
        f"Yes; all cash collected ({rand_fmt(tot)}) appears in Receipts & Payments.",
        worked,
    )

    d_spec = build_receipts_payments_flow_svg(r, club_name=club, total_receipts=tot)
    return finish("24_multi_year_subscription_collections_table", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Auditing membership fees: verifying revenue against the membership register."""
    r = random.Random(seed)
    club, desc, _ = pick(r, CLUBS)
    registered_members = r.choice([200, 240, 280])
    annual_fee = 750
    expected_rev = registered_members * annual_fee
    recorded_cash = expected_rev - r.choice([15000, 22500])

    q_text = (
        f"An honorary auditor inspecting **{club}** notes that the membership register records **{registered_members} members** "
        f"at an annual fee of **R{annual_fee}** each (expected earned revenue: **{rand_fmt(expected_rev)}**). "
        f"However, actual subscription cash banked was only **{rand_fmt(recorded_cash)}**. "
        f"What must the auditor verify to reconcile this difference?"
    )

    options = [
        "Verify outstanding subscriptions in arrears at year-end, prepaid fees from the previous year, and any unrecorded resignations or bad debt write-offs authorized by the committee.",
        "Recommend that the club declare bankruptcy immediately.",
        "Instruct the treasurer to alter the membership register to show fewer members.",
        "Transfer the shortfall to the municipal property tax assessment.",
    ]
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    options = _ensure_distinct_mcq_options(options, locals().get("correct") or locals().get("ans") or locals().get("answer"))
    r.shuffle(options)
    ans_idx = options.index(
        "Verify outstanding subscriptions in arrears at year-end, prepaid fees from the previous year, and any unrecorded resignations or bad debt write-offs authorized by the committee."
    )

    worked = (
        f"**Audit Reconciliation of Membership Revenue**\n\n"
        f"- **Expected Revenue**: {registered_members} x R{annual_fee} = **{rand_fmt(expected_rev)}**\n"
        f"- **Cash Banked**: **{rand_fmt(recorded_cash)}**\n"
        f"- **Audit Verification**: The difference of {rand_fmt(expected_rev - recorded_cash)} must be verified against:\n"
        f"  1. Member arrears (unpaid fees) in Note 5\n"
        f"  2. Subscriptions received in advance during the prior year\n"
        f"  3. Official minute book authorisations for fee write-offs."
    )

    hints = make_hints(
        "How do you check why cash banked is less than the members register says it should be?",
        "Check members who still owe money (arrears) and members who prepaid earlier.",
        worked,
    )

    d_spec = build_membership_fees_taccount_svg(r, club_name=club, inc_exp_transfer=expected_rev, bank_receipts=recorded_cash)
    return finish("25_membership_fee_audit_and_member_verification", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_npo_purpose_legal_status_vs_commercial_firms": arch_01,
    "02_club_constitution_and_agm_governance": arch_02,
    "03_role_and_duties_of_club_treasurer": arch_03,
    "04_membership_fees_structure_and_annual_dues": arch_04,
    "05_receipts_and_payments_statement_definition_and_nature": arch_05,
    "06_capital_vs_revenue_receipts_in_clubs": arch_06,
    "07_capital_vs_revenue_payments_in_clubs": arch_07,
    "08_compiling_receipts_and_payments_statement": arch_08,
    "09_items_excluded_from_receipts_and_payments": arch_09,
    "10_membership_register_reconciliation": arch_10,
    "11_membership_fee_income_earned_calculation": arch_11,
    "12_subscriptions_received_in_cash_analysis": arch_12,
    "13_accrued_subscriptions_in_arrears_asset_nature": arch_13,
    "14_prepaid_subscriptions_in_advance_liability_nature": arch_14,
    "15_membership_refunds_accounting_treatment": arch_15,
    "16_membership_fees_taccount_ledger_structure": arch_16,
    "17_writing_off_irrecoverable_subscriptions_bad_debts": arch_17,
    "18_honorarium_membership_fee_offset": arch_18,
    "19_entrance_fees_revenue_vs_capitalization": arch_19,
    "20_donations_and_bequests_accounting_treatment": arch_20,
    "21_sponsorships_and_fundraising_events_accounting": arch_21,
    "22_interest_on_fixed_deposits_in_clubs": arch_22,
    "23_deducing_missing_figures_in_membership_fees_taccount": arch_23,
    "24_multi_year_subscription_collections_table": arch_24,
    "25_membership_fee_audit_and_member_verification": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

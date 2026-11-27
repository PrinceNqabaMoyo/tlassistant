"""Grade 10 Accounting Term 2 Topic 3: Salaries and Wages Journal - Archetypes 26 to 50.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 2/01. Salaries and wages journal.md
Subskills 26 to 50:
- 26 to 30: Voluntary Deductions Continued & Net Remuneration
  * 26: Trade union dues stop order (Subscriptions deducted and remitted to trade unions)
  * 27: Group life insurance deduction (Employee deduction and employer policy contribution)
  * 28: Staff social club deductions (Voluntary social, sports, or tea fund deductions)
  * 29: Garnishee / Emolument attachment order (Court-mandated debt deduction to attorneys)
  * 30: Net salary calculation formula (Gross Salary less Total Deductions = Net Take-Home Pay)
- 31 to 40: Salaries Journal & Wages Journal Multi-Column Structure
  * 31: Salaries Journal multi-column layout (Gross, PAYE, UIF, Pension, Medical, Total Ded, Net)
  * 32: Salaries Journal employer contributions (Pension, Medical, UIF, SDL, Total Contributions)
  * 33: Salaries Journal cross-balancing (Gross Salary = Net Salaries + Total Deductions)
  * 34: Wages Journal layout and hours (Ordinary, Overtime 1.5x, Overtime 2.0x, Gross, Net)
  * 35: Wage envelopes coin denotation (Banknote and coin denomination breakdown for cash wages)
  * 36: Posting Salaries Journal to General Ledger (Monthly debit and credit posting schedule)
  * 37: Creditors for Salaries liability (Recognizing current liability for unpaid net salaries)
  * 38: CPJ payment of net salaries via EFT (Bank credit and Creditors for Salaries debit)
  * 39: CPJ cashing wage cheque (Cheque drawn to cash for physical wage envelope distribution)
  * 40: Unclaimed wages accounting (Redepositing cash in Bank and recording Unclaimed Wages liability)
- 41 to 50: General Ledger Postings, Financial Statements & Internal Control
  * 41: General Ledger Salaries expense account (Debited with TOTAL Gross Salaries, not net)
  * 42: General Ledger contributions expense accounts (Separate nominal debit accounts)
  * 43: General Ledger benefit funds creditors (Current liabilities for SARS, Pension, Medical)
  * 44: CPJ settling benefit funds and SARS (Clearing liabilities with monthly EFT payments)
  * 45: Accounting equation for Salaries Journal (Assets = 0, OE = -Gross -Contrib, L = +Net +Ded +Contrib)
  * 46: Accounting equation for CPJ salary payment (Assets = -Bank, OE = 0, Liabilities = -Net)
  * 47: Financial Statement disclosure of staff costs (Note 1 Operating Expenses / Staff Costs)
  * 48: Internal control over payroll segregation (HR appointment vs timekeeping vs payroll vs payment)
  * 49: Preventing ghost workers and fraud (Biometrics, physical payout verification, supervisory sign-offs)
  * 50: Comprehensive Salaries and Wages master problem (End-to-end multi-employee journal and ledger)
"""

from __future__ import annotations
import random
from typing import Any, Dict, List

from .salaries_wages_common import (
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    JOB_TITLES,
    QItem,
    T,
    pick,
    finish,
    rand_fmt,
    build_salary_breakdown_waterfall_svg,
    build_payroll_journal_columns_svg,
    build_statutory_vs_voluntary_svg,
    build_payroll_accounting_equation_svg,
)


# ============================================================================
# ARCHETYPES 26–30: VOLUNTARY DEDUCTIONS & NET REMUNERATION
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


def archetype_26_trade_union_dues(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    union_fee = r.choice([120, 150, 180, 200])
    union_name = r.choice(["SACCAWU", "NUMSA", "FEDUSA", "FAWU"])
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"{emp} signs a stop-order authorization requesting {biz} to deduct {rand_fmt(union_fee)} monthly "
        f"for membership subscriptions to {union_name} (a registered trade union).\n\n"
        f"How is this deduction classified, and what is the employer's obligation?"
    )
    correct = (
        f"It is a voluntary stop-order deduction; the employer must deduct {rand_fmt(union_fee)} from {emp}'s salary "
        f"and remit it to {union_name} as a Creditor for Trade Union Dues at month-end."
    )
    distractors = [
        f"It is a statutory tax paid directly to SARS alongside PAYE and UIF.",
        f"It is an employer operating expense added to {biz}'s trading cost without reducing {emp}'s net pay.",
        f"It is an illegal deduction under South African labor law that must be immediately refunded to the bank.",
    ]
    expl = (
        f"Trade union subscriptions are voluntary stop-order deductions authorized in writing by the employee. "
        f"The business deducts {rand_fmt(union_fee)} from the employee's salary and credits Creditors for Trade Union Dues until remitted."
    )
    hint = "Trade union dues are voluntary stop-order deductions remitted to the union."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 26, "26_trade_union_dues_stop_order", item, "mcq", ["trade_union_dues"])


def archetype_27_group_life_insurance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    premium = r.choice([250, 300, 350, 400])
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"At {biz}, permanent employees participate in a Group Life Assurance Scheme. "
        f"{emp} has a monthly policy premium of {rand_fmt(premium)} deducted from salary.\n\n"
        f"Which accounts are affected when this group life insurance deduction is recorded in the Salaries Journal?"
    )
    correct = (
        f"It reduces the employee's net take-home salary and creates a current liability credited to "
        f"Creditors for Group Life Assurance ({rand_fmt(premium)})."
    )
    distractors = [
        f"It increases the enterprise's Trading Stock asset by {rand_fmt(premium)}.",
        f"It is debited directly to the owner's personal Capital account.",
        f"It is paid in cash directly out of the daily sales till drawer on the first day of each week.",
    ]
    expl = (
        "Group life insurance is an authorized voluntary deduction. It reduces the net salary paid to the employee and "
        "creates a current liability owed to the insurance company until cleared by an EFT payment."
    )
    hint = "Voluntary deductions reduce net pay and create a current liability owed to the service provider."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 27, "27_group_life_insurance_deduction", item, "mcq", ["group_life_insurance"])


def archetype_28_staff_social_club(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    num_staff = r.randint(8, 15)
    fee_per_person = r.choice([50, 80, 100])
    total_social = num_staff * fee_per_person
    diag = build_statutory_vs_voluntary_svg(r)

    q_text = (
        f"At {biz}, {num_staff} staff members agree to contribute {rand_fmt(fee_per_person)} per month towards "
        f"the Staff Social and Tea Club (total monthly deductions: {rand_fmt(total_social)}).\n\n"
        f"How is the Staff Social Club recorded in the accounting records?"
    )
    correct = (
        f"As a voluntary deduction column in the Salaries Journal; credited to Staff Social Club (Current Liability: {rand_fmt(total_social)}) "
        f"until disbursed for staff refreshments and social events."
    )
    distractors = [
        f"As a compulsory statutory tax paid to the South African Revenue Service.",
        f"As an addition to the enterprise's Gross Sales Revenue on the Income Statement.",
        f"As a long-term non-current liability repayable over twenty years.",
    ]
    expl = (
        f"Staff club subscriptions ({rand_fmt(total_social)}) are voluntary deductions. The employer holds the deducted funds "
        f"in trust (Creditors for Staff Social Club - Current Liability) until spent on behalf of employees."
    )
    hint = "Staff club subscriptions are voluntary deductions held as a current liability until disbursed."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 28, "28_staff_social_club_deductions", item, "mcq", ["social_club_deductions"])


def archetype_29_garnishee_order(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    order_amt = r.choice([800, 1200, 1500, 2000])
    diag = build_salary_breakdown_waterfall_svg(r, 18000, 2500, 180, 1350, 1200, 18000 - 5230 - order_amt, 2400)

    q_text = (
        f"{biz} receives a certified Emolument Attachment Order (Garnishee Order) issued by a Magistrate's Court, "
        f"ordering the employer to deduct {rand_fmt(order_amt)} monthly from {emp}'s salary to settle an unpaid external debt.\n\n"
        f"What is the employer's legal and accounting obligation regarding this court order?"
    )
    correct = (
        f"The employer is legally obligated to execute the deduction ({rand_fmt(order_amt)}) from {emp}'s salary and "
        f"remit the funds to the designated debt recovery attorney; the employee cannot cancel this deduction unilaterally."
    )
    distractors = [
        f"The employer can ignore the court order if {emp} requests that the money be paid as normal salary.",
        f"The employer must pay the {rand_fmt(order_amt)} out of personal business profits without deducting it from {emp}.",
        f"The employer must fire {emp} immediately to avoid having to process court paperwork.",
    ]
    expl = (
        "An Emolument Attachment Order is a legally binding court instruction. The employer must deduct the specified "
        "amount from the employee's remuneration and pay it over to the court-appointed creditor until the debt is settled."
    )
    hint = "An Emolument Attachment Order is a court-ordered deduction that the employer is legally bound to execute."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 29, "29_garnishee_emolument_attachment_order", item, "mcq", ["garnishee_order"])


def archetype_30_net_salary_formula(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp = pick(r, EMPLOYEE_NAMES)
    gross_sal = r.choice([24000, 28000, 32000])
    paye = int(gross_sal * 0.18)
    uif = int(gross_sal * 0.01)
    pension = int(gross_sal * 0.075)
    medical = 1800
    union = 150

    total_ded = paye + uif + pension + medical + union
    net_sal = gross_sal - total_ded
    diag = build_salary_breakdown_waterfall_svg(r, gross_sal, paye, uif, pension, medical, net_sal, int(gross_sal * 0.12))

    q_text = (
        f"At {biz}, employee {emp}'s monthly remuneration details are as follows:\n"
        f"- Gross Basic Salary: {rand_fmt(gross_sal)}\n"
        f"- PAYE income tax: {rand_fmt(paye)}\n"
        f"- UIF deduction: {rand_fmt(uif)}\n"
        f"- Pension fund: {rand_fmt(pension)}\n"
        f"- Medical aid: {rand_fmt(medical)}\n"
        f"- Trade union dues: {rand_fmt(union)}\n\n"
        f"What is {emp}'s Net Take-Home Salary for the month?"
    )
    correct = rand_fmt(net_sal)
    distractors = [
        rand_fmt(gross_sal),
        rand_fmt(total_ded),
        rand_fmt(net_sal - 1000),
    ]
    expl = (
        f"Total Deductions = {rand_fmt(paye)} + {rand_fmt(uif)} + {rand_fmt(pension)} + {rand_fmt(medical)} + {rand_fmt(union)} "
        f"= {rand_fmt(total_ded)}.\n"
        f"Net Salary = Gross Salary ({rand_fmt(gross_sal)}) - Total Deductions ({rand_fmt(total_ded)}) = {rand_fmt(net_sal)}."
    )
    hint = "Subtract the sum of all individual statutory and voluntary deductions from the gross salary."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 30, "30_net_salary_calculation_formula", item, "mcq", ["net_salary_calculation"])


# ============================================================================
# ARCHETYPES 31–40: SALARIES & WAGES JOURNAL STRUCTURE
# ============================================================================

def archetype_31_salaries_journal_layout(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"In the accounting department at {biz}, the bookkeeper prepares the monthly Salaries Journal.\n\n"
        f"Which columns constitute the standard employee remuneration and deduction section of a Salaries Journal?"
    )
    correct = (
        "Gross Salary, PAYE (Income Tax), UIF (1%), Pension Fund, Medical Aid, Sundry Deductions, Total Deductions, and Net Salary."
    )
    distractors = [
        "Cash Sales, Cost of Sales, Debtors Control, Discount Allowed, and Bank Deposit Slip.",
        "Trading Stock, Equipment, Vehicles, Land and Buildings, and Accumulated Depreciation.",
        "Cheque Counterfoil, Cash Float, Petty Cash Voucher, and Bank Statement Balance.",
    ]
    expl = (
        "The standard Salaries Journal layout tracks: Employee Name, Gross Salary, individual statutory and voluntary deductions "
        "(PAYE, UIF, Pension, Medical Aid, etc.), Total Deductions column, and the resulting Net Salary column."
    )
    hint = "Look for the sequence: Gross Salary -> Individual Deductions -> Total Deductions -> Net Salary."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 31, "31_salaries_journal_multicolumn_layout", item, "mcq", ["salaries_journal_layout"])


def archetype_32_salaries_journal_contributions(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"In addition to employee deductions, the Salaries Journal at {biz} contains an Employer Contributions section.\n\n"
        f"Which columns typically appear in the Employer Contributions section of the Salaries Journal?"
    )
    correct = (
        "Pension Fund Contribution, Medical Aid Contribution, UIF Contribution (1%), Skills Development Levy (SDL 1%), and Total Contributions."
    )
    distractors = [
        "Sales Revenue, Cost of Sales, Gross Margin %, and Mark-down Discounts.",
        "Drawings of Merchandise, Capital Injections, and Personal Mortgage Repayments.",
        "Debtors Journal Credit Sales and Creditors Journal Equipment Purchases.",
    ]
    expl = (
        "The Employer Contributions section records additional business costs incurred on behalf of staff: Pension Contribution, "
        "Medical Aid Subsidy, matching UIF (1%), SDL (1%), and Total Employer Contributions."
    )
    hint = "Employer contributions include business subsidies for Pension, Medical, UIF (1%), and SDL."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 32, "32_salaries_journal_employer_contributions", item, "mcq", ["employer_contributions_columns"])


def archetype_33_salaries_journal_cross_balancing(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gross_tot = r.randint(120, 200) * 1000
    ded_tot = int(gross_tot * 0.32)
    net_tot = gross_tot - ded_tot
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"At month-end, the Salaries Journal of {biz} reflects total columns of:\n"
        f"- Gross Salaries: {rand_fmt(gross_tot)}\n"
        f"- Total Deductions: {rand_fmt(ded_tot)}\n"
        f"- Net Salaries: {rand_fmt(net_tot)}\n\n"
        f"Which fundamental mathematical cross-balancing check must prove true before posting to the General Ledger?"
    )
    correct = f"Gross Salaries ({rand_fmt(gross_tot)}) = Total Deductions ({rand_fmt(ded_tot)}) + Net Salaries ({rand_fmt(net_tot)})."
    distractors = [
        f"Gross Salaries ({rand_fmt(gross_tot)}) = Total Deductions ({rand_fmt(ded_tot)}) - Net Salaries ({rand_fmt(net_tot)}).",
        f"Net Salaries ({rand_fmt(net_tot)}) = Gross Salaries ({rand_fmt(gross_tot)}) + Total Deductions ({rand_fmt(ded_tot)}).",
        f"Total Deductions ({rand_fmt(ded_tot)}) = Gross Salaries ({rand_fmt(gross_tot)}) * Net Salaries ({rand_fmt(net_tot)}).",
    ]
    expl = (
        f"Cross-balancing (cross-footing) verifies that the horizontal and vertical totals agree: "
        f"Total Gross Salaries ({rand_fmt(gross_tot)}) must exactly equal Total Deductions ({rand_fmt(ded_tot)}) "
        f"plus Net Salaries ({rand_fmt(net_tot)})."
    )
    hint = "Gross Salary must equal the sum of Total Deductions and Net Salaries."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 33, "33_salaries_journal_cross_balancing", item, "mcq", ["salaries_journal_cross_balance"])


def archetype_34_wages_journal_layout_hours(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"In the Wages Journal of {biz}, weekly worker earnings are calculated from clock cards.\n\n"
        f"Which columns capture the employee's time and basic wage breakdown?"
    )
    correct = (
        "Normal / Ordinary Hours (up to 40 hrs), Overtime Hours (1.5x), Sunday/Holiday Hours (2.0x), "
        "Basic Wage, Overtime Pay, and Gross Wage."
    )
    distractors = [
        "Fixed Asset Tag Number, Annual Depreciation Rate, and Accumulated Depreciation.",
        "Debtors Account Number, Credit Limit, and 30-Day Age Analysis.",
        "Deposit Slip Number, Analysis of Receipts, and Bank Statement Balance.",
    ]
    expl = (
        "The Wages Journal tracks time: Ordinary Hours, Weekday Overtime (1.5x), Sunday/Holiday Overtime (2.0x), "
        "and calculates Basic Wage + Overtime = Gross Wage prior to deductions."
    )
    hint = "The Wages Journal contains ordinary hours, overtime hours at 1.5x and 2.0x, and gross wages."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 34, "34_wages_journal_layout_and_hours", item, "mcq", ["wages_journal_hours"])


def archetype_35_wage_envelopes_coin_denotation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_wages_total = r.randint(15, 30) * 1000
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"{biz} pays factory workers their weekly wages in cash using sealed pay envelopes.\n\n"
        f"Why must the paymaster compile a detailed 'Coin and Banknote Denotation Analysis' before cashing the wage cheque at the bank?"
    )
    correct = (
        "To request the exact combination of banknotes (R200, R100, R50, R20, R10) and coins (R5, R2, R1) needed "
        "to fill each worker's pay envelope with the precise Rand and cent amount without shortage or surplus."
    )
    distractors = [
        "To inspect whether banknotes deposited by customers were printed in foreign currencies.",
        "To legally convert the enterprise from a sole proprietorship into a registered commercial bank.",
        "To allow the bank teller to keep all 50-cent and 20-cent coins as personal bank tips.",
    ]
    expl = (
        "A coin and banknote denotation analysis specifies the exact quantity of each note and coin required to pack "
        "each pay envelope accurately, ensuring every worker receives their exact net wage."
    )
    hint = "Denotation analysis determines the exact quantities of each note and coin denomination required."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 35, "35_wage_envelopes_coin_denotation", item, "mcq", ["wage_envelopes_denotation"])


def archetype_36_posting_salaries_general_ledger(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"At month-end, the totals of the Salaries Journal at {biz} are posted to the General Ledger.\n\n"
        f"What is the double-entry rule for posting the Gross Salaries total column?"
    )
    correct = (
        "Debit Salaries Account (Nominal Accounts Section: Operating Expense) with the TOTAL Gross Salaries."
    )
    distractors = [
        "Credit Salaries Account with Net Salaries and Debit Bank with Gross Salaries.",
        "Debit Capital with Net Salaries and Credit Trading Stock with Gross Salaries.",
        "Debit Creditors for Salaries with Gross Salaries and Credit Debtors Control.",
    ]
    expl = (
        "The Salaries Account represents the total employment cost incurred by the business for staff services. "
        "It is an operating expense and is always debited with TOTAL Gross Salaries (not the net take-home amount)."
    )
    hint = "Salaries is an expense account and must be debited with the full Gross Salaries total."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 36, "36_posting_salaries_journal_to_general_ledger", item, "mcq", ["posting_salaries_to_gl"])


def archetype_37_creditors_for_salaries_liability(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_sal_total = r.randint(60, 100) * 1000
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"When posting the Salaries Journal of {biz} at month-end (25th of the month), the Net Salaries column "
        f"totals {rand_fmt(net_sal_total)}.\n\n"
        f"Which account is credited in the Balance Sheet Accounts section, and what is its classification?"
    )
    correct = (
        f"Credit Creditors for Salaries (Current Liability) {rand_fmt(net_sal_total)}."
    )
    distractors = [
        f"Debit Bank (Current Asset) {rand_fmt(net_sal_total)}.",
        f"Credit Capital (Owner's Equity) {rand_fmt(net_sal_total)}.",
        f"Debit Trading Stock (Current Asset) {rand_fmt(net_sal_total)}.",
    ]
    expl = (
        f"Creditors for Salaries is a current liability account representing the enterprise's obligation to pay net salaries "
        f"({rand_fmt(net_sal_total)}) to employees. It is credited from the Salaries Journal and cleared when payments are made."
    )
    hint = "Creditors for Salaries is a Current Liability credited with the Net Salaries total."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 37, "37_creditors_for_salaries_liability", item, "mcq", ["creditors_for_salaries"])


def archetype_38_cpj_payment_net_salaries_eft(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_sal_total = r.randint(75, 120) * 1000
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"On salary payout day, {biz} processes an electronic funds transfer (EFT) batch from its commercial bank account "
        f"to pay net salaries totaling {rand_fmt(net_sal_total)} to employees.\n\n"
        f"How is this payment recorded in the Cash Payments Journal (CPJ) and posted to the General Ledger?"
    )
    correct = (
        f"Recorded in the CPJ: Bank is credited (outflow) {rand_fmt(net_sal_total)}, and Creditors for Salaries is "
        f"debited {rand_fmt(net_sal_total)}, clearing the liability."
    )
    distractors = [
        f"Recorded in the CPJ: Salaries Expense is debited {rand_fmt(net_sal_total)} and Trading Stock is credited.",
        f"Recorded in the CRJ: Bank is debited {rand_fmt(net_sal_total)} and Capital is credited.",
        f"Recorded in the Debtors Journal: Debtors Control is debited {rand_fmt(net_sal_total)}.",
    ]
    expl = (
        f"The CPJ records the bank outflow: Bank is credited ({rand_fmt(net_sal_total)}), and Creditors for Salaries is "
        f"debited ({rand_fmt(net_sal_total)}), reducing the liability to zero."
    )
    hint = "CPJ payment debits Creditors for Salaries (clearing liability) and credits Bank (cash outflow)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 38, "38_cpj_payment_of_net_salaries_eft", item, "mcq", ["cpj_net_salaries_payment"])


def archetype_39_cpj_cashing_wage_cheque(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    wage_tot = r.randint(18, 35) * 1000
    cheque_no = r.randint(101, 199)
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"On Friday morning, {biz} issues Cheque No. {cheque_no} drawn to 'Cash' for {rand_fmt(wage_tot)} to pay weekly wages.\n\n"
        f"How is this transaction entered in the Cash Payments Journal (CPJ)?"
    )
    correct = (
        f"Enter Cheque No. {cheque_no} with payee 'Cash' in the CPJ, enter {rand_fmt(wage_tot)} in the Bank column, "
        f"and enter {rand_fmt(wage_tot)} in the Wages column (or Creditors for Wages column)."
    )
    distractors = [
        f"Enter {rand_fmt(wage_tot)} in the Cash Receipts Journal under Fee Income.",
        f"Debit Drawings and Credit Debtors Control for {rand_fmt(wage_tot)}.",
        f"Record {rand_fmt(wage_tot)} in the Creditors Allowances Journal under returns.",
    ]
    expl = (
        f"Cashing a wage cheque is a CPJ payment. The cheque is made out to 'Cash', recorded in the Bank column "
        f"({rand_fmt(wage_tot)}) and debited to Wages / Creditors for Wages."
    )
    hint = "CPJ records the cheque drawn to cash, crediting Bank and debiting Wages / Creditors for Wages."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 39, "39_cpj_cashing_wage_cheque", item, "mcq", ["cpj_cashing_wage_cheque"])


def archetype_40_unclaimed_wages(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    worker = pick(r, EMPLOYEE_NAMES)
    unclaimed_amt = r.choice([1200, 1500, 1800, 2200])
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"At {biz}, factory worker {worker} was absent on Friday when cash wages were handed out. "
        f"{worker}'s wage packet of {rand_fmt(unclaimed_amt)} remains uncollected after trading closes.\n\n"
        f"What internal control and accounting procedure must the paymaster execute on Monday morning?"
    )
    correct = (
        f"Redeposit the {rand_fmt(unclaimed_amt)} into the commercial bank account (CRJ: Bank Dr), and open an "
        f"'Unclaimed Wages' liability account (Credit) until {worker} returns to claim the money."
    )
    distractors = [
        f"Allow fellow factory workers to divide {rand_fmt(unclaimed_amt)} among themselves as a cash bonus.",
        f"Leave the uncollected cash envelope lying on top of the factory workbench over the weekend.",
        f"Record the {rand_fmt(unclaimed_amt)} as personal Drawings taken by the business owner.",
    ]
    expl = (
        f"Unclaimed cash wages must never be left in unsecured drawers. The cash is redeposited into Bank (CRJ) "
        f"and credited to Unclaimed Wages (Current Liability) until claimed by the employee with verified ID."
    )
    hint = "Redeposit unclaimed cash into the bank and credit Unclaimed Wages (Current Liability)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 40, "40_unclaimed_wages_accounting", item, "mcq", ["unclaimed_wages"])


# ============================================================================
# ARCHETYPES 41–50: GL POSTINGS, STATEMENTS & INTERNAL CONTROL
# ============================================================================

def archetype_41_gl_salaries_expense(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gross_tot = r.randint(150, 250) * 1000
    net_tot = int(gross_tot * 0.68)
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"The monthly Salaries Journal of {biz} shows Total Gross Salaries of {rand_fmt(gross_tot)} and Total Net Salaries "
        f"of {rand_fmt(net_tot)}.\n\n"
        f"An inexperienced accounting intern suggests posting {rand_fmt(net_tot)} to the Salaries Account in the General Ledger. "
        f"Why is this incorrect?"
    )
    correct = (
        f"The Salaries Account must be debited with the FULL Gross Salaries ({rand_fmt(gross_tot)}) because deductions "
        f"(PAYE, UIF, Pension, Medical Aid) are payments made from employee earnings, representing total salary expense."
    )
    distractors = [
        f"The Salaries Account should only ever be debited with R0 until the business owner retires.",
        f"Posting the net amount is correct; gross salaries are only recorded in external marketing brochures.",
        f"The Salaries Account is an asset account that must be credited with {rand_fmt(gross_tot)}.",
    ]
    expl = (
        f"The true cost of salaries to the business is the Gross Salary ({rand_fmt(gross_tot)}). Deductions are merely portions "
        f"of the employee's salary redirected to third parties (SARS, pension, medical aid) on the employee's behalf."
    )
    hint = "The Salaries expense account is always debited with the full Gross Salaries total, not the net pay."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 41, "41_general_ledger_salaries_expense_account", item, "mcq", ["gl_salaries_gross"])


def archetype_42_gl_contributions_expense(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    pension_contrib = r.randint(12, 18) * 1000
    medical_contrib = r.randint(8, 14) * 1000
    uif_contrib = r.randint(1200, 1800)
    sdl_contrib = r.randint(1400, 2000)
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"At month-end, {biz} posts employer contributions from the Salaries Journal to the General Ledger:\n"
        f"- Pension Contribution: {rand_fmt(pension_contrib)}\n"
        f"- Medical Aid Contribution: {rand_fmt(medical_contrib)}\n"
        f"- UIF Contribution: {rand_fmt(uif_contrib)}\n"
        f"- Skills Development Levy (SDL): {rand_fmt(sdl_contrib)}\n\n"
        f"In which section of the General Ledger are these four contribution accounts maintained, and what is their normal balance?"
    )
    correct = (
        "Nominal Accounts Section (Operating Expenses); all four accounts carry normal DEBIT balances."
    )
    distractors = [
        "Balance Sheet Accounts Section (Non-Current Assets); carrying normal CREDIT balances.",
        "Capital Section (Owner's Equity); carrying normal CREDIT balances.",
        "Trade Debtors Section; carrying zero balances.",
    ]
    expl = (
        "Employer contributions are operating expenses incurred by the business in employing staff. They belong in the "
        "Nominal Accounts Section and are debited (increasing operating expenses)."
    )
    hint = "Employer contributions are operating expenses in the Nominal Accounts section with debit balances."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 42, "42_general_ledger_contributions_expense_accounts", item, "mcq", ["gl_contributions_nominal"])


def archetype_43_gl_benefit_funds_creditors(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"When posting deduction and contribution columns from the Salaries Journal of {biz}, "
        f"which accounts are credited in the Balance Sheet Accounts section?"
    )
    correct = (
        "Creditors for SARS (PAYE/UIF/SDL), Pension Fund, Medical Aid, and Trade Unions (Current Liabilities)."
    )
    distractors = [
        "Trading Stock, Debtors Control, Petty Cash, and Bank (Current Assets).",
        "Vehicle Depreciation, Stationery Expense, and Water and Electricity (Nominal Accounts).",
        "Drawings, Capital, and Mortgage Loan (Owner's Equity).",
    ]
    expl = (
        "Amounts deducted from employees and matching employer contributions represent funds owed to external entities. "
        "They are credited to Current Liability accounts (SARS, Pension Fund, Medical Aid, etc.) until paid."
    )
    hint = "Third-party deduction and contribution accounts are Current Liabilities in the Balance Sheet section."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 43, "43_general_ledger_benefit_funds_creditors", item, "mcq", ["gl_benefit_creditors"])


def archetype_44_cpj_settling_benefit_funds(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    sars_amt = r.randint(25, 45) * 1000
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"On 7 October, {biz} issues an EFT payment of {rand_fmt(sars_amt)} to the South African Revenue Service (SARS) "
        f"for September PAYE, UIF, and SDL.\n\n"
        f"What General Ledger double-entry records this settlement from the Cash Payments Journal (CPJ)?"
    )
    correct = (
        f"Debit SARS Creditor {rand_fmt(sars_amt)} (reducing the liability) and Credit Bank {rand_fmt(sars_amt)} (asset outflow)."
    )
    distractors = [
        f"Debit Salaries Expense {rand_fmt(sars_amt)} and Credit Debtors Control {rand_fmt(sars_amt)}.",
        f"Debit Bank {rand_fmt(sars_amt)} and Credit Capital {rand_fmt(sars_amt)}.",
        f"Debit Trading Stock {rand_fmt(sars_amt)} and Credit Creditors Control {rand_fmt(sars_amt)}.",
    ]
    expl = (
        f"Paying SARS clears the existing liability: Debit SARS Creditor ({rand_fmt(sars_amt)}) and "
        f"Credit Bank ({rand_fmt(sars_amt)}) reflecting the cash outflow via EFT."
    )
    hint = "Payment clears the liability (Debit SARS Creditor) and reduces cash (Credit Bank)."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 44, "44_cpj_settling_benefit_funds_and_sars", item, "mcq", ["cpj_settling_benefit_funds"])


def archetype_45_accounting_equation_salaries_journal(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    gross = r.randint(80, 120) * 1000
    contrib = int(gross * 0.15)
    net = int(gross * 0.68)
    ded = gross - net
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"When recording the monthly Salaries Journal at {biz} prior to actual payment:\n"
        f"- Gross Salaries: {rand_fmt(gross)}\n"
        f"- Employer Contributions: {rand_fmt(contrib)}\n"
        f"- Net Salaries: {rand_fmt(net)}\n"
        f"- Total Deductions: {rand_fmt(ded)}\n\n"
        f"What is the net impact on the Accounting Equation (Assets = Owner's Equity + Liabilities)?"
    )
    correct = (
        f"Assets: 0  |  "
        f"Owner's Equity: -{rand_fmt(gross + contrib)} (Expenses)  |  "
        f"Liabilities: +{rand_fmt(gross + contrib)} (+{rand_fmt(net)} Net Salaries + {rand_fmt(ded)} Deductions + {rand_fmt(contrib)} Contributions)."
    )
    distractors = [
        f"Assets: -{rand_fmt(net)}  |  Owner's Equity: 0  |  Liabilities: -{rand_fmt(net)}.",
        f"Assets: +{rand_fmt(gross)}  |  Owner's Equity: +{rand_fmt(gross)}  |  Liabilities: 0.",
        f"Assets: 0  |  Owner's Equity: 0  |  Liabilities: 0.",
    ]
    expl = (
        f"In the Salaries Journal phase (accrual before cash moves): Assets are unchanged (0); Owner's Equity decreases "
        f"by total employment expenses ({rand_fmt(gross + contrib)}); Liabilities increase by the identical amount "
        f"({rand_fmt(gross + contrib)}) across Net Salaries, Deductions, and Contributions creditors."
    )
    hint = "Salaries Journal accrues expenses (reducing OE) and creates liabilities (increasing L); Assets are 0."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 45, "45_accounting_equation_salaries_journal", item, "mcq", ["accounting_equation_sj"])


def archetype_46_accounting_equation_cpj_payment(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    net_sal = r.randint(50, 90) * 1000
    diag = build_payroll_accounting_equation_svg(r)

    q_text = (
        f"When {biz} processes the CPJ EFT payment of {rand_fmt(net_sal)} paying net salaries to employees:\n\n"
        f"What is the exact impact on the Accounting Equation (Assets = Owner's Equity + Liabilities)?"
    )
    correct = (
        f"Assets: -{rand_fmt(net_sal)} (Bank decreases)  |  "
        f"Owner's Equity: 0 (No effect)  |  "
        f"Liabilities: -{rand_fmt(net_sal)} (Creditors for Salaries decreases)."
    )
    distractors = [
        f"Assets: 0  |  Owner's Equity: -{rand_fmt(net_sal)}  |  Liabilities: -{rand_fmt(net_sal)}.",
        f"Assets: -{rand_fmt(net_sal)}  |  Owner's Equity: -{rand_fmt(net_sal)}  |  Liabilities: 0.",
        f"Assets: +{rand_fmt(net_sal)}  |  Owner's Equity: 0  |  Liabilities: +{rand_fmt(net_sal)}.",
    ]
    expl = (
        f"Paying net salaries settles an existing liability: Bank asset decreases (-{rand_fmt(net_sal)}), "
        f"Owner's Equity is unaffected (0, since the expense was already recognized in the Salaries Journal), "
        f"and Liabilities decrease (-{rand_fmt(net_sal)})."
    )
    hint = "CPJ payment reduces Bank (Asset -) and reduces Creditors for Salaries (Liability -); OE is 0."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 46, "46_accounting_equation_cpj_salary_payment", item, "mcq", ["accounting_equation_cpj_salary"])


def archetype_47_financial_statement_disclosure(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_salary_breakdown_waterfall_svg(r, 300000, 54000, 3000, 22500, 20000, 200500, 45000)

    q_text = (
        f"At financial year-end, {biz} prepares its Income Statement (Statement of Comprehensive Income).\n\n"
        f"Under which section and financial note are Salaries, Wages, and Employer Contributions disclosed?"
    )
    correct = (
        "Under Operating Expenses in the Income Statement, with itemized disclosure in Note 1 (Staff Costs / Remuneration Expenses)."
    )
    distractors = [
        "Under Non-Current Assets as part of Property, Plant, and Equipment.",
        "Under Financing Activities in the Cash Flow Statement as long-term debt repayments.",
        "Under Cost of Sales as direct manufacturing materials consumed.",
    ]
    expl = (
        "Staff salaries, wages, and all employer contributions (pension, medical, UIF, SDL) are classified as "
        "Operating Expenses in the Income Statement and detailed in the notes to the financial statements."
    )
    hint = "Salaries and wages are operating expenses disclosed under Staff Costs in the Income Statement notes."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 47, "47_financial_statement_disclosure_staff_costs", item, "mcq", ["financial_statement_disclosure_salaries"])


def archetype_48_payroll_internal_control_segregation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"{biz} employs 40 staff members across retail, warehouse, and administration departments.\n\n"
        f"Which segregation of duties protocol is essential to maintain sound internal control over payroll?"
    )
    correct = (
        "HR authorizes appointments and wage rates; supervisors verify timekeeping/clock cards; the payroll clerk "
        "compiles the journal; and independent senior management authorizes the final bank EFT batch."
    )
    distractors = [
        "A single junior clerk is given sole authority to hire employees, approve overtime, write pay cheques, and cash them.",
        "Employees are permitted to record their own overtime hours on scrap paper without supervisor signatures.",
        "Bank EFT password tokens are shared among all warehouse assistants to speed up payout processing.",
    ]
    expl = (
        "Payroll internal control requires dividing duties across 4 distinct stages: 1. HR authorizes rates/hiring, "
        "2. Supervisors verify hours/attendance, 3. Payroll clerk calculates journals, and 4. Senior management authorizes bank payouts."
    )
    hint = "Segregation separates appointment authorization, timekeeping verification, journal preparation, and payout authorization."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 48, "48_internal_control_payroll_segregation", item, "mcq", ["payroll_segregation_controls"])


def archetype_49_ghost_workers_prevention(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_payroll_journal_columns_svg(r)

    q_text = (
        f"In payroll auditing, a 'ghost worker' is a fictitious person placed on the payroll (or an employee who resigned "
        f"whose name was never removed), allowing a dishonest clerk to pocket the wages.\n\n"
        f"Which internal control procedure is most effective in detecting and preventing ghost workers?"
    )
    correct = (
        "Conduct periodic surprise physical payroll distributions where employees must present original South African ID documents "
        "in person to receive their pay or bank account confirmation, cross-checked against biometric attendance records."
    )
    distractors = [
        "Eliminate identity verification and allow any supervisor to collect cash wage envelopes for absent workers.",
        "Transfer all wage administration to an untraceable offshore company.",
        "Increase overtime rates by 100% to encourage employees to report ghost workers voluntarily.",
    ]
    expl = (
        "Preventing ghost workers requires physical verification audits: requiring workers to produce valid national IDs "
        "in person, utilizing biometric fingerprint/facial clocking, and reconciling HR personnel files against the active payroll."
    )
    hint = "Physical in-person identification audits and biometric timekeeping detect fictitious or departed workers."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 49, "49_preventing_ghost_workers_and_fraud", item, "mcq", ["ghost_workers_prevention"])


def archetype_50_master_salaries_wages_problem(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    emp1 = pick(r, EMPLOYEE_NAMES)
    emp2 = pick(r, [e for e in EMPLOYEE_NAMES if e != emp1])

    sal1 = 20000
    sal2 = 30000
    tot_gross = sal1 + sal2

    tot_paye = int(tot_gross * 0.18)
    tot_uif = int(tot_gross * 0.01)
    tot_pension = int(tot_gross * 0.075)
    tot_medical = 3600
    tot_ded = tot_paye + tot_uif + tot_pension + tot_medical
    tot_net = tot_gross - tot_ded
    tot_empr_contrib = int(tot_gross * 0.12)
    diag = build_salary_breakdown_waterfall_svg(r, tot_gross, tot_paye, tot_uif, tot_pension, tot_medical, tot_net, tot_empr_contrib)

    q_text = (
        f"The monthly Salaries Journal of {biz} covering two employees ({emp1} and {emp2}) shows:\n"
        f"- Total Gross Salaries: {rand_fmt(tot_gross)}\n"
        f"- PAYE deductions: {rand_fmt(tot_paye)}\n"
        f"- UIF deductions: {rand_fmt(tot_uif)}\n"
        f"- Pension Fund deductions: {rand_fmt(tot_pension)}\n"
        f"- Medical Aid deductions: {rand_fmt(tot_medical)}\n"
        f"- Total Employer Contributions: {rand_fmt(tot_empr_contrib)}\n\n"
        f"What is the total amount that will be credited to Creditors for Salaries (Net Salaries to be paid via EFT)?"
    )
    correct = rand_fmt(tot_net)
    distractors = [
        rand_fmt(tot_gross),
        rand_fmt(tot_ded),
        rand_fmt(tot_gross + tot_empr_contrib),
    ]
    expl = (
        f"Total Deductions = {rand_fmt(tot_paye)} + {rand_fmt(tot_uif)} + {rand_fmt(tot_pension)} + {rand_fmt(tot_medical)} "
        f"= {rand_fmt(tot_ded)}.\n"
        f"Creditors for Salaries (Net Salaries) = Total Gross Salaries ({rand_fmt(tot_gross)}) - Total Deductions ({rand_fmt(tot_ded)}) "
        f"= {rand_fmt(tot_net)}."
    )
    hint = "Subtract the total deductions from total gross salaries to find the Net Salaries liability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=_mask_svg_target_value(diag, locals().get("correct") or locals().get("ans") or locals().get("answer")))
    return finish(seed, 50, "50_comprehensive_salaries_wages_master_problem", item, "mcq", ["master_salaries_wages"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 26–50
# ============================================================================

BUILDERS_26_50: Dict[str, Any] = {
    "26_trade_union_dues_stop_order": archetype_26_trade_union_dues,
    "27_group_life_insurance_deduction": archetype_27_group_life_insurance,
    "28_staff_social_club_deductions": archetype_28_staff_social_club,
    "29_garnishee_emolument_attachment_order": archetype_29_garnishee_order,
    "30_net_salary_calculation_formula": archetype_30_net_salary_formula,
    "31_salaries_journal_multicolumn_layout": archetype_31_salaries_journal_layout,
    "32_salaries_journal_employer_contributions": archetype_32_salaries_journal_contributions,
    "33_salaries_journal_cross_balancing": archetype_33_salaries_journal_cross_balancing,
    "34_wages_journal_layout_and_hours": archetype_34_wages_journal_layout_hours,
    "35_wage_envelopes_coin_denotation": archetype_35_wage_envelopes_coin_denotation,
    "36_posting_salaries_journal_to_general_ledger": archetype_36_posting_salaries_general_ledger,
    "37_creditors_for_salaries_liability": archetype_37_creditors_for_salaries_liability,
    "38_cpj_payment_of_net_salaries_eft": archetype_38_cpj_payment_net_salaries_eft,
    "39_cpj_cashing_wage_cheque": archetype_39_cpj_cashing_wage_cheque,
    "40_unclaimed_wages_accounting": archetype_40_unclaimed_wages,
    "41_general_ledger_salaries_expense_account": archetype_41_gl_salaries_expense,
    "42_general_ledger_contributions_expense_accounts": archetype_42_gl_contributions_expense,
    "43_general_ledger_benefit_funds_creditors": archetype_43_gl_benefit_funds_creditors,
    "44_cpj_settling_benefit_funds_and_sars": archetype_44_cpj_settling_benefit_funds,
    "45_accounting_equation_salaries_journal": archetype_45_accounting_equation_salaries_journal,
    "46_accounting_equation_cpj_salary_payment": archetype_46_accounting_equation_cpj_payment,
    "47_financial_statement_disclosure_staff_costs": archetype_47_financial_statement_disclosure,
    "48_internal_control_payroll_segregation": archetype_48_payroll_internal_control_segregation,
    "49_preventing_ghost_workers_and_fraud": archetype_49_ghost_workers_prevention,
    "50_comprehensive_salaries_wages_master_problem": archetype_50_master_salaries_wages_problem,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

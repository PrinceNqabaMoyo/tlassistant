"""Grade 12 Accounting: Debtors Age Analysis — Archetypes 01 to 25.

Covers:
- 01–10: Structure & Mechanics of Debtors Age Analysis (Aging brackets, FIFO allocation, debits, credits, returns timing).
- 11–15: Credit Policy Compliance (Credit limits, credit terms, identifying delinquent debtors).
- 16–21: Escalation Stages & Incentive Policies (Reminder, stop credit/interest, final demand, legal/write-off, discount policies).
- 22–25: Quantitative Schedule Analysis (Overdue percentages, trend analysis, reconstructing missing figures).

Strictly grounded in curriculum_docs_auto/Accounting_Gr12/Term 2/01. Debtors age analysis.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from .debtors_age_analysis_common import (
    COMPANIES,
    DEBTOR_NAMES,
    build_collection_cycle_timeline_svg,
    build_credit_escalation_waterfall_svg,
    build_debtors_aging_bar_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_bracket_fmt,
    rand_fmt,
)


# =====================================================================
# 01–10: STRUCTURE & MECHANICS OF DEBTORS AGE ANALYSIS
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


def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Purpose and internal control function of Debtors Age Analysis table."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"**{company}** in {city} sells merchandise on credit to over 200 trade customers. "
        f"At the end of each month, the financial manager compiles a Debtors Age Analysis table.\n\n"
        f"What is the primary managerial and internal control purpose of preparing a Debtors Age Analysis?"
    )

    options = [
        "To categorize outstanding trade receivables into time intervals (Current, 30d, 60d, 90d+) to monitor compliance with credit terms, identify delinquent accounts, and mitigate cash flow crises.",
        "To calculate the depreciation expense on credit sales equipment in the nominal accounts ledger.",
        "To determine the amount of provisional corporate income tax payable to SARS at the end of the second quarter.",
        "To replace the individual Debtors Ledger accounts and eliminate the need for monthly debtor statements.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Debtors Age Analysis:**\n"
        f"1. A Debtors Age Analysis classifies all outstanding balances according to how long they have been unpaid (Current, 30, 60, 90+ days).\n"
        f"2. It enables credit controllers to enforce credit terms, identify debtors exceeding limits, apply interest, or initiate recovery procedures before debts become uncollectible.\n"
        f"3. Without active age analysis monitoring, overdue debts accumulate, starving the business of working capital."
    )

    hints = make_hints(
        "Focus on how time intervals help track who owes money and for how long.",
        "Credit control requires knowing which debts are fresh vs which debts are overdue.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("01_purpose_of_debtors_age_analysis", q_text, options, ans_idx, worked, hints, diag)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Understanding aging time brackets (Current, 30 days, 60 days, 90 days, 120+ days)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    month = r.choice(["April", "May", "June", "August", "September", "October"])

    q_text = (
        f"In preparing the Debtors Age Analysis of **{company}** as at 31 {month} 2026, "
        f"invoices issued during the preceding months must be sorted into aging columns.\n\n"
        f"If the statement date is 31 {month} 2026, which sales invoices are correctly recorded in the **60 days** column?"
    )

    months_list = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"]
    idx = months_list.index(month)
    m_curr = months_list[idx]
    m_30 = months_list[(idx - 1) % 12]
    m_60 = months_list[(idx - 2) % 12]
    m_90 = months_list[(idx - 3) % 12]

    options = [
        f"Invoices issued during {m_60} (2 months prior to the statement month).",
        f"Invoices issued during {m_curr} (the current statement month).",
        f"Invoices issued during {m_30} (1 month prior to the statement month).",
        f"Invoices issued during {m_90} or earlier (3 months prior).",
    ]
    ans_idx = 0

    worked = (
        f"**Aging Column Convention (Statement Date: 31 {month}):**\n"
        f"• **Current:** Invoices from {m_curr} (0–30 days old)\n"
        f"• **30 Days:** Invoices from {m_30} (31–60 days old)\n"
        f"• **60 Days:** Invoices from {m_60} (61–90 days old) -> **Correct Answer**\n"
        f"• **90 Days / 120+ Days:** Invoices from {m_90} and earlier."
    )

    hints = make_hints(
        "Current = this month. 30 days = last month. 60 days = two months ago.",
        f"Count back 2 months from {month}.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("02_aging_columns_brackets_structure", q_text, options, ans_idx, worked, hints, diag)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Applying the FIFO payment allocation rule (oldest invoices settled first)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    inv_march = r.randint(12, 28) * 100
    inv_april = r.randint(15, 35) * 100
    inv_may = r.randint(18, 40) * 100

    # Debtor pays an amount that fully covers March and part of April
    payment = inv_march + r.randint(5, 12) * 100
    unpaid_april = inv_april - (payment - inv_march)

    q_text = (
        f"The account of debtor **{debtor}** in the Debtors Ledger of **{company}** shows unpaid invoices:\n"
        f"• March 2026: {rand_fmt(inv_march)}\n"
        f"• April 2026: {rand_fmt(inv_april)}\n"
        f"• May 2026: {rand_fmt(inv_may)}\n\n"
        f"On 25 May 2026, {debtor} made an EFT payment of **{rand_fmt(payment)}** without specifying any invoice.\n"
        f"Applying the standard **FIFO (First-In, First-Out)** rule, how is this payment allocated?"
    )

    options = [
        f"Allocated first to settle the March invoice of {rand_fmt(inv_march)} in full, and the remaining {rand_fmt(payment - inv_march)} to reduce the April invoice, leaving an unpaid April balance of {rand_fmt(unpaid_april)}.",
        f"Allocated first to the most recent May invoice of {rand_fmt(inv_may)}, leaving the oldest March invoice unpaid.",
        f"Distributed equally across all three months regardless of invoice dates.",
        f"Credited to a suspense account until the debtor submits a formal remittance advice.",
    ]
    ans_idx = 0

    worked = (
        f"**FIFO Allocation Rule:**\n"
        f"1. Under standard South African credit practice, unallocated customer payments are offset against the **oldest outstanding debts first**.\n"
        f"2. Payment received: {rand_fmt(payment)}\n"
        f"   - March invoice (oldest): {rand_fmt(inv_march)} -> Cleared completely to R0.\n"
        f"   - Remainder: {rand_fmt(payment)} - {rand_fmt(inv_march)} = {rand_fmt(payment - inv_march)} applied to April.\n"
        f"3. Remaining April balance: {rand_fmt(inv_april)} - {rand_fmt(payment - inv_march)} = **{rand_fmt(unpaid_april)}**.\n"
        f"4. May invoice remains fully unpaid at {rand_fmt(inv_may)} in the Current column."
    )

    hints = make_hints(
        "FIFO means First-In, First-Out: wipe out the oldest debts first.",
        "Deduct the March invoice from the payment, and apply the balance to April.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("03_fifo_allocation_rule_payments", q_text, options, ans_idx, worked, hints, diag)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Recording monthly credit sales and debits across aging columns."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    open_bal = r.randint(18, 45) * 100
    sales_may = r.randint(22, 50) * 100
    sales_june = r.randint(25, 60) * 100

    q_text = (
        f"Debtor **{debtor}** had an opening balance of {rand_fmt(open_bal)} on 1 May 2026. "
        f"During May, goods were sold on credit for {rand_fmt(sales_may)}. During June, additional credit sales "
        f"of {rand_fmt(sales_june)} were invoiced. No payments or returns occurred.\n\n"
        f"In the Debtors Age Analysis at 30 June 2026, in which columns and amounts will these transactions appear?"
    )

    options = [
        f"Current: {rand_fmt(sales_june)} | 30 Days: {rand_fmt(sales_may)} | 60 Days: {rand_fmt(open_bal)}",
        f"Current: {rand_fmt(open_bal + sales_may + sales_june)} | 30 Days: R0 | 60 Days: R0",
        f"Current: {rand_fmt(sales_may)} | 30 Days: {rand_fmt(sales_june)} | 60 Days: {rand_fmt(open_bal)}",
        f"Current: {rand_fmt(sales_june)} | 30 Days: {rand_fmt(open_bal + sales_may)} | 60 Days: R0",
    ]
    ans_idx = 0

    worked = (
        f"**Aging Column Distribution (as at 30 June 2026):**\n"
        f"• **Current (June sales):** {rand_fmt(sales_june)}\n"
        f"• **30 Days (May sales):** {rand_fmt(sales_may)}\n"
        f"• **60 Days (Opening balance from April or earlier):** {rand_fmt(open_bal)}\n"
        f"• Total outstanding balance = {rand_fmt(sales_june + sales_may + open_bal)}."
    )

    hints = make_hints(
        "Current is the month just ended (June).",
        "30 days is May, and 60 days is the opening balance prior to May.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("04_recording_credit_sales_horizontal", q_text, options, ans_idx, worked, hints, diag)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Calculating and adding overdue interest to debits in aging schedule."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    overdue_bal = r.randint(8, 25) * 1000
    annual_rate = r.choice([12, 15, 18])
    monthly_interest = int(round(overdue_bal * (annual_rate / 100.0) / 12.0))

    q_text = (
        f"Debtor **{debtor}** has an account balance of {rand_fmt(overdue_bal)} that has been overdue "
        f"for 60 days. In accordance with the signed credit agreement, **{company}** charges interest on overdue "
        f"accounts at **{annual_rate}% p.a.**\n\n"
        f"Calculate the interest to be debited to {debtor}'s account for the month and describe its treatment "
        f"in the Debtors Age Analysis."
    )

    correct_val = rand_fmt(monthly_interest)
    dist_1 = rand_fmt(int(round(overdue_bal * (annual_rate / 100.0))))
    dist_2 = rand_fmt(int(round(overdue_bal * 0.05)))
    dist_3 = rand_fmt(monthly_interest * 2)

    options = [
        f"{correct_val} — Debited to the debtor's account via the General Journal and added to total debits in the current month column.",
        f"{dist_1} — Debited as a full annual charge in the 60-day aging column.",
        f"{dist_2} — Credited as a discount allowed in the cash payments journal.",
        f"{dist_3} — Deducted from the Debtors Control account in the General Ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Overdue Interest Calculation:**\n"
        f"• Overdue balance: {rand_fmt(overdue_bal)}\n"
        f"• Monthly interest = {rand_fmt(overdue_bal)} × ({annual_rate}% ÷ 12) = **{rand_fmt(monthly_interest)}**.\n"
        f"• **Accounting Treatment:** Debited to {debtor}'s account (General Journal) and credited to Interest Income. "
        f"In the aging schedule, interest charged during the month is included in the current month's total debits."
    )

    hints = make_hints(
        "Calculate monthly interest: Balance × (Annual Rate ÷ 100) ÷ 12.",
        "Interest charged increases the debtor's debt (debit) and appears in the month charged.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("05_interest_charged_overdue_allocation", q_text, options, ans_idx, worked, hints, diag)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Recording cancellation of dishonoured / RD cheque in aging schedule."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    rd_amount = r.randint(15, 38) * 100

    q_text = (
        f"A cheque of {rand_fmt(rd_amount)} received from debtor **{debtor}** in settlement of their 60-day debt "
        f"was returned by the bank marked 'Refer to Drawer' (RD / dishonoured due to insufficient funds).\n\n"
        f"How must this dishonoured payment be recorded in the Debtors Age Analysis?"
    )

    options = [
        f"The cancelled payment of {rand_fmt(rd_amount)} must be debited back to {debtor}'s account (via CPJ/GJ), reinstating the debt into the aging schedule.",
        f"The amount must be written off immediately as Bad Debts in the current month column.",
        f"The amount is ignored in the aging schedule until legal proceedings are finalized.",
        f"The amount is credited to Creditors Control as an accrued liability.",
    ]
    ans_idx = 0

    worked = (
        f"**RD Cheque Accounting Treatment:**\n"
        f"1. When a cheque is dishonoured (RD), the previous credit entry is reversed.\n"
        f"2. Debit Debtors Control / {debtor}'s account in the Cash Payments Journal (or General Journal) with {rand_fmt(rd_amount)}.\n"
        f"3. In the Debtors Age Analysis, this reverses the payment deduction, restoring the outstanding balance to its original overdue age."
    )

    hints = make_hints(
        "Dishonoured payment means the bank bounced the cheque: the debtor still owes the money.",
        "Reverse the payment and reinstate the debt.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("06_cancellation_of_cheque_rd_debit", q_text, options, ans_idx, worked, hints, diag)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Recording cancellation of discount on bounced payment in aging schedule."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    cheque_val = r.randint(20, 45) * 100
    discount_val = r.randint(100, 250)
    total_reinstated = cheque_val + discount_val

    q_text = (
        f"Debtor **{debtor}** paid {rand_fmt(cheque_val)} by cheque and was granted a prompt settlement discount "
        f"of {rand_fmt(discount_val)}. The cheque was subsequently returned dishonoured (RD) by the bank.\n\n"
        f"What is the total amount that must be debited to {debtor}'s account, and why is the discount cancelled?"
    )

    options = [
        f"{rand_fmt(total_reinstated)} (Cheque {rand_fmt(cheque_val)} + Discount {rand_fmt(discount_val)}) — The debtor breached payment terms, forfeiting entitlement to the settlement discount.",
        f"{rand_fmt(cheque_val)} — The discount remains valid because the discount voucher was already printed.",
        f"{rand_fmt(discount_val)} — Only the discount is recovered, while the cheque is handled through small claims.",
        f"{rand_fmt(cheque_val - discount_val)} — The net difference between the bounced cheque and discount.",
    ]
    ans_idx = 0

    worked = (
        f"**Cancellation of Discount on RD Payment:**\n"
        f"1. A settlement discount is conditional upon prompt, valid cash clearance.\n"
        f"2. Because the payment was dishonoured, the debtor broke the terms of agreement and is not entitled to the discount.\n"
        f"3. **Total debited to account:** Cheque ({rand_fmt(cheque_val)}) + Cancelled Discount ({rand_fmt(discount_val)}) = **{rand_fmt(total_reinstated)}**."
    )

    hints = make_hints(
        "Does a customer whose payment bounces deserve a prompt settlement discount?",
        "Cancel both the payment and the discount, debiting the full amount.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("07_cancellation_of_discount_debit", q_text, options, ans_idx, worked, hints, diag)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Allocating cash payments and prompt settlement discounts vertically."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    cash_paid = r.randint(30, 70) * 100
    discount = int(round(cash_paid * 0.05))
    total_credit = cash_paid + discount

    q_text = (
        f"Debtor **{debtor}** settled an invoice by transferring {rand_fmt(cash_paid)} via EFT within 10 days, "
        f"qualifying for a 5% settlement discount of {rand_fmt(discount)}.\n\n"
        f"In the Debtors Age Analysis table, what total credit figure must be offset against {debtor}'s debt?"
    )

    options = [
        f"{rand_fmt(total_credit)} (Cash payment of {rand_fmt(cash_paid)} plus discount of {rand_fmt(discount)})",
        f"{rand_fmt(cash_paid)} (Cash payment only, ignoring discount in age analysis)",
        f"{rand_fmt(discount)} (Discount only)",
        f"{rand_fmt(cash_paid - discount)} (Net payment minus discount)",
    ]
    ans_idx = 0

    worked = (
        f"**Total Credit Deduction in Aging Table:**\n"
        f"• Cash received: {rand_fmt(cash_paid)}\n"
        f"• Discount allowed: {rand_fmt(discount)}\n"
        f"• **Total Debt Reduction** = {rand_fmt(cash_paid)} + {rand_fmt(discount)} = **{rand_fmt(total_credit)}**.\n"
        f"• Both the cash received and the discount allowed extinguish the debtor's outstanding liability and must be deducted vertically."
    )

    hints = make_hints(
        "Total debt reduction includes both actual cash paid and discount allowed.",
        "Add cash and discount together.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("08_settlement_discounts_allowed_credit", q_text, options, ans_idx, worked, hints, diag)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Accounting rule: Returns & allowances recorded in return month (not original sales month)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    sales_month = "April"
    return_month = "May"
    return_val = r.randint(15, 35) * 100

    q_text = (
        f"Debtor **{debtor}** purchased merchandise on credit in {sales_month}. In {return_month}, {debtor} "
        f"returned defective goods valued at {rand_fmt(return_val)}, and Credit Note 142 was issued.\n\n"
        f"According to standard CAPS accounting conventions for the Debtors Age Analysis, in which month's "
        f"column must this return be deducted, and what is the underlying reason?"
    )

    options = [
        f"In the {return_month} column (the month the return occurred), to avoid showing artificial negative balances in previous months where invoices may already have been settled.",
        f"In the {sales_month} column (the original sale month), by retroactively altering previous accounting records.",
        f"In the 120+ days column as an uncollectible bad debt allowance.",
        f"In the opening balance column as a prior period fundamental error.",
    ]
    ans_idx = 0

    worked = (
        f"**Returns & Allowances Aging Rule:**\n"
        f"1. Returns and allowances are deducted in the month the credit note is issued (**{return_month}**), "
        f"NOT retroactively in the month of sale ({sales_month}).\n"
        f"2. **Reason:** In many cases, the original sales invoice was already paid in full. Deducting the return in "
        f"the original month would create an incorrect negative balance in that past column."
    )

    hints = make_hints(
        "Are accounting journals changed backwards in time or recorded when documents are issued?",
        "Deduct returns in the month the return actually happens.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("09_debtors_allowances_timing_rule", q_text, options, ans_idx, worked, hints, diag)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Reconstructing individual debtor account balance across 4 months using FIFO."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    # Clean calibrated FIFO numbers
    may_sales = 1600
    june_sales = 2100
    july_sales = 1900
    payment_may = 1000
    return_may = 200
    payment_july = 1500

    # FIFO allocation:
    # May debits = 1600. May credits = 1000 (payment) + 200 (return) = 1200.
    # Remaining May = 1600 - 1200 = 400.
    # June debits = 2100.
    # July debits = 1900.
    # July payment of 1500:
    # Pays remaining May (400) -> May = 0.
    # Remainder 1500 - 400 = 1100 pays June.
    # June balance = 2100 - 1100 = 1000 (30 days).
    # July balance = 1900 (Current).
    # Total owing = 1000 + 1900 = 2900.

    q_text = (
        f"The transactions for debtor **{debtor}** over three months were as follows:\n"
        f"• May: Credit sales R1 600 | Cash payment R1 000 | Returns R200\n"
        f"• June: Credit sales R2 100 | Zero payments\n"
        f"• July: Credit sales R1 900 | Cash payment R1 500\n\n"
        f"Applying the FIFO rule, what is the age analysis breakdown of {debtor}'s account at 31 July?"
    )

    options = [
        "Current (July): R1 900 | 30 Days (June): R1 000 | 60 Days (May): Nil | Total: R2 900",
        "Current (July): R400 | 30 Days (June): R2 100 | 60 Days (May): R400 | Total: R2 900",
        "Current (July): R1 900 | 30 Days (June): R2 100 | 60 Days (May): Nil | Total: R4 000",
        "Current (July): Nil | 30 Days (June): R1 500 | 60 Days (May): R1 400 | Total: R2 900",
    ]
    ans_idx = 0

    worked = (
        f"**Step-by-Step FIFO Breakdown:**\n"
        f"1. **May Column:** Debits = R1 600. Credits = Payment (R1 000) + Return (R200) = R1 200. Unpaid May = R400.\n"
        f"2. **June Column:** Debits = R2 100. (No transactions in June).\n"
        f"3. **July Payment of R1 500 Allocation (FIFO):**\n"
        f"   - Pays oldest debt first: R400 clears May completely to **Nil**.\n"
        f"   - Remaining payment: R1 500 - R400 = R1 100 applied to June.\n"
        f"   - Remaining June (30 days): R2 100 - R1 100 = **R1 000**.\n"
        f"4. **July Sales (Current):** R1 900 remains untouched = **R1 900**.\n"
        f"5. **Final Breakdown:** Current: R1 900 | 30 Days: R1 000 | 60 Days: Nil | Total: **R2 900**."
    )

    hints = make_hints(
        "Apply the July payment of R1 500 to clear the remaining May balance (R400) first.",
        "The remaining R1 100 reduces June from R2 100 to R1 000.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=1900, days_30=1000, days_60=0, days_90=0, days_120=0)
    return finish("10_reconstructing_debtor_account_fifo", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 11–15: CREDIT POLICY COMPLIANCE & EVALUATION
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Checking debtor outstanding balance against assigned credit limit."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    limit = r.randint(15, 35) * 1000
    balance = limit + r.randint(2, 8) * 1000
    excess = balance - limit

    q_text = (
        f"The credit agreement between **{company}** and customer **{debtor}** specifies a strict "
        f"credit limit of **{rand_fmt(limit)}**. The Debtors Age Analysis shows {debtor}'s total balance "
        f"is currently **{rand_fmt(balance)}**.\n\n"
        f"By how much has {debtor} exceeded their credit limit, and what immediate control action is required?"
    )

    correct_str = rand_fmt(excess)

    options = [
        f"Exceeded by {correct_str} — Stop supply immediately (freeze the credit account) and disallow further credit purchases until the balance is brought below {rand_fmt(limit)}.",
        f"Exceeded by {correct_str} — Automatically double the credit limit to accommodate customer growth.",
        f"Exceeded by {rand_fmt(balance)} — Write off the entire account balance as an irrecoverable debt.",
        f"Exceeded by R0 — Credit limits are advisory guidelines with no binding effect on sales orders.",
    ]
    ans_idx = 0

    worked = (
        f"**Credit Limit Compliance Check:**\n"
        f"• Current total balance: {rand_fmt(balance)}\n"
        f"• Approved credit limit: {rand_fmt(limit)}\n"
        f"• **Excess above credit limit** = {rand_fmt(balance)} - {rand_fmt(limit)} = **{rand_fmt(excess)}**.\n"
        f"• **Control Action:** The credit controller must place a 'Stop Supply' on the account immediately. "
        f"No new orders may be dispatched until cash payments reduce the balance below {rand_fmt(limit)}."
    )

    hints = make_hints(
        "Subtract the approved credit limit from the total balance.",
        "When a credit limit is breached, the account must be frozen (stop supply).",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("11_credit_limit_compliance_check", q_text, options, ans_idx, worked, hints, diag)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Identifying debtors who breached credit limits and analysing default risk."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    limit = 20000
    curr = 12000
    days_30 = 9000
    days_60 = 5000
    total = curr + days_30 + days_60

    q_text = (
        f"An extract from the Debtors Age Analysis of **{company}** reflects for debtor **{debtor}**:\n"
        f"• Credit Limit: {rand_fmt(limit)}\n"
        f"• Current (30 days terms): {rand_fmt(curr)}\n"
        f"• 30 Days: {rand_fmt(days_30)}\n"
        f"• 60 Days: {rand_fmt(days_60)}\n"
        f"• Total Balance: {rand_fmt(total)}\n\n"
        f"Evaluate {debtor}'s account regarding both **credit limit** and **credit terms**."
    )

    options = [
        f"{debtor} has breached both their credit limit (owing {rand_fmt(total)} vs limit of {rand_fmt(limit)}) and their credit terms (owing {rand_fmt(days_30 + days_60)} beyond 30 days).",
        f"{debtor} is within credit limits because the Current portion ({rand_fmt(curr)}) is less than {rand_fmt(limit)}.",
        f"{debtor} is fully compliant because credit limits only apply to the 60 days column.",
        f"{debtor} is entitled to a 5% prompt settlement discount on the entire {rand_fmt(total)} balance.",
    ]
    ans_idx = 0

    worked = (
        f"**Dual Evaluation:**\n"
        f"1. **Credit Limit Breach:** Total debt is {rand_fmt(total)}, which exceeds the {rand_fmt(limit)} ceiling by {rand_fmt(total - limit)}.\n"
        f"2. **Credit Terms Breach:** Credit terms are 30 days. Debts in the 30-day ({rand_fmt(days_30)}) and 60-day ({rand_fmt(days_60)}) columns "
        f"total {rand_fmt(days_30 + days_60)} and are overdue.\n"
        f"3. **Conclusion:** Both credit limit and credit terms have been violated."
    )

    hints = make_hints(
        "Check total debt vs credit limit, and check older columns vs credit terms.",
        "Balances in 30 days and 60 days mean payments are overdue.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("12_exceeding_credit_limit_risk_analysis", q_text, options, ans_idx, worked, hints, diag)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Evaluating debtor compliance with standard 30-day net credit terms."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    total_debtors = r.randint(350, 750) * 1000
    current_amt = int(round(total_debtors * r.uniform(0.45, 0.65)))
    overdue_amt = total_debtors - current_amt
    overdue_pct = round((overdue_amt / total_debtors) * 100, 1)

    q_text = (
        f"**{company}** operates on standard credit terms of **30 days net**. "
        f"The total Debtors Age Analysis shows total receivables of {rand_fmt(total_debtors)}, "
        f"of which {rand_fmt(current_amt)} is Current and {rand_fmt(overdue_amt)} is 30 days or older.\n\n"
        f"Calculate the **percentage of debtors failing to comply with credit terms** and evaluate the credit control effectiveness."
    )

    correct_str = pct_fmt(overdue_pct)

    options = [
        f"{correct_str} — Unsatisfactory credit control; over a third of debtors are breaching credit terms, straining working capital.",
        f"{pct_fmt(100.0 - overdue_pct)} — Excellent performance, representing debtors paying within terms.",
        f"{pct_fmt(round((current_amt / overdue_amt) * 100, 1))} — Inverted ratio of current to overdue debts.",
        f"10,0% — Statutory benchmark allowable under South African industry standards.",
    ]
    ans_idx = 0

    worked = (
        f"**Compliance Calculation:**\n"
        f"• Total Debtors = {rand_fmt(total_debtors)}\n"
        f"• Overdue Debts (>30 days) = {rand_fmt(overdue_amt)}\n"
        f"• **Overdue Percentage** = ({rand_fmt(overdue_amt)} ÷ {rand_fmt(total_debtors)}) × 100 = **{pct_fmt(overdue_pct)}**.\n"
        f"• **Evaluation:** An overdue percentage of {pct_fmt(overdue_pct)} indicates weak credit monitoring and exposes the business to bad debts."
    )

    hints = make_hints(
        "Overdue percentage = (Overdue debtors ÷ Total debtors) × 100.",
        "Under 30-day terms, everything older than Current is overdue.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=current_amt, days_30=overdue_amt // 2, days_60=overdue_amt // 4, days_90=overdue_amt // 8, days_120=overdue_amt // 8)
    return finish("13_credit_terms_30_days_evaluation", q_text, options, ans_idx, worked, hints, diag)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Evaluating debtor compliance with extended 60-day credit terms."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    curr = 5000
    days_30 = 8000
    days_60 = 6000
    days_90 = 4000
    total = curr + days_30 + days_60 + days_90

    q_text = (
        f"Customer **{debtor}** was granted special extended credit terms of **60 days**. "
        f"{debtor}'s account in the age analysis shows: Current R5 000, 30 Days R8 000, 60 Days R6 000, 90 Days R4 000.\n\n"
        f"Under these 60-day credit terms, which specific portion of {debtor}'s account is strictly **overdue**?"
    )

    options = [
        "R4 000 (the 90 Days balance only, as balances up to 60 days are within the agreed extended terms).",
        "R18 000 (everything in 30 Days, 60 Days, and 90 Days).",
        "R10 000 (the 60 Days and 90 Days balances combined).",
        "R23 000 (the entire balance is considered overdue).",
    ]
    ans_idx = 0

    worked = (
        f"**Extended Credit Terms Analysis (60 Days):**\n"
        f"1. Agreed terms are 60 days.\n"
        f"2. Current (R5 000), 30 Days (R8 000), and 60 Days (R6 000) are all within the allowable 60-day window.\n"
        f"3. Only the balance in **90 Days (R4 000)** exceeds 60 days and is strictly overdue."
    )

    hints = make_hints(
        "With 60-day terms, Current, 30 days, and 60 days are permitted.",
        "Only balances older than 60 days (i.e. 90+ days) are overdue.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=days_30, days_60=days_60, days_90=days_90, days_120=0)
    return finish("14_credit_terms_60_days_evaluation", q_text, options, ans_idx, worked, hints, diag)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Pinpointing delinquent debtors with balances in 60d, 90d, and 120+d columns."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    d1, d2, d3 = pick(r, DEBTOR_NAMES), pick(r, DEBTOR_NAMES), pick(r, DEBTOR_NAMES)

    q_text = (
        f"A review of the age analysis schedule of **{company}** reveals:\n"
        f"• {d1}: 95% of debt in Current and 5% in 30 Days.\n"
        f"• {d2}: 60% of debt in 90 Days and 40% in 120+ Days.\n"
        f"• {d3}: 80% of debt in 30 Days and 20% in Current.\n\n"
        f"Which debtor represents the highest credit default risk ('delinquent debtor'), and why?"
    )

    options = [
        f"{d2} — 100% of their debt is over 90 days old, indicating chronic non-payment and imminent risk of bad debt write-off.",
        f"{d1} — Because 95% of their debt is Current, exposing the business to immediate cash demands.",
        f"{d3} — Because 30-day debts carry higher statutory interest than 120-day debts.",
        f"All three debtors present identical credit risk under CAPS regulations.",
    ]
    ans_idx = 0

    worked = (
        f"**Delinquency Evaluation:**\n"
        f"1. Debts older than 90 and 120 days have an extremely high statistical probability of default.\n"
        f"2. {d2} has 100% of their debt in the 90-day and 120-day categories, making them a chronically delinquent debtor.\n"
        f"3. Immediate legal recovery and bad debt provisioning are required for {d2}."
    )

    hints = make_hints(
        "Look for the debtor with balances in the oldest columns (90d and 120+d).",
        "The older the debt, the higher the default risk.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("15_identifying_delinquent_debtors", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 16–21: ESCALATION STAGES & INCENTIVE POLICIES
# =====================================================================

def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Credit control escalation: 30 days overdue reminder letter / SMS statement."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    q_text = (
        f"Customer **{debtor}** has an outstanding balance that has just moved into the **30 days overdue** bracket. "
        f"The credit controller of **{company}** is deciding on the appropriate first-line escalation step.\n\n"
        f"What is the standard, professional action recommended at this **Stage 1 (30 days overdue)**?"
    )

    options = [
        "Issue a polite statement reminder via email or SMS, verify that all invoices were received, and check whether there is any billing dispute.",
        "Immediately instruct attorneys to serve a High Court liquidation summons.",
        "Hand over the debtor to an external debt collection agency with a 25% collection fee.",
        "Write off the balance as an irrecoverable bad debt in the nominal ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Stage 1 Escalation (30 Days Overdue):**\n"
        f"1. At 30 days overdue, communication should remain professional and diplomatic.\n"
        f"2. Action: Send an account statement with a friendly reminder, confirm receipt of delivery notes/invoices, "
        f"and resolve any legitimate billing queries.\n"
        f"3. Aggressive legal action at this early stage could unnecessarily damage valuable customer relationships."
    )

    hints = make_hints(
        "Stage 1 is the first reminder stage.",
        "Maintain customer goodwill while politely following up.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("16_escalation_stage_reminder_notice", q_text, options, ans_idx, worked, hints, diag)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Credit control escalation: 60 days overdue charging interest & stopping credit line."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    q_text = (
        f"Debtor **{debtor}** has ignored previous payment reminders and their balance is now in the **60 days** column.\n\n"
        f"What twin credit enforcement measures should **{company}** implement at **Stage 2 (60 days overdue)**?"
    )

    options = [
        "Freeze the credit facility (stop further credit sales immediately) and charge overdue interest on the outstanding balance in accordance with the credit agreement.",
        "Offer the debtor an additional 30% trade discount and double their credit limit.",
        "Write off 50% of the debt and allow new credit sales on verbal promises.",
        "Report the matter to the South African Police Service as commercial fraud.",
    ]
    ans_idx = 0

    worked = (
        f"**Stage 2 Escalation (60 Days Overdue):**\n"
        f"1. **Stop Supply / Freeze Credit:** Prevent the debt from escalating by blocking all new credit orders.\n"
        f"2. **Charge Interest:** Apply interest on the overdue balance (per signed agreement) to compensate for lost cash liquidity.\n"
        f"3. Direct personal phone contact by the credit manager is initiated."
    )

    hints = make_hints(
        "At 60 days overdue, stop the debtor from buying more goods on credit and charge interest.",
        "Suspend credit line and apply penalty interest.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("17_escalation_stage_interest_suspension", q_text, options, ans_idx, worked, hints, diag)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Credit control escalation: 90 days overdue final letter of demand & debt collection agency."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    q_text = (
        f"Debtor **{debtor}** has remained in default for **90 days**. The credit manager of **{company}** "
        f"must now escalate the account to **Stage 3**.\n\n"
        f"What formal procedure must be executed at this stage?"
    )

    options = [
        "Dispatch a formal Final Letter of Demand giving 7 days to settle, failing which the account is handed over to a registered debt collection agency.",
        "Issue a verbal reprimand and wait another 6 months before taking action.",
        "Transfer the debt to the Petty Cash Book as an administrative expense.",
        "Increase the selling price of merchandise sold to cash customers to recover the loss.",
    ]
    ans_idx = 0

    worked = (
        f"**Stage 3 Escalation (90 Days Overdue):**\n"
        f"1. A registered **Final Letter of Demand** is served, giving a final grace period (usually 7 to 14 days).\n"
        f"2. If payment is not received, the account is handed over to external **Debt Collection Specialists** or attorneys.\n"
        f"3. Debt collection commission is tracked and added where legally permitted."
    )

    hints = make_hints(
        "90 days requires a formal final demand letter before debt collection agency handover.",
        "A final demand gives a deadline before external collection agents step in.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("18_escalation_stage_final_demand_agency", q_text, options, ans_idx, worked, hints, diag)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Credit control escalation: 120+ days overdue legal summons, credit bureau listing & write-off."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)
    amount = r.randint(12, 35) * 1000

    q_text = (
        f"After exhausting all collection avenues for an account of {rand_fmt(amount)} outstanding for **120+ days**, "
        f"the attorneys inform **{company}** that debtor **{debtor}** has been declared insolvent with zero recoverable assets.\n\n"
        f"What final accounting and credit bureau action must be taken?"
    )

    options = [
        f"Write off the balance of {rand_fmt(amount)} as Bad Debts (Debit Bad Debts, Credit Debtors Control) and lodge adverse credit listing with registered credit bureaus (ITC/TransUnion) subject to NCA notification.",
        f"Leave the irrecoverable balance permanently in the Debtors Ledger as a recoverable current asset without any impairment.",
        f"Debit the bad debt loss directly to the Bank current asset account and credit Sales revenue in the Nominal section.",
        f"Transfer the defaulting debtor's balance directly to the Creditors Ledger as a prompt-settlement trade discount.",
    ]
    ans_idx = 0

    worked = (
        f"**Stage 4 Escalation (120+ Days / Insolvency):**\n"
        f"1. **Accounting Entry:** Debit Bad Debts (expense in Income Statement), Credit Debtors Control / {debtor} (extinguish debt).\n"
        f"2. **Credit Bureau Listing:** Register default with credit bureaus to warn other market participants, in compliance with NCA notification rules.\n"
        f"3. Prudence requires removing uncollectible balances from current assets."
    )

    hints = make_hints(
        "Insolvent debtors with no assets must be written off as Bad Debts.",
        "Debit Bad Debts expense, credit Debtors Control.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("19_escalation_stage_legal_summons_writeoff", q_text, options, ans_idx, worked, hints, diag)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Evaluating discount policies (e.g. 5% within 10 days) to accelerate debtor cash inflow."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    credit_sales = r.randint(600, 1200) * 1000
    disc_pct = 5
    qualifying_sales = int(credit_sales * 0.60)
    disc_cost = int(round(qualifying_sales * (disc_pct / 100.0)))

    q_text = (
        f"To accelerate cash inflows and reduce debt collection periods, **{company}** introduced a credit terms "
        f"incentive: **'{disc_pct}% discount if settled within 10 days; strictly 30 days net'**.\n"
        f"60% of total credit sales ({rand_fmt(qualifying_sales)}) took advantage of the early settlement discount.\n\n"
        f"What was the cost of discounts allowed to the business, and what operational benefit did the company gain?"
    )

    correct_val = rand_fmt(disc_cost)

    options = [
        f"{correct_val} — The business sacrificed this revenue in discounts, but achieved faster cash inflows, reduced bank overdraft interest, and lowered bad debt risk.",
        f"{rand_fmt(int(round(credit_sales * 0.05)))} — The discount applied to all sales regardless of payment timing.",
        f"{correct_val} — The discount resulted in a net trading loss with zero operational benefits.",
        f"R0 — Settlement discounts are fully reimbursed by SARS as input tax credits.",
    ]
    ans_idx = 0

    worked = (
        f"**Discount Incentive Evaluation:**\n"
        f"• Sales qualifying for discount: {rand_fmt(qualifying_sales)}\n"
        f"• **Cost of discounts allowed** = {rand_fmt(qualifying_sales)} × {disc_pct}% = **{rand_fmt(disc_cost)}**.\n"
        f"• **Managerial Benefit:** Cash was banked within 10 days instead of waiting 30–60 days, reducing reliance on costly bank overdrafts and minimizing default risk."
    )

    hints = make_hints(
        "Calculate discount: Qualifying sales × 5%.",
        "Discounts sacrifice some margin in exchange for immediate cash liquidity.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company, credit_terms=30, actual_days=10)
    return finish("20_prompt_payment_discount_incentive", q_text, options, ans_idx, worked, hints, diag)


def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Cost-benefit analysis: Discount expense vs savings on bank overdraft interest."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    discount_expense = r.randint(25, 45) * 1000
    overdraft_interest_saved = discount_expense + r.randint(8, 22) * 1000
    net_benefit = overdraft_interest_saved - discount_expense

    q_text = (
        f"**{company}** evaluated their 5% prompt settlement discount policy at year end:\n"
        f"• Total settlement discounts granted to debtors: {rand_fmt(discount_expense)}\n"
        f"• Bank overdraft interest saved due to accelerated cash collections: {rand_fmt(overdraft_interest_saved)}\n\n"
        f"Calculate the **net financial benefit (or cost)** of this discount policy and provide a recommendation."
    )

    correct_str = rand_fmt(net_benefit)

    options = [
        f"Net financial benefit of {correct_str} — The policy is financially viable and should be retained, as interest savings exceed the cost of discounts.",
        f"Net financial loss of {correct_str} — The policy should be discontinued immediately.",
        f"Net neutral impact — Discounts and bank interest cancel each other out on the balance sheet.",
        f"Net benefit of {rand_fmt(overdraft_interest_saved)} — Disregarding the discount expense entirely.",
    ]
    ans_idx = 0

    worked = (
        f"**Cost-Benefit Analysis:**\n"
        f"• Interest saved on overdraft: {rand_fmt(overdraft_interest_saved)}\n"
        f"• Less: Cost of discounts allowed: ({rand_fmt(discount_expense)})\n"
        f"• **Net Financial Benefit** = {rand_fmt(overdraft_interest_saved)} - {rand_fmt(discount_expense)} = **{rand_fmt(net_benefit)}**.\n"
        f"• **Recommendation:** Continue the discount policy because the liquidity savings exceed the discount cost, while improving customer goodwill."
    )

    hints = make_hints(
        "Compare interest saved vs discount expense.",
        "If savings exceed expense, the policy generates a net benefit.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company, credit_terms=30, actual_days=20)
    return finish("21_cost_benefit_prompt_settlement_discounts", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 22–25: QUANTITATIVE SCHEDULE ANALYSIS
# =====================================================================

def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Calculating the percentage of total debt that is overdue (>30 days)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    curr = r.randint(200, 450) * 1000
    days_30 = r.randint(80, 180) * 1000
    days_60 = r.randint(40, 95) * 1000
    days_90 = r.randint(20, 60) * 1000
    days_120 = r.randint(10, 40) * 1000

    total = curr + days_30 + days_60 + days_90 + days_120
    overdue = days_30 + days_60 + days_90 + days_120
    pct = round((overdue / total) * 100, 1)

    q_text = (
        f"The summary row of the Debtors Age Analysis of **{company}** reflects:\n"
        f"• Current: {rand_fmt(curr)}\n"
        f"• 30 Days: {rand_fmt(days_30)}\n"
        f"• 60 Days: {rand_fmt(days_60)}\n"
        f"• 90 Days: {rand_fmt(days_90)}\n"
        f"• 120+ Days: {rand_fmt(days_120)}\n\n"
        f"Assuming agreed credit terms are 30 days net, calculate the **percentage of total debtor debt that is overdue**."
    )

    correct_str = pct_fmt(pct)

    options = [
        f"{correct_str} (Overdue debt of {rand_fmt(overdue)} out of total {rand_fmt(total)})",
        f"{pct_fmt(100.0 - pct)} (Current portion percentage)",
        f"{pct_fmt(round((days_120 / total) * 100, 1))} (120+ days percentage only)",
        f"{pct_fmt(round((days_30 / total) * 100, 1))} (30 days percentage only)",
    ]
    ans_idx = 0

    worked = (
        f"**Overdue Percentage Calculation:**\n"
        f"• Total Debt = {rand_fmt(curr)} + {rand_fmt(days_30)} + {rand_fmt(days_60)} + {rand_fmt(days_90)} + {rand_fmt(days_120)} = **{rand_fmt(total)}**\n"
        f"• Overdue Debt (>30 days) = {rand_fmt(days_30)} + {rand_fmt(days_60)} + {rand_fmt(days_90)} + {rand_fmt(days_120)} = **{rand_fmt(overdue)}**\n"
        f"• **Overdue Percentage** = ({rand_fmt(overdue)} ÷ {rand_fmt(total)}) × 100 = **{pct_fmt(pct)}**."
    )

    hints = make_hints(
        "Sum all overdue columns (30d + 60d + 90d + 120d).",
        "Divide by total debt and multiply by 100.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=days_30, days_60=days_60, days_90=days_90, days_120=days_120)
    return finish("22_calculating_percentage_debt_overdue", q_text, options, ans_idx, worked, hints, diag)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Calculating the percentage of total debtor balances that is current."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    curr = r.randint(350, 650) * 1000
    overdue = r.randint(120, 280) * 1000
    total = curr + overdue
    curr_pct = round((curr / total) * 100, 1)

    q_text = (
        f"**{company}** reports total trade debtors of {rand_fmt(total)}. The aging analysis reveals that "
        f"{rand_fmt(curr)} represents current invoices falling within the 30-day credit period.\n\n"
        f"Calculate the **percentage of debt that is current**, and state whether this meets the recommended norm of at least 60%."
    )

    correct_str = pct_fmt(curr_pct)
    meets_norm = curr_pct >= 60.0
    norm_text = "meets the recommended standard (>= 60%), indicating acceptable liquidity" if meets_norm else "fails the recommended standard (< 60%), indicating excessive credit risk"

    options = [
        f"{correct_str} — This {norm_text}.",
        f"{pct_fmt(100.0 - curr_pct)} — Represents overdue debts failing the norm.",
        f"{pct_fmt(round((curr / overdue) * 100, 1))} — Expressed as a ratio of current to overdue balances.",
        f"50,0% — Fixed median baseline.",
    ]
    ans_idx = 0

    worked = (
        f"**Current Debt Percentage:**\n"
        f"• Current Debt = {rand_fmt(curr)}\n"
        f"• Total Debt = {rand_fmt(total)}\n"
        f"• **Current Percentage** = ({rand_fmt(curr)} ÷ {rand_fmt(total)}) × 100 = **{pct_fmt(curr_pct)}**.\n"
        f"• Norm check: {norm_text}."
    )

    hints = make_hints(
        "Current percentage = (Current debt ÷ Total debt) × 100.",
        "Evaluate A healthy business aims for > carefully and verify the Rand or percentage value.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=overdue // 2, days_60=overdue // 4, days_90=overdue // 8, days_120=overdue // 8)
    return finish("23_calculating_percentage_debt_current", q_text, options, ans_idx, worked, hints, diag)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Comparing current month aging breakdown with previous month trends."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    overdue_prev = r.randint(22, 32)
    overdue_curr = overdue_prev + r.randint(10, 18)

    q_text = (
        f"The credit management committee of **{company}** reviewed the two-month aging trends:\n"
        f"• Previous Month: Overdue debt (>30 days) was **{pct_fmt(overdue_prev)}** of total receivables.\n"
        f"• Current Month: Overdue debt (>30 days) increased to **{pct_fmt(overdue_curr)}** of total receivables.\n\n"
        f"What trend does this change indicate, and what is its operational implication?"
    )

    diff = overdue_curr - overdue_prev

    options = [
        f"Deteriorating credit management (overdue debts worsened by {pct_fmt(diff)}) — Increasing default risk, higher bad debt probabilities, and increased bank overdraft interest costs.",
        f"Improving debt collection efficiency, reflecting higher customer loyalty.",
        f"An automatic increase in cash sales revenue across all retail branches.",
        f"A reduction in corporate income tax obligations due to higher turnover.",
    ]
    ans_idx = 0

    worked = (
        f"**Trend Analysis:**\n"
        f"• Previous overdue percentage: {pct_fmt(overdue_prev)}\n"
        f"• Current overdue percentage: {pct_fmt(overdue_curr)}\n"
        f"• **Deterioration** = {pct_fmt(overdue_curr)} - {pct_fmt(overdue_prev)} = **{pct_fmt(diff)} increase in overdue debt**.\n"
        f"• **Implication:** Customers are taking longer to pay, which ties up working capital, escalates the cost of servicing bank overdrafts, and increases bad debt risk."
    )

    hints = make_hints(
        "If overdue percentage increases, is collection getting better or worse?",
        "An increase in overdue debts indicates deteriorating credit control.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("24_trend_analysis_aging_schedule", q_text, options, ans_idx, worked, hints, diag)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Deducing missing invoice, payment, or aging column figures in schedule."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    total_bal = r.randint(18, 38) * 1000
    curr = r.randint(8, 15) * 1000
    days_30 = r.randint(4, 9) * 1000
    days_60 = r.randint(2, 6) * 1000
    # missing is days_90_plus
    days_90_plus = total_bal - (curr + days_30 + days_60)

    q_text = (
        f"An extract of debtor **{debtor}**'s line in the Debtors Age Analysis is incomplete:\n"
        f"• Current: {rand_fmt(curr)}\n"
        f"• 30 Days: {rand_fmt(days_30)}\n"
        f"• 60 Days: {rand_fmt(days_60)}\n"
        f"• 90+ Days: **[  ?  ]**\n"
        f"• Total Balance: **{rand_fmt(total_bal)}**\n\n"
        f"Calculate the missing figure for the **90+ Days** column."
    )

    correct_val = rand_fmt(days_90_plus)
    dist_1 = rand_fmt(total_bal - curr)
    dist_2 = rand_fmt(curr + days_30)
    dist_3 = rand_fmt(days_90_plus + 1000)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Reconstructing Missing Figure:**\n"
        f"• Total Balance = Current + 30 Days + 60 Days + 90+ Days\n"
        f"• {rand_fmt(total_bal)} = {rand_fmt(curr)} + {rand_fmt(days_30)} + {rand_fmt(days_60)} + [ 90+ Days ]\n"
        f"• 90+ Days = {rand_fmt(total_bal)} - ({rand_fmt(curr)} + {rand_fmt(days_30)} + {rand_fmt(days_60)})\n"
        f"  = {rand_fmt(total_bal)} - {rand_fmt(curr + days_30 + days_60)} = **{rand_fmt(days_90_plus)}**."
    )

    hints = make_hints(
        "Total balance equals the sum of all aging columns.",
        "Subtract Current, 30 days, and 60 days from the Total Balance.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=days_30, days_60=days_60, days_90=days_90_plus, days_120=0)
    return finish("25_reconstructing_missing_debtor_figures", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_purpose_of_debtors_age_analysis": arch_01,
    "02_aging_columns_brackets_structure": arch_02,
    "03_fifo_allocation_rule_payments": arch_03,
    "04_recording_credit_sales_horizontal": arch_04,
    "05_interest_charged_overdue_allocation": arch_05,
    "06_cancellation_of_cheque_rd_debit": arch_06,
    "07_cancellation_of_discount_debit": arch_07,
    "08_settlement_discounts_allowed_credit": arch_08,
    "09_debtors_allowances_timing_rule": arch_09,
    "10_reconstructing_debtor_account_fifo": arch_10,
    "11_credit_limit_compliance_check": arch_11,
    "12_exceeding_credit_limit_risk_analysis": arch_12,
    "13_credit_terms_30_days_evaluation": arch_13,
    "14_credit_terms_60_days_evaluation": arch_14,
    "15_identifying_delinquent_debtors": arch_15,
    "16_escalation_stage_reminder_notice": arch_16,
    "17_escalation_stage_interest_suspension": arch_17,
    "18_escalation_stage_final_demand_agency": arch_18,
    "19_escalation_stage_legal_summons_writeoff": arch_19,
    "20_prompt_payment_discount_incentive": arch_20,
    "21_cost_benefit_prompt_settlement_discounts": arch_21,
    "22_calculating_percentage_debt_overdue": arch_22,
    "23_calculating_percentage_debt_current": arch_23,
    "24_trend_analysis_aging_schedule": arch_24,
    "25_reconstructing_missing_debtor_figures": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

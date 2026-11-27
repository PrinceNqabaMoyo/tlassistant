"""Grade 11 Accounting: Debtors Age Analysis — Archetypes 01 to 25.

Covers:
- Debtors Age Analysis Foundations & Credit Policy Mechanics (01–10)
- Age Analysis Table Compilation & Debtor Breakdown (11–20)
- Overdue Interest, Debt Collection Procedures & Legal Actions (21–25)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Debtors age analysis.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.debtors_age_analysis_common import (
    BUSINESS_NAMES,
    DEBTOR_NAMES,
    MONTHS_SEQUENCE,
    build_cash_conversion_cycle_svg,
    build_credit_escalation_protocol_svg,
    build_credit_risk_matrix_svg,
    build_debtors_age_breakdown_bar_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 01–10: FOUNDATIONS & CREDIT POLICY MECHANICS
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition and primary purpose of Debtors Age Analysis."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"**{biz}** ({partners}) prepares a monthly **Debtors Age Analysis** at the end of {month}. "
        f"Which statement best explains the primary managerial accounting purpose of compiling a Debtors Age Analysis?"
    )

    options = [
        "To break down each debtor's outstanding balance into time intervals (such as Current, 30 days, 60 days, and 90+ days) to identify defaulting customers, enforce credit terms, minimize bad debts, and protect operating cash flow.",
        "To calculate the total cost of finished goods manufactured in the factory during the period.",
        "To calculate the Value Added Tax liability owed to the South African Revenue Service on cash retail sales.",
        "To replace the General Ledger Debtors Control Account in the Trial Balance.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Debtors Age Analysis ({biz})**\n\n"
        f"- **Definition**: A Debtors Age Analysis is a vital **internal credit control schedule** that categorizes unpaid debts according to how long they have remained unpaid since the date of invoice or statement.\n"
        f"- **Key Objectives**:\n"
        f"  1. **Monitor Credit Agreements**: Identifies customers who violate the agreed credit terms (e.g. 30 days).\n"
        f"  2. **Prevent Cash Flow Deficits**: Prolonged delays in debtor collections starve the business of working capital to pay suppliers.\n"
        f"  3. **Targeted Remedial Action**: Dictates when to send reminders, phone defaulting customers, charge overdue interest, freeze credit (stop-supply), or initiate legal action."
    )

    hints = make_hints(
        "Why does a business need to know how old its unpaid customer debts are rather than just the total amount?",
        "An age analysis categorizes debts into time buckets (0-30, 31-60, 61-90, 90+ days) to spot overdue accounts and prevent bad debts.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz)
    return finish("01_definition_and_purpose_of_debtors_age_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: The 4 standard aging time buckets."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, prev_month, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"In compiling the Debtors Age Analysis on 31 {month} for **{biz}**, which sequence correctly reflects "
        f"the standard South African curriculum **aging categories (columns)** and their operational meaning?"
    )

    options = [
        "Current (incurred in the current month, 0–30 days), 30 days (incurred 1 month ago), 60 days (incurred 2 months ago), and 90+ / 120+ days (seriously overdue, high risk).",
        "Cash, Cheque, Electronic Funds Transfer, and Credit Card.",
        "Trading Stock, Consumable Stores, Fixed Assets, and Financial Assets.",
        "Gross Profit, Operating Profit, Net Profit, and Retained Earnings.",
    ]
    ans_idx = 0

    worked = (
        f"**The Standard Aging Time Buckets ({biz} — 31 {month})**\n\n"
        f"- **1. Current (0–30 days)**: Purchases made in the current month ({month}); not yet overdue under 30-day terms.\n"
        f"- **2. 30 Days (31–60 days)**: Debts originating from the previous month ({prev_month}); now due for immediate payment.\n"
        f"- **3. 60 Days (61–90 days)**: Unpaid debts originating 2 months ago; overdue and violating 30-day credit terms.\n"
        f"- **4. 90+ / 120+ Days**: Debts older than 3 months; critically delinquent, requiring immediate stop-supply or legal handover."
    )

    hints = make_hints(
        "What are the four standard time intervals used in school Accounting textbooks for aging debts?",
        "The standard columns are Current (0–30 days), 30 days, 60 days, and 90+ days.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz)
    return finish("02_standard_aging_time_buckets", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: The credit agreement baseline: terms and credit limits."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    limit = r.choice([25000, 35000, 50000, 60000])
    terms = 30

    q_text = (
        f"**{biz}** grants debtor **{debtor}** an approved **Credit Limit of {rand_fmt(limit)}** with credit terms of **{terms} days net**. "
        f"Explain the practical accounting significance of both the **Credit Limit** and the **Credit Terms** in debtor administration."
    )

    options = [
        f"Credit Limit ({rand_fmt(limit)}) is the maximum total balance the customer may owe at any time; Credit Terms ({terms} days) is the time within which invoices must be paid before default actions begin.",
        f"Credit Limit is the minimum purchase required to receive a discount; Credit Terms is the warranty period on goods.",
        f"Credit Limit is the amount of cash {biz} must deposit into the debtor's bank account every month.",
        f"Credit Terms require the debtor to pay 100% cash upfront before any goods are dispatched.",
    ]
    ans_idx = 0

    worked = (
        f"**Credit Limits & Credit Terms ({biz})**\n\n"
        f"- **Credit Limit (`{rand_fmt(limit)}`)**:\n"
        f"  * The maximum allowable exposure {biz} is willing to risk on {debtor}.\n"
        f"  * Prevents over-extension: if {debtor}'s total balance reaches `{rand_fmt(limit)}`, the computer system blocks further sales until payment is received.\n"
        f"- **Credit Terms (`{terms} days net`)**:\n"
        f"  * The contractual deadline by which payment must be made.\n"
        f"  * Invoices unpaid after {terms} days are classified as overdue and subject to interest charges."
    )

    hints = make_hints(
        "What does a 'limit' represent in Rands, and what do 'terms' represent in days?",
        "Credit limit is the maximum Rand amount a customer can owe. Credit terms specify how many days they have to pay.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, credit_limit=limit)
    return finish("03_credit_agreement_baseline_terms_and_limits", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: The hidden costs of selling on credit."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"While selling merchandise on credit expands turnover, which collection of business expenses represents "
        f"the direct **costs of maintaining a credit sales policy** for **{biz}**?"
    )

    options = [
        "Administrative bookkeeping costs, credit bureau inquiry fees, telephone and postage reminders, bank overdraft interest to bridge collection delays, and irrecoverable bad debts.",
        "Customs import duties on raw materials and manufacturing machine depreciation.",
        "Cash purchase settlement discounts received from suppliers.",
        "Municipal property rates and building insurance premiums.",
    ]
    ans_idx = 0

    worked = (
        f"**Costs of Selling on Credit ({biz})**\n\n"
        f"- **Administrative Costs**: Salaries of credit controllers and billing clerks, stationery, telephone and SMS reminders.\n"
        f"- **Vetting Costs**: Subscriptions to credit verification agencies (e.g. TransUnion / Experian).\n"
        f"- **Finance Costs**: Carrying costs of funding inventory while waiting 30–60 days for debtors to pay (bank overdraft interest).\n"
        f"- **Losses**: Uncollectible debts that must be written off to **Bad Debts**, and discounts allowed to incentivize prompt settlement."
    )

    hints = make_hints(
        "What extra expenses does a business incur when it allows customers to take goods now and pay 60 days later?",
        "Consider credit vetting fees, collection reminder phone calls, overdraft interest to bridge the cash gap, and bad debts.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz)
    return finish("04_the_hidden_costs_of_selling_on_credit", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Impact of VAT on debtor management under invoice basis."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    credit_sales = r.choice([100000, 150000, 200000])
    vat_rate = 15
    vat_output = int(round(credit_sales * (vat_rate / 100)))

    q_text = (
        f"**{biz}** is registered for Value Added Tax on the standard **Invoice Basis**. In March, the business makes credit sales "
        f"of **{rand_fmt(credit_sales)}** (excluding VAT), charging **{rand_fmt(vat_output)}** in Output VAT. "
        f"If debtors take 90 days to settle their accounts, what is the serious **cash flow consequence** regarding SARS?"
    )

    options = [
        f"{biz} must pay the {rand_fmt(vat_output)} Output VAT to SARS at the end of the current VAT period, long before cash is collected from debtors, creating an acute cash drain.",
        f"SARS permits {biz} to delay paying the Output VAT until debtors have fully settled.",
        f"Debtors pay their VAT directly to SARS via electronic transfer, so {biz} is unaffected.",
        f"The {rand_fmt(vat_output)} VAT is cancelled and written off as an input tax credit.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT on the Invoice Basis & Debtors Management ({biz})**\n\n"
        f"- **Invoice Basis Rule**:\n"
        f"  * Under South African tax law, registered vendors on the invoice basis become liable for **Output VAT when the invoice is issued**, NOT when cash is received!\n"
        f"- **Cash Flow Crisis**:\n"
        f"  * On credit sales of `{rand_fmt(credit_sales)}`, Output VAT = `{rand_fmt(vat_output)}`.\n"
        f"  * {biz} must pay this `{rand_fmt(vat_output)}` cash to SARS in the next bi-monthly VAT return.\n"
        f"  * If debtors delay payment for 90 days, the business must fund this `{rand_fmt(vat_output)}` out of its own cash reserves or overdraft!"
    )

    hints = make_hints(
        "Under the invoice basis, does SARS wait for customers to pay before demanding Output VAT?",
        "No! VAT must be paid to SARS when the invoice is generated, regardless of whether the customer has paid.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz)
    return finish("05_impact_of_vat_on_debtor_management_invoice_basis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Preparation mechanics: starting with previous month's balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, prev_month, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"When compiling a detailed **Debtors Age Analysis** for the month of **{month}**, why must the accountant "
        f"always commence the aging calculations with the **closing balance of {prev_month}** rather than merely looking at {month}'s transactions?"
    )

    options = [
        f"Because any unpaid balance brought forward from {prev_month} is already at least 30 days old on 1 {month} and must be shifted into the 30-day, 60-day, or 90-day aging columns.",
        f"Because the previous month's balance must be written off to Bad Debts at the start of every month.",
        f"Because South African company law requires all accounts to be reset to zero on the 1st of every month.",
        f"Because {prev_month}'s closing balance represents cash in the bank account.",
    ]
    ans_idx = 0

    worked = (
        f"**Why Aging Commences with Previous Month's Balance ({biz})**\n\n"
        f"- **Aging Progression**:\n"
        f"  * An unpaid balance standing at 30 {prev_month} was incurred during {prev_month} (or earlier).\n"
        f"  * As the calendar turns into {month}, that debt is now **at least 30 days old**.\n"
        f"  * By starting with the **closing balance of {prev_month}**, the accountant properly assigns older unpaid portions into the **30-day**, **60-day**, or **90-day** buckets before recording {month}'s new Current sales."
    )

    hints = make_hints(
        "How old is a debt from last month when you enter the new month?",
        "Last month's unpaid balance is already 30 days old (or older) in the new month, so it must be tracked into the older aging columns.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz)
    return finish("06_preparation_mechanics_starting_with_previous_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Recording monthly debits in the age analysis."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    debtor = pick(r, DEBTOR_NAMES)
    sales_amt = r.randint(8, 18) * 1000
    int_amt = r.randint(350, 750)
    rd_amt = r.randint(2500, 4500)
    tot_debits = sales_amt + int_amt + rd_amt

    q_text = (
        f"During {month}, the following debit entries occurred in debtor **{debtor}**'s account with **{biz}**:\n"
        f"- Credit sales invoice (DJ): **{rand_fmt(sales_amt)}**\n"
        f"- Overdue interest charged (GJ): **{rand_fmt(int_amt)}**\n"
        f"- Dishonoured R/D cheque previously banked (CPJ): **{rand_fmt(rd_amt)}**\n"
        f"In which aging column of {month}'s Debtors Age Analysis are these new debits (total **{rand_fmt(tot_debits)}**) recorded?"
    )

    options = [
        f"In the CURRENT column ({month}), because all new transactions and debits arising during the current month are classified as 0–30 days old.",
        f"In the 90+ DAYS column, because dishonoured cheques are automatically classified as bad debts.",
        f"In the 60 DAYS column, because interest relates to overdue balances.",
        f"Split equally across all four aging columns.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording New Monthly Debits in Aging ({biz})**\n\n"
        f"- **Aging Principle**: All transactions generated during the current month ({month}) represent new debit additions to the customer's ledger during this cycle.\n"
        f"- **Components**:\n"
        f"  * Credit sales: `{rand_fmt(sales_amt)}`\n"
        f"  * Overdue interest: `{rand_fmt(int_amt)}`\n"
        f"  * Dishonoured cheque re-debited: `{rand_fmt(rd_amt)}`\n"
        f"  * **Total New Current Debits**: `{rand_fmt(tot_debits)}`\n"
        f"- **Aging Allocation**: Placed in the **CURRENT (0–30 days)** column for {month}."
    )

    hints = make_hints(
        "Transactions generated in the current month are how many days old at month-end?",
        "New debits generated during the current month are 0–30 days old and enter the Current column.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, val_curr=tot_debits)
    return finish("07_recording_monthly_debits_in_age_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Recording credits / payments: applying the FIFO rule."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    val_90 = 4000
    val_60 = 6000
    val_30 = 8000
    val_curr = 10000
    payment = 12000  # settles 90d (4000) + 60d (6000) + 2000 of 30d

    q_text = (
        f"Debtor **{debtor}** has an outstanding account with **{biz}** aged as follows: Current: **{rand_fmt(val_curr)}**; "
        f"30 days: **{rand_fmt(val_30)}**; 60 days: **{rand_fmt(val_60)}**; 90+ days: **{rand_fmt(val_90)}** (Total: **{rand_fmt(val_curr + val_30 + val_60 + val_90)}**). "
        f"{debtor} makes an unallocated EFT payment of **{rand_fmt(payment)}**. "
        f"Under the standard South African **FIFO (First-In-First-Out) rule**, how is this payment allocated across the aging buckets?"
    )

    options = [
        f"Settles the full 90+ days balance ({rand_fmt(val_90)}), settles the full 60 days balance ({rand_fmt(val_60)}), and settles {rand_fmt(payment - val_90 - val_60)} of the 30 days balance, leaving R0 in 90+ and 60 days.",
        f"Deducted entirely from the Current month ({rand_fmt(val_curr)}) because recent sales take priority.",
        f"Deducted equally by subtracting {rand_fmt(payment // 4)} from each of the four columns.",
        f"Held in a suspense account until the debtor instructs which invoices to settle.",
    ]
    ans_idx = 0

    worked = (
        f"**Applying the FIFO Rule to Debtor Payments ({biz})**\n\n"
        f"- **FIFO Rule**: In the absence of specific allocation instructions, payments received are credited against the **oldest outstanding debts first**.\n"
        f"- **Allocation of {rand_fmt(payment)} Payment**:\n"
        f"  1. **90+ Days (`{rand_fmt(val_90)}`)**: Settle `{rand_fmt(val_90)}` $\\rightarrow$ Remaining in 90+ days = **R0**.\n"
        f"     * Remaining payment: `{rand_fmt(payment)} - {rand_fmt(val_90)} = {rand_fmt(payment - val_90)}`\n"
        f"  2. **60 Days (`{rand_fmt(val_60)}`)**: Settle `{rand_fmt(val_60)}` $\\rightarrow$ Remaining in 60 days = **R0**.\n"
        f"     * Remaining payment: `{rand_fmt(payment - val_90)} - {rand_fmt(val_60)} = {rand_fmt(payment - val_90 - val_60)}`\n"
        f"  3. **30 Days (`{rand_fmt(val_30)}`)**: Settle `{rand_fmt(payment - val_90 - val_60)}` $\\rightarrow$ Remaining in 30 days = **{rand_fmt(val_30 - (payment - val_90 - val_60))}**.\n"
        f"  4. **Current (`{rand_fmt(val_curr)}`)**: Unaffected = **{rand_fmt(val_curr)}**."
    )

    hints = make_hints(
        "Under FIFO (First-In, First-Out), which debts are settled first: the oldest (90+ days) or the newest (Current)?",
        "Oldest debts are settled first! Clear 90+ days completely, then 60 days completely, and apply any remainder to 30 days.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(
        r, business_name=biz, debtor_name=debtor,
        total_balance=(val_curr + val_30 - (payment - val_90 - val_60)),
        credit_limit=20000,
        val_curr=val_curr,
        val_30=val_30 - (payment - val_90 - val_60),
        val_60=0,
        val_90=0
    )
    return finish("08_recording_credits_payments_fifo_rule", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Recording returns / allowances in the month of return."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    month, prev_month, _ = pick(r, MONTHS_SEQUENCE)
    ret_amt = r.randint(15, 45) * 100

    q_text = (
        f"Debtor **{debtor}** purchased goods in {prev_month}. In {month}, {debtor} returned defective items worth **{rand_fmt(ret_amt)}** "
        f"and was issued a credit note recorded in the Debtors Allowances Journal (DAJ). "
        f"In which aging column of {month}'s Debtors Age Analysis is this credit note allocated?"
    )

    options = [
        f"Allocated against the specific month in which the original sale took place ({prev_month} / 30-day bucket), or applied against the oldest unpaid balance under the business credit policy.",
        f"Recorded only as an expense in the Trading Account without altering the customer's age analysis.",
        f"Added to the Current column as an increase in trade debt.",
        f"Transferred to Creditors Control as a purchase discount.",
    ]
    ans_idx = 0

    worked = (
        f"**Allocation of Returns / Credit Notes ({biz})**\n\n"
        f"- When a credit note is issued in the **DAJ**, it reduces the customer's balance.\n"
        f"- **Matching Rule**:\n"
        f"  * A return directly offsets and cancels the specific invoice from which goods were returned.\n"
        f"  * Because the goods were purchased in **{prev_month}**, the `{rand_fmt(ret_amt)}` credit note reduces the **30-day balance** ({prev_month}'s unpaid invoices).\n"
        f"  * If not tied to a specific invoice, it is credited against the oldest balance under FIFO."
    )

    hints = make_hints(
        "Does a credit note cancel an old invoice or the current month's sales?",
        "A credit note cancels the specific invoice to which it relates (the 30-day debt from last month).",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor)
    return finish("09_recording_returns_allowances_in_age_analysis", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Proving the cross-cast total equality."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    c_val = r.randint(12, 25) * 1000
    d30 = r.randint(8, 16) * 1000
    d60 = r.randint(4, 9) * 1000
    d90 = r.randint(2, 6) * 1000
    tot = c_val + d30 + d60 + d90

    q_text = (
        f"The row for debtor **{debtor}** in the Debtors Age Analysis of **{biz}** shows:\n"
        f"- Current: **{rand_fmt(c_val)}**\n"
        f"- 30 days: **{rand_fmt(d30)}**\n"
        f"- 60 days: **{rand_fmt(d60)}**\n"
        f"- 90+ days: **{rand_fmt(d90)}**\n"
        f"What is the mathematical **cross-cast total balance** that must be reflected in the Total column and agree with {debtor}'s personal ledger balance?"
    )

    options = [
        f"{rand_fmt(tot)} (sum of all horizontal aging columns: {rand_fmt(c_val)} + {rand_fmt(d30)} + {rand_fmt(d60)} + {rand_fmt(d90)}).",
        f"{rand_fmt(c_val + d30)} (excluding older balances).",
        f"{rand_fmt(tot - d90)} (excluding the 90+ days balance).",
        f"{rand_fmt(tot * 2)} (double-entry addition).",
    ]
    ans_idx = 0

    worked = (
        f"**Proving the Cross-Cast Total ({biz} — {debtor})**\n\n"
        f"- **Cross-Casting Rule**: The total column of the Debtors Age Analysis must equal the exact horizontal sum of all period buckets:\n"
        f"  * Current: `{rand_fmt(c_val)}`\n"
        f"  * 30 days: `{rand_fmt(d30)}`\n"
        f"  * 60 days: `{rand_fmt(d60)}`\n"
        f"  * 90+ days: `{rand_fmt(d90)}`\n"
        f"  * **Total Balance Owed**: `{rand_fmt(c_val)} + {rand_fmt(d30)} + {rand_fmt(d60)} + {rand_fmt(d90)} = {rand_fmt(tot)}`\n"
        f"- This total must equal the closing balance on {debtor}'s monthly statement and their account in the Debtors Ledger."
    )

    hints = make_hints(
        "How do you cross-cast a row in a spreadsheet or age analysis table?",
        "Simply add the values across all horizontal columns to find the total balance owed.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(
        r, business_name=biz, debtor_name=debtor, total_balance=tot, credit_limit=tot + 5000,
        val_curr=c_val, val_30=d30, val_60=d60, val_90=d90
    )
    return finish("10_proving_cross_cast_total_equality", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: AGE ANALYSIS TABLE COMPILATION & BREAKDOWN
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Compiling multi-debtor age analysis summary schedule."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    tot_d1 = 15000
    tot_d2 = 25000
    tot_d3 = 35000
    grand_tot = tot_d1 + tot_d2 + tot_d3

    q_text = (
        f"The summary Debtors Age Analysis schedule of **{biz}** contains three credit customers:\n"
        f"- Debtor A (Current: R10 000, 30d: R5 000): Total = **{rand_fmt(tot_d1)}**\n"
        f"- Debtor B (Current: R12 000, 30d: R8 000, 60d: R5 000): Total = **{rand_fmt(tot_d2)}**\n"
        f"- Debtor C (Current: R15 000, 30d: R10 000, 60d: R6 000, 90d+: R4 000): Total = **{rand_fmt(tot_d3)}**\n"
        f"What is the **Grand Total of the Debtors Book**, and what account in the General Ledger must this schedule agree with?"
    )

    options = [
        f"{rand_fmt(grand_tot)} agreeing perfectly with the closing balance of the Debtors Control Account in the General Ledger.",
        f"{rand_fmt(grand_tot)} agreeing with the Bank Account balance in the General Ledger.",
        f"{rand_fmt(tot_d1 + tot_d2)} agreeing with the Creditors Control Account.",
        f"{rand_fmt(grand_tot - 4000)} agreeing with the Sales Account.",
    ]
    ans_idx = 0

    worked = (
        f"**Multi-Debtor Summary Schedule ({biz})**\n\n"
        f"- **Grand Total Calculation**:\n"
        f"  * Debtor A: `{rand_fmt(tot_d1)}`\n"
        f"  * Debtor B: `{rand_fmt(tot_d2)}`\n"
        f"  * Debtor C: `{rand_fmt(tot_d3)}`\n"
        f"  * **Grand Total of Debtors Book**: `{rand_fmt(tot_d1)} + {rand_fmt(tot_d2)} + {rand_fmt(tot_d3)} = {rand_fmt(grand_tot)}`.\n"
        f"- **Reconciliation Link**: The sum of all customer rows on the Debtors Age Analysis must agree with the **Debtors List total** and the **Debtors Control Account [B4]** in the General Ledger."
    )

    hints = make_hints(
        "Sum the balances of all customers in the age analysis schedule. Which General Ledger control account matches this total?",
        "Combine the given figures carefully according to the accounting formula.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, total_balance=grand_tot)
    return finish("11_compiling_multi_debtor_age_analysis_summary", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Calculating percentage of total debt in each aging category."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    total_debt = 100000
    c_val = 50000
    d30 = 25000
    d60 = 15000
    d90 = 10000

    q_text = (
        f"**{biz}**'s debtor book totals **{rand_fmt(total_debt)}**. The aging schedule reflects:\n"
        f"- Current: **{rand_fmt(c_val)}**\n"
        f"- 30 days: **{rand_fmt(d30)}**\n"
        f"- 60 days: **{rand_fmt(d60)}**\n"
        f"- 90+ days: **{rand_fmt(d90)}**\n"
        f"What percentage of the total debtor book is **violating the 30-day credit policy** (older than 30 days)?"
    )

    options = [
        f"50% ({rand_fmt(d30 + d60 + d90)} / {rand_fmt(total_debt)} × 100: combining 30d, 60d, and 90+ days).",
        f"25% (only the 30 days category).",
        f"10% (only the 90+ days category).",
        f"75% (combining Current and 30 days).",
    ]
    ans_idx = 0

    pct_overdue = int(round(((d30 + d60 + d90) / total_debt) * 100))

    worked = (
        f"**Percentage Analysis of Debtor Book Aging ({biz})**\n\n"
        f"- Total Debt: `{rand_fmt(total_debt)}`\n"
        f"- **Allowed Under 30-Day Policy**: Current (`{rand_fmt(c_val)}`) = **50%**.\n"
        f"- **Overdue Balances (Violating 30-Day Terms)**:\n"
        f"  * 30 days: `{rand_fmt(d30)}` (25%)\n"
        f"  * 60 days: `{rand_fmt(d60)}` (15%)\n"
        f"  * 90+ days: `{rand_fmt(d90)}` (10%)\n"
        f"  * **Total Overdue**: `{rand_fmt(d30 + d60 + d90)}`\n"
        f"- **Percentage Overdue**: `({rand_fmt(d30 + d60 + d90)} / {rand_fmt(total_debt)}) \\times 100 = {pct_overdue}%`.\n"
        f"- **Diagnosis**: Half of the business's trade credit is overdue, creating severe working capital risk!"
    )

    hints = make_hints(
        "Under 30-day terms, any debt in 30 days, 60 days, or 90+ days is past due. Sum them and calculate the percentage.",
        f"Evaluate Overdue = {rand_fmt(d30)} + {rand_fmt(d60)} + {rand_fmt(d90)} = {rand_fmt(d30 + d60 + d90)} out of {rand_fmt(total_debt)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(
        r, business_name=biz, total_balance=total_debt,
        val_curr=c_val, val_30=d30, val_60=d60, val_90=d90
    )
    return finish("12_calculating_percentage_in_each_aging_category", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Identifying debtors adhering to credit terms vs defaulting."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Reviewing the age analysis of **{biz}** (where credit terms are 30 days net):\n"
        f"- Debtor A owes R20 000: Current R20 000, 30d: R0, 60d: R0, 90d+: R0\n"
        f"- Debtor B owes R30 000: Current R5 000, 30d: R10 000, 60d: R15 000, 90d+: R0\n"
        f"How should the credit manager evaluate each debtor's performance?"
    )

    options = [
        "Debtor A is an exemplary customer adhering strictly to 30-day terms; Debtor B is defaulting, with 50% (R15 000) of their debt residing in the 60-day overdue category.",
        "Both Debtor A and Debtor B are defaulting because they have outstanding balances.",
        "Debtor B is performing better because their total purchases are higher than Debtor A.",
        "Debtor A must be handed over to attorneys immediately.",
    ]
    ans_idx = 0

    worked = (
        f"**Evaluating Customer Credit Compliance ({biz})**\n\n"
        f"- **Debtor A (Current: R20 000, 100% Current)**:\n"
        f"  * Complies 100% with credit terms.\n"
        f"  * Action: Maintain account, consider extending higher credit limits or prompt payment settlement discounts.\n"
        f"- **Debtor B (Current: R5 000, 30d: R10 000, 60d: R15 000)**:\n"
        f"  * Violates credit terms: R15 000 is 60 days overdue, and R10 000 is 30 days overdue.\n"
        f"  * Action: Issue a formal Letter of Demand, charge overdue interest, and withhold further credit sales until settled."
    )

    hints = make_hints(
        "Look at which column each customer's balance sits in: Current vs 60 days.",
        "Debtor A has 100% in Current (compliant). Debtor B has money sitting in 60 days (defaulting).",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r)
    return finish("13_identifying_debtors_adhering_vs_defaulting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Identifying debtors who have exceeded approved credit limits."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    limit = r.choice([30000, 40000, 50000])
    curr = limit - 5000
    overdue = r.randint(10, 18) * 1000
    tot_bal = curr + overdue
    excess = tot_bal - limit

    q_text = (
        f"In the Debtors Age Analysis of **{biz}**, customer **{debtor}** has an approved **Credit Limit of {rand_fmt(limit)}**, "
        f"but currently carries a total balance of **{rand_fmt(tot_bal)}** (Current: {rand_fmt(curr)}, 60 days: {rand_fmt(overdue)}). "
        f"What serious control failure does this indicate, and what immediate action is required?"
    )

    options = [
        f"{debtor} exceeded their credit limit by {rand_fmt(excess)}; the sales department failed to block credit orders; credit sales to {debtor} must be frozen immediately until the balance is brought below {rand_fmt(limit)}.",
        f"{debtor} should be granted a 20% trade discount on all future orders.",
        f"The credit limit should automatically be increased to {rand_fmt(tot_bal * 2)} without checking credit history.",
        f"The excess of {rand_fmt(excess)} must be transferred to Creditors Control.",
    ]
    ans_idx = 0

    worked = (
        f"**Breach of Credit Limit ({biz} — {debtor})**\n\n"
        f"- Approved Credit Limit: `{rand_fmt(limit)}`\n"
        f"- Current Total Balance Owed: `{rand_fmt(tot_bal)}`\n"
        f"- **Excess Over Limit**: `{rand_fmt(tot_bal)} - {rand_fmt(limit)} = {rand_fmt(excess)}`\n"
        f"- **Internal Control Failure**: Sales clerks processed new orders without checking credit status or system credit blocks.\n"
        f"- **Immediate Action**:\n"
        f"  1. Freeze the account immediately on the billing system (Stop Supply).\n"
        f"  2. Demand immediate payment of at least `{rand_fmt(excess + overdue)}` before releasing any new goods."
    )

    hints = make_hints(
        f"Compare the customer's total balance ({rand_fmt(tot_bal)}) with their approved credit limit ({rand_fmt(limit)}).",
        f"The customer exceeded their limit by {rand_fmt(excess)}. Freeze their account and stop further credit sales.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(
        r, business_name=biz, debtor_name=debtor,
        total_balance=tot_bal, credit_limit=limit,
        val_curr=curr, val_30=0, val_60=overdue, val_90=0
    )
    return finish("14_identifying_debtors_exceeding_credit_limits", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Identifying debtors whose accounts must be frozen (stop-supply)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    d90_bal = r.randint(8, 22) * 1000

    q_text = (
        f"Customer **{debtor}**'s account with **{biz}** reflects an unpaid balance of **{rand_fmt(d90_bal)}** in the **90+ DAYS category**. "
        f"Multiple phone reminders and statements have been ignored. What is the standard credit control policy for accounts in this stage?"
    )

    options = [
        "Place the account on immediate 'Stop Supply' (freeze all credit sales), send a final 7-day Letter of Demand, and prepare for legal handover or debt collection agency recovery.",
        "Offer the debtor an additional 90 days of interest-free credit.",
        "Deliver additional merchandise on credit to encourage customer loyalty.",
        "Delete the customer's records from the Debtors Ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Stop-Supply Protocol for Chronic Default ({biz} — {debtor})**\n\n"
        f"- **Debts older than 90 days** carry an extremely high risk of becoming permanent Bad Debts.\n"
        f"- Continuing to sell goods on credit to {debtor} merely compounds the business's financial loss.\n"
        f"- **Mandatory 3-Step Protocol**:\n"
        f"  1. **Stop Supply**: Flag the debtor's account in the ERP system to prevent dispatch of any orders on credit.\n"
        f"  2. **Final Notice**: Issue a formal registered Letter of Demand giving 7 days to pay or sign an Acknowledgment of Debt.\n"
        f"  3. **Legal Handover**: Hand the file to collection attorneys and register a default on the Credit Bureau."
    )

    hints = make_hints(
        "Should a business keep delivering goods on credit to a customer who hasn't paid in over 90 days?",
        "No! Place the account on 'Stop Supply' (freeze credit), demand immediate payment, and prepare for legal action.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=3, debtor_name=debtor, overdue_days=95, amount_overdue=d90_bal)
    return finish("15_identifying_debtors_for_stop_supply", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Calculating average collection period for the debtor book."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    # Average debtors / Credit sales * 365
    credit_sales = 730000  # 730000 / 365 = 2000 per day
    avg_debtors = r.choice([80000, 96000, 110000, 120000])
    collection_days = int(round((avg_debtors / credit_sales) * 365))

    q_text = (
        f"At financial year-end, **{biz}**'s records show:\n"
        f"- Total Credit Sales: **{rand_fmt(credit_sales)}**\n"
        f"- Average Debtors Control balance: **{rand_fmt(avg_debtors)}**\n"
        f"Calculate the **Debtors Collection Period (Average Collection Period)** in days."
    )

    options = [
        f"{collection_days} days ($\\text{{Average Debtors}} / \\text{{Credit Sales}} \\times 365$).",
        f"{int(round((credit_sales / avg_debtors)))} days.",
        f"{int(round((avg_debtors / credit_sales) * 100))} days.",
        f"30 days (standard statutory assumption).",
    ]
    ans_idx = 0

    worked = (
        f"**Calculating Debtors Collection Period ({biz})**\n\n"
        f"- **Formula**:\n"
        f"  `$\\text{{Debtors Collection Period}} = \\frac{{\\text{{Average Debtors}}}}{{\\text{{Credit Sales}}}} \\times 365$`\n"
        f"- **Calculation**:\n"
        f"  `$\\text{{Collection Period}} = \\frac{{{rand_fmt(avg_debtors)}}}{{{rand_fmt(credit_sales)}}} \\times 365 = {collection_days} \\text{{ days}}$`\n"
        f"- On average, it takes `{collection_days}` days for {biz} to collect cash from its credit customers."
    )

    hints = make_hints(
        "Formula: (Average Debtors / Credit Sales) x 365 days.",
        f"Evaluate Divide {rand_fmt(avg_debtors)} by {rand_fmt(credit_sales)} and multiply by 365 days carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=collection_days)
    return finish("16_calculating_average_debtors_collection_period", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Comparing average collection period against credit terms."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    actual_days = r.choice([48, 52, 58, 64])
    allowed_terms = 30
    delay = actual_days - allowed_terms

    q_text = (
        f"**{biz}** allows credit terms of **{allowed_terms} days**. The annual financial indicators reveal an actual "
        f"**Debtors Collection Period of {actual_days} days**. "
        f"Interpret this result and evaluate its financial implications for the partnership."
    )

    options = [
        f"Unfavourable: On average, debtors are taking {delay} days longer than the agreed {allowed_terms}-day terms to settle, locking up working capital, increasing overdraft interest, and elevating the risk of bad debts.",
        f"Favourable: Because customers take {actual_days} days, the business earns higher sales commission.",
        f"Acceptable: Any collection period under 90 days meets South African curriculum benchmarks.",
        f"Unfavourable: It indicates that creditors are demanding payment {delay} days too early.",
    ]
    ans_idx = 0

    worked = (
        f"**Interpreting Collection Period vs Credit Terms ({biz})**\n\n"
        f"- Agreed Credit Terms: `{allowed_terms} days`\n"
        f"- Actual Collection Period: `{actual_days} days`\n"
        f"- **Performance Gap**: `{actual_days} - {allowed_terms} = {delay} \\text{{ days overdue on average}}`.\n"
        f"- **Evaluation**: Highly **UNFAVOURABLE**.\n"
        f"- **Impact**:\n"
        f"  * Cash is locked up in unpaid customer accounts for an extra `{delay}` days.\n"
        f"  * {biz} may struggle to pay its own suppliers on time (straining supplier credit ratings).\n"
        f"  * The business is forced to use an expensive bank overdraft to bridge the cash flow gap."
    )

    hints = make_hints(
        f"Compare actual collection time ({actual_days} days) with the allowed credit policy ({allowed_terms} days).",
        f"Taking {actual_days} days when 30 days is allowed means customers are {delay} days late on average, hurting cash flow.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=actual_days)
    return finish("17_comparing_collection_period_against_credit_terms", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Settlement discount policy mechanics to accelerate receipts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inv_amt = r.choice([20000, 30000, 40000])
    disc_pct = 5
    disc_val = int(round(inv_amt * (disc_pct / 100)))
    net_pay = inv_amt - disc_val

    q_text = (
        f"To accelerate cash inflows from slow-paying debtors, **{biz}** introduces a credit policy: **'5% discount if paid within 15 days, net 30 days'**. "
        f"Customer N. Sithole, who bought merchandise for **{rand_fmt(inv_amt)}**, pays on day 12. "
        f"How is this payment and discount recorded in the **Cash Receipts Journal (CRJ)**?"
    )

    options = [
        f"CRJ Bank column: {rand_fmt(net_pay)}; Discount Allowed column: {rand_fmt(disc_val)}; Debtors Control column: {rand_fmt(inv_amt)}.",
        f"CRJ Bank column: {rand_fmt(inv_amt)}; Discount Allowed column: R0; Debtors Control column: {rand_fmt(inv_amt)}.",
        f"CRJ Bank column: {rand_fmt(net_pay)}; Sales column: {rand_fmt(net_pay)}.",
        f"General Journal: Debit Bank {rand_fmt(net_pay)}, Credit Debtors Control {rand_fmt(net_pay)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Settlement Discount Allowed ({biz})**\n\n"
        f"- Invoice Amount: `{rand_fmt(inv_amt)}`\n"
        f"- 5% Early Settlement Discount: `{disc_pct}% of {rand_fmt(inv_amt)} = {rand_fmt(disc_val)}`\n"
        f"- Cash Collected (Bank): `{rand_fmt(inv_amt)} - {rand_fmt(disc_val)} = {rand_fmt(net_pay)}`\n"
        f"- **CRJ Entry**:\n"
        f"  * **Bank**: `{rand_fmt(net_pay)}` (actual cash received)\n"
        f"  * **Discount Allowed**: `{rand_fmt(disc_val)}` (operating expense / discount incentive)\n"
        f"  * **Debtors Control**: `{rand_fmt(inv_amt)}` (clearing the full invoice in the Debtors Ledger)."
    )

    hints = make_hints(
        "How much cash was actually received, and how much debt is cleared from the customer's account?",
        f"Evaluate Cash received = {rand_fmt(net_pay)}, Discount = {rand_fmt(disc_val)}, Total Debt cleared carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz)
    return finish("18_settlement_discount_policy_mechanics", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Tracking discount abuse: unearned settlement discount."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    inv_amt = 10000
    disc_deducted = 500  # 5%
    cash_paid = inv_amt - disc_deducted
    pay_day = 42  # paid on day 42 (terms were 15 days)

    q_text = (
        f"Debtor **{debtor}** was invoiced for **{rand_fmt(inv_amt)}** under terms: '5% discount if paid within 15 days'. "
        f"{debtor} pays by EFT on **Day {pay_day}** (well past the 15-day discount window), but unlawfully deducts the **{rand_fmt(disc_deducted)}** discount, "
        f"depositing only **{rand_fmt(cash_paid)}**. How should the credit controller respond?"
    )

    options = [
        f"Disallow the {rand_fmt(disc_deducted)} unearned discount, notify {debtor} in writing that the discount window expired on Day 15, and leave the {rand_fmt(disc_deducted)} outstanding on {debtor}'s account.",
        f"Allow the {rand_fmt(disc_deducted)} discount anyway to preserve good customer relations.",
        f"Cancel the entire sale and refund the {rand_fmt(cash_paid)} to the debtor.",
        f"Report the debtor to the police for criminal fraud.",
    ]
    ans_idx = 0

    worked = (
        f"**Handling Unearned / Abused Settlement Discount ({biz} — {debtor})**\n\n"
        f"- **The Violation**: {debtor} paid on Day `{pay_day}`, violating the 15-day discount condition.\n"
        f"- The `{rand_fmt(disc_deducted)}` was **unearned** and illegally deducted.\n"
        f"- **Correct Procedure**:\n"
        f"  1. Record the actual cash received (`{rand_fmt(cash_paid)}`) in the CRJ Bank and Debtors Control columns (with R0 in Discount Allowed).\n"
        f"  2. Leave `{rand_fmt(disc_deducted)}` as an outstanding balance in {debtor}'s account.\n"
        f"  3. Dispatch an immediate letter/statement demanding payment of the unpaid `{rand_fmt(disc_deducted)}` balance."
    )

    hints = make_hints(
        "Is a customer entitled to deduct a prompt payment discount if they paid 42 days later instead of 15 days?",
        "No! The discount was unearned. Do not grant the discount, and demand payment of the deducted shortfall.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor)
    return finish("19_tracking_discount_abuse_unearned_discount", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Reversing unauthorized discounts taken."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    disc_val = r.choice([250, 450, 600, 850])

    q_text = (
        f"An accounts clerk at **{biz}** mistakenly credited debtor **{debtor}** with **{rand_fmt(disc_val)}** discount allowed in the CRJ, "
        f"even though {debtor} paid 30 days late. Management instructs that this unauthorized discount be **reversed**. "
        f"What is the required General Journal entry?"
    )

    options = [
        f"Debit Debtors Control (and {debtor} in Debtors Ledger) {rand_fmt(disc_val)}; Credit Discount Allowed {rand_fmt(disc_val)}.",
        f"Debit Discount Allowed {rand_fmt(disc_val)}; Credit Debtors Control {rand_fmt(disc_val)}.",
        f"Debit Bank {rand_fmt(disc_val)}; Credit Discount Allowed {rand_fmt(disc_val)} in the CPJ.",
        f"Debit Bad Debts {rand_fmt(disc_val)}; Credit Debtors Control {rand_fmt(disc_val)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Reversing Unauthorized Discount Allowed ({biz})**\n\n"
        f"- **Original Mistaken Entry (in CRJ)**:\n"
        f"  * Discount Allowed was debited (`+{rand_fmt(disc_val)}` expense).\n"
        f"  * Debtors Control was credited (`-{rand_fmt(disc_val)}` asset reduction).\n"
        f"- **Reversal Entry (in General Journal)**:\n"
        f"  * **Debit**: `Debtors Control / {debtor} (DL)` — `{rand_fmt(disc_val)}` (reinstating the debt).\n"
        f"  * **Credit**: `Discount Allowed` — `{rand_fmt(disc_val)}` (cancelling the expense)."
    )

    hints = make_hints(
        "To reverse a discount allowed, do you increase or decrease the customer's debt?",
        "Debit Debtors Control (increasing the customer's debt) and Credit Discount Allowed (cancelling the expense).",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor)
    return finish("20_reversing_unauthorized_discounts_taken", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: OVERDUE INTEREST, COLLECTION PROCEDURES & LEGAL ACTIONS
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Calculating interest on overdue debtor accounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    overdue_bal = r.choice([16000, 24000, 32000])
    annual_rate = r.choice([12, 15, 18])
    overdue_months = r.choice([2, 3])
    interest = int(round(overdue_bal * (annual_rate / 100) * (overdue_months / 12)))

    q_text = (
        f"Customer **{debtor}** has an overdue balance of **{rand_fmt(overdue_bal)}** in the 60/90-day categories of **{biz}**'s age analysis. "
        f"Under the signed credit contract, interest is charged at **{annual_rate}% per annum** on overdue accounts. "
        f"Calculate the interest to be charged for the **{overdue_months} overdue months**."
    )

    options = [
        f"{rand_fmt(interest)} ($\\text{{Overdue Principal}} \\times {annual_rate}\\% \\times {overdue_months}/12$).",
        f"{rand_fmt(int(round(overdue_bal * (annual_rate / 100))))} (annual interest without pro-rating).",
        f"{rand_fmt(interest * 2)} (compound daily calculation).",
        f"{rand_fmt(int(round(overdue_bal * 0.05)))} (flat 5% penalty).",
    ]
    ans_idx = 0

    worked = (
        f"**Calculating Overdue Interest ({biz} — {debtor})**\n\n"
        f"- Overdue Principal ($P$): `{rand_fmt(overdue_bal)}`\n"
        f"- Interest Rate ($r$): `{annual_rate}%` p.a.\n"
        f"- Overdue Time ($t$): `{overdue_months} / 12` years\n"
        f"- **Calculation**:\n"
        f"  `$\\text{{Interest}} = {rand_fmt(overdue_bal)} \\times \\frac{{{annual_rate}}}{{100}} \\times \\frac{{{overdue_months}}}{{12}} = {rand_fmt(interest)}$`."
    )

    hints = make_hints(
        f"Formula: Principal x (Rate / 100) x ({overdue_months} / 12).",
        f"Evaluate Multiply {rand_fmt(overdue_bal)} by {annual_rate}% by {overdue_months}/12 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=2, debtor_name=debtor, amount_overdue=overdue_bal)
    return finish("21_calculating_interest_on_overdue_debtor_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Journal entry to charge overdue interest."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    int_amt = r.randint(450, 1450)

    q_text = (
        f"Following the month-end age analysis review, **{biz}** charges **{rand_fmt(int_amt)}** interest to debtor **{debtor}** "
        f"for late payment. What is the correct entry in the **General Journal (GJ)**?"
    )

    options = [
        f"Debit Debtors Control (and {debtor} in Debtors Ledger) {rand_fmt(int_amt)}; Credit Interest on Overdue Debtors / Interest Income {rand_fmt(int_amt)}.",
        f"Debit Interest Expense {rand_fmt(int_amt)}; Credit Debtors Control {rand_fmt(int_amt)}.",
        f"Debit Bank {rand_fmt(int_amt)}; Credit Debtors Control {rand_fmt(int_amt)} in the CRJ.",
        f"Debit Debtors Control {rand_fmt(int_amt)}; Credit Bank Charges {rand_fmt(int_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Journal Entry for Charging Overdue Interest ({biz})**\n\n"
        f"- **Impact**: Charging interest increases the amount {debtor} owes to {biz} (Asset increase), and earns income for the business.\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: `Debtors Control / {debtor} (DL)` — `{rand_fmt(int_amt)}` (Asset Dr increases debt).\n"
        f"  * **Credit**: `Interest on Overdue Debtors / Interest Income` — `{rand_fmt(int_amt)}` (Operating/Finance Income Cr increases profit)."
    )

    hints = make_hints(
        "Does charging interest make the customer owe more or less money? Is interest earned an income or an expense?",
        "It increases the debtor's debt (Debit Debtors Control) and increases revenue (Credit Interest Income).",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=2, debtor_name=debtor, amount_overdue=int_amt)
    return finish("22_journal_entry_to_charge_overdue_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Staged collection escalation: Level 1 (30 days reminder)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    amt_30 = r.randint(6, 18) * 1000

    q_text = (
        f"In the Debtors Age Analysis of **{biz}**, debtor **{debtor}** has an outstanding balance of **{rand_fmt(amt_30)}** "
        f"in the **30-DAY CATEGORY** (just past the 30-day term). What is the appropriate **Level 1** collection action?"
    )

    options = [
        "Dispatch an automated monthly statement accompanied by a friendly courtesy SMS/email reminder drawing attention to the outstanding balance.",
        "Immediately summon the debtor to the High Court and seize personal assets.",
        "Write off the R" + str(amt_30) + " as a Bad Debt in the General Journal.",
        "Publish the customer's name in the local community newspaper.",
    ]
    ans_idx = 0

    worked = (
        f"**Level 1 Escalation: Courtesy Reminder ({biz} — {debtor})**\n\n"
        f"- **Category**: 30 days past invoice date.\n"
        f"- **Objective**: Maintain goodwill while prompting action.\n"
        f"- **Action Required**:\n"
        f"  1. Dispatch the monthly statement showing the breakdown.\n"
        f"  2. Send an automated courteous email or SMS reminder.\n"
        f"  3. Assume the delay is an oversight or processing lag rather than intentional default."
    )

    hints = make_hints(
        "When a customer is only slightly past the 30-day mark, should you take legal action or send a friendly reminder?",
        "Send a friendly statement and courtesy SMS/email reminder to maintain customer relationships.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=1, debtor_name=debtor, overdue_days=35, amount_overdue=amt_30)
    return finish("23_staged_escalation_level_one_thirty_days_reminder", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Staged collection escalation: Level 2 (60 days demand & interest)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    amt_60 = r.randint(12, 28) * 1000

    q_text = (
        f"Debtor **{debtor}** has ignored the initial reminder, and their balance of **{rand_fmt(amt_60)}** has migrated "
        f"into the **60-DAY CATEGORY** on **{biz}**'s age analysis. What is the formal **Level 2** collection escalation step?"
    )

    options = [
        "Place a personal telephone call from the credit controller, issue a formal Letter of Demand giving 14 days to settle, charge overdue interest, and warn that credit facilities will be suspended.",
        "Send a formal apology letter offering the overdue debtor a 50% prompt-settlement discount to encourage partial repayment.",
        "Transfer the overdue customer balance to Creditors Control as a permanent trade allowance and close the debtor account.",
        "Take no collection action at all until the overdue balance reaches 180 days, then write it off automatically as bad debt.",
    ]
    ans_idx = 0

    worked = (
        f"**Level 2 Escalation: Formal Demand & Interest ({biz} — {debtor})**\n\n"
        f"- **Category**: 60 days overdue.\n"
        f"- **Objective**: Firm escalation before default hardens.\n"
        f"- **Action Required**:\n"
        f"  1. Direct telephonic call by the credit manager to establish reasons for non-payment.\n"
        f"  2. Issue a formal written **Letter of Demand** giving 14 days to pay.\n"
        f"  3. Charge contractual **overdue interest** via the General Journal.\n"
        f"  4. Warn that future orders will be placed on hold if payment is not received."
    )

    hints = make_hints(
        "When an account reaches 60 days overdue, what firmer steps are taken beyond a simple automated email?",
        "Make a phone call, issue a formal Letter of Demand, charge overdue interest, and warn of credit suspension.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=2, debtor_name=debtor, overdue_days=65, amount_overdue=amt_60)
    return finish("24_staged_escalation_level_two_sixty_days_demand", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Staged collection escalation: Level 3 (90 days stop-supply)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    amt_90 = r.randint(15, 35) * 1000

    q_text = (
        f"Customer **{debtor}**'s account of **{rand_fmt(amt_90)}** is now in the **90-DAY CATEGORY** of **{biz}**'s age analysis. "
        f"What decisive managerial action defines **Level 3** escalation?"
    )

    options = [
        "Impose a strict Stop-Supply order (freeze the account), deliver a final 7-day registered notice of legal action, and offer a structured Acknowledgment of Debt (AOD) repayment plan as a last resort before attorney handover.",
        "Grant the defaulting customer an emergency cash loan from Petty Cash to settle their overdue trade account.",
        "Double the customer's monthly credit limit immediately to help them purchase more inventory and trade out of difficulty.",
        "Ignore the overdue 90-day balance completely and stop sending monthly customer statements to avoid legal confrontation.",
    ]
    ans_idx = 0

    worked = (
        f"**Level 3 Escalation: Stop-Supply & Final Notice ({biz} — {debtor})**\n\n"
        f"- **Category**: 90 days overdue (critical danger zone).\n"
        f"- **Action Required**:\n"
        f"  1. **Stop Supply**: Immediately lock the customer account so warehouse staff cannot pick or dispatch new orders on credit.\n"
        f"  2. **Final Notice**: Registered final demand giving 7 days before handover to collection attorneys.\n"
        f"  3. **AOD Negotiation**: If the debtor is experiencing genuine temporary distress, sign a legally binding **Acknowledgment of Debt (AOD)** with fixed weekly/monthly installments."
    )

    hints = make_hints(
        "At 90 days overdue, how do you stop further losses while giving a final opportunity to settle before going to court?",
        "Enforce Stop Supply (freeze account), send a final 7-day demand, or negotiate a signed Acknowledgment of Debt (AOD).",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=3, debtor_name=debtor, overdue_days=95, amount_overdue=amt_90)
    return finish("25_staged_escalation_level_three_ninety_days_stop_supply", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_and_purpose_of_debtors_age_analysis": arch_01,
    "02_standard_aging_time_buckets": arch_02,
    "03_credit_agreement_baseline_terms_and_limits": arch_03,
    "04_the_hidden_costs_of_selling_on_credit": arch_04,
    "05_impact_of_vat_on_debtor_management_invoice_basis": arch_05,
    "06_preparation_mechanics_starting_with_previous_balance": arch_06,
    "07_recording_monthly_debits_in_age_analysis": arch_07,
    "08_recording_credits_payments_fifo_rule": arch_08,
    "09_recording_returns_allowances_in_age_analysis": arch_09,
    "10_proving_cross_cast_total_equality": arch_10,
    "11_compiling_multi_debtor_age_analysis_summary": arch_11,
    "12_calculating_percentage_in_each_aging_category": arch_12,
    "13_identifying_debtors_adhering_vs_defaulting": arch_13,
    "14_identifying_debtors_exceeding_credit_limits": arch_14,
    "15_identifying_debtors_for_stop_supply": arch_15,
    "16_calculating_average_debtors_collection_period": arch_16,
    "17_comparing_collection_period_against_credit_terms": arch_17,
    "18_settlement_discount_policy_mechanics": arch_18,
    "19_tracking_discount_abuse_unearned_discount": arch_19,
    "20_reversing_unauthorized_discounts_taken": arch_20,
    "21_calculating_interest_on_overdue_debtor_accounts": arch_21,
    "22_journal_entry_to_charge_overdue_interest": arch_22,
    "23_staged_escalation_level_one_thirty_days_reminder": arch_23,
    "24_staged_escalation_level_two_sixty_days_demand": arch_24,
    "25_staged_escalation_level_three_ninety_days_stop_supply": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

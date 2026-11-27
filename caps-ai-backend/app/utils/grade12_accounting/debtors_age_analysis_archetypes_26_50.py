"""Grade 12 Accounting: Debtors Age Analysis — Archetypes 26 to 50.

Covers:
- 26–30: Collection Period Metrics & VAT Cash Flow Impact (Collection period, comparing vs terms, VAT on invoice basis).
- 31–35: Bad Debts & Provision for Bad Debts (Aging-weighted provision, adjustment, net debtors, overdraft interest drain).
- 36–45: Legal Compliance (NCA), Internal Controls & Fraud Prevention (Vetting, reckless lending, segregation of duties, lapping).
- 46–50: Multi-Debtor Reconstruction, Audit Verification, Strategic Policy Overhaul & Master Cases.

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
# 26–30: COLLECTION PERIOD METRICS & VAT CASH FLOW IMPACT
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Calculating Debtors Collection Period in days."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    credit_sales = r.randint(24, 48) * 100000
    debtors_open = r.randint(250, 480) * 1000
    debtors_close = r.randint(280, 520) * 1000
    avg_debtors = (debtors_open + debtors_close) / 2.0

    days = round((avg_debtors / credit_sales) * 365, 1)

    q_text = (
        f"The accounting records of **{company}** reflect the following figures for the year:\n"
        f"• Credit Sales: {rand_fmt(credit_sales)}\n"
        f"• Trade Debtors at beginning of year: {rand_fmt(debtors_open)}\n"
        f"• Trade Debtors at end of year: {rand_fmt(debtors_close)}\n\n"
        f"Calculate the **Debtors Collection Period in days** (using average debtors and 365 days)."
    )

    correct_str = f"{days} days"
    dist_1 = f"{round((debtors_close / credit_sales) * 365, 1)} days"
    dist_2 = f"{round((credit_sales / avg_debtors), 1)} days"
    dist_3 = f"{round((avg_debtors / credit_sales) * 30, 1)} days"

    options = [
        correct_str,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Collection Period Calculation:**\n"
        f"1. **Average Debtors** = ({rand_fmt(debtors_open)} + {rand_fmt(debtors_close)}) ÷ 2 = **{rand_fmt(avg_debtors)}**.\n"
        f"2. **Collection Period (Days)** = (Average Debtors ÷ Total Credit Sales) × 365\n"
        f"   = ({rand_fmt(avg_debtors)} ÷ {rand_fmt(credit_sales)}) × 365 = **{correct_str}**."
    )

    hints = make_hints(
        "Formula = (Average Debtors ÷ Credit Sales) × 365.",
        "Calculate Average Debtors first: (Opening + Closing) ÷ 2.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company, credit_terms=30, actual_days=int(round(days)))
    return finish("26_debtors_collection_period_formula", q_text, options, ans_idx, worked, hints, diag)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Comparing actual collection period against credit terms."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    credit_terms = 30
    actual_days = r.randint(48, 68)
    delay = actual_days - credit_terms

    q_text = (
        f"**{company}** grants customers credit terms of **{credit_terms} days net**. "
        f"However, the calculated Debtors Collection Period for the current year is **{actual_days} days**.\n\n"
        f"How should the credit manager interpret this result, and what is its operational consequence?"
    )

    options = [
        f"Debtors take an average of {delay} days longer than agreed to settle their debts; this cash lag forces the business to finance working capital with an overdraft.",
        f"Debtors are paying {delay} days faster than agreed, creating surplus cash reserves in the bank.",
        f"The collection period perfectly matches the agreed 30-day credit policy.",
        f"The collection period indicates that credit sales should be expanded by 50% immediately.",
    ]
    ans_idx = 0

    worked = (
        f"**Comparison with Credit Terms:**\n"
        f"• Agreed credit terms: {credit_terms} days\n"
        f"• Actual collection period: {actual_days} days\n"
        f"• **Collection Delay (Cash Gap)** = {actual_days} - {credit_terms} = **{delay} days overdue**.\n"
        f"• **Consequence:** Taking {actual_days} days to collect cash ties up liquidity, impairs the ability to pay creditors, and increases overdraft interest charges."
    )

    hints = make_hints(
        "Compare actual days (50+) to terms (30 days).",
        "Debtors taking longer than agreed terms creates a liquidity gap.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company, credit_terms=credit_terms, actual_days=actual_days)
    return finish("27_evaluating_collection_period_vs_terms", q_text, options, ans_idx, worked, hints, diag)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Formulating remedial operational measures to shorten debtor collection cycle."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The Chief Financial Officer of **{company}** noted that the debtors collection period has stretched "
        f"to 58 days, well beyond the 30-day policy ceiling.\n\n"
        f"Which combination of operational credit control measures should be implemented to shorten the collection period?"
    )

    options = [
        "Enforce strict credit limits, introduce a 5% prompt settlement discount for payment within 10 days, dispatch electronic statements promptly on the 25th, and immediately freeze accounts overdue by 60 days.",
        "Abolish all credit limits and allow customers 120 days to pay without interest.",
        "Refuse to send monthly statements to customers to save on administrative postage costs.",
        "Increase credit sales by 40% while halting all follow-up reminder calls.",
    ]
    ans_idx = 0

    worked = (
        f"**Remedial Measures for Debtors Collection:**\n"
        f"1. **Incentives:** Offer early settlement discounts (e.g. 5% within 10 days) to motivate prompt payments.\n"
        f"2. **Administration:** Dispatch statements earlier in the month and follow up telephonically.\n"
        f"3. **Enforcement:** Enforce credit limits and immediately stop supply on accounts exceeding 60 days.\n"
        f"4. **Vetting:** Tighten creditworthiness checks before opening new accounts."
    )

    hints = make_hints(
        "Effective credit control combines positive incentives (discounts) with firm enforcement (freezing overdue accounts).",
        "Prompt statements and early settlement discounts accelerate cash collections.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company)
    return finish("28_remedial_measures_shorten_collection", q_text, options, ans_idx, worked, hints, diag)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Analyzing the cash flow drain of paying 15% VAT on credit sales before cash is collected."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    credit_sales_excl = r.randint(40, 80) * 10000
    vat_output = int(round(credit_sales_excl * 0.15))
    credit_sales_incl = credit_sales_excl + vat_output

    q_text = (
        f"**{company}** is registered for VAT on the **invoice basis**. During the two-month VAT period, "
        f"the company made credit sales of {rand_fmt(credit_sales_excl)} (excluding VAT), on which output VAT "
        f"of **{rand_fmt(vat_output)}** was charged. However, customers have not yet paid for these goods.\n\n"
        f"What is the cash flow consequence of the **VAT invoice basis** under these circumstances?"
    )

    options = [
        f"The company is legally required to pay {rand_fmt(vat_output)} in Output VAT to SARS when the return is due, causing a serious cash drain because the VAT was paid out of the bank before any cash was collected from debtors.",
        f"SARS permits the company to withhold VAT payment indefinitely until all credit customers settle their debts in full.",
        f"The company receives a refund of {rand_fmt(vat_output)} from SARS to subsidize overdue debtors.",
        f"Output VAT is cancelled automatically and transferred to bad debts expense.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT Invoice Basis Cash Flow Drain:**\n"
        f"1. Under the **invoice basis** (standard for companies with turnover > R2.5m), VAT liability is triggered "
        f"the moment a tax invoice is issued, NOT when cash is received.\n"
        f"2. Output VAT due to SARS = {rand_fmt(credit_sales_excl)} × 15% = **{rand_fmt(vat_output)}**.\n"
        f"3. If credit debtors delay payment, the business must fund this {rand_fmt(vat_output)} VAT payment from its own cash reserves or overdraft, creating severe liquidity strain."
    )

    hints = make_hints(
        "Under the invoice basis, when must VAT be paid to SARS?",
        "VAT must be paid when the invoice is issued, even if the debtor has not paid.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company)
    return finish("29_vat_invoice_basis_cash_flow_drain", q_text, options, ans_idx, worked, hints, diag)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Calculating bad debts to be written off from aged balances in 120+ days column."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    d1, d2 = pick(r, DEBTOR_NAMES), pick(r, DEBTOR_NAMES)

    bal1 = r.randint(6, 15) * 1000
    bal2 = r.randint(8, 20) * 1000
    total_writeoff = bal1 + bal2

    q_text = (
        f"At year end, the credit committee of **{company}** inspected debts in the **120+ days** column:\n"
        f"• {d1} (owing {rand_fmt(bal1)}) has disappeared and cannot be traced.\n"
        f"• {d2} (owing {rand_fmt(bal2)}) was liquidated with zero dividend payable to concurrent creditors.\n\n"
        f"What total amount must be written off as Bad Debts, and what is the General Ledger entry?"
    )

    correct_str = rand_fmt(total_writeoff)

    options = [
        f"{correct_str} — Debit Bad Debts (Operating Expense), Credit Debtors Control / Individual Debtors.",
        f"{correct_str} — Debit Debtors Control, Credit Bank account.",
        f"{rand_fmt(bal1)} — Write off {d1} only, leaving {d2} in the subsidiary ledger.",
        f"{correct_str} — Debit Provision for Bad Debts, Credit Sales revenue.",
    ]
    ans_idx = 0

    worked = (
        f"**Bad Debts Write-Off Calculation:**\n"
        f"• Untraceable debtor ({d1}): {rand_fmt(bal1)}\n"
        f"• Liquidated debtor ({d2}): {rand_fmt(bal2)}\n"
        f"• **Total Bad Debts Written Off** = {rand_fmt(bal1)} + {rand_fmt(bal2)} = **{rand_fmt(total_writeoff)}**.\n"
        f"• **General Ledger Entry:** Debit Bad Debts (expense), Credit Debtors Control (asset reduction)."
    )

    hints = make_hints(
        "Sum both irrecoverable balances.",
        "Writing off bad debts debits Bad Debts expense and credits Debtors Control.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("30_bad_debts_expense_writeoff_calculation", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 31–35: BAD DEBTS & PROVISION FOR BAD DEBTS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Calculating Provision for Bad Debts using aging-weighted risk percentages."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    curr = 300000
    d30 = 150000
    d60 = 80000
    d90 = 40000
    d120 = 20000

    # Risk weights: Current 1%, 30d 4%, 60d 15%, 90d 40%, 120d 80%
    prov_curr = int(curr * 0.01)       # 3000
    prov_30 = int(d30 * 0.04)          # 6000
    prov_60 = int(d60 * 0.15)          # 12000
    prov_90 = int(d90 * 0.40)          # 16000
    prov_120 = int(d120 * 0.80)        # 16000

    total_provision = prov_curr + prov_30 + prov_60 + prov_90 + prov_120

    q_text = (
        f"**{company}** calculates its Provision for Bad Debts using an **aging-weighted risk model**:\n"
        f"• Current: {rand_fmt(curr)} (Estimated default risk: 1%)\n"
        f"• 30 Days: {rand_fmt(d30)} (Estimated default risk: 4%)\n"
        f"• 60 Days: {rand_fmt(d60)} (Estimated default risk: 15%)\n"
        f"• 90 Days: {rand_fmt(d90)} (Estimated default risk: 40%)\n"
        f"• 120+ Days: {rand_fmt(d120)} (Estimated default risk: 80%)\n\n"
        f"Calculate the **total required Provision for Bad Debts** to be reflected at year end."
    )

    correct_val = rand_fmt(total_provision)
    dist_1 = rand_fmt(int(round((curr + d30 + d60 + d90 + d120) * 0.05)))
    dist_2 = rand_fmt(prov_90 + prov_120)
    dist_3 = rand_fmt(total_provision + 5000)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Aging-Weighted Provision Calculation:**\n"
        f"• Current: {rand_fmt(curr)} × 1% = {rand_fmt(prov_curr)}\n"
        f"• 30 Days: {rand_fmt(d30)} × 4% = {rand_fmt(prov_30)}\n"
        f"• 60 Days: {rand_fmt(d60)} × 15% = {rand_fmt(prov_60)}\n"
        f"• 90 Days: {rand_fmt(d90)} × 40% = {rand_fmt(prov_90)}\n"
        f"• 120+ Days: {rand_fmt(d120)} × 80% = {rand_fmt(prov_120)}\n"
        f"• **Total Required Provision** = {rand_fmt(prov_curr)} + {rand_fmt(prov_30)} + {rand_fmt(prov_60)} + {rand_fmt(prov_90)} + {rand_fmt(prov_120)} = **{rand_fmt(total_provision)}**."
    )

    hints = make_hints(
        "Multiply each aging column by its specific risk percentage.",
        "Sum the five resulting provisions together.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=d30, days_60=d60, days_90=d90, days_120=d120)
    return finish("31_aging_weighted_provision_bad_debts", q_text, options, ans_idx, worked, hints, diag)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Determining the net adjustment to Provision for Bad Debts (operating expense vs income)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    existing_provision = r.randint(25, 45) * 1000
    is_increase = r.choice([True, False])
    diff = r.randint(5, 15) * 1000
    new_provision = existing_provision + diff if is_increase else existing_provision - diff

    q_text = (
        f"The Trial Balance of **{company}** on 28 February 2026 reflects an existing **Provision for Bad Debts "
        f"of {rand_fmt(existing_provision)}**. Based on the year-end debtors age analysis, the required provision "
        f"was recalculated to be **{rand_fmt(new_provision)}**.\n\n"
        f"What is the net adjustment to be recorded in the Income Statement for the year ended 28 February 2026?"
    )

    if is_increase:
        correct_opt = f"Increase of {rand_fmt(diff)} recorded as an Operating Expense in the Income Statement."
        wrong_opt = f"Decrease of {rand_fmt(diff)} recorded as Operating Income in the Income Statement."
    else:
        correct_opt = f"Decrease of {rand_fmt(diff)} recorded as Operating Income in the Income Statement."
        wrong_opt = f"Increase of {rand_fmt(diff)} recorded as an Operating Expense in the Income Statement."

    options = [
        correct_opt,
        wrong_opt,
        f"{rand_fmt(new_provision)} entered as an operating expense in full.",
        f"{rand_fmt(existing_provision)} reversed directly to Retained Income.",
    ]
    ans_idx = 0

    worked = (
        f"**Provision Adjustment Calculation:**\n"
        f"• Existing Provision: {rand_fmt(existing_provision)}\n"
        f"• New Required Provision: {rand_fmt(new_provision)}\n"
        f"• Difference: {rand_fmt(diff)}.\n"
        f"{'The provision must be INCREASED by ' + rand_fmt(diff) + '. An increase in provision is an OPERATING EXPENSE in the Income Statement.' if is_increase else 'The provision must be DECREASED by ' + rand_fmt(diff) + '. A reduction in provision is credited as OPERATING INCOME in the Income Statement.'}"
    )

    hints = make_hints(
        "Compare the new required provision with the existing trial balance provision.",
        "An increase is an expense; a decrease is an income.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("32_provision_adjustment_income_statement", q_text, options, ans_idx, worked, hints, diag)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Calculating Net Trade Debtors for Balance Sheet Note 5: (Debtors Control - Provision)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    gross_debtors = r.randint(450, 950) * 1000
    provision = r.randint(25, 60) * 1000
    net_debtors = gross_debtors - provision

    q_text = (
        f"In compiling Balance Sheet Note 5 (Trade and Other Receivables) for **{company}**:\n"
        f"• Debtors Control ledger balance: {rand_fmt(gross_debtors)}\n"
        f"• Provision for Bad Debts (closing balance): {rand_fmt(provision)}\n\n"
        f"Calculate the **Net Trade Debtors** figure to be shown in the Balance Sheet note."
    )

    correct_val = rand_fmt(net_debtors)
    dist_1 = rand_fmt(gross_debtors + provision)
    dist_2 = rand_fmt(gross_debtors)
    dist_3 = rand_bracket_fmt(net_debtors)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Presentation Note 5:**\n"
        f"• Trade Debtors (Gross): {rand_fmt(gross_debtors)}\n"
        f"• Less: Provision for Bad Debts: ({rand_fmt(provision)})\n"
        f"• **Net Trade Debtors** = {rand_fmt(gross_debtors)} - {rand_fmt(provision)} = **{rand_fmt(net_debtors)}**.\n\n"
        f"Prudence requires that trade debtors be presented at net realizable value (net of anticipated credit losses)."
    )

    hints = make_hints(
        "Net trade debtors = Gross debtors control minus Provision for bad debts.",
        "Provision is a negative asset on the balance sheet.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("33_balance_sheet_net_trade_debtors", q_text, options, ans_idx, worked, hints, diag)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Calculating the cost of bank overdraft interest incurred due to delinquent debtor delays."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    overdue_amount = r.randint(250, 600) * 1000
    overdraft_rate = 14  # 14% p.a.
    months_delayed = 3
    interest_cost = int(round(overdue_amount * (overdraft_rate / 100.0) * (months_delayed / 12.0)))

    q_text = (
        f"Because customers delayed settling **{rand_fmt(overdue_amount)}** of overdue debts for **{months_delayed} months**, "
        f"**{company}** had to borrow from its commercial bank overdraft facility at **{overdraft_rate}% p.a.** "
        f"to pay staff wages and monthly supplier invoices.\n\n"
        f"Calculate the **additional overdraft interest expense** incurred by the company as a direct result of these delinquent debts."
    )

    correct_val = rand_fmt(interest_cost)
    dist_1 = rand_fmt(int(round(overdue_amount * (overdraft_rate / 100.0))))
    dist_2 = rand_fmt(interest_cost * 2)
    dist_3 = rand_fmt(int(round(overdue_amount * 0.05)))

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Overdraft Interest Cost Calculation:**\n"
        f"• Overdue funds tied up: {rand_fmt(overdue_amount)}\n"
        f"• Overdraft interest rate: {overdraft_rate}% p.a.\n"
        f"• Period delayed: {months_delayed} months ({months_delayed}/12 year)\n"
        f"• **Interest Expense** = {rand_fmt(overdue_amount)} × {overdraft_rate}% × ({months_delayed} ÷ 12) = **{rand_fmt(interest_cost)}**.\n"
        f"• This unnecessary interest cost directly reduces the company's operating profits."
    )

    hints = make_hints(
        "Interest = Principal × Rate × (Months ÷ 12).",
        "Calculate the interest on the overdue amount for 3 months.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company)
    return finish("34_bank_overdraft_interest_drain", q_text, options, ans_idx, worked, hints, diag)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Diagnosing the domino effect: slow debtor collections leading to overdue supplier payments."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"**{company}**'s debtors collection period has lengthened to 62 days (against 30 days terms). "
        f"Simultaneously, the creditors payment period stretched to 75 days, causing key suppliers to put the "
        f"company on credit hold.\n\n"
        f"Explain the causal relationship ('domino effect') between poor debtor collection and supplier credit problems."
    )

    options = [
        "Uncollected debtor cash creates an immediate working capital deficit; without cash flow, the company cannot pay suppliers on time, resulting in lost settlement discounts, supplier credit holds, and inventory stock-outs.",
        "Suppliers put companies on credit hold only if the company's authorized share capital is too low.",
        "When debtors delay payment, the company's gross profit automatically increases to compensate.",
        "Creditors payment terms are legally mandated to be double the debtors collection period under King IV.",
    ]
    ans_idx = 0

    worked = (
        f"**The Credit Domino Effect:**\n"
        f"1. Cash from debtors is the lifeblood needed to settle trade creditors.\n"
        f"2. When debtors take 62 days instead of 30, the business experiences a 32-day cash drought.\n"
        f"3. Inability to pay creditors leads to lost supplier discounts (typically 2.5–5%), interest penalties, "
        f"downgraded credit ratings, and delivery stoppages that disrupt sales."
    )

    hints = make_hints(
        "Where does the money to pay suppliers come from?",
        "If customers don't pay you, you can't pay your suppliers.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company, credit_terms=30, actual_days=62)
    return finish("35_liquidity_squeeze_creditor_payments", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 36–45: LEGAL COMPLIANCE (NCA), INTERNAL CONTROLS & FRAUD PREVENTION
# =====================================================================

def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Vetting new customer creditworthiness (bank codes, trade references, credit score)."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"A new commercial client applies to **{company}** for a R100 000 monthly credit facility. "
        f"Which credit vetting protocol must be performed before approving this credit application?"
    )

    options = [
        "Conduct a formal credit bureau check (ITC/TransUnion credit score), obtain a Bank Code rating from the applicant's bank, verify 3 trade references, and assess audited financial statements.",
        "Approve the credit limit verbally based on the applicant's promising business plan.",
        "Rely solely on the applicant's word of mouth and social media presence.",
        "Grant the facility immediately if the client promises to buy in large volumes.",
    ]
    ans_idx = 0

    worked = (
        f"**Credit Vetting Protocol:**\n"
        f"1. **Credit Bureau Report:** Check historical payment performance and default judgments.\n"
        f"2. **Bank Code:** Obtain a confidential bank rating (e.g. Code C: 'Good for the amount in the ordinary course of business').\n"
        f"3. **Trade References:** Verify promptness and credit limits with other existing suppliers.\n"
        f"4. **Financial Statements:** Assess solvency and liquidity ratios."
    )

    hints = make_hints(
        "Credit checks involve independent objective sources: bank, bureau, trade references.",
        "Never extend credit without verifying financial ability to pay.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("36_credit_application_vetting_procedures", q_text, options, ans_idx, worked, hints, diag)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: National Credit Act (NCA) compliance: preventing reckless lending."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"Under the **National Credit Act (NCA)** of South Africa, credit providers must take reasonable "
        f"steps to assess a customer's debt repayment capacity before entering into a credit agreement.\n\n"
        f"What is the legal consequence for **{company}** if it fails to assess affordability and enters into "
        f"a **reckless credit agreement**?"
    )

    options = [
        "A court or the National Consumer Tribunal may declare the agreement reckless, setting aside all or part of the debtor's obligations or suspending the force and effect of the credit agreement.",
        "The company is rewarded with a 15% tax deduction on all future credit sales.",
        "The debtor is immediately imprisoned without trial for defaulting.",
        "The agreement is automatically transferred to the South African Reserve Bank.",
    ]
    ans_idx = 0

    worked = (
        f"**National Credit Act (NCA) — Reckless Lending:**\n"
        f"1. Credit is defined as reckless if the credit provider failed to conduct an affordability assessment, "
        f"or entered into the agreement despite indications that the consumer would become over-indebted.\n"
        f"2. **Sanction:** The court can set aside the debt entirely or suspend payments and interest indefinitely.\n"
        f"3. The credit provider forfeits the right to recover the money."
    )

    hints = make_hints(
        "The NCA protects consumers from reckless credit.",
        "If credit is reckless, the court can cancel or suspend the debt.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("37_nca_reckless_lending_compliance", q_text, options, ans_idx, worked, hints, diag)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: NCA rules regarding statutory caps on overdue interest rates charged to debtors."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The credit controller of **{company}** proposes charging an overdue interest rate of **40% per annum** "
        f"on late-paying customers to punish default.\n\n"
        f"Why is this proposal legally impermissible under South African law?"
    )

    options = [
        "The National Credit Act (NCA) prescribes strict statutory maximum interest rate caps (linked to the Repo Rate); charging 40% constitutes unlawful usury and renders the credit agreement unenforceable.",
        "Charging interest on overdue accounts is prohibited under all circumstances in South Africa.",
        "Interest can only be charged if the customer consents via a physical affidavit.",
        "The South African Revenue Service requires all overdue interest to be fixed at exactly 5% p.a.",
    ]
    ans_idx = 0

    worked = (
        f"**NCA Statutory Interest Caps:**\n"
        f"1. The NCA establishes strict formulas for maximum allowable interest rates on credit agreements (e.g. [Repo Rate × 2.2] + 5% for unsecured credit).\n"
        f"2. Exceeding the statutory ceiling constitutes usury and is an offence under the Act.\n"
        f"3. Any clause stipulating unlawful interest rates of 40% is null and void."
    )

    hints = make_hints(
        "Can a business charge whatever interest rate it wants?",
        "The National Credit Act caps maximum interest rates to protect borrowers from usury.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("38_maximum_interest_rate_nca_rules", q_text, options, ans_idx, worked, hints, diag)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Segregation of duties: separating credit approval, invoicing, cash collection, and ledger."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"In **{company}**, an audit reveals that the same clerk (Mr Adams) approves new debtor credit limits, "
        f"receives cash payments from debtors, issues receipts, and posts entries to the Debtors Ledger.\n\n"
        f"What serious internal control violation exists, and what specific fraud risk does it create?"
    )

    options = [
        "Lack of segregation of duties — The clerk can steal cash payments and conceal the theft by manipulating ledger entries, writing off fictitious bad debts, or granting unauthorized discounts ('teeming and lading').",
        "Breach of the going concern principle — The clerk is working without an employment contract.",
        "Excessive administrative overhead — The clerk is overpaid for performing multiple tasks.",
        "No violation exists — Having one person perform all debtor functions maximizes operational efficiency.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Control Invariant — Segregation of Duties:**\n"
        f"1. Key functions in credit control must be split between different individuals:\n"
        f"   • Credit approval (Credit Manager)\n"
        f"   • Cash collection & receipting (Cashier)\n"
        f"   • Subsidiary record keeping (Debtors Clerk)\n"
        f"   • Ledger reconciliation (Accountant)\n"
        f"2. Allowing one person to handle cash and accounting records creates an open door for fraud and embezzlement."
    )

    hints = make_hints(
        "Can one person handle cash and also write the books?",
        "Segregation of duties prevents theft and falsification of records.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("39_internal_control_segregation_of_duties", q_text, options, ans_idx, worked, hints, diag)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Rotation of duties and mandatory leave in debtors department to prevent 'lapping' fraud."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"To detect and prevent **teeming and lading (lapping)**—where cash received from Debtor B is used to "
        f"cover stolen cash from Debtor A—which internal control policy should **{company}** enforce?"
    )

    options = [
        "Enforce mandatory annual leave for debtors staff and implement periodic rotation of job responsibilities so that another employee audits the accounts in their absence.",
        "Prohibit all customers from paying by electronic bank transfers (EFT).",
        "Allow debtors staff to work without taking any annual leave for 5 consecutive years.",
        "Require customers to pay all accounts directly to sales representatives in cash.",
    ]
    ans_idx = 0

    worked = (
        f"**Preventing Teeming & Lading (Lapping):**\n"
        f"1. Lapping requires the dishonest employee to be constantly present to manipulate incoming payments and cover prior shortages.\n"
        f"2. **Control:** Mandatory annual leave and rotation of duties ensure another independent employee takes over the books.\n"
        f"3. When the substitute takes over, overdue notices are sent and customers immediately complain that they already paid, exposing the fraud."
    )

    hints = make_hints(
        "Fraudsters cannot keep juggling stolen money if someone else takes over their desk.",
        "Mandatory leave and duty rotation expose hidden discrepancies.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("40_rotation_of_duties_fraud_prevention", q_text, options, ans_idx, worked, hints, diag)


def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Internal control: mandatory dispatch of monthly debtor statements by independent clerk."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"Why must monthly debtor statements in **{company}** be dispatched directly to customers by an "
        f"independent administrative staff member rather than the credit controller or sales agents?"
    )

    options = [
        "It provides an independent external check; if payments were misappropriated or unauthorized transactions posted, the customer will immediately challenge the balance shown on the statement.",
        "It reduces the postage and internet data costs incurred by the finance department.",
        "It allows sales representatives to spend all their time negotiating credit extensions.",
        "It ensures that statements are only sent to customers whose accounts are fully paid.",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Statements as an Internal Control:**\n"
        f"1. Monthly statements serve as an external confirmation of the debtor's balance.\n"
        f"2. If an employee steals cash or posts fictitious sales, the customer's statement will show an incorrect balance.\n"
        f"3. Independent mailing prevents dishonest staff from intercepting statements to conceal fraudulent activities."
    )

    hints = make_hints(
        "Statements prompt customers to verify what they owe.",
        "An independent mailing clerk ensures the true statement reaches the customer.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("41_monthly_statements_distribution_control", q_text, options, ans_idx, worked, hints, diag)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Internal procedures for resolving disputed invoices and pricing discrepancies promptly."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    q_text = (
        f"Debtor **{debtor}** refuses to pay a R45 000 invoice, claiming that the delivered products were "
        f"damaged in transit and that the agreed trade discount was omitted from the invoice.\n\n"
        f"What internal credit control procedure must **{company}** execute immediately?"
    )

    options = [
        "Promptly investigate the dispute against signed delivery notes and price quotes, issue an authorized Credit Note for valid claims, and secure immediate payment for the undisputed balance.",
        "Immediately summon the debtor to court without checking delivery receipts.",
        "Ignore the customer's query and continue charging monthly overdue interest.",
        "Write off the entire R45 000 without investigating whether goods were damaged.",
    ]
    ans_idx = 0

    worked = (
        f"**Dispute Resolution Protocol:**\n"
        f"1. Legitimate billing disputes are a frequent cause of delayed debtor payments.\n"
        f"2. **Action:** Cross-reference the invoice with signed Proof of Delivery (POD) notes and sales order quotes.\n"
        f"3. Issue an authorized Credit Note for the damaged items / discount error.\n"
        f"4. Require immediate settlement of the remaining undisputed balance."
    )

    hints = make_hints(
        "Investigate delivery notes and issue a credit note for valid discrepancies.",
        "Resolve the dispute quickly to collect the undisputed cash.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("42_handling_debtor_billing_disputes", q_text, options, ans_idx, worked, hints, diag)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Legal protocols for notifying debtors prior to listing adverse credit records on ITC/TransUnion."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)

    q_text = (
        f"**{company}** intends to list debtor **{debtor}** as an adverse defaulting payer on the registered "
        f"credit bureaus (TransUnion / Experian).\n\n"
        f"Under National Credit Act regulations, what statutory notice requirement must be satisfied before "
        f"adverse credit data can be submitted?"
    )

    options = [
        "The creditor must give the debtor at least 20 business days' prior written notice of its intention to submit adverse credit information to the bureau.",
        "The creditor can list the debtor immediately via online portal without any prior notification.",
        "Adverse listing requires unanimous approval by the South African Cabinet.",
        "The debtor must physically sign a consent waiver agreeing to be blacklisted.",
    ]
    ans_idx = 0

    worked = (
        f"**NCA Adverse Credit Listing Regulations:**\n"
        f"1. Regulation 19(4) of the National Credit Act requires the credit provider to give **at least 20 business days' written notice** to the consumer.\n"
        f"2. The notice must specify the intention to submit adverse information to a credit bureau.\n"
        f"3. Listing a consumer without complying with this statutory notice is unlawful and subjects the creditor to civil liability."
    )

    hints = make_hints(
        "The NCA requires formal advance written notice before credit bureau blacklisting.",
        "The statutory period is 20 business days.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("43_credit_bureau_adverse_listing_rules", q_text, options, ans_idx, worked, hints, diag)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Evaluating net recovery from debt collection agencies after factoring in 15–25% collection fees."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    default_debt = r.randint(60, 140) * 1000
    comm_rate = 20  # 20%
    collected = int(round(default_debt * 0.75))  # agency recovers 75%
    comm_fee = int(round(collected * (comm_rate / 100.0)))
    net_recovery = collected - comm_fee

    q_text = (
        f"**{company}** handed over delinquent debts of {rand_fmt(default_debt)} to a debt collection agency "
        f"on a 'no-collection, no-fee' basis with a **{comm_rate}% commission rate**.\n"
        f"The agency successfully recovered {rand_fmt(collected)} in cash from the debtors.\n\n"
        f"Calculate the **net cash amount banked by {company}** after deducting the collection agency's commission."
    )

    correct_val = rand_fmt(net_recovery)
    dist_1 = rand_fmt(collected)
    dist_2 = rand_fmt(default_debt - comm_fee)
    dist_3 = rand_fmt(comm_fee)

    options = [
        correct_val,
        dist_1,
        dist_2,
        dist_3,
    ]
    ans_idx = 0

    worked = (
        f"**Collection Agency Net Recovery:**\n"
        f"• Total cash recovered by agency: {rand_fmt(collected)}\n"
        f"• Collection commission ({comm_rate}%): {rand_fmt(collected)} × {comm_rate}% = {rand_fmt(comm_fee)}\n"
        f"• **Net Cash Banked** = {rand_fmt(collected)} - {rand_fmt(comm_fee)} = **{rand_fmt(net_recovery)}**.\n\n"
        f"While 20% is sacrificed in fees, receiving {rand_fmt(net_recovery)} is far superior to a total loss."
    )

    hints = make_hints(
        "Commission = Cash recovered × 20%.",
        "Net recovery = Cash recovered minus commission fee.",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("44_debt_collection_agency_commission_cost", q_text, options, ans_idx, worked, hints, diag)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Accounting and internal control for Bad Debts Recovered."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    debtor = pick(r, DEBTOR_NAMES)
    recovered_amt = r.randint(4, 12) * 1000

    q_text = (
        f"In the previous financial year, **{company}** wrote off an account of {rand_fmt(recovered_amt)} "
        f"owing by debtor **{debtor}** as irrecoverable. Unexpectedly, {debtor} inherited funds and deposited "
        f"the full {rand_fmt(recovered_amt)} into the company's bank account.\n\n"
        f"What is the correct accounting treatment for this transaction in the current financial year?"
    )

    options = [
        f"Record in the Cash Receipts Journal: Debit Bank, Credit Bad Debts Recovered (an Operating Income account in the Income Statement).",
        f"Credit Debtors Control to recreate the debtor's account.",
        f"Credit Sales revenue as an unrecorded cash sale.",
        f"Debit Retained Income directly on the Balance Sheet.",
    ]
    ans_idx = 0

    worked = (
        f"**Bad Debts Recovered Accounting:**\n"
        f"1. When the debt was previously written off, {debtor}'s account was extinguished (closed).\n"
        f"2. When cash is subsequently received, it is recorded in the CRJ:\n"
        f"   - **Debit:** Bank ({rand_fmt(recovered_amt)})\n"
        f"   - **Credit:** Bad Debts Recovered ({rand_fmt(recovered_amt)})\n"
        f"3. Bad Debts Recovered is disclosed as **Other Operating Income** in the Income Statement."
    )

    hints = make_hints(
        "The debt was already written off in a previous year.",
        "Cash received now is credited to Bad Debts Recovered (Other Operating Income).",
        worked,
    )

    diag = build_credit_escalation_waterfall_svg(r, company)
    return finish("45_recovering_previously_written_off_debt", q_text, options, ans_idx, worked, hints, diag)


# =====================================================================
# 46–50: MULTI-DEBTOR RECONSTRUCTION & MASTER CASES
# =====================================================================

def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Full multi-debtor schedule reconstruction across Current, 30d, 60d, 90d, 120d."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The debtors age schedule of **{company}** shows total debt of R600 000:\n"
        f"• Current: R330 000 (55%)\n"
        f"• 30 Days: R150 000 (25%)\n"
        f"• 60 Days: R60 000 (10%)\n"
        f"• 90 Days: R36 000 (6%)\n"
        f"• 120+ Days: R24 000 (4%)\n\n"
        f"Which category of debts requires immediate referral to legal attorneys for summons and write-off?"
    )

    options = [
        "The 120+ Days balance of R24 000 (4%), as it has exceeded all collection milestones and carries the highest likelihood of total default.",
        "The Current balance of R330 000 (55%), because it is the largest monetary value.",
        "The 30 Days balance of R150 000 (25%), because reminder statements are too expensive to send.",
        "None of the debts require action as long as credit limits are not exceeded.",
    ]
    ans_idx = 0

    worked = (
        f"**Schedule Analysis:**\n"
        f"• Debts in the 120+ days bracket (R24 000) represent chronic non-payment over 4 months old.\n"
        f"• Standard credit control protocols dictate immediate referral to legal attorneys or registered debt collection agencies, "
        f"with simultaneous bad debt provisioning."
    )

    hints = make_hints(
        "Look at the oldest age bracket: 120+ days.",
        "Debts older than 120 days require immediate legal recourse.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=330000, days_30=150000, days_60=60000, days_90=36000, days_120=24000)
    return finish("46_reconstructing_full_aging_schedule", q_text, options, ans_idx, worked, hints, diag)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: External audit verification: circularisation of debtor balances."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"During the external audit of **{company}**, the auditors select a sample of debtors from the age analysis "
        f"and send direct positive confirmation letters ('circularisation of debtors').\n\n"
        f"What primary audit assertion does debtor circularisation verify?"
    )

    options = [
        "Existence and Accuracy: Verifying that the debtors actually exist, that recorded balances are mathematically accurate, and that fictitious sales were not generated to inflate profits.",
        "Completeness and Physical Existence of all tangible fixed assets listed on the Balance Sheet Note 3 schedule.",
        "Classification and Valuation of trading inventory between raw materials, work-in-process, and finished goods.",
        "Mathematical Calculation and Consistency of annual depreciation expense on factory plant and delivery machinery.",
    ]
    ans_idx = 0

    worked = (
        f"**Audit Circularisation of Debtors:**\n"
        f"1. Independent confirmation directly from third-party debtors provides high-reliability audit evidence.\n"
        f"2. It confirms **Existence** (the debtor exists and acknowledged the debt) and **Accuracy** (the balance agrees with the customer's records).\n"
        f"3. It uncovers unrecorded payments, cut-off errors, and fraudulent fictitious sales."
    )

    hints = make_hints(
        "External confirmation directly tests whether recorded debts exist and are accurate.",
        "Audit circularisation tests Existence and Accuracy.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company)
    return finish("47_auditor_verification_debtors_ledger", q_text, options, ans_idx, worked, hints, diag)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Executive Board memo summarizing credit risk exposure and debtor concentration."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)
    top_debtor = pick(r, DEBTOR_NAMES)
    total_debt = 1000000
    top_debtor_bal = 450000
    top_pct = 45.0

    q_text = (
        f"A credit risk report for **{company}** reveals that out of R1 000 000 in total trade debtors, "
        f"a single customer (**{top_debtor}**) owes **{rand_fmt(top_debtor_bal)}** ({pct_fmt(top_pct)}).\n\n"
        f"What serious business risk does this **debtor concentration** represent, and how should directors respond?"
    )

    options = [
        f"Dangerous debtor concentration risk — If {top_debtor} defaults or becomes insolvent, {company} faces severe liquidity distress; directors should reduce credit limits, diversify customer base, and require credit insurance.",
        f"Optimal credit efficiency — Concentrating sales on one customer minimizes statement printing costs.",
        f"Zero risk — Because public companies are legally guaranteed against customer insolvency.",
        f"A violation of the Companies Act requiring immediate resignation of all directors.",
    ]
    ans_idx = 0

    worked = (
        f"**Debtor Concentration Risk:**\n"
        f"1. Debtor concentration occurs when a significant percentage of trade receivables (here {pct_fmt(top_pct)}) is owed by a single debtor.\n"
        f"2. The financial failure of {top_debtor} would jeopardize {company}'s own going concern status.\n"
        f"3. **Mitigation:** Impose a maximum exposure cap (e.g. max 15% per client), require collateral/surety, and take out Trade Credit Insurance."
    )

    hints = make_hints(
        "What happens if one customer who owes almost half your money goes bankrupt?",
        "High concentration on one debtor is a major financial risk.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=550000, days_30=250000, days_60=100000, days_90=60000, days_120=40000)
    return finish("48_board_report_debtors_risk_profile", q_text, options, ans_idx, worked, hints, diag)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Strategic overhaul of corporate credit policy: tightening limits vs sales volume trade-off."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    q_text = (
        f"The sales director of **{company}** wants to relax credit limits to boost sales by 30%, while "
        f"the credit manager warns that this will double bad debts and push the overdraft to its ceiling.\n\n"
        f"What strategic compromise represents sound King IV financial governance?"
    )

    options = [
        "Implement risk-based tiered credit limits: Offer relaxed credit terms only to verified prime-rated clients with proven payment track records, while maintaining strict limits and requiring partial cash deposits from higher-risk customers.",
        "Completely shut down all credit sales facilities immediately and convert the entire wholesale enterprise to 100% cash-only trading.",
        "Abolish all customer creditworthiness assessments and credit limits to achieve maximum short-term sales revenue growth at all costs.",
        "Delegate final customer credit limit approvals exclusively to junior sales commission representatives paid on gross sales volume.",
    ]
    ans_idx = 0

    worked = (
        f"**Strategic Credit Policy Compromise:**\n"
        f"1. Revenue growth must not come at the expense of cash flow quality and bad debt write-offs.\n"
        f"2. A **risk-based tiered credit model** aligns sales ambitions with prudent risk governance:\n"
        f"   - Tier 1 (Blue-chip clients): Higher credit limits, standard 30-day terms.\n"
        f"   - Tier 2 (Standard clients): Moderate limits, prompt payment discount incentives.\n"
        f"   - Tier 3 (New/Higher-risk): Low limits, COD or upfront deposits required."
    )

    hints = make_hints(
        "Balance commercial growth with prudent risk management.",
        "Tiered credit limits based on customer creditworthiness protect cash flow.",
        worked,
    )

    diag = build_collection_cycle_timeline_svg(r, company)
    return finish("49_strategic_credit_policy_reform", q_text, options, ans_idx, worked, hints, diag)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: Complete aging schedule analysis, metric computation & governance memo."""
    r = random.Random(seed)
    company, sector, city = pick(r, COMPANIES)

    total_debt = 800000
    curr = 440000       # 55%
    d30 = 200000        # 25%
    d60 = 80000         # 10%
    d90 = 48000         # 6%
    d120 = 32000        # 4%

    overdue_total = d30 + d60 + d90 + d120   # 360 000
    overdue_pct = round((overdue_total / total_debt) * 100, 1)  # 45.0%
    delinquent_total = d60 + d90 + d120      # 160 000 (60d+)

    q_text = (
        f"**Comprehensive Master Case — {company}**\n"
        f"You are presented with the audited Debtors Age Analysis summary as at 28 February 2026:\n"
        f"• Current (30 days net terms): {rand_fmt(curr)}\n"
        f"• 30 Days overdue: {rand_fmt(d30)}\n"
        f"• 60 Days overdue: {rand_fmt(d60)}\n"
        f"• 90 Days overdue: {rand_fmt(d90)}\n"
        f"• 120+ Days overdue: {rand_fmt(d120)}\n"
        f"• Total Debtors Control balance: {rand_fmt(total_debt)}\n\n"
        f"Calculate the **total overdue debt**, the **overdue percentage**, and specify the required credit control action."
    )

    options = [
        f"Total Overdue: {rand_fmt(overdue_total)} ({pct_fmt(overdue_pct)}) | Action: 45% of debts breach terms; immediately freeze credit on {rand_fmt(delinquent_total)} (60d+), add interest, send final demands on 90d, and initiate legal write-offs on 120+d.",
        f"Total Overdue: {rand_fmt(curr)} (55,0%) | Action: Offer all debtors an additional 60 days to pay.",
        f"Total Overdue: {rand_fmt(delinquent_total)} (20,0%) | Action: Ignore 30-day debts completely.",
        f"Total Overdue: {rand_fmt(total_debt)} (100,0%) | Action: Write off all debtors as bad debts.",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Case Solution:**\n"
        f"1. **Total Overdue Debt** (>30 days) = {rand_fmt(d30)} + {rand_fmt(d60)} + {rand_fmt(d90)} + {rand_fmt(d120)} = **{rand_fmt(overdue_total)}**.\n"
        f"2. **Overdue Percentage** = ({rand_fmt(overdue_total)} ÷ {rand_fmt(total_debt)}) × 100 = **{pct_fmt(overdue_pct)}**.\n"
        f"3. **Credit Management Action Plan:**\n"
        f"   • 30 Days ({rand_fmt(d30)}): Send polite statement reminders and resolve disputes.\n"
        f"   • 60 Days ({rand_fmt(d60)}): Stop supply and charge overdue interest.\n"
        f"   • 90 Days ({rand_fmt(d90)}): Issue Final Letter of Demand and hand over to collection agency.\n"
        f"   • 120+ Days ({rand_fmt(d120)}): Issue legal summons and provision for bad debt write-off."
    )

    hints = make_hints(
        "Sum all columns beyond Current (30d + 60d + 90d + 120d).",
        "Divide overdue by total debt to find overdue percentage.",
        worked,
    )

    diag = build_debtors_aging_bar_svg(r, company, current_val=curr, days_30=d30, days_60=d60, days_90=d90, days_120=d120)
    return finish("50_comprehensive_debtors_age_master_case", q_text, options, ans_idx, worked, hints, diag)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_debtors_collection_period_formula": arch_26,
    "27_evaluating_collection_period_vs_terms": arch_27,
    "28_remedial_measures_shorten_collection": arch_28,
    "29_vat_invoice_basis_cash_flow_drain": arch_29,
    "30_bad_debts_expense_writeoff_calculation": arch_30,
    "31_aging_weighted_provision_bad_debts": arch_31,
    "32_provision_adjustment_income_statement": arch_32,
    "33_balance_sheet_net_trade_debtors": arch_33,
    "34_bank_overdraft_interest_drain": arch_34,
    "35_liquidity_squeeze_creditor_payments": arch_35,
    "36_credit_application_vetting_procedures": arch_36,
    "37_nca_reckless_lending_compliance": arch_37,
    "38_maximum_interest_rate_nca_rules": arch_38,
    "39_internal_control_segregation_of_duties": arch_39,
    "40_rotation_of_duties_fraud_prevention": arch_40,
    "41_monthly_statements_distribution_control": arch_41,
    "42_handling_debtor_billing_disputes": arch_42,
    "43_credit_bureau_adverse_listing_rules": arch_43,
    "44_debt_collection_agency_commission_cost": arch_44,
    "45_recovering_previously_written_off_debt": arch_45,
    "46_reconstructing_full_aging_schedule": arch_46,
    "47_auditor_verification_debtors_ledger": arch_47,
    "48_board_report_debtors_risk_profile": arch_48,
    "49_strategic_credit_policy_reform": arch_49,
    "50_comprehensive_debtors_age_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

"""Grade 11 Accounting: Debtors Age Analysis — Archetypes 26 to 50.

Covers:
- Debt Collection Procedures & Legal Actions (Cont.) (26–30)
- Creditors Age Analysis Comparison & Working Capital Matching (31–40)
- Internal Control, Credit Vetting, Governance & Master Cases (41–50)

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
# 26–30: DEBT COLLECTION PROCEDURES & LEGAL ACTIONS (CONT.)
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Staged collection escalation Level 4: Legal handover at 120+ days."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    base = r.randint(15, 38) * 1000
    amt_120 = base
    tot_bal = int(base * 1.25)
    lim = int(base * 0.9)

    q_text = (
        f"**{biz}** ({partners}) reviews the Debtors Age Analysis at the end of {month}. "
        f"Debtor **{debtor}** has a total balance of **{rand_fmt(tot_bal)}**, of which **{rand_fmt(amt_120)}** "
        f"has been outstanding for **more than 120 days** despite repeated Level 1 (courtesy reminder), "
        f"Level 2 (letter of demand), and Level 3 (stop-supply) notices.\n\n"
        f"What is the required Level 4 credit management action according to standard credit control policy?"
    )

    options = [
        f"Hand the account over to debt collection attorneys or a registered collection agency, report the default to a credit bureau (TransUnion / Experian), and freeze any further engagement until settled.",
        f"Grant debtor {debtor} an additional credit limit extension of {rand_fmt(10000)} to stimulate goodwill.",
        f"Offer a 30% prompt settlement discount if {debtor} settles the balance within the next 60 days.",
        f"Ignore the overdue amount until the end of the financial year and write off the entire balance immediately.",
    ]
    ans_idx = 0

    worked = (
        f"**Level 4 Escalation: Legal Handover (120+ Days Overdue)**\n\n"
        f"- **Debtor**: {debtor}\n"
        f"- **120+ Days Overdue**: {rand_fmt(amt_120)} (Total balance: {rand_fmt(tot_bal)})\n"
        f"- **Policy Mandate**: When friendly reminders (30d), formal demands (60d), and account freezing (90d) fail, "
        f"internal collection is exhausted.\n"
        f"- **Action Required**:\n"
        f"  1. **Legal Handover**: Hand over to specialized collection attorneys to issue a formal summons.\n"
        f"  2. **Credit Bureau Listing**: Register the default on credit bureaus to protect other businesses.\n"
        f"  3. **Direct Debtor Communication Ceases**: All future correspondence and payments must route strictly through the attorney."
    )

    hints = make_hints(
        "When an account reaches 120+ days and internal escalation has failed, what external legal remedy is triggered?",
        "Level 4 requires handing over the account to collection attorneys and blacklisting on credit bureaus.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=4, debtor_name=debtor, overdue_days=130, amount_overdue=amt_120)
    return finish("26_staged_escalation_level_four_handover_to_attorneys", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Legal collection costs and attorney fees passed to debtor account."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    debt_amt = r.randint(20, 50) * 1000
    comm_pct = 10
    collection_comm = int(debt_amt * (comm_pct / 100))
    summons_fee = r.choice([350, 450, 500, 650])
    total_legal_fees = collection_comm + summons_fee
    new_debtor_bal = debt_amt + total_legal_fees

    q_text = (
        f"**{biz}** handed over debtor **{debtor}** to attorneys Venter & Associates for collecting an overdue "
        f"debt of **{rand_fmt(debt_amt)}**. The credit agreement stipulates that the debtor is liable for all "
        f"legal costs on an attorney-and-client scale.\n\n"
        f"The attorneys invoice {biz} for collection commission of **{comm_pct}%** ({rand_fmt(collection_comm)}) "
        f"and summons drafting fees of **{rand_fmt(summons_fee)}** (Total: **{rand_fmt(total_legal_fees)}**).\n\n"
        f"How should {biz} record this legal fee to reflect {debtor}'s updated indebtedness in the accounting records?"
    )

    options = [
        f"Debit Debtors Control ({debtor}) {rand_fmt(total_legal_fees)}; Credit Legal Costs / Collection Fees Recovered {rand_fmt(total_legal_fees)} in the General Journal (New balance: {rand_fmt(new_debtor_bal)}).",
        f"Debit Bank {rand_fmt(total_legal_fees)}; Credit Debtors Control {rand_fmt(total_legal_fees)} in the Cash Receipts Journal.",
        f"Debit Bad Debts {rand_fmt(total_legal_fees)}; Credit Bank {rand_fmt(total_legal_fees)} in the Cash Payments Journal.",
        f"Debit Drawings {rand_fmt(total_legal_fees)}; Credit Debtors Control {rand_fmt(total_legal_fees)} in the General Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Passing Legal Costs to Debtor ({debtor})**\n\n"
        f"1. **Contractual Enforceability**: Under standard South African credit terms, a defaulting debtor agrees to indemnify the creditor for all legal collection charges.\n"
        f"2. **Calculation**:\n"
        f"   - Principal Debt: {rand_fmt(debt_amt)}\n"
        f"   - Collection Commission ({comm_pct}%): {rand_fmt(collection_comm)}\n"
        f"   - Summons Fee: {rand_fmt(summons_fee)}\n"
        f"   - Total Legal Fees Added: {rand_fmt(total_legal_fees)}\n"
        f"   - New Outstanding Balance: {rand_fmt(new_debtor_bal)}\n"
        f"3. **Journal Entry**:\n"
        f"   - **Debit**: Debtors Control / {debtor} ({rand_fmt(total_legal_fees)}) [Increases debtor asset]\n"
        f"   - **Credit**: Legal Costs / Fees Recovered ({rand_fmt(total_legal_fees)}) [Reimburses the expense incurred]"
    )

    hints = make_hints(
        "Does passing legal fees to a debtor increase or decrease their outstanding account balance?",
        "It increases the debtor's balance: Debit Debtors Control, Credit Legal Fees Recovered.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=4, debtor_name=debtor, overdue_days=135, amount_overdue=debt_amt)
    return finish("27_legal_collection_costs_passed_to_debtor_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Re-establishing payment plans: Acknowledgment of Debt (AOD) agreements."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    total_owed = r.randint(24, 60) * 1000
    dep_pct = 25
    deposit = int(total_owed * (dep_pct / 100))
    rem_bal = total_owed - deposit
    months = r.choice([3, 4, 6, 8])
    monthly_inst = rem_bal // months

    q_text = (
        f"Debtor **{debtor}** owes **{biz}** an overdue amount of **{rand_fmt(total_owed)}** (aging 90+ days). "
        f"To avoid costly court litigation, {biz} enters into a formal **Acknowledgment of Debt (AOD)** agreement with {debtor}.\n\n"
        f"The terms require an immediate cash deposit of **{dep_pct}%** ({rand_fmt(deposit)}), with the remaining "
        f"balance payable in **{months} equal monthly installments**.\n\n"
        f"What is the required monthly installment, and what is the primary legal benefit of an AOD to {biz}?"
    )

    options = [
        f"Monthly installment: {rand_fmt(monthly_inst)}; an AOD is a liquid legal document allowing summary judgment in court without having to prove the underlying invoices if the debtor defaults.",
        f"Monthly installment: {rand_fmt(monthly_inst + 800)}; an AOD completely cancels the debtor's liability and writes off the balance.",
        f"Monthly installment: {rand_fmt(total_owed // months)}; an AOD allows the debtor to continue purchasing unlimited goods on credit immediately.",
        f"Monthly installment: {rand_fmt(deposit // months)}; an AOD transfers the debt to the South African Revenue Service.",
    ]
    ans_idx = 0

    worked = (
        f"**Acknowledgment of Debt (AOD) Mechanics ({debtor})**\n\n"
        f"1. **Deposit Calculation**: {rand_fmt(total_owed)} × {dep_pct}% = {rand_fmt(deposit)}\n"
        f"2. **Remaining Balance**: {rand_fmt(total_owed)} - {rand_fmt(deposit)} = {rand_fmt(rem_bal)}\n"
        f"3. **Monthly Installment**: {rand_fmt(rem_bal)} ÷ {months} months = {rand_fmt(monthly_inst)} per month\n"
        f"4. **Legal Advantage**: An AOD is a signed admission of liability. If {debtor} misses even one installment, "
        f"{biz} can obtain an immediate summary judgment or warrant of execution without proving delivery notes or invoice details at a trial."
    )

    hints = make_hints(
        "Calculate the balance after deposit, divide by the number of months, and consider the legal strength of a signed AOD.",
        f"Evaluate Remaining balance is {rand_fmt(rem_bal)}, divided by {months} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=3, debtor_name=debtor, overdue_days=95, amount_overdue=total_owed)
    return finish("28_re_establishing_payment_plans_acknowledgment_of_debt", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Criteria for declaring and writing off bad debts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    bal = r.randint(8, 25) * 1000

    q_text = (
        f"The credit controller of **{biz}** ({partners}) presents an aged account of **{rand_fmt(bal)}** "
        f"for debtor **{debtor}** that has been unpaid for 150 days. Which of the following circumstances "
        f"provides valid accounting justification to formally write off this account as a **Bad Debt**?"
    )

    options = [
        f"The debtor's estate has been officially sequestrated/liquidated with a final sheriff's notice of zero dividend, or professional tracing agents confirm the debtor is untraceable and has no attachable assets.",
        f"The debtor reached 60 days overdue on the age analysis schedule.",
        f"The debtor phoned to say they are experiencing a temporary cash crunch this month.",
        f"The business wants to reduce its reported taxable income before the tax year end without contacting the debtor.",
    ]
    ans_idx = 0

    worked = (
        f"**Valid Criteria for Writing Off Bad Debts ({biz})**\n\n"
        f"- **Accounting Standard**: A debt may only be written off when there is conclusive, verifiable evidence that the amount is **strictly irrecoverable**.\n"
        f"- **Valid Justifications**:\n"
        f"  1. Final liquidation / insolvency dividend received and the estate finalized.\n"
        f"  2. Debtor deceased with an insolvent deceased estate.\n"
        f"  3. Sheriff returns a warrant with *nulla bona* (no attachable property found).\n"
        f"  4. Tracing agents confirm the debtor has vanished, or legal fees to pursue would exceed the debt amount.\n"
        f"- **Invalid Reasons**: Routine 60-day delinquency or temporary liquidity problems are handled through reminders, interest, and payment plans, not premature write-offs."
    )

    hints = make_hints(
        "Can a business write off a debt simply because it is 60 or 90 days overdue?",
        "No; write-off requires legal proof of irrecoverability (insolvency, liquidation, untraceable debtor, or nulla bona).",
        worked,
    )

    d_spec = build_credit_escalation_protocol_svg(r, current_stage=4, debtor_name=debtor, overdue_days=150, amount_overdue=bal)
    return finish("29_criteria_for_declaring_and_writing_off_bad_debts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Journal entry for Bad Debts written off with 15/115 VAT relief."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    excl = r.randint(10, 30) * 1000
    vat = int(excl * 0.15)
    total_incl = excl + vat

    q_text = (
        f"**{biz}** ({partners}) is a registered VAT vendor operating on the invoice basis (15% VAT). "
        f"After exhausting all legal remedies, the partners authorize writing off **{rand_fmt(total_incl)}** "
        f"(VAT inclusive) owed by debtor **{debtor}** as irrecoverable.\n\n"
        f"What is the correct General Journal entry to record the write-off and claim back the output VAT "
        f"previously paid to SARS?"
    )

    options = [
        f"Debit Bad Debts {rand_fmt(excl)}, Debit VAT Output / VAT Control {rand_fmt(vat)}; Credit Debtors Control ({debtor}) {rand_fmt(total_incl)}.",
        f"Debit Debtors Control {rand_fmt(total_incl)}; Credit Bad Debts {rand_fmt(excl)}, Credit VAT Output {rand_fmt(vat)}.",
        f"Debit Bad Debts {rand_fmt(total_incl)}; Credit Bank {rand_fmt(total_incl)}.",
        f"Debit Provision for Bad Debts {rand_fmt(excl)}; Credit Bad Debts {rand_fmt(excl)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Bad Debts Written Off with VAT Relief ({debtor})**\n\n"
        f"1. **Gross Debt (VAT Inclusive)**: {rand_fmt(total_incl)}\n"
        f"2. **VAT Component (15/115)**: {rand_fmt(total_incl)} × 15/115 = {rand_fmt(vat)}\n"
        f"3. **Net Expense to Business (VAT Exclusive)**: {rand_fmt(total_incl)} - {rand_fmt(vat)} = {rand_fmt(excl)}\n"
        f"4. **General Journal Entry**:\n"
        f"   - **Debit Bad Debts** (Operating Expense): {rand_fmt(excl)}\n"
        f"   - **Debit VAT Output / VAT Control** (Relief on bad debt): {rand_fmt(vat)}\n"
        f"   - **Credit Debtors Control** ({debtor}) (Asset eliminated): {rand_fmt(total_incl)}\n\n"
        f"Under Section 22(1) of the SA VAT Act, because {biz} paid output VAT when the invoice was issued, it is legally entitled to an input VAT deduction when the debt is declared bad."
    )

    hints = make_hints(
        "Does the business absorb the full VAT-inclusive amount as Bad Debts expense?",
        "No; the 15% VAT was already paid to SARS on the invoice basis, so the business claims back the 15/115 VAT portion: Debit Bad Debts (excl), Debit VAT Control (tax), Credit Debtors Control (incl).",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, total_balance=total_incl, credit_limit=excl, val_curr=0, val_30=0, val_60=0, val_90=total_incl)
    return finish("30_journal_entry_for_bad_debts_and_vat_relief", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: CREDITORS AGE ANALYSIS COMPARISON & WORKING CAPITAL MATCHING
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Creditors Age Analysis purpose and supplier terms."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"In addition to monitoring customer receivables, **{biz}** compiles a monthly **Creditors Age Analysis** "
        f"at the end of {month}. Which statement best explains the primary managerial function of a Creditors Age Analysis?"
    )

    options = [
        "To categorize trade debts owed by the business to suppliers into aging intervals (Current, 30, 60, 90 days) to ensure invoices are paid within agreed supplier credit terms, prevent stop-supply on vital inventory, and capture early settlement discounts.",
        "To track how many consecutive hours factory employees take to complete manufacturing shifts and calculate overtime wage premiums.",
        "To assess the annual diminishing-balance market depreciation rate of commercial motor vehicles and office computer equipment.",
        "To calculate the provisional personal income tax liabilities of the partnership owners for annual SARS eFiling submission.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Creditors Age Analysis ({biz})**\n\n"
        f"- **Receivables vs Payables**:\n"
        f"  * Debtors Age Analysis monitors cash *inflows* from customers.\n"
        f"  * Creditors Age Analysis monitors cash *outflows* owed to suppliers.\n"
        f"- **Core Managerial Objectives**:\n"
        f"  1. **Supplier Relationship Maintenance**: Prevents suppliers from withholding delivery of critical trading stock or raw materials.\n"
        f"  2. **Discount Optimization**: Identifies invoices eligible for prompt payment discounts (e.g. 2.5% within 10 days).\n"
        f"  3. **Cash Flow Planning**: Avoids penalty interest and adverse supplier credit ratings."
    )

    hints = make_hints(
        "Who is owed money in a Creditors Age Analysis?",
        "The business owes suppliers; the schedule tracks payables aging to ensure prompt settlement and maintain supply continuity.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=45, creditor_payment_days=30)
    return finish("31_creditors_age_analysis_purpose_and_supplier_terms", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Comparing Debtors Age Analysis with Creditors Age Analysis."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    d_days = r.randint(48, 70)
    c_days = r.choice([30, 35])
    diff = d_days - c_days

    q_text = (
        f"The financial manager of **{biz}** analyzes both the Debtors Age Analysis and Creditors Age Analysis. "
        f"The data reveals that **Debtors take an average of {d_days} days to pay {biz}**, while "
        f"**{biz}'s suppliers demand full settlement within {c_days} days**.\n\n"
        f"What is the immediate working capital consequence of this operational timing difference?"
    )

    options = [
        f"A cash financing deficit gap of {diff} days, where {biz} must pay suppliers before collecting cash from debtors, necessitating expensive bank overdraft facilities or risking default on supplier accounts.",
        f"A guaranteed cash surplus of {diff} days, allowing the business to invest excess working capital with zero need for a short-term overdraft.",
        f"An immediate doubling of the gross profit mark-up percentage across all credit sales invoices issued during the current trading month.",
        f"An automatic increase in the business's tangible fixed capital assets without purchasing new vehicles, land, or factory equipment.",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors vs Creditors Timing Comparison ({biz})**\n\n"
        f"- **Debtors Collection Period**: {d_days} days\n"
        f"- **Creditors Payment Period**: {c_days} days\n"
        f"- **Working Capital Mismatch**: {d_days} - {c_days} = **{diff} days deficit**\n\n"
        f"**Financial Implication**:\n"
        f"For {diff} days, the business is legally obligated to settle supplier accounts out of cash reserves before the debtors who bought that inventory pay. "
        f"This cash squeeze forces the business to rely on costly bank overdrafts, paying high finance charges."
    )

    hints = make_hints(
        "If you have to pay your suppliers in 30 days but your customers take 55 days to pay you, who funds the 25-day difference?",
        "The business must finance the cash gap, leading to liquidity strain and overdraft costs.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=d_days, creditor_payment_days=c_days)
    return finish("32_comparing_debtors_and_creditors_age_analyses", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Credit mismatch risk: paying suppliers in 30d while collecting in 60-90d."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    d_col = r.randint(60, 85)
    c_pay = 30
    gap = d_col - c_pay

    q_text = (
        f"**{biz}** ({partners}) grants credit terms of 30 days to customers, but the Debtors Age Analysis shows "
        f"an actual average collection period of **{d_col} days** (heavy balances in 60 and 90-day buckets). "
        f"Meanwhile, trade suppliers enforce strict **{c_pay}-day terms**.\n\n"
        f"If {biz} continues this trajectory without corrective credit control, what is the most likely existential business risk?"
    )

    options = [
        f"Inability to settle trade creditors on time, leading suppliers to withhold stock deliveries ('stop-supply'), resulting in empty shelves, lost sales revenue, and potential technical insolvency.",
        f"Excessive bank balances earning too much interest income.",
        f"An immediate audit penalty from the South African Revenue Service on taxable income.",
        f"An increase in factory production capacity and lower unit manufacturing costs.",
    ]
    ans_idx = 0

    worked = (
        f"**Credit Mismatch Existential Risk ({biz})**\n\n"
        f"- **Debtor Collection**: {d_col} days\n"
        f"- **Supplier Terms**: {c_pay} days\n"
        f"- **Financing Gap**: {gap} days\n\n"
        f"**Cascade of Failure**:\n"
        f"1. Cash from credit sales arrives {gap} days too late.\n"
        f"2. Business exhausts bank overdraft ceiling.\n"
        f"3. Cheques / EFTs to key suppliers bounce.\n"
        f"4. Suppliers freeze trade credit and stop deliveries.\n"
        f"5. Without inventory to sell, cash flow collapses entirely."
    )

    hints = make_hints(
        "What happens when you cannot pay your suppliers because your customers haven't paid you?",
        "Suppliers stop supplying inventory, leading to trading halts and business failure.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=d_col, creditor_payment_days=c_pay)
    return finish("33_credit_mismatch_risk_and_cash_flow_gap", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Strategies to align the cash conversion cycle."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"To eliminate a recurring 25-day working capital financing deficit between debtor collections and creditor payments, "
        f"the partners of **{biz}** hold a strategic meeting. Which combination of management strategies will effectively "
        f"close this cash conversion gap?"
    )

    options = [
        "Enforce strict 30-day terms with debtors by offering early settlement discounts (e.g. 2.5% in 10 days) and charging overdue interest, while negotiating extended 60-day payment terms with reputable trade suppliers.",
        "Increase customer credit limits unconditionally and pay suppliers on the day an invoice is received.",
        "Switch all customer sales to 120-day credit terms while paying suppliers in cash immediately.",
        "Cease preparing the monthly Debtors Age Analysis to reduce accounting overhead expenses.",
    ]
    ans_idx = 0

    worked = (
        f"**Strategies to Align Cash Conversion Cycle ({biz})**\n\n"
        f"To eliminate the cash financing gap, management must compress cash inflows and extend cash outflows:\n"
        f"1. **Accelerate Debtors Collections (Inflows)**:\n"
        f"   - Early settlement discounts (e.g. 2.5% for payment within 10 days).\n"
        f"   - Strict enforcement of credit limits and stop-supply orders at 60 days.\n"
        f"   - Automatic interest charged on overdue balances.\n"
        f"2. **Stretch Creditors Terms (Outflows)**:\n"
        f"   - Negotiate 60-day terms with key suppliers based on good payment track record.\n"
        f"3. **Result**: Matching collection lag with payment lag preserves operating liquidity."
    )

    hints = make_hints(
        "How do you fix a gap between slow customer payments and fast supplier demands?",
        "Speed up customer collections (discounts, interest, strict limits) and negotiate longer supplier payment terms.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=50, creditor_payment_days=45)
    return finish("34_strategies_to_align_cash_conversion_cycle", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Identifying slow-paying creditors: assessing inventory cutoff risk."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    creditor = "Apex Industrial Supplies"
    amt_overdue = r.randint(30, 75) * 1000

    q_text = (
        f"In reviewing the Creditors Age Analysis of **{biz}**, the bookkeeper notes an outstanding balance of "
        f"**{rand_fmt(amt_overdue)}** owed to primary supplier **{creditor}** in the 60-day column (terms: 30 days). "
        f"{creditor} provides 70% of {biz}'s fast-moving inventory.\n\n"
        f"What immediate operational consequence should the partners anticipate if this balance is not prioritized?"
    )

    options = [
        f"Supplier {creditor} will place {biz} on immediate 'Stop Supply' and refuse further orders, preventing {biz} from servicing its own retail customers.",
        f"Supplier {creditor} will automatically forgive the entire debt as a promotional marketing expense.",
        f"The South African Reserve Bank will adjust its repo rate.",
        f"The business's general sales staff will automatically receive higher commission.",
    ]
    ans_idx = 0

    worked = (
        f"**Inventory Cutoff Risk ({creditor})**\n\n"
        f"- **Creditor**: {creditor} (provides 70% of key trading inventory)\n"
        f"- **Status**: {rand_fmt(amt_overdue)} in 60-day column (overdue)\n"
        f"- **Supplier Policy**: Suppliers apply stop-supply just like {biz} does to debtors. When accounts exceed terms, the supplier freezes credit dispatch.\n"
        f"- **Commercial Consequence**: Trading stalls completely when out-of-stock on core product lines."
    )

    hints = make_hints(
        "What happens when you default on the supplier that provides 70% of your trading inventory?",
        "They freeze credit supply (stop-supply), leaving the business with empty shelves.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=55, creditor_payment_days=30)
    return finish("35_identifying_slow_paying_creditors_inventory_risk", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Taking advantage of creditor prompt payment discounts vs liquidity."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    inv_val = r.randint(40, 90) * 1000
    disc_pct = 5
    disc_val = int(inv_val * (disc_pct / 100))
    net_pay = inv_val - disc_val

    q_text = (
        f"A major trade supplier offers **{biz}** the following credit terms: **\"5% discount if settled within 10 days; net 30 days\"**. "
        f"The invoice amount is **{rand_fmt(inv_val)}**.\n\n"
        f"If {biz} has sufficient liquidity, how much cash will be paid, and why is taking this settlement discount "
        f"financially superior to delaying payment to day 30?"
    )

    options = [
        f"Cash paid: {rand_fmt(net_pay)} (saving {rand_fmt(disc_val)}); saving 5% for paying 20 days early equates to an annualized return of approximately 96% p.a., vastly exceeding bank overdraft interest rates (~11%–14%).",
        f"Cash paid: {rand_fmt(inv_val)}; discounts are prohibited under South African GAAP.",
        f"Cash paid: {rand_fmt(disc_val)}; the supplier waives the remaining principal balance.",
        f"Cash paid: {rand_fmt(net_pay)}; but it harms the business's credit rating with the supplier.",
    ]
    ans_idx = 0

    worked = (
        f"**Creditor Settlement Discount Economics ({biz})**\n\n"
        f"1. **Gross Invoice**: {rand_fmt(inv_val)}\n"
        f"2. **Discount Earned (5%)**: {rand_fmt(inv_val)} × 5% = {rand_fmt(disc_val)}\n"
        f"3. **Net Cash Paid**: {rand_fmt(net_pay)}\n\n"
        f"**Annualized Cost of Forgoing Discount**:\n"
        f"- Formula: [Discount% ÷ (100 - Discount%)] × [365 ÷ (Full Term - Discount Days)]\n"
        f"- = (5 ÷ 95) × (365 ÷ 20) = 5.26% × 18.25 ≈ **96.0% per annum**!\n"
        f"Failing to take this discount is equivalent to borrowing funds at 96% interest. Managing debtor collections effectively ensures cash is available to capture these massive supplier discounts."
    )

    hints = make_hints(
        "Calculate the 5% discount on the invoice value and compare the annualized rate of return against overdraft interest.",
        f"5% of {rand_fmt(inv_val)} is {rand_fmt(disc_val)}, so net payment is {rand_fmt(net_pay)}. The effective annualized return is ~96%.",
        worked,
    )

    d_spec = build_cash_conversion_cycle_svg(r, business_name=biz, debtor_collection_days=40, creditor_payment_days=10)
    return finish("36_taking_advantage_of_creditor_settlement_discounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Age analysis of disputed invoices: isolating disputed amounts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    tot_bal = r.randint(35, 60) * 1000
    disp_amt = r.randint(10, 18) * 1000
    undisp_amt = tot_bal - disp_amt

    q_text = (
        f"The Debtors Age Analysis for **{debtor}** shows an outstanding balance of **{rand_fmt(tot_bal)}**, "
        f"with **{rand_fmt(disp_amt)}** appearing in the 90-day column. Investigation reveals that the {rand_fmt(disp_amt)} "
        f"relates to damaged stock returned two months ago for which a Credit Note was never processed by {biz}.\n\n"
        f"How should management handle this disputed balance in the credit control records?"
    )

    options = [
        f"Immediately issue a Credit Note for {rand_fmt(disp_amt)} to correct the Debtors Ledger, adjust the aging schedule, and demand immediate settlement of the undisputed current balance of {rand_fmt(undisp_amt)}.",
        f"Hand over debtor {debtor} to collection attorneys for the full {rand_fmt(tot_bal)} including the damaged goods.",
        f"Demand that {debtor} pay the disputed {rand_fmt(disp_amt)} first before examining the damaged goods claim.",
        f"Delete debtor {debtor}'s account entirely from the accounting software without issuing a credit note.",
    ]
    ans_idx = 0

    worked = (
        f"**Managing Disputed Invoices in Age Analysis ({debtor})**\n\n"
        f"1. **Diagnosis**: Debtor {debtor} is withholding payment because {biz} failed to process an authorized return of damaged goods ({rand_fmt(disp_amt)}).\n"
        f"2. **Corrective Action**:\n"
        f"   - Issue an authentic Credit Note for {rand_fmt(disp_amt)} (Debit Debtors Allowances / VAT Control, Credit Debtors Control).\n"
        f"   - Eliminate the aged dispute from the 90-day column.\n"
        f"3. **Enforce Undisputed Debt**: Once the legitimate deduction is processed, hold the debtor strictly accountable for the remaining undisputed {rand_fmt(undisp_amt)}."
    )

    hints = make_hints(
        "If a customer refuses to pay because they returned damaged stock that was never credited, what internal document must be issued first?",
        "Issue a Credit Note for the damaged stock, remove it from the aged balance, and collect the undisputed balance.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, total_balance=tot_bal, credit_limit=tot_bal + 5000, val_curr=undisp_amt, val_30=0, val_60=0, val_90=disp_amt)
    return finish("37_age_analysis_of_disputed_invoices_isolation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Impact of poor debtor collection on bank overdraft limits and rating."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    overdraft_lim = r.randint(150, 300) * 1000
    pct_overdue = r.randint(45, 65)

    q_text = (
        f"**{biz}** applies to Standard Bank for an increase in its commercial bank overdraft facility from "
        f"**{rand_fmt(overdraft_lim)}** to **{rand_fmt(overdraft_lim + 100000)}**. The bank's risk manager inspects "
        f"{biz}'s Debtors Age Analysis and discovers that **{pct_overdue}%** of the total debtor book is over 60 days overdue.\n\n"
        f"How will the bank most likely respond to this loan application based on credit risk principles?"
    )

    options = [
        f"Decline the overdraft extension and potentially increase the interest rate on the existing facility, because high delinquent receivables indicate poor management control and high default risk.",
        f"Approve the overdraft immediately because overdue debtors count as guaranteed immediate liquid cash.",
        f"Offer an interest-free long-term mortgage loan to reward the partners.",
        f"Instruct SARS to collect the overdue debts on behalf of the commercial bank.",
    ]
    ans_idx = 0

    worked = (
        f"**Bank Credit Assessment & Debtor Delinquency ({biz})**\n\n"
        f"- **Overdraft Limit Requested**: Increase of R100 000 above {rand_fmt(overdraft_lim)}\n"
        f"- **Debtor Book Delinquency**: {pct_overdue}% over 60 days overdue\n"
        f"- **Commercial Bank Perspective**:\n"
        f"  1. A commercial bank views debtors as the primary collateral for short-term working capital loans.\n"
        f"  2. An aging profile where {pct_overdue}% is delinquent indicates systematic credit control breakdown, high bad debt exposure, and cash flow insolvency.\n"
        f"  3. Rather than lending more money into a cash leak, the bank will refuse the increase and require strict collection enforcement."
    )

    hints = make_hints(
        "Does a high percentage of overdue customer debts make a business look safe or risky to a bank?",
        "It signals high default risk; the bank will reject the overdraft extension or demand collateral.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=2, customer_name=biz)
    return finish("38_impact_of_poor_collections_on_bank_overdraft_rating", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Monitoring major customer concentration risk in debtors book."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    major_customer = "MegaBuild Contractors"

    tot_book = r.randint(500, 900) * 1000
    conc_pct = r.randint(48, 62)
    major_bal = int(tot_book * (conc_pct / 100))

    q_text = (
        f"The total Debtors Ledger balance of **{biz}** is **{rand_fmt(tot_book)}**. The Debtors Age Analysis "
        f"shows that a single customer, **{major_customer}**, accounts for **{rand_fmt(major_bal)}** "
        f"(**{conc_pct}%** of the entire debtor book), with substantial amounts in 60 and 90-day aging.\n\n"
        f"Why is this level of customer concentration considered a severe financial risk for {biz}?"
    )

    options = [
        f"Concentration risk: if {major_customer} defaults, enters business rescue, or delays payment, {biz} faces immediate cash insolvency; prudent credit policy dictates capping any single debtor to a maximum of 10%–15% of the total book.",
        f"It indicates that {biz} is selling goods at too high a gross profit margin to {major_customer}.",
        f"It automatically requires {biz} to convert into a public company listed on the JSE.",
        f"It means {major_customer} becomes the legal owner of 50% of {biz}'s partnership equity.",
    ]
    ans_idx = 0

    worked = (
        f"**Customer Concentration Risk Analysis ({biz})**\n\n"
        f"- **Total Debtor Book**: {rand_fmt(tot_book)}\n"
        f"- **{major_customer} Balance**: {rand_fmt(major_bal)} ({conc_pct}%)\n"
        f"- **Best Practice Benchmark**: No single customer should exceed 10%–15% of the total book.\n\n"
        f"**Vulnerability**:\n"
        f"1. **Solvency Threat**: If {major_customer} fails, {biz} loses more than half its receivables.\n"
        f"2. **Loss of Leverage**: Because {major_customer} is so large, {biz} management is often afraid to enforce stop-supply or charge interest, allowing delinquency to spiral out of control."
    )

    hints = make_hints(
        "What happens if one single customer owes over 50% of your total debts and they go bankrupt?",
        "The business faces immediate insolvency. Prudent credit policy caps single-debtor exposure to 10%–15%.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=2, customer_name=major_customer)
    return finish("39_monitoring_major_customer_concentration_risk", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Evaluating debtor default risk in seasonal economic cycles."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"**{biz}** sells agricultural hardware and fertilizers on credit to local farming enterprises in the Free State. "
        f"The Debtors Age Analysis shows elevated 60 and 90-day balances during winter before the summer grain harvest.\n\n"
        f"How should credit management adapt credit control procedures to accommodate seasonal cash flow cycles "
        f"without jeopardizing business liquidity?"
    )

    options = [
        "Structure tailored seasonal credit agreements (e.g. structured post-harvest balloon settlements with registered security or crop liens), while keeping off-season limits conservative to prevent over-extension.",
        "Immediately sue all farming debtors in court as soon as an account reaches 31 days overdue in mid-winter.",
        "Abolish all credit sales and operate strictly on a cash-only basis year-round.",
        "Write off all seasonal balances as bad debts at the end of each winter month.",
    ]
    ans_idx = 0

    worked = (
        f"**Seasonal Economic Cycles in Credit Management ({biz})**\n\n"
        f"- **Context**: Agricultural and tourism enterprises experience cyclical cash flows dependent on harvest or holiday seasons.\n"
        f"- **Credit Adaptation**:\n"
        f"  1. **Structured Terms**: Align settlement due dates with the debtor's cash realization cycle (e.g. payment due after maize harvest in July/August).\n"
        f"  2. **Security Requirements**: Secure seasonal credit with registered crop liens, notarial bonds, or personal guarantees.\n"
        f"  3. **Rigid Monitoring**: Distinguish between predictable seasonal payment deferrals and chronic non-viable default."
    )

    hints = make_hints(
        "In seasonal industries like agriculture, when can farmers realistically pay for fertilizer and seeds?",
        "After harvest; credit agreements should align payment due dates with harvest cash flows while securing debts.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=3, customer_name=biz)
    return finish("40_evaluating_debtor_default_risk_in_seasonal_cycles", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: INTERNAL CONTROL, CREDIT VETTING, GOVERNANCE & MASTER CASES
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Credit vetting procedures for new applicants."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    applicant = "Zenith Retail Enterprise"

    q_text = (
        f"**{applicant}** submits a formal application to open a 30-day credit account with **{biz}** with an "
        f"initial credit limit request of **R80 000**. Which multi-step credit vetting sequence must {biz} execute "
        f"before approving the credit facility?"
    )

    options = [
        "Obtain a signed Credit Application Form with trade references, verify credit bureau history (TransUnion/Experian), contact at least three independent suppliers for payment track records, and inspect recent bank statements / audited financials.",
        "Immediately approve the R80 000 credit limit based purely on the applicant's polite demeanor and verbal assurances.",
        f"Require the applicant to buy partnership equity in {biz} before issuing any invoices.",
        "Grant credit only after the applicant has traded for 5 years on cash without any references.",
    ]
    ans_idx = 0

    worked = (
        f"**Objective Credit Vetting Sequence ({biz})**\n\n"
        f"1. **Formal Application Form**: Captures full legal entity details, directors/partners' IDs, and bank details.\n"
        f"2. **Credit Bureau Search**: Evaluates credit score, payment history, default judgments, or pending legal actions.\n"
        f"3. **Trade References**: Contacting 3 independent trade creditors to verify credit limit, terms, and actual payment timeliness.\n"
        f"4. **Financial Capability**: Assessing bank statements or audited financial statements to confirm cash flow liquidity.\n"
        f"5. **Personal Suretyship**: Securing signed deeds of suretyship from directors/owners."
    )

    hints = make_hints(
        "What checks should a prudent business run before letting a new customer take R80 000 worth of stock on credit?",
        "Credit application, credit bureau report, 3 independent trade references, and audited financials/bank statements.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=1, customer_name=applicant)
    return finish("41_credit_vetting_procedures_for_new_applicants", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Setting objective credit limits based on debtor turnover and risk."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = pick(r, DEBTOR_NAMES)

    monthly_turnover = r.randint(25, 60) * 1000
    credit_limit = monthly_turnover

    q_text = (
        f"When establishing an objective credit limit for debtor **{debtor}**, the credit manager of **{biz}** "
        f"evaluates the customer's verifiable monthly stock requirement of **{rand_fmt(monthly_turnover)}** "
        f"under standard **30-day net terms**.\n\n"
        f"Why is setting a formal credit limit vital, and what benchmark should determine its initial ceiling?"
    )

    options = [
        f"The credit limit establishes a maximum allowable debt exposure ({rand_fmt(credit_limit)}) corresponding to one normal billing cycle, preventing the debtor from overtrading and capping {biz}'s maximum potential loss in the event of default.",
        f"The credit limit is set to zero so that the debtor cannot buy any goods on credit under any circumstances.",
        f"The credit limit must equal the total annual sales of {biz} regardless of the debtor's size.",
        f"The credit limit is designed to restrict how many cash retail sales {biz} can make in a year.",
    ]
    ans_idx = 0

    worked = (
        f"**Setting Objective Credit Limits ({debtor})**\n\n"
        f"- **Monthly Purchasing Need**: {rand_fmt(monthly_turnover)}\n"
        f"- **Credit Terms**: 30 days\n"
        f"- **Objective Baseline**: {rand_fmt(credit_limit)} (one month of purchases)\n\n"
        f"**Managerial Importance**:\n"
        f"1. **Caps Loss Exposure**: If {debtor} fails, total loss is capped at {rand_fmt(credit_limit)}.\n"
        f"2. **Prevents Overtrading**: Ensures customers do not order beyond their verifiable repayment capacity.\n"
        f"3. **IT Controls**: Allows automated ERP order blocks when pending orders exceed the approved limit."
    )

    hints = make_hints(
        "Why shouldn't a business allow a customer to buy unlimited stock on credit?",
        "A credit limit caps maximum risk exposure and prevents customer overtrading based on their monthly repayment capacity.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, total_balance=credit_limit, credit_limit=credit_limit, val_curr=credit_limit, val_30=0, val_60=0, val_90=0)
    return finish("42_setting_objective_credit_limits_and_risk_scoring", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Segregation of duties in credit management."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In designing internal controls for the sales and credit cycle of **{biz}**, the external auditor "
        f"emphasizes the principle of **Segregation of Duties**. Which separation of responsibilities is "
        f"essential to prevent fraud, unauthorized credit limits, and concealed bad debts?"
    )

    options = [
        "The Credit Controller who approves credit limits and monitors the Debtors Age Analysis must be independent of both the Sales Team (who earn commissions on sales volume) and the Cashier (who receives customer payments).",
        "The same employee who sells the goods must approve the credit limits and handle cash collections directly.",
        f"The warehouse dispatch clerk must be responsible for auditing the financial statements of {biz}.",
        "The cleaner must approve all debtor settlement discounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Segregation of Duties in Credit Management ({biz})**\n\n"
        f"- **Conflict of Interest**:\n"
        f"  * **Sales Team**: Incentivized by sales volume and commission; tempted to approve high credit limits for risky customers.\n"
        f"  * **Credit Controller**: Incentivized by prompt debt recovery and low bad debts; evaluates credit objectively.\n"
        f"  * **Cashier**: Handles liquid funds; separating cash handling from debtors ledger updates prevents rolling receipt fraud (lapping).\n"
        f"- **Rule**: Authority to grant credit, dispatch stock, collect cash, and record ledger entries must rest with separate individuals."
    )

    hints = make_hints(
        "Why shouldn't a sales representative on commission be allowed to approve customer credit limits?",
        "Sales staff want high sales volume regardless of default risk; credit approval must be independent.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=1, customer_name=biz)
    return finish("43_segregation_of_duties_in_credit_management", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Monthly supervisory sign-off: credit manager reviewing aged schedules."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"At the conclusion of each month, the senior partner and credit manager of **{biz}** review and sign off "
        f"the compiled **Debtors Age Analysis** for {month}. Which supervisory governance protocol is mandated "
        f"during this formal monthly review?"
    )

    options = [
        "Verifying that total Debtors Ledger balances equal the Debtors Control Account, reviewing all debtors exceeding 60 days, authorizing stop-supply flags, and formally approving any temporary credit limit extensions.",
        "Shredding the aged debtor schedule to maintain total confidentiality from external stakeholders.",
        "Automatically forgiving all overdue balances older than 30 days.",
        "Refusing to allow any customer to pay their outstanding debts until next year.",
    ]
    ans_idx = 0

    worked = (
        f"**Monthly Supervisory Sign-Off Governance ({biz})**\n\n"
        f"The monthly sign-off is a cornerstone internal control:\n"
        f"1. **Reconciliation Check**: Ensures the schedule cross-casts and matches the General Ledger Debtors Control Account.\n"
        f"2. **Delinquency Inspection**: Examines every debtor in the 60d, 90d, and 120d+ columns.\n"
        f"3. **Remedial Decisions**: Authorizes letters of demand, interest charges, stop-supply flags, and legal handovers.\n"
        f"4. **Credit Limit Exceptions**: Validates and signs off on any credit limit increases granted during the month."
    )

    hints = make_hints(
        "What checks does management perform when reviewing the monthly debtors age analysis?",
        "Verify ledger reconciliation, review accounts over 60 days, authorize stop-supply orders, and approve credit limit extensions.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name="SUPERVISORY REVIEW", total_balance=180000, credit_limit=200000, val_curr=110000, val_30=45000, val_60=18000, val_90=7000)
    return finish("44_monthly_supervisory_sign_off_and_limit_extensions", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: The role of credit insurance: insuring large debtor balances."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    debtor = "Titan Engineering Works"

    bal_insured = r.randint(100, 250) * 1000
    indemnity_pct = 80
    payout = int(bal_insured * (indemnity_pct / 100))
    loss = bal_insured - payout

    q_text = (
        f"**{biz}** carries a **Trade Credit Insurance** policy with Credit Guarantee Insurance Corporation (CGIC) "
        f"providing **{indemnity_pct}% indemnity cover** on approved debtor balances. Major customer **{debtor}** "
        f"becomes insolvent owing **{rand_fmt(bal_insured)}**.\n\n"
        f"How much will the credit insurer pay out to {biz}, and what is the strategic value of credit insurance?"
    )

    options = [
        f"The insurer pays {rand_fmt(payout)} ({indemnity_pct}% of {rand_fmt(bal_insured)}), limiting {biz}'s net bad debt loss to only {rand_fmt(loss)}; credit insurance protects operating solvency against catastrophic customer bankruptcies.",
        f"The insurer pays R0 because credit insurance is illegal under South African commercial law.",
        f"The insurer pays {rand_fmt(bal_insured * 2)} as a punitive bonus payment.",
        f"The insurer liquidates {biz} instead of the defaulting debtor.",
    ]
    ans_idx = 0

    worked = (
        f"**Trade Credit Insurance Analysis ({biz})**\n\n"
        f"1. **Gross Debt**: {rand_fmt(bal_insured)}\n"
        f"2. **Insurance Indemnity ({indemnity_pct}%)**: {rand_fmt(bal_insured)} × {indemnity_pct}% = {rand_fmt(payout)}\n"
        f"3. **Net Loss Absorbed by {biz}**: {rand_fmt(loss)}\n\n"
        f"**Strategic Benefits**:\n"
        f"- **Balance Sheet Protection**: Prevents a single major customer collapse from triggering the liquidation of {biz}.\n"
        f"- **Vetting Support**: Credit insurers continuously monitor debtor creditworthiness and set objective insured limits.\n"
        f"- **Bank Financing**: Banks readily provide working capital loans against insured debtor books."
    )

    hints = make_hints(
        "Calculate the 80% insurance payout on the insured balance.",
        f"{indemnity_pct}% of {rand_fmt(bal_insured)} is {rand_fmt(payout)}, protecting the business against catastrophic insolvency.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=1, customer_name=debtor)
    return finish("45_the_role_of_credit_insurance_trade_credit_indemnity", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Forensic audit case: detecting unauthorized credit limit overrides."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    sales_rep = "K. Ndlovu"
    debtor = pick(r, DEBTOR_NAMES)

    approved_lim = r.randint(20, 35) * 1000
    actual_owed = approved_lim + r.randint(15, 30) * 1000
    excess = actual_owed - approved_lim

    q_text = (
        f"A forensic audit of **{biz}** reveals that senior sales representative **{sales_rep}** used a supervisor's "
        f"shared password to override the ERP credit limit lock for debtor **{debtor}**, allowing additional credit "
        f"sales of **{rand_fmt(excess)}** when the account was already over its **{rand_fmt(approved_lim)}** limit. "
        f"Debtor {debtor} subsequently defaulted and vanished.\n\n"
        f"Which internal control breakdown enabled this fraud, and what preventative control must be implemented?"
    )

    options = [
        "Control breakdown: password sharing and lack of automated audit trails for credit limit overrides; preventative control: enforce unique biometric/MFA credentials, automated exception alerts to partners, and strict segregation between sales and credit authorization.",
        "Control breakdown: selling goods at too high a gross profit percentage; preventative control: lower prices.",
        "Control breakdown: preparing the Debtors Age Analysis monthly; preventative control: prepare it annually.",
        "Control breakdown: paying sales representatives a salary instead of pure commission.",
    ]
    ans_idx = 0

    worked = (
        f"**Forensic Audit: Unauthorized Credit Override ({sales_rep})**\n\n"
        f"- **Approved Credit Limit**: {rand_fmt(approved_lim)}\n"
        f"- **Actual Outstanding Balance**: {rand_fmt(actual_owed)} (Over limit by {rand_fmt(excess)})\n\n"
        f"**Control Failures**:\n"
        f"1. **Password Sharing**: Compromised access controls enabled an unauthorized employee to bypass IT blocks.\n"
        f"2. **Commission Bias**: Sales reps prioritize immediate volume over long-term collection viability.\n\n"
        f"**Remedial Controls**:\n"
        f"- Enforce unique user logins with Multi-Factor Authentication (MFA).\n"
        f"- Real-time exception log emailed directly to the Financial Partner whenever a credit limit override occurs.\n"
        f"- Zero override authority for sales personnel."
    )

    hints = make_hints(
        "Why was the sales rep able to override the credit limit, and how do you stop it?",
        "Shared passwords and lack of override audit trails; fix via unique credentials, automated partner alerts, and independent credit authority.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor, total_balance=actual_owed, credit_limit=approved_lim, val_curr=approved_lim, val_30=excess // 2, val_60=excess // 2, val_90=0)
    return finish("46_forensic_case_unauthorized_credit_limit_overrides", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Forensic audit case: identifying rolling receipt fraud (lapping / teeming and lading)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    cashier = "M. Dube"
    debtor_a = "S. Dlamini"
    debtor_b = "N. Sithole"

    amt_stolen = r.randint(10, 25) * 1000

    q_text = (
        f"An internal auditor investigating the Debtors Ledger of **{biz}** observes that several reputable customers "
        f"repeatedly show balances in the 30-day and 60-day aging columns, despite producing bank deposit slips proving "
        f"they paid on time. Cashier **{cashier}** is suspected of **rolling receipt fraud (lapping / teeming and lading)**.\n\n"
        f"How does lapping operate, and what internal control will immediately prevent it?"
    )

    options = [
        f"Lapping occurs when the cashier intercepts a cash payment from Debtor A ({rand_fmt(amt_stolen)}) for personal use, then uses a subsequent payment from Debtor B to cover Debtor A's account, creating artificial aging across accounts; prevented by segregating cash handling from ledger posting and issuing automated digital receipts.",
        f"Lapping occurs when the business charges excessive compound interest on overdue customer accounts; prevented by eliminating all overdue interest charges permanently.",
        f"Lapping occurs when credit debtors settle their accounts early to claim prompt settlement discounts; prevented by banning early settlement discounts on invoices.",
        f"Lapping is an automated accounting software calculation error caused by South African comma decimal formatting; prevented by switching ledgers to manual paper.",
    ]
    ans_idx = 0

    worked = (
        f"**Forensic Audit: Lapping / Teeming and Lading ({cashier})**\n\n"
        f"1. **Mechanism of Fraud**:\n"
        f"   - Cashier steals cash received from Debtor A ({debtor_a}).\n"
        f"   - To prevent Debtor A receiving an overdue notice, the cashier credits Debtor A when Debtor B ({debtor_b}) makes a payment.\n"
        f"   - Debtor B's payment is covered later by Debtor C, creating a perpetual rolling delay in accounting records.\n"
        f"2. **Manifestation in Age Analysis**:\n"
        f"   - Accounts of prompt-paying customers appear chronically in the 30-day or 60-day column.\n"
        f"3. **Preventative Controls**:\n"
        f"   - Strict separation of duties: Cashier must NEVER have access to debtor ledger records.\n"
        f"   - Mandatory pre-numbered electronic receipts automatically emailed/SMSed to customers upon payment."
    )

    hints = make_hints(
        "What is lapping (teeming and lading) in cash receipting and debtor accounts?",
        "Stealing a payment from one debtor and concealing it by applying a later payment from a second debtor; prevented by separating cash receipting from ledger posting.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name=debtor_a, total_balance=amt_stolen, credit_limit=amt_stolen + 10000, val_curr=0, val_30=amt_stolen, val_60=0, val_90=0)
    return finish("47_forensic_case_identifying_rolling_receipt_fraud_lapping", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Preparing an executive management memo on debtor book health."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    tot_book = r.randint(400, 750) * 1000
    curr_pct = r.randint(35, 45)
    pct_30 = 25
    pct_60 = 18
    pct_90 = 100 - (curr_pct + pct_30 + pct_60)

    val_curr = int(tot_book * (curr_pct / 100))
    val_30 = int(tot_book * (pct_30 / 100))
    val_60 = int(tot_book * (pct_60 / 100))
    val_90 = tot_book - (val_curr + val_30 + val_60)

    overdue_val = val_30 + val_60 + val_90
    overdue_pct = 100 - curr_pct

    q_text = (
        f"As credit manager of **{biz}**, you draft an executive memorandum for the partners analyzing the "
        f"end-of-{month} Debtors Age Analysis. The total debtor book is **{rand_fmt(tot_book)}**, with "
        f"Current at **{curr_pct}%** ({rand_fmt(val_curr)}), 30 days at **{pct_30}%** ({rand_fmt(val_30)}), "
        f"60 days at **{pct_60}%** ({rand_fmt(val_60)}), and 90+ days at **{pct_90}%** ({rand_fmt(val_90)}).\n\n"
        f"What is your executive diagnosis of the debtor book health and primary policy recommendation?"
    )

    options = [
        f"Diagnosis: Highly delinquent and distressed debtor book with {overdue_pct}% ({rand_fmt(overdue_val)}) overdue beyond 30 days; Recommendation: immediately enforce stop-supply orders on 60d and 90d debtors, charge overdue interest, and hand over 90d+ accounts to legal collection.",
        f"Diagnosis: Exceptionally healthy debtor book; Recommendation: increase all customer credit limits by 50% and extend terms to 90 days.",
        f"Diagnosis: Cash flow surplus; Recommendation: pay all trade suppliers six months in advance.",
        f"Diagnosis: VAT calculation error; Recommendation: stop charging VAT on credit sales.",
    ]
    ans_idx = 0

    worked = (
        f"**Executive Management Memo on Debtor Health ({biz})**\n\n"
        f"- **Total Debtor Book**: {rand_fmt(tot_book)}\n"
        f"- **Current (0–30d)**: {curr_pct}% ({rand_fmt(val_curr)})\n"
        f"- **Total Overdue (>30d)**: {overdue_pct}% ({rand_fmt(overdue_val)})\n"
        f"- **Critical Danger Zone (60d–90d+)**: {pct_60 + pct_90}% ({rand_fmt(val_60 + val_90)})\n\n"
        f"**Executive Diagnosis**:\n"
        f"Only {curr_pct}% of the debtor book is complying with 30-day terms. Over {rand_fmt(overdue_val)} of working capital is trapped in overdue accounts, starving the business of operating cash.\n\n"
        f"**Action Plan**:\n"
        f"1. Freeze accounts (stop supply) on all debtors in 60d and 90d+ categories.\n"
        f"2. Levy statutory interest (prime + 2%) on overdue amounts.\n"
        f"3. Issue final 7-day letters of demand on 90d+ balances before legal handover."
    )

    hints = make_hints(
        "Evaluate the percentage of debts beyond the 30-day term. If more than 50% is overdue, what is the health diagnosis?",
        f"{overdue_pct}% is overdue, indicating severe delinquency that requires immediate stop-supply and collection escalation.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name="EXECUTIVE MEMO", total_balance=tot_book, credit_limit=tot_book, val_curr=val_curr, val_30=val_30, val_60=val_60, val_90=val_90)
    return finish("48_preparing_executive_management_memo_on_debtor_health", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Evaluating trade-off between strict credit control vs loose credit."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    strict_sales = r.randint(400, 600) * 1000
    strict_bad_debt_pct = 1
    strict_bad_debt = int(strict_sales * 0.01)

    loose_sales = int(strict_sales * 1.30)
    loose_bad_debt_pct = 8
    loose_bad_debt = int(loose_sales * 0.08)

    q_text = (
        f"The partners of **{biz}** debate whether to adopt a **Strict Credit Policy** or a **Relaxed (Loose) Credit Policy**:\n\n"
        f"• **Strict Policy**: Annual credit sales of **{rand_fmt(strict_sales)}**, collection period of 30 days, "
        f"and bad debts of **{strict_bad_debt_pct}%** ({rand_fmt(strict_bad_debt)}).\n"
        f"• **Relaxed Policy**: Annual credit sales increase to **{rand_fmt(loose_sales)}**, collection period rises to "
        f"75 days, and bad debts increase to **{loose_bad_debt_pct}%** ({rand_fmt(loose_bad_debt)}).\n\n"
        f"Which managerial insight correctly evaluates the strategic trade-off between these two approaches?"
    )

    options = [
        f"A relaxed policy increases sales volume but sharply elevates default losses ({rand_fmt(loose_bad_debt)}) and working capital interest costs; credit policy must balance sales expansion against the cost of carrying receivables and bad debt write-offs.",
        f"A relaxed credit policy always produces higher net profit because bad debts do not cost the business actual money.",
        f"A strict credit policy is illegal because businesses must grant credit to every person who requests it.",
        f"The two policies produce identical financial results because sales volume has no connection to credit terms.",
    ]
    ans_idx = 0

    worked = (
        f"**Strict vs Relaxed Credit Policy Trade-Off ({biz})**\n\n"
        f"- **Strict Policy**:\n"
        f"  * Sales: {rand_fmt(strict_sales)}\n"
        f"  * Bad Debts ({strict_bad_debt_pct}%): {rand_fmt(strict_bad_debt)}\n"
        f"  * High liquidity, low default risk, but potential lost sales from strict vetting.\n"
        f"- **Relaxed Policy**:\n"
        f"  * Sales: {rand_fmt(loose_sales)} (+30%)\n"
        f"  * Bad Debts ({loose_bad_debt_pct}%): {rand_fmt(loose_bad_debt)} (increases by {rand_fmt(loose_bad_debt - strict_bad_debt)}!)\n"
        f"  * Severe liquidity drain (75 days collection), high overdraft interest.\n\n"
        f"**Managerial Verdict**: Additional gross profit earned from expanded sales must comfortably exceed the extra bad debts, collection costs, and overdraft financing charges."
    )

    hints = make_hints(
        "Compare the extra revenue of a relaxed policy against the extra bad debts and financing costs of waiting 75 days for payment.",
        "A relaxed policy increases sales but causes higher bad debts and overdraft interest. Optimal policy maximizes net profit after carrying costs.",
        worked,
    )

    d_spec = build_credit_risk_matrix_svg(r, selected_quadrant=2, customer_name=biz)
    return finish("49_evaluating_strict_vs_loose_credit_control_trade_off", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Debtors Age Analysis Master Case."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    d1, d2, d3 = DEBTOR_NAMES[0], DEBTOR_NAMES[1], DEBTOR_NAMES[2]

    # D1: Compliant
    bal1, lim1 = 20000, 30000
    c1, t1, s1, n1 = 15000, 5000, 0, 0

    # D2: Overdue, exceeds limit
    bal2, lim2 = 55000, 40000
    c2, t2, s2, n2 = 10000, 15000, 20000, 10000

    # D3: Severe default, 90+ days
    bal3, lim3 = 35000, 30000
    c3, t3, s3, n3 = 0, 5000, 10000, 20000

    tot_book = bal1 + bal2 + bal3
    tot_90 = n1 + n2 + n3

    q_text = (
        f"**{biz}** ({partners}) compiles the end-of-{month} Debtors Age Analysis for three customers (Credit terms: 30 days):\n\n"
        f"| Debtor | Credit Limit | Total Balance | Current | 30 Days | 60 Days | 90+ Days |\n"
        f"| :--- | :--- | :--- | :--- | :--- | :--- | :--- |\n"
        f"| **{d1}** | {rand_fmt(lim1)} | {rand_fmt(bal1)} | {rand_fmt(c1)} | {rand_fmt(t1)} | {rand_fmt(s1)} | {rand_fmt(n1)} |\n"
        f"| **{d2}** | {rand_fmt(lim2)} | {rand_fmt(bal2)} | {rand_fmt(c2)} | {rand_fmt(t2)} | {rand_fmt(s2)} | {rand_fmt(n2)} |\n"
        f"| **{d3}** | {rand_fmt(lim3)} | {rand_fmt(bal3)} | {rand_fmt(c3)} | {rand_fmt(t3)} | {rand_fmt(s3)} | {rand_fmt(n3)} |\n"
        f"| **TOTALS** | — | **{rand_fmt(tot_book)}** | **{rand_fmt(c1+c2+c3)}** | **{rand_fmt(t1+t2+t3)}** | **{rand_fmt(s1+s2+s3)}** | **{rand_fmt(tot_90)}** |\n\n"
        f"Which comprehensive management action plan is correct based on this schedule?"
    )

    options = [
        f"1. {d1}: Good account within limit, send standard statement; 2. {d2}: Exceeds limit by {rand_fmt(bal2 - lim2)} with {rand_fmt(s2+n2)} overdue >60d — stop supply, charge overdue interest, and demand immediate reduction; 3. {d3}: {rand_fmt(n3)} in 90+ days — freeze account, issue final 7-day demand, and prepare for legal handover.",
        f"1. {d1}: Hand over to attorneys; 2. {d2}: Double credit limit to {rand_fmt(lim2 * 2)}; 3. {d3}: Write off all debts as Bad Debts immediately.",
        f"1. {d1}: Give 50% discount; 2. {d2}: Ignore the credit limit breach; 3. {d3}: Sell an additional {rand_fmt(20000)} of goods on credit.",
        f"Close down the business immediately because {tot_book} cannot be collected.",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Case Evaluation ({biz})**\n\n"
        f"1. **Debtor {d1}**:\n"
        f"   - Balance: {rand_fmt(bal1)} vs Limit {rand_fmt(lim1)} (Well within limit).\n"
        f"   - Aging: {rand_fmt(c1)} Current, {rand_fmt(t1)} 30 days. Compliant with 30-day terms.\n"
        f"   - **Action**: Send standard monthly statement with thanks.\n\n"
        f"2. **Debtor {d2}**:\n"
        f"   - Balance: {rand_fmt(bal2)} vs Limit {rand_fmt(lim2)} (Exceeds limit by **{rand_fmt(bal2 - lim2)}**).\n"
        f"   - Aging: {rand_fmt(s2 + n2)} overdue beyond 60 days.\n"
        f"   - **Action**: Stop supply immediately. Levy interest on overdue amount. Demand payment to bring balance below {rand_fmt(lim2)}.\n\n"
        f"3. **Debtor {d3}**:\n"
        f"   - Balance: {rand_fmt(bal3)} vs Limit {rand_fmt(lim3)} (Over limit by {rand_fmt(bal3 - lim3)}).\n"
        f"   - Aging: Zero current purchases; **{rand_fmt(n3)}** has remained unpaid for 90+ days.\n"
        f"   - **Action**: Final 7-day letter of demand; if unpaid, handover to collection attorneys and blacklist on credit bureau."
    )

    hints = make_hints(
        "Evaluate each debtor individually: who is within limit, who exceeds limit, and who has balances in 90+ days?",
        f"{d1} is compliant; {d2} exceeds limit by {rand_fmt(bal2 - lim2)} with overdue balances; {d3} has {rand_fmt(n3)} in 90+ days requiring legal escalation.",
        worked,
    )

    d_spec = build_debtors_age_breakdown_bar_svg(r, business_name=biz, debtor_name="MASTER SUMMARY", total_balance=tot_book, credit_limit=lim1 + lim2 + lim3, val_curr=c1+c2+c3, val_30=t1+t2+t3, val_60=s1+s2+s3, val_90=tot_90)
    return finish("50_comprehensive_debtors_age_analysis_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_staged_escalation_level_four_handover_to_attorneys": arch_26,
    "27_legal_collection_costs_passed_to_debtor_account": arch_27,
    "28_re_establishing_payment_plans_acknowledgment_of_debt": arch_28,
    "29_criteria_for_declaring_and_writing_off_bad_debts": arch_29,
    "30_journal_entry_for_bad_debts_and_vat_relief": arch_30,
    "31_creditors_age_analysis_purpose_and_supplier_terms": arch_31,
    "32_comparing_debtors_and_creditors_age_analyses": arch_32,
    "33_credit_mismatch_risk_and_cash_flow_gap": arch_33,
    "34_strategies_to_align_cash_conversion_cycle": arch_34,
    "35_identifying_slow_paying_creditors_inventory_risk": arch_35,
    "36_taking_advantage_of_creditor_settlement_discounts": arch_36,
    "37_age_analysis_of_disputed_invoices_isolation": arch_37,
    "38_impact_of_poor_collections_on_bank_overdraft_rating": arch_38,
    "39_monitoring_major_customer_concentration_risk": arch_39,
    "40_evaluating_debtor_default_risk_in_seasonal_cycles": arch_40,
    "41_credit_vetting_procedures_for_new_applicants": arch_41,
    "42_setting_objective_credit_limits_and_risk_scoring": arch_42,
    "43_segregation_of_duties_in_credit_management": arch_43,
    "44_monthly_supervisory_sign_off_and_limit_extensions": arch_44,
    "45_the_role_of_credit_insurance_trade_credit_indemnity": arch_45,
    "46_forensic_case_unauthorized_credit_limit_overrides": arch_46,
    "47_forensic_case_identifying_rolling_receipt_fraud_lapping": arch_47,
    "48_preparing_executive_management_memo_on_debtor_health": arch_48,
    "49_evaluating_strict_vs_loose_credit_control_trade_off": arch_49,
    "50_comprehensive_debtors_age_analysis_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

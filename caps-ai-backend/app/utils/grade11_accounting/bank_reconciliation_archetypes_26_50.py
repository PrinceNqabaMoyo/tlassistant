"""Grade 11 Accounting: Bank Reconciliation — Archetypes 26 to 50.

Covers:
- Bank Account in the General Ledger: Balancing & Overdraft Continued (26–30)
- Bank Reconciliation Statement (BRS) Architecture & Mechanics (31–40)
- Internal Control, Fraud Prevention & Master Integration (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Bank reconciliation.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.bank_reconciliation_common import (
    BUSINESS_NAMES,
    MONTHS_SEQUENCE,
    build_bank_reconciliation_bridge_svg,
    build_brs_two_column_statement_svg,
    build_cash_control_fraud_radar_svg,
    build_dual_perspective_t_account_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: BANK ACCOUNT & LEDGER ADJUSTMENTS CONTINUED
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Accounting Equation analysis of bank reconciliation journal entries."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    bank_fees = r.randint(350, 750)

    q_text = (
        f"Bank service charges of **{rand_fmt(bank_fees)}** debited by **{bank}** are recorded in the CPJ of **{biz}**. "
        f"What is the exact impact of this adjustment on the **Fundamental Accounting Equation** (Assets = Owner's Equity + Liabilities)?"
    )

    options = [
        f"Assets decrease by {rand_fmt(bank_fees)} (Bank); Owner's Equity decreases by {rand_fmt(bank_fees)} (Bank Charges expense); Liabilities: 0.",
        f"Assets decrease by {rand_fmt(bank_fees)}; Liabilities increase by {rand_fmt(bank_fees)}; Owner's Equity: 0.",
        f"Assets increase by {rand_fmt(bank_fees)}; Owner's Equity increases by {rand_fmt(bank_fees)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(bank_fees)}; Liabilities decrease by {rand_fmt(bank_fees)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Accounting Equation Analysis of Bank Charges ({biz})**\n\n"
        f"- **Double-Entry**: Debit **Bank Charges** (Expense), Credit **Bank Account** (Asset).\n"
        f"- **Impact on Assets ($A$)**:\n"
        f"  * Bank account is credited $\\rightarrow$ **Assets: -{rand_fmt(bank_fees)}**.\n"
        f"- **Impact on Owner's Equity ($OE$)**:\n"
        f"  * Bank Charges is an operational expense reducing net profit $\\rightarrow$ **Owner's Equity: -{rand_fmt(bank_fees)}**.\n"
        f"- **Impact on Liabilities ($L$)**:\n"
        f"  * No external debt or creditor is affected $\\rightarrow$ **Liabilities: 0**.\n"
        f"- **Proof**: `-R{bank_fees} = -R{bank_fees} + R0` (Equilibrium maintained)."
    )

    hints = make_hints(
        "Bank fees reduce your cash in the bank and reduce your profit. How does that affect A and OE?",
        "Assets decrease because bank cash decreases. Owner's Equity decreases because expenses reduce profit.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("26_accounting_equation_analysis_of_bank_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Correcting business bookkeeping transposition errors."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    # Transposition error: e.g. 740 recorded as 470 or 830 as 380
    actual_amt = 8300
    wrong_amt = 3800
    diff = actual_amt - wrong_amt

    q_text = (
        f"Cheque No. 412 issued to Telkom for telephone expense was correctly drawn and cleared by **{bank}** for **{rand_fmt(actual_amt)}**, "
        f"but the bookkeeper of **{biz}** recorded it in the CPJ as **{rand_fmt(wrong_amt)}** (a digit transposition error). "
        f"How is this error corrected in the cash journals?"
    )

    options = [
        f"Record the shortfall of {rand_fmt(diff)} in the CPJ: Bank {rand_fmt(diff)} and Telephone {rand_fmt(diff)}.",
        f"Record {rand_fmt(diff)} in the CRJ: Bank {rand_fmt(diff)} and Telephone {rand_fmt(diff)}.",
        f"Enter {rand_fmt(diff)} in the CREDIT column of the Bank Reconciliation Statement.",
        f"Cancel Cheque No. 412 completely and issue a new cheque in the next month.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Transposition Error ({biz})**\n\n"
        f"- **True Payment**: `{rand_fmt(actual_amt)}` (Telkom)\n"
        f"- **Recorded in CPJ**: `{rand_fmt(wrong_amt)}` (understated)\n"
        f"- **Understatement Amount**: `{rand_fmt(actual_amt)} - {rand_fmt(wrong_amt)} = {rand_fmt(diff)}`\n"
        f"- **Correction Procedure**: The business deducted too little cash. Record the difference in the **Cash Payments Journal (CPJ)**:\n"
        f"  * **Bank column**: `{rand_fmt(diff)}`\n"
        f"  * **Sundry Accounts (Telephone)**: `{rand_fmt(diff)}`\n"
        f"- This brings the total recorded payment to `{rand_fmt(wrong_amt)} + {rand_fmt(diff)} = {rand_fmt(actual_amt)}`."
    )

    hints = make_hints(
        "Did the bookkeeper deduct too much or too little money in the CPJ?",
        "R3 800 was deducted instead of R8 300. The missing R4 500 must be entered as an additional payment in the CPJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("27_correcting_business_bookkeeping_transposition_errors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Correcting business error: payment posted as receipt."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    amt = r.randint(15, 45) * 100
    double_amt = amt * 2

    q_text = (
        f"An electronic debit order of **{rand_fmt(amt)}** for insurance was mistakenly entered in the **Cash Receipts Journal (CRJ)** "
        f"instead of the **Cash Payments Journal (CPJ)** by an inexperienced accounts clerk at **{biz}**. "
        f"To rectify the Bank Account and Insurance expense accurately in the cash books, what entry is required?"
    )

    options = [
        f"Record {rand_fmt(double_amt)} in the CPJ (Bank {rand_fmt(double_amt)}, Insurance {rand_fmt(double_amt)}) to cancel the bogus receipt and record the true payment.",
        f"Record {rand_fmt(amt)} in the CPJ; the CRJ entry will balance itself at year-end.",
        f"Enter {rand_fmt(double_amt)} in the CREDIT column of the Bank Reconciliation Statement.",
        f"Delete the CRJ page and rewrite the cash receipts journal from scratch.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Payment Entered as Receipt ({biz})**\n\n"
        f"- **Error Analysis**:\n"
        f"  * A cash outflow of `{rand_fmt(amt)}` was erroneously recorded as an inflow (`+{rand_fmt(amt)}` in CRJ).\n"
        f"  * The bank account is currently distorted by **double the amount**: `{rand_fmt(amt)} - (-{rand_fmt(amt)}) = {rand_fmt(double_amt)}`.\n"
        f"- **Correction Procedure**:\n"
        f"  * Record an entry of **{rand_fmt(double_amt)}** in the **Cash Payments Journal (CPJ)**:\n"
        f"    - First `{rand_fmt(amt)}` reverses and cancels the incorrect CRJ receipt.\n"
        f"    - Second `{rand_fmt(amt)}` records the actual payment for insurance.\n"
        f"  * **Net Result**: The bank account correctly reflects a net reduction of `{rand_fmt(amt)}`."
    )

    hints = make_hints(
        "If you accidentally added R100 instead of subtracting R100, how much must you subtract to fix it?",
        "You must subtract double the amount (R200) in the CPJ to cancel the mistaken receipt and record the true payment.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("28_correcting_business_error_payment_posted_as_receipt", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Re-establishing debtor liabilities after cheque dishonour."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["S. Zulu", "M. Coetzee", "D. Moodley"])
    chq_val = r.randint(22, 60) * 100
    disc_val = r.choice([100, 150, 200])
    total_debt = chq_val + disc_val

    q_text = (
        f"A cheque of **{rand_fmt(chq_val)}** from debtor **{debtor}** in settlement of a debt of **{rand_fmt(total_debt)}** "
        f"(after **{rand_fmt(disc_val)}** settlement discount was granted) is returned by **{bank}** marked 'R/D'. "
        f"What is the total amount that must now be debited to **{debtor}**'s account in the Debtors Ledger to restore their full liability?"
    )

    options = [
        f"{rand_fmt(total_debt)} (reinstating both the principal cheque amount of {rand_fmt(chq_val)} and the cancelled discount of {rand_fmt(disc_val)}).",
        f"{rand_fmt(chq_val)} (the discount remains granted as goodwill).",
        f"{rand_fmt(disc_val)} (only the discount is recovered).",
        f"{rand_fmt(chq_val - disc_val)} (the discount is deducted as a penalty fee).",
    ]
    ans_idx = 0

    worked = (
        f"**Restoring Debtor Liability After Dishonoured Cheque ({biz})**\n\n"
        f"- When {debtor} settled their account, they were granted a prompt payment discount of `{rand_fmt(disc_val)}` on a `{rand_fmt(total_debt)}` debt.\n"
        f"- Because the cheque bounced (R/D), the customer **failed to pay** and forfeits the discount privilege.\n"
        f"- **Two Entries**:\n"
        f"  1. **CPJ**: Bank `{rand_fmt(chq_val)}`, Debtors Control `{rand_fmt(chq_val)}`.\n"
        f"  2. **General Journal**: Debit Debtors Control `{rand_fmt(disc_val)}`, Credit Discount Allowed `{rand_fmt(disc_val)}`.\n"
        f"- **Total Restored Liability**: `{rand_fmt(chq_val)} + {rand_fmt(disc_val)} = {rand_fmt(total_debt)}`.\n"
        f"- {debtor} owes the full original debt of **{rand_fmt(total_debt)}**."
    )

    hints = make_hints(
        "Does a customer get to keep an early settlement discount if their cheque bounces?",
        "No. Both the bounced cheque and the cancelled discount must be re-debited to the debtor's account.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("29_reestablishing_debtor_liabilities_after_cheque_dishonour", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Evaluating bank overdraft facility limits and interest charges."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    od_limit = r.randint(50, 100) * 1000
    current_od = r.randint(35, 45) * 1000
    pending_chqs = r.randint(18, 30) * 1000
    projected_od = current_od + pending_chqs

    q_text = (
        f"**{biz}** has an agreed bank overdraft limit of **{rand_fmt(od_limit)}** with **{bank}**. "
        f"The current bank statement reflects an overdraft balance of **{rand_fmt(current_od)}**. "
        f"If outstanding cheques totaling **{rand_fmt(pending_chqs)}** are presented by payees today, "
        f"what will be the financial and operational consequence for the business?"
    )

    options = [
        f"Projected overdraft of {rand_fmt(projected_od)} exceeds the agreed limit by {rand_fmt(projected_od - od_limit)}, risking {bank} dishonouring (bouncing) cheques and charging penalty interest.",
        f"The bank will automatically convert the excess into a 20-year mortgage bond at zero interest.",
        f"The overdraft will be cancelled and the business declared bankrupt immediately by the bank manager.",
        f"No consequence because banks are legally prohibited from bouncing cheques drawn by registered partnerships.",
    ]
    ans_idx = 0

    worked = (
        f"**Evaluating Overdraft Facility Limits ({biz})**\n\n"
        f"- Agreed Overdraft Limit: `{rand_fmt(od_limit)}`\n"
        f"- Current Overdraft: `{rand_fmt(current_od)}`\n"
        f"- Outstanding Cheques: `{rand_fmt(pending_chqs)}`\n"
        f"- **Projected Overdraft Exposure**:\n"
        f"  * `{rand_fmt(current_od)} + {rand_fmt(pending_chqs)} = {rand_fmt(projected_od)}`\n"
        f"- **Excess Over Limit**:\n"
        f"  * `{rand_fmt(projected_od)} - {rand_fmt(od_limit)} = {rand_fmt(projected_od - od_limit)}`\n"
        f"- **Consequences**:\n"
        f"  1. {bank} may dishonour (bounce) unpresented cheques marked 'Exceeds Arrangement / R/D'.\n"
        f"  2. Penalty interest rates (prime + 5% or more) will be levied on the unauthorized excess.\n"
        f"  3. Suppliers will lose confidence and suspend credit facilities."
    )

    hints = make_hints(
        "Compare the projected total overdraft with the agreed facility limit.",
        "When cheques presented exceed the facility limit, the bank may dishonour them and levy severe penalties.",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank, is_favourable=False, balance_amount=current_od)
    return finish("30_evaluating_bank_overdraft_limits_and_interest_charges", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: BANK RECONCILIATION STATEMENT (BRS) MECHANICS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Purpose and format of Bank Reconciliation Statement."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"Which statement correctly describes **who compiles** the Bank Reconciliation Statement, **where** it is recorded, "
        f"and its **structural format** under South African curriculum standards?"
    )

    options = [
        "Compiled by the business accountant (NOT the bank) on a separate internal working schedule with Debit and Credit columns to reconcile the Bank Statement balance with the General Ledger Bank Account.",
        "Compiled by the commercial bank manager and sent to the business as a legally binding tax document.",
        "Compiled in the General Journal as a permanent double-entry account with closing transfers to Profit & Loss.",
        "Compiled only at the end of each decade to prove historical cash reserves to the Reserve Bank.",
    ]
    ans_idx = 0

    worked = (
        f"**Format & Compilation of BRS ({biz})**\n\n"
        f"- **Who prepares it**: Compiled by the **business accountant / bookkeeper**, NEVER by the bank.\n"
        f"- **Where it belongs**: It is a **memorandum working schedule** (reconciliation statement), NOT an account in the General Ledger.\n"
        f"- **Format**:\n"
        f"  * Standard 2-column format: **DEBIT (Dr)** and **CREDIT (Cr)**.\n"
        f"  * Starts with: Balance as per Bank Statement.\n"
        f"  * Adjusts for: Outstanding deposits (Credit), Outstanding cheques (Debit), and Bank errors.\n"
        f"  * Ends with: Balance as per General Ledger Bank Account.\n"
        f"  * Totals of both columns must be **identical** to prove mathematical reconciliation."
    )

    hints = make_hints(
        "Who compiles the BRS: the business or the bank? Is it a ledger account or a separate working statement?",
        "The BRS is compiled by the business as a separate two-column schedule to explain timing differences with the bank.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month)
    return finish("31_purpose_and_format_of_bank_reconciliation_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Starting BRS: Balance as per Bank Statement."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    stmt_bal = r.randint(25, 75) * 1000

    q_text = (
        f"The bank statement of **{biz}** on 31 {month} from **{bank}** shows a **favourable credit balance of {rand_fmt(stmt_bal)}**. "
        f"When beginning the compilation of the **Bank Reconciliation Statement**, in which column is this starting balance entered?"
    )

    options = [
        f"In the CREDIT column: 'Balance as per Bank Statement (favourable)': {rand_fmt(stmt_bal)}.",
        f"In the DEBIT column: 'Balance as per Bank Statement': {rand_fmt(stmt_bal)}.",
        f"In neither column; only outstanding cheques are entered in the BRS.",
        f"In the CPJ under Sundry Accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Starting Balance on BRS ({biz})**\n\n"
        f"- The Bank Reconciliation Statement mirrors the records of the bank.\n"
        f"- On the Bank Statement, a **favourable balance** is a **Credit balance** (the bank owes funds to {biz}).\n"
        f"- Therefore, on the BRS, a favourable statement balance is entered in the **CREDIT column**:\n"
        f"  * **Credit: Balance as per Bank Statement: {rand_fmt(stmt_bal)}**.\n"
        f"- Note: If the bank statement were in overdraft (unfavourable), it would be entered in the **DEBIT column**."
    )

    hints = make_hints(
        "A favourable balance on a bank statement is a credit balance. Which column on the BRS does it enter?",
        "Favourable bank statement balance enters the Credit column. Overdraft statement balance enters the Debit column.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, stmt_bal=stmt_bal, stmt_is_credit=True)
    return finish("32_starting_brs_balance_as_per_bank_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Recording Outstanding Deposits in BRS."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    dep_amt = r.randint(12, 45) * 1000

    q_text = (
        f"A deposit of **{rand_fmt(dep_amt)}** made on 31 {month} was recorded in the CRJ of **{biz}**, but was processed "
        f"by **{bank}** only on 2 {MONTHS_SEQUENCE[(MONTHS_SEQUENCE.index(next(m for m in MONTHS_SEQUENCE if m[0] == month)) + 1) % len(MONTHS_SEQUENCE)][0]}. "
        f"Explain why this **Outstanding Deposit** must be entered in the **CREDIT column** of the {month} Bank Reconciliation Statement."
    )

    options = [
        "Because when the bank eventually processes the deposit, it will credit the client's bank account; the BRS anticipates what the bank has yet to do.",
        "Because the deposit is an expense that reduces the business's taxable net income.",
        "Because South African GAAP requires all cash receipts to be credited in every accounting statement.",
        "Because the deposit was dishonoured and must be refunded to the cashier.",
    ]
    ans_idx = 0

    worked = (
        f"**Why Outstanding Deposits are Credited in BRS ({biz})**\n\n"
        f"- The BRS is a schedule of items the bank still needs to process to bring its records in line with the business.\n"
        f"- The business has already debited Bank in the General Ledger.\n"
        f"- In bank accounting, deposits are **Credits** (increasing the bank's liability to the client).\n"
        f"- Therefore, on the BRS, the outstanding deposit of `{rand_fmt(dep_amt)}` is entered in the **CREDIT column**:\n"
        f"  * **Credit: Outstanding Deposit: {rand_fmt(dep_amt)}**."
    )

    hints = make_hints(
        "What entry will the bank make when it finally processes the deposit?",
        "The bank will credit the deposit. The BRS anticipates this bank credit, so it is placed in the Credit column.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_dep_amt=dep_amt)
    return finish("33_recording_outstanding_deposits_in_brs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Recording Outstanding Cheques and EFT in BRS."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    chq1_num, chq1_amt = r.randint(300, 399), r.randint(4, 12) * 1000
    chq2_num, chq2_amt = r.randint(400, 499), r.randint(6, 18) * 1000
    tot_chqs = chq1_amt + chq2_amt

    q_text = (
        f"On 31 {month}, the CPJ of **{biz}** shows two cheques issued to suppliers that have not yet cleared on the {bank} bank statement: "
        f"Cheque No. {chq1_num} ({rand_fmt(chq1_amt)}) and Cheque No. {chq2_num} ({rand_fmt(chq2_amt)}). "
        f"How are these items presented in the **Bank Reconciliation Statement**?"
    )

    options = [
        f"Entered individually in the DEBIT column: Cheque No. {chq1_num} ({rand_fmt(chq1_amt)}) and Cheque No. {chq2_num} ({rand_fmt(chq2_amt)}) [total debits: {rand_fmt(tot_chqs)}].",
        f"Entered in the CREDIT column as unearned credits.",
        f"Deducted from the CRJ total before posting to the General Ledger.",
        f"Combined into a single entry in the CPJ as a contra entry.",
    ]
    ans_idx = 0

    worked = (
        f"**Presenting Outstanding Cheques in BRS ({biz})**\n\n"
        f"- Outstanding cheques are listed **individually with their cheque numbers** so they can be tracked in subsequent months.\n"
        f"- When payees present cheques, {bank} will **debit** the account.\n"
        f"- Therefore, both are entered in the **DEBIT column** of the BRS:\n"
        f"  * **Debit: Outstanding Cheque No. {chq1_num}**: `{rand_fmt(chq1_amt)}`\n"
        f"  * **Debit: Outstanding Cheque No. {chq2_num}**: `{rand_fmt(chq2_amt)}`\n"
        f"- **Total Outstanding Cheque Deductions**: `{rand_fmt(tot_chqs)}`."
    )

    hints = make_hints(
        "Are outstanding cheques listed individually or as a lump sum? In which column of the BRS do they go?",
        "They are listed individually with cheque numbers in the Debit column of the BRS.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_cheque_num=chq1_num, out_cheque_amt=chq1_amt)
    return finish("34_recording_outstanding_cheques_and_eft_in_brs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Stale cheques treatment and removal from BRS."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    chq_num = r.randint(200, 299)
    chq_amt = r.randint(2500, 6800)

    q_text = (
        f"Cheque No. {chq_num} for **{rand_fmt(chq_amt)}** drawn by **{biz}** in favour of a charity was issued 7 months ago. "
        f"It appeared on each of the last six Bank Reconciliation Statements as an outstanding cheque. "
        f"What action must the accountant take in {month} regarding the BRS and the cash journals?"
    )

    options = [
        f"Cancel the cheque by recording {rand_fmt(chq_amt)} in the CRJ (Sundry Accounts: Donations) and REMOVE the cheque permanently from the current BRS.",
        f"Leave the cheque on the BRS permanently until the charity claims the money.",
        f"Transfer {rand_fmt(chq_amt)} to the DEBIT column of the BRS as an unpaid expense.",
        f"Instruct the bank to honour the cheque despite being older than 6 months.",
    ]
    ans_idx = 0

    worked = (
        f"**Cancelling Stale Cheques on BRS ({biz})**\n\n"
        f"- Under South African law, cheques older than **6 months** become **stale** and void.\n"
        f"- If left on the BRS, the reconciliation statement will carry a fictitious timing difference forever.\n"
        f"- **Required Steps**:\n"
        f"  1. **Record in CRJ**: Bank `{rand_fmt(chq_amt)}`, Sundry Accounts (Donations) `{rand_fmt(chq_amt)}` (reversing the original CPJ disbursement).\n"
        f"  2. **Remove from BRS**: Omit Cheque No. {chq_num} from the {month} Bank Reconciliation Statement completely."
    )

    hints = make_hints(
        "A cheque older than 6 months will never clear at the bank. Should it stay on the BRS?",
        "No. Cancel the cheque in the CRJ and remove it from the Bank Reconciliation Statement.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, stale_cancel_score=95)
    return finish("35_stale_cheques_treatment_and_removal_from_brs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Post-dated cheques received from debtors treatment."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    chq_amt = r.randint(5, 18) * 1000

    q_text = (
        f"On 25 {month}, **{biz}** received a cheque for **{rand_fmt(chq_amt)}** from debtor S. Sithole dated 25th of the FOLLOWING month. "
        f"How must this **post-dated cheque received** be treated in {month}'s accounting records and Bank Reconciliation Statement?"
    )

    options = [
        "Kept securely in the cash safe / post-dated cheque register until its maturity date; it is NOT entered in the CRJ and NOT entered on the BRS in the current month.",
        "Entered immediately in the CRJ and shown as an Outstanding Deposit on the BRS.",
        "Entered in the CPJ as an unearned deposit liability.",
        "Deposited at the bank immediately with a request to backdate the funds.",
    ]
    ans_idx = 0

    worked = (
        f"**Post-Dated Cheque Received Treatment ({biz})**\n\n"
        f"- **Rule**: A post-dated cheque is NOT legal tender and cannot be negotiated or banked until the date written on the cheque.\n"
        f"- **Current Month ({month}) Treatment**:\n"
        f"  * **No CRJ Entry**: Money has not been received and cannot be deposited yet.\n"
        f"  * **No BRS Entry**: It is not a timing difference between bank and cash journals.\n"
        f"  * **Internal Control**: Safely filed in the office safe and recorded in the **Post-Dated Cheques Received Register**.\n"
        f"- **When Matured (Next Month)**: Recorded in the CRJ and deposited into **{bank}** on its due date."
    )

    hints = make_hints(
        "Can a business deposit a post-dated cheque before its date? Does it belong in the cash journals before it matures?",
        "No. Post-dated cheques received are not entered in the CRJ or BRS until their maturity date arrives.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("36_post_dated_cheques_received_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Post-dated cheques issued to creditors treatment."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    chq_num = r.randint(501, 599)
    chq_amt = r.randint(8, 25) * 1000

    q_text = (
        f"On 28 {month}, **{biz}** issued cheque No. {chq_num} for **{rand_fmt(chq_amt)}** post-dated to the 15th of next month to supplier Delta Traders. "
        f"The cheque was recorded in the CPJ on 28 {month}. How must this cheque appear on the {month} **Bank Reconciliation Statement**?"
    )

    options = [
        f"Listed in the DEBIT column of the BRS as an Outstanding Cheque No. {chq_num} for {rand_fmt(chq_amt)}.",
        f"Listed in the CREDIT column of the BRS as an unearned supplier credit.",
        f"Omitted completely from the BRS because post-dated cheques cannot be reconciled.",
        f"Cancelled in the CRJ on 31 {month} and re-entered in next month's CPJ.",
    ]
    ans_idx = 0

    worked = (
        f"**Post-Dated Cheque Issued Treatment ({biz})**\n\n"
        f"- **Standard Practice**: Because the payment was written into the CPJ in {month}, the business's Bank Account in the General Ledger was **already credited** (`-{rand_fmt(chq_amt)}`).\n"
        f"- However, **{bank}** will refuse to pay the cheque before its maturity date.\n"
        f"- Therefore, on 31 {month}, the bank statement balance is higher than the business Bank Account by `{rand_fmt(chq_amt)}`.\n"
        f"- **BRS Presentation**: Must be listed as an **Outstanding Cheque in the DEBIT column**:\n"
        f"  * **Debit: Outstanding Cheque No. {chq_num}: {rand_fmt(chq_amt)}**."
    )

    hints = make_hints(
        "If a cheque was entered in the CPJ, how does the BRS balance the difference with the bank statement?",
        "Since it was entered in the CPJ, it must be listed as an Outstanding Cheque in the Debit column of the BRS until it clears.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_cheque_num=chq_num, out_cheque_amt=chq_amt)
    return finish("37_post_dated_cheques_issued_treatment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Correcting bank errors: incorrectly debited by bank."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    err_amt = r.randint(18, 55) * 100
    other_firm = "Apex Motors Ltd"

    q_text = (
        f"On the bank statement of **{biz}**, **{bank}** erroneously debited **{rand_fmt(err_amt)}** for a cheque drawn by **{other_firm}** "
        f"(an unrelated client). How is this **Bank Error** corrected in the reconciliation process?"
    )

    options = [
        f"Entered in the CREDIT column of the Bank Reconciliation Statement as: 'Bank Error: incorrect debit to be reversed by {bank}': {rand_fmt(err_amt)}.",
        f"Recorded in the CPJ of {biz} under Sundry Expenses.",
        f"Entered in the DEBIT column of the Bank Reconciliation Statement.",
        f"Recorded in the CRJ as an unexpected cash windfall.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Bank Error (Incorrect Debit) ({biz})**\n\n"
        f"- **The Error**: {bank} deducted `{rand_fmt(err_amt)}` from {biz}'s account by mistake (belonged to {other_firm}).\n"
        f"- **Why NOT in Cash Journals**: The business made no error; its cash journals must NOT be altered for mistakes made by the bank.\n"
        f"- **BRS Treatment**: The bank must credit the money back to restore the account.\n"
        f"- Therefore, the BRS reflects this future bank correction in the **CREDIT column**:\n"
        f"  * **Credit: Bank error: incorrect debit to be reversed by {bank}: {rand_fmt(err_amt)}**.\n"
        f"- The accountant must immediately notify {bank} in writing to demand prompt reversal."
    )

    hints = make_hints(
        "Who made the error: the business or the bank? Where do bank errors go?",
        "Errors made by the bank are NEVER entered in the cash journals. They are corrected on the BRS (Credit column to reverse an incorrect debit).",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, bank_error_credit=err_amt)
    return finish("38_correcting_bank_errors_incorrectly_debited_by_bank", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Correcting bank errors: incorrectly credited by bank."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    err_amt = r.randint(25, 75) * 100

    q_text = (
        f"**{bank}** mistakenly credited **{rand_fmt(err_amt)}** to the bank statement of **{biz}** representing a deposit "
        f"intended for another client. In compiling the **Bank Reconciliation Statement**, how is this error corrected?"
    )

    options = [
        f"Entered in the DEBIT column of the Bank Reconciliation Statement as: 'Bank Error: incorrect credit to be reversed by {bank}': {rand_fmt(err_amt)}.",
        f"Recorded in the CRJ as Miscellaneous Operating Income.",
        f"Entered in the CREDIT column of the Bank Reconciliation Statement.",
        f"Recorded in the CPJ as a donation to the other client.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Bank Error (Incorrect Credit) ({biz})**\n\n"
        f"- **The Error**: {bank} erroneously credited `{rand_fmt(err_amt)}` to {biz}'s account.\n"
        f"- **Principle**: The money does not belong to {biz}. Do NOT record it in the CRJ!\n"
        f"- **BRS Treatment**: The bank will correct the error by debiting the account to remove the excess.\n"
        f"- Therefore, on the BRS, this future reversal is entered in the **DEBIT column**:\n"
        f"  * **Debit: Bank error: incorrect credit to be reversed by {bank}: {rand_fmt(err_amt)}**."
    )

    hints = make_hints(
        "The bank gave you money that isn't yours. How will the bank fix it?",
        "The bank will debit the account to remove the error. Anticipate this bank debit in the Debit column of the BRS.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month)
    return finish("39_correcting_bank_errors_incorrectly_credited_by_bank", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Balancing the BRS: agreeing with General Ledger Bank Account."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    # Let's create an exact balancing scenario
    stmt_bal = 42500  # credit
    out_dep = 15000   # credit
    out_chq = 8500    # debit
    # gl_bal = stmt_bal + out_dep - out_chq = 42500 + 15000 - 8500 = 49000 (debit)
    gl_bal = stmt_bal + out_dep - out_chq

    q_text = (
        f"On 31 {month}, **{biz}**'s bank statement from **{bank}** shows a credit balance of **{rand_fmt(stmt_bal)}**. "
        f"Reconciling items include an outstanding deposit of **{rand_fmt(out_dep)}** and an outstanding cheque of **{rand_fmt(out_chq)}**. "
        f"Calculate the reconciled final balance as per the General Ledger **Bank Account**, and state which column it enters on the BRS."
    )

    options = [
        f"{rand_fmt(gl_bal)} entering the DEBIT column of the BRS to prove column equality.",
        f"{rand_fmt(gl_bal)} entering the CREDIT column of the BRS.",
        f"{rand_fmt(stmt_bal + out_dep + out_chq)} entering the CPJ.",
        f"{rand_fmt(stmt_bal - out_dep)} entering the General Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing the BRS ({biz})**\n\n"
        f"- **Credit Column Items (Inflows / Favourable)**:\n"
        f"  * Balance as per Bank Statement (Cr): `{rand_fmt(stmt_bal)}`\n"
        f"  * Credit Outstanding Deposit: `{rand_fmt(out_dep)}`\n"
        f"  * **Total Credits**: `{rand_fmt(stmt_bal)} + {rand_fmt(out_dep)} = {rand_fmt(stmt_bal + out_dep)}`\n"
        f"- **Debit Column Items (Outflows)**:\n"
        f"  * Debit Outstanding Cheque: `{rand_fmt(out_chq)}`\n"
        f"- **Balancing Figure (General Ledger Bank Account)**:\n"
        f"  * `{rand_fmt(stmt_bal + out_dep)} - {rand_fmt(out_chq)} = {rand_fmt(gl_bal)}` (Debit balance in Bank Account)\n"
        f"- On the BRS, to prove equality, this favourable balance is placed in the **DEBIT column** (`{rand_fmt(gl_bal)}`), making both column totals equal to **{rand_fmt(stmt_bal + out_dep)}**!"
    )

    hints = make_hints(
        "Calculate Total Credits minus Debit Outstanding Cheque. What is the balancing bank account figure?",
        "Evaluate Total Credits = R42 500 + R15 000 = R57 500. Subtract R8 500 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, stmt_bal=stmt_bal, out_dep_amt=out_dep, out_cheque_amt=out_chq, gl_bank_bal=gl_bal)
    return finish("40_balancing_the_brs_agreeing_with_general_ledger_bank", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: INTERNAL CONTROL, FRAUD PREVENTION & MASTER INTEGRATION
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: Segregation of duties in cash management."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In **{biz}**, the managing partners ({partners}) assign cash duties among staff. "
        f"Which arrangement best exemplifies the vital internal control principle of **Segregation of Duties** in bank reconciliation?"
    )

    options = [
        "The cashier who receives daily sales cash and prepares deposit slips must NOT be the person who writes up the cash journals or prepares the monthly bank reconciliation.",
        "A single senior employee performs all cash receipts, cash banking, cheque signing, and bank reconciliations to ensure complete familiarity.",
        "The bank reconciliation is prepared exclusively by the external SARS tax auditor once every three years.",
        "Cheque payments and electronic EFT transfers require only verbal authorization without signed documentary proof.",
    ]
    ans_idx = 0

    worked = (
        f"**Segregation of Duties in Cash Management ({biz})**\n\n"
        f"- **Core Principle**: No single employee should have complete control over an entire cash transaction from inception to reconciliation.\n"
        f"- **Key Divisions of Responsibility**:\n"
        f"  1. **Cash Handling**: The cashier receives money, issues receipts, and prepares bank deposit slips.\n"
        f"  2. **Recording**: An accounting clerk records entries in the CRJ and CPJ from source documents.\n"
        f"  3. **Reconciling**: A separate accountant or internal auditor compares the cash books against the Bank Statement and compiles the BRS.\n"
        f"- **Why**: If the cashier also prepares the bank reconciliation, they could easily conceal stolen cash (teeming and lading) by fabricating false outstanding deposits."
    )

    hints = make_hints(
        "Should the person who touches physical cash also write the journals and check the bank statement?",
        "No. Separating cash handling from accounting and reconciliation prevents fraud and theft.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, segregation_score=95)
    return finish("41_segregation_of_duties_in_cash_and_bank_management", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Detecting rolling cash theft / teeming and lading."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    stolen_amt = r.randint(12, 35) * 1000

    q_text = (
        f"During the monthly bank reconciliation of **{biz}**, the internal auditor discovers that cash sales of **{rand_fmt(stolen_amt)}** "
        f"recorded on 5 October were banked only on 14 October, while cash from 14 October was banked on 22 October. "
        f"What fraudulent practice does this continuous banking lag indicate, and how does it work?"
    )

    options = [
        "Teeming and lading (rolling cash theft): the cashier steals cash from customer A and uses subsequent cash from customer B to cover the initial shortage.",
        "Stale cheque fraud where suppliers alter dates on unpresented payment vouchers.",
        "Overdraft exploitation where the bank levies unauthorized administration penalties.",
        "A standard South African Reserve Bank clearing delay mandated for high-value cash transactions.",
    ]
    ans_idx = 0

    worked = (
        f"**Teeming and Lading / Rolling Cash Theft ({biz})**\n\n"
        f"- **What is happening**: The cashier takes cash received today for personal use.\n"
        f"- When a second customer pays tomorrow, the cashier banks tomorrow's money using today's deposit slip to cover the first theft.\n"
        f"- This creates a **perpetual rolling lag (delay)** between the date recorded in the CRJ and the date stamped by **{bank}** on the deposit slip.\n"
        f"- **Detection**: Revealed during bank reconciliation by comparing **CRJ receipt dates** with **Bank Statement credit dates**.\n"
        f"- **Preventive Measure**: Daily banking policy enforced by independent deposit slip verification."
    )

    hints = make_hints(
        "Why would cash collected on the 5th only appear at the bank on the 14th?",
        "Continuous delays between receipt dates and banking dates indicate teeming and lading (rolling cash theft).",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, deposit_score=35)
    return finish("42_detecting_rolling_cash_theft_teeming_and_lading", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Delayed banking risk and cash retention hazards."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    weekend_cash = r.randint(45, 95) * 1000

    q_text = (
        f"**{biz}** generates weekend cash takings of **{rand_fmt(weekend_cash)}**. The cashier routinely keeps this money "
        f"in an office drawer until the following Thursday before banking it at **{bank}**. "
        f"What serious risks arise from this practice, and what internal control rule must be enforced?"
    )

    options = [
        "Risk of burglary, armed robbery, and employee theft; rule: all cash receipts must be banked daily or deposited into a secure bank night safe.",
        "Risk of the bank closing the account for depositing cash too late in the trading week.",
        "Risk of cash notes expiring under South African currency circulation laws.",
        "No risk because money kept in an office safe earns higher interest than bank accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Delayed Banking Hazards ({biz})**\n\n"
        f"- **Hazards of Holding Cash ({rand_fmt(weekend_cash)})**:\n"
        f"  1. **Theft & Robbery**: Large amounts of physical cash on business premises attract armed robbery and burglary.\n"
        f"  2. **Temptation & Teeming**: Encourages unauthorized 'borrowing' by staff.\n"
        f"  3. **Lost Interest & Liquidity**: Cash sitting in an office drawer cannot be used to pay suppliers or reduce overdraft interest.\n"
        f"- **Mandatory Control Rule**:\n"
        f"  * Enforce **Daily Banking**.\n"
        f"  * Over weekends, utilize the **Bank Night Safe Drop Facility** or an armed transit cash collection service."
    )

    hints = make_hints(
        "What dangers exist when keeping R70 000 in cash in an office over multiple days?",
        "Cash held on premises is vulnerable to theft and robbery. Daily banking or using a bank night safe is essential.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, deposit_score=40)
    return finish("43_delayed_banking_risk_and_cash_retention_hazards", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Independent supervisory sign-off on monthly BRS."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"After the bookkeeper of **{biz}** completes the monthly Bank Reconciliation Statement for {month}, "
        f"why is it imperative that a managing partner ({partners}) or senior financial supervisor independently "
        f"reviews and signs off the statement?"
    )

    options = [
        "To provide supervisory oversight, verify that reconciling items are genuine timing differences rather than concealed fraud, and authorize necessary corrections.",
        "To satisfy the bank's requirement that partner signatures appear on all internal working papers.",
        "To ensure all outstanding cheques are automatically written off as donations.",
        "To calculate the personal income tax of the bookkeeper.",
    ]
    ans_idx = 0

    worked = (
        f"**Supervisory Sign-Off on Monthly BRS ({biz})**\n\n"
        f"- **Purpose of Independent Review**:\n"
        f"  * Acts as a **monitoring control** over the accounting staff.\n"
        f"  * Prevents a dishonest bookkeeper from balancing the BRS with fabricated figures (e.g., fictitious outstanding cheques or fake bank errors).\n"
        f"- **What the Supervisor Checks**:\n"
        f"  1. Scrutinizes **outstanding deposits** to ensure they clear on the following month's bank statement within 1–2 days.\n"
        f"  2. Inspects **outstanding cheques** for stale items (> 6 months) that require cancellation.\n"
        f"  3. Follows up on all **bank errors** with {biz}'s commercial banker."
    )

    hints = make_hints(
        "Why should an owner or manager inspect the bookkeeper's completed reconciliation statement?",
        "Management review ensures that reconciling items are authentic timing differences and prevents fraudulent cover-ups.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, audit_review_score=95)
    return finish("44_independent_supervisory_sign_off_on_monthly_brs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Internal controls over cheque payments."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"To maintain rigorous internal controls over cheque disbursements in **{biz}**, "
        f"which set of administrative measures must be strictly enforced?"
    )

    options = [
        "Cheques must be pre-numbered consecutively, kept in a safe, require two authorized joint signatories against verified supporting invoices, and blank pre-signed cheques must be strictly banned.",
        "A single junior clerk signs all cheques without supporting vouchers to accelerate supplier payments.",
        "Blank cheques signed in advance must be kept on the cashier's desk for emergency weekend purchases.",
        "Cheque counterfoils are discarded immediately after issuing the cheque to save office archive space.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Controls Over Cheque Disbursements ({biz})**\n\n"
        f"- **Essential Control Rules**:\n"
        f"  1. **Consecutive Pre-Numbering**: All cheque forms must be sequentially numbered; any cancelled cheques must be defaced and kept in the cheque book.\n"
        f"  2. **Dual Signatories**: Require two authorized partners ({partners}) to sign every cheque.\n"
        f"  3. **Supporting Documentation**: Cheques must only be signed after inspecting original supplier invoices and delivery notes ('Three-Way Match').\n"
        f"  4. **Strict Ban on Blank Cheques**: Never sign a blank cheque under any circumstances!\n"
        f"  5. **Prompt Recording**: Enter cheques in the CPJ immediately upon drawing."
    )

    hints = make_hints(
        "What rules stop an employee from writing fraudulent cheques to themselves?",
        "Dual signatories, consecutive numbers, supporting invoices, and a total ban on blank pre-signed cheques.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r)
    return finish("45_internal_controls_over_cheque_payments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Internal controls over electronic funds transfers (EFT)."""
    r = random.Random(seed)
    biz, partners, bank = pick(r, BUSINESS_NAMES)

    q_text = (
        f"With **{biz}** making online payments via **{bank}**, which internal control mechanism provides "
        f"the strongest security against unauthorized or fraudulent electronic disbursements?"
    )

    options = [
        "Dual-authorization workflow: one authorized staff member loads payments against verified supplier banking details, and an independent partner approves the batch using multi-factor authentication (MFA/token).",
        "Sharing the master online banking password with all office personnel to ensure continuous payment capability.",
        "Disabling SMS and email bank notifications to avoid cluttering company communication channels.",
        "Permitting verbal requests by phone to change supplier bank account details without independent callback verification.",
    ]
    ans_idx = 0

    worked = (
        f"**EFT Security & Internal Controls ({biz})**\n\n"
        f"- **Dual-Control Banking Portal**:\n"
        f"  * **Maker (Creator)**: Accounting clerk creates the beneficiary and loads the payment batch.\n"
        f"  * **Checker (Authorizer)**: A partner ({partners}) inspects original supporting invoices and authorizes the release using an independent **hardware token or OTP**.\n"
        f"- **Verification of Bank Details**: Strict protocol requiring independent telephone callback to supplier landlines before altering banking details (combats 'Business Email Compromise' / invoice fraud).\n"
        f"- **Real-time SMS/Email Alerts**: Sent to managing partners immediately whenever a payment clears."
    )

    hints = make_hints(
        "How do modern businesses stop online payment fraud? Should one person load and release payments alone?",
        "Dual control (one person loads, another independent person authorizes with multi-factor authentication) is mandatory.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r)
    return finish("46_internal_controls_over_electronic_funds_transfers_eft", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Detecting unauthorized debit orders and fraud."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    fraud_amt = r.randint(1800, 4500)
    fraud_desc = "FastLoan SA NAEDO Debit"

    q_text = (
        f"While scrutinizing the {month} bank statement from **{bank}**, the accountant of **{biz}** spots an unfamiliar "
        f"debit order of **{rand_fmt(fraud_amt)}** described as '{fraud_desc}'. "
        f"The business has never had dealings with this entity. What immediate diagnostic and corrective steps must be taken?"
    )

    options = [
        f"Instruct {bank} immediately to dispute and reverse the unauthorized debit order under DebiCheck rules, report the matter to management, and enter no expense in the CPJ until resolved.",
        f"Record {rand_fmt(fraud_amt)} in the CPJ under Sundry Expenses and ignore the unknown beneficiary.",
        f"Enter {rand_fmt(fraud_amt)} in the DEBIT column of the BRS and wait to see if it recurs next month.",
        f"Close down the business immediately to prevent further loss.",
    ]
    ans_idx = 0

    worked = (
        f"**Detecting Unauthorized Debit Orders ({biz})**\n\n"
        f"- **Nature of Fraud**: Rogue entities exploit debit order facilities (e.g. NAEDO) to deduct funds without valid mandates.\n"
        f"- **Immediate Action Required**:\n"
        f"  1. **Dispute & Reversal**: Notify **{bank}** within 40 days to reverse the fraudulent debit order under PASA / DebiCheck regulations.\n"
        f"  2. **Block Beneficiary**: Request the bank to place a stop-mandate on '{fraud_desc}'.\n"
        f"  3. **BRS / Cash Book Treatment**: Do NOT record this fraud as a legitimate business expense in the CPJ; treat it as a **Bank Error to be reversed by {bank} (BRS Credit column)** until refunded."
    )

    hints = make_hints(
        "If an unauthorized deduction appears on your bank statement, should you accept it as a business expense?",
        "No. Report it immediately to the bank for reversal under debit order dispute regulations, and record it as a bank error in the BRS.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("47_detecting_unauthorized_debit_orders_and_fraud", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Tracing outstanding items from previous month's BRS."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, prev_month, _ = pick(r, MONTHS_SEQUENCE)
    chq_num = r.randint(601, 699)
    chq_amt = r.randint(4, 15) * 1000

    q_text = (
        f"In performing the bank reconciliation for {month}, the accountant of **{biz}** reviews the previous month's ({prev_month}) BRS. "
        f"Cheque No. {chq_num} for **{rand_fmt(chq_amt)}** was listed as outstanding on 31 {prev_month}. "
        f"Upon inspecting the {month} bank statement, Cheque No. {chq_num} DOES NOT appear. What must the accountant do?"
    )

    options = [
        f"Carry Cheque No. {chq_num} ({rand_fmt(chq_amt)}) forward to the current ({month}) Bank Reconciliation Statement in the DEBIT column, provided it is not yet stale (> 6 months).",
        f"Cancel the cheque in the CRJ immediately because it did not clear within 30 days.",
        f"Enter the cheque in the CPJ a second time to prompt the bank to pay.",
        f"Ignore the cheque because previous reconciliation items expire at the end of each month.",
    ]
    ans_idx = 0

    worked = (
        f"**Tracing Outstanding Items from Previous BRS ({biz})**\n\n"
        f"- **Reconciliation Procedure (Step 1)**:\n"
        f"  * Always compare the **previous month's BRS ({prev_month})** against the **current Bank Statement ({month})**.\n"
        f"- **Outcome for Cheque No. {chq_num}**:\n"
        f"  * It has not yet been presented to {bank} by the payee.\n"
        f"  * Because it was issued recently (not yet 6 months old), it remains legally valid.\n"
        f"- **Action**: Must be **carried forward** to the {month} Bank Reconciliation Statement:\n"
        f"  * **Debit: Outstanding Cheque No. {chq_num}: {rand_fmt(chq_amt)}**."
    )

    hints = make_hints(
        "If a cheque was outstanding last month and still hasn't cleared this month, what happens to it on the new BRS?",
        "If it is still within 6 months, it must be carried forward as an outstanding cheque on the new BRS.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_cheque_num=chq_num, out_cheque_amt=chq_amt)
    return finish("48_tracing_outstanding_items_from_previous_month_brs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Reporting bank balances in Balance Sheet notes."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    gl_bank_dr = r.randint(25, 65) * 1000
    petty_cash = r.randint(1500, 3500)
    cash_float = r.randint(1000, 2500)
    tot_cce = gl_bank_dr + petty_cash + cash_float

    q_text = (
        f"At financial year-end, after completing all bank reconciliation adjustments, **{biz}**'s General Ledger reflects:\n"
        f"- Bank Account: **{rand_fmt(gl_bank_dr)}** (Debit balance)\n"
        f"- Petty Cash: **{rand_fmt(petty_cash)}**\n"
        f"- Cash Float: **{rand_fmt(cash_float)}**\n"
        f"How are these balances disclosed in the **Statement of Financial Position (Balance Sheet)** under Note 6 (**Cash and Cash Equivalents**)?"
    )

    options = [
        f"Disclosed as Current Asset Note 6 (Cash and Cash Equivalents) totaling {rand_fmt(tot_cce)} (Bank {rand_fmt(gl_bank_dr)} + Petty Cash {rand_fmt(petty_cash)} + Cash Float {rand_fmt(cash_float)}).",
        f"Disclosed as Current Liabilities under Trade and Other Payables.",
        f"Only the Petty Cash and Cash Float are disclosed; the bank balance is omitted because of the BRS.",
        f"Disclosed as Non-Current Financial Assets.",
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Disclosure: Cash & Cash Equivalents ({biz})**\n\n"
        f"- Under South African National Curriculum Standards, **Note 6** discloses all liquid cash reserves:\n"
        f"  * **Bank Account (favourable Dr)**: `{rand_fmt(gl_bank_dr)}`\n"
        f"  * **Petty Cash**: `{rand_fmt(petty_cash)}`\n"
        f"  * **Cash Float**: `{rand_fmt(cash_float)}`\n"
        f"  * **Total Cash and Cash Equivalents**: `{rand_fmt(gl_bank_dr)} + {rand_fmt(petty_cash)} + {rand_fmt(cash_float)} = {rand_fmt(tot_cce)}`\n"
        f"- **Crucial Accounting Law**: The figure disclosed in Note 6 is ALWAYS the **updated General Ledger Bank Account balance**, NEVER the raw Bank Statement balance!"
    )

    hints = make_hints(
        "Which figure is disclosed in the financial statements: the reconciled General Ledger balance or the bank statement balance?",
        "The updated General Ledger Bank Account balance plus petty cash and cash float forms Note 6 (Cash and cash equivalents).",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank, bank_acc_bal=gl_bank_dr)
    return finish("49_reporting_bank_balances_in_balance_sheet_notes", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Bank Reconciliation Master Problem."""
    r = random.Random(seed)
    biz, partners, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    # Coordinated master case
    unadjusted_gl = 34500  # provisional bank debit
    direct_dep = 9200      # to CRJ
    bank_fees = 650        # to CPJ
    stop_order = 1850      # to CPJ
    # Updated GL = 34500 + 9200 - 650 - 1850 = 41200 (Dr)
    updated_gl = unadjusted_gl + direct_dep - bank_fees - stop_order

    out_dep = 14000        # BRS Credit
    out_chq = 7800         # BRS Debit
    # Bank stmt bal: Reconciled = stmt + out_dep - out_chq = updated_gl
    # stmt = updated_gl - out_dep + out_chq = 41200 - 14000 + 7800 = 35000 (Cr)
    stmt_bal = updated_gl - out_dep + out_chq

    q_text = (
        f"**Comprehensive Master Problem ({biz} — {month} 2026)**:\n"
        f"Before reconciliation, the provisional Bank Account has a debit balance of **{rand_fmt(unadjusted_gl)}**.\n"
        f"The bank statement shows:\n"
        f"  1. Direct debtor deposit: **{rand_fmt(direct_dep)}** (not in CRJ)\n"
        f"  2. Bank fees: **{rand_fmt(bank_fees)}** (not in CPJ)\n"
        f"  3. Stop order for insurance: **{rand_fmt(stop_order)}** (not in CPJ)\n"
        f"  4. Outstanding deposit: **{rand_fmt(out_dep)}** (in CRJ, not on statement)\n"
        f"  5. Outstanding cheque: **{rand_fmt(out_chq)}** (in CPJ, not on statement)\n"
        f"Determine the **Updated General Ledger Bank Account Balance** and the **Bank Statement Balance** on 31 {month}."
    )

    options = [
        f"Updated GL Bank: {rand_fmt(updated_gl)} (Dr); Bank Statement Balance: {rand_fmt(stmt_bal)} (Cr).",
        f"Updated GL Bank: {rand_fmt(unadjusted_gl + direct_dep)} (Dr); Bank Statement Balance: {rand_fmt(stmt_bal + out_dep)} (Dr).",
        f"Updated GL Bank: {rand_fmt(updated_gl - bank_fees)} (Cr); Bank Statement Balance: {rand_fmt(stmt_bal - out_chq)} (Cr).",
        f"Updated GL Bank: {rand_fmt(updated_gl)} (Cr); Bank Statement Balance: {rand_fmt(stmt_bal)} (Dr).",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Solution ({biz})**\n\n"
        f"**Step 1: Update the General Ledger Bank Account**\n"
        f"- Provisional Balance: `{rand_fmt(unadjusted_gl)}` (Dr)\n"
        f"- Add CRJ additions (Direct Deposit): `+{rand_fmt(direct_dep)}`\n"
        f"- Less CPJ additions (Bank fees + Stop order): `-({rand_fmt(bank_fees)} + {rand_fmt(stop_order)}) = -{rand_fmt(bank_fees + stop_order)}`\n"
        f"- **Updated Bank Account Balance**: `{rand_fmt(unadjusted_gl)} + {rand_fmt(direct_dep)} - {rand_fmt(bank_fees + stop_order)} = {rand_fmt(updated_gl)}` (Dr)\n\n"
        f"**Step 2: Reconcile with Bank Statement Balance via BRS**\n"
        f"- Reconciled Balance (Updated GL): `{rand_fmt(updated_gl)}`\n"
        f"- Formula: `\\text{{Bank Stmt Balance}} + \\text{{Outstanding Deposit}} - \\text{{Outstanding Cheque}} = \\text{{Updated GL}}`\n"
        f"- `\\text{{Bank Stmt}} + {rand_fmt(out_dep)} - {rand_fmt(out_chq)} = {rand_fmt(updated_gl)}`\n"
        f"- `\\text{{Bank Stmt}} = {rand_fmt(updated_gl)} - {rand_fmt(out_dep)} + {rand_fmt(out_chq)} = {rand_fmt(stmt_bal)}` (Credit)\n\n"
        f"**Equilibrium Check on BRS**:\n"
        f"- Total Credits: `{rand_fmt(stmt_bal)} + {rand_fmt(out_dep)} = {rand_fmt(stmt_bal + out_dep)}`\n"
        f"- Total Debits: `{rand_fmt(out_chq)} + {rand_fmt(updated_gl)} = {rand_fmt(out_chq + updated_gl)}`\n"
        f"- Proved perfectly balanced at **{rand_fmt(stmt_bal + out_dep)}**!"
    )

    hints = make_hints(
        "First calculate the updated Bank Account balance: unadjusted + CRJ items - CPJ items. Then use the BRS formula to find the bank statement balance.",
        "Evaluate Updated GL = R34 500 + R9 200 - R650 - R1 850 = R41 200. Bank statement = R41 200 - R14 000 + R7 800 carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, stmt_bal=stmt_bal, stmt_is_credit=True, out_dep_amt=out_dep, out_cheque_amt=out_chq, gl_bank_bal=updated_gl, gl_is_debit=True)
    return finish("50_comprehensive_bank_reconciliation_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_accounting_equation_analysis_of_bank_adjustments": arch_26,
    "27_correcting_business_bookkeeping_transposition_errors": arch_27,
    "28_correcting_business_error_payment_posted_as_receipt": arch_28,
    "29_reestablishing_debtor_liabilities_after_cheque_dishonour": arch_29,
    "30_evaluating_bank_overdraft_limits_and_interest_charges": arch_30,
    "31_purpose_and_format_of_bank_reconciliation_statement": arch_31,
    "32_starting_brs_balance_as_per_bank_statement": arch_32,
    "33_recording_outstanding_deposits_in_brs": arch_33,
    "34_recording_outstanding_cheques_and_eft_in_brs": arch_34,
    "35_stale_cheques_treatment_and_removal_from_brs": arch_35,
    "36_post_dated_cheques_received_treatment": arch_36,
    "37_post_dated_cheques_issued_treatment": arch_37,
    "38_correcting_bank_errors_incorrectly_debited_by_bank": arch_38,
    "39_correcting_bank_errors_incorrectly_credited_by_bank": arch_39,
    "40_balancing_the_brs_agreeing_with_general_ledger_bank": arch_40,
    "41_segregation_of_duties_in_cash_and_bank_management": arch_41,
    "42_detecting_rolling_cash_theft_teeming_and_lading": arch_42,
    "43_delayed_banking_risk_and_cash_retention_hazards": arch_43,
    "44_independent_supervisory_sign_off_on_monthly_brs": arch_44,
    "45_internal_controls_over_cheque_payments": arch_45,
    "46_internal_controls_over_electronic_funds_transfers_eft": arch_46,
    "47_detecting_unauthorized_debit_orders_and_fraud": arch_47,
    "48_tracing_outstanding_items_from_previous_month_brs": arch_48,
    "49_reporting_bank_balances_in_balance_sheet_notes": arch_49,
    "50_comprehensive_bank_reconciliation_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

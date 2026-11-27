"""Grade 11 Accounting: Bank Reconciliation — Archetypes 01 to 25.

Covers:
- Bank Reconciliation Principles & Dual Perspective (01–10)
- Cash Receipts Journal (CRJ) & Cash Payments Journal (CPJ) Updating (11–20)
- Bank Account in the General Ledger: Balancing & Overdraft (21–25)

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
# 01–10: BANK RECONCILIATION PRINCIPLES & DUAL PERSPECTIVE
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition and primary objectives of bank reconciliation."""
    r = random.Random(seed)
    biz, partners, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"**{biz}** ({partners}) conducts a monthly bank reconciliation against their account with **{bank}** at the end of {month}. "
        f"Which statement best articulates the primary accounting purpose and internal control objectives of preparing a monthly **Bank Reconciliation Statement**?"
    )

    options = [
        "To verify internal cash records against the external bank statement, detect omissions and errors, and uncover potential fraud or irregularities.",
        "To calculate the annual company income tax liability owed to SARS from current account cash turnover.",
        "To transfer surplus operational cash into a high-yield fixed deposit notice account automatically.",
        "To adjust trading stock inventory valuation from First-In-First-Out (FIFO) to the Weighted Average method.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Bank Reconciliation ({biz})**\n\n"
        f"- Bank reconciliation is an essential **internal detective control**.\n"
        f"- It compares the business's internal cash books (CRJ, CPJ, and General Ledger Bank Account) against the external **Bank Statement** issued by **{bank}**.\n"
        f"- **Key Objectives**:\n"
        f"  1. **Verification**: Proves the true cash balance available to the business at month-end.\n"
        f"  2. **Error Detection**: Identifies clerical or arithmetic errors made by either the business accountant or the bank.\n"
        f"  3. **Updating Records**: Uncovers unrecorded items (bank charges, interest, direct deposits, stop orders) to update cash journals.\n"
        f"  4. **Fraud Deterrence**: Identifies delayed banking, unauthorized debit orders, and cash theft (e.g., teeming and lading)."
    )

    hints = make_hints(
        "Why does a business check its own cash records against what the bank says?",
        "Consider internal control, discovering unrecorded transactions, and verifying actual cash available.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("01_definition_and_objectives_of_bank_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: The dual perspective: Business Bank Account vs Bank's records."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    amt = r.randint(15, 60) * 1000

    q_text = (
        f"Under South African GAAP and double-entry bookkeeping, explain why a favourable cash balance of **{rand_fmt(amt)}** "
        f"is recorded as a **DEBIT balance** in the business's General Ledger Bank Account, but appears as a **CREDIT balance** on the Bank Statement issued by **{bank}**."
    )

    options = [
        f"For {biz}, the bank account is a Current Asset (increased on Debit); for {bank}, client deposits represent a Liability (the bank owes money to the business, increased on Credit).",
        f"The bank made a clerical posting error; all favourable cash balances must always be debited on both statements.",
        f"South African commercial banks use single-entry cash accounting where debits represent money received.",
        f"A credit balance on the bank statement indicates an unauthorized overdraft that must immediately be settled.",
    ]
    ans_idx = 0

    worked = (
        f"**The Dual Perspective / Mirror Law ({biz})**\n\n"
        f"- **From the Business's Viewpoint**:\n"
        f"  * The bank account represents money owned by {biz} $\\rightarrow$ **Current Asset**.\n"
        f"  * Assets increase on the **Debit** side. A favourable balance is therefore a **Debit balance** (Dr).\n"
        f"- **From the Bank's Viewpoint ({bank})**:\n"
        f"  * Money deposited by {biz} is held by the bank and must be repaid on demand $\\rightarrow$ **Liability** to the bank.\n"
        f"  * Liabilities increase on the **Credit** side. A favourable deposit balance is therefore a **Credit balance** (Cr).\n"
        f"- **Conclusion**: The books are exact reciprocal mirrors. Debit in business books = Credit in bank books."
    )

    hints = make_hints(
        "Who owes whom? In business books, cash in bank is an asset. What is it in the bank's books?",
        "When you deposit money in a bank, the bank owes that money back to you. Therefore, to the bank, you are a creditor (liability).",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank, is_favourable=True, balance_amount=amt)
    return finish("02_dual_perspective_business_bank_vs_bank_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Causes of differences: Timing differences vs Errors/Omissions."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When reconciling the bank account of **{biz}**, differences between the General Ledger Bank Account and the Bank Statement "
        f"fall into two distinct categories: **Timing Differences** and **Omissions/Errors**. "
        f"Which item below is strictly a **Timing Difference** that must be recorded on the **Bank Reconciliation Statement** rather than in the Cash Journals?"
    )

    options = [
        "A deposit made by the business on the final day of the month that has not yet been processed or credited by the bank.",
        "Monthly bank service charges and electronic transaction fees debited on the bank statement.",
        "A direct electronic funds transfer (EFT) from a trade debtor paying their account.",
        "A stop order payment for the monthly insurance premium deducted by the bank.",
    ]
    ans_idx = 0

    worked = (
        f"**Timing Differences vs Omissions/Errors ({biz})**\n\n"
        f"- **Timing Differences**:\n"
        f"  * Already recorded by the business in its cash journals, but NOT yet reflected on the bank statement due to bank processing delay.\n"
        f"  * Examples: **Outstanding deposits** and **Outstanding cheques / unpresented EFTs**.\n"
        f"  * Action: Recorded in the **Bank Reconciliation Statement (BRS)**.\n"
        f"- **Omissions & Bank Entries**:\n"
        f"  * Already processed by the bank, but NOT yet entered into the business records.\n"
        f"  * Examples: Bank fees, debit/stop orders, interest received/charged, direct deposits.\n"
        f"  * Action: Recorded by updating the **CRJ** or **CPJ**."
    )

    hints = make_hints(
        "Which item was already recorded by the business accountant, but the bank hasn't processed it yet?",
        "Bank fees, direct deposits, and debit orders are already on the bank statement, so the business must update its journals for them.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz)
    return finish("03_causes_of_differences_timing_vs_errors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Timing differences: Outstanding deposits made by business."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    dep_amt = r.randint(8, 35) * 1000

    q_text = (
        f"On 31 {month}, **{biz}** deposited **{rand_fmt(dep_amt)}** (cash and cheques from daily sales) into their account at **{bank}**. "
        f"This deposit was properly recorded in the CRJ on 31 {month}, but does not appear on the {month} Bank Statement received from {bank}. "
        f"How must this **Outstanding Deposit** be treated in the reconciliation process?"
    )

    options = [
        f"Entered in the CREDIT column of the Bank Reconciliation Statement as an Outstanding Deposit of {rand_fmt(dep_amt)}.",
        f"Recorded in the CPJ as a negative payment to cancel the duplicate deposit.",
        f"Entered in the DEBIT column of the Bank Reconciliation Statement because all deposits are debited.",
        f"Ignored until the following month because the bank statement takes legal precedence over business records.",
    ]
    ans_idx = 0

    worked = (
        f"**Outstanding Deposit Treatment ({biz})**\n\n"
        f"- The business has already debited Bank in the General Ledger via the CRJ (`+{rand_fmt(dep_amt)}`).\n"
        f"- The bank statement has NOT yet recorded this deposit.\n"
        f"- In the bank's books, deposits are **CREDITED** (increasing bank liability to the customer).\n"
        f"- Therefore, the Bank Reconciliation Statement must show this item in the **CREDIT column** as:\n"
        f"  * **Credit: Outstanding Deposit: {rand_fmt(dep_amt)}**.\n"
        f"- This proves that once {bank} processes the money, the bank statement balance will increase to agree with the business records."
    )

    hints = make_hints(
        "In the bank's books, on which side do deposits increase the client's balance?",
        "The bank credits deposits. Since the BRS represents what the bank still needs to do, outstanding deposits go in the Credit column.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_dep_amt=dep_amt)
    return finish("04_timing_differences_outstanding_deposits", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Timing differences: Outstanding cheques / EFT payments issued."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    chq_num = r.randint(401, 899)
    chq_amt = r.randint(4, 25) * 1000

    q_text = (
        f"On 28 {month}, **{biz}** issued cheque No. {chq_num} for **{rand_fmt(chq_amt)}** to a supplier for trading stock purchases. "
        f"The payment was entered in the CPJ, but the supplier has not yet presented the cheque at **{bank}** for payment before month-end. "
        f"How must this **Outstanding Cheque** be entered in the reconciliation records?"
    )

    options = [
        f"Entered in the DEBIT column of the Bank Reconciliation Statement as Outstanding Cheque No. {chq_num} for {rand_fmt(chq_amt)}.",
        f"Entered in the CREDIT column of the Bank Reconciliation Statement to match the CPJ bank credit.",
        f"Written back into the CRJ immediately to cancel the payment.",
        f"Deducted from the General Ledger Bank Account balance as an unverified disbursement.",
    ]
    ans_idx = 0

    worked = (
        f"**Outstanding Cheque Treatment ({biz})**\n\n"
        f"- The business already credited Bank via the CPJ when issuing cheque No. {chq_num} (`-{rand_fmt(chq_amt)}`).\n"
        f"- The bank has NOT yet paid out this money, so the Bank Statement balance is higher than the business Bank Account.\n"
        f"- When the payee finally presents the cheque, {bank} will **DEBIT** the business's account (reducing liability).\n"
        f"- Therefore, on the Bank Reconciliation Statement, outstanding cheques are entered in the **DEBIT column**:\n"
        f"  * **Debit: Outstanding Cheque No. {chq_num}: {rand_fmt(chq_amt)}**."
    )

    hints = make_hints(
        "When the bank eventually clears a cheque, does it debit or credit the client's statement?",
        "The bank debits payments. Since the BRS reflects adjustments the bank will make, outstanding cheques go in the Debit column.",
        worked,
    )

    d_spec = build_brs_two_column_statement_svg(r, business_name=biz, month=month, out_cheque_num=chq_num, out_cheque_amt=chq_amt)
    return finish("05_timing_differences_outstanding_cheques_eft", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Bank charges classification and verification."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    service_fee = r.randint(350, 850)
    cash_dep_fee = r.randint(220, 650)
    tot_charges = service_fee + cash_dep_fee

    q_text = (
        f"The {bank} bank statement for **{biz}** shows monthly service fees of **{rand_fmt(service_fee)}** "
        f"and cash handling / deposit fees of **{rand_fmt(cash_dep_fee)}** (total bank charges: **{rand_fmt(tot_charges)}**). "
        f"How must these bank charges be recorded in the business accounting records?"
    )

    options = [
        f"Recorded in the Cash Payments Journal (CPJ) under Bank Charges expense for {rand_fmt(tot_charges)}.",
        f"Entered in the CREDIT column of the Bank Reconciliation Statement as an unpresented expense.",
        f"Recorded in the Cash Receipts Journal (CRJ) to reverse the bank deduction.",
        f"Transferred directly to the Capital account in the General Journal without affecting cash journals.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Bank Charges ({biz})**\n\n"
        f"- Bank charges (`{rand_fmt(tot_charges)}`) are an operational expense deducted directly by {bank} from the account.\n"
        f"- Because the deduction has already occurred on the bank statement, the business must update its own books.\n"
        f"- **Journal Entry**: Recorded in the **Cash Payments Journal (CPJ)**:\n"
        f"  * Bank column: `{rand_fmt(tot_charges)}`\n"
        f"  * Sundry / Bank Charges column: `{rand_fmt(tot_charges)}`\n"
        f"- **General Ledger Impact**: Debit **Bank Charges** (Expense), Credit **Bank** (Asset reduction)."
    )

    hints = make_hints(
        "Does the bank taking fees represent an inflow or outflow of business money?",
        "Fees deducted by the bank reduce the bank balance, so they must be entered as a payment in the CPJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("06_bank_charges_classification_and_verification", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Interest on current bank account vs overdraft interest."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    int_credit = r.randint(180, 520)
    int_overdraft = r.randint(850, 2400)

    q_text = (
        f"Distinguish the accounting treatment between **Interest on Current Account** ({rand_fmt(int_credit)} received on a favourable balance) "
        f"and **Interest on Bank Overdraft** ({rand_fmt(int_overdraft)} charged on an unfavourable facility) for **{biz}**."
    )

    options = [
        f"Interest on current account is recorded in the CRJ as Operating/Finance Income; interest on overdraft is recorded in the CPJ as a Finance Cost / Expense.",
        f"Both interest amounts are entered in the Bank Reconciliation Statement Debit column as timing differences.",
        f"Interest on current account is recorded in the CPJ; interest on overdraft is recorded in the CRJ.",
        f"Both interest items are credited directly to Owner's Equity in the General Journal at year-end.",
    ]
    ans_idx = 0

    worked = (
        f"**Interest Classification ({biz})**\n\n"
        f"- **Interest on Current Account ({rand_fmt(int_credit)})**:\n"
        f"  * Paid by {bank} to the business for maintaining a positive credit balance.\n"
        f"  * Nature: **Income** (Finance Income).\n"
        f"  * Journal: **Cash Receipts Journal (CRJ)** $\\rightarrow$ Debit Bank, Credit Interest Income.\n"
        f"- **Interest on Bank Overdraft ({rand_fmt(int_overdraft)})**:\n"
        f"  * Charged by {bank} to the business for borrowing funds on an overdraft facility.\n"
        f"  * Nature: **Expense** (Finance Cost).\n"
        f"  * Journal: **Cash Payments Journal (CPJ)** $\\rightarrow$ Debit Interest on Overdraft, Credit Bank."
    )

    hints = make_hints(
        "When the bank gives you interest, is that money coming in or going out? What about when the bank charges you for borrowing?",
        "Interest earned is a cash receipt (CRJ). Interest charged on borrowings is a cash payment (CPJ).",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank)
    return finish("07_interest_on_current_account_vs_overdraft_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Direct deposits / electronic transfers into bank account by customers."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["T. Khumalo", "P. Naidoo", "L. Botha", "M. Sithole"])
    dep_val = r.randint(3500, 14500)

    q_text = (
        f"The bank statement of **{biz}** reflects an electronic deposit of **{rand_fmt(dep_val)}** from debtor **{debtor}** "
        f"settling their account. The business only discovered this payment upon receiving the statement from **{bank}**. "
        f"What is the correct journal and ledger procedure?"
    )

    options = [
        f"Record in the Cash Receipts Journal (CRJ): Bank {rand_fmt(dep_val)}, Debtors Control {rand_fmt(dep_val)}.",
        f"Record in the Cash Payments Journal (CPJ) under Debtors Control.",
        f"Enter in the CREDIT column of the Bank Reconciliation Statement.",
        f"Record in the General Journal as an adjusting closing transfer.",
    ]
    ans_idx = 0

    worked = (
        f"**Direct Deposit by Customer ({biz})**\n\n"
        f"- The customer ({debtor}) transferred `{rand_fmt(dep_val)}` directly via EFT into the bank account.\n"
        f"- {bank} has already credited the business's account on the bank statement.\n"
        f"- Because the business did not know about the transfer in advance, it was omitted from the cash journals.\n"
        f"- **Action Required**: Update the **Cash Receipts Journal (CRJ)**:\n"
        f"  * Bank: `{rand_fmt(dep_val)}`\n"
        f"  * Debtors Control: `{rand_fmt(dep_val)}` (reducing debtor's outstanding balance in the Debtors Ledger)."
    )

    hints = make_hints(
        "Money came into the bank from a customer paying their debt. Which journal records money coming into the bank?",
        "Cash coming in is recorded in the CRJ. The counter-account is Debtors Control.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("08_direct_deposits_by_debtors_and_third_parties", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Automatic regular bank debits: stop orders vs debit orders."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    ins_prem = r.randint(1800, 3600)
    muni_elec = r.randint(4200, 9500)

    q_text = (
        f"On the bank statement of **{biz}**, two automatic deductions appear: a monthly **Stop Order** of **{rand_fmt(ins_prem)}** "
        f"to Mutual & Federal Insurance, and a **Debit Order** of **{rand_fmt(muni_elec)}** to the Local Municipality for electricity. "
        f"Which statement correctly contrasts a **Stop Order** from a **Debit Order**?"
    )

    options = [
        "A Stop Order is an instruction given by the account holder to the bank to pay a fixed amount at regular intervals; a Debit Order is an authorization allowing a third party to collect variable amounts directly from the bank.",
        "A Stop Order is initiated by a creditor for variable amounts; a Debit Order is initiated by the debtor for fixed amounts.",
        "Stop Orders are recorded in the CRJ as income; Debit Orders are recorded in the CPJ as expenses.",
        "Stop Orders only apply to bank overdraft facilities; Debit Orders only apply to savings accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Stop Orders vs Debit Orders ({biz})**\n\n"
        f"- **Stop Order ({rand_fmt(ins_prem)} for Insurance)**:\n"
        f"  * **Instruction by the business** directly to its own bank ({bank}).\n"
        f"  * Specifies a **fixed amount** paid on a specific date regularly (e.g., insurance premiums, loan installments).\n"
        f"- **Debit Order ({rand_fmt(muni_elec)} for Electricity)**:\n"
        f"  * **Authorization given to a third party** (e.g., Municipality, Vodacom) allowing them to draw money from the business account.\n"
        f"  * Amount can **vary each month** based on actual consumption.\n"
        f"- **Accounting Treatment**: Both items represent cash disbursements and are recorded in the **Cash Payments Journal (CPJ)**."
    )

    hints = make_hints(
        "Who gives the instruction, and is the monthly amount fixed or variable?",
        "Stop orders are fixed instructions from the business to the bank. Debit orders authorize a third party to collect variable bill amounts.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("09_automatic_bank_debits_stop_orders_vs_debit_orders", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Dishonoured cheques: Refer to Drawer (RD / R/D)."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    customer = r.choice(["B. Mazibuko", "S. Moodley", "K. Van Zyl", "G. Mabaso"])
    chq_amt = r.randint(2500, 8500)

    q_text = (
        f"A cheque for **{rand_fmt(chq_amt)}** received from customer **{customer}** and previously deposited was returned by **{bank}** "
        f"marked **'Refer to Drawer' (R/D)** due to insufficient funds in the customer's account. "
        f"What is the meaning of 'Refer to Drawer' and where must this transaction be recorded?"
    )

    options = [
        f"The bank refused to pay because the customer had insufficient funds; the business must record it in the CPJ to reverse the bank receipt and re-open the debt.",
        f"The cheque was drawn on the wrong bank branch; the business must enter it in the BRS Credit column.",
        f"The bank approved a loan to the drawer; the business records it in the CRJ as additional capital.",
        f"The cheque is stale and must be cancelled in the General Journal without affecting the customer ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Dishonoured / Refer to Drawer (R/D) Cheque ({biz})**\n\n"
        f"- **Meaning of R/D**: The customer's bank refused to honour the cheque because there were insufficient funds in their account.\n"
        f"- **Original Entry**: When received, the business entered `{rand_fmt(chq_amt)}` in the CRJ, increasing Bank and reducing the debtor's balance.\n"
        f"- **Reversal Procedure**: Because {bank} debited the business account upon return, the business must enter the payment in the **Cash Payments Journal (CPJ)**:\n"
        f"  * Bank column: `{rand_fmt(chq_amt)}`\n"
        f"  * Debtors Control column: `{rand_fmt(chq_amt)}` (reinstating the customer's liability in the Debtors Ledger).\n"
        f"  * Note: Any discount previously allowed must be cancelled in the **General Journal**."
    )

    hints = make_hints(
        "What does Refer to Drawer mean in South African commercial banking?",
        "R/D means insufficient funds (bounced cheque). To reverse the original CRJ receipt, it must be recorded in the CPJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("10_dishonoured_cheques_refer_to_drawer_rd", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: CASH JOURNALS (CRJ & CPJ) UPDATING
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Updating CRJ: recording direct electronic deposits by trade debtors."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["J. Sithole", "N. Naidoo", "R. Swart", "C. Mokoena"])
    amt = r.randint(4500, 18000)

    q_text = (
        f"**{biz}**'s bank statement from **{bank}** shows an electronic deposit of **{rand_fmt(amt)}** by debtor **{debtor}**. "
        f"No entry has been made in the business books. In the updated **Cash Receipts Journal (CRJ)**, what columns are completed?"
    )

    options = [
        f"Bank column: {rand_fmt(amt)}; Debtors Control column: {rand_fmt(amt)}.",
        f"Bank column: {rand_fmt(amt)}; Sales column: {rand_fmt(amt)}.",
        f"Bank column: {rand_fmt(amt)}; Creditors Control column: {rand_fmt(amt)}.",
        f"Bank column: {rand_fmt(amt)}; Sundry Accounts (Bad Debts Recovered): {rand_fmt(amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CRJ for Direct Debtor Deposit ({biz})**\n\n"
        f"- The electronic deposit of `{rand_fmt(amt)}` increases the business's bank balance.\n"
        f"- Because the payer is an existing credit customer ({debtor}), the payment settles trade debt.\n"
        f"- **CRJ Entry**:\n"
        f"  * **Bank column**: `{rand_fmt(amt)}` (Asset Dr increase)\n"
        f"  * **Debtors Control column**: `{rand_fmt(amt)}` (Asset Cr decrease)\n"
        f"  * Account credited in Debtors Ledger: **{debtor}**."
    )

    hints = make_hints(
        "Who paid the money? An existing debtor paying their account.",
        "Money received goes into the Bank column and Debtors Control column in the CRJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("11_updating_crj_direct_deposits_from_debtors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Updating CRJ: recording investment dividends and fixed deposit interest."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    div_amt = r.randint(1200, 4800)
    int_amt = r.randint(800, 2600)
    tot = div_amt + int_amt

    q_text = (
        f"The bank statement of **{biz}** reflects two direct credit entries: **{rand_fmt(div_amt)}** for dividends received on shares held in Sasol, "
        f"and **{rand_fmt(int_amt)}** for interest on a fixed deposit with **{bank}**. "
        f"How are these items entered when updating the **Cash Receipts Journal (CRJ)**?"
    )

    options = [
        f"Enter {rand_fmt(tot)} in Bank column; in Sundry Accounts: Dividends Received {rand_fmt(div_amt)} and Interest on Fixed Deposit {rand_fmt(int_amt)}.",
        f"Enter {rand_fmt(tot)} in Bank column and {rand_fmt(tot)} in Sales column.",
        f"Enter {rand_fmt(tot)} in the CREDIT column of the Bank Reconciliation Statement.",
        f"Enter {rand_fmt(tot)} in the Cash Payments Journal under Finance Costs.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CRJ for Investment Income ({biz})**\n\n"
        f"- Both items represent cash inflows credited directly to the bank account by {bank}.\n"
        f"- **CRJ Entries**:\n"
        f"  * Total Bank: `{rand_fmt(div_amt)} + {rand_fmt(int_amt)} = {rand_fmt(tot)}`\n"
        f"  * Sundry Accounts:\n"
        f"    - **Dividends Received**: `{rand_fmt(div_amt)}` (Operating/Investment Income)\n"
        f"    - **Interest on Fixed Deposit**: `{rand_fmt(int_amt)}` (Finance Income)\n"
        f"- Both increase Owner's Equity via Net Profit at year-end."
    )

    hints = make_hints(
        "Are dividends and fixed deposit interest sales or sundry investment incomes?",
        "Since they are not merchandise sales or debtor payments, they are recorded in the Sundry Accounts column of the CRJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("12_updating_crj_investment_dividends_interest", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Updating CRJ: cancelling stale cheques (unpresented after 6 months)."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    chq_num = r.randint(101, 350)
    chq_amt = r.randint(1200, 6500)
    supplier = r.choice(["Ezulwini Suppliers", "Tugela Mills", "Karoo Wholesalers"])

    q_text = (
        f"Cheque No. {chq_num} for **{rand_fmt(chq_amt)}**, issued 7 months ago to supplier **{supplier}** for donations/supplies, "
        f"has still not been presented to **{bank}** and is now legally **STALE**. "
        f"What is the correct procedure to cancel this stale cheque in the business accounting records?"
    )

    options = [
        f"Record an entry in the CRJ: Bank {rand_fmt(chq_amt)} and Sundry Accounts ({supplier} / Donations) {rand_fmt(chq_amt)}, and remove the cheque from the BRS.",
        f"Leave the cheque on the BRS permanently until the supplier deposits it.",
        f"Record an entry in the CPJ: Bank {rand_fmt(chq_amt)} to re-issue the cheque automatically.",
        f"Write off the cheque as a Bad Debt in the General Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Cancelling a Stale Cheque ({biz})**\n\n"
        f"- Under South African banking law, a cheque older than **6 months** is legally **stale**; banks will refuse to honour it.\n"
        f"- **Original Entry**: When issued, it was recorded in the CPJ, reducing the Bank Account (`-{rand_fmt(chq_amt)}`).\n"
        f"- **Cancellation Procedure**:\n"
        f"  1. Record in the **Cash Receipts Journal (CRJ)**:\n"
        f"     * Bank column: `{rand_fmt(chq_amt)}` (restores bank balance)\n"
        f"     * Creditors Control or original expense (Sundry Accounts): `{rand_fmt(chq_amt)}`\n"
        f"  2. **Remove the cheque from the Bank Reconciliation Statement** (it will never clear)."
    )

    hints = make_hints(
        "Why won't the bank pay a cheque older than 6 months? How do you cancel an earlier payment?",
        "To reverse an earlier CPJ payment, enter the amount in the CRJ and remove the stale cheque from the BRS.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r, stale_cancel_score=95)
    return finish("13_updating_crj_cancelling_stale_cheques", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Updating CRJ: correcting overstated payments previously in CPJ."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    actual_amt = r.randint(12, 28) * 100
    wrong_amt = actual_amt + r.randint(1, 9) * 100
    diff = wrong_amt - actual_amt

    q_text = (
        f"A payment for stationery of **{rand_fmt(actual_amt)}** cleared on the bank statement correctly, but the accountant "
        f"carelessly recorded it as **{rand_fmt(wrong_amt)}** in the CPJ. "
        f"How is this overstatement of **{rand_fmt(diff)}** corrected when updating the cash journals?"
    )

    options = [
        f"Record {rand_fmt(diff)} in the CRJ: Bank {rand_fmt(diff)} and Sundry Accounts (Stationery) {rand_fmt(diff)}.",
        f"Record {rand_fmt(diff)} in the CPJ under Stationery expense.",
        f"Enter {rand_fmt(diff)} in the DEBIT column of the Bank Reconciliation Statement.",
        f"Cross out the entry in the CPJ with red ink and write {rand_fmt(actual_amt)} without journaling.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Overstated CPJ Payment ({biz})**\n\n"
        f"- **What happened**: The accountant deducted `{rand_fmt(wrong_amt)}` instead of `{rand_fmt(actual_amt)}`.\n"
        f"- The business over-reduced its bank balance by `{rand_fmt(wrong_amt)} - {rand_fmt(actual_amt)} = {rand_fmt(diff)}`.\n"
        f"- **Correction Procedure**: To restore the over-deducted cash, record the difference in the **Cash Receipts Journal (CRJ)**:\n"
        f"  * **Bank column**: `{rand_fmt(diff)}`\n"
        f"  * **Sundry Accounts (Stationery)**: `{rand_fmt(diff)}` (reducing the overstated expense)."
    )

    hints = make_hints(
        "Too much money was recorded as paid out in the CPJ. How do you add back the excess deduction?",
        "An over-deduction in the CPJ is corrected by entering the excess difference in the CRJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("14_updating_crj_correcting_overstated_payments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Updating CPJ: recording monthly bank service fees."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    admin_fee = r.randint(280, 550)
    tx_fee = r.randint(180, 420)
    tot = admin_fee + tx_fee

    q_text = (
        f"The {bank} bank statement reflects monthly administration levies of **{rand_fmt(admin_fee)}** "
        f"and electronic transacting fees of **{rand_fmt(tx_fee)}** (total **{rand_fmt(tot)}**). "
        f"In updating the **Cash Payments Journal (CPJ)**, what is the correct entry?"
    )

    options = [
        f"Bank column: {rand_fmt(tot)}; Bank Charges column / Sundry: {rand_fmt(tot)}.",
        f"Bank column: {rand_fmt(tot)}; Creditors Control column: {rand_fmt(tot)}.",
        f"Bank column: {rand_fmt(tot)}; Interest on Overdraft column: {rand_fmt(tot)}.",
        f"Debit column in the Bank Reconciliation Statement: {rand_fmt(tot)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CPJ for Bank Fees ({biz})**\n\n"
        f"- Bank charges are an operational expense deducted directly by the bank.\n"
        f"- **CPJ Entry**:\n"
        f"  * **Bank column**: `{rand_fmt(tot)}`\n"
        f"  * **Bank Charges / Sundry Accounts**: `{rand_fmt(tot)}`\n"
        f"- **Ledger Effect**: Debit **Bank Charges** (Expense), Credit **Bank Account** (Asset reduction)."
    )

    hints = make_hints(
        "Bank fees reduce the business bank balance. Which journal records payments out of the bank?",
        "Record the total fees in the CPJ under Bank and Bank Charges.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("15_updating_cpj_monthly_bank_service_fees", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Updating CPJ: recording interest on bank overdraft."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    od_interest = r.randint(650, 2400)

    q_text = (
        f"During the month, **{biz}** utilized its overdraft facility with **{bank}**. The bank statement shows a debit "
        f"for **{rand_fmt(od_interest)}** described as 'Overdraft Interest'. "
        f"How must this transaction be recorded in the updated **Cash Payments Journal (CPJ)**?"
    )

    options = [
        f"Bank column: {rand_fmt(od_interest)}; Sundry Accounts (Interest on Overdraft): {rand_fmt(od_interest)}.",
        f"Bank column: {rand_fmt(od_interest)}; Bank Charges: {rand_fmt(od_interest)}.",
        f"Entered in the CREDIT column of the Bank Reconciliation Statement as an outstanding charge.",
        f"Recorded in the CRJ as Finance Income.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CPJ for Overdraft Interest ({biz})**\n\n"
        f"- Interest charged on a negative bank balance is a **Finance Cost** (Expense), NOT a general bank charge.\n"
        f"- {bank} has already deducted `{rand_fmt(od_interest)}` from the account.\n"
        f"- **CPJ Entry**:\n"
        f"  * **Bank column**: `{rand_fmt(od_interest)}`\n"
        f"  * **Sundry Accounts**: `Interest on Overdraft` `{rand_fmt(od_interest)}`\n"
        f"- Note: Always disclose Interest on Overdraft separately from Bank Charges in financial statements."
    )

    hints = make_hints(
        "Is overdraft interest an operational service fee or a financing cost?",
        "Under CAPS accounting, interest on overdraft must be recorded as 'Interest on Overdraft' (Finance Cost) in the CPJ Sundry Accounts.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("16_updating_cpj_interest_on_bank_overdraft", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Updating CPJ: recording stop orders for insurance and loans."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    ins_amt = r.randint(1400, 3200)
    insurer = r.choice(["Santam Insurance", "Old Mutual", "Hollard"])

    q_text = (
        f"The bank statement of **{biz}** reflects an automatic monthly **Stop Order** payment of **{rand_fmt(ins_amt)}** "
        f"to **{insurer}** for business insurance. How must this be recorded when updating the cash journals?"
    )

    options = [
        f"Record in the CPJ: Bank {rand_fmt(ins_amt)}; Sundry Accounts (Insurance) {rand_fmt(ins_amt)}.",
        f"Record in the CRJ: Bank {rand_fmt(ins_amt)}; Sundry Accounts (Prepaid Insurance) {rand_fmt(ins_amt)}.",
        f"Enter in the DEBIT column of the Bank Reconciliation Statement.",
        f"Record in the General Journal as an accrual adjustment.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CPJ for Stop Order ({biz})**\n\n"
        f"- The bank ({bank}) executed the business's standing instruction by paying `{rand_fmt(ins_amt)}` to {insurer}.\n"
        f"- The deduction is already on the bank statement, but not yet in the business books.\n"
        f"- **CPJ Entry**:\n"
        f"  * **Bank column**: `{rand_fmt(ins_amt)}`\n"
        f"  * **Sundry Accounts (Insurance)**: `{rand_fmt(ins_amt)}`\n"
        f"- **Ledger Posting**: Debit **Insurance** (Expense), Credit **Bank Account** (Asset reduction)."
    )

    hints = make_hints(
        "A stop order is an automatic payment out of the bank account. Which journal handles payments?",
        "Payments executed by stop order must be entered in the Cash Payments Journal (CPJ).",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("17_updating_cpj_stop_orders_for_insurance_loans", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Updating CPJ: recording debit orders for municipal accounts."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    muni_amt = r.randint(3400, 8900)

    q_text = (
        f"A **Debit Order** of **{rand_fmt(muni_amt)}** in favour of the local municipality for water and electricity "
        f"appears on the bank statement of **{biz}**. How is this recorded in the business books?"
    )

    options = [
        f"Recorded in the CPJ: Bank {rand_fmt(muni_amt)}; Sundry Accounts (Water and Electricity) {rand_fmt(muni_amt)}.",
        f"Entered in the CREDIT column of the Bank Reconciliation Statement.",
        f"Recorded in the CRJ as an unclassified municipal rebate.",
        f"Recorded in the General Journal as an adjusting closing entry.",
    ]
    ans_idx = 0

    worked = (
        f"**Updating CPJ for Debit Order ({biz})**\n\n"
        f"- A debit order authorizes the municipality to collect variable amounts for utilities.\n"
        f"- The bank has deducted `{rand_fmt(muni_amt)}` from the business account.\n"
        f"- **CPJ Entry**:\n"
        f"  * **Bank column**: `{rand_fmt(muni_amt)}`\n"
        f"  * **Sundry Accounts (Water and Electricity)**: `{rand_fmt(muni_amt)}`\n"
        f"- **Ledger Effect**: Debit **Water and Electricity** (Expense), Credit **Bank** (Asset reduction)."
    )

    hints = make_hints(
        "A debit order is a payment for monthly utilities. Which cash journal records outgoing payments?",
        "Record the deduction in the CPJ under Bank and Water & Electricity.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("18_updating_cpj_debit_orders_for_municipal_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Updating CPJ: recording dishonoured (RD) customer cheques and discount."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["V. Mkhize", "S. Pillay", "A. Nel", "M. Zulu"])
    chq_amt = r.randint(18, 55) * 100
    disc_amt = r.choice([100, 150, 200, 250])

    q_text = (
        f"A cheque of **{rand_fmt(chq_amt)}** received from debtor **{debtor}** in settlement of their account (after a discount of **{rand_fmt(disc_amt)}** was granted) "
        f"was returned by **{bank}** dishonoured (marked R/D). What complete accounting entries are required?"
    )

    options = [
        f"In CPJ: Bank {rand_fmt(chq_amt)} and Debtors Control {rand_fmt(chq_amt)}; in General Journal: Debit Debtors Control {rand_fmt(disc_amt)} and Credit Discount Allowed {rand_fmt(disc_amt)}.",
        f"In CRJ: Bank {rand_fmt(chq_amt)} and Debtors Control {rand_fmt(chq_amt)}; no entry for discount.",
        f"In BRS: Debit Outstanding Cheque {rand_fmt(chq_amt)}.",
        f"In General Journal: Debit Bad Debts {rand_fmt(chq_amt + disc_amt)} and Credit Debtors Control {rand_fmt(chq_amt + disc_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Dishonoured Cheque & Discount Write-Back ({biz})**\n\n"
        f"- When the cheque bounces, two distinct steps must be performed:\n"
        f"  1. **Reversal of Bank Receipt (CPJ)**:\n"
        f"     * Bank column: `{rand_fmt(chq_amt)}`\n"
        f"     * Debtors Control column: `{rand_fmt(chq_amt)}` (reinstates the principal debt in {debtor}'s account)\n"
        f"  2. **Cancellation of Settlement Discount (General Journal)**:\n"
        f"     * The debtor forfeited their prompt payment discount by failing to provide valid funds.\n"
        f"     * **Debit: Debtors Control / {debtor}**: `{rand_fmt(disc_amt)}`\n"
        f"     * **Credit: Discount Allowed**: `{rand_fmt(disc_amt)}` (cancels earlier discount expense)\n"
        f"- **Total Debtor Liability Re-established**: `{rand_fmt(chq_amt)} + {rand_fmt(disc_amt)} = {rand_fmt(chq_amt + disc_amt)}`."
    )

    hints = make_hints(
        "What happens to the cash receipt, and what happens to the early settlement discount when a cheque bounces?",
        "The bounced cheque is recorded in the CPJ (Debtors Control). The discount allowed must be cancelled in the General Journal.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("19_updating_cpj_dishonoured_rd_cheques_and_discount", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Updating CPJ: correcting understated payments previously in CPJ."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    actual_amt = r.randint(45, 95) * 100
    under_amt = actual_amt - r.randint(1, 9) * 100
    diff = actual_amt - under_amt

    q_text = (
        f"A payment for repairs of **{rand_fmt(actual_amt)}** cleared on the bank statement correctly, but the accountant "
        f"entered it in the CPJ as only **{rand_fmt(under_amt)}**. "
        f"How must this understatement error of **{rand_fmt(diff)}** be corrected in the cash journals?"
    )

    options = [
        f"Record an additional payment of {rand_fmt(diff)} in the CPJ: Bank {rand_fmt(diff)} and Sundry Accounts (Repairs) {rand_fmt(diff)}.",
        f"Record {rand_fmt(diff)} in the CRJ: Bank {rand_fmt(diff)} and Sundry Accounts (Repairs) {rand_fmt(diff)}.",
        f"Enter {rand_fmt(diff)} in the CREDIT column of the Bank Reconciliation Statement.",
        f"Deduct {rand_fmt(diff)} directly from the Owner's Capital account.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Understated CPJ Payment ({biz})**\n\n"
        f"- **What happened**: The accountant deducted only `{rand_fmt(under_amt)}` instead of `{rand_fmt(actual_amt)}`.\n"
        f"- The business bank account has NOT yet recorded the remaining `{rand_fmt(actual_amt)} - {rand_fmt(under_amt)} = {rand_fmt(diff)}`.\n"
        f"- **Correction Procedure**: To complete the deduction, record the shortfall in the **Cash Payments Journal (CPJ)**:\n"
        f"  * **Bank column**: `{rand_fmt(diff)}`\n"
        f"  * **Sundry Accounts (Repairs)**: `{rand_fmt(diff)}` (bringing total repairs to the true amount)."
    )

    hints = make_hints(
        "Too little money was recorded as paid out in the CPJ. How do you deduct the missing amount?",
        "An understatement in the CPJ is corrected by entering the missing difference in the CPJ.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank)
    return finish("20_updating_cpj_correcting_understated_payments", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: BANK ACCOUNT IN THE GENERAL LEDGER (BALANCING & OVERDRAFT)
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Posting updated CRJ and CPJ totals to Bank Account in General Ledger."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    crj_tot = r.randint(65, 140) * 1000
    cpj_tot = r.randint(45, 120) * 1000

    q_text = (
        f"At the end of {month}, after updating for all bank statement items, the **Cash Receipts Journal** of **{biz}** "
        f"has a Bank column total of **{rand_fmt(crj_tot)}**, and the **Cash Payments Journal** has a Bank column total of **{rand_fmt(cpj_tot)}**. "
        f"How are these monthly totals posted to the **Bank Account** in the General Ledger?"
    )

    options = [
        f"Debit Bank Account with {rand_fmt(crj_tot)} (Details: 'Total Receipts' / CRJ); Credit Bank Account with {rand_fmt(cpj_tot)} (Details: 'Total Payments' / CPJ).",
        f"Credit Bank Account with {rand_fmt(crj_tot)}; Debit Bank Account with {rand_fmt(cpj_tot)}.",
        f"Post only the net difference to the Bank Reconciliation Statement.",
        f"Debit Bank Account with {rand_fmt(cpj_tot)}; Credit Trading Account with {rand_fmt(crj_tot)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Posting Cash Journal Totals to Bank Account ({biz})**\n\n"
        f"- The Bank Account in the General Ledger is a summary control account for cash in the bank.\n"
        f"- **CRJ Posting**: All cash received increases the asset $\\rightarrow$ **Debit**:\n"
        f"  * Date: 31 {month}\n"
        f"  * Details: 'Total Receipts'\n"
        f"  * Amount: `{rand_fmt(crj_tot)}` (Dr)\n"
        f"- **CPJ Posting**: All cash disbursed decreases the asset $\\rightarrow$ **Credit**:\n"
        f"  * Date: 31 {month}\n"
        f"  * Details: 'Total Payments'\n"
        f"  * Amount: `{rand_fmt(cpj_tot)}` (Cr)."
    )

    hints = make_hints(
        "On which side do cash receipts go into the Bank Account, and on which side do payments go?",
        "Receipts from the CRJ are debited to Bank. Payments from the CPJ are credited to Bank.",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank)
    return finish("21_posting_updated_crj_and_cpj_totals_to_bank_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Balancing the Bank Account at month-end: favourable balance."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    opening_dr = r.randint(15, 45) * 1000
    crj_tot = r.randint(80, 150) * 1000
    cpj_tot = r.randint(50, 110) * 1000
    closing_dr = opening_dr + crj_tot - cpj_tot

    q_text = (
        f"The General Ledger Bank Account of **{biz}** has an opening debit balance of **{rand_fmt(opening_dr)}**. "
        f"For the month, total CRJ receipts are **{rand_fmt(crj_tot)}** and total CPJ payments are **{rand_fmt(cpj_tot)}**. "
        f"What is the final closing balance of the Bank Account on 31 {month}, and how is it carried down/brought down?"
    )

    options = [
        f"Balance c/d on Credit side {rand_fmt(closing_dr)}; Balance b/d on Debit side {rand_fmt(closing_dr)} on 1st of next month (Favourable Current Asset).",
        f"Balance c/d on Debit side {rand_fmt(closing_dr)}; Balance b/d on Credit side {rand_fmt(closing_dr)} (Overdraft Liability).",
        f"The account is balanced to zero with no balance carried forward.",
        f"Balance b/d of {rand_fmt(crj_tot - cpj_tot)} entered in the Bank Reconciliation Statement only.",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing Favourable Bank Account ({biz})**\n\n"
        f"- **Debit Side (Inflows)**:\n"
        f"  * Opening Balance b/d: `{rand_fmt(opening_dr)}`\n"
        f"  * Total Receipts (CRJ): `{rand_fmt(crj_tot)}`\n"
        f"  * **Debit Total**: `{rand_fmt(opening_dr)} + {rand_fmt(crj_tot)} = {rand_fmt(opening_dr + crj_tot)}`\n"
        f"- **Credit Side (Outflows)**:\n"
        f"  * Total Payments (CPJ): `{rand_fmt(cpj_tot)}`\n"
        f"- **Balancing Calculation**:\n"
        f"  * Balance c/d (on Credit side to balance): `{rand_fmt(opening_dr + crj_tot)} - {rand_fmt(cpj_tot)} = {rand_fmt(closing_dr)}`\n"
        f"  * On day 1 of the new month: **Balance b/d on Debit side: {rand_fmt(closing_dr)}** (Favourable Current Asset)."
    )

    hints = make_hints(
        "Calculate Debit total minus Credit total. Where does the new opening balance b/d go?",
        "When receipts exceed payments, the excess is brought down on the Debit side as a favourable asset.",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank, is_favourable=True, balance_amount=closing_dr)
    return finish("22_balancing_bank_account_favourable_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Balancing the Bank Account in an overdraft position."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    opening_dr = r.randint(5, 15) * 1000
    crj_tot = r.randint(40, 70) * 1000
    cpj_tot = opening_dr + crj_tot + r.randint(8, 25) * 1000
    od_bal = cpj_tot - (opening_dr + crj_tot)

    q_text = (
        f"On 1 {month}, **{biz}** had a bank balance of **{rand_fmt(opening_dr)}** (Dr). Total CRJ receipts for {month} were **{rand_fmt(crj_tot)}**, "
        f"while total CPJ payments were **{rand_fmt(cpj_tot)}**. "
        f"Calculate the closing bank balance on 31 {month} and describe its accounting nature."
    )

    options = [
        f"Credit balance b/d of {rand_fmt(od_bal)} (Bank Overdraft / Current Liability).",
        f"Debit balance b/d of {rand_fmt(od_bal)} (Favourable Cash Asset).",
        f"Debit balance b/d of {rand_fmt(cpj_tot - crj_tot)} (Unearned Income).",
        f"Credit balance b/d of {rand_fmt(opening_dr + crj_tot)} (Non-Current Liability).",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing Overdraft Bank Account ({biz})**\n\n"
        f"- **Total Outflows (Credit side)**: `{rand_fmt(cpj_tot)}`\n"
        f"- **Total Inflows (Debit side)**: `{rand_fmt(opening_dr)} + {rand_fmt(crj_tot)} = {rand_fmt(opening_dr + crj_tot)}`\n"
        f"- **Deficit Calculation**:\n"
        f"  * Payments exceeded receipts by: `{rand_fmt(cpj_tot)} - {rand_fmt(opening_dr + crj_tot)} = {rand_fmt(od_bal)}`.\n"
        f"- **Balancing Format**:\n"
        f"  * 31 {month}: Balance c/d on Debit side `{rand_fmt(od_bal)}`\n"
        f"  * 1st of next month: **Balance b/d on Credit side: {rand_fmt(od_bal)}**\n"
        f"- **Accounting Nature**: This is an **unfavourable bank overdraft balance**, classified as a **Current Liability**."
    )

    hints = make_hints(
        "Payments exceeded total receipts plus opening cash. What is the deficit called?",
        "When payments exceed receipts, the bank account has a credit balance b/d, representing a Bank Overdraft (Current Liability).",
        worked,
    )

    d_spec = build_dual_perspective_t_account_svg(r, business_name=biz, bank_name=bank, is_favourable=False, balance_amount=od_bal)
    return finish("23_balancing_bank_account_overdraft_unfavourable", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Interpreting conflicting balances: Bank Account vs Bank Statement."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)
    gl_bal = r.randint(18, 45) * 1000
    stmt_bal = r.randint(10, 25) * 1000

    q_text = (
        f"On 31 March, the General Ledger Bank Account of **{biz}** shows a **favourable debit balance of {rand_fmt(gl_bal)}**, "
        f"while the Bank Statement from **{bank}** shows an **overdraft debit balance of {rand_fmt(stmt_bal)}**. "
        f"How can both statements be correct simultaneously?"
    )

    options = [
        "Large outstanding deposits recorded in the business CRJ have not yet been cleared by the bank, which more than offset the unpresented cheques and current bank deficit.",
        "The bank made a fraudulent bookkeeping error by debiting the client's account twice.",
        "Debit balances on both records mean the business has twice as much cash as reported.",
        "The business accountant failed to balance the cash journals at month-end.",
    ]
    ans_idx = 0

    worked = (
        f"**Interpreting Conflicting Bank Balances ({biz})**\n\n"
        f"- In business books, **Debit** = Favourable Asset (`+{rand_fmt(gl_bal)}`).\n"
        f"- On the bank statement, **Debit** = Unfavourable Overdraft (`-{rand_fmt(stmt_bal)}`).\n"
        f"- **Why this happens**:\n"
        f"  * The business deposited cash or cheques (recorded in CRJ) that {bank} has not yet cleared.\n"
        f"  * Once the bank processes the outstanding deposit, the bank statement will turn into a credit balance and reconcile with `{rand_fmt(gl_bal)}`.\n"
        f"- **Role of BRS**: The Bank Reconciliation Statement reconciles this temporary timing divergence."
    )

    hints = make_hints(
        "Remember the mirror law: Debit on bank statement means overdraft. What timing items could bridge a positive book balance and a negative bank balance?",
        "A large outstanding deposit already in the CRJ will eliminate the bank overdraft once processed by the bank.",
        worked,
    )

    d_spec = build_bank_reconciliation_bridge_svg(r, business_name=biz, bank_name=bank, bank_acc_bal=gl_bal, bank_stmt_bal=-stmt_bal)
    return finish("24_interpreting_conflicting_bank_balances", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Impact of electronic banking on clearing lag."""
    r = random.Random(seed)
    biz, _, bank = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Modern South African enterprises like **{biz}** increasingly replace physical paper cheques with **Electronic Funds Transfers (EFT)** "
        f"and real-time clearing via **{bank}**. What impact does this transition have on the monthly **Bank Reconciliation Statement**?"
    )

    options = [
        "It significantly reduces outstanding timing differences (cheques in transit), but increases the need to monitor and journalize instant direct debtor deposits and bank electronic transaction fees.",
        "It completely eliminates the need for preparing a Bank Reconciliation Statement forever.",
        "It makes bank reconciliations compulsory on a daily basis by SARS under criminal penalty.",
        "It converts all current assets into non-current financial investments.",
    ]
    ans_idx = 0

    worked = (
        f"**Electronic Banking & Bank Reconciliation ({biz})**\n\n"
        f"- **Traditional Cheque Era**: Massive timing lags (up to 7–10 days) creating long lists of outstanding cheques and deposits.\n"
        f"- **Modern Electronic Banking (EFT / RTC)**:\n"
        f"  * **Reduced Timing Differences**: Payments clear in real time or within 24 hours, shrinking the number of outstanding cheques on the BRS.\n"
        f"  * **Increased Unrecorded Items**: Customers deposit directly into the account without sending payment advices, requiring frequent CRJ updates.\n"
        f"  * **Internal Control Importance**: Reconciliation remains vital to detect unauthorized debit orders, cyber fraud, and duplicate electronic disbursements."
    )

    hints = make_hints(
        "Does online banking make paper cheques obsolete? Does it eliminate timing differences or eliminate the need for controls?",
        "Electronic banking speeds up clearing, reducing outstanding cheques, but unrecorded direct deposits still require reconciliation.",
        worked,
    )

    d_spec = build_cash_control_fraud_radar_svg(r)
    return finish("25_impact_of_electronic_banking_on_clearing_lag", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_and_objectives_of_bank_reconciliation": arch_01,
    "02_dual_perspective_business_bank_vs_bank_statement": arch_02,
    "03_causes_of_differences_timing_vs_errors": arch_03,
    "04_timing_differences_outstanding_deposits": arch_04,
    "05_timing_differences_outstanding_cheques_eft": arch_05,
    "06_bank_charges_classification_and_verification": arch_06,
    "07_interest_on_current_account_vs_overdraft_interest": arch_07,
    "08_direct_deposits_by_debtors_and_third_parties": arch_08,
    "09_automatic_bank_debits_stop_orders_vs_debit_orders": arch_09,
    "10_dishonoured_cheques_refer_to_drawer_rd": arch_10,
    "11_updating_crj_direct_deposits_from_debtors": arch_11,
    "12_updating_crj_investment_dividends_interest": arch_12,
    "13_updating_crj_cancelling_stale_cheques": arch_13,
    "14_updating_crj_correcting_overstated_payments": arch_14,
    "15_updating_cpj_monthly_bank_service_fees": arch_15,
    "16_updating_cpj_interest_on_bank_overdraft": arch_16,
    "17_updating_cpj_stop_orders_for_insurance_loans": arch_17,
    "18_updating_cpj_debit_orders_for_municipal_accounts": arch_18,
    "19_updating_cpj_dishonoured_rd_cheques_and_discount": arch_19,
    "20_updating_cpj_correcting_understated_payments": arch_20,
    "21_posting_updated_crj_and_cpj_totals_to_bank_account": arch_21,
    "22_balancing_bank_account_favourable_balance": arch_22,
    "23_balancing_bank_account_overdraft_unfavourable": arch_23,
    "24_interpreting_conflicting_bank_balances": arch_24,
    "25_impact_of_electronic_banking_on_clearing_lag": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

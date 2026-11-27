"""Grade 11 Accounting: Creditors Reconciliation — Archetypes 01 to 25.

Covers:
- Creditors Reconciliation Fundamentals & Dual Perspective (01–10)
- Creditors Ledger Adjustments & Corrections (11–20)
- Creditor's Reconciliation Statement Mechanics Part 1 (21–25)

Strictly grounded in South African CAPS Grade 11 Accounting curriculum.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.creditors_reconciliation_common import (
    BUSINESS_NAMES,
    MONTHS_SEQUENCE,
    SUPPLIER_NAMES,
    build_creditors_cycle_timeline_svg,
    build_creditors_reconciliation_bridge_svg,
    build_three_way_match_procurement_svg,
    build_two_column_reconciliation_matrix_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 01–10: FUNDAMENTALS & DUAL PERSPECTIVE
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Definition and purpose of Creditors Reconciliation."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)
    supplier, _, terms = pick(r, SUPPLIER_NAMES)

    q_text = (
        f"**{biz}** ({partners}), trading in {city}, purchases inventory on {terms}-day credit terms from **{supplier}**. "
        f"At month-end, the accountant prepares a **Creditors Reconciliation** comparing the Creditor's personal account in the Creditors Ledger "
        f"with the monthly Statement of Account received from {supplier}. "
        f"Which statement best articulates the primary accounting purpose and internal control benefits of this reconciliation?"
    )

    options = [
        f"To verify that all invoices, payments, discounts, and credit notes match between the business's books and {supplier}'s statement, uncover errors and fraud, and ensure the business only pays for valid obligations.",
        f"To calculate the total Output VAT payable to SARS at the standard rate of 15% on monthly credit purchases.",
        f"To convert credit purchases automatically into long-term mortgage loans to preserve operational cash flow.",
        f"To replace the Creditors Journal completely by substituting the supplier's statement as the sole accounting record.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Creditors Reconciliation ({biz} / {supplier})**\n\n"
        f"- **Internal Control Over Accounts Payable**:\n"
        f"  * Creditors Reconciliation is an essential **detective control**.\n"
        f"  * It verifies that the business is not overpaying suppliers due to duplicate billing, uncredited payments, or unrecorded discounts.\n"
        f"- **Key Objectives**:\n"
        f"  1. **Verification**: Confirms the true liability owed to {supplier} before payment authorization.\n"
        f"  2. **Error Detection**: Identifies clerical mistakes in our own journals (CJ, CPJ, CAJ) or on the supplier's statement.\n"
        f"  3. **Timing Differences**: Identifies transactions in transit (e.g. late EFT payments or invoices issued after statement cut-off date).\n"
        f"  4. **Relationship Maintenance**: Avoids supply disruptions, interest penalties, or disputed balances."
    )

    hints = make_hints(
        "Why does a business check a supplier's monthly bill against its own internal purchase records?",
        "Consider verifying the correct amount owed, detecting duplicate invoices, and proving payments were credited.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier)
    return finish("01_definition_and_purpose_of_creditors_reconciliation", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Dual perspective: Creditor's personal account in Creditors Ledger vs Supplier's Monthly Statement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    bal = r.randint(35, 75) * 1000

    q_text = (
        f"Under South African double-entry bookkeeping, explain why a liability balance of **{rand_fmt(bal)}** owed to **{supplier}** "
        f"is recorded as a **CREDIT balance** in the Creditors Ledger of **{biz}**, "
        f"but appears as a **DEBIT balance** on the monthly Statement of Account issued by {supplier}."
    )

    options = [
        f"For {biz}, {supplier} is a Trade Payable / Liability (increased on Credit); for {supplier}, {biz} is a Trade Debtor / Asset (amounts owed to them, increased on Debit).",
        f"The supplier made a clerical posting error; all liability balances must always appear as credit balances on both statements.",
        f"South African trade law requires suppliers to use single-entry cash accounting where debits represent payments received.",
        f"A debit balance on the supplier's statement indicates that {biz} has overpaid its account and is entitled to an immediate refund.",
    ]
    ans_idx = 0

    worked = (
        f"**Dual Perspective / Mirror Law ({biz} & {supplier})**\n\n"
        f"- **From {biz}'s Viewpoint (Creditors Ledger)**:\n"
        f"  * {supplier} is a **trade creditor** (we owe them money) $\\rightarrow$ **Current Liability**.\n"
        f"  * Liabilities increase on the **Credit** side (+ Cr, - Dr). Thus, our liability is a **Credit balance**.\n"
        f"- **From {supplier}'s Viewpoint (Their Debtors Ledger)**:\n"
        f"  * {biz} is a **trade customer** (they owe {supplier} money) $\\rightarrow$ **Current Asset**.\n"
        f"  * Assets increase on the **Debit** side (+ Dr, - Cr). Thus, their claim is a **Debit balance**.\n"
        f"- **Conclusion**: The two records are exact mirror opposites of each other."
    )

    hints = make_hints(
        "Who is the customer and who is the supplier? Are receivables assets or liabilities?",
        "To us, suppliers are liabilities (Credit balance); to suppliers, customers are assets (Debit balance).",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, ledger_bal=bal, stmt_bal=bal)
    return finish("02_dual_perspective_creditors_ledger_vs_supplier_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Causes of differences: timing differences vs business errors vs supplier errors."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)

    q_text = (
        f"When reconciling the Creditors Ledger account of **{supplier}** against their monthly statement, the accountant of **{biz}** "
        f"categorizes discrepancies into three distinct classes. Which description correctly distinguishes between these three classes?"
    )

    options = [
        "Timing differences arise from transit lag near month-end (e.g. uncredited payments); Business errors occur in our journals and require ledger adjustments; Supplier errors occur on their statement and require reconciliation adjustments.",
        "Timing differences are illegal delays punishable by SARS; Business errors are recorded in the Bank Recon; Supplier errors cancel each other out.",
        "All discrepancies must be corrected by altering the supplier's physical statement using red ink.",
        "Timing differences only occur in cash transactions, while errors only occur in inventory returns.",
    ]
    ans_idx = 0

    worked = (
        f"**Classification of Reconciling Discrepancies ({biz})**\n\n"
        f"1. **Timing Differences (Transit Lag)**:\n"
        f"  * Neither party made a mistake; documents were generated near month-end (e.g. EFT payment made on the 29th, clearing on the 2nd).\n"
        f"  * Action: Listed on the **Creditors Reconciliation Statement** until cleared.\n"
        f"2. **Business Errors / Omissions (Our Books)**:\n"
        f"  * An error made by our bookkeeper (e.g. invoice overcast in CJ, payment omitted from CPJ).\n"
        f"  * Action: Corrected in our **Creditors Ledger** via journal entries.\n"
        f"3. **Supplier Errors / Omissions (Their Statement)**:\n"
        f"  * An error made by the supplier (e.g. another firm's invoice debited to our account, duplicate charge).\n"
        f"  * Action: Adjusted on the **Creditors Reconciliation Statement** and notified to supplier."
    )

    hints = make_hints(
        "Who made the mistake? Did anyone make a mistake, or did the transaction happen near month-end?",
        "Timing lags go to the Recon Statement; internal errors go to our Creditors Ledger; supplier errors go to the Recon Statement.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("03_causes_of_differences_timing_vs_business_vs_supplier_errors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Timing difference: Invoices issued by supplier near month-end not yet received or recorded in CJ."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    inv_amt = r.randint(8, 22) * 1000

    q_text = (
        f"On the monthly statement received from **{supplier}** dated 25 April, an invoice of **{rand_fmt(inv_amt)}** appears on 24 April. "
        f"The goods and delivery note were received by **{biz}** on 28 April, but the tax invoice was only forwarded to the accounts department on 2 May. "
        f"How must this invoice be treated during the April month-end reconciliation?"
    )

    options = [
        f"Because the goods were physically received in April, record the invoice in the April Creditors Journal (Credit {supplier} in Creditors Ledger with {rand_fmt(inv_amt)}) to adhere to the accrual principle.",
        f"Ignore the invoice entirely in April and recognize both the inventory and liability only in May.",
        f"Deduct {rand_fmt(inv_amt)} from the Bank Account in the April Cash Payments Journal immediately.",
        f"Instruct {supplier} to cancel the invoice and issue a credit note because it arrived late.",
    ]
    ans_idx = 0

    worked = (
        f"**Unrecorded Invoices Received Near Month-End ({biz})**\n\n"
        f"- **Accrual / Matching Principle**:\n"
        f"  * The physical merchandise was received and included in the April trading stock inventory count.\n"
        f"  * Therefore, the corresponding liability must be recognized in the **April financial period**.\n"
        f"- **Correct Accounting Action**:\n"
        f"  * Record the invoice in the April **Creditors Journal (CJ)**: Debit Trading Stock, **Credit Creditors Control ({supplier})** with **{rand_fmt(inv_amt)}**.\n"
        f"  * Once posted to {supplier}'s account in the Creditors Ledger, the discrepancy between the ledger and statement disappears."
    )

    hints = make_hints(
        "If the goods were received and counted in trading stock before month-end, must the liability be recorded?",
        "Yes, the matching rule requires recording the invoice in the month the goods were received.",
        worked,
    )

    d_spec = build_creditors_cycle_timeline_svg(r, firm_name=biz, supplier_name=supplier)
    return finish("04_timing_difference_invoices_not_yet_received", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Timing difference: Payments sent near month-end not yet received or credited on supplier statement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    pay_amt = r.randint(15, 35) * 1000

    q_text = (
        f"**{biz}** made an electronic funds transfer (EFT) payment of **{rand_fmt(pay_amt)}** to **{supplier}** on 30 April. "
        f"The payment is recorded in {biz}'s Cash Payments Journal (CPJ) on 30 April. "
        f"However, the monthly statement from {supplier} was drawn up on 26 April and does not reflect this payment. "
        f"How should this payment be treated in the Creditors Reconciliation at 30 April?"
    )

    options = [
        f"Enter as a DEBIT adjustment on the Creditors Reconciliation Statement (reduces the balance owed according to the supplier); do NOT adjust the Creditors Ledger.",
        f"Reverse the payment in the CPJ because the supplier has not yet acknowledged receipt.",
        f"Credit the Creditors Control account in the General Ledger with {rand_fmt(pay_amt)}.",
        f"Deduct {rand_fmt(pay_amt)} from the supplier's statement using a correction pen.",
    ]
    ans_idx = 0

    worked = (
        f"**Timing Difference: Payment in Transit ({biz} / {supplier})**\n\n"
        f"- **Status in Our Books**:\n"
        f"  * The payment was already entered in the CPJ on 30 April.\n"
        f"  * Our Creditors Ledger account for {supplier} is **already reduced** (Debited) by {rand_fmt(pay_amt)}.\n"
        f"- **Status on Supplier Statement**:\n"
        f"  * The supplier closed their statement on 26 April (before the payment was made).\n"
        f"  * Their statement balance is overstated because it lacks the payment.\n"
        f"- **Reconciliation Action**:\n"
        f"  * Enter on the **Creditors Reconciliation Statement** as: *Less: Payment not yet credited by supplier* $\\rightarrow$ **Debit {rand_fmt(pay_amt)}**.\n"
        f"  * Our internal books require **no adjustment**."
    )

    hints = make_hints(
        "Was the payment already recorded in our cash payments journal?",
        "Yes, our books are already updated. The supplier's statement is missing the payment, so adjust the Reconciliation Statement.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, outstanding_pay=pay_amt)
    return finish("05_timing_difference_payments_not_yet_credited_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Timing difference: Debit notes (returns/claims) sent to supplier not yet credited via Credit Note on statement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    return_amt = r.randint(25, 75) * 100

    q_text = (
        f"**{biz}** returned defective goods to **{supplier}** on 29 March accompanied by **Debit Note 412 for {rand_fmt(return_amt)}**, "
        f"and recorded the return in the Creditors Allowances Journal (CAJ). "
        f"The statement from {supplier} dated 31 March does not show any credit note for this return. "
        f"How must Debit Note 412 be shown on the Creditors Reconciliation Statement at 31 March?"
    )

    options = [
        f"Enter as a DEBIT on the Creditors Reconciliation Statement (-{rand_fmt(return_amt)} reducing the supplier's balance); our books are NOT adjusted.",
        f"Enter as a CREDIT on the Creditors Reconciliation Statement (+{rand_fmt(return_amt)} increasing the supplier's balance).",
        f"Re-record the return in the General Journal as an additional bad debt allowance.",
        f"Debit Bank and Credit Creditors Control in the Cash Receipts Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Timing Difference: Debit Note in Transit ({biz} / {supplier})**\n\n"
        f"- **Our Books (CAJ)**:\n"
        f"  * When returning goods, we issued Debit Note 412 and debited {supplier}'s account in the Creditors Ledger.\n"
        f"  * Our books correctly reflect the reduction of debt by {rand_fmt(return_amt)}.\n"
        f"- **Supplier's Statement**:\n"
        f"  * The supplier had not yet processed our claim or issued their Credit Note by statement cut-off date.\n"
        f"- **Reconciliation Treatment**:\n"
        f"  * On the **Creditors Reconciliation Statement**, enter: *Debit Note 412 not on statement* $\\rightarrow$ **Debit {rand_fmt(return_amt)}** (deducted from supplier's balance).\n"
        f"  * Our ledger requires **no change**."
    )

    hints = make_hints(
        "A debit note reduces what we owe. If the supplier hasn't credited it yet, how do we adjust their statement balance?",
        "Deduct the debit note on the Creditors Reconciliation Statement (Debit side).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row2_desc=f"Debit Note 412 for returns of {rand_fmt(return_amt)} not on statement", row2_a="No Effect (in CAJ)", row2_b=f"-{rand_fmt(return_amt)} (Debit)")
    return finish("06_timing_difference_debit_notes_returns_not_yet_credited", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Trade discount omitted or calculated incorrectly in CJ."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    gross_price = r.choice([20000, 30000, 40000, 50000])
    trade_pct = r.choice([10, 15, 20])
    trade_disc = int(gross_price * (trade_pct / 100))
    net_price = gross_price - trade_disc

    q_text = (
        f"**{biz}** received an invoice from **{supplier}** for merchandise with a list price of **{rand_fmt(gross_price)}**, "
        f"subject to an agreed **trade discount of {trade_pct}%**. The supplier billed the net amount of **{rand_fmt(net_price)}** on their statement. "
        f"However, the bookkeeper of {biz} mistakenly entered the gross amount of **{rand_fmt(gross_price)}** in the Creditors Journal (CJ). "
        f"What adjustment is required in {biz}'s books to correct this error?"
    )

    options = [
        f"Debit {supplier}'s account in the Creditors Ledger (and Creditors Control in GL) with {rand_fmt(trade_disc)} via the General Journal, crediting Trading Stock with {rand_fmt(trade_disc)}.",
        f"Enter {rand_fmt(trade_disc)} as a credit on the Creditors Reconciliation Statement without altering the ledger.",
        f"Record {rand_fmt(trade_disc)} in the Cash Receipts Journal as Discount Received.",
        f"Deduct {rand_fmt(trade_disc)} from the bank account in the Cash Payments Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Trade Discount Omission Correction ({biz} / {supplier})**\n\n"
        f"- **Rule**: Trade discounts must be deducted immediately from the invoice total. Trade discount is **never** recorded in a separate ledger account.\n"
        f"- **Diagnosis of Error**:\n"
        f"  * Correct Net Liability: ${rand_fmt(net_price)}$\n"
        f"  * Amount recorded in CJ: ${rand_fmt(gross_price)}$ (Overstated by ${rand_fmt(trade_disc)}$)\n"
        f"- **Corrective Journal Entry (General Journal)**:\n"
        f"  * **Debit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow$ **{rand_fmt(trade_disc)}** (reduces liability)\n"
        f"  * **Credit**: Trading Stock $\\rightarrow$ **{rand_fmt(trade_disc)}** (reduces inventory cost to true net cost)."
    )

    hints = make_hints(
        "Was the error made in our own books or on the supplier's statement?",
        "Our bookkeeper entered the wrong amount in the CJ. We must reduce both Creditors Control and Trading Stock by the trade discount.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Trade discount of {rand_fmt(trade_disc)} omitted from CJ", row1_a=f"-{rand_fmt(trade_disc)} (Debit)", row1_b="No Effect")
    return finish("07_trade_discount_omitted_or_calculated_incorrectly_in_cj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Early settlement discount granted on statement not yet recorded in CPJ."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc_amt = r.randint(12, 35) * 100

    q_text = (
        f"On the monthly statement received from **{supplier}**, a credit entry of **{rand_fmt(disc_amt)}** appears for an **early settlement discount**. "
        f"The bookkeeper of **{biz}** paid the invoice within the discount terms, but neglected to record the discount in the Cash Payments Journal (CPJ). "
        f"How must this discount be processed during the month-end reconciliation?"
    )

    options = [
        f"Record the discount in the General Journal (or CPJ): Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(disc_amt)}, and Credit Discount Received with {rand_fmt(disc_amt)}.",
        f"Enter the discount as a credit on the Creditors Reconciliation Statement; do not adjust internal books.",
        f"Debit Discount Allowed and Credit Bank in the Cash Receipts Journal.",
        f"Instruct {supplier} to cancel the discount because {biz} does not accept cash discounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Unrecorded Settlement Discount ({biz} / {supplier})**\n\n"
        f"- **Nature of Error**: Omission from business books.\n"
        f"- **Accounting Impact**:\n"
        f"  * The supplier credited our account on their statement, reducing what we owe by **{rand_fmt(disc_amt)}**.\n"
        f"  * Our Creditors Ledger account for {supplier} is still too high because we did not record the discount.\n"
        f"- **Corrective Action**:\n"
        f"  * Record in **General Journal** (or supplementary CPJ):\n"
        f"    - **Debit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow$ **{rand_fmt(disc_amt)}** (reduces liability)\n"
        f"    - **Credit**: Discount Received (Income) $\\rightarrow$ **{rand_fmt(disc_amt)}** (increases profit)."
    )

    hints = make_hints(
        "The supplier gave us a discount on their statement, but we forgot to record it in our cash payments journal.",
        f"Update our books: Debit Creditors Control ({supplier}) and Credit Discount Received.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Discount of {rand_fmt(disc_amt)} on statement not in CPJ", row1_a=f"-{rand_fmt(disc_amt)} (Debit)", row1_b="No Effect")
    return finish("08_early_settlement_discount_granted_on_statement_omitted_in_cpj", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Interest charged by supplier on overdue accounts (recorded on statement, omitted from business books)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    int_amt = r.randint(8, 25) * 100

    q_text = (
        f"The monthly statement from **{supplier}** reflects an interest charge of **{rand_fmt(int_amt)}** on an overdue balance. "
        f"After verifying that the interest was charged in terms of the agreed credit contract, the accountant of **{biz}** finds no entry in the business's journals. "
        f"What is the required accounting treatment?"
    )

    options = [
        f"Pass a General Journal entry: Debit Interest Expense with {rand_fmt(int_amt)}, and Credit {supplier} in the Creditors Ledger (and Creditors Control in GL) with {rand_fmt(int_amt)}.",
        f"Enter the interest as a debit on the Creditors Reconciliation Statement without making a journal entry.",
        f"Credit Interest Income and Debit Bank in the Cash Receipts Journal.",
        f"Deduct {rand_fmt(int_amt)} from the next invoice received from {supplier}.",
    ]
    ans_idx = 0

    worked = (
        f"**Interest Charged by Supplier ({biz} / {supplier})**\n\n"
        f"- **Verification**: Since the charge is legally valid per contract, {biz} must absorb the expense.\n"
        f"- **Impact on Records**:\n"
        f"  * The statement balance includes the interest (debited by supplier).\n"
        f"  * Our Creditors Ledger lacks this charge, understating our liability by {rand_fmt(int_amt)}.\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: Interest Expense (Operating Expense) $\\rightarrow +{rand_fmt(int_amt)}$\n"
        f"  * **Credit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow +{rand_fmt(int_amt)}$ (increases liability)."
    )

    hints = make_hints(
        "Is interest charged by a supplier an income or an expense for us? Does it increase or decrease our debt?",
        "It is an expense (Debit Interest Expense) and increases what we owe the supplier (Credit Creditors Control).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Interest of {rand_fmt(int_amt)} charged by supplier on statement", row1_a=f"+{rand_fmt(int_amt)} (Credit)", row1_b="No Effect")
    return finish("09_interest_charged_by_supplier_on_overdue_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Transport / delivery charges (freight) added by supplier on invoice but omitted in business journal."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    freight_amt = r.randint(6, 18) * 100

    q_text = (
        f"**{supplier}** delivered goods to **{biz}** and added delivery / freight charges of **{rand_fmt(freight_amt)}** on the tax invoice. "
        f"The invoice was recorded on {supplier}'s statement including the delivery fee. "
        f"However, the inventory clerk of {biz} recorded only the merchandise cost in the Creditors Journal, omitting the delivery fee of {rand_fmt(freight_amt)}. "
        f"How must this omission be corrected?"
    )

    options = [
        f"Record in the General Journal: Debit Freight on Purchases (or Trading Stock) with {rand_fmt(freight_amt)}, and Credit {supplier}'s account in the Creditors Ledger with {rand_fmt(freight_amt)}.",
        f"Deduct {rand_fmt(freight_amt)} from {supplier}'s statement as an unauthorized charge.",
        f"Credit Bank and Debit Debtors Control in the Cash Payments Journal.",
        f"Enter {rand_fmt(freight_amt)} on the Bank Reconciliation Statement as an outstanding EFT.",
    ]
    ans_idx = 0

    worked = (
        f"**Omitted Delivery / Freight Charges ({biz} / {supplier})**\n\n"
        f"- **Accounting Principles**:\n"
        f"  * Freight on purchases (carriage inwards) is a direct cost of acquiring inventory or an operating expense.\n"
        f"  * Omitting the freight fee left our liability to {supplier} understated by **{rand_fmt(freight_amt)}**.\n"
        f"- **Corrective General Journal Entry**:\n"
        f"  * **Debit**: Freight on Purchases / Carriage Inwards $\\rightarrow +{rand_fmt(freight_amt)}$\n"
        f"  * **Credit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow +{rand_fmt(freight_amt)}$ (increases liability)."
    )

    hints = make_hints(
        "Freight charged by a supplier increases the total amount we owe them.",
        f"Debit Freight on Purchases and Credit Creditors Control ({supplier}).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Freight charge of {rand_fmt(freight_amt)} omitted from CJ", row1_a=f"+{rand_fmt(freight_amt)} (Credit)", row1_b="No Effect")
    return finish("10_transport_delivery_charges_freight_omitted_in_business_journal", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: CREDITORS LEDGER ADJUSTMENTS & CORRECTIONS
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Recording unrecorded supplier invoices in the Creditor's personal account (Credit entry)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, inv_pfx, _ = pick(r, SUPPLIER_NAMES)
    inv_num = f"{inv_pfx}-{r.randint(100, 999)}"
    inv_amt = r.randint(10, 28) * 1000

    q_text = (
        f"During reconciliation against the monthly statement from **{supplier}**, the accountant of **{biz}** discovers that "
        f"**Invoice {inv_num} for {rand_fmt(inv_amt)}** was never recorded in the Creditors Journal (CJ) or posted to {supplier}'s personal account. "
        f"The physical goods were inspected and verified on the warehouse Goods Received Note. "
        f"What posting must be made to **{supplier}'s account in the Creditors Ledger**?"
    )

    options = [
        f"CREDIT {supplier}'s account with {rand_fmt(inv_amt)} (increases the liability owed to the supplier).",
        f"DEBIT {supplier}'s account with {rand_fmt(inv_amt)} (decreases the liability owed to the supplier).",
        f"Enter {rand_fmt(inv_amt)} as a debit on the Creditors Reconciliation Statement only.",
        f"Credit Bank with {rand_fmt(inv_amt)} in the Cash Receipts Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Unrecorded Invoice in Creditors Ledger ({biz} / {supplier})**\n\n"
        f"- **Account Category**: Creditors Ledger is a **Liability** ledger.\n"
        f"- **Double Entry Rule**: Liabilities increase on the **Credit** side (+ Cr, - Dr).\n"
        f"- When a supplier invoice is recorded, our debt to that supplier **increases**.\n"
        f"- **Posting**: **Credit** {supplier}'s personal account with **{rand_fmt(inv_amt)}**.\n"
        f"- (Corresponding debit: Trading Stock or relevant expense account in the General Ledger)."
    )

    hints = make_hints(
        "Does receiving an invoice increase or decrease what we owe the supplier?",
        "It increases our liability. Creditors accounts increase on the Credit side.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz, supplier_name=supplier, inv_num=inv_num, matched_amt=inv_amt)
    return finish("11_recording_unrecorded_supplier_invoices_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Recording unrecorded debit notes / goods returned in the Creditor's personal account (Debit entry)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    dn_num = f"DN-{r.randint(200, 500)}"
    return_amt = r.randint(18, 45) * 100

    q_text = (
        f"**{biz}** returned defective goods to **{supplier}** and issued **Debit Note {dn_num} for {rand_fmt(return_amt)}**. "
        f"A copy of the debit note was mislaid and omitted from the Creditors Allowances Journal (CAJ). "
        f"{supplier} received the goods and credited {biz}'s statement with Credit Note CN-88 for {rand_fmt(return_amt)}. "
        f"What adjustment is required in **{supplier}'s account in the Creditors Ledger**?"
    )

    options = [
        f"DEBIT {supplier}'s account with {rand_fmt(return_amt)} (reduces the liability owed to the supplier).",
        f"CREDIT {supplier}'s account with {rand_fmt(return_amt)} (increases the liability owed to the supplier).",
        f"Add {rand_fmt(return_amt)} to the Creditors Reconciliation Statement as an outstanding invoice.",
        f"Debit Trading Stock and Credit Bank with {rand_fmt(return_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Returns / Debit Note in Creditors Ledger ({biz} / {supplier})**\n\n"
        f"- **Effect of Returning Goods**:\n"
        f"  * Returning goods reduces what we owe the supplier.\n"
        f"  * Creditor accounts decrease on the **Debit** side (- Dr, + Cr).\n"
        f"- **Posting Action**:\n"
        f"  * **Debit** {supplier}'s personal account in the Creditors Ledger with **{rand_fmt(return_amt)}**.\n"
        f"  * (Corresponding credit: Creditors Allowances / Trading Stock in GL)."
    )

    hints = make_hints(
        "When we return goods to a supplier, does our debt increase or decrease?",
        "Our debt decreases. Creditor liabilities decrease on the Debit side.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Debit Note {dn_num} for returns omitted from CAJ", row1_a=f"-{rand_fmt(return_amt)} (Debit)", row1_b="No Effect")
    return finish("12_recording_unrecorded_debit_notes_returns_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Recording unrecorded electronic payments / EFTs in Creditor's personal account (Debit entry)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    eft_amt = r.randint(12, 38) * 1000

    q_text = (
        f"The bank statement of **{biz}** shows an electronic payment (EFT) of **{rand_fmt(eft_amt)}** made to **{supplier}**, "
        f"which was correctly acknowledged and credited on {supplier}'s monthly statement. "
        f"The bookkeeper of {biz} neglected to record this EFT in the Cash Payments Journal (CPJ). "
        f"What adjustment must be entered in **{supplier}'s account in the Creditors Ledger**?"
    )

    options = [
        f"DEBIT {supplier}'s account with {rand_fmt(eft_amt)} (Cash Payments Journal: Bank Cr, Creditors Control Dr).",
        f"CREDIT {supplier}'s account with {rand_fmt(eft_amt)} (Cash Receipts Journal: Bank Dr, Creditors Control Cr).",
        f"Enter {rand_fmt(eft_amt)} as a credit on the Creditors Reconciliation Statement only.",
        f"Debit Petty Cash and Credit Trading Stock with {rand_fmt(eft_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Unrecorded Payment in Creditors Ledger ({biz} / {supplier})**\n\n"
        f"- **Transaction Analysis**:\n"
        f"  * Money flowed out of our bank account $\\rightarrow$ **Credit Bank** in CPJ.\n"
        f"  * Paying a supplier reduces our debt to them $\\rightarrow$ **Debit Creditors Control** ({supplier}).\n"
        f"- **Creditors Ledger Posting**:\n"
        f"  * **Debit** {supplier}'s personal account with **{rand_fmt(eft_amt)}**.\n"
        f"  * This brings our internal ledger balance down into agreement with {supplier}'s statement."
    )

    hints = make_hints(
        "Paying a creditor reduces our debt. Which side of a liability account reduces it?",
        "Debiting a creditor reduces the liability.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, ledger_bal=eft_amt * 2, stmt_bal=eft_amt)
    return finish("13_recording_unrecorded_electronic_payments_eft_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Recording early settlement discounts received in Creditor's personal account (Debit entry)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc = r.randint(15, 45) * 100

    q_text = (
        f"In **{biz}**, an early settlement discount of **{rand_fmt(disc)}** was granted by **{supplier}** for prompt payment. "
        f"The discount was confirmed on the supplier's statement, but was omitted from {biz}'s books. "
        f"What is the double-entry posting to record this discount in the General Ledger and Creditors Ledger?"
    )

    options = [
        f"Debit Creditors Control ({supplier} in Creditors Ledger) with {rand_fmt(disc)}; Credit Discount Received in the General Ledger with {rand_fmt(disc)}.",
        f"Debit Discount Received with {rand_fmt(disc)}; Credit Creditors Control ({supplier}) with {rand_fmt(disc)}.",
        f"Debit Bank with {rand_fmt(disc)}; Credit Discount Allowed with {rand_fmt(disc)}.",
        f"Debit Creditors Control with {rand_fmt(disc)}; Credit Trading Stock with {rand_fmt(disc)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Recording Settlement Discount Received ({biz} / {supplier})**\n\n"
        f"- **Double Entry**:\n"
        f"  * **Debit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow$ **{rand_fmt(disc)}** (reduces liability)\n"
        f"  * **Credit**: Discount Received (Nominal Account / Income) $\\rightarrow$ **{rand_fmt(disc)}** (increases net profit)\n"
        f"- The settlement discount allows us to extinguish {rand_fmt(disc)} of debt without paying cash."
    )

    hints = make_hints(
        "Discount received reduces what we owe the supplier and represents income.",
        f"Debit Creditors Control ({supplier}) and Credit Discount Received.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Discount received of {rand_fmt(disc)} omitted from CPJ", row1_a=f"-{rand_fmt(disc)} (Debit)", row1_b="No Effect")
    return finish("14_recording_early_settlement_discounts_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Recording interest charged on overdue balances in Creditor's personal account (Credit entry)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    int_amt = r.randint(12, 35) * 100

    q_text = (
        f"**{supplier}** debited {biz}'s monthly statement with **{rand_fmt(int_amt)} interest on overdue account**. "
        f"The charge is contractually valid and was omitted from {biz}'s books. "
        f"What posting must be made to **{supplier}'s account in the Creditors Ledger**?"
    )

    options = [
        f"CREDIT {supplier}'s account with {rand_fmt(int_amt)} (increases the liability owed to the supplier).",
        f"DEBIT {supplier}'s account with {rand_fmt(int_amt)} (decreases the liability owed to the supplier).",
        f"Enter {rand_fmt(int_amt)} as a debit on the Creditors Reconciliation Statement only.",
        f"Credit Bank and Debit Interest Income with {rand_fmt(int_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Interest Charged on Overdue Account ({biz} / {supplier})**\n\n"
        f"- When a supplier charges us interest, the amount we owe them **increases**.\n"
        f"- Creditor accounts increase on the **Credit** side (+ Cr, - Dr).\n"
        f"- **Creditors Ledger Posting**: **Credit** {supplier}'s account with **{rand_fmt(int_amt)}**.\n"
        f"- (Corresponding debit: Interest Expense in the General Ledger)."
    )

    hints = make_hints(
        "Does interest charged by a supplier increase or decrease our debt?",
        "It increases our liability. Creditor accounts increase on the Credit side.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Interest of {rand_fmt(int_amt)} charged by supplier on statement", row1_a=f"+{rand_fmt(int_amt)} (Credit)", row1_b="No Effect")
    return finish("15_recording_interest_charged_on_overdue_balances_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Correcting undercast or overcast invoice amounts in Creditor's personal account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    correct_amt = 8700
    wrong_amt = 7800
    understatement = correct_amt - wrong_amt

    q_text = (
        f"An invoice of **{rand_fmt(correct_amt)}** from **{supplier}** was correctly billed on the supplier's statement, "
        f"but was erroneously entered in {biz}'s Creditors Journal (CJ) and posted to {supplier}'s account as **{rand_fmt(wrong_amt)}**. "
        f"How must this error be corrected in **{supplier}'s account in the Creditors Ledger**?"
    )

    options = [
        f"CREDIT {supplier}'s account with {rand_fmt(understatement)} (the difference needed to bring the recorded amount up to {rand_fmt(correct_amt)}).",
        f"DEBIT {supplier}'s account with {rand_fmt(understatement)}.",
        f"Enter {rand_fmt(understatement)} on the Creditors Reconciliation Statement as an outstanding invoice.",
        f"Reverse the entire transaction and request a new invoice from {supplier}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Understated Invoice in Creditors Ledger ({biz} / {supplier})**\n\n"
        f"- **Invoice Total**: ${rand_fmt(correct_amt)}$\n"
        f"- **Amount Entered**: ${rand_fmt(wrong_amt)}$ (Understated by ${rand_fmt(understatement)}$)\n"
        f"- Because the liability was understated by **{rand_fmt(understatement)}**, we must increase the debt.\n"
        f"- **Adjustment**: **Credit** {supplier}'s personal account with **{rand_fmt(understatement)}**.\n"
        f"- (Corresponding debit: Trading Stock in the General Ledger)."
    )

    hints = make_hints(
        "We recorded R7,800 instead of R8,700. Is our liability too high or too low?",
        "Our liability was understated by R900. To increase a creditor's balance, credit the account.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Invoice understated by {rand_fmt(understatement)} in CJ", row1_a=f"+{rand_fmt(understatement)} (Credit)", row1_b="No Effect")
    return finish("16_correcting_undercast_or_overcast_invoice_amounts_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Correcting wrong creditor posting: invoice for Supplier A mistakenly posted to Supplier B's account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    s1, _, _ = pick(r, SUPPLIER_NAMES)
    s2, _, _ = pick(r, [s for s in SUPPLIER_NAMES if s[0] != s1])
    amt = r.randint(6, 18) * 1000

    q_text = (
        f"In **{biz}**, an invoice of **{rand_fmt(amt)}** for merchandise purchased from **{s1}** was correctly entered in the Creditors Journal, "
        f"but was mistakenly posted to the personal account of **{s2}** in the Creditors Ledger. "
        f"How must this posting error be corrected in the subsidiary ledger?"
    )

    options = [
        f"DEBIT {s2}'s account with {rand_fmt(amt)} (removes incorrect liability), and CREDIT {s1}'s account with {rand_fmt(amt)} (records true liability). General Ledger Creditors Control is NOT adjusted.",
        f"Credit both {s1}'s account and {s2}'s account with {rand_fmt(amt)} in the Creditors Ledger and increase Creditors Control in the General Ledger.",
        f"Debit Creditors Control in the General Ledger with {rand_fmt(amt)} and Credit Bank with {rand_fmt(amt)} in the Cash Payments Journal.",
        f"Enter {rand_fmt(amt)} as an outstanding reconciling difference on the Creditors Reconciliation Statement for both suppliers indefinitely.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Misallocated Invoice Between Creditors ({biz})**\n\n"
        f"- **Analysis**:\n"
        f"  * The CJ column total was correct, so **Creditors Control in the General Ledger is 100% correct**.\n"
        f"  * Total of the Creditors List is also correct (+{rand_fmt(amt)} on {s2} instead of {s1}).\n"
        f"  * Only individual personal accounts within the subsidiary ledger are incorrect.\n"
        f"- **Internal Transfer in Creditors Ledger**:\n"
        f"  * **Debit {s2}** with **{rand_fmt(amt)}** $\\rightarrow$ removes incorrect credit.\n"
        f"  * **Credit {s1}** with **{rand_fmt(amt)}** $\\rightarrow$ records the liability where it belongs."
    )

    hints = make_hints(
        "How do you remove an incorrect credit from Supplier B and put it onto Supplier A?",
        "Debit Supplier B to remove the debt, and Credit Supplier A to establish the true debt.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=s1)
    return finish("17_correcting_wrong_creditor_posting_invoice_posted_to_wrong_supplier", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Correcting payment posted to debit of another supplier's account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    s1, _, _ = pick(r, SUPPLIER_NAMES)
    s2, _, _ = pick(r, [s for s in SUPPLIER_NAMES if s[0] != s1])
    pay_amt = r.randint(12, 28) * 1000

    q_text = (
        f"An EFT payment of **{rand_fmt(pay_amt)}** made to **{s1}** was correctly recorded in the Cash Payments Journal (CPJ) of **{biz}**, "
        f"but was mistakenly posted to the debit side of **{s2}'s account** in the Creditors Ledger. "
        f"What adjustment is required to rectify the subsidiary accounts of both suppliers?"
    )

    options = [
        f"CREDIT {s2}'s account with {rand_fmt(pay_amt)} (reverses incorrect debit), and DEBIT {s1}'s account with {rand_fmt(pay_amt)} (records payment where due).",
        f"Debit both {s1} and {s2} with {rand_fmt(pay_amt)}.",
        f"Credit Creditors Control in the GL with {rand_fmt(pay_amt)} and Debit Bank with {rand_fmt(pay_amt)}.",
        f"Request a refund of {rand_fmt(pay_amt)} from {s2}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Payment Posted to Wrong Creditor ({biz})**\n\n"
        f"- **Analysis**:\n"
        f"  * CPJ column total and GL Creditors Control are correct.\n"
        f"  * {s2}'s account was debited by mistake (their liability was reduced erroneously).\n"
        f"  * {s1}'s account was never debited (their liability remains overstated by {rand_fmt(pay_amt)}).\n"
        f"- **Correction in Creditors Ledger**:\n"
        f"  * **Credit {s2}** with **{rand_fmt(pay_amt)}** (reinstates their correct balance).\n"
        f"  * **Debit {s1}** with **{rand_fmt(pay_amt)}** (reflects the payment actually made to them)."
    )

    hints = make_hints(
        "Supplier B was debited by mistake, while Supplier A should have been debited.",
        "Credit Supplier B to cancel the wrong debit, and Debit Supplier A to record the payment.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=s1)
    return finish("18_correcting_payment_posted_to_debit_of_another_supplier", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Transposition errors in subsidiary creditors ledger postings (e.g. R4,560 entered as R4,650)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    d1 = r.randint(4, 8)
    d2 = d1 - r.randint(1, 3)
    val_correct = d1 * 1000 + d2 * 100
    val_wrong = d2 * 1000 + d1 * 100
    diff = abs(val_correct - val_wrong)

    q_text = (
        f"An invoice of **{rand_fmt(val_correct)}** from **{supplier}** was entered correctly in the Creditors Journal of **{biz}**, "
        f"but was posted to {supplier}'s personal account in the Creditors Ledger as **{rand_fmt(val_wrong)}**. "
        f"What is the amount of the error, and how should {supplier}'s account in the Creditors Ledger be adjusted?"
    )

    if val_wrong < val_correct:
        # Understated liability -> Credit difference
        correct_action = f"CREDIT {supplier}'s account with {rand_fmt(diff)} to bring the balance up to the true figure."
    else:
        # Overstated liability -> Debit difference
        correct_action = f"DEBIT {supplier}'s account with {rand_fmt(diff)} to reduce the balance down to the true figure."

    options = [
        correct_action,
        f"Adjust the Creditors Control Account in the General Ledger by {rand_fmt(diff)}.",
        f"Enter {rand_fmt(diff)} as an outstanding payment on the Bank Reconciliation Statement.",
        f"Request a credit note of {rand_fmt(diff)} from {supplier}.",
    ]
    ans_idx = 0

    worked = (
        f"**Transposition Error in Creditors Ledger ({biz} / {supplier})**\n\n"
        f"- **Correct Invoice**: ${rand_fmt(val_correct)}$\n"
        f"- **Amount Posted**: ${rand_fmt(val_wrong)}$\n"
        f"- **Variance**: $|{rand_fmt(val_correct)} - {rand_fmt(val_wrong)}| = \\mathbf{{{rand_fmt(diff)}}}$\n"
        f"- Notice that ${diff} \\div 9 = {diff // 9}$, confirming a textbook **transposition error**.\n"
        f"- **Corrective Action**: {correct_action}\n"
        f"- General Ledger Creditors Control is **not adjusted** because the journal was correct."
    )

    hints = make_hints(
        "Was the journal correct? If yes, only the subsidiary ledger account is adjusted.",
        "Calculate the difference between the two numbers and determine whether the liability was under- or over-stated.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("19_transposition_errors_in_subsidiary_creditors_ledger_postings", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Calculating corrected closing balance of the Creditor's account in the Creditors Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    pre_bal = r.randint(45, 75) * 1000
    omitted_inv = r.randint(5, 12) * 1000
    omitted_pay = r.randint(8, 18) * 1000
    disc = r.randint(6, 15) * 100

    corrected_bal = pre_bal + omitted_inv - omitted_pay - disc

    q_text = (
        f"The preliminary balance of **{supplier}** in the Creditors Ledger of **{biz}** is **{rand_fmt(pre_bal)} (Credit)** on 31 May. "
        f"Reconciliation against {supplier}'s statement reveals three unrecorded items:\n"
        f"  1. Invoice omitted from CJ: **{rand_fmt(omitted_inv)}**\n"
        f"  2. EFT payment omitted from CPJ: **{rand_fmt(omitted_pay)}**\n"
        f"  3. Settlement discount agreed to by supplier but omitted from books: **{rand_fmt(disc)}**\n\n"
        f"Calculate the **corrected closing balance** of {supplier}'s account in the Creditors Ledger."
    )

    options = [
        rand_fmt(corrected_bal),
        rand_fmt(corrected_bal + disc),
        rand_fmt(pre_bal + omitted_inv + omitted_pay),
        rand_fmt(corrected_bal - omitted_inv),
    ]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(corrected_bal + len(options) * 3500))
    ans_idx = options.index(rand_fmt(corrected_bal))

    worked = (
        f"**Corrected Creditor's Ledger Balance ({biz} / {supplier})**\n\n"
        f"- **Preliminary Credit Balance**: `{rand_fmt(pre_bal)}`\n"
        f"- **Add: Unrecorded Invoice (Credit)**: `+{rand_fmt(omitted_inv)}`\n"
        f"- **Less: Unrecorded Payment (Debit)**: `-{rand_fmt(omitted_pay)}`\n"
        f"- **Less: Settlement Discount (Debit)**: `-{rand_fmt(disc)}`\n"
        f"- **Corrected Balance**:\n"
        f"  $${rand_fmt(pre_bal)} + {rand_fmt(omitted_inv)} - {rand_fmt(omitted_pay)} - {rand_fmt(disc)} = \\mathbf{{{rand_fmt(corrected_bal)}}} \\text{{ (Credit)}}$$"
    )

    hints = make_hints(
        "Invoices increase what we owe (Credit +); payments and discounts decrease what we owe (Debit -).",
        f"Compute: {rand_fmt(pre_bal)} + {rand_fmt(omitted_inv)} - {rand_fmt(omitted_pay)} - {rand_fmt(disc)}.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, ledger_bal=corrected_bal)
    return finish("20_calculating_corrected_closing_balance_of_creditors_ledger_account", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: RECONCILIATION STATEMENT MECHANICS PART 1
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Purpose and format of the Creditor's Reconciliation Statement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)

    q_text = (
        f"Explain the primary purpose and structural format of the **Creditor's Reconciliation Statement** prepared by **{biz}** for supplier **{supplier}** at month-end."
    )

    options = [
        "It is an informal statement compiled by the business starting with the balance on the supplier's statement, adjusting for timing differences (payments/returns in transit) and supplier errors to prove agreement with the Creditors Ledger.",
        "It is a legally binding tax document sent to SARS to claim refund of Output VAT on credit purchases.",
        "It is an internal General Ledger account balanced with Balance c/d and b/d to calculate Cost of Sales.",
        "It is a statement compiled by the commercial bank detailing dishonoured cheques and overdraft fees.",
    ]
    ans_idx = 0

    worked = (
        f"**Format and Purpose of Creditor's Recon Statement ({biz})**\n\n"
        f"- **Who compiles it?**: Compiled by **our business** (not the supplier, and not the bank).\n"
        f"- **Starting Point**: Balance as per Creditor's Statement (Credit balance owed according to supplier).\n"
        f"- **Key Adjustments**:\n"
        f"  * **Plus (Credit)**: Invoices recorded in our CJ not yet on statement; supplier errors undercharging us.\n"
        f"  * **Less (Debit)**: Payments in CPJ not yet credited by supplier; debit notes in CAJ not yet credited; supplier errors overcharging us.\n"
        f"- **Ending Figure**: Must exactly equal the **Corrected Balance as per Creditors Ledger**."
    )

    hints = make_hints(
        "Who compiles the Creditors Reconciliation Statement? What does it start with?",
        "Our business compiles it, starting with the balance on the supplier's statement to explain why it differs from our ledger.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier)
    return finish("21_purpose_and_format_of_creditors_reconciliation_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Starting with Balance as per Creditor's Monthly Statement (Credit balance owed according to supplier)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    stmt_bal = r.randint(55, 95) * 1000

    q_text = (
        f"When compiling the Creditor's Reconciliation Statement for **{supplier}**, the bookkeeper of **{biz}** "
        f"takes the closing balance of **{rand_fmt(stmt_bal)}** from {supplier}'s monthly statement. "
        f"On which side (Debit or Credit) of the reconciliation statement is this starting balance entered, and why?"
    )

    options = [
        f"Credit column: According to {supplier}'s perspective, we owe them {rand_fmt(stmt_bal)}, which represents a credit liability from the business's viewpoint.",
        f"Debit column: All balances on external statements must be debited immediately to cancel existing liabilities.",
        f"It is not entered; reconciliation statements only list discrepancies and never starting balances.",
        f"Either column randomly, provided the final balancing total equals zero.",
    ]
    ans_idx = 0

    worked = (
        f"**Starting Balance on Creditors Recon Statement ({biz} / {supplier})**\n\n"
        f"- **Dual Perspective Rule**:\n"
        f"  * {supplier}'s statement shows a **Debit balance** of {rand_fmt(stmt_bal)} (they see us as a debtor/asset).\n"
        f"  * In our reconciliation statement, we adopt our liability perspective: we owe {supplier} $\\rightarrow$ **Credit column**.\n"
        f"- **Reconciliation Layout**:\n"
        f"  * *Balance as per Creditor's Statement*: **{rand_fmt(stmt_bal)} (Credit)**\n"
        f"  * Any items that increase what we owe go to the **Credit column**; items that decrease what we owe go to the **Debit column**."
    )

    hints = make_hints(
        "Does the statement balance represent an amount we owe to the supplier?",
        "Yes, from our perspective an amount owed is a liability, placed in the Credit column.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, stmt_bal=stmt_bal)
    return finish("22_starting_with_balance_as_per_creditors_monthly_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Invoices in Creditors Journal not yet on statement (Credit entry on reconciliation statement)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    inv_amt = r.randint(6, 18) * 1000

    q_text = (
        f"Invoice 904 for **{rand_fmt(inv_amt)}** was recorded in {biz}'s Creditors Journal on 29 May and posted to {supplier}'s ledger account. "
        f"However, {supplier}'s statement was compiled on 25 May and does not include Invoice 904. "
        f"How must Invoice 904 be entered on the Creditor's Reconciliation Statement at 31 May?"
    )

    options = [
        f"Enter in the CREDIT column (+{rand_fmt(inv_amt)}), as it represents a valid purchase that increases the balance owed according to the statement.",
        f"Enter in the DEBIT column (-{rand_fmt(inv_amt)}), reducing the balance owed to the supplier.",
        f"Deduct {rand_fmt(inv_amt)} from {supplier}'s account in the Creditors Ledger.",
        f"Cancel the invoice in the Creditors Journal and re-issue it in June.",
    ]
    ans_idx = 0

    worked = (
        f"**Invoices Not Yet on Statement ({biz} / {supplier})**\n\n"
        f"- **Status in Our Books**:\n"
        f"  * Invoice 904 was already recorded in CJ and credited to {supplier}'s account in our Creditors Ledger.\n"
        f"- **Status on Supplier Statement**:\n"
        f"  * The statement was printed on 25 May, missing the invoice issued on 29 May.\n"
        f"- **Reconciliation Treatment**:\n"
        f"  * On the **Creditors Reconciliation Statement**, enter: *Invoice 904 not on statement* $\\rightarrow$ **Credit column: {rand_fmt(inv_amt)}**.\n"
        f"  * This increases the supplier's statement balance towards our ledger balance."
    )

    hints = make_hints(
        "Does an unrecorded purchase invoice increase or decrease the debt on the supplier's statement?",
        "It increases the debt. Enter in the Credit column on the Reconciliation Statement.",
        worked,
    )

    d_spec = build_creditors_cycle_timeline_svg(r, firm_name=biz, supplier_name=supplier)
    return finish("23_invoices_in_creditors_journal_not_yet_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Debit notes / returns in Creditors Allowances Journal not yet on statement (Debit entry on recon)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    dn_amt = r.randint(20, 60) * 100

    q_text = (
        f"Debit Note 312 for **{rand_fmt(dn_amt)}** (merchandise returned) was entered in {biz}'s Creditors Allowances Journal on 30 April. "
        f"The statement from **{supplier}** dated 30 April does not reflect any credit note for these returned goods. "
        f"Where and how is Debit Note 312 entered on the Creditor's Reconciliation Statement?"
    )

    options = [
        f"Enter in the DEBIT column (-{rand_fmt(dn_amt)}), reducing the balance owed per the supplier statement.",
        f"Enter in the CREDIT column (+{rand_fmt(dn_amt)}), increasing the balance owed per the supplier statement.",
        f"Credit {supplier}'s personal account in the Creditors Ledger with {rand_fmt(dn_amt)}.",
        f"Debit Bank and Credit Creditors Control in the Cash Payments Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Debit Note Not Yet on Statement ({biz} / {supplier})**\n\n"
        f"- **Why Debit column?**:\n"
        f"  * Returning goods reduces what we owe the supplier.\n"
        f"  * Because {supplier}'s statement has not yet deducted this return, the statement balance is too high.\n"
        f"  * We adjust the statement downwards by placing **Debit Note 312 in the DEBIT column: {rand_fmt(dn_amt)}**."
    )

    hints = make_hints(
        "Returning goods reduces what we owe. If the supplier's statement hasn't deducted it yet, how do we adjust their total?",
        "Deduct it on the Reconciliation Statement by entering it in the Debit column.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row2_desc=f"Debit Note 312 for {rand_fmt(dn_amt)} not on statement", row2_a="No Effect (in CAJ)", row2_b=f"-{rand_fmt(dn_amt)} (Debit)")
    return finish("24_debit_notes_returns_in_caj_not_yet_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Payments in Cash Payments Journal not yet on statement (Debit entry on recon)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    pay_amt = r.randint(14, 32) * 1000

    q_text = (
        f"On 31 July, **{biz}** processed an electronic payment of **{rand_fmt(pay_amt)}** to **{supplier}**, recorded in the CPJ. "
        f"The statement from {supplier} was closed off on 27 July and does not reflect this payment. "
        f"How is this outstanding payment entered on the Creditor's Reconciliation Statement?"
    )

    options = [
        f"Enter in the DEBIT column (-{rand_fmt(pay_amt)}), as a deduction from the balance shown on the supplier statement.",
        f"Enter in the CREDIT column (+{rand_fmt(pay_amt)}), as an addition to the supplier statement.",
        f"Credit Bank and Debit Sales in the Cash Receipts Journal.",
        f"Do not record it on the reconciliation statement because uncredited payments are ignored until next month.",
    ]
    ans_idx = 0

    worked = (
        f"**Payment Not Yet on Statement ({biz} / {supplier})**\n\n"
        f"- **Reconciliation Adjustment**:\n"
        f"  * The statement balance reflects the debt *before* our payment was made.\n"
        f"  * To reconcile the statement with our ledger, we must show that {rand_fmt(pay_amt)} has been paid.\n"
        f"  * Entry on Creditor's Recon Statement: *Payment not on statement* $\\rightarrow$ **DEBIT column: {rand_fmt(pay_amt)}**.\n"
        f"- Our internal books are **already correct**."
    )

    hints = make_hints(
        "Does paying cash reduce what the supplier can claim from us?",
        "Yes, payments reduce the claim. Enter in the Debit column on the Reconciliation Statement.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, outstanding_pay=pay_amt)
    return finish("25_payments_in_cash_payments_journal_not_yet_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_definition_and_purpose_of_creditors_reconciliation": arch_01,
    "02_dual_perspective_creditors_ledger_vs_supplier_statement": arch_02,
    "03_causes_of_differences_timing_vs_business_vs_supplier_errors": arch_03,
    "04_timing_difference_invoices_not_yet_received": arch_04,
    "05_timing_difference_payments_not_yet_credited_on_statement": arch_05,
    "06_timing_difference_debit_notes_returns_not_yet_credited": arch_06,
    "07_trade_discount_omitted_or_calculated_incorrectly_in_cj": arch_07,
    "08_early_settlement_discount_granted_on_statement_omitted_in_cpj": arch_08,
    "09_interest_charged_by_supplier_on_overdue_accounts": arch_09,
    "10_transport_delivery_charges_freight_omitted_in_business_journal": arch_10,
    "11_recording_unrecorded_supplier_invoices_in_creditors_ledger": arch_11,
    "12_recording_unrecorded_debit_notes_returns_in_creditors_ledger": arch_12,
    "13_recording_unrecorded_electronic_payments_eft_in_creditors_ledger": arch_13,
    "14_recording_early_settlement_discounts_in_creditors_ledger": arch_14,
    "15_recording_interest_charged_on_overdue_balances_in_creditors_ledger": arch_15,
    "16_correcting_undercast_or_overcast_invoice_amounts_in_creditors_ledger": arch_16,
    "17_correcting_wrong_creditor_posting_invoice_posted_to_wrong_supplier": arch_17,
    "18_correcting_payment_posted_to_debit_of_another_supplier": arch_18,
    "19_transposition_errors_in_subsidiary_creditors_ledger_postings": arch_19,
    "20_calculating_corrected_closing_balance_of_creditors_ledger_account": arch_20,
    "21_purpose_and_format_of_creditors_reconciliation_statement": arch_21,
    "22_starting_with_balance_as_per_creditors_monthly_statement": arch_22,
    "23_invoices_in_creditors_journal_not_yet_on_statement": arch_23,
    "24_debit_notes_returns_in_caj_not_yet_on_statement": arch_24,
    "25_payments_in_cash_payments_journal_not_yet_on_statement": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

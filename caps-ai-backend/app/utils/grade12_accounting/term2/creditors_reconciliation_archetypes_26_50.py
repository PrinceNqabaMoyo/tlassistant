"""Grade 12 Accounting Term 2 Topic 10: Reconciliations (Creditors Reconciliation).
Archetypes 26 through 50 (Pillars 3, 4, 5 & 6: Statement Errors, Reconciling Schedules, Internal Control, and Master Cases).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.term2.creditors_reconciliation_common import (
    make_reconciliation_question,
    num_fmt,
    rand_fmt,
)


def _b26_statement_error_credit_note_omitted(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Cape Timber", "Natal Plastics", "Pretoria Brickworks"])
    amount = rng.choice([2_600, 3_400, 4_800, 5_500])
    prompt = (
        f"Goods valued at {rand_fmt(amount)} were returned to {supplier}, and {supplier} acknowledged receipt. "
        f"However, the monthly statement from {supplier} omitted the credit note. "
        "Where must this correction be entered during reconciliation?"
    )
    correct = f"On the Creditors Reconciliation Statement: Enter {rand_fmt(amount)} in the Credit column (deduct from statement balance)"
    distractors = [
        f"In the Creditors Ledger: Credit {supplier}'s account with {rand_fmt(amount)}",
        f"On the Creditors Reconciliation Statement: Enter {rand_fmt(amount)} in the Debit column (add to statement balance)",
        f"In the General Journal: Debit Bad Debts with {rand_fmt(amount)}",
    ]
    sol = [
        f"1. Our business correctly recorded the return in the Creditors Allowances Journal and debited {supplier}.",
        f"2. The supplier omitted the credit note from their statement.",
        f"3. On the Creditors Reconciliation Statement, enter {rand_fmt(amount)} in the Credit column (reducing the statement balance).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The error is on the supplier's statement.",
        "Credit notes reduce the amount we owe.",
        "Deduct on the Creditors Reconciliation Statement (Credit column).",
    ]
    return make_reconciliation_question(
        "26_statement_error_credit_note_omitted_by_supplier",
        "Credit Note Omitted on Creditor Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 80_000, 0, amount, 80_000 - amount),
        misconception_tags=["credit_note_omitted_on_statement", "recon_statement_credit_column"],
    )


def _b27_statement_error_duplicate_charge(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Afrox Gases", "Sasol Solvents", "Omnia Nutriology"])
    invoice_val = rng.choice([7_200, 9_500, 11_400, 13_800])
    prompt = (
        f"On the monthly statement from {supplier}, Invoice #652 for {rand_fmt(invoice_val)} was erroneously listed twice. "
        "How should this duplicate charge be treated in the creditors reconciliation?"
    )
    correct = (
        f"Enter {rand_fmt(invoice_val)} in the Credit column of the Creditors Reconciliation Statement "
        f"(deduct from the statement balance); no entry is made in our Creditors Ledger"
    )
    distractors = [
        f"Credit {supplier}'s account in our Creditors Ledger with {rand_fmt(invoice_val)}",
        f"Enter {rand_fmt(invoice_val)} in the Debit column of the Creditors Reconciliation Statement",
        f"Debit Bank and credit Creditors Control with {rand_fmt(invoice_val)} in CPJ",
    ]
    sol = [
        f"1. The supplier duplicated the invoice on their statement, artificially overstating their balance by {rand_fmt(invoice_val)}.",
        f"2. Our business's Creditors Ledger recorded the invoice only once and is completely accurate.",
        f"3. On the Creditors Reconciliation Statement: Enter {rand_fmt(invoice_val)} in the Credit column to remove the duplicate charge.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The creditor made an error by listing the same invoice twice.",
        "Our ledger is correct and requires zero adjustment.",
        "Deduct the duplicate charge on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "27_statement_error_duplicate_charge_for_same_invoice",
        "Duplicate Invoice on Creditor Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 70_000, 0, invoice_val, 70_000 - invoice_val),
        misconception_tags=["duplicate_invoice_statement_error", "protecting_ledger_from_statement_duplicates"],
    )


def _b28_statement_error_undercharged_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Consol Glass", "Nampak Can", "Mondi Pulp"])
    undercharge = rng.choice([1_500, 2_200, 3_000, 4_100])
    prompt = (
        f"{supplier} undercharged our business by {rand_fmt(undercharge)} on Invoice #310 due to an incorrect unit price calculation. "
        f"{supplier} issued a supplementary debit note / invoice for {rand_fmt(undercharge)}, which our buying department verified and accepted. "
        "What is the required recording in our books?"
    )
    correct = f"Credit {supplier}'s account in the Creditors Ledger (and Creditors Control) with {rand_fmt(undercharge)}"
    distractors = [
        f"Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(undercharge)}",
        f"Deduct {rand_fmt(undercharge)} on the Creditors Reconciliation Statement",
        f"Credit Bank with {rand_fmt(undercharge)} in the Cash Receipts Journal",
    ]
    sol = [
        f"1. Because our buying department accepted the legitimate price correction, we owe the supplier an additional {rand_fmt(undercharge)}.",
        f"2. In the Creditors Journal: Record the supplementary invoice and credit {supplier}'s account with {rand_fmt(undercharge)}.",
        f"3. This properly raises our liability to the supplier.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An accepted price undercharge increases what we owe.",
        "Credit the supplier's account in the Creditors Ledger.",
        "Debit Trading Stock / Purchases with the price difference.",
    ]
    return make_reconciliation_question(
        "28_statement_error_creditor_undercharged_unit_price",
        "Accepted Price Undercharge Adjustment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Price Undercharge", undercharge, undercharge),
        misconception_tags=["accepted_price_adjustment", "supplementary_invoice_credit"],
    )


def _b29_statement_error_overcharged_price(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Delta Fasteners", "Pioneer Grain", "Illovo Distribution"])
    overcharge = rng.choice([1_800, 2_500, 3_200, 4_500])
    prompt = (
        f"{supplier} overcharged our business by {rand_fmt(overcharge)} on Invoice #405 by billing R120 per unit instead of the agreed contract price of R100. "
        f"Our business recorded the invoice at the contract price in our CJ. {supplier} has promised to issue a credit note for {rand_fmt(overcharge)}. "
        "How is this discrepancy treated on the Creditors Reconciliation Statement?"
    )
    correct = (
        f"Enter {rand_fmt(overcharge)} in the Credit column of the Creditors Reconciliation Statement "
        f"(deduct from the statement balance) as credit note to be received"
    )
    distractors = [
        f"Enter {rand_fmt(overcharge)} in the Debit column of the Creditors Reconciliation Statement",
        f"Credit {supplier}'s account in our Creditors Ledger with {rand_fmt(overcharge)}",
        f"Debit Bank with {rand_fmt(overcharge)} in the CPJ",
    ]
    sol = [
        f"1. Our business recorded the correct contract amount in the Creditors Ledger.",
        f"2. The supplier's statement balance is {rand_fmt(overcharge)} too high due to the price overcharge.",
        f"3. On the Creditors Reconciliation Statement: Enter {rand_fmt(overcharge)} in the Credit column to bring their statement into line with our correct ledger.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Our ledger recorded the true contract price.",
        "The supplier's statement is overstated by the overcharge.",
        "Deduct the overcharge on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "29_statement_error_creditor_overcharged_unit_price",
        "Price Overcharge on Supplier Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 85_000, 0, overcharge, 85_000 - overcharge),
        misconception_tags=["price_overcharge_recon_deduction", "credit_note_pending_entry"],
    )


def _b30_classification_matrix(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Match the transaction with its correct reconciliation placement:\n"
        "Transaction: 'An EFT payment made to a supplier on 31 August was recorded in the CPJ, but does not appear on the monthly statement dated 26 August.'\n"
        "Where should this transaction be recorded?"
    )
    correct = "Creditors Reconciliation Statement: Credit column (deduct from statement balance)"
    distractors = [
        "Creditors Ledger: Debit the supplier's account",
        "Creditors Ledger: Credit the supplier's account",
        "Creditors Reconciliation Statement: Debit column (add to statement balance)",
    ]
    sol = [
        "1. The business already recorded the payment in the CPJ and debited the Creditors Ledger.",
        "2. The creditor's statement has a cutoff date of 26 August, so the payment is in transit.",
        "3. Therefore, it is placed on the Creditors Reconciliation Statement in the Credit column (deduct from statement balance).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The ledger was already updated when the payment was made.",
        "The statement is missing the payment due to timing.",
        "Enter in the Credit column of the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "30_classification_matrix_ledger_vs_recon_statement",
        "Reconciliation Placement Classification Matrix",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Placement Decision", 100, 100),
        misconception_tags=["reconciliation_classification_matrix", "placement_decision_logic"],
    )


def _b31_recon_statement_outstanding_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Zenith Paints", "Apex Plastics", "Titan Steel"])
    stmt_bal = rng.choice([80_000, 95_000, 110_000, 125_000])
    payment_in_transit = rng.choice([15_000, 22_000, 28_000, 35_000])
    adjusted_stmt = stmt_bal - payment_in_transit
    prompt = (
        f"The monthly statement of account from {supplier} shows a debit closing balance of {rand_fmt(stmt_bal)}. "
        f"An EFT payment of {rand_fmt(payment_in_transit)} sent by the business on the last day of the month is in transit. "
        "Assuming no other differences, calculate the adjusted statement balance on the Creditors Reconciliation Statement."
    )
    correct = rand_fmt(adjusted_stmt)
    distractors = [
        rand_fmt(stmt_bal + payment_in_transit),
        rand_fmt(adjusted_stmt - 5_000),
        rand_fmt(stmt_bal),
    ]
    sol = [
        f"1. Statement starting balance: {rand_fmt(stmt_bal)}.",
        f"2. Less: Outstanding payment in transit: -{rand_fmt(payment_in_transit)}.",
        f"3. Adjusted Statement Balance = {rand_fmt(stmt_bal)} - {rand_fmt(payment_in_transit)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Payments in transit reduce the balance owed on the statement.",
        "Statement Balance - Payment in Transit = Adjusted Statement Balance.",
        f"Subtract {rand_fmt(payment_in_transit)} from {rand_fmt(stmt_bal)}.",
    ]
    return make_reconciliation_question(
        "31_compiling_creditors_recon_statement_outstanding_payments",
        "Compiling Reconciliation: Outstanding Payments",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, stmt_bal, payment_in_transit, 0, adjusted_stmt),
        misconception_tags=["outstanding_payment_deduction", "recon_statement_math"],
    )


def _b32_recon_statement_outstanding_returns(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Golden Harvest", "Kalahari Salt", "Oasis Beverages"])
    stmt_bal = rng.choice([70_000, 85_000, 92_000, 105_000])
    return_val = rng.choice([3_400, 4_800, 5_600, 6_900])
    adjusted_stmt = stmt_bal - return_val
    prompt = (
        f"The statement received from {supplier} reflects a balance of {rand_fmt(stmt_bal)}. "
        f"Goods returned under Debit Note #12 for {rand_fmt(return_val)} were dispatched on 30 September "
        "and do not appear on the statement. "
        "Calculate the adjusted balance on the Creditors Reconciliation Statement."
    )
    correct = rand_fmt(adjusted_stmt)
    distractors = [
        rand_fmt(stmt_bal + return_val),
        rand_fmt(adjusted_stmt + 2_000),
        rand_fmt(stmt_bal),
    ]
    sol = [
        f"1. Balance as per statement: {rand_fmt(stmt_bal)}.",
        f"2. Less: Debit note / returns in transit: -{rand_fmt(return_val)}.",
        f"3. Adjusted Statement Balance = {rand_fmt(stmt_bal)} - {rand_fmt(return_val)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Returns in transit reduce the creditor's claim on the statement.",
        "Deduct the return from the statement balance.",
        f"{rand_fmt(stmt_bal)} - {rand_fmt(return_val)} = Adjusted Balance.",
    ]
    return make_reconciliation_question(
        "32_compiling_creditors_recon_statement_outstanding_returns",
        "Compiling Reconciliation: Outstanding Returns",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, stmt_bal, 0, return_val, adjusted_stmt),
        misconception_tags=["outstanding_returns_deduction", "returns_in_transit_subtraction"],
    )


def _b33_calc_corrected_ledger_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Natal Engineering", "Vaal Foundry", "Pretoria Tooling"])
    provisional_bal = rng.choice([60_000, 72_000, 85_000, 94_000])
    omitted_inv = rng.choice([5_400, 7_200, 8_600])
    discount_omitted = rng.choice([800, 1_200, 1_500])
    interest_charged = rng.choice([650, 950, 1_100])
    corrected_bal = provisional_bal + omitted_inv - discount_omitted + interest_charged
    prompt = (
        f"Before reconciliation, the Creditors Ledger account of {supplier} had a credit balance of {rand_fmt(provisional_bal)}. "
        "The following differences must be corrected in the ledger:\n"
        f"• An omitted credit purchase invoice: {rand_fmt(omitted_inv)}\n"
        f"• An unrecorded prompt settlement discount received: {rand_fmt(discount_omitted)}\n"
        f"• Overdue interest charged by {supplier}: {rand_fmt(interest_charged)}\n"
        f"Calculate the corrected credit balance of {supplier}'s account in the Creditors Ledger."
    )
    correct = rand_fmt(corrected_bal)
    distractors = [
        rand_fmt(provisional_bal - omitted_inv + discount_omitted - interest_charged),
        rand_fmt(provisional_bal + omitted_inv + discount_omitted + interest_charged),
        rand_fmt(corrected_bal - 2_000),
    ]
    sol = [
        f"1. Provisional credit balance: {rand_fmt(provisional_bal)}.",
        f"2. Add omitted purchase invoice: +{rand_fmt(omitted_inv)}.",
        f"3. Subtract discount received: -{rand_fmt(discount_omitted)}.",
        f"4. Add interest charged: +{rand_fmt(interest_charged)}.",
        f"5. Corrected Ledger Balance = {rand_fmt(provisional_bal)} + {rand_fmt(omitted_inv)} - {rand_fmt(discount_omitted)} + {rand_fmt(interest_charged)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Invoices and interest increase liability (+).",
        "Discounts received reduce liability (-).",
        "Balance = Provisional + Invoice - Discount + Interest.",
    ]
    return make_reconciliation_question(
        "33_calculating_corrected_creditors_ledger_account_balance",
        "Calculating Corrected Creditors Ledger Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, provisional_bal, corrected_bal),
        misconception_tags=["creditors_ledger_reconciliation_math", "interest_invoice_discount_netting"],
    )


def _b34_calc_corrected_statement_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Highveld Packaging", "Lowveld Citrus", "Karoo Meats"])
    statement_bal = rng.choice([90_000, 105_000, 118_000, 130_000])
    payment_in_transit = rng.choice([18_000, 24_000, 31_000])
    return_in_transit = rng.choice([2_500, 3_800, 4_600])
    erroneous_debit = rng.choice([4_200, 5_500, 6_100])
    corrected_stmt = statement_bal - payment_in_transit - return_in_transit - erroneous_debit
    prompt = (
        f"The monthly statement of {supplier} shows a debit balance of {rand_fmt(statement_bal)}.\n"
        "Audit findings for the reconciliation statement:\n"
        f"• EFT payment made on 31 October in transit: {rand_fmt(payment_in_transit)}\n"
        f"• Returns under Debit Note #52 in transit: {rand_fmt(return_in_transit)}\n"
        f"• Invoice #{rng.randint(800, 899)} for {rand_fmt(erroneous_debit)} erroneously charged to our account by {supplier}\n"
        "Calculate the final corrected balance on the Creditors Reconciliation Statement."
    )
    correct = rand_fmt(corrected_stmt)
    distractors = [
        rand_fmt(statement_bal - payment_in_transit - return_in_transit + erroneous_debit),
        rand_fmt(statement_bal + payment_in_transit + return_in_transit - erroneous_debit),
        rand_fmt(corrected_stmt + 3_000),
    ]
    sol = [
        f"1. Starting statement balance: {rand_fmt(statement_bal)}.",
        f"2. Less payment in transit: -{rand_fmt(payment_in_transit)}.",
        f"3. Less return in transit: -{rand_fmt(return_in_transit)}.",
        f"4. Less erroneous invoice belonging to another client: -{rand_fmt(erroneous_debit)}.",
        f"5. Corrected Statement Balance = {rand_fmt(statement_bal)} - {rand_fmt(payment_in_transit)} - {rand_fmt(return_in_transit)} - {rand_fmt(erroneous_debit)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Payments in transit reduce the balance owed.",
        "Returns in transit reduce the balance owed.",
        "An erroneous invoice incorrectly charged must be deducted from the statement.",
    ]
    return make_reconciliation_question(
        "34_calculating_corrected_creditor_statement_balance",
        "Calculating Corrected Creditor Statement Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, statement_bal, payment_in_transit, return_in_transit, corrected_stmt),
        misconception_tags=["multi_item_statement_reconciliation", "erroneous_charge_deduction"],
    )


def _b35_reconciling_both_records_to_common_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Anchor Yeast", "Safari Dried Fruit", "Bokomo Foods"])
    common_agreed = rng.choice([65_000, 78_000, 89_000, 102_000])
    prompt = (
        f"After all internal bookkeeping adjustments were made to the Creditors Ledger account of {supplier}, "
        f"the corrected ledger balance is {rand_fmt(common_agreed)} (Credit). "
        "What must the final reconciled balance on the Creditors Reconciliation Statement equal "
        "if the reconciliation is completely successful and free of errors?"
    )
    correct = f"Exactly {rand_fmt(common_agreed)} (Debit), agreeing perfectly with the corrected ledger balance"
    distractors = [
        f"Zero (R0), because all trade debts must be settled in full at month-end",
        f"R{common_agreed * 2:n}, reflecting the combined total of both records",
        f"The unadjusted opening balance of {rand_fmt(common_agreed - 10_000)}",
    ]
    sol = [
        f"1. The entire objective of a creditors reconciliation is to bring the two independent records into exact mathematical agreement.",
        f"2. Our Creditors Ledger records what we owe the supplier ({rand_fmt(common_agreed)} Credit).",
        f"3. The adjusted Creditors Reconciliation Statement must reflect the identical amount claimed by the supplier ({rand_fmt(common_agreed)} Debit).",
        f"4. This proves that all timing differences, omissions, and errors have been accounted for.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The reconciled statement balance must equal the corrected ledger balance.",
        "Our credit balance equals their debit balance.",
        "Both records agree at {rand_fmt(common_agreed)}.",
    ]
    return make_reconciliation_question(
        "35_reconciling_both_records_to_common_agreed_balance",
        "Agreement of Ledger and Statement Balances",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Reconciled Agreement", common_agreed, common_agreed),
        misconception_tags=["reconciliation_equilibrium_objective", "common_agreed_balance_equality"],
    )


def _b36_internal_control_monthly_recon_before_payment(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Why is it an essential internal control policy for the financial director to insist that a monthly "
        "creditors reconciliation be performed and verified BEFORE any supplier payments or EFT runs are authorized?"
    )
    correct = "To ensure payments are made only for valid, received goods, taking advantage of discounts and preventing overpayments, duplicate payments, or paying fraudulent invoices"
    distractors = [
        "To allow the business to delay payment indefinitely without legal consequences",
        "To automatically generate the company's annual provisional tax assessment",
        "To eliminate the need for maintaining an inventory control register",
    ]
    sol = [
        "1. Reconciling prior to payment catches errors (e.g. duplicate invoices, wrong prices, omitted returns).",
        "2. It verifies that prompt settlement discounts are claimed within terms.",
        "3. It prevents paying fictitious vendors or transferring funds based on fraudulent supplier banking changes.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Reconciliations verify the validity and accuracy of amounts owed before cash leaves the business.",
        "This prevents overpayments and fraud.",
        "It protects company liquidity and claims entitled discounts.",
    ]
    return make_reconciliation_question(
        "36_internal_control_monthly_reconciliation_before_payment",
        "Internal Control: Monthly Reconciliation Before Payment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Pre-Payment Verification", 100, 100),
        misconception_tags=["pre_payment_reconciliation_control", "cash_outflow_protection"],
    )


def _b37_three_way_matching(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "What is the 'Three-Way Match' internal control procedure in corporate trade payables management, "
        "and which three source documents must be compared before an invoice is approved for recording and payment?"
    )
    correct = "Matching the Purchase Order (authorisation of order), Goods Received Note / Delivery Note (proof of receipt), and Supplier Invoice (pricing and terms)"
    distractors = [
        "Matching the Cash Book, Bank Statement, and Petty Cash Voucher",
        "Matching the Share Register, Dividend Declaration, and SARS Tax Assessment",
        "Matching the Customer Statement, Sales Journal, and Deposit Slip",
    ]
    sol = [
        "1. Purchase Order (PO): Proves goods were officially requested and authorized.",
        "2. Goods Received Note (GRN): Proves physical quantity and condition of goods received in the warehouse.",
        "3. Supplier Invoice: Proves quantities, agreed contract prices, and credit terms billed by vendor.",
        "4. A three-way match guarantees the business only pays for what was authorized and actually received.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Three-way match connects procurement, receiving, and billing.",
        "Purchase Order + Goods Received Note + Supplier Invoice.",
        "This prevents paying for unauthorized or unreceived goods.",
    ]
    return make_reconciliation_question(
        "37_internal_control_purchase_order_grn_invoice_three_way_match",
        "Internal Control: Three-Way Matching Procedure",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Three-Way Match", 100, 100),
        misconception_tags=["three_way_match_internal_control", "procurement_verification_documents"],
    )


def _b38_prevention_duplicate_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which internal control rule is most effective in preventing the accidental duplicate payment of supplier invoices?"
    )
    correct = "Making payments strictly from verified original invoices stamped 'PAID' with the EFT batch number, and never paying directly from monthly supplier statements"
    distractors = [
        "Paying all suppliers in physical cash rather than through electronic bank transfers",
        "Allowing individual store clerks to authorize payments up to R50 000 without management review",
        "Filing invoices alphabetically without assigning unique sequential internal voucher numbers",
    ]
    sol = [
        "1. Paying directly from monthly statements frequently causes duplicate payments if invoices on the statement were already paid individually.",
        "2. Stamping original invoices 'PAID' alongside the EFT batch reference prevents the invoice from being processed a second time.",
        "3. System checks blocking identical invoice numbers and amounts further reinforce this control.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Never pay from statements; pay only from original invoices.",
        "Stamp invoices 'PAID' with payment reference.",
        "This stops invoices being paid twice.",
    ]
    return make_reconciliation_question(
        "38_internal_control_prevention_of_duplicate_payments",
        "Internal Control: Prevention of Duplicate Payments",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Duplicate Payment Prevention", 100, 100),
        misconception_tags=["duplicate_payment_prevention", "statement_payment_prohibition"],
    )


def _b39_prevention_fictitious_suppliers(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A forensic audit discovered that an accounts payable clerk created a fictitious supplier in the accounting software "
        "and diverted corporate funds into their personal bank account. "
        "Which internal control failure allowed this fraud to happen?"
    )
    correct = "Lack of segregation of duties: the clerk had unrestricted authority to create new suppliers on the master vendor list and process payment vouchers"
    distractors = [
        "The company failed to maintain a petty cash imprest balance",
        "The company did not write off bad debts at the end of the previous financial year",
        "The sales department failed to meet its monthly credit sales target",
    ]
    sol = [
        "1. Creating master supplier records must be strictly separated from processing payment vouchers.",
        "2. Adding a vendor to the Approved Supplier Master List requires independent vetting (CIPC registration, tax clearance, bank confirmation letter) and senior executive sign-off.",
        "3. If a clerk can add vendors and approve payments, phantom vendor fraud is inevitable.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Segregation of duties separates vendor creation from payment processing.",
        "Approved vendor master list must be restricted to independent senior managers.",
        "Clerks must not have dual authority.",
    ]
    return make_reconciliation_question(
        "39_internal_control_prevention_of_fictitious_suppliers",
        "Internal Control: Prevention of Fictitious Suppliers",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Vendor Fraud Prevention", 100, 100),
        misconception_tags=["fictitious_supplier_fraud", "vendor_master_list_segregation"],
    )


def _b40_prevention_fraudulent_eft_changes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "An accounts department received an email claiming to be from a major supplier requesting an urgent change "
        "of banking details for future EFT payments. "
        "What strict verification protocol must the business enforce before updating any supplier banking details?"
    )
    correct = "Perform an independent verbal call-back confirmation to an established, verified telephone number of the supplier's financial director, supported by a stamped bank confirmation letter"
    distractors = [
        "Reply directly to the email asking the sender to confirm that the bank change is legitimate",
        "Immediately change the banking details to prevent delays in goods deliveries",
        "Make a small test payment of R10 000 and wait to see if anyone complains",
    ]
    sol = [
        "1. Business Email Compromise (BEC) and fake banking detail changes are a major cybercrime risk in South Africa.",
        "2. Staff must never rely on email requests or phone numbers provided in the request email itself.",
        "3. Independent call-back verification to known executive contacts plus a bank confirmation letter is mandatory.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Never reply to the email or use phone numbers inside the suspicious request.",
        "Perform independent verbal call-back to verified established contacts.",
        "Require stamped bank confirmation letters.",
    ]
    return make_reconciliation_question(
        "40_internal_control_prevention_of_fraudulent_eft_banking_changes",
        "Internal Control: Prevention of Fraudulent Banking Detail Changes",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Cyber Fraud Defense", 100, 100),
        misconception_tags=["eft_banking_change_protocol", "bec_fraud_prevention"],
    )


def _b41_cash_flow_liquidity_discounts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Cape Wire", "Natal Timber", "Transvaal Metals"])
    inv_val = 100_000
    disc_pct = 5
    disc_val = 5_000
    prompt = (
        f"{supplier} offers credit terms of '5% 30 days, net 60 days' on an invoice of {rand_fmt(inv_val)}. "
        "The financial manager has surplus cash earning 8% annual interest in a call deposit. "
        "Advise the manager on whether to take the 5% prompt settlement discount or pay at 60 days."
    )
    correct = (
        f"Take the discount: saving {rand_fmt(disc_val)} (5%) by paying 30 days early equates to an annualized return of approximately 60%, "
        "which far exceeds the 8% earned on the call deposit"
    )
    distractors = [
        f"Decline the discount: holding cash in the call deposit earns {rand_fmt(disc_val)} every month",
        "Pay at 90 days to maximize working capital regardless of credit terms or supplier relations",
        "Decline the discount because discounts received are subject to a 50% penalty tax by SARS",
    ]
    sol = [
        f"1. Prompt settlement discount = 5% for paying 30 days earlier than the 60-day due date.",
        f"2. Annualized equivalent rate ≈ (5% / 95%) × (365 / 30) ≈ 64.0% per annum.",
        f"3. Earning an effective 64% by paying early vastly outperforms the 8% call deposit return.",
        f"4. Taking the discount improves net profit and maintains excellent supplier creditworthiness.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Calculate the annualized return of taking the 5% discount.",
        "A 5% saving over 30 days is equivalent to over 60% per year.",
        "It is highly profitable to take the discount when surplus cash is available.",
    ]
    return make_reconciliation_question(
        "41_cash_flow_liquidity_taking_discounts_vs_payment_terms",
        "Cash Flow Strategy: Settlement Discounts vs Payment Terms",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Discount vs Deposit Rate", 64, 8),
        misconception_tags=["settlement_discount_annualized_cost", "working_capital_tradeoff"],
    )


def _b42_reconstructing_missing_closing_ledger_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Gauteng Foundry", "Durban Mills", "Cape Plastics"])
    agreed_bal = rng.choice([75_000, 88_000, 96_000, 110_000])
    omitted_inv = rng.choice([6_000, 8_500, 11_000])
    omitted_disc = rng.choice([1_200, 1_800, 2_400])
    # Equation: Corrected Ledger = Provisional + Inv - Disc = Agreed
    # Provisional = Agreed - Inv + Disc
    provisional_ledger = agreed_bal - omitted_inv + omitted_disc
    prompt = (
        f"The agreed final reconciled balance between our business and {supplier} is {rand_fmt(agreed_bal)}.\n"
        "The following internal ledger adjustments were made during reconciliation:\n"
        f"• Credit purchase invoice omitted from CJ: {rand_fmt(omitted_inv)}\n"
        f"• Discount received omitted from CPJ: {rand_fmt(omitted_disc)}\n"
        f"Reconstruct the unadjusted closing balance of {supplier}'s account in the Creditors Ledger before these entries were posted."
    )
    correct = rand_fmt(provisional_ledger)
    distractors = [
        rand_fmt(agreed_bal + omitted_inv - omitted_disc),
        rand_fmt(agreed_bal + omitted_inv + omitted_disc),
        rand_fmt(provisional_ledger - 4_000),
    ]
    sol = [
        f"1. Agreed final balance: {rand_fmt(agreed_bal)}.",
        f"2. Corrected Balance = Provisional Balance + Omitted Invoice ({rand_fmt(omitted_inv)}) - Omitted Discount ({rand_fmt(omitted_disc)}).",
        f"3. Provisional Balance = Agreed Balance ({rand_fmt(agreed_bal)}) - Omitted Invoice ({rand_fmt(omitted_inv)}) + Omitted Discount ({rand_fmt(omitted_disc)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Work backwards from the final agreed balance.",
        "Reverse the additions (subtract the invoice) and reverse the deductions (add back the discount).",
        f"Provisional = {rand_fmt(agreed_bal)} - {rand_fmt(omitted_inv)} + {rand_fmt(omitted_disc)}.",
    ]
    return make_reconciliation_question(
        "42_reconstructing_missing_closing_ledger_balance",
        "Reconstructing Provisional Ledger Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, provisional_ledger, agreed_bal),
        misconception_tags=["working_backwards_reconstruction", "reversing_ledger_adjustments"],
    )


def _b43_reconstructing_missing_statement_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Rhodes Packaging", "Tiger Agrico", "Starlight Chemicals"])
    agreed_bal = rng.choice([82_000, 95_000, 108_000, 120_000])
    payment_in_transit = rng.choice([20_000, 26_000, 32_000])
    return_in_transit = rng.choice([3_500, 4_800, 5_500])
    # Adjusted Statement = Statement Bal - Payment - Return = Agreed
    # Statement Bal = Agreed + Payment + Return
    unadjusted_stmt = agreed_bal + payment_in_transit + return_in_transit
    prompt = (
        f"The agreed final balance on the Creditors Reconciliation Statement for {supplier} is {rand_fmt(agreed_bal)}.\n"
        "Reconciling in-transit items on the statement:\n"
        f"• Payment in transit (EFT on month-end): {rand_fmt(payment_in_transit)}\n"
        f"• Returns in transit (Debit Note): {rand_fmt(return_in_transit)}\n"
        f"Calculate the original unadjusted closing balance that appeared on the monthly statement received from {supplier}."
    )
    correct = rand_fmt(unadjusted_stmt)
    distractors = [
        rand_fmt(agreed_bal - payment_in_transit - return_in_transit),
        rand_fmt(agreed_bal + payment_in_transit - return_in_transit),
        rand_fmt(unadjusted_stmt + 5_000),
    ]
    sol = [
        f"1. Agreed final statement balance: {rand_fmt(agreed_bal)}.",
        f"2. Reconciling items deducted on statement: Payment in transit ({rand_fmt(payment_in_transit)}) + Return in transit ({rand_fmt(return_in_transit)}) = {rand_fmt(payment_in_transit + return_in_transit)}.",
        f"3. Original Statement Balance = Agreed Balance ({rand_fmt(agreed_bal)}) + In-transit deductions ({rand_fmt(payment_in_transit + return_in_transit)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "In-transit payments and returns were subtracted to reach the agreed balance.",
        "To find the original statement balance, add them back.",
        f"Original Statement = {rand_fmt(agreed_bal)} + {rand_fmt(payment_in_transit)} + {rand_fmt(return_in_transit)}.",
    ]
    return make_reconciliation_question(
        "43_reconstructing_missing_closing_statement_balance",
        "Reconstructing Original Statement Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, unadjusted_stmt, payment_in_transit, return_in_transit, agreed_bal),
        misconception_tags=["working_backwards_statement_reconstruction", "in_transit_addback"],
    )


def _b44_reconstructing_payment_in_transit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Hulamin Extrusions", "Safmarine Logistics", "Sappi Kraft"])
    stmt_bal = rng.choice([110_000, 125_000, 140_000])
    agreed_bal = rng.choice([75_000, 85_000, 95_000])
    return_in_transit = rng.choice([4_000, 6_000, 8_000])
    # stmt_bal - payment - return = agreed -> payment = stmt_bal - return - agreed
    payment_in_transit = stmt_bal - return_in_transit - agreed_bal
    prompt = (
        f"The monthly statement from {supplier} shows a debit balance of {rand_fmt(stmt_bal)}.\n"
        f"The agreed reconciled balance is {rand_fmt(agreed_bal)}.\n"
        f"Returns in transit amount to {rand_fmt(return_in_transit)}.\n"
        "Calculate the amount of the month-end EFT payment in transit."
    )
    correct = rand_fmt(payment_in_transit)
    distractors = [
        rand_fmt(payment_in_transit + 10_000),
        rand_fmt(payment_in_transit - 10_000),
        rand_fmt(stmt_bal - agreed_bal),
    ]
    sol = [
        f"1. Statement starting balance: {rand_fmt(stmt_bal)}.",
        f"2. Less returns in transit: -{rand_fmt(return_in_transit)} = {rand_fmt(stmt_bal - return_in_transit)}.",
        f"3. Final agreed balance: {rand_fmt(agreed_bal)}.",
        f"4. Payment in transit = {rand_fmt(stmt_bal - return_in_transit)} - {rand_fmt(agreed_bal)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Statement Balance - Returns in Transit - Payment in Transit = Agreed Balance.",
        "Payment in Transit = (Statement Balance - Returns) - Agreed Balance.",
        f"Calculate: {rand_fmt(stmt_bal)} - {rand_fmt(return_in_transit)} - {rand_fmt(agreed_bal)}.",
    ]
    return make_reconciliation_question(
        "44_reconstructing_missing_payment_in_transit_amount",
        "Reconstructing Payment in Transit Amount",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, stmt_bal, payment_in_transit, return_in_transit, agreed_bal),
        misconception_tags=["payment_in_transit_algebra", "statement_discrepancy_solving"],
    )


def _b45_reconstructing_missing_invoice_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Broll Property", "Atlas Copco", "Barloworld Equipment"])
    provisional_ledger = rng.choice([55_000, 68_000, 74_000])
    corrected_ledger = rng.choice([80_000, 95_000, 102_000])
    interest = rng.choice([1_200, 1_800, 2_400])
    # corrected = provisional + invoice + interest -> invoice = corrected - provisional - interest
    invoice_amount = corrected_ledger - provisional_ledger - interest
    prompt = (
        f"In the Creditors Ledger, {supplier}'s provisional credit balance was {rand_fmt(provisional_ledger)}.\n"
        f"After recording an unrecorded purchase invoice and overdue interest of {rand_fmt(interest)}, "
        f"the corrected balance increased to {rand_fmt(corrected_ledger)}.\n"
        "Calculate the amount of the unrecorded purchase invoice."
    )
    correct = rand_fmt(invoice_amount)
    distractors = [
        rand_fmt(invoice_amount + 5_000),
        rand_fmt(invoice_amount - 5_000),
        rand_fmt(corrected_ledger - provisional_ledger),
    ]
    sol = [
        f"1. Total increase in ledger balance = Corrected ({rand_fmt(corrected_ledger)}) - Provisional ({rand_fmt(provisional_ledger)}) = {rand_fmt(corrected_ledger - provisional_ledger)}.",
        f"2. The increase consists of the unrecorded invoice and overdue interest ({rand_fmt(interest)}).",
        f"3. Omitted Invoice = Total increase ({rand_fmt(corrected_ledger - provisional_ledger)}) - Interest ({rand_fmt(interest)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Both the invoice and interest increased the creditor balance.",
        "Total increase = Corrected Balance - Provisional Balance.",
        "Invoice Amount = Total Increase - Interest.",
    ]
    return make_reconciliation_question(
        "45_reconstructing_missing_invoice_amount_from_recon",
        "Reconstructing Omitted Invoice Amount",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, provisional_ledger, corrected_ledger),
        misconception_tags=["omitted_invoice_algebra", "ledger_movement_analysis"],
    )


def _b46_audit_substantive_testing_statements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During the statutory year-end audit, what is the external auditor's primary objective when independently "
        "inspecting monthly supplier statements and comparing them to the Creditors Ledger?"
    )
    correct = "To test the Completeness assertion by identifying unrecorded liabilities and ensuring all genuine trade debts are fully disclosed in the financial statements"
    distractors = [
        "To test whether the business's marketing campaigns were cost-effective",
        "To verify whether company delivery drivers adhere to the speed limits",
        "To determine the replacement cost of company factory machinery",
    ]
    sol = [
        "1. For liabilities, the primary audit risk is understatement (omitted debts) rather than overstatement.",
        "2. By examining independent third-party statements, the auditor tests for completeness (detecting invoices not entered in the journals).",
        "3. This verifies that Note 9 (Trade and Other Payables) is not understated in the Balance Sheet.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For liabilities, the key audit assertion is completeness.",
        "Auditors search for unrecorded debts to prevent understatement of liabilities.",
        "Supplier statements provide reliable third-party external evidence.",
    ]
    return make_reconciliation_question(
        "46_statutory_audit_substantive_testing_supplier_statements",
        "Audit Substantive Testing: Completeness of Payables",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Audit Completeness Assertion", 100, 100),
        misconception_tags=["audit_completeness_assertion_payables", "substantive_testing_supplier_statements"],
    )


def _b47_audit_year_end_cutoff(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "How do external auditors perform 'Cut-off Testing' on trade purchases and creditors around financial year-end (28 February)?"
    )
    correct = "By inspecting Goods Received Notes (GRNs) and purchase invoices for the last 5 days of February and first 5 days of March to ensure goods received before year-end are included in February's purchases and liabilities"
    distractors = [
        "By cutting off telephone lines to suppliers who call to demand overdue payments",
        "By recalculating the straight-line depreciation rate on all company office computers",
        "By counting all petty cash vouchers issued during the month of January",
    ]
    sol = [
        "1. Cut-off testing ensures transactions are recorded in the correct financial period.",
        "2. Goods received on or before 28 February must be recorded in inventory and creditors for the current year.",
        "3. Matching GRN dates with invoice recording dates prevents shifting purchases into the next year to artificially inflate profits.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cut-off testing checks dates around financial year-end.",
        "Compare Goods Received Notes with invoice dates.",
        "Ensure goods received before year-end are recorded in the current year.",
    ]
    return make_reconciliation_question(
        "47_statutory_audit_confirmation_of_year_end_cutoff",
        "Audit Cut-Off Testing on Trade Purchases",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Year-End Cutoff", 100, 100),
        misconception_tags=["purchase_cutoff_testing", "periodicity_accounting_rule"],
    )


def _b48_king_iv_ethical_procurement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Under the King IV Code on Corporate Governance, why is the prompt, transparent reconciliation and timely settlement "
        "of small and medium enterprise (SME) supplier accounts considered a vital ethical responsibility of a large enterprise?"
    )
    correct = "It protects the financial sustainability of vulnerable suppliers, promotes inclusive economic growth, and builds trust within the corporate stakeholder supply chain"
    distractors = [
        "It eliminates all company obligations to comply with the South African Revenue Service (SARS) regulations",
        "It allows the large enterprise to claim 100% tax exemptions on all dividend distributions",
        "It transfers legal ownership of the SME supplier directly to the large enterprise's board of directors",
    ]
    sol = [
        "1. King IV emphasizes ethical leadership and corporate citizenship toward all stakeholders, including suppliers.",
        "2. Late payments and unjustified dispute delays often cause small suppliers to fail, damaging employment and the wider economy.",
        "3. Ethical supply chain governance requires fair credit terms, transparent dispute resolution, and prompt settlement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "King IV governance emphasizes ethical relationships with suppliers.",
        "SMEs depend on prompt cash flow to survive.",
        "Timely payment promotes sustainable stakeholder value.",
    ]
    return make_reconciliation_question(
        "48_king_iv_ethical_procurement_and_supplier_relationships",
        "King IV Governance: Ethical Supplier Relationships",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("King IV Governance", 100, 100),
        misconception_tags=["king_iv_stakeholder_inclusivity", "ethical_procurement_governance"],
    )


def _b49_composite_multi_error_problem(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["United Milling", "Imperial Logistics", "Southern Packaging"])
    prov_ledger = rng.choice([70_000, 85_000, 95_000])
    stmt_bal = prov_ledger + rng.choice([15_000, 20_000, 25_000])
    # Error 1: Invoice omitted in CJ (+4 200 to ledger)
    err_inv = 4_200
    # Error 2: Payment in transit (-18 000 on statement)
    err_pay = 18_000
    # Error 3: Interest on statement not yet in ledger (+1 500 to ledger)
    err_int = 1_500
    corrected_ledger = prov_ledger + err_inv + err_int
    prompt = (
        f"Provisional Creditors Ledger balance of {supplier}: {rand_fmt(prov_ledger)} (Credit).\n"
        f"Monthly statement balance from {supplier}: {rand_fmt(stmt_bal)} (Debit).\n"
        "Audit findings:\n"
        f"1. A credit purchase invoice of {rand_fmt(err_inv)} was omitted from our Creditors Journal.\n"
        f"2. An EFT payment of {rand_fmt(err_pay)} sent on 31 July does not appear on the statement.\n"
        f"3. Overdue interest of {rand_fmt(err_int)} on the statement was not yet recorded in our books.\n"
        f"Calculate the corrected Creditors Ledger balance of {supplier}."
    )
    correct = rand_fmt(corrected_ledger)
    distractors = [
        rand_fmt(prov_ledger + err_inv - err_int),
        rand_fmt(prov_ledger + err_inv + err_int - err_pay),
        rand_fmt(corrected_ledger - 3_000),
    ]
    sol = [
        f"1. The question asks strictly for the corrected Creditors Ledger balance.",
        f"2. Item 1 (omitted invoice) must be credited in the ledger: +{rand_fmt(err_inv)}.",
        f"3. Item 2 (payment in transit) is already in our ledger; it is placed on the statement (deducted). No effect on ledger.",
        f"4. Item 3 (unrecorded interest) must be credited in the ledger: +{rand_fmt(err_int)}.",
        f"5. Corrected Ledger Balance = {rand_fmt(prov_ledger)} + {rand_fmt(err_inv)} + {rand_fmt(err_int)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Only include items that affect the business's Creditors Ledger.",
        "Payments in transit affect only the reconciliation statement.",
        "Ledger = Provisional + Omitted Invoice + Interest.",
    ]
    return make_reconciliation_question(
        "49_composite_multi_error_creditors_reconciliation_problem",
        "Composite Multi-Error Creditors Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, prov_ledger, corrected_ledger),
        misconception_tags=["composite_reconciliation_ledger_isolation", "in_transit_vs_ledger_errors"],
    )


def _b50_master_comprehensive_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Premier FMCG", "Tiger Brands", "Pioneer Foods"])
    common_agreed = rng.choice([120_000, 135_000, 150_000])
    payment_in_transit = rng.choice([25_000, 32_000, 40_000])
    returns_in_transit = rng.choice([5_000, 7_500, 9_000])
    # Statement starting balance:
    stmt_starting = common_agreed + payment_in_transit + returns_in_transit
    prompt = (
        "Comprehensive Master Case: Creditors Reconciliation at Year-End\n"
        f"The monthly statement from {supplier} showed a closing debit balance of {rand_fmt(stmt_starting)}.\n"
        "Audit verification established:\n"
        f"• Month-end EFT payment in transit: {rand_fmt(payment_in_transit)}\n"
        f"• Damaged goods returned under Debit Note #88 in transit: {rand_fmt(returns_in_transit)}\n"
        "All other ledger corrections have been processed.\n"
        "Calculate the final agreed settlement balance that will appear on both the corrected Creditors Ledger "
        "and the Creditors Reconciliation Statement."
    )
    correct = rand_fmt(common_agreed)
    distractors = [
        rand_fmt(stmt_starting - payment_in_transit),
        rand_fmt(stmt_starting + returns_in_transit),
        rand_fmt(common_agreed + 10_000),
    ]
    sol = [
        f"1. Starting statement balance: {rand_fmt(stmt_starting)}.",
        f"2. Less payment in transit: -{rand_fmt(payment_in_transit)}.",
        f"3. Less returns in transit: -{rand_fmt(returns_in_transit)}.",
        f"4. Final Agreed Reconciled Balance = {rand_fmt(stmt_starting)} - {rand_fmt(payment_in_transit)} - {rand_fmt(returns_in_transit)} = {correct}.",
        f"5. Both the Creditors Ledger and the Reconciliation Statement agree at {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Subtract both in-transit reconciling items from the statement balance.",
        "Agreed Balance = Statement Balance - Payment in Transit - Returns in Transit.",
        f"{rand_fmt(stmt_starting)} - {rand_fmt(payment_in_transit)} - {rand_fmt(returns_in_transit)} = {correct}.",
    ]
    return make_reconciliation_question(
        "50_master_comprehensive_creditors_reconciliation_case",
        "Master Comprehensive Creditors Reconciliation Case",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, stmt_starting, payment_in_transit, returns_in_transit, common_agreed),
        misconception_tags=["master_creditors_reconciliation_case", "final_agreed_balance_resolution"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_statement_error_credit_note_omitted_by_supplier": _b26_statement_error_credit_note_omitted,
    "27_statement_error_duplicate_charge_for_same_invoice": _b27_statement_error_duplicate_charge,
    "28_statement_error_creditor_undercharged_unit_price": _b28_statement_error_undercharged_price,
    "29_statement_error_creditor_overcharged_unit_price": _b29_statement_error_overcharged_price,
    "30_classification_matrix_ledger_vs_recon_statement": _b30_classification_matrix,
    "31_compiling_creditors_recon_statement_outstanding_payments": _b31_recon_statement_outstanding_payments,
    "32_compiling_creditors_recon_statement_outstanding_returns": _b32_recon_statement_outstanding_returns,
    "33_calculating_corrected_creditors_ledger_account_balance": _b33_calc_corrected_ledger_balance,
    "34_calculating_corrected_creditor_statement_balance": _b34_calc_corrected_statement_balance,
    "35_reconciling_both_records_to_common_agreed_balance": _b35_reconciling_both_records_to_common_balance,
    "36_internal_control_monthly_reconciliation_before_payment": _b36_internal_control_monthly_recon_before_payment,
    "37_internal_control_purchase_order_grn_invoice_three_way_match": _b37_three_way_matching,
    "38_internal_control_prevention_of_duplicate_payments": _b38_prevention_duplicate_payments,
    "39_internal_control_prevention_of_fictitious_suppliers": _b39_prevention_fictitious_suppliers,
    "40_internal_control_prevention_of_fraudulent_eft_banking_changes": _b40_prevention_fraudulent_eft_changes,
    "41_cash_flow_liquidity_taking_discounts_vs_payment_terms": _b41_cash_flow_liquidity_discounts,
    "42_reconstructing_missing_closing_ledger_balance": _b42_reconstructing_missing_closing_ledger_balance,
    "43_reconstructing_missing_closing_statement_balance": _b43_reconstructing_missing_statement_balance,
    "44_reconstructing_missing_payment_in_transit_amount": _b44_reconstructing_payment_in_transit,
    "45_reconstructing_missing_invoice_amount_from_recon": _b45_reconstructing_missing_invoice_amount,
    "46_statutory_audit_substantive_testing_supplier_statements": _b46_audit_substantive_testing_statements,
    "47_statutory_audit_confirmation_of_year_end_cutoff": _b47_audit_year_end_cutoff,
    "48_king_iv_ethical_procurement_and_supplier_relationships": _b48_king_iv_ethical_procurement,
    "49_composite_multi_error_creditors_reconciliation_problem": _b49_composite_multi_error_problem,
    "50_master_comprehensive_creditors_reconciliation_case": _b50_master_comprehensive_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

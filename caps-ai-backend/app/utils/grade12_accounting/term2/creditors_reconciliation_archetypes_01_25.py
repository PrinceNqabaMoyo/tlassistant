"""Grade 12 Accounting Term 2 Topic 10: Reconciliations (Creditors Reconciliation).
Archetypes 01 through 25 (Pillars 1 & 2: Mirror Image Accounting, In-Transit Items, and Ledger/Statement Errors).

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


def _b01_mirror_image_perspective(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Apex Wholesalers", "Durban Plastics", "Highveld Suppliers", "Coastal Distributors"])
    prompt = (
        f"In performing a monthly Creditors Reconciliation with {supplier}, explain the fundamental 'mirror-image' "
        "accounting relationship between the business's Creditors Ledger and the monthly statement of account received from the creditor."
    )
    correct = (
        "In the business's Creditors Ledger, the creditor is a Liability (increased by credits, decreased by debits); "
        "on the creditor's monthly statement, the business is an Asset/Debtor (increased by debits, decreased by credits)"
    )
    distractors = [
        "Both the Creditors Ledger and the creditor's statement are asset accounts that increase on the debit side",
        "The Creditors Ledger records transactions from the customer's viewpoint, while the statement records owner's equity",
        "Entries on the debit side of the Creditors Ledger must always correspond to debit entries on the monthly statement",
    ]
    sol = [
        "1. In the business's records, a supplier is an external trade payable (Liability). Credit increases what we owe; debit decreases what we owe.",
        "2. In the creditor's records, our business is a trade customer (Debtor/Asset). Debit increases what they claim; credit decreases what they claim.",
        "3. Therefore, an invoice debited on the creditor's statement corresponds to a credit in our Creditors Ledger, and a payment debited in our ledger corresponds to a credit on their statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A creditor is a liability to our business, but we are a debtor (asset) to them.",
        "Liabilities increase with credits; assets increase with debits.",
        "The two records are exact mirror images of each other.",
    ]
    return make_reconciliation_question(
        "01_mirror_image_accounting_perspective",
        "Mirror-Image Accounting Perspective",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 65_000, 65_000),
        misconception_tags=["mirror_image_perspective_confusion", "ledger_vs_statement_rules"],
    )


def _b02_matching_invoices(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Vulcan Tools", "Metro Packaging", "Summit Electronics"])
    inv_num = rng.choice([412, 538, 629, 784])
    amount = rng.choice([12_500, 16_800, 24_200, 31_000])
    prompt = (
        f"Invoice #{inv_num} for {rand_fmt(amount)} received from {supplier} was recorded in the Creditors Journal. "
        f"When cross-checking with the monthly statement received from {supplier}, on which side of the statement "
        "should this invoice appear to confirm complete agreement?"
    )
    correct = f"On the Debit side of the statement for {rand_fmt(amount)}"
    distractors = [
        f"On the Credit side of the statement for {rand_fmt(amount)}",
        f"In the Payments column of the statement for {rand_fmt(amount)}",
        f"On the Credit side of the Bank Reconciliation Statement for {rand_fmt(amount)}",
    ]
    sol = [
        f"1. In the business's Creditors Ledger, invoice #{inv_num} was credited (increasing liability by {rand_fmt(amount)}).",
        f"2. To the supplier ({supplier}), issuing this invoice increases their claim against us (Debtor/Asset).",
        f"3. In the creditor's books, debtors are debited with sales invoices.",
        f"4. Therefore, it must appear on the Debit side of the supplier's monthly statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The supplier treats our business as a trade debtor.",
        "Debtors increase on the debit side when goods are sold on credit.",
        "An invoice credited in our ledger must be debited on their statement.",
    ]
    return make_reconciliation_question(
        "02_matching_invoices_received_cj_vs_statement",
        "Matching Invoices in Ledger vs Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, amount, amount),
        misconception_tags=["invoice_statement_posting_side", "creditor_debit_entry_recognition"],
    )


def _b03_matching_returns_debit_notes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Kargo Logistics", "Delta Components", "Titan Fasteners"])
    dn_num = rng.choice([84, 102, 115, 142])
    amount = rng.choice([2_400, 3_800, 4_900, 6_100])
    prompt = (
        f"Debit Note #{dn_num} for {rand_fmt(amount)} was entered in the Creditors Allowances Journal for damaged goods returned to {supplier}. "
        f"What corresponding document and entry must be verified on the monthly statement received from {supplier}?"
    )
    correct = f"A Credit Note issued by {supplier} appearing as a Credit entry of {rand_fmt(amount)} on the monthly statement"
    distractors = [
        f"A Debit Note issued by {supplier} appearing as a Debit entry of {rand_fmt(amount)} on the monthly statement",
        f"An Invoice issued by {supplier} appearing as a Credit entry of {rand_fmt(amount)} on the monthly statement",
        f"A Payment voucher appearing as a Debit entry of {rand_fmt(amount)} on the monthly statement",
    ]
    sol = [
        f"1. When returning damaged goods, our business issues a Debit Note and debits the supplier in the Creditors Ledger.",
        f"2. Upon receiving the returned goods, the supplier issues a Credit Note to acknowledge reduction of our debt.",
        f"3. On the supplier's statement, a credit note is recorded as a Credit entry (-), reducing their receivable claim.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A debit note issued by us corresponds to a credit note issued by the supplier.",
        "On the supplier's statement, reductions in debt appear as credit entries.",
        "Look for a credit note on the credit side of the statement.",
    ]
    return make_reconciliation_question(
        "03_matching_returns_debit_notes_caj_vs_credit_notes",
        "Matching Debit Notes with Supplier Credit Notes",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, amount, amount),
        misconception_tags=["debit_note_vs_credit_note_relationship", "returns_credit_entry_statement"],
    )


def _b04_matching_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Safintra Steel", "Pioneer Foods", "Afrox Gases"])
    payment = rng.choice([35_000, 48_000, 62_000, 75_000])
    prompt = (
        f"An electronic funds transfer (EFT) payment of {rand_fmt(payment)} to {supplier} was recorded in the Cash Payments Journal "
        "and debited to the supplier's account in the Creditors Ledger. "
        f"How should this transaction be reflected on the monthly statement received from {supplier}?"
    )
    correct = f"As a Credit entry of {rand_fmt(payment)} reducing the outstanding balance"
    distractors = [
        f"As a Debit entry of {rand_fmt(payment)} increasing the outstanding balance",
        f"As a footnote disclosure without changing the statement balance",
        f"As a Credit entry on the Bank Reconciliation Statement",
    ]
    sol = [
        f"1. Payments reduce our liability to the supplier; in our books, we debit Creditors Control / Creditor's Ledger.",
        f"2. When the supplier receives our payment, they record it in their Cash Receipts Journal and credit our account.",
        f"3. On their statement, cash receipts are shown in the Credit column, reducing the balance we owe.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Payments made by us reduce the supplier's receivable.",
        "In the supplier's books, payments received are credited.",
        "Look for a credit entry on the statement.",
    ]
    return make_reconciliation_question(
        "04_matching_payments_cpj_vs_statement_credits",
        "Matching EFT Payments with Statement Credits",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, payment, payment),
        misconception_tags=["payment_credit_side_on_statement", "cpj_debit_vs_statement_credit"],
    )


def _b05_early_settlement_discount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Omnia Fertilizers", "Bavaria Motors", "Consol Glass"])
    inv_amount = rng.choice([20_000, 40_000, 50_000, 60_000])
    pct = rng.choice([5, 8, 10])
    discount = int(inv_amount * pct / 100)
    net_payment = inv_amount - discount
    prompt = (
        f"The business settled an invoice of {rand_fmt(inv_amount)} from {supplier} within the stipulated 30-day discount window, "
        f"qualifying for a {pct}% prompt settlement discount. "
        "How is this transaction recorded in the business's Cash Payments Journal and Creditors Ledger?"
    )
    correct = (
        f"Bank column {rand_fmt(net_payment)}, Discount Received column {rand_fmt(discount)}, "
        f"and Creditors Control debited with full {rand_fmt(inv_amount)}"
    )
    distractors = [
        f"Bank column {rand_fmt(inv_amount)}, Creditors Control debited with {rand_fmt(net_payment)}",
        f"Bank column {rand_fmt(net_payment)}, Discount Received credited to Bank with {rand_fmt(discount)}",
        f"Bank column {rand_fmt(inv_amount)}, Discount Allowed debited with {rand_fmt(discount)}",
    ]
    sol = [
        f"1. Net cash paid via EFT = {rand_fmt(inv_amount)} - {rand_fmt(discount)} = {rand_fmt(net_payment)} (Bank column).",
        f"2. Prompt settlement discount = {pct}% of {rand_fmt(inv_amount)} = {rand_fmt(discount)} (Discount Received column).",
        f"3. In the Creditors Ledger, the supplier's liability is extinguished in full: debited with {rand_fmt(inv_amount)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Bank pays the net amount after deducting the discount.",
        "Discount received is an income/saving recorded in its dedicated CPJ column.",
        "The creditor's account is debited with the total gross settlement amount.",
    ]
    return make_reconciliation_question(
        "05_early_settlement_discount_recording_cpj",
        "Early Settlement Discount Recording in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, inv_amount, net_payment),
        misconception_tags=["discount_received_vs_allowed", "gross_vs_net_creditor_debit"],
    )


def _b06_discount_disallowed_accounting(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["National Timber", "Allied Steel", "Unitrans Logistics"])
    discount = rng.choice([1_200, 1_800, 2_400, 3_000])
    prompt = (
        f"{supplier} notified the business that a prompt settlement discount of {rand_fmt(discount)} previously claimed "
        "was disallowed because payment arrived past the 30-day cutoff date. "
        "What journal entry must be processed in the business's records to correct this?"
    )
    correct = (
        f"General Journal: Debit Discount Received {rand_fmt(discount)}; "
        f"Credit Creditors Control (and {supplier} in Creditors Ledger) {rand_fmt(discount)}"
    )
    distractors = [
        f"Cash Payments Journal: Debit Bank {rand_fmt(discount)}; Credit Discount Received {rand_fmt(discount)}",
        f"General Journal: Debit Creditors Control {rand_fmt(discount)}; Credit Discount Allowed {rand_fmt(discount)}",
        f"Creditors Reconciliation Statement: Subtract {rand_fmt(discount)} from the statement balance",
    ]
    sol = [
        f"1. The business previously recorded discount received of {rand_fmt(discount)}, reducing the liability prematurely.",
        f"2. Because the discount was disallowed, the saving must be reversed: Debit Discount Received {rand_fmt(discount)}.",
        f"3. The debt to the supplier is reinstated: Credit Creditors Control (and {supplier}'s account in the Creditors Ledger) {rand_fmt(discount)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "When a discount is cancelled or disallowed, the saving must be cancelled (debited).",
        "The liability to the supplier increases (credited).",
        "This is recorded via the General Journal.",
    ]
    return make_reconciliation_question(
        "06_discount_disallowed_or_cancelled_accounting",
        "Accounting for Disallowed Discount",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Discount Cancellation", discount, discount),
        misconception_tags=["discount_cancellation_entry", "reinstating_creditor_liability"],
    )


def _b07_payments_in_transit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Dynamic Cables", "Premier Milling", "Starlight Chemicals"])
    payment = rng.choice([28_000, 34_500, 42_000, 56_000])
    prompt = (
        f"On 31 March, the business transferred {rand_fmt(payment)} via EFT to {supplier} and recorded it in the CPJ. "
        f"The monthly statement received from {supplier} was dated 26 March and did not reflect this payment. "
        "Where and how must this timing difference be recorded during the reconciliation process?"
    )
    correct = (
        f"On the Creditors Reconciliation Statement: Deduct {rand_fmt(payment)} from the statement balance "
        "(or enter in the Credit column as a payment in transit)"
    )
    distractors = [
        f"In the Creditors Ledger: Credit {supplier}'s account with {rand_fmt(payment)}",
        f"In the Cash Receipts Journal: Debit Bank and credit Creditors Control with {rand_fmt(payment)}",
        f"No entry or reconciliation adjustment is required until the following month's statement arrives",
    ]
    sol = [
        f"1. The payment is already correctly debited in the business's Creditors Ledger.",
        f"2. The creditor's statement was prepared prior to receiving the payment, representing a temporary timing difference.",
        f"3. To reconcile the statement balance to our ledger, deduct the payment in transit on the Creditors Reconciliation Statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The business's books are already correct.",
        "The statement is missing the payment because of a date cutoff (timing difference).",
        "Adjust on the Creditors Reconciliation Statement by deducting the payment in transit.",
    ]
    return make_reconciliation_question(
        "07_timing_difference_payments_in_transit",
        "Payment in Transit on Reconciliation Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 85_000, payment, 0, 85_000 - payment),
        misconception_tags=["payment_in_transit_reconciliation", "statement_cutoff_timing_difference"],
    )


def _b08_invoices_in_transit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Beacon Millers", "Nampak Corrugated", "Illovo Sugar"])
    inv_num = rng.choice([892, 915, 944, 981])
    amount = rng.choice([14_200, 19_600, 23_800, 28_400])
    prompt = (
        f"The monthly statement from {supplier} reflects Invoice #{inv_num} for {rand_fmt(amount)} on 30 June. "
        "The goods and invoice were only received by our receiving bay on 3 July and were not yet recorded in our books. "
        "How must this be treated in the reconciliation on 30 June?"
    )
    correct = (
        f"In the Creditors Journal: Record the purchase invoice and credit {supplier}'s account with {rand_fmt(amount)} "
        "(since goods were dispatched in June), or record on Creditors Recon Statement if title did not pass"
    )
    distractors = [
        f"Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}",
        f"Deduct {rand_fmt(amount)} on the Bank Reconciliation Statement",
        f"Credit Bank and debit Trading Stock with {rand_fmt(amount)} in the CRJ",
    ]
    sol = [
        f"1. In modern South African accounting, if goods were purchased before cutoff, the invoice must be recorded in the CJ.",
        f"2. Creditors Control and {supplier}'s account in the Creditors Ledger are credited with {rand_fmt(amount)}.",
        f"3. This brings the business's records up to date with the valid liability shown on the supplier statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Invoices reflect credit purchases that increase liability.",
        "Unrecorded valid supplier invoices must be posted to the Creditors Journal.",
        "Credit the supplier's account in the Creditors Ledger.",
    ]
    return make_reconciliation_question(
        "08_timing_difference_invoices_in_transit",
        "Invoice in Transit Treatment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 50_000, 50_000 + amount),
        misconception_tags=["invoice_in_transit_recording", "unrecorded_liability_cutoff"],
    )


def _b09_goods_returned_in_transit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Sasol Wax", "Mondi Paper", "Afrisam Cement"])
    dn_val = rng.choice([3_200, 4_500, 5_800, 7_100])
    prompt = (
        f"Debit Note #45 for {rand_fmt(dn_val)} was entered in the CAJ on 30 April for goods returned to {supplier}. "
        f"The monthly statement from {supplier} does not reflect this return. "
        "Where must this reconciling item be placed?"
    )
    correct = (
        f"On the Creditors Reconciliation Statement: Deduct {rand_fmt(dn_val)} from the statement balance "
        "(Credit column as a credit note in transit)"
    )
    distractors = [
        f"In the Creditors Ledger: Credit {supplier}'s account with {rand_fmt(dn_val)}",
        f"In the General Journal: Debit Bad Debts with {rand_fmt(dn_val)}",
        f"On the Debtors Reconciliation Statement: Add {rand_fmt(dn_val)} to the list of debtors",
    ]
    sol = [
        f"1. The business correctly debited the supplier in the Creditors Ledger from the CAJ.",
        f"2. The supplier has not yet processed the returned goods or issued their credit note (in-transit).",
        f"3. Therefore, deduct the return on the Creditors Reconciliation Statement to bring the statement into agreement with our ledger.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The business's ledger already reflects the reduction for returned goods.",
        "The creditor has not yet issued the credit note.",
        "Deduct the return on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "09_timing_difference_goods_returned_in_transit",
        "Returns in Transit on Reconciliation Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 92_000, 0, dn_val, 92_000 - dn_val),
        misconception_tags=["returns_in_transit_reconciliation", "credit_note_in_transit"],
    )


def _b10_timing_vs_ledger_errors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following differences between a Creditors Ledger account and a Creditor's Monthly Statement "
        "represents a genuine bookkeeping error in the business's records rather than a timing difference?"
    )
    correct = "A purchase invoice of R8 400 was entered in the Creditors Journal as R4 800"
    distractors = [
        "An EFT payment made on the last day of the month does not appear on the creditor's statement",
        "Goods returned on 29 March were not credited by the supplier before statement generation",
        "An invoice dated 31 March arrived by mail after the statement date",
    ]
    sol = [
        "1. Timing differences occur solely due to document transit time between two independent accounting systems.",
        "2. An EFT payment sent at month-end or returns in transit are classic timing differences.",
        "3. Entering R8 400 as R4 800 is a transposition error in the business's journal of prime entry, requiring an internal correcting entry.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Timing differences resolve themselves automatically once documents arrive.",
        "Transposition errors in journals are internal human errors that never correct themselves.",
        "Identify the arithmetical or recording mistake.",
    ]
    return make_reconciliation_question(
        "10_distinguishing_timing_differences_vs_ledger_errors",
        "Timing Differences vs Bookkeeping Errors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Discrepancy Classification", 50_000, 50_000),
        misconception_tags=["timing_vs_error_distinction", "transposition_error_classification"],
    )


def _b11_ledger_errors_vs_statement_errors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During a creditors reconciliation, an investigation showed that the supplier erroneously debited our statement "
        "with an invoice of R6 200 intended for another business with a similar trading name. "
        "How should this error be rectified?"
    )
    correct = (
        "Deduct R6 200 on the Creditors Reconciliation Statement (Credit column) and notify the creditor to correct their records; "
        "no entry is made in our business's Creditors Ledger"
    )
    distractors = [
        "Credit our Creditors Ledger with R6 200 in the General Journal",
        "Debit our Creditors Ledger with R6 200 and credit Bank in the CPJ",
        "Pay the invoice and claim a refund from the other business",
    ]
    sol = [
        f"1. The error was committed by the creditor in their own books; our business never bought the goods.",
        f"2. Our business's Creditors Ledger is already completely accurate and must NOT be corrupted with this false debt.",
        f"3. Adjust the statement balance on the Creditors Reconciliation Statement (Credit column / minus) and notify the supplier.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Never record transactions in your ledger that do not belong to your business.",
        "The creditor made the mistake on their statement.",
        "Deduct the incorrect charge on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "11_distinguishing_ledger_errors_vs_statement_errors",
        "Supplier Error on Monthly Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Supplier Statement Error", 6_200, 6_200),
        misconception_tags=["creditor_statement_error_handling", "protecting_ledger_integrity"],
    )


def _b12_post_dated_payment_issued(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Everite Building", "PPC Cement", "Karbochem"])
    cheque_val = rng.choice([15_000, 22_000, 30_000, 45_000])
    prompt = (
        f"On 20 May, the business issued a post-dated cheque / scheduled EFT for {rand_fmt(cheque_val)} dated 30 June to {supplier}. "
        "On 31 May, the bookkeeper had not yet recorded this payment in the CPJ. "
        "How should this post-dated payment be handled in the reconciliation on 31 May?"
    )
    correct = "No entry in the Creditors Ledger or Reconciliation Statement until the effective payment date arrives in June"
    distractors = [
        f"Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(cheque_val)} immediately",
        f"Deduct {rand_fmt(cheque_val)} on the Creditors Reconciliation Statement as a payment in transit",
        f"Credit Bank and debit Creditors Control in the CPJ on 20 May",
    ]
    sol = [
        f"1. A post-dated cheque or scheduled EFT dated for a future month is not legal tender or an executed payment until that date arrives.",
        f"2. As of 31 May, the debt to {supplier} remains legally outstanding.",
        f"3. Therefore, no entry is made in the ledger or reconciliation statement on 31 May; it is only recorded when due in June.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A post-dated payment is not valid until its future date arrives.",
        "On 31 May, the liability still exists.",
        "Do not record post-dated payments before their maturity date.",
    ]
    return make_reconciliation_question(
        "12_post_dated_cheque_or_future_dated_eft_issued",
        "Post-Dated Payment Accounting Treatment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 80_000, 80_000),
        misconception_tags=["post_dated_payment_timing", "premature_ledger_posting"],
    )


def _b13_interest_charged_by_creditor(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Hulamin Aluminium", "Sappi Fine Paper", "Engen Petroleum"])
    interest = rng.choice([850, 1_250, 1_600, 2_100])
    prompt = (
        f"The monthly statement from {supplier} shows interest of {rand_fmt(interest)} charged on our overdue account. "
        "This charge has not yet been recorded in our books. "
        "What is the correct journal and ledger entry to record this transaction?"
    )
    correct = (
        f"General Journal: Debit Interest Expense {rand_fmt(interest)}; "
        f"Credit Creditors Control (and {supplier} in Creditors Ledger) {rand_fmt(interest)}"
    )
    distractors = [
        f"Cash Payments Journal: Debit Bank {rand_fmt(interest)}; Credit Interest Expense {rand_fmt(interest)}",
        f"General Journal: Debit Creditors Control {rand_fmt(interest)}; Credit Interest Income {rand_fmt(interest)}",
        f"Creditors Reconciliation Statement: Deduct {rand_fmt(interest)} from the statement balance",
    ]
    sol = [
        f"1. Overdue interest charged by a supplier is a valid finance cost for our business.",
        f"2. Debit Interest Expense (operating expense in Income Statement) {rand_fmt(interest)}.",
        f"3. Credit Creditors Control (and {supplier}'s account in Creditors Ledger) {rand_fmt(interest)} to reflect the increased liability.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Interest charged by suppliers increases what we owe them.",
        "Expense accounts are debited; liability accounts are credited.",
        "Record via the General Journal.",
    ]
    return make_reconciliation_question(
        "13_interest_charged_by_creditor_recording_gj",
        "Interest Charged by Creditor Recording",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 40_000, 40_000 + interest),
        misconception_tags=["creditor_interest_expense_classification", "gj_creditor_interest_entry"],
    )


def _b14_trade_discount_deduction_error(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Makro Commercial", "Bidvest Foodservice", "Massmart"])
    list_price = rng.choice([25_000, 30_000, 40_000, 50_000])
    td_pct = rng.choice([10, 15, 20])
    td_amount = int(list_price * td_pct / 100)
    net_price = list_price - td_amount
    prompt = (
        f"Goods with a catalog list price of {rand_fmt(list_price)} subject to a {td_pct}% trade discount were purchased from {supplier}. "
        f"The invoice was mistakenly recorded in the Creditors Journal at the gross list price of {rand_fmt(list_price)} "
        f"instead of the net amount of {rand_fmt(net_price)}. "
        "What correction is required in the business's records?"
    )
    correct = (
        f"Debit Creditors Control (and {supplier} in Creditors Ledger) with {rand_fmt(td_amount)} "
        f"and credit Trading Stock with {rand_fmt(td_amount)}"
    )
    distractors = [
        f"Credit Creditors Control with {rand_fmt(td_amount)} and debit Discount Received with {rand_fmt(td_amount)}",
        f"Deduct {rand_fmt(td_amount)} on the Creditors Reconciliation Statement only",
        f"Debit Bank with {rand_fmt(td_amount)} and credit {supplier} in the CRJ",
    ]
    sol = [
        f"1. Trade discount is NEVER recorded in a separate ledger account; purchases must be recorded net of trade discount ({rand_fmt(net_price)}).",
        f"2. Creditors Control was credited with {rand_fmt(list_price)}, which is {rand_fmt(td_amount)} too high.",
        f"3. Correction: Debit Creditors Control (and {supplier}) {rand_fmt(td_amount)} and credit Trading Stock {rand_fmt(td_amount)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Trade discount is deducted directly on the invoice before recording.",
        "Overstating the invoice overstates both Trading Stock and Creditors.",
        "Debit the creditor to reduce the balance owed.",
    ]
    return make_reconciliation_question(
        "14_trade_discount_deduction_error_on_invoice",
        "Trade Discount Omission Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Trade Discount Error", list_price, net_price),
        misconception_tags=["trade_discount_netting_rule", "overstated_invoice_correction"],
    )


def _b15_transport_fee_charged(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Freight Dynamics", "Cargo Carriers", "Fastrans"])
    carriage = rng.choice([1_400, 1_950, 2_600, 3_200])
    prompt = (
        f"The monthly statement from {supplier} shows a delivery / freight charge of {rand_fmt(carriage)} added to Invoice #78. "
        "Our buying department confirmed the carriage was our responsibility, but it was omitted from the CJ. "
        "What is the corrective entry in the business's records?"
    )
    correct = (
        f"Credit Creditors Control (and {supplier} in Creditors Ledger) {rand_fmt(carriage)} "
        f"and debit Carriage on Purchases {rand_fmt(carriage)}"
    )
    distractors = [
        f"Debit Creditors Control {rand_fmt(carriage)} and credit Carriage on Purchases {rand_fmt(carriage)}",
        f"Deduct {rand_fmt(carriage)} on the Creditors Reconciliation Statement",
        f"Credit Bank {rand_fmt(carriage)} and debit Carriage on Sales {rand_fmt(carriage)} in CPJ",
    ]
    sol = [
        f"1. Carriage on purchases is an inventory/cost of sales addition.",
        f"2. Since the supplier paid the freight on our behalf, we owe them additional money.",
        f"3. Debit Carriage on Purchases {rand_fmt(carriage)}; Credit Creditors Control & {supplier} {rand_fmt(carriage)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Carriage on purchases increases the total amount owed to the supplier.",
        "Debit Carriage on Purchases (expense); Credit Creditor (liability).",
        "Update the Creditors Ledger to reflect the true debt.",
    ]
    return make_reconciliation_question(
        "15_transport_or_delivery_fee_charged_by_creditor",
        "Carriage on Purchases Charged by Supplier",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 30_000, 30_000 + carriage),
        misconception_tags=["carriage_on_purchases_recording", "unrecorded_freight_charge"],
    )


def _b16_invoice_omitted_from_cj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Natal Engineering", "Bokomo Cereals", "Tiger Brands"])
    amount = rng.choice([18_400, 24_600, 32_500, 41_000])
    prompt = (
        f"An inspection of supplier invoices revealed that an invoice of {rand_fmt(amount)} from {supplier} was completely omitted "
        "from the Creditors Journal at month-end. "
        f"Explain the effect of correcting this error on the Creditors Ledger account of {supplier}."
    )
    correct = f"Credit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}, increasing the balance owed"
    distractors = [
        f"Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}, decreasing the balance owed",
        f"Deduct {rand_fmt(amount)} on the Creditors Reconciliation Statement",
        f"Debit Bank and credit Sales with {rand_fmt(amount)} in the CRJ",
    ]
    sol = [
        f"1. Omission of an invoice means the purchase was not recorded in our books.",
        f"2. Correcting this requires entering the invoice into the Creditors Journal.",
        f"3. In the Creditors Ledger, {supplier}'s account is credited with {rand_fmt(amount)}, increasing our liability.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Invoices reflect credit purchases.",
        "Credit purchases increase what we owe to the supplier.",
        "Credit the supplier's account in the Creditors Ledger.",
    ]
    return make_reconciliation_question(
        "16_invoice_omitted_from_creditors_journal_correction",
        "Omitted Invoice Correction in Creditors Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 50_000, 50_000 + amount),
        misconception_tags=["omitted_invoice_effect", "creditors_ledger_credit_increase"],
    )


def _b17_debit_note_omitted_from_caj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Rhodes Food Group", "Illovo Sugar", "Tongaat Hulett"])
    amount = rng.choice([2_800, 3_900, 4_700, 5_600])
    prompt = (
        f"A debit note for {rand_fmt(amount)} issued to {supplier} for goods returned was omitted from the Creditors Allowances Journal. "
        "What correction is needed in the Creditors Ledger?"
    )
    correct = f"Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}, reducing the balance owed"
    distractors = [
        f"Credit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}, increasing the balance owed",
        f"Add {rand_fmt(amount)} to the Creditors Reconciliation Statement",
        f"Debit Trading Stock and credit Bank with {rand_fmt(amount)} in CPJ",
    ]
    sol = [
        f"1. Returning goods reduces what we owe to the creditor.",
        f"2. To record the omitted return: enter into the CAJ and debit {supplier}'s account in the Creditors Ledger with {rand_fmt(amount)}.",
        f"3. This decreases our outstanding liability to the true amount.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debit notes represent purchase returns that reduce debt.",
        "Debiting a creditor's account reduces the liability.",
        "Post a debit entry of {rand_fmt(amount)}.",
    ]
    return make_reconciliation_question(
        "17_debit_note_omitted_from_creditors_allowances_correction",
        "Omitted Debit Note Correction in Creditors Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier, 70_000, 70_000 - amount),
        misconception_tags=["debit_note_omission_correction", "caj_debit_entry_rule"],
    )


def _b18_payment_recorded_incorrect_amount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Engen Petroleum", "Total Energies", "Sasol Oil"])
    true_payment = rng.choice([18_500, 27_400, 36_800, 45_200])
    recorded = true_payment - rng.choice([1_800, 2_700, 3_600, 4_500])
    shortfall = true_payment - recorded
    prompt = (
        f"An EFT payment of {rand_fmt(true_payment)} to {supplier} was mistakenly recorded in the Cash Payments Journal "
        f"and posted to {supplier}'s ledger account as {rand_fmt(recorded)}. "
        "What adjustment must be posted to the Creditors Ledger to correct this error?"
    )
    correct = f"Debit {supplier}'s account with the difference of {rand_fmt(shortfall)}"
    distractors = [
        f"Credit {supplier}'s account with the difference of {rand_fmt(shortfall)}",
        f"Debit {supplier}'s account with the full payment of {rand_fmt(true_payment)}",
        f"Credit Bank with {rand_fmt(true_payment)} in the CRJ",
    ]
    sol = [
        f"1. True payment was {rand_fmt(true_payment)}, but only {rand_fmt(recorded)} was debited to {supplier}.",
        f"2. The supplier's account was under-debited by {rand_fmt(true_payment)} - {rand_fmt(recorded)} = {rand_fmt(shortfall)}.",
        f"3. To rectify: Debit {supplier}'s account in the Creditors Ledger with {rand_fmt(shortfall)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the true payment with the amount recorded.",
        "The creditor was debited by too small an amount.",
        "Debit the difference to complete the full payment deduction.",
    ]
    return make_reconciliation_question(
        "18_payment_recorded_incorrect_amount_cpj_transposition",
        "Under-Recorded Payment Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Payment Under-recorded", recorded, true_payment),
        misconception_tags=["under_recorded_payment_correction", "transposition_difference_posting"],
    )


def _b19_invoice_entered_wrong_side(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Siemens SA", "ABB Power", "Schneider Electric"])
    invoice_val = rng.choice([8_000, 11_500, 14_000, 17_500])
    double_val = invoice_val * 2
    prompt = (
        f"A purchase invoice of {rand_fmt(invoice_val)} received from {supplier} was mistakenly debited instead of credited "
        "to the supplier's account in the Creditors Ledger. "
        f"What entry is required in {supplier}'s account to correct this error?"
    )
    correct = f"Credit {supplier}'s account with {rand_fmt(double_val)} (double the amount)"
    distractors = [
        f"Credit {supplier}'s account with {rand_fmt(invoice_val)}",
        f"Debit {supplier}'s account with {rand_fmt(double_val)}",
        f"Debit {supplier}'s account with {rand_fmt(invoice_val)}",
    ]
    sol = [
        f"1. An invoice increases liability (credit side).",
        f"2. Erroneously debiting {rand_fmt(invoice_val)} reversed the position by {rand_fmt(invoice_val)}.",
        f"3. To fix: First cancel the erroneous debit (+{rand_fmt(invoice_val)} credit) and then record the true credit (+{rand_fmt(invoice_val)} credit).",
        f"4. Net correction = Credit {supplier}'s account with 2 × {rand_fmt(invoice_val)} = {rand_fmt(double_val)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Posting to the wrong side creates an error of double the amount.",
        "One amount cancels the error; the second amount records the correct entry.",
        "Credit the account with 2 × invoice value.",
    ]
    return make_reconciliation_question(
        "19_supplier_invoice_entered_on_wrong_side_of_ledger",
        "Invoice Posted to Wrong Side of Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Wrong Side Error", invoice_val, double_val),
        misconception_tags=["wrong_side_posting_double_rule", "cancelling_erroneous_debit"],
    )


def _b20_credit_note_entered_wrong_side(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Distell Ltd", "AB InBev", "Heineken SA"])
    cn_val = rng.choice([3_500, 4_800, 6_200, 7_500])
    double_val = cn_val * 2
    prompt = (
        f"A credit note of {rand_fmt(cn_val)} received from {supplier} was mistakenly credited instead of debited "
        f"to {supplier}'s account in the Creditors Ledger. "
        "How must this posting error be corrected in the ledger?"
    )
    correct = f"Debit {supplier}'s account with {rand_fmt(double_val)} (double the amount)"
    distractors = [
        f"Debit {supplier}'s account with {rand_fmt(cn_val)}",
        f"Credit {supplier}'s account with {rand_fmt(double_val)}",
        f"Add {rand_fmt(double_val)} on the Creditors Reconciliation Statement",
    ]
    sol = [
        f"1. A credit note represents a reduction in liability (must be debited).",
        f"2. Erroneously crediting {rand_fmt(cn_val)} increased our debt by mistake.",
        f"3. To rectify: Debit {supplier}'s account with double the amount: 2 × {rand_fmt(cn_val)} = {rand_fmt(double_val)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Credit notes reduce liability and belong on the debit side.",
        "If credited by mistake, debit double the amount to correct.",
        "Correction = 2 × {rand_fmt(cn_val)} debit.",
    ]
    return make_reconciliation_question(
        "20_supplier_credit_note_entered_on_wrong_side_of_ledger",
        "Credit Note Posted to Wrong Side of Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Wrong Side Credit Note", cn_val, double_val),
        misconception_tags=["wrong_side_credit_note_double_rule", "ledger_debit_restoration"],
    )


def _b21_invoice_posted_wrong_creditor(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier_a = rng.choice(["Atlas Metals", "Apex Engineering", "Action Plastics"])
    supplier_b = rng.choice(["Zenith Supplies", "Beta Traders", "Delta Hardware"])
    amount = rng.choice([16_000, 22_500, 28_000, 35_000])
    prompt = (
        f"An invoice of {rand_fmt(amount)} from {supplier_a} was correctly recorded in the Creditors Journal "
        f"but was mistakenly posted to the account of {supplier_b} in the Creditors Ledger. "
        "What correcting entry is required in the Creditors Ledger?"
    )
    correct = (
        f"Debit {supplier_b}'s account with {rand_fmt(amount)} and credit {supplier_a}'s account with {rand_fmt(amount)}; "
        "the Creditors Control account requires no adjustment"
    )
    distractors = [
        f"Debit {supplier_a} with {rand_fmt(amount)} and credit {supplier_b} with {rand_fmt(amount)}",
        f"Debit Creditors Control and credit {supplier_a} with {rand_fmt(amount)}",
        f"Deduct {rand_fmt(amount)} from the Creditors Reconciliation Statement of {supplier_a}",
    ]
    sol = [
        f"1. The journal total was correct, so the Creditors Control account in the General Ledger is accurate.",
        f"2. In the subsidiary ledger, {supplier_b} was credited by mistake, while {supplier_a} was omitted.",
        f"3. Correction: Debit {supplier_b} {rand_fmt(amount)} (reversing error) and credit {supplier_a} {rand_fmt(amount)} (recording true liability).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The error is entirely within the subsidiary Creditors Ledger.",
        "Debit the account mistakenly credited; credit the account that was omitted.",
        "Control account is unaffected because the journal total was correct.",
    ]
    return make_reconciliation_question(
        "21_invoice_posted_to_wrong_creditor_account",
        "Invoice Posted to Wrong Creditor Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier_a, amount, amount),
        misconception_tags=["misposted_creditor_account", "subsidiary_ledger_reallocation"],
    )


def _b22_payment_posted_wrong_creditor(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier_x = rng.choice(["Kestrel Supplies", "Spar Distribution", "Reconcile the Creditors Ledger balance against the supplier's statement by separating book errors from statement omissions."])
    supplier_y = rng.choice(["Impala Glass", "Orion Lighting", "Phoenix Timber"])
    amount = rng.choice([12_000, 18_000, 24_000, 30_000])
    prompt = (
        f"An EFT payment of {rand_fmt(amount)} to {supplier_x} was correctly recorded in the CPJ "
        f"but was mistakenly posted to the account of {supplier_y} in the Creditors Ledger. "
        "What is the correcting entry in the Creditors Ledger?"
    )
    correct = (
        f"Credit {supplier_y}'s account with {rand_fmt(amount)} and debit {supplier_x}'s account with {rand_fmt(amount)}"
    )
    distractors = [
        f"Debit {supplier_y} with {rand_fmt(amount)} and credit {supplier_x} with {rand_fmt(amount)}",
        f"Debit Creditors Control and credit Bank with {rand_fmt(amount)}",
        f"Deduct {rand_fmt(amount)} on the monthly statement of {supplier_x}",
    ]
    sol = [
        f"1. {supplier_y}'s account was debited by mistake (improperly reducing their debt).",
        f"2. {supplier_x}'s account should have been debited for the payment made to them.",
        f"3. Correction: Credit {supplier_y} {rand_fmt(amount)} (reversing error) and debit {supplier_x} {rand_fmt(amount)} (recording actual payment).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Reverse the incorrect debit by crediting the wrong creditor.",
        "Debit the correct creditor who actually received the payment.",
        "Credit Supplier Y, Debit Supplier X.",
    ]
    return make_reconciliation_question(
        "22_payment_posted_to_wrong_creditor_account",
        "Payment Posted to Wrong Creditor Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="mirror",
        mirror_vals=(supplier_x, amount, amount),
        misconception_tags=["misposted_payment_correction", "reversing_erroneous_subsidiary_debit"],
    )


def _b23_statement_error_another_client_debited(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Castrol Lubricants", "BHP Metals", "Sappi Forest"])
    wrong_inv = rng.choice([4_500, 6_800, 8_200, 9_500])
    prompt = (
        f"The monthly statement from {supplier} includes Invoice #801 for {rand_fmt(wrong_inv)}. "
        "Upon checking our receiving records and purchase orders, it was established that these goods were ordered by and delivered to another business. "
        "How must this be handled in the reconciliation?"
    )
    correct = (
        f"Deduct {rand_fmt(wrong_inv)} on the Creditors Reconciliation Statement (Credit column) "
        f"and inform {supplier} of their billing error"
    )
    distractors = [
        f"Credit {supplier}'s account in our Creditors Ledger with {rand_fmt(wrong_inv)}",
        f"Debit {supplier}'s account in our Creditors Ledger with {rand_fmt(wrong_inv)}",
        f"Debit Trading Stock and credit Bank with {rand_fmt(wrong_inv)} in CPJ",
    ]
    sol = [
        f"1. The invoice does not belong to our business; we never received or ordered these goods.",
        f"2. Our Creditors Ledger must NOT be changed.",
        f"3. On the Creditors Reconciliation Statement, deduct {rand_fmt(wrong_inv)} from the statement balance (Credit column) to correct the supplier's error.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "This is an error made by the creditor on their own statement.",
        "Do not enter other companies' invoices into your books.",
        "Deduct the incorrect invoice on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "23_statement_error_invoice_of_another_client_debited",
        "Erroneous Debit on Supplier Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 60_000, 0, wrong_inv, 60_000 - wrong_inv),
        misconception_tags=["statement_billing_error", "protection_against_unauthorized_charges"],
    )


def _b24_statement_error_discount_omitted_by_supplier(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Kruger Wholesalers", "Goldfields Mining Supplies", "Vaal Pipes"])
    discount = rng.choice([1_500, 2_200, 3_100, 4_000])
    prompt = (
        f"The business paid an invoice from {supplier} within the agreed discount period and properly recorded a discount of {rand_fmt(discount)}. "
        f"However, the statement from {supplier} failed to credit the discount of {rand_fmt(discount)}. "
        "How must this discrepancy be handled on the Creditors Reconciliation Statement?"
    )
    correct = f"Enter {rand_fmt(discount)} in the Credit column (deduct from statement balance) as discount omitted by supplier"
    distractors = [
        f"Enter {rand_fmt(discount)} in the Debit column (add to statement balance)",
        f"Cancel the discount in our Creditors Ledger by crediting {supplier} with {rand_fmt(discount)}",
        f"Debit Bank with {rand_fmt(discount)} in the Cash Receipts Journal",
    ]
    sol = [
        f"1. The business was entitled to the prompt settlement discount and correctly recorded it in our books.",
        f"2. The supplier made an omission by not crediting the discount on their statement.",
        f"3. On the Creditors Reconciliation Statement: Enter {rand_fmt(discount)} in the Credit column (deducting it from the statement balance).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Our books already recorded the discount.",
        "The creditor's statement is missing the discount credit.",
        "Deduct the discount on the Creditors Reconciliation Statement.",
    ]
    return make_reconciliation_question(
        "24_statement_error_creditor_omitted_discount_granted",
        "Discount Omitted on Creditor Statement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="stmt",
        stmt_vals=(supplier, 75_000, 0, discount, 75_000 - discount),
        misconception_tags=["discount_omitted_by_creditor", "reconciliation_statement_deduction"],
    )


def _b25_statement_error_arithmetic_addition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier = rng.choice(["Southern Cross Steel", "Highveld Agro", "Cape Wire"])
    overcast = rng.choice([1_000, 2_000, 3_000, 5_000])
    stated_total = rng.choice([85_000, 95_000, 110_000])
    true_total = stated_total - overcast
    prompt = (
        f"Upon auditing the monthly statement from {supplier}, it was discovered that the supplier's balance "
        f"was overcast by {rand_fmt(overcast)} due to an addition error (stated as {rand_fmt(stated_total)} instead of {rand_fmt(true_total)}). "
        "What action should be taken in the reconciliation?"
    )
    correct = (
        f"Correct the starting balance on the Creditors Reconciliation Statement to {rand_fmt(true_total)} "
        f"(or enter {rand_fmt(overcast)} in the Credit column to reduce the stated balance) and notify {supplier}"
    )
    distractors = [
        f"Debit our Creditors Ledger with {rand_fmt(overcast)} to match their error",
        f"Credit our Creditors Ledger with {rand_fmt(overcast)} in the General Journal",
        f"Ignore the error as the supplier's statement is legally binding",
    ]
    sol = [
        f"1. Arithmetic errors on supplier statements are not recorded in the business's ledger.",
        f"2. The true balance of the statement is {rand_fmt(stated_total)} - {rand_fmt(overcast)} = {rand_fmt(true_total)}.",
        f"3. Adjust the statement figure on the Creditors Reconciliation Statement by deducting {rand_fmt(overcast)} and request an amended statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Addition errors on supplier statements must be corrected on the reconciliation statement.",
        "Never adjust your ledger for supplier arithmetic errors.",
        "Deduct the overcast amount from the stated balance.",
    ]
    return make_reconciliation_question(
        "25_statement_error_incorrect_arithmetic_or_addition",
        "Statement Arithmetic Addition Error",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Statement Addition Error", stated_total, true_total),
        misconception_tags=["statement_arithmetic_correction", "independent_statement_recalculation"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_mirror_image_accounting_perspective": _b01_mirror_image_perspective,
    "02_matching_invoices_received_cj_vs_statement": _b02_matching_invoices,
    "03_matching_returns_debit_notes_caj_vs_credit_notes": _b03_matching_returns_debit_notes,
    "04_matching_payments_cpj_vs_statement_credits": _b04_matching_payments,
    "05_early_settlement_discount_recording_cpj": _b05_early_settlement_discount,
    "06_discount_disallowed_or_cancelled_accounting": _b06_discount_disallowed_accounting,
    "07_timing_difference_payments_in_transit": _b07_payments_in_transit,
    "08_timing_difference_invoices_in_transit": _b08_invoices_in_transit,
    "09_timing_difference_goods_returned_in_transit": _b09_goods_returned_in_transit,
    "10_distinguishing_timing_differences_vs_ledger_errors": _b10_timing_vs_ledger_errors,
    "11_distinguishing_ledger_errors_vs_statement_errors": _b11_ledger_errors_vs_statement_errors,
    "12_post_dated_cheque_or_future_dated_eft_issued": _b12_post_dated_payment_issued,
    "13_interest_charged_by_creditor_recording_gj": _b13_interest_charged_by_creditor,
    "14_trade_discount_deduction_error_on_invoice": _b14_trade_discount_deduction_error,
    "15_transport_or_delivery_fee_charged_by_creditor": _b15_transport_fee_charged,
    "16_invoice_omitted_from_creditors_journal_correction": _b16_invoice_omitted_from_cj,
    "17_debit_note_omitted_from_creditors_allowances_correction": _b17_debit_note_omitted_from_caj,
    "18_payment_recorded_incorrect_amount_cpj_transposition": _b18_payment_recorded_incorrect_amount,
    "19_supplier_invoice_entered_on_wrong_side_of_ledger": _b19_invoice_entered_wrong_side,
    "20_supplier_credit_note_entered_on_wrong_side_of_ledger": _b20_credit_note_entered_wrong_side,
    "21_invoice_posted_to_wrong_creditor_account": _b21_invoice_posted_wrong_creditor,
    "22_payment_posted_to_wrong_creditor_account": _b22_payment_posted_wrong_creditor,
    "23_statement_error_invoice_of_another_client_debited": _b23_statement_error_another_client_debited,
    "24_statement_error_creditor_omitted_discount_granted": _b24_statement_error_discount_omitted_by_supplier,
    "25_statement_error_incorrect_arithmetic_or_addition": _b25_statement_error_arithmetic_addition,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

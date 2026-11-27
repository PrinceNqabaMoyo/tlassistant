"""Grade 12 Accounting Term 2 Topic 6: Bank reconciliation.
Archetypes 01 through 25 (Pillars 1 & 2: Cash Journal Updates & Bank Reconciliation Statement Compilation).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.term2.bank_reconciliation_common import (
    make_bank_recon_question,
    num_fmt,
    rand_fmt,
)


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


def _b01_internal_control_purpose(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Internal controls over cash management require that a monthly bank reconciliation is prepared independently "
        "of the cashier and bank signatories.\n\n"
        "Refer to the bank reconciliation flow diagram. What is the primary internal control objective of preparing a "
        "monthly Bank Reconciliation Statement?"
    )
    correct = "To safeguard cash assets by detecting unrecorded transactions, banking timing differences, and unauthorised withdrawals or fraud promptly"
    distractors = [
        "To calculate the maximum tax deductible bank charges allowable by SARS for the financial year",
        "To negotiate higher credit interest rates and lower overdraft facilities with the commercial bank",
        "To replace the cash payments and cash receipts journals with official bank statements",
    ]
    sol = [
        "The Bank Reconciliation Statement compares internal business accounting records (Cash Books/Bank account) with independent third-party bank records.",
        "It ensures that all cash transactions are genuine, verified, and that errors or fraud (such as unauthorised debits) are detected immediately.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Reconciling cash records serves an internal control and security purpose.",
        "It detects theft, bank errors, and timing differences between the bank and business books.",
        "The objective is cash safeguarding and error/fraud detection.",
    ]
    return make_bank_recon_question(
        "01_internal_control_purpose_of_bank_reconciliation",
        "Internal Control Purpose of Bank Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 15_000, 55_000),
        misconception_tags=["internal_control_cash_objective", "bank_reconciliation_purpose"],
    )


def _b02_timing_vs_errors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During a bank reconciliation audit, an accountant encounters the following two items:\n"
        "Item X: A deposit of R15 000 made at the ATM on the last day of the month not yet on the bank statement.\n"
        "Item Y: A cheque of R8 400 correctly drawn in payment of an invoice was entered in the CPJ as R4 800.\n\n"
        "How are Item X and Item Y classified in the reconciliation process?"
    )
    correct = "Item X is a timing difference (BRS); Item Y is an accounting error requiring correction in the CPJ"
    distractors = [
        "Both Item X and Item Y are timing differences to be entered in the Bank Reconciliation Statement",
        "Both Item X and Item Y are accounting errors requiring journal corrections in the CRJ and CPJ",
        "Item X is an accounting error in the bank statement; Item Y is a timing difference in the BRS",
    ]
    sol = [
        "Item X (Deposit in transit): The business recorded the deposit, but the bank needs clearing time. This is a timing difference handled in the BRS.",
        "Item Y (Transposition error): The business undercast its CPJ payment by R3 600. This is an internal accounting error to be corrected in the CPJ.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Timing differences arise from banking processing delays and are entered on the BRS.",
        "Incorrect numbers written in journals are accounting errors and must be fixed in the cash journals.",
        "Item X belongs in BRS; Item Y belongs in CPJ.",
    ]
    return make_bank_recon_question(
        "02_timing_differences_vs_accounting_errors_classification",
        "Timing Differences vs Accounting Errors Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(60_000, 25_000, 18_000, 67_000),
        misconception_tags=["timing_difference_vs_error_confusion", "brs_vs_journal_classification"],
    )


def _b03_crj_direct_deposit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtor_name = rng.choice(["T. Mokoena", "S. Sithole", "B. Khumalo", "J. Van Der Merwe"])
    amount = rng.randint(8, 25) * 1_000
    pre_crj = rng.randint(40, 80) * 1_000
    new_crj = pre_crj + amount

    prompt = (
        f"The February 2024 Bank Statement of Bloemfontein Traders Ltd shows an electronic direct deposit of {rand_fmt(amount)} "
        f"made by debtor {debtor_name} in settlement of his account. This transaction has not yet been recorded in the business books.\n\n"
        f"The provisional total of the Cash Receipts Journal (CRJ) was {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the updated CRJ total after recording this direct deposit."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - amount),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 5_000),
    ]
    sol = [
        f"Direct deposits received from debtors represent cash receipts that increase business funds.",
        f"This transaction must be entered in the Cash Receipts Journal: {rand_fmt(pre_crj)} + {rand_fmt(amount)}.",
        f"Updated CRJ Total = {correct}.",
    ]
    hints = [
        "Direct deposits shown on the bank statement must be added to the Cash Receipts Journal.",
        f"Add {rand_fmt(amount)} to the provisional CRJ total of {rand_fmt(pre_crj)}.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(amount)} = {correct}.",
    ]
    return make_bank_recon_question(
        "03_crj_direct_deposit_by_debtor",
        "Direct Deposit by Debtor CRJ Update",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, new_crj, 30_000, 50_000 + new_crj - 30_000),
        misconception_tags=["direct_deposit_cpj_deduction_error", "crj_addition_rule"],
    )


def _b04_crj_interest_received(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interest_val = rng.randint(4, 18) * 500
    pre_crj = rng.randint(35, 70) * 1_000
    new_crj = pre_crj + interest_val

    prompt = (
        f"The monthly bank statement of Sandton Logistics Ltd reflects credit interest of {rand_fmt(interest_val)} "
        f"earned on the favourable bank current account balance.\n\n"
        f"The provisional CRJ total before this entry was {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the new CRJ total after bringing interest on current account into the accounting records."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - interest_val),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 1_000),
    ]
    sol = [
        f"Credit interest earned on a bank account is revenue/income for the business.",
        f"It is entered into the Cash Receipts Journal: {rand_fmt(pre_crj)} + {rand_fmt(interest_val)}.",
        f"Updated CRJ Total = {correct}.",
    ]
    hints = [
        "Interest earned on a favourable bank balance is recorded in the CRJ.",
        "Add the interest to the provisional CRJ total.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(interest_val)} = {correct}.",
    ]
    return make_bank_recon_question(
        "04_crj_interest_earned_on_current_account",
        "Interest Earned on Current Account CRJ Update",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(45_000, new_crj, 20_000, 45_000 + new_crj - 20_000),
        misconception_tags=["credit_interest_cpj_error", "interest_revenue_crj_addition"],
    )


def _b05_stale_cheque_writeback(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(5, 18) * 1_000
    pre_crj = rng.randint(50, 90) * 1_000
    new_crj = pre_crj + cheque_val

    prompt = (
        f"Cheque No. 412 for {rand_fmt(cheque_val)} was issued 7 months ago to supplier Tool World in payment of an account. "
        f"The cheque was never presented to the bank and has now exceeded its 6-month validity period (stale cheque).\n\n"
        f"The provisional CRJ total before adjustment was {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the updated CRJ total after writing back this stale cheque."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - cheque_val),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + cheque_val),
    ]
    sol = [
        f"A cheque older than 6 months becomes stale and will not be honoured by the bank.",
        f"To cancel the original payment, the amount is written back in the Cash Receipts Journal (or CPJ with negative entry): {rand_fmt(pre_crj)} + {rand_fmt(cheque_val)}.",
        f"Updated CRJ Total = {correct}.",
    ]
    hints = [
        "A stale cheque was originally recorded as an outflow in the CPJ.",
        "To reverse and cancel it, enter the amount in the CRJ.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(cheque_val)} = {correct}.",
    ]
    return make_bank_recon_question(
        "05_crj_stale_cheque_written_back",
        "Stale Cheque Written Back in CRJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(60_000, new_crj, 30_000, 60_000 + new_crj - 30_000),
        misconception_tags=["stale_cheque_cpj_addition_error", "stale_cheque_crj_reversal"],
    )


def _b06_unrecorded_eft_settlement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    eft_val = rng.randint(12, 35) * 1_000
    pre_crj = rng.randint(45, 85) * 1_000
    new_crj = pre_crj + eft_val

    prompt = (
        f"The bank statement shows an unrecorded electronic settlement of {rand_fmt(eft_val)} from an online client. "
        f"Draft CRJ total before this entry is {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the corrected CRJ total."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - eft_val),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 2_000),
    ]
    sol = [
        f"Unrecorded electronic deposits must be brought into account in the Cash Receipts Journal.",
        f"Updated CRJ = {rand_fmt(pre_crj)} + {rand_fmt(eft_val)} = {correct}.",
    ]
    hints = [
        "Add unrecorded cash receipts to the CRJ.",
        f"Evaluate {rand_fmt(pre_crj)} + {rand_fmt(eft_val)} carefully and verify the Rand amount.",
        "Make sure to add the settlement amount.",
    ]
    return make_bank_recon_question(
        "06_crj_unrecorded_eft_settlement",
        "Unrecorded Online EFT Settlement in CRJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, new_crj, 25_000, 50_000 + new_crj - 25_000),
        misconception_tags=["eft_settlement_omission", "crj_addition_rule"],
    )


def _b07_cpj_bank_charges(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    service_fees = rng.randint(4, 12) * 200
    levy = rng.randint(2, 6) * 100
    terminal_fees = rng.randint(5, 15) * 250
    total_charges = service_fees + levy + terminal_fees
    pre_cpj = rng.randint(30, 60) * 1_000
    new_cpj = pre_cpj + total_charges

    prompt = (
        f"The February 2024 Bank Statement of Nelspruit Retailers Ltd reflects the following bank charges:\n"
        f"- Monthly service fees: {rand_fmt(service_fees)}\n"
        f"- Cash deposit handling levy: {rand_fmt(levy)}\n"
        f"- Credit card point-of-sale terminal fees: {rand_fmt(terminal_fees)}\n\n"
        f"The provisional total of the Cash Payments Journal (CPJ) was {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the updated CPJ total after recording all bank charges."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - total_charges),
        rand_fmt(pre_cpj + service_fees),
        rand_fmt(new_cpj + 1_000),
    ]
    sol = [
        f"Total bank charges = {rand_fmt(service_fees)} + {rand_fmt(levy)} + {rand_fmt(terminal_fees)} = {rand_fmt(total_charges)}.",
        f"Bank charges are cash outflows and are added to the Cash Payments Journal: {rand_fmt(pre_cpj)} + {rand_fmt(total_charges)}.",
        f"Updated CPJ Total = {correct}.",
    ]
    hints = [
        "Bank charges reduce cash and must be recorded in the CPJ.",
        f"Sum the bank charges ({rand_fmt(total_charges)}) and add to provisional CPJ ({rand_fmt(pre_cpj)}).",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(total_charges)} = {correct}.",
    ]
    return make_bank_recon_question(
        "07_cpj_bank_charges_aggregation",
        "Bank Charges Aggregation in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(40_000, 30_000, new_cpj, 40_000 + 30_000 - new_cpj),
        misconception_tags=["bank_charges_crj_error", "bank_charges_cpj_addition"],
    )


def _b08_cpj_interest_on_overdraft(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overdraft_interest = rng.randint(4, 15) * 500
    pre_cpj = rng.randint(40, 75) * 1_000
    new_cpj = pre_cpj + overdraft_interest

    prompt = (
        f"First National Bank debited the company's account with {rand_fmt(overdraft_interest)} for interest on bank overdraft. "
        f"The provisional total of the CPJ was {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the new CPJ total after recording the interest on overdraft."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - overdraft_interest),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + 2_000),
    ]
    sol = [
        f"Interest on overdraft is a finance cost paid to the bank.",
        f"It is recorded as an outflow in the Cash Payments Journal: {rand_fmt(pre_cpj)} + {rand_fmt(overdraft_interest)}.",
        f"Updated CPJ Total = {correct}.",
    ]
    hints = [
        "Interest on an overdrawn bank account is an expense recorded in the CPJ.",
        "Add the overdraft interest to the provisional CPJ total.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(overdraft_interest)} = {correct}.",
    ]
    return make_bank_recon_question(
        "08_cpj_interest_on_overdrawn_bank_account",
        "Interest on Bank Overdraft in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 25_000, new_cpj, 50_000 + 25_000 - new_cpj),
        misconception_tags=["overdraft_interest_crj_confusion", "finance_cost_cpj_entry"],
    )


def _b09_cpj_debit_order_insurance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debit_order = rng.randint(6, 18) * 1_000
    pre_cpj = rng.randint(50, 95) * 1_000
    new_cpj = pre_cpj + debit_order

    prompt = (
        f"The bank statement shows an authorized debit order of {rand_fmt(debit_order)} paid to Old Mutual for monthly business "
        f"insurance. This debit order had not yet been recorded in the company's accounting records.\n\n"
        f"Provisional CPJ total: {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the updated CPJ total."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - debit_order),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + debit_order),
    ]
    sol = [
        f"Debit orders are automatic deductions made by third parties through the bank.",
        f"They represent cash payments and must be entered in the CPJ: {rand_fmt(pre_cpj)} + {rand_fmt(debit_order)}.",
        f"Updated CPJ Total = {correct}.",
    ]
    hints = [
        "A debit order is an automatic payment from the bank account.",
        "Record it in the Cash Payments Journal.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(debit_order)} = {correct}.",
    ]
    return make_bank_recon_question(
        "09_cpj_unrecorded_debit_order_insurance",
        "Unrecorded Debit Order Insurance in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(55_000, 30_000, new_cpj, 55_000 + 30_000 - new_cpj),
        misconception_tags=["debit_order_crj_error", "debit_order_cpj_addition"],
    )


def _b10_cpj_stop_order_loan(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stop_order = rng.randint(12, 35) * 1_000
    pre_cpj = rng.randint(60, 110) * 1_000
    new_cpj = pre_cpj + stop_order

    prompt = (
        f"A recurring stop order instruction of {rand_fmt(stop_order)} for the monthly repayment of a vehicle finance loan "
        f"appeared on the bank statement on 28 February 2024, not yet entered in the cash journals.\n\n"
        f"Provisional CPJ total: {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the updated CPJ total."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - stop_order),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + 5_000),
    ]
    sol = [
        f"A stop order is an instruction given by the account holder to the bank to pay a fixed amount on a recurring date.",
        f"This payment is recorded in the Cash Payments Journal: {rand_fmt(pre_cpj)} + {rand_fmt(stop_order)}.",
        f"Updated CPJ Total = {correct}.",
    ]
    hints = [
        "Stop orders are payments made by the bank and belong in the CPJ.",
        "Add the stop order amount to the provisional CPJ total.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(stop_order)} = {correct}.",
    ]
    return make_bank_recon_question(
        "10_cpj_unrecorded_stop_order_loan_repayment",
        "Stop Order Loan Repayment in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(70_000, 35_000, new_cpj, 70_000 + 35_000 - new_cpj),
        misconception_tags=["stop_order_vs_debit_order_misconception", "stop_order_cpj_addition"],
    )


def _b11_cpj_dishonoured_cheque(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtor = rng.choice(["G. Zuma", "P. Naidoo", "L. Botha", "D. Mokoena"])
    cheque_val = rng.randint(4, 16) * 1_000
    pre_cpj = rng.randint(40, 80) * 1_000
    new_cpj = pre_cpj + cheque_val

    prompt = (
        f"A cheque of {rand_fmt(cheque_val)} received from debtor {debtor} was returned by the bank marked 'R/D' "
        f"(Refer to Drawer - insufficient funds). The cheque had been banked and recorded in the CRJ earlier in the month.\n\n"
        f"The provisional total of the CPJ was {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the new CPJ total after recording the dishonoured cheque."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - cheque_val),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + cheque_val),
    ]
    sol = [
        f"When a customer cheque bounces (R/D), the previous receipt is reversed by recording the payment in the Cash Payments Journal.",
        f"Debit: Debtors Control ({debtor}), Credit: Bank.",
        f"Updated CPJ = {rand_fmt(pre_cpj)} + {rand_fmt(cheque_val)} = {correct}.",
    ]
    hints = [
        "A dishonoured (R/D) cheque received from a debtor is reversed in the CPJ.",
        "Add the bounced cheque amount to the CPJ total.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(cheque_val)} = {correct}.",
    ]
    return make_bank_recon_question(
        "11_cpj_dishonoured_cheque_refer_to_drawer",
        "Dishonoured (R/D) Cheque Reversal in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(45_000, 20_000, new_cpj, 45_000 + 20_000 - new_cpj),
        misconception_tags=["dishonoured_cheque_crj_deduction_error", "rd_cheque_cpj_entry"],
    )


def _b12_dishonoured_cheque_discount(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtor = rng.choice(["K. Pillay", "M. Van Zyl", "N. Dlamini"])
    cheque_val = 18_000
    discount_val = 2_000  # Total debt settled was 20 000

    prompt = (
        f"Debtor {debtor} settled his debt of R20 000 by paying {rand_fmt(cheque_val)} and was granted a settlement discount "
        f"of {rand_fmt(discount_val)}. His cheque has now been returned by the bank marked 'R/D'.\n\n"
        f"How must the settlement discount of {rand_fmt(discount_val)} be accounted for in the accounting records?"
    )
    correct = f"Cancel the discount by entering {rand_fmt(discount_val)} in the General Journal (Debit Debtors Control, Credit Discount Allowed)"
    distractors = [
        f"Enter {rand_fmt(discount_val)} in the Cash Payments Journal under Bank column",
        f"Enter {rand_fmt(discount_val)} in the Cash Receipts Journal under Discount Received column",
        f"No entry is made for discount because the bank statement only reflects the cheque of {rand_fmt(cheque_val)}",
    ]
    sol = [
        f"Because the debtor's payment was dishonoured, the debtor is no longer entitled to the settlement discount.",
        f"The discount must be cancelled via the General Journal: Debit Debtors Control ({debtor}) {rand_fmt(discount_val)}, Credit Discount Allowed {rand_fmt(discount_val)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A debtor whose cheque bounces loses the early settlement discount.",
        "The discount cannot be reversed in the cash books because no cash was involved.",
        "It is reversed in the General Journal: Debit Debtors Control, Credit Discount Allowed.",
    ]
    return make_bank_recon_question(
        "12_cpj_dishonoured_cheque_discount_cancellation",
        "Dishonoured Cheque Discount Cancellation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 30_000, 40_000),
        misconception_tags=["discount_cancellation_in_cash_book_error", "general_journal_discount_reversal"],
    )


def _b13_overcast_crj_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overcast_val = rng.randint(2, 8) * 1_000
    pre_cpj = rng.randint(40, 80) * 1_000
    new_cpj = pre_cpj + overcast_val

    prompt = (
        f"An inspection of the Cash Receipts Journal (CRJ) revealed that the Bank column total had been overcast "
        f"(over-added) by {rand_fmt(overcast_val)}.\n\n"
        f"To rectify this error, an entry can be made in the Cash Payments Journal (CPJ).\n\n"
        f"Provisional CPJ total: {rand_fmt(pre_cpj)}. Calculate the updated CPJ total after correcting this overcast error."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - overcast_val),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + overcast_val),
    ]
    sol = [
        f"An overcast in the CRJ artificially inflated recorded cash receipts.",
        f"To reduce the bank balance back to its correct level, an offsetting entry of {rand_fmt(overcast_val)} is made in the CPJ: {rand_fmt(pre_cpj)} + {rand_fmt(overcast_val)}.",
        f"Updated CPJ Total = {correct}.",
    ]
    hints = [
        "An overcast in CRJ means too much was recorded as receipts.",
        "Compensate by adding the overcast amount to the CPJ payments.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(overcast_val)} = {correct}.",
    ]
    return make_bank_recon_question(
        "13_cpj_erroneous_overcast_correction_in_crj",
        "CRJ Overcast Correction in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 25_000, new_cpj, 50_000 + 25_000 - new_cpj),
        misconception_tags=["overcast_subtraction_error", "compensating_journal_entry"],
    )


def _b14_overcast_cpj_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overcast_val = rng.randint(3, 9) * 1_000
    pre_crj = rng.randint(45, 90) * 1_000
    new_crj = pre_crj + overcast_val

    prompt = (
        f"The Bank column in the Cash Payments Journal (CPJ) was overcast by {rand_fmt(overcast_val)}.\n\n"
        f"Provisional CRJ total: {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the corrected CRJ total when correcting this error via the cash receipts journal."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - overcast_val),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 1_000),
    ]
    sol = [
        f"An overcast in the CPJ overstated payments.",
        f"To restore the bank account to its proper balance, enter the overcast amount in the CRJ: {rand_fmt(pre_crj)} + {rand_fmt(overcast_val)}.",
        f"Updated CRJ Total = {correct}.",
    ]
    hints = [
        "CPJ overcast overstates payments.",
        "Fix by adding the difference to the CRJ.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(overcast_val)} = {correct}.",
    ]
    return make_bank_recon_question(
        "14_crj_erroneous_overcast_correction_in_cpj",
        "CPJ Overcast Correction in CRJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, new_crj, 35_000, 50_000 + new_crj - 35_000),
        misconception_tags=["cpj_overcast_deduction_error", "crj_compensating_addition"],
    )


def _b15_adjusted_bank_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    init_dr = rng.randint(30, 60) * 1_000  # Favourable opening balance
    final_crj = rng.randint(40, 80) * 1_000
    final_cpj = rng.randint(35, 65) * 1_000
    adj_balance = init_dr + final_crj - final_cpj

    prompt = (
        f"The General Ledger Bank Account of Tzaneen Traders Ltd on 1 February 2024 had a favourable debit balance "
        f"of {rand_fmt(init_dr)}. For February 2024, the finalized cash book totals after all adjustments were:\n\n"
        f"- Cash Receipts Journal (CRJ): {rand_fmt(final_crj)}\n"
        f"- Cash Payments Journal (CPJ): {rand_fmt(final_cpj)}\n\n"
        f"Refer to the bank reconciliation flow diagram. Calculate the adjusted closing balance of the Bank Account "
        f"in the General Ledger on 28 February 2024."
    )
    correct = rand_fmt(adj_balance)
    distractors = [
        rand_fmt(init_dr + final_cpj - final_crj),
        rand_fmt(final_crj - final_cpj),
        rand_fmt(adj_balance + 10_000),
    ]
    sol = [
        f"Bank Account in General Ledger:\n"
        f"Opening Balance (Debit): +{rand_fmt(init_dr)}\n"
        f"+ Total Receipts (CRJ): +{rand_fmt(final_crj)}\n"
        f"- Total Payments (CPJ): -{rand_fmt(final_cpj)}\n"
        f"Adjusted Closing Bank Balance = {rand_fmt(init_dr)} + {rand_fmt(final_crj)} - {rand_fmt(final_cpj)} = {correct}.",
    ]
    hints = [
        "Opening debit balance + CRJ receipts - CPJ payments = closing balance.",
        f"Evaluate {rand_fmt(init_dr)} + {rand_fmt(final_crj)} - {rand_fmt(final_cpj)} carefully and verify the Rand amount.",
        "Make sure to subtract CPJ payments.",
    ]
    return make_bank_recon_question(
        "15_adjusted_bank_account_balance_calculation",
        "Adjusted Bank Account Closing Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(init_dr, final_crj, final_cpj, adj_balance),
        misconception_tags=["opening_balance_sign_error", "adjusted_bank_account_formula"],
    )


def _b16_bank_statement_favourable_vs_unfavourable(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In the Bank Reconciliation Statement, what is the correct placement for the balance per Bank Statement "
        "when the statement reflects:\n"
        "1. A Credit balance of R25 000?\n"
        "2. A Debit balance of R14 000?"
    )
    correct = "Credit balance is placed on the Credit side (Favourable); Debit balance is placed on the Debit side (Overdraft)"
    distractors = [
        "Credit balance is placed on the Debit side; Debit balance is placed on the Credit side",
        "Both Credit and Debit balances are placed on the Debit side of the BRS",
        "Both Credit and Debit balances are placed on the Credit side of the BRS",
    ]
    sol = [
        "From the bank's perspective (liability to account holder), a Credit balance is money owed to the client (favourable).",
        "A Debit balance on the bank statement indicates an overdrawn account (overdraft liability of the business).",
        "Therefore, in the BRS: Credit balance per Bank Statement goes to the Credit column; Debit balance goes to the Debit column.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The bank's books are the mirror image of the business books.",
        "A credit balance on a bank statement is positive/favourable.",
        "In the BRS, match the bank statement column: Credit on bank statement = Credit in BRS.",
    ]
    return make_bank_recon_question(
        "16_bank_statement_favourable_vs_unfavourable_balance",
        "Bank Statement Favourable vs Overdraft BRS Placement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(25_000, 10_000, 8_000, 27_000),
        misconception_tags=["bank_statement_debit_credit_mirror_confusion", "brs_column_placement"],
    )


def _b17_outstanding_deposit_brs(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    dep_val = rng.randint(15, 45) * 1_000

    prompt = (
        f"A deposit of {rand_fmt(dep_val)} made on 28 February 2024 at 16:30 does not appear on the February Bank Statement.\n\n"
        f"How must this outstanding deposit in transit be recorded in the Bank Reconciliation Statement (BRS) on 28 February 2024?"
    )
    correct = f"Credit column of the Bank Reconciliation Statement for {rand_fmt(dep_val)}"
    distractors = [
        f"Debit column of the Bank Reconciliation Statement for {rand_fmt(dep_val)}",
        f"Entered in the Cash Payments Journal to reverse the deposit",
        f"Deducted from the Cash Receipts Journal for March",
    ]
    sol = [
        f"An outstanding deposit has already been debited to the Bank Account via the CRJ.",
        f"The bank has not yet credited the company's account.",
        f"To reconcile, it must be credited in the BRS: {correct}.",
    ]
    hints = [
        "The deposit is already in the business books, but missing from the bank statement.",
        "The bank will credit this deposit when processed.",
        f"It is placed in the Credit column of the BRS for {rand_fmt(dep_val)}.",
    ]
    return make_bank_recon_question(
        "17_outstanding_deposit_in_transit_brs",
        "Outstanding Deposit in Transit BRS Placement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(40_000, dep_val, 15_000, 40_000 + dep_val - 15_000),
        misconception_tags=["deposit_in_transit_debit_error", "brs_outstanding_deposit_credit"],
    )


def _b18_outstanding_cheques_listing(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    c1 = rng.randint(5, 12) * 1_000
    c2 = rng.randint(8, 20) * 1_000
    tot_cheques = c1 + c2

    prompt = (
        f"A comparison between the CPJ and the Bank Statement on 30 June 2024 reveals two outstanding cheques:\n"
        f"- Cheque 811: {rand_fmt(c1)}\n"
        f"- Cheque 815: {rand_fmt(c2)}\n\n"
        f"Refer to the BRS schedule diagram. In which column and at what total amount are these outstanding cheques entered in the BRS?"
    )
    correct = f"Debit column of the Bank Reconciliation Statement for {rand_fmt(tot_cheques)}"
    distractors = [
        f"Credit column of the Bank Reconciliation Statement for {rand_fmt(tot_cheques)}",
        f"Debit column of the Cash Receipts Journal for {rand_fmt(tot_cheques)}",
        f"Credit column of the Bank Account in the General Ledger for {rand_fmt(tot_cheques)}",
    ]
    sol = [
        f"Outstanding cheques were credited in the CPJ (business books), but have not yet been debited by the bank.",
        f"In the BRS, they are listed in the Debit column: {rand_fmt(c1)} + {rand_fmt(c2)} = {rand_fmt(tot_cheques)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Unpresented/outstanding cheques are payments not yet processed by the bank.",
        "When the bank processes them, it will debit the account.",
        f"Enter in the Debit column of the BRS for {rand_fmt(tot_cheques)}.",
    ]
    return make_bank_recon_question(
        "18_outstanding_cheques_listing_and_aging",
        "Outstanding Cheques BRS Placement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(50_000, 20_000, tot_cheques, 50_000 + 20_000 - tot_cheques),
        misconception_tags=["outstanding_cheque_credit_error", "brs_unpresented_cheques_debit"],
    )


def _b19_outstanding_eft_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    eft_val = rng.randint(18, 55) * 1_000

    prompt = (
        f"On 31 March 2024, online payments (EFTs) totaling {rand_fmt(eft_val)} were authorized in the CPJ for supplier accounts, "
        f"but will only clear on the bank statement on 1 April 2024.\n\n"
        f"Where is this amount recorded in the 31 March 2024 reconciliation?"
    )
    correct = f"Debit column of the Bank Reconciliation Statement as Outstanding Electronic Payments of {rand_fmt(eft_val)}"
    distractors = [
        f"Credit column of the Bank Reconciliation Statement as Outstanding Deposits of {rand_fmt(eft_val)}",
        f"Entered in the Cash Receipts Journal for March as an unrecorded inflow of {rand_fmt(eft_val)}",
        f"Omitted completely until April when it appears on the bank statement",
    ]
    sol = [
        f"Authorized EFT payments recorded in the CPJ but not yet cleared by the bank are outstanding payments.",
        f"Like outstanding cheques, they appear in the Debit column of the Bank Reconciliation Statement: {rand_fmt(eft_val)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Pending EFTs are timing differences similar to unpresented cheques.",
        "They are placed in the Debit column of the BRS.",
        f"Amount: {rand_fmt(eft_val)} in Debit column.",
    ]
    return make_bank_recon_question(
        "19_outstanding_electronic_funds_transfers_brs",
        "Outstanding EFT Payments in BRS",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(60_000, 25_000, eft_val, 60_000 + 25_000 - eft_val),
        misconception_tags=["eft_pending_omission_error", "brs_outstanding_eft_debit"],
    )


def _b20_bank_error_incorrect_debit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    err_val = rng.randint(4, 18) * 1_000

    prompt = (
        f"The February bank statement reflects an unauthorized debit of {rand_fmt(err_val)} for a cheque drawn by "
        f"another entity, 'Polokwane Spares Ltd'. The bank confirmed this was a processing error on their part.\n\n"
        f"How must this bank error be dealt with in the February bank reconciliation?"
    )
    correct = f"Credit column of the Bank Reconciliation Statement as 'Incorrect debit by bank' of {rand_fmt(err_val)}"
    distractors = [
        f"Debit column of the Bank Reconciliation Statement as 'Incorrect credit by bank' of {rand_fmt(err_val)}",
        f"Entered as a cash payment in the CPJ of {rand_fmt(err_val)}",
        f"Entered as a cash receipt in the CRJ of {rand_fmt(err_val)}",
    ]
    sol = [
        f"Because this is an error made by the bank (not the business), it is NOT recorded in the cash journals.",
        f"The bank incorrectly debited (reduced) the account. The correction required by the bank is to credit the account.",
        f"In the BRS: Credit column as 'Incorrect debit by bank': {rand_fmt(err_val)}.",
    ]
    hints = [
        "Errors made by the bank are corrected in the Bank Reconciliation Statement, not in the journals.",
        "The bank wrongly debited the account, so the BRS must Credit it to offset the error.",
        f"Credit column of the BRS for {rand_fmt(err_val)}.",
    ]
    return make_bank_recon_question(
        "20_bank_error_incorrect_debit_by_bank",
        "Bank Error Incorrect Debit in BRS",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(45_000, err_val, 10_000, 45_000 + err_val - 10_000),
        misconception_tags=["bank_error_journal_entry_error", "brs_incorrect_debit_credit"],
    )


def _b21_bank_error_incorrect_credit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    err_val = rng.randint(5, 20) * 1_000

    prompt = (
        f"The bank statement of Kimberley Wholesalers Ltd shows an erroneous deposit of {rand_fmt(err_val)} credited in error "
        f"by the bank to the company's account instead of another customer's account.\n\n"
        f"Where and how is this bank error reflected in the reconciliation?"
    )
    correct = f"Debit column of the Bank Reconciliation Statement as 'Incorrect deposit credited in error by bank' of {rand_fmt(err_val)}"
    distractors = [
        f"Credit column of the Bank Reconciliation Statement as 'Incorrect deposit' of {rand_fmt(err_val)}",
        f"Entered in the Cash Payments Journal to reverse the deposit",
        f"Entered in the Cash Receipts Journal as Other Income",
    ]
    sol = [
        f"This is a bank error: the bank mistakenly increased (credited) the balance.",
        f"No journal entry is made by the business.",
        f"In the BRS: It is placed in the Debit column to cancel the bank's erroneous credit: {rand_fmt(err_val)}.",
    ]
    hints = [
        "The bank wrongly credited the account.",
        "The BRS must Debit this amount to cancel the error.",
        f"Debit column of the BRS for {rand_fmt(err_val)}.",
    ]
    return make_bank_recon_question(
        "21_bank_error_incorrect_credit_by_bank",
        "Bank Error Incorrect Credit in BRS",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(55_000, 15_000, err_val, 55_000 + 15_000 - err_val),
        misconception_tags=["incorrect_credit_journal_entry_error", "brs_incorrect_credit_debit"],
    )


def _b22_understated_cpj_transposition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_paid = 5_400
    entered_cpj = 4_500
    understated_diff = actual_paid - entered_cpj  # 900
    pre_cpj = 45_000
    new_cpj = pre_cpj + understated_diff

    prompt = (
        f"A payment of {rand_fmt(actual_paid)} to creditor Delta Supplies was entered incorrectly in the Cash Payments Journal "
        f"(CPJ) as {rand_fmt(entered_cpj)}. The bank statement shows the correct amount of {rand_fmt(actual_paid)}.\n\n"
        f"The provisional CPJ total was {rand_fmt(pre_cpj)}.\n\n"
        f"Calculate the corrected CPJ total after fixing this transposition error."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - understated_diff),
        rand_fmt(pre_cpj + actual_paid),
        rand_fmt(new_cpj + 1_000),
    ]
    sol = [
        f"Actual payment: {rand_fmt(actual_paid)}; Recorded in CPJ: {rand_fmt(entered_cpj)}.",
        f"The payment was understated by: {rand_fmt(actual_paid)} - {rand_fmt(entered_cpj)} = {rand_fmt(understated_diff)}.",
        f"Because too little was entered as a payment, add the difference to the CPJ: {rand_fmt(pre_cpj)} + {rand_fmt(understated_diff)} = {correct}.",
    ]
    hints = [
        "The business entered R4 500 instead of R5 400 (understated payment).",
        f"Add the difference of {rand_fmt(understated_diff)} to the CPJ.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(understated_diff)} = {correct}.",
    ]
    return make_bank_recon_question(
        "22_business_error_understated_payment_in_cpj",
        "CPJ Understated Payment Transposition Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, new_cpj, 50_000 + 20_000 - new_cpj),
        misconception_tags=["transposition_subtraction_error", "understated_payment_cpj_addition"],
    )


def _b23_overstated_cpj_transposition(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_paid = 1_200
    entered_cpj = 2_100
    overstated_diff = entered_cpj - actual_paid  # 900
    pre_crj = 40_000
    new_crj = pre_crj + overstated_diff

    prompt = (
        f"A payment of {rand_fmt(actual_paid)} for trading stationery was mistakenly recorded in the CPJ as {rand_fmt(entered_cpj)}. "
        f"The bank statement shows the correct amount of {rand_fmt(actual_paid)}.\n\n"
        f"To correct this overstated payment, an entry can be made in the Cash Receipts Journal (CRJ).\n\n"
        f"Provisional CRJ total: {rand_fmt(pre_crj)}. Calculate the corrected CRJ total."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - overstated_diff),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 1_000),
    ]
    sol = [
        f"Actual payment: {rand_fmt(actual_paid)}; Recorded payment: {rand_fmt(entered_cpj)}.",
        f"The payment was overstated by: {rand_fmt(entered_cpj)} - {rand_fmt(actual_paid)} = {rand_fmt(overstated_diff)}.",
        f"To refund/cancel the excess payment, enter the difference in the CRJ: {rand_fmt(pre_crj)} + {rand_fmt(overstated_diff)} = {correct}.",
    ]
    hints = [
        "Payments were overstated by R900.",
        "Offset this by recording R900 in the CRJ.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(overstated_diff)} = {correct}.",
    ]
    return make_bank_recon_question(
        "23_business_error_overstated_payment_in_cpj",
        "CPJ Overstated Payment Correction in CRJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(45_000, new_crj, 25_000, 45_000 + new_crj - 25_000),
        misconception_tags=["overstated_payment_crj_addition", "transposition_correction"],
    )


def _b24_understated_crj_deposit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_deposit = 9_800
    entered_crj = 8_900
    understated_diff = actual_deposit - entered_crj  # 900
    pre_crj = 50_000
    new_crj = pre_crj + understated_diff

    prompt = (
        f"A cash deposit of {rand_fmt(actual_deposit)} was entered in the CRJ as {rand_fmt(entered_crj)}. "
        f"The bank statement shows the correct deposit of {rand_fmt(actual_deposit)}.\n\n"
        f"Provisional CRJ total: {rand_fmt(pre_crj)}.\n\n"
        f"Calculate the corrected CRJ total after adding the understated amount."
    )
    correct = rand_fmt(new_crj)
    distractors = [
        rand_fmt(pre_crj - understated_diff),
        rand_fmt(pre_crj),
        rand_fmt(new_crj + 1_000),
    ]
    sol = [
        f"Deposit was recorded as {rand_fmt(entered_crj)} instead of {rand_fmt(actual_deposit)}.",
        f"Understatement = {rand_fmt(actual_deposit)} - {rand_fmt(entered_crj)} = {rand_fmt(understated_diff)}.",
        f"Add the difference to the CRJ: {rand_fmt(pre_crj)} + {rand_fmt(understated_diff)} = {correct}.",
    ]
    hints = [
        "Receipts were understated by R900.",
        "Add R900 to the CRJ.",
        f"{rand_fmt(pre_crj)} + {rand_fmt(understated_diff)} = {correct}.",
    ]
    return make_bank_recon_question(
        "24_business_error_understated_deposit_in_crj",
        "CRJ Understated Deposit Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(40_000, new_crj, 20_000, 40_000 + new_crj - 20_000),
        misconception_tags=["crj_understated_addition", "transposition_deposit_error"],
    )


def _b25_overstated_crj_deposit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_deposit = 3_400
    entered_crj = 4_300
    overstated_diff = entered_crj - actual_deposit  # 900
    pre_cpj = 35_000
    new_cpj = pre_cpj + overstated_diff

    prompt = (
        f"A cash deposit of {rand_fmt(actual_deposit)} was entered in the CRJ as {rand_fmt(entered_crj)}. "
        f"The bank statement shows the correct deposit of {rand_fmt(actual_deposit)}.\n\n"
        f"To rectify this error, the difference can be entered in the Cash Payments Journal (CPJ).\n\n"
        f"Provisional CPJ total: {rand_fmt(pre_cpj)}. Calculate the updated CPJ total."
    )
    correct = rand_fmt(new_cpj)
    distractors = [
        rand_fmt(pre_cpj - overstated_diff),
        rand_fmt(pre_cpj),
        rand_fmt(new_cpj + 1_000),
    ]
    sol = [
        f"Deposit was overstated by: {rand_fmt(entered_crj)} - {rand_fmt(actual_deposit)} = {rand_fmt(overstated_diff)}.",
        f"To reduce the bank balance, enter the excess in the CPJ: {rand_fmt(pre_cpj)} + {rand_fmt(overstated_diff)} = {correct}.",
    ]
    hints = [
        "Receipts were overstated by R900.",
        "Offset by entering R900 in the CPJ.",
        f"{rand_fmt(pre_cpj)} + {rand_fmt(overstated_diff)} = {correct}.",
    ]
    return make_bank_recon_question(
        "25_business_error_overstated_deposit_in_crj",
        "CRJ Overstated Deposit Correction in CPJ",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 30_000, new_cpj, 50_000 + 30_000 - new_cpj),
        misconception_tags=["overstated_deposit_cpj_addition", "transposition_correction"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_internal_control_purpose_of_bank_reconciliation": _b01_internal_control_purpose,
    "02_timing_differences_vs_accounting_errors_classification": _b02_timing_vs_errors,
    "03_crj_direct_deposit_by_debtor": _b03_crj_direct_deposit,
    "04_crj_interest_earned_on_current_account": _b04_crj_interest_received,
    "05_crj_stale_cheque_written_back": _b05_stale_cheque_writeback,
    "06_crj_unrecorded_eft_settlement": _b06_unrecorded_eft_settlement,
    "07_cpj_bank_charges_aggregation": _b07_cpj_bank_charges,
    "08_cpj_interest_on_overdrawn_bank_account": _b08_cpj_interest_on_overdraft,
    "09_cpj_unrecorded_debit_order_insurance": _b09_cpj_debit_order_insurance,
    "10_cpj_unrecorded_stop_order_loan_repayment": _b10_cpj_stop_order_loan,
    "11_cpj_dishonoured_cheque_refer_to_drawer": _b11_cpj_dishonoured_cheque,
    "12_cpj_dishonoured_cheque_discount_cancellation": _b12_dishonoured_cheque_discount,
    "13_cpj_erroneous_overcast_correction_in_crj": _b13_overcast_crj_correction,
    "14_crj_erroneous_overcast_correction_in_cpj": _b14_overcast_cpj_correction,
    "15_adjusted_bank_account_balance_calculation": _b15_adjusted_bank_balance,
    "16_bank_statement_favourable_vs_unfavourable_balance": _b16_bank_statement_favourable_vs_unfavourable,
    "17_outstanding_deposit_in_transit_brs": _b17_outstanding_deposit_brs,
    "18_outstanding_cheques_listing_and_aging": _b18_outstanding_cheques_listing,
    "19_outstanding_electronic_funds_transfers_brs": _b19_outstanding_eft_payments,
    "20_bank_error_incorrect_debit_by_bank": _b20_bank_error_incorrect_debit,
    "21_bank_error_incorrect_credit_by_bank": _b21_bank_error_incorrect_credit,
    "22_business_error_understated_payment_in_cpj": _b22_understated_cpj_transposition,
    "23_business_error_overstated_payment_in_cpj": _b23_overstated_cpj_transposition,
    "24_business_error_understated_deposit_in_crj": _b24_understated_crj_deposit,
    "25_business_error_overstated_deposit_in_crj": _b25_overstated_crj_deposit,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

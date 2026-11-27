"""Grade 12 Accounting Term 2 Topic 8: Control accounts.
Archetypes 01 through 25 (Pillars 1 & 2: Debtors & Creditors Control Mechanics and Postings).

Strictly compliant with:
- 6-Pillar Generator Contract
- VECTOR_2D_OR_GRAPH policy
- Zero description leaks
- File length < 1,500 lines
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade12_accounting.control_accounts_common import (
    make_control_question,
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


def _b01_debtors_control_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In modern South African corporate bookkeeping, what is the primary internal check purpose of maintaining "
        "a Debtors Control Account in the General Ledger separate from the individual customer accounts in the Debtors Ledger?"
    )
    correct = "To serve as an independent summary control account whose balance must equal the sum of the individual customer accounts, detecting posting errors and fraud promptly"
    distractors = [
        "To eliminate the need for sending monthly statements to credit customers",
        "To allow credit sales to be recorded without issuing duplicate invoices",
        "To automatically calculate the income tax deduction for doubtful debts",
    ]
    sol = [
        "The Debtors Control Account is a summary account in the General Ledger posted with monthly journal totals.",
        "The Debtors Ledger contains individual customer accounts posted with daily invoice transactions.",
        "Reconciling the two ensures completeness, arithmetical accuracy, and prevents fraudulent suppression of sales.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A control account provides an independent check on the accuracy of subsidiary ledger accounts.",
        "The balance of the control account must equal the total of the subsidiary ledger list.",
        "This detects errors and fraud in customer accounts.",
    ]
    return make_control_question(
        "01_debtors_control_role_as_internal_check",
        "Role of Debtors Control as Internal Check",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Control Reconciliation", 180_000, 180_000),
        misconception_tags=["control_account_purpose_confusion", "subsidiary_ledger_independence"],
    )


def _b02_dj_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    sales_total = rng.randint(45, 95) * 1_000

    prompt = (
        f"At the end of February 2024, the Debtors Journal (DJ) of Cape Horizon Ltd reflected total credit sales "
        f"of {rand_fmt(sales_total)}.\n\n"
        f"How is this monthly total posted to the General Ledger?"
    )
    correct = f"Debit Debtors Control {rand_fmt(sales_total)}, Credit Sales {rand_fmt(sales_total)}"
    distractors = [
        f"Debit Sales {rand_fmt(sales_total)}, Credit Debtors Control {rand_fmt(sales_total)}",
        f"Debit Bank {rand_fmt(sales_total)}, Credit Debtors Control {rand_fmt(sales_total)}",
        f"Debit Debtors Control {rand_fmt(sales_total)}, Credit Bank {rand_fmt(sales_total)}",
    ]
    sol = [
        f"Credit sales increase amounts owed by customers: Debit Debtors Control {rand_fmt(sales_total)}.",
        f"Sales is revenue increasing owners' equity: Credit Sales {rand_fmt(sales_total)}.",
        f"Correct Posting: {correct}.",
    ]
    hints = [
        "Debtors are assets and increase on the debit side.",
        "Sales is income and increases on the credit side.",
        f"Debit Debtors Control, Credit Sales for {rand_fmt(sales_total)}.",
    ]
    return make_control_question(
        "02_debtors_journal_postings_to_control_and_ledger",
        "Debtors Journal General Ledger Posting",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 100_000, sales_total, 0, 100_000 + sales_total),
        misconception_tags=["dj_posting_inversion_error", "debtors_control_debit_sales_credit"],
    )


def _b03_daj_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    allowance_total = rng.randint(4, 15) * 1_000

    prompt = (
        f"The Debtors Allowances Journal (DAJ) for the month reflects customer returns and allowances totaling {rand_fmt(allowance_total)}.\n\n"
        f"State the double entry in the General Ledger."
    )
    correct = f"Debit Debtors Allowances {rand_fmt(allowance_total)}, Credit Debtors Control {rand_fmt(allowance_total)}"
    distractors = [
        f"Debit Debtors Control {rand_fmt(allowance_total)}, Credit Debtors Allowances {rand_fmt(allowance_total)}",
        f"Debit Sales {rand_fmt(allowance_total)}, Credit Bank {rand_fmt(allowance_total)}",
        f"Debit Cost of Sales {rand_fmt(allowance_total)}, Credit Trading Stock {rand_fmt(allowance_total)}",
    ]
    sol = [
        f"Debtors allowances reduce amounts owed by debtors: Credit Debtors Control {rand_fmt(allowance_total)}.",
        f"Debtors Allowances is a negative turnover / expense account: Debit Debtors Allowances {rand_fmt(allowance_total)}.",
        f"Correct Posting: {correct}.",
    ]
    hints = [
        "Debtors allowances reduce customer balances (credit Debtors Control).",
        "Debit the Debtors Allowances account.",
        f"Debit Debtors Allowances, Credit Debtors Control for {rand_fmt(allowance_total)}.",
    ]
    return make_control_question(
        "03_debtors_allowances_journal_postings",
        "Debtors Allowances Journal General Ledger Posting",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 120_000, 0, allowance_total, 120_000 - allowance_total),
        misconception_tags=["daj_posting_inversion_error", "debtors_allowances_debit_control_credit"],
    )


def _b04_settlement_discount_allowed(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cash_received = 28_500
    discount = 1_500  # Total debt settled: 30 000

    prompt = (
        f"Customer T. Mokoena settled his account of R30 000 by paying {rand_fmt(cash_received)} via EFT and was granted "
        f"a prompt settlement discount of {rand_fmt(discount)}.\n\n"
        f"By what total amount is the Debtors Control Account credited in the General Ledger?"
    )
    correct = rand_fmt(cash_received + discount)
    distractors = [
        rand_fmt(cash_received),
        rand_fmt(discount),
        rand_fmt(cash_received - discount),
    ]
    sol = [
        f"Cash received ({rand_fmt(cash_received)}) + Discount Allowed ({rand_fmt(discount)}) = {rand_fmt(cash_received + discount)}.",
        f"Both the cash received and the discount reduce the debtor's balance.",
        f"Total credit to Debtors Control = R30 000 ({correct}).",
    ]
    hints = [
        "Debtors Control must be credited for the full debt settled, including the discount.",
        f"Add the cash received ({rand_fmt(cash_received)}) and the discount ({rand_fmt(discount)}).",
        f"Total credit = {rand_fmt(cash_received + discount)}.",
    ]
    return make_control_question(
        "04_debtors_settlement_discount_allowed",
        "Settlement Discount Allowed Debtors Control Credit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 100_000, 0, cash_received + discount, 70_000),
        misconception_tags=["discount_excluded_from_control_credit", "total_settlement_credit"],
    )


def _b05_rd_cheque_reversal(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(6, 18) * 1_000

    prompt = (
        f"A cheque of {rand_fmt(cheque_val)} received from debtor S. Sithole was returned by the bank marked 'R/D'. "
        f"The transaction is recorded in the Cash Payments Journal (CPJ).\n\n"
        f"State the posting from the CPJ to the Debtors Control Account and Debtors Ledger."
    )
    correct = f"Debit Debtors Control in the General Ledger AND Debit S. Sithole's account in the Debtors Ledger with {rand_fmt(cheque_val)}"
    distractors = [
        f"Credit Debtors Control in the General Ledger AND Credit S. Sithole's account with {rand_fmt(cheque_val)}",
        f"Debit Bank in the General Ledger AND Credit Debtors Control with {rand_fmt(cheque_val)}",
        f"Debit Bad Debts Expense AND Credit S. Sithole's account with {rand_fmt(cheque_val)}",
    ]
    sol = [
        f"When a customer payment bounces, the debtor owes the money again.",
        f"Debit Debtors Control (Asset increases) and Debit the individual debtor S. Sithole in the Debtors Ledger: {rand_fmt(cheque_val)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An R/D cheque reinstates the customer's debt.",
        "Debit Debtors Control and debit the customer's personal account.",
        f"Both are debited with {rand_fmt(cheque_val)}.",
    ]
    return make_control_question(
        "05_debtors_dishonoured_rd_cheque_reversal",
        "Dishonoured (R/D) Cheque Reversal Posting",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 80_000, cheque_val, 0, 80_000 + cheque_val),
        misconception_tags=["rd_cheque_credit_error", "debtor_debt_reinstatement"],
    )


def _b06_discount_cancellation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    discount_val = rng.randint(1, 4) * 500

    prompt = (
        f"Debtor B. Khumalo's payment was dishonoured (R/D). A discount of {rand_fmt(discount_val)} previously granted "
        f"to him must now be cancelled.\n\n"
        f"How is this discount cancellation recorded?"
    )
    correct = f"General Journal: Debit Debtors Control (and B. Khumalo), Credit Discount Allowed with {rand_fmt(discount_val)}"
    distractors = [
        f"Cash Payments Journal: Debit Bank, Credit Debtors Control with {rand_fmt(discount_val)}",
        f"General Journal: Debit Discount Allowed, Credit Debtors Control with {rand_fmt(discount_val)}",
        f"Cash Receipts Journal: Debit Debtors Control, Credit Discount Received with {rand_fmt(discount_val)}",
    ]
    sol = [
        f"The debtor loses the entitlement to the early payment discount: customer debt increases by {rand_fmt(discount_val)} (Debit Debtors Control).",
        f"Discount Allowed expense is cancelled / reversed: Credit Discount Allowed {rand_fmt(discount_val)}.",
        f"Recorded in the General Journal: {correct}.",
    ]
    hints = [
        "Cancelling discount increases the debtor's debt (Debit Debtors Control).",
        "It cancels the expense (Credit Discount Allowed).",
        "This is recorded in the General Journal.",
    ]
    return make_control_question(
        "06_debtors_cancellation_of_discount_on_rd_cheque",
        "Cancellation of Discount on R/D Cheque",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 90_000, discount_val, 0, 90_000 + discount_val),
        misconception_tags=["discount_cancellation_in_cash_book", "discount_allowed_credit"],
    )


def _b07_interest_charged_on_debtors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debt = 24_000
    rate = 15  # 15% p.a.
    months = 2
    interest = int(debt * (rate / 100) * (months / 12))  # 600

    prompt = (
        f"Debtor J. Nel has an overdue balance of {rand_fmt(debt)} outstanding for {months} months. In accordance with the "
        f"credit agreement, interest of {rate}% per annum is charged.\n\n"
        f"Calculate the interest and state the double entry in the General Ledger."
    )
    correct = f"Debit Debtors Control {rand_fmt(interest)}, Credit Interest on Overdue Debtors {rand_fmt(interest)}"
    distractors = [
        f"Debit Interest on Overdue Debtors {rand_fmt(interest)}, Credit Debtors Control {rand_fmt(interest)}",
        f"Debit Bank {rand_fmt(interest)}, Credit Debtors Control {rand_fmt(interest)}",
        f"Debit Debtors Control {rand_fmt(interest * 6)}, Credit Interest on Overdue Debtors {rand_fmt(interest * 6)}",
    ]
    sol = [
        f"Interest = {rand_fmt(debt)} × {rate}% × ({months}/12) = {rand_fmt(interest)}.",
        f"Debit Account: Debtors Control increases by {rand_fmt(interest)} (debtor owes more).",
        f"Credit Account: Interest on Overdue Debtors increases (Operating Income).",
        f"Entry: {correct}.",
    ]
    hints = [
        f"Calculate pro-rata interest: {rand_fmt(debt)} × {rate}% × {months}/12 = {rand_fmt(interest)}.",
        "Charging interest increases the customer's account (Debit Debtors Control).",
        "Credit Interest on Overdue Debtors (Income).",
    ]
    return make_control_question(
        "07_debtors_interest_charged_on_overdue_account",
        "Interest Charged on Overdue Debtor Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 95_000, interest, 0, 95_000 + interest),
        misconception_tags=["interest_on_debtors_expense_error", "debtors_control_debit_interest"],
    )


def _b08_bad_debts_written_off(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bad_debt = rng.randint(4, 15) * 1_000

    prompt = (
        f"The directors resolved to write off debtor P. Dlamini's debt of {rand_fmt(bad_debt)} as irrecoverable via the General Journal.\n\n"
        f"What is the effect on the Debtors Control Account and Debtors Ledger?"
    )
    correct = f"Credit Debtors Control in the General Ledger AND Credit P. Dlamini in the Debtors Ledger with {rand_fmt(bad_debt)}"
    distractors = [
        f"Debit Debtors Control in the General Ledger AND Debit P. Dlamini with {rand_fmt(bad_debt)}",
        f"Credit Debtors Control only; P. Dlamini's account is left open until year-end",
        f"Debit Bad Debts Recovered and Credit Bank with {rand_fmt(bad_debt)}",
    ]
    sol = [
        f"Writing off a bad debt removes the debtor balance: Credit Debtors Control {rand_fmt(bad_debt)}.",
        f"In the subsidiary ledger, P. Dlamini's personal account is also credited with {rand_fmt(bad_debt)} to close his balance.",
        f"The corresponding debit is to Bad Debts (Operating Expense).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Writing off a debt reduces the asset (Credit Debtors Control).",
        "The individual customer's account must also be credited to match.",
        f"Credit both with {rand_fmt(bad_debt)}.",
    ]
    return make_control_question(
        "08_debtors_bad_debts_written_off_control_and_ledger",
        "Bad Debts Written Off Control and Ledger Postings",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 110_000, 0, bad_debt, 110_000 - bad_debt),
        misconception_tags=["bad_debts_debit_control_error", "debtors_ledger_posting_omission"],
    )


def _b09_bad_debts_recovered(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    recovered = rng.randint(3, 10) * 1_000

    prompt = (
        f"Cash of {rand_fmt(recovered)} was received from debtor S. Zulu whose account had been written off as bad in 2023.\n\n"
        f"How is this transaction recorded in the Cash Receipts Journal and what entry is made in the Debtors Control Account?"
    )
    correct = f"Enter {rand_fmt(recovered)} in Bank and Sundry Accounts (Bad Debts Recovered) in the CRJ; NO entry is made in the Debtors Control Account"
    distractors = [
        f"Enter {rand_fmt(recovered)} in Bank and Debtors Control in the CRJ, reducing Debtors Control",
        f"Enter {rand_fmt(recovered)} in the Debtors Journal as a credit sale reversal",
        f"Debit Debtors Control and Credit Bank in the General Journal with {rand_fmt(recovered)}",
    ]
    sol = [
        f"Because S. Zulu's account was previously written off and closed, he is no longer listed in the Debtors Ledger.",
        f"The money received is credited to the nominal account Bad Debts Recovered (Other Operating Income).",
        f"Zero entry is made in the Debtors Control Account or Debtors Ledger: {correct}.",
    ]
    hints = [
        "Bad debts recovered is recorded under Sundry Accounts in the CRJ.",
        "Because the debtor's account was already closed to zero, do NOT credit Debtors Control.",
        "Zero entry in Debtors Control.",
    ]
    return make_control_question(
        "09_debtors_bad_debts_recovered_accounting",
        "Bad Debts Recovered Zero Control Posting Rule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 100_000, 0, 0, 100_000),
        misconception_tags=["bad_debts_recovered_control_credit_error", "sundry_accounts_crj_posting"],
    )


def _b10_contra_entry(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtor_bal = 12_000  # Owes company R12 000
    creditor_bal = 18_000  # Company owes him R18 000
    transfer_amount = min(debtor_bal, creditor_bal)  # 12 000

    prompt = (
        f"Kargo Ltd is both a customer and a supplier of Port Elizabeth Spares Ltd. At month-end:\n"
        f"- Kargo Ltd owes R12 000 in the Debtors Ledger.\n"
        f"- The company owes Kargo Ltd R18 000 in the Creditors Ledger.\n\n"
        f"The parties agree to offset balances (contra entry). What is the transfer amount and the General Journal entry?"
    )
    correct = f"Transfer {rand_fmt(transfer_amount)}: Debit Creditors Control {rand_fmt(transfer_amount)}, Credit Debtors Control {rand_fmt(transfer_amount)}"
    distractors = [
        f"Transfer R18 000: Debit Debtors Control R18 000, Credit Creditors Control R18 000",
        f"Transfer R6 000: Debit Creditors Control R6 000, Credit Bank R6 000",
        f"Transfer {rand_fmt(transfer_amount)}: Debit Debtors Control {rand_fmt(transfer_amount)}, Credit Creditors Control {rand_fmt(transfer_amount)}",
    ]
    sol = [
        f"Contra entries offset the smaller balance ({rand_fmt(transfer_amount)}) between the two accounts.",
        f"To reduce Creditors Control: Debit Creditors Control {rand_fmt(transfer_amount)}.",
        f"To close the Debtors Ledger balance: Credit Debtors Control {rand_fmt(transfer_amount)}.",
        f"Remaining balance owed to Kargo Ltd in Creditors Ledger = R18 000 - R12 000 = R6 000.",
        f"Correct Entry: {correct}.",
    ]
    hints = [
        "Always transfer the smaller of the two balances.",
        "Debit Creditors Control (reduces creditors) and Credit Debtors Control (reduces debtors).",
        f"Transfer amount: {rand_fmt(transfer_amount)}.",
    ]
    return make_control_question(
        "10_debtors_contra_entry_with_creditors_ledger",
        "Contra Entry Between Debtors and Creditors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", 100_000, 0, transfer_amount, 100_000 - transfer_amount),
        misconception_tags=["contra_entry_larger_balance_error", "debit_creditors_credit_debtors"],
    )


def _b11_debtors_credit_balances_causes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During a review of the Debtors Ledger, an auditor identifies three customer accounts with credit balances.\n\n"
        "Which of the following scenarios is a valid business explanation for a credit balance in the Debtors Ledger?"
    )
    correct = "A debtor paid their account in full and subsequently returned damaged goods for which a credit note was issued"
    distractors = [
        "A debtor purchased additional merchandise on credit during the last week of the month",
        "The company charged overdue interest on a delinquent debtor's balance",
        "A customer's cheque was returned by the commercial bank marked Refer to Drawer",
    ]
    sol = [
        "A credit balance in a customer account means the business owes money or goods to the customer.",
        "Common causes: customer overpayment, paying in advance of delivery, or returning goods after settling the account in full.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debtors normally have debit balances.",
        "A credit balance occurs when a customer overpays or returns goods after paying their balance in full.",
        "This makes the business owe the customer money.",
    ]
    return make_control_question(
        "11_debtors_credit_balances_identification",
        "Causes of Credit Balances in Debtors Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Ledger Audit", 150_000, 150_000),
        misconception_tags=["debtor_credit_balance_cause_confusion", "credit_note_after_settlement"],
    )


def _b12_debtors_credit_balances_balance_sheet(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    credit_bal_total = rng.randint(8, 25) * 1_000

    prompt = (
        f"At financial year-end, the Debtors Ledger of Rustenburg Retailers reflects a total of {rand_fmt(credit_bal_total)} "
        f"in credit balances across 5 customer accounts.\n\n"
        f"How must this total of credit balances be disclosed on the Statement of Financial Position (Balance Sheet)?"
    )
    correct = f"Under Current Liabilities in Note 9 (Trade and Other Payables) as 'Debtors with credit balances' for {rand_fmt(credit_bal_total)}"
    distractors = [
        f"Net off against gross trade debtors under Current Assets (reducing Trade and Other Receivables)",
        f"Under Non-Current Liabilities as Long-Term Deferred Revenue",
        f"Written off to the Income Statement under Other Operating Expenses",
    ]
    sol = [
        f"Under GAAP/IFRS, assets and liabilities may not be offset against each other.",
        f"Credit balances in the Debtors Ledger represent amounts owed to customers (obligations).",
        f"They must be reclassified and disclosed under Current Liabilities (Note 9 Trade and Other Payables): {correct}.",
    ]
    hints = [
        "Do not net off debtor credit balances against debit balances.",
        "Debtor credit balances are liabilities owed to customers.",
        f"Disclose in Note 9 Trade and Other Payables for {rand_fmt(credit_bal_total)}.",
    ]
    return make_control_question(
        "12_debtors_credit_balances_balance_sheet_disclosure",
        "Debtor Credit Balances Balance Sheet Reclassification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Note 9 Reclassification", credit_bal_total, credit_bal_total),
        misconception_tags=["offsetting_assets_and_liabilities_error", "note_9_debtor_credit_balances"],
    )


def _b13_dj_undercast_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    undercast_val = rng.randint(4, 16) * 1_000
    pre_control = rng.randint(120, 180) * 1_000
    corrected_control = pre_control + undercast_val

    prompt = (
        f"The Debtors Journal total for February 2024 was undercast by {rand_fmt(undercast_val)} and posted to the General Ledger.\n\n"
        f"The provisional balance of the Debtors Control Account was {rand_fmt(pre_control)} (Debit).\n\n"
        f"Calculate the corrected Debtors Control Account balance."
    )
    correct = rand_fmt(corrected_control)
    distractors = [
        rand_fmt(pre_control - undercast_val),
        rand_fmt(pre_control),
        rand_fmt(corrected_control + 5_000),
    ]
    sol = [
        f"The Debtors Journal records credit sales which increase Debtors Control on the debit side.",
        f"Because the journal total was undercast, too little was debited to Debtors Control.",
        f"Correct by adding the undercast amount to Debtors Control: {rand_fmt(pre_control)} + {rand_fmt(undercast_val)} = {correct}.",
    ]
    hints = [
        "An undercast in DJ means credit sales were under-debited to Debtors Control.",
        f"Add {rand_fmt(undercast_val)} to the preliminary balance.",
        f"{rand_fmt(pre_control)} + {rand_fmt(undercast_val)} = {correct}.",
    ]
    return make_control_question(
        "13_debtors_journal_undercast_correction",
        "Debtors Journal Undercast Correction in Control Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", pre_control, undercast_val, 0, corrected_control),
        misconception_tags=["undercast_deduction_error", "control_account_debit_correction"],
    )


def _b14_dj_overcast_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overcast_val = rng.randint(3, 12) * 1_000
    pre_control = rng.randint(140, 210) * 1_000
    corrected_control = pre_control - overcast_val

    prompt = (
        f"The total of the Debtors Journal was overcast by {rand_fmt(overcast_val)} and posted to the Debtors Control Account.\n\n"
        f"Provisional Debtors Control balance: {rand_fmt(pre_control)}.\n\n"
        f"Calculate the corrected Debtors Control balance."
    )
    correct = rand_fmt(corrected_control)
    distractors = [
        rand_fmt(pre_control + overcast_val),
        rand_fmt(pre_control),
        rand_fmt(corrected_control - 2_000),
    ]
    sol = [
        f"An overcast in the DJ means too much was debited to Debtors Control.",
        f"To rectify this error, subtract the overcast from the control balance (or credit Debtors Control): {rand_fmt(pre_control)} - {rand_fmt(overcast_val)} = {correct}.",
    ]
    hints = [
        "DJ overcast over-debited Debtors Control.",
        f"Subtract {rand_fmt(overcast_val)} from the control balance.",
        f"{rand_fmt(pre_control)} - {rand_fmt(overcast_val)} = {correct}.",
    ]
    return make_control_question(
        "14_debtors_journal_overcast_correction",
        "Debtors Journal Overcast Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Debtors Control", pre_control, 0, overcast_val, corrected_control),
        misconception_tags=["overcast_addition_error", "control_account_credit_correction"],
    )


def _b15_wrong_debtor_account(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    invoice_val = rng.randint(5, 18) * 1_000

    prompt = (
        f"A credit sales invoice of {rand_fmt(invoice_val)} to customer A. Pillay was mistakenly posted to the account of "
        f"P. Pillay in the Debtors Ledger. The invoice was correctly entered in the Debtors Journal.\n\n"
        f"How does this error affect the Debtors Control Account in the General Ledger?"
    )
    correct = "Debtors Control Account is completely unaffected (0), because the error occurred solely between individual accounts in the subsidiary ledger"
    distractors = [
        f"Debtors Control Account must be debited by {rand_fmt(invoice_val)} to correct the posting",
        f"Debtors Control Account is overcast by {rand_fmt(invoice_val)} and must be credited",
        f"Debtors Control Account must be debited and credited with {rand_fmt(invoice_val * 2)}",
    ]
    sol = [
        f"The monthly journal total posted to Debtors Control came from the correctly entered Debtors Journal.",
        f"Posting to the wrong customer account inside the Debtors Ledger alters individual debtor balances, but the total of the Debtors List remains unchanged.",
        f"Therefore, the Debtors Control Account is unaffected: {correct}.",
    ]
    hints = [
        "The Debtors Journal total was correct, so Debtors Control is correct.",
        "Posting to the wrong customer in the subsidiary ledger only affects individual customer balances.",
        "Debtors Control is unaffected (0).",
    ]
    return make_control_question(
        "15_debtors_individual_account_posting_error",
        "Wrong Debtor Subsidiary Ledger Error Control Impact",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Ledger Reallocation", 150_000, 150_000),
        misconception_tags=["subsidiary_error_control_adjustment_error", "control_account_unaffected_rule"],
    )


def _b16_creditors_control_role(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "What is the key internal control function of the Creditors Control Account in the General Ledger?"
    )
    correct = "It acts as a summary check on the Creditors Ledger, ensuring all supplier purchases, payments, and discounts are recorded and arithmetically verified against supplier statements"
    distractors = [
        "It eliminates the need to obtain monthly statements from suppliers",
        "It ensures that creditors never charge interest on overdue corporate accounts",
        "It replaces the trade and other payables disclosure on the Statement of Financial Position",
    ]
    sol = [
        "The Creditors Control Account summarizes all transactions with trade suppliers.",
        "Reconciling it to the Creditors List and monthly supplier statements protects against overpayments, duplicate payments, and unrecorded liabilities.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Creditors Control is a summary control account.",
        "It provides a check on the accuracy of the subsidiary Creditors Ledger.",
        "It ensures supplier records are verified against statements.",
    ]
    return make_control_question(
        "16_creditors_control_role_as_internal_check",
        "Role of Creditors Control as Internal Check",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Control Reconciliation", 140_000, 140_000),
        misconception_tags=["creditors_control_purpose", "supplier_verification_role"],
    )


def _b17_cj_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cj_total = rng.randint(60, 120) * 1_000

    prompt = (
        f"The total of the Creditors Journal (CJ) for March 2024 was {rand_fmt(cj_total)} representing credit purchases "
        f"of merchandise, equipment, and consumable stores.\n\n"
        f"How is this monthly total posted to the Creditors Control Account in the General Ledger?"
    )
    correct = f"Credit Creditors Control with {rand_fmt(cj_total)}"
    distractors = [
        f"Debit Creditors Control with {rand_fmt(cj_total)}",
        f"Credit Bank with {rand_fmt(cj_total)}",
        f"Debit Purchases with {rand_fmt(cj_total)} and Debit Creditors Control with {rand_fmt(cj_total)}",
    ]
    sol = [
        f"Purchases on credit increase amounts owed to trade suppliers.",
        f"Creditors Control is a liability account and increases on the Credit side: Credit Creditors Control {rand_fmt(cj_total)}.",
        f"Correct Posting: {correct}.",
    ]
    hints = [
        "Creditors are liabilities and increase on the credit side.",
        "Credit purchases increase the debt owed to suppliers.",
        f"Credit Creditors Control for {rand_fmt(cj_total)}.",
    ]
    return make_control_question(
        "17_creditors_journal_postings_to_control_and_ledger",
        "Creditors Journal Posting to Creditors Control",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 80_000, 0, cj_total, 80_000 + cj_total),
        misconception_tags=["cj_posting_debit_error", "creditors_control_liability_credit"],
    )


def _b18_caj_postings(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    caj_total = rng.randint(5, 18) * 1_000

    prompt = (
        f"The monthly total of the Creditors Allowances Journal (CAJ) reflects returns to suppliers totaling {rand_fmt(caj_total)}.\n\n"
        f"State the posting to the Creditors Control Account."
    )
    correct = f"Debit Creditors Control with {rand_fmt(caj_total)}"
    distractors = [
        f"Credit Creditors Control with {rand_fmt(caj_total)}",
        f"Debit Bank with {rand_fmt(caj_total)}",
        f"Credit Trading Stock with {rand_fmt(caj_total)} and Credit Creditors Control with {rand_fmt(caj_total)}",
    ]
    sol = [
        f"Returning goods to creditors reduces the liability owed to them.",
        f"Creditors Control decreases on the Debit side: Debit Creditors Control {rand_fmt(caj_total)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Returning goods reduces the debt owed to creditors.",
        "A decrease in a liability is a Debit.",
        f"Debit Creditors Control for {rand_fmt(caj_total)}.",
    ]
    return make_control_question(
        "18_creditors_allowances_journal_postings",
        "Creditors Allowances Journal Posting",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 120_000, caj_total, 0, 120_000 - caj_total),
        misconception_tags=["caj_posting_credit_error", "creditors_control_debit_reduction"],
    )


def _b19_discount_received(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    paid = 38_000
    discount = 2_000  # Total debt settled: 40 000

    prompt = (
        f"The company paid supplier Shell SA {rand_fmt(paid)} via EFT in full settlement of an account of R40 000, "
        f"having taken advantage of a {rand_fmt(discount)} settlement discount.\n\n"
        f"By what total amount is Creditors Control debited in the General Ledger?"
    )
    correct = rand_fmt(paid + discount)
    distractors = [
        rand_fmt(paid),
        rand_fmt(discount),
        rand_fmt(paid - discount),
    ]
    sol = [
        f"The payment of {rand_fmt(paid)} plus the discount received of {rand_fmt(discount)} extinguishes the full R40 000 debt.",
        f"Debit Creditors Control = {rand_fmt(paid + discount)} ({correct}).",
    ]
    hints = [
        "Creditors Control is debited for the full debt settled, including discount received.",
        f"Evaluate {rand_fmt(paid)} + {rand_fmt(discount)} carefully and verify the Rand amount.",
        "Both the cash payment and discount reduce the creditor balance.",
    ]
    return make_control_question(
        "19_creditors_settlement_discount_received",
        "Settlement Discount Received Creditors Control Debit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 90_000, paid + discount, 0, 50_000),
        misconception_tags=["discount_omission_from_creditors_debit", "full_debt_settlement_debit"],
    )


def _b20_creditors_interest_charged(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    interest_val = rng.randint(1, 5) * 500

    prompt = (
        f"Creditor MegaSteel charged the company {rand_fmt(interest_val)} interest on an overdue balance. "
        f"This was recorded via the General Journal.\n\n"
        f"State the double entry in the General Ledger."
    )
    correct = f"Debit Interest on Overdue Creditors {rand_fmt(interest_val)}, Credit Creditors Control {rand_fmt(interest_val)}"
    distractors = [
        f"Debit Creditors Control {rand_fmt(interest_val)}, Credit Interest on Overdue Creditors {rand_fmt(interest_val)}",
        f"Debit Bank {rand_fmt(interest_val)}, Credit Creditors Control {rand_fmt(interest_val)}",
        f"Debit Interest on Overdue Creditors {rand_fmt(interest_val)}, Credit Bank {rand_fmt(interest_val)}",
    ]
    sol = [
        f"Interest charged by suppliers is a finance cost / expense: Debit Interest on Overdue Creditors {rand_fmt(interest_val)}.",
        f"The liability owed to suppliers increases: Credit Creditors Control {rand_fmt(interest_val)}.",
        f"Correct Entry: {correct}.",
    ]
    hints = [
        "Interest charged by a supplier increases the debt (Credit Creditors Control).",
        "Debit Interest on Overdue Creditors (expense).",
        f"Debit Interest Expense, Credit Creditors Control for {rand_fmt(interest_val)}.",
    ]
    return make_control_question(
        "20_creditors_interest_charged_by_overdue_supplier",
        "Interest Charged by Overdue Supplier Double Entry",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 70_000, 0, interest_val, 70_000 + interest_val),
        misconception_tags=["interest_on_creditors_debit_control_error", "finance_cost_credit_liability"],
    )


def _b21_invoice_omitted_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    inv_val = rng.randint(8, 25) * 1_000

    prompt = (
        f"A credit purchases invoice for {rand_fmt(inv_val)} from supplier BuildPro was completely omitted from the "
        f"Creditors Journal on 28 February 2024.\n\n"
        f"How must this omission be rectified during the reconciliation process?"
    )
    correct = f"Credit the Creditors Control Account with {rand_fmt(inv_val)} AND Credit BuildPro's account in the Creditors Ledger with {rand_fmt(inv_val)}"
    distractors = [
        f"Credit Creditors Control only; no entry is needed in the Creditors Ledger",
        f"Credit BuildPro's account in the Creditors Ledger only; no entry is needed in Creditors Control",
        f"Debit Creditors Control and Credit Trading Stock with {rand_fmt(inv_val)}",
    ]
    sol = [
        f"Because the entire invoice was omitted from the Creditors Journal, it was never posted to Creditors Control OR to BuildPro's personal account.",
        f"Both must be credited: Creditors Control (+{rand_fmt(inv_val)}) and BuildPro's account (+{rand_fmt(inv_val)}).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A completely omitted invoice was missed in both the journal total and the supplier's account.",
        "Both the Creditors Control Account and the individual Creditors Ledger account must be updated.",
        f"Credit both with {rand_fmt(inv_val)}.",
    ]
    return make_control_question(
        "21_creditors_invoice_omitted_correction",
        "Creditors Invoice Omitted Reconciliation Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Omitted Invoice Correction", 120_000 + inv_val, 120_000 + inv_val),
        misconception_tags=["omitted_invoice_single_entry_error", "both_control_and_ledger_update"],
    )


def _b22_credit_note_omitted_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cn_val = rng.randint(2, 8) * 1_000

    prompt = (
        f"A credit note of {rand_fmt(cn_val)} received from supplier Timber Co for goods returned was omitted from the "
        f"Creditors Allowances Journal (CAJ).\n\n"
        f"State the necessary corrections to the Creditors Control Account and the Creditors List."
    )
    correct = f"Debit Creditors Control by {rand_fmt(cn_val)} AND Deduct {rand_fmt(cn_val)} from Timber Co in the Creditors List"
    distractors = [
        f"Credit Creditors Control by {rand_fmt(cn_val)} AND Add {rand_fmt(cn_val)} to Timber Co in the Creditors List",
        f"Debit Creditors Control only; Creditors List is unaffected",
        f"Deduct {rand_fmt(cn_val)} from the Creditors List only; Creditors Control is unaffected",
    ]
    sol = [
        f"The credit note represents returns to a supplier, reducing the debt owed.",
        f"Debit Creditors Control by {rand_fmt(cn_val)} to reduce the general ledger balance.",
        f"Deduct {rand_fmt(cn_val)} from Timber Co in the Creditors List.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Credit notes from suppliers reduce what is owed.",
        "Debit Creditors Control and deduct from the supplier in the Creditors List.",
        f"Both reduce by {rand_fmt(cn_val)}.",
    ]
    return make_control_question(
        "22_creditors_credit_note_omitted_correction",
        "Creditors Credit Note Omitted Reconciliation Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Omitted Credit Note Correction", 110_000 - cn_val, 110_000 - cn_val),
        misconception_tags=["credit_note_addition_error", "both_control_and_list_reduction"],
    )


def _b23_transposition_cj(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    actual_inv = 7_400
    entered_cj = 4_700
    diff = actual_inv - entered_cj  # 2 700

    prompt = (
        f"An invoice of {rand_fmt(actual_inv)} from supplier Bolt Supplies was incorrectly recorded in the Creditors Journal "
        f"as {rand_fmt(entered_cj)} and posted as such to both the General Ledger and the Creditors Ledger.\n\n"
        f"How must this error be corrected during the reconciliation?"
    )
    correct = f"Credit Creditors Control with {rand_fmt(diff)} AND Add {rand_fmt(diff)} to Bolt Supplies in the Creditors Ledger"
    distractors = [
        f"Debit Creditors Control with {rand_fmt(diff)} AND Deduct {rand_fmt(diff)} from Bolt Supplies",
        f"Credit Creditors Control only with {rand_fmt(diff)}",
        f"Add {rand_fmt(diff)} to Bolt Supplies in the Creditors Ledger only",
    ]
    sol = [
        f"Actual purchase: {rand_fmt(actual_inv)}; Recorded: {rand_fmt(entered_cj)}.",
        f"The liability was understated by {rand_fmt(actual_inv)} - {rand_fmt(entered_cj)} = {rand_fmt(diff)} in both the journal and the ledger.",
        f"To rectify: Credit Creditors Control with {rand_fmt(diff)} and Add {rand_fmt(diff)} to Bolt Supplies' account.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        f"The purchase was under-recorded by {rand_fmt(diff)}.",
        "Because it was posted to both, both the control account and the supplier's account must be increased.",
        f"Credit Creditors Control and add {rand_fmt(diff)} to the supplier.",
    ]
    return make_control_question(
        "23_creditors_transposition_error_in_cj",
        "Creditors Transposition Error in Journal and Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Transposition Correction", 130_000 + diff, 130_000 + diff),
        misconception_tags=["transposition_subtraction_error", "both_control_and_subsidiary_update"],
    )


def _b24_creditors_debit_balances_causes(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During the reconciliation of the Creditors Ledger, the bookkeeper notes that supplier account 'Electro Supplies' "
        "has a debit balance of R4 200.\n\n"
        "Which of the following is a valid business explanation for a debit balance on a creditor's account?"
    )
    correct = "The company returned goods to Electro Supplies after paying its monthly account in full, resulting in an overpayment"
    distractors = [
        "The company purchased additional goods on credit from Electro Supplies",
        "Electro Supplies charged overdue interest on late payments",
        "The company omitted to pay Electro Supplies by the due date",
    ]
    sol = [
        "A debit balance in the Creditors Ledger indicates that the supplier owes money to the business.",
        "This occurs when goods are returned for credit after full settlement of an invoice, or when an accidental overpayment is made.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Creditors normally have credit balances.",
        "A debit balance means the supplier owes the business money.",
        "This happens when goods are returned after paying the bill in full.",
    ]
    return make_control_question(
        "24_creditors_debit_balances_identification",
        "Causes of Debit Balances in Creditors Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Debit Balance Audit", 100_000, 100_000),
        misconception_tags=["creditor_debit_balance_cause_confusion", "supplier_overpayment_explanation"],
    )


def _b25_creditors_debit_balances_balance_sheet(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debit_bal_total = rng.randint(6, 20) * 1_000

    prompt = (
        f"On 28 February 2024, the Creditors List reflects debit balances totaling {rand_fmt(debit_bal_total)} across "
        f"three supplier accounts.\n\n"
        f"How must this total of debit balances be presented on the Statement of Financial Position (Balance Sheet)?"
    )
    correct = f"Under Current Assets in Note 6 (Trade and Other Receivables) as 'Creditors with debit balances' for {rand_fmt(debit_bal_total)}"
    distractors = [
        f"Net off against trade creditors under Current Liabilities (reducing Trade and Other Payables)",
        f"Under Non-Current Assets as Long-Term Deposits",
        f"Credited directly to Cost of Sales in the Income Statement",
    ]
    sol = [
        f"Under South African GAAP/IFRS, offsetting assets against liabilities is prohibited.",
        f"Debit balances in the Creditors Ledger represent receivables (amounts recoverable from suppliers).",
        f"They must be reclassified to Current Assets under Note 6 Trade and Other Receivables: {correct}.",
    ]
    hints = [
        "Do not offset creditor debit balances against credit liabilities.",
        "Amounts owed by suppliers are receivables (Current Assets).",
        f"Disclose in Note 6 Trade and Other Receivables for {rand_fmt(debit_bal_total)}.",
    ]
    return make_control_question(
        "25_creditors_debit_balances_balance_sheet_disclosure",
        "Creditor Debit Balances Balance Sheet Reclassification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Note 6 Reclassification", debit_bal_total, debit_bal_total),
        misconception_tags=["offsetting_creditor_debits_error", "note_6_creditor_debit_balances"],
    )


BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_debtors_control_role_as_internal_check": _b01_debtors_control_role,
    "02_debtors_journal_postings_to_control_and_ledger": _b02_dj_postings,
    "03_debtors_allowances_journal_postings": _b03_daj_postings,
    "04_debtors_settlement_discount_allowed": _b04_settlement_discount_allowed,
    "05_debtors_dishonoured_rd_cheque_reversal": _b05_rd_cheque_reversal,
    "06_debtors_cancellation_of_discount_on_rd_cheque": _b06_discount_cancellation,
    "07_debtors_interest_charged_on_overdue_account": _b07_interest_charged_on_debtors,
    "08_debtors_bad_debts_written_off_control_and_ledger": _b08_bad_debts_written_off,
    "09_debtors_bad_debts_recovered_accounting": _b09_bad_debts_recovered,
    "10_debtors_contra_entry_with_creditors_ledger": _b10_contra_entry,
    "11_debtors_credit_balances_identification": _b11_debtors_credit_balances_causes,
    "12_debtors_credit_balances_balance_sheet_disclosure": _b12_debtors_credit_balances_balance_sheet,
    "13_debtors_journal_undercast_correction": _b13_dj_undercast_correction,
    "14_debtors_journal_overcast_correction": _b14_dj_overcast_correction,
    "15_debtors_individual_account_posting_error": _b15_wrong_debtor_account,
    "16_creditors_control_role_as_internal_check": _b16_creditors_control_role,
    "17_creditors_journal_postings_to_control_and_ledger": _b17_cj_postings,
    "18_creditors_allowances_journal_postings": _b18_caj_postings,
    "19_creditors_settlement_discount_received": _b19_discount_received,
    "20_creditors_interest_charged_by_overdue_supplier": _b20_creditors_interest_charged,
    "21_creditors_invoice_omitted_correction": _b21_invoice_omitted_correction,
    "22_creditors_credit_note_omitted_correction": _b22_credit_note_omitted_correction,
    "23_creditors_transposition_error_in_cj": _b23_transposition_cj,
    "24_creditors_debit_balances_identification": _b24_creditors_debit_balances_causes,
    "25_creditors_debit_balances_balance_sheet_disclosure": _b25_creditors_debit_balances_balance_sheet,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

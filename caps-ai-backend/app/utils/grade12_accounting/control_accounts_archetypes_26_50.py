"""Grade 12 Accounting Term 2 Topic 8: Control accounts.
Archetypes 26 through 50 (Pillars 3, 4, 5 & 6: Reconciliations, Internal Control, Provision for Bad Debts, and Master Cases).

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


def _b26_cj_undercast_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    amount = rng.choice([2_400, 3_600, 4_800, 5_200, 6_500])
    prompt = (
        f"At month-end, the total of the Creditors Journal was undercast by {rand_fmt(amount)}. "
        "Explain the exact accounting correction required in the books of the business."
    )
    correct = (
        f"Credit the Creditors Control Account in the General Ledger with {rand_fmt(amount)}; "
        "no entry is required in the Creditors Ledger as individual suppliers were posted correctly from original invoices"
    )
    distractors = [
        f"Credit each individual supplier's account in the Creditors Ledger with {rand_fmt(amount)}",
        f"Debit the Creditors Control Account in the General Ledger with {rand_fmt(amount)}",
        f"Debit both Creditors Control and all individual accounts in the Creditors Ledger with {rand_fmt(amount)}",
    ]
    sol = [
        f"1. The Creditors Journal total is posted to the credit side of Creditors Control (purchases on credit).",
        f"2. Undercasting the journal means the monthly total posted to the control account was {rand_fmt(amount)} too low.",
        f"3. Individual supplier accounts in the Creditors Ledger are posted daily from actual source invoices, which were correct.",
        f"4. Therefore, only the Creditors Control Account in the General Ledger must be credited with {rand_fmt(amount)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A journal total posting error affects only the General Ledger control account.",
        "Undercasting credit purchases makes Creditors Control too low (credit side short).",
        "Individual supplier ledger accounts were posted from individual invoices, so they are already correct.",
    ]
    return make_control_question(
        "26_creditors_journal_undercast_correction",
        "Creditors Journal Undercast Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 80_000, 0, amount, 80_000 + amount),
        misconception_tags=["journal_undercast_mechanics", "control_only_adjustment"],
    )


def _b27_cj_overcast_correction(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    amount = rng.choice([1_800, 2_700, 3_500, 4_200, 5_800])
    prompt = (
        f"The Purchases column total of the Creditors Journal was overcast by {rand_fmt(amount)} at month-end. "
        "How must this casting error be corrected?"
    )
    correct = (
        f"Debit the Creditors Control Account with {rand_fmt(amount)} in the General Ledger; "
        "no change is made to the Creditors Ledger"
    )
    distractors = [
        f"Credit the Creditors Control Account with {rand_fmt(amount)} in the General Ledger",
        f"Debit each creditor's account in the Creditors Ledger by {rand_fmt(amount)}",
        f"Credit the Bank Account and debit Creditors Control with {rand_fmt(amount)}",
    ]
    sol = [
        f"1. Overcasting the Creditors Journal means Creditors Control was credited with {rand_fmt(amount)} too much.",
        f"2. To reverse the excess credit, Creditors Control must be debited with {rand_fmt(amount)}.",
        f"3. Individual creditors' accounts were correctly posted from original source invoices, so their balances are accurate.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Overcasting credit purchases overstates Creditors Control (credit balance too high).",
        "To reduce a credit balance in a liability control account, you debit the account.",
        "Individual creditor accounts are not affected by a journal summation error.",
    ]
    return make_control_question(
        "27_creditors_journal_overcast_correction",
        "Creditors Journal Overcast Correction",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=("Creditors Control", 90_000, amount, 0, 90_000 - amount),
        misconception_tags=["journal_overcast_mechanics", "control_account_debit_reduction"],
    )


def _b28_creditors_individual_account_error(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    supplier_a = rng.choice(["Cape Timber Ltd", "Durban Plastics CC", "Gauteng Steelworks"])
    supplier_b = rng.choice(["Alpine Supplies", "Apex Hardware", "Highveld Motors"])
    invoice_amt = rng.choice([14_600, 18_900, 22_400, 27_500])
    prompt = (
        f"An invoice of {rand_fmt(invoice_amt)} received from {supplier_a} was correctly recorded in the Creditors Journal "
        f"but was mistakenly posted to the account of {supplier_b} in the Creditors Ledger. "
        "What corrective adjustment is required?"
    )
    correct = (
        f"Debit {supplier_b}'s account with {rand_fmt(invoice_amt)} and credit {supplier_a}'s account with {rand_fmt(invoice_amt)} "
        "in the Creditors Ledger; no entry is made in the Creditors Control Account"
    )
    distractors = [
        f"Debit Creditors Control and credit {supplier_a} with {rand_fmt(invoice_amt)}",
        f"Credit Creditors Control and debit {supplier_b} with {rand_fmt(invoice_amt)}",
        f"Debit {supplier_a} and credit {supplier_b} with {rand_fmt(invoice_amt)} in the Creditors Ledger",
    ]
    sol = [
        f"1. The transaction was correctly entered in the Creditors Journal, so the Creditors Control total is completely accurate.",
        f"2. In the subsidiary Creditors Ledger, {supplier_b}'s account was erroneously credited with {rand_fmt(invoice_amt)}.",
        f"3. To fix this: Debit {supplier_b} (reversing error) and credit {supplier_a} (recording true liability).",
        f"4. The Creditors Control account in the General Ledger requires zero adjustment.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The error occurred only between two individual subsidiary ledger accounts.",
        "The journal total was correct, so the control account is unaffected.",
        "Debit the account erroneously credited and credit the correct supplier.",
    ]
    return make_control_question(
        "28_creditors_individual_account_posting_error",
        "Creditors Subsidiary Ledger Posting Error",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Ledger Allocation", invoice_amt, invoice_amt),
        misconception_tags=["subsidiary_ledger_transfer", "control_unaffected_by_ledger_misallocation"],
    )


def _b29_errors_affecting_control_vs_ledger_creditors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following bookkeeping errors affects BOTH the Creditors Control Account in the General Ledger "
        "AND the individual supplier's account in the Creditors Ledger?"
    )
    correct = "An original purchase invoice from a supplier was completely omitted from the Creditors Journal"
    distractors = [
        "The Purchases column total in the Creditors Journal was undercast by R5 000",
        "An invoice correctly entered in the Creditors Journal was posted to the wrong supplier's account in the Creditors Ledger",
        "The list of creditors was incorrectly added up by R3 200",
    ]
    sol = [
        "1. Complete omission of an invoice from the CJ means the journal total is short (affecting Creditors Control) "
        "and daily posting to the supplier's account was missed (affecting Creditors Ledger).",
        "2. Casting errors in the journal affect ONLY the control account.",
        "3. Posting to the wrong supplier or adding up the list of creditors affects ONLY the subsidiary ledger / list.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An omission from a journal of prime entry impacts both the monthly total (control) and the daily ledger posting.",
        "Journal column addition errors affect only the control account.",
        "Errors made during posting to personal accounts affect only the subsidiary ledger.",
    ]
    return make_control_question(
        "29_errors_affecting_only_control_vs_only_subsidiary_creditors",
        "Classification of Errors Affecting Control vs Subsidiary Ledger",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Error Scope Analysis", 50_000, 50_000),
        misconception_tags=["error_classification_control_vs_subsidiary", "omission_dual_impact"],
    )


def _b30_contra_entry_settlement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    trader = rng.choice(["T. Khumalo", "V. Naidoo", "B. Mthembu", "S. Botha"])
    debtor_bal = rng.choice([12_000, 15_000, 18_000, 24_000])
    creditor_bal = debtor_bal - rng.choice([3_000, 4_000, 5_000, 6_000])
    contra_amt = min(debtor_bal, creditor_bal)
    prompt = (
        f"{trader} is both a debtor owing {rand_fmt(debtor_bal)} and a creditor whom the business owes {rand_fmt(creditor_bal)}. "
        "It was agreed to offset the mutual balances (contra entry). "
        f"What is the amount and exact general journal entry to record this settlement?"
    )
    correct = (
        f"R{contra_amt:n}: Debit Creditors Control (and {trader} in Creditors Ledger) {rand_fmt(contra_amt)}; "
        f"Credit Debtors Control (and {trader} in Debtors Ledger) {rand_fmt(contra_amt)}"
    )
    distractors = [
        f"R{contra_amt:n}: Debit Debtors Control {rand_fmt(contra_amt)}; Credit Creditors Control {rand_fmt(contra_amt)}",
        f"R{debtor_bal:n}: Debit Creditors Control {rand_fmt(debtor_bal)}; Credit Debtors Control {rand_fmt(debtor_bal)}",
        f"R{(debtor_bal - creditor_bal):n}: Debit Bank {rand_fmt(debtor_bal - creditor_bal)}; Credit Debtors Control {rand_fmt(debtor_bal - creditor_bal)}",
    ]
    sol = [
        f"1. Mutual balances are offset up to the value of the smaller balance: min({rand_fmt(debtor_bal)}, {rand_fmt(creditor_bal)}) = {rand_fmt(contra_amt)}.",
        f"2. To reduce liability to the creditor: Debit Creditors Control (and personal account in Creditors Ledger) {rand_fmt(contra_amt)}.",
        f"3. To reduce claim against the debtor: Credit Debtors Control (and personal account in Debtors Ledger) {rand_fmt(contra_amt)}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A contra entry offsets mutual indebtedness up to the smaller balance.",
        "Debtors Control is an asset (decreased by credit); Creditors Control is a liability (decreased by debit).",
        "Both the control accounts and the individual subsidiary accounts must be adjusted.",
    ]
    return make_control_question(
        "30_contra_entry_settlement_creditors_to_debtors",
        "Contra Entry Mutual Balance Settlement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Contra Settlement", contra_amt, contra_amt),
        misconception_tags=["contra_entry_rules", "smaller_balance_offset_rule"],
    )


def _b31_debtors_list_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    provisional_list = rng.choice([84_000, 92_000, 105_000, 118_000])
    invoice_omitted = rng.choice([3_200, 4_500, 5_600])
    credit_note_overcast_ledger = rng.choice([800, 1_200, 1_500])
    corrected_list = provisional_list + invoice_omitted + credit_note_overcast_ledger
    prompt = (
        f"The provisional total of the Debtors List was {rand_fmt(provisional_list)}. "
        "Upon audit, the following errors in the Debtors Ledger were uncovered:\n"
        f"• An invoice of {rand_fmt(invoice_omitted)} was omitted from a debtor's account.\n"
        f"• A credit note was erroneously debited instead of credited to a customer's account in the ledger, "
        f"requiring a correction of {rand_fmt(credit_note_overcast_ledger)} to reflect the proper balance.\n"
        f"(Wait: if an omitted invoice is added (+{rand_fmt(invoice_omitted)}) and a ledger correction of +{rand_fmt(credit_note_overcast_ledger)} is applied).\n"
        "Calculate the corrected total of the Debtors List."
    )
    correct = rand_fmt(corrected_list)
    distractors = [
        rand_fmt(provisional_list - invoice_omitted + credit_note_overcast_ledger),
        rand_fmt(provisional_list + invoice_omitted - credit_note_overcast_ledger),
        rand_fmt(provisional_list - invoice_omitted - credit_note_overcast_ledger),
    ]
    sol = [
        f"1. Provisional Debtors List: {rand_fmt(provisional_list)}.",
        f"2. Add omitted invoice to debtor: +{rand_fmt(invoice_omitted)}.",
        f"3. Add ledger correction adjustment: +{rand_fmt(credit_note_overcast_ledger)}.",
        f"4. Corrected Debtors List: {rand_fmt(provisional_list)} + {rand_fmt(invoice_omitted)} + {rand_fmt(credit_note_overcast_ledger)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "An omitted invoice increases the total amount owed by debtors.",
        "Reconcile each adjustment directly into the Debtors List total.",
        "Add the individual corrections to the provisional list total.",
    ]
    return make_control_question(
        "31_debtors_list_reconciliation_schedule_compilation",
        "Debtors List Reconciliation Schedule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors List Schedule", provisional_list, corrected_list),
        misconception_tags=["debtors_list_reconciliation", "subsidiary_ledger_correction"],
    )


def _b32_debtors_control_closing_balance_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    provisional_ctrl = rng.choice([95_000, 110_000, 125_000, 140_000])
    interest_charged = rng.choice([1_400, 1_800, 2_200])
    bad_debt_written_off = rng.choice([3_500, 4_200, 5_100])
    corrected_ctrl = provisional_ctrl + interest_charged - bad_debt_written_off
    prompt = (
        f"Before year-end adjustments, the Debtors Control Account had a debit balance of {rand_fmt(provisional_ctrl)}. "
        "The following year-end transactions had not yet been recorded in the control account:\n"
        f"• Overdue interest charged on debtors: {rand_fmt(interest_charged)}\n"
        f"• Irrecoverable debt written off as bad debt: {rand_fmt(bad_debt_written_off)}\n"
        "Calculate the final corrected debit balance of the Debtors Control Account."
    )
    correct = rand_fmt(corrected_ctrl)
    distractors = [
        rand_fmt(provisional_ctrl - interest_charged + bad_debt_written_off),
        rand_fmt(provisional_ctrl + interest_charged + bad_debt_written_off),
        rand_fmt(provisional_ctrl - interest_charged - bad_debt_written_off),
    ]
    sol = [
        f"1. Provisional balance: {rand_fmt(provisional_ctrl)}.",
        f"2. Interest charged increases debtors: +{rand_fmt(interest_charged)}.",
        f"3. Bad debts written off reduces debtors: -{rand_fmt(bad_debt_written_off)}.",
        f"4. Corrected Balance: {rand_fmt(provisional_ctrl)} + {rand_fmt(interest_charged)} - {rand_fmt(bad_debt_written_off)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Interest charged on overdue accounts increases the asset Debtors Control.",
        "Writing off bad debts reduces the asset Debtors Control.",
        "Add interest and subtract bad debts from the provisional balance.",
    ]
    return make_control_question(
        "32_debtors_control_account_closing_balance_reconciliation",
        "Debtors Control Closing Balance Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Control Reconciliation", provisional_ctrl, corrected_ctrl),
        misconception_tags=["control_account_year_end_adjustments", "interest_and_bad_debts_impact"],
    )


def _b33_creditors_list_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    provisional_list = rng.choice([65_000, 78_000, 89_000, 96_000])
    invoice_omitted = rng.choice([4_200, 5_500, 6_800])
    discount_omitted = rng.choice([600, 950, 1_200])
    corrected_list = provisional_list + invoice_omitted - discount_omitted
    prompt = (
        f"The provisional total of the Creditors List extracted from the Creditors Ledger was {rand_fmt(provisional_list)}. "
        "An examination revealed the following:\n"
        f"• An invoice for goods purchased on credit from a supplier was omitted from their account: {rand_fmt(invoice_omitted)}\n"
        f"• A discount received from a creditor was not posted to the supplier's account: {rand_fmt(discount_omitted)}\n"
        "Calculate the corrected total of the Creditors List."
    )
    correct = rand_fmt(corrected_list)
    distractors = [
        rand_fmt(provisional_list - invoice_omitted + discount_omitted),
        rand_fmt(provisional_list + invoice_omitted + discount_omitted),
        rand_fmt(provisional_list - invoice_omitted - discount_omitted),
    ]
    sol = [
        f"1. Provisional Creditors List: {rand_fmt(provisional_list)}.",
        f"2. Add omitted purchase invoice: +{rand_fmt(invoice_omitted)}.",
        f"3. Subtract omitted discount received: -{rand_fmt(discount_omitted)}.",
        f"4. Corrected Creditors List: {rand_fmt(provisional_list)} + {rand_fmt(invoice_omitted)} - {rand_fmt(discount_omitted)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Invoices increase the amount owed to suppliers (+).",
        "Discounts received reduce the amount owed to suppliers (-).",
        "Net adjustment = +invoice - discount.",
    ]
    return make_control_question(
        "33_creditors_list_reconciliation_schedule_compilation",
        "Creditors List Reconciliation Schedule",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors List Schedule", provisional_list, corrected_list),
        misconception_tags=["creditors_list_adjustments", "discount_received_subsidiary_deduction"],
    )


def _b34_creditors_control_closing_balance_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    provisional_ctrl = rng.choice([72_000, 85_000, 94_000, 108_000])
    interest_charged = rng.choice([1_100, 1_500, 2_100])
    invoice_omitted = rng.choice([4_800, 6_200, 7_500])
    corrected_ctrl = provisional_ctrl + interest_charged + invoice_omitted
    prompt = (
        f"The Creditors Control Account showed a credit balance of {rand_fmt(provisional_ctrl)} before month-end reconciliations. "
        "The following adjustments must be reflected in the control account:\n"
        f"• Interest charged by suppliers on overdue accounts: {rand_fmt(interest_charged)}\n"
        f"• A credit purchase invoice completely omitted from the Creditors Journal: {rand_fmt(invoice_omitted)}\n"
        "Calculate the corrected closing credit balance of the Creditors Control Account."
    )
    correct = rand_fmt(corrected_ctrl)
    distractors = [
        rand_fmt(provisional_ctrl - interest_charged - invoice_omitted),
        rand_fmt(provisional_ctrl + interest_charged - invoice_omitted),
        rand_fmt(provisional_ctrl - interest_charged + invoice_omitted),
    ]
    sol = [
        f"1. Provisional credit balance: {rand_fmt(provisional_ctrl)}.",
        f"2. Overdue interest increases the liability to creditors: +{rand_fmt(interest_charged)}.",
        f"3. Omitted credit purchase invoice increases liability: +{rand_fmt(invoice_omitted)}.",
        f"4. Corrected Credit Balance: {rand_fmt(provisional_ctrl)} + {rand_fmt(interest_charged)} + {rand_fmt(invoice_omitted)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Creditors Control is a liability account (credit balance).",
        "Both interest charged by suppliers and omitted purchase invoices increase the liability.",
        "Add both amounts to the provisional balance.",
    ]
    return make_control_question(
        "34_creditors_control_account_closing_balance_reconciliation",
        "Creditors Control Closing Balance Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Control Reconciliation", provisional_ctrl, corrected_ctrl),
        misconception_tags=["creditors_control_reconciliation", "liability_increases_credit"],
    )


def _b35_provision_for_bad_debts_base_calculation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    initial_debtors = rng.choice([160_000, 180_000, 200_000, 220_000])
    additional_bad_debts = rng.choice([4_000, 5_000, 8_000, 10_000])
    percentage = rng.choice([4, 5, 6])
    net_debtors = initial_debtors - additional_bad_debts
    required_provision = int(net_debtors * percentage / 100)
    prompt = (
        f"At financial year-end, the Debtors Control balance is {rand_fmt(initial_debtors)}. "
        f"An additional irrecoverable debt of {rand_fmt(additional_bad_debts)} must be written off. "
        f"The business maintains a Provision for Bad Debts equal to {percentage}% of outstanding debtors. "
        "Calculate the required balance of the Provision for Bad Debts Account at year-end."
    )
    correct = rand_fmt(required_provision)
    wrong_on_initial = int(initial_debtors * percentage / 100)
    distractors = [
        rand_fmt(wrong_on_initial),
        rand_fmt(required_provision + 500),
        rand_fmt(required_provision - 500),
    ]
    sol = [
        f"1. First deduct the additional bad debt written off: {rand_fmt(initial_debtors)} - {rand_fmt(additional_bad_debts)} = {rand_fmt(net_debtors)}.",
        f"2. The provision is calculated strictly on the remaining good/collectible debtors: {percentage}% of {rand_fmt(net_debtors)}.",
        f"3. Required Provision: {rand_fmt(net_debtors)} × {percentage}% = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Always write off additional bad debts before calculating the required provision.",
        "Calculate the percentage on the net adjusted debtors balance.",
        "Provision = (Debtors - Additional Bad Debts) × Rate.",
    ]
    return make_control_question(
        "35_provision_for_bad_debts_base_calculation",
        "Provision for Bad Debts Base Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Provision Calculation", net_debtors, required_provision),
        misconception_tags=["provision_base_bad_debts_deduction", "provision_percentage_order"],
    )


def _b36_provision_increase_operating_expense(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    existing_provision = rng.choice([6_000, 7_500, 8_000, 9_200])
    new_provision = existing_provision + rng.choice([1_200, 1_800, 2_400, 3_000])
    adjustment = new_provision - existing_provision
    prompt = (
        f"The Provision for Bad Debts Account had a balance of {rand_fmt(existing_provision)} on 1 March 2025. "
        f"On 28 February 2026, the required provision based on the year-end debtors ledger is {rand_fmt(new_provision)}. "
        "What is the amount and disclosure of the Provision for Bad Debts Adjustment in the Statement of Comprehensive Income?"
    )
    correct = f"Operating Expense of {rand_fmt(adjustment)}"
    distractors = [
        f"Other Operating Income of {rand_fmt(adjustment)}",
        f"Operating Expense of {rand_fmt(new_provision)}",
        f"Administrative Income of {rand_fmt(existing_provision)}",
    ]
    sol = [
        f"1. Existing Provision: {rand_fmt(existing_provision)}.",
        f"2. Required Year-End Provision: {rand_fmt(new_provision)}.",
        f"3. Increase in Provision: {rand_fmt(new_provision)} - {rand_fmt(existing_provision)} = {rand_fmt(adjustment)}.",
        f"4. An increase in the provision represents an estimated future loss, disclosed under Operating Expenses in the Income Statement.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Compare the new provision with the existing provision.",
        "When the provision increases, the difference is an Operating Expense.",
        "Adjustment = New Provision - Old Provision.",
    ]
    return make_control_question(
        "36_provision_for_bad_debts_increase_operating_expense",
        "Provision for Bad Debts Increase as Operating Expense",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Provision Adjustment", existing_provision, new_provision),
        misconception_tags=["provision_increase_expense_classification", "provision_adjustment_vs_balance"],
    )


def _b37_provision_decrease_operating_income(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    existing_provision = rng.choice([10_500, 12_000, 14_000, 15_500])
    reduction = rng.choice([1_500, 2_200, 2_800, 3_400])
    new_provision = existing_provision - reduction
    prompt = (
        f"The Provision for Bad Debts currently standing in the ledger is {rand_fmt(existing_provision)}. "
        f"Due to stricter credit vetting, the required provision at year-end is determined to be {rand_fmt(new_provision)}. "
        "How is this adjustment treated in the financial statements?"
    )
    correct = f"Disclosed as Other Operating Income of {rand_fmt(reduction)} in the Statement of Comprehensive Income"
    distractors = [
        f"Disclosed as an Operating Expense of {rand_fmt(reduction)}",
        f"Disclosed as a deduction from Retained Income of {rand_fmt(reduction)}",
        f"Disclosed as Other Operating Income of {rand_fmt(new_provision)}",
    ]
    sol = [
        f"1. Existing Provision: {rand_fmt(existing_provision)}.",
        f"2. Required New Provision: {rand_fmt(new_provision)}.",
        f"3. Decrease in Provision: {rand_fmt(existing_provision)} - {rand_fmt(new_provision)} = {rand_fmt(reduction)}.",
        f"4. A decrease in provision represents a recovery of previously anticipated losses, disclosed under Other Operating Income.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "When the required provision is lower than the existing balance, the provision has decreased.",
        "A decrease in provision is credited to Provision for Bad Debts Adjustment.",
        "It is disclosed under Other Operating Income in the Income Statement.",
    ]
    return make_control_question(
        "37_provision_for_bad_debts_decrease_operating_income",
        "Provision for Bad Debts Decrease as Operating Income",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Provision Decrease", existing_provision, new_provision),
        misconception_tags=["provision_decrease_income_classification", "provision_reduction_accounting"],
    )


def _b38_net_trade_debtors_balance_sheet(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtors_total = rng.choice([250_000, 320_000, 410_000, 480_000])
    prov_pct = rng.choice([5, 6, 8])
    provision = int(debtors_total * prov_pct / 100)
    net_debtors = debtors_total - provision
    prompt = (
        f"In Note 6 (Trade and Other Receivables) of a company's balance sheet, Trade Debtors stand at {rand_fmt(debtors_total)} "
        f"and the Provision for Bad Debts is maintained at {prov_pct}%. "
        "Calculate the Net Trade Debtors carrying value to be disclosed under Trade and Other Receivables."
    )
    correct = rand_fmt(net_debtors)
    distractors = [
        rand_fmt(debtors_total + provision),
        rand_fmt(net_debtors - 10_000),
        rand_fmt(debtors_total),
    ]
    sol = [
        f"1. Gross Trade Debtors: {rand_fmt(debtors_total)}.",
        f"2. Provision for Bad Debts: {prov_pct}% of {rand_fmt(debtors_total)} = {rand_fmt(provision)}.",
        f"3. Net Trade Debtors = Gross Debtors - Provision for Bad Debts: {rand_fmt(debtors_total)} - {rand_fmt(provision)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "In Note 6, Provision for Bad Debts is deducted from Trade Debtors.",
        "Net Trade Debtors = Debtors Control - Provision for Bad Debts.",
        "This reflects the conservative carrying amount expected to be collected.",
    ]
    return make_control_question(
        "38_net_trade_debtors_balance_sheet_disclosure",
        "Net Trade Debtors Balance Sheet Disclosure",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Net Debtors Carrying Value", debtors_total, net_debtors),
        misconception_tags=["net_trade_debtors_note_6", "provision_contra_asset_disclosure"],
    )


def _b39_internal_control_credit_approval(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A manufacturing company noticed that bad debts written off increased from 2% to 7% of total credit sales. "
        "Which internal control measure should the financial manager implement immediately to reduce the risk of future bad debts?"
    )
    correct = "Perform thorough credit vetting (credit bureau checks, bank references, financial statements) and set formal credit limits for all new and existing customers"
    distractors = [
        "Increase the selling price of credit sales by 10% to cover anticipated bad debt losses",
        "Allow sales representatives on commission to approve credit limits to boost sales volume",
        "Cease all credit sales immediately and operate strictly on a cash-only basis",
    ]
    sol = [
        "1. High bad debt rates indicate poor credit vetting or lax credit limit enforcement.",
        "2. An effective internal control requires independent credit assessment, credit bureau reports, and credit limits.",
        "3. Sales representatives should never approve credit limits as they have a conflict of interest (commission incentive).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Credit vetting and credit limits protect the business against default before sales are made.",
        "Sales reps should not set credit limits due to conflict of interest.",
        "Credit bureau checks and formal limits are standard corporate governance practices.",
    ]
    return make_control_question(
        "39_internal_control_credit_approval_limits",
        "Internal Control: Credit Vetting and Limits",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Credit Vetting & Limits", 100, 100),
        misconception_tags=["internal_control_credit_vetting", "credit_risk_mitigation"],
    )


def _b40_internal_control_monthly_statements(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Why is it a critical internal control measure for an enterprise to send detailed monthly account statements "
        "to all debtors promptly at the end of each billing cycle?"
    )
    correct = "It enables customers to verify charges, identify errors or unauthorized transactions promptly, and encourages timely payment within credit terms"
    distractors = [
        "It transfers legal responsibility for collection of debts to the postal service",
        "It eliminates the need for calculating depreciation on company vehicles",
        "It allows the business to legally charge interest exceeding the National Credit Act limits",
    ]
    sol = [
        "1. Monthly statements serve as an independent check between the customer's records and the business's records.",
        "2. Discrepancies, omissions, or fraud (such as teaming and lading) are uncovered quickly by customer feedback.",
        "3. It also serves as a formal reminder to pay within credit terms.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Statements allow customers to cross-check transactions against their own records.",
        "Early error and fraud detection is a primary internal control benefit.",
        "It accelerates cash collection from debtors.",
    ]
    return make_control_question(
        "40_internal_control_monthly_customer_statements",
        "Internal Control: Monthly Customer Statements",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Monthly Statements", 100, 100),
        misconception_tags=["monthly_statement_internal_control", "debtors_oversight_verification"],
    )


def _b41_internal_control_division_of_duties(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In a sound accounting internal control system, why must the clerk who maintains the Debtors Ledger "
        "NEVER be permitted to receive cash, issue receipts, or make entries in the Cash Receipts Journal?"
    )
    correct = "To maintain strict division of duties and prevent the manipulation of debtor balances to conceal stolen cash collections (lapping or teaming and lading)"
    distractors = [
        "Because cashiers are required by South African tax law to hold an auditing degree",
        "To ensure that all cash receipts are deposited strictly into foreign currency accounts",
        "Because the Debtors Ledger clerk is legally responsible for preparing the cash flow statement",
    ]
    sol = [
        "1. Segregation of duties prevents one person from having custody of cash and access to the accounting records.",
        "2. If the ledger clerk handled cash, they could pocket customer payments and write them off as bad debts or discounts (teaming and lading).",
        "3. Separating custody from recording ensures an independent check on cash collections.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Division of duties separates asset custody (cash) from accounting record-keeping (ledger).",
        "This prevents fraudulent misappropriation of cash collections.",
        "Lapping/teaming and lading is prevented by this control.",
    ]
    return make_control_question(
        "41_internal_control_division_of_duties_receivables",
        "Internal Control: Division of Duties in Receivables",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Segregation of Duties", 100, 100),
        misconception_tags=["division_of_duties_internal_control", "fraud_prevention_lapping"],
    )


def _b42_reconstructing_missing_credit_sales(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = rng.choice([45_000, 52_000, 60_000])
    close_bal = rng.choice([58_000, 65_000, 72_000])
    receipts = rng.choice([140_000, 165_000, 180_000])
    returns = rng.choice([3_200, 4_500, 5_800])
    discounts = rng.choice([2_100, 2_800, 3_500])
    bad_debts = rng.choice([1_500, 2_000, 2_500])
    # Equation: Open + Credit Sales = Close + Receipts + Returns + Discounts + Bad Debts
    # Credit Sales = Close + Receipts + Returns + Discounts + Bad Debts - Open
    credit_sales = close_bal + receipts + returns + discounts + bad_debts - open_bal
    prompt = (
        "From the records of a retail business, the following information regarding Debtors Control was retrieved:\n"
        f"• Opening debit balance: {rand_fmt(open_bal)}\n"
        f"• Bank receipts from credit customers: {rand_fmt(receipts)}\n"
        f"• Discount allowed: {rand_fmt(discounts)}\n"
        f"• Debtors allowances (returns): {rand_fmt(returns)}\n"
        f"• Bad debts written off: {rand_fmt(bad_debts)}\n"
        f"• Closing debit balance: {rand_fmt(close_bal)}\n"
        "Reconstruct the Debtors Control Account to determine total Credit Sales for the period."
    )
    correct = rand_fmt(credit_sales)
    distractors = [
        rand_fmt(credit_sales - 10_000),
        rand_fmt(credit_sales + 10_000),
        rand_fmt(close_bal + receipts - open_bal),
    ]
    sol = [
        f"1. Total debits must equal total credits in the Debtors Control Account.",
        f"2. Credit side entries: Receipts ({rand_fmt(receipts)}) + Discounts ({rand_fmt(discounts)}) + Returns ({rand_fmt(returns)}) + Bad debts ({rand_fmt(bad_debts)}) + Closing balance ({rand_fmt(close_bal)}) = {rand_fmt(receipts + discounts + returns + bad_debts + close_bal)}.",
        f"3. Debit side entries: Opening balance ({rand_fmt(open_bal)}) + Credit Sales.",
        f"4. Credit Sales = Total credits ({rand_fmt(receipts + discounts + returns + bad_debts + close_bal)}) - Opening balance ({rand_fmt(open_bal)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debtors Control debit side: Opening balance + Credit sales + Interest.",
        "Debtors Control credit side: Bank receipts + Discounts allowed + Returns + Bad debts + Closing balance.",
        "Balance the T-account to solve for the missing credit sales.",
    ]
    return make_control_question(
        "42_reconstructing_missing_credit_sales_from_control",
        "Reconstructing Missing Credit Sales from Debtors Control",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors T-Account", open_bal + credit_sales, open_bal + credit_sales),
        misconception_tags=["t_account_reconstruction", "missing_credit_sales_formula"],
    )


def _b43_reconstructing_missing_credit_purchases(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = rng.choice([38_000, 44_000, 50_000])
    close_bal = rng.choice([46_000, 52_000, 61_000])
    payments = rng.choice([120_000, 140_000, 160_000])
    returns = rng.choice([2_800, 3_500, 4_200])
    discounts = rng.choice([1_800, 2_400, 3_100])
    # Equation: Open + Credit Purchases = Close + Payments + Returns + Discounts
    # Credit Purchases = Close + Payments + Returns + Discounts - Open
    credit_purchases = close_bal + payments + returns + discounts - open_bal
    prompt = (
        "The following summary data was extracted from the Creditors Control ledger:\n"
        f"• Opening balance (credit): {rand_fmt(open_bal)}\n"
        f"• Electronic bank payments to creditors: {rand_fmt(payments)}\n"
        f"• Discounts received: {rand_fmt(discounts)}\n"
        f"• Goods returned to suppliers (CAJ): {rand_fmt(returns)}\n"
        f"• Closing balance (credit): {rand_fmt(close_bal)}\n"
        "Reconstruct the Creditors Control Account to determine total Credit Purchases."
    )
    correct = rand_fmt(credit_purchases)
    distractors = [
        rand_fmt(credit_purchases - 8_000),
        rand_fmt(credit_purchases + 8_000),
        rand_fmt(close_bal + payments - open_bal),
    ]
    sol = [
        f"1. In Creditors Control, credit purchases increase the liability (credit side).",
        f"2. Debit side total = Payments ({rand_fmt(payments)}) + Discounts ({rand_fmt(discounts)}) + Returns ({rand_fmt(returns)}) + Closing balance ({rand_fmt(close_bal)}) = {rand_fmt(payments + discounts + returns + close_bal)}.",
        f"3. Credit side total = Opening balance ({rand_fmt(open_bal)}) + Credit purchases.",
        f"4. Credit Purchases = Debit total ({rand_fmt(payments + discounts + returns + close_bal)}) - Opening balance ({rand_fmt(open_bal)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Creditors Control debit side: Payments + Discounts received + Returns + Closing balance.",
        "Creditors Control credit side: Opening balance + Credit purchases + Interest.",
        "Subtract opening balance from the debit total to find credit purchases.",
    ]
    return make_control_question(
        "43_reconstructing_missing_credit_purchases_from_control",
        "Reconstructing Missing Credit Purchases from Creditors Control",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors T-Account", open_bal + credit_purchases, open_bal + credit_purchases),
        misconception_tags=["creditors_reconstruction", "missing_credit_purchases_formula"],
    )


def _b44_reconstructing_missing_cash_receipts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = rng.choice([60_000, 75_000, 85_000])
    credit_sales = rng.choice([210_000, 240_000, 275_000])
    close_bal = rng.choice([70_000, 82_000, 90_000])
    discounts = rng.choice([3_500, 4_200, 5_000])
    returns = rng.choice([4_000, 5_500, 6_000])
    # Open + Sales = Close + Receipts + Discounts + Returns
    # Receipts = Open + Sales - Close - Discounts - Returns
    receipts = open_bal + credit_sales - close_bal - discounts - returns
    prompt = (
        "Using the following extract from the Debtors Control Account:\n"
        f"• Opening balance: {rand_fmt(open_bal)}\n"
        f"• Total credit sales for the year: {rand_fmt(credit_sales)}\n"
        f"• Discounts allowed to debtors: {rand_fmt(discounts)}\n"
        f"• Debtors allowances: {rand_fmt(returns)}\n"
        f"• Closing balance: {rand_fmt(close_bal)}\n"
        "Calculate the total cash receipts collected from credit debtors during the financial year."
    )
    correct = rand_fmt(receipts)
    distractors = [
        rand_fmt(receipts + 12_000),
        rand_fmt(receipts - 12_000),
        rand_fmt(open_bal + credit_sales - close_bal),
    ]
    sol = [
        f"1. Total debits in Debtors Control: Opening ({rand_fmt(open_bal)}) + Sales ({rand_fmt(credit_sales)}) = {rand_fmt(open_bal + credit_sales)}.",
        f"2. Total credits without receipts: Discounts ({rand_fmt(discounts)}) + Returns ({rand_fmt(returns)}) + Closing ({rand_fmt(close_bal)}) = {rand_fmt(discounts + returns + close_bal)}.",
        f"3. Cash Receipts = Total debits - Known credits: {rand_fmt(open_bal + credit_sales)} - {rand_fmt(discounts + returns + close_bal)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cash collected from debtors reduces the Debtors Control balance (credit side).",
        "Debit total = Opening Balance + Credit Sales.",
        "Cash Receipts = Debit Total - (Discounts + Returns + Closing Balance).",
    ]
    return make_control_question(
        "44_reconstructing_missing_cash_receipts_from_debtors",
        "Reconstructing Missing Cash Receipts from Debtors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Cash Receipts", open_bal + credit_sales, open_bal + credit_sales),
        misconception_tags=["cash_collection_reconstruction", "debtors_credit_side_balancing"],
    )


def _b45_reconstructing_missing_payments_creditors(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = rng.choice([55_000, 68_000, 74_000])
    credit_purchases = rng.choice([180_000, 210_000, 250_000])
    close_bal = rng.choice([62_000, 71_000, 80_000])
    discounts = rng.choice([2_500, 3_200, 4_100])
    returns = rng.choice([3_800, 4_500, 5_600])
    # Open + Purchases = Close + Payments + Discounts + Returns
    # Payments = Open + Purchases - Close - Discounts - Returns
    payments = open_bal + credit_purchases - close_bal - discounts - returns
    prompt = (
        "Given the following financial details for Creditors Control:\n"
        f"• Opening credit balance: {rand_fmt(open_bal)}\n"
        f"• Total credit purchases: {rand_fmt(credit_purchases)}\n"
        f"• Discounts received: {rand_fmt(discounts)}\n"
        f"• Returns and allowances: {rand_fmt(returns)}\n"
        f"• Closing credit balance: {rand_fmt(close_bal)}\n"
        "Calculate the total electronic payments made to trade creditors during the year."
    )
    correct = rand_fmt(payments)
    distractors = [
        rand_fmt(payments + 10_000),
        rand_fmt(payments - 10_000),
        rand_fmt(open_bal + credit_purchases - close_bal),
    ]
    sol = [
        f"1. Total credits in Creditors Control: Opening ({rand_fmt(open_bal)}) + Purchases ({rand_fmt(credit_purchases)}) = {rand_fmt(open_bal + credit_purchases)}.",
        f"2. Known debits: Discounts ({rand_fmt(discounts)}) + Returns ({rand_fmt(returns)}) + Closing ({rand_fmt(close_bal)}) = {rand_fmt(discounts + returns + close_bal)}.",
        f"3. Payments to Creditors = Total credits - Known debits: {rand_fmt(open_bal + credit_purchases)} - {rand_fmt(discounts + returns + close_bal)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Payments to suppliers reduce the liability (debit side of Creditors Control).",
        "Total credits = Opening balance + Credit purchases.",
        "Payments = Total credits - (Discounts received + Returns + Closing balance).",
    ]
    return make_control_question(
        "45_reconstructing_missing_payments_to_creditors",
        "Reconstructing Missing Payments to Creditors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Payments", open_bal + credit_purchases, open_bal + credit_purchases),
        misconception_tags=["creditors_payments_reconstruction", "creditors_debit_side_balancing"],
    )


def _b46_audit_verification_trade_receivables(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During the statutory external audit of a listed company, what is the primary substantive audit procedure "
        "employed by external auditors to verify the existence, ownership, and accuracy of Trade Debtors?"
    )
    correct = "Direct circularisation (sending formal positive confirmation requests directly to a sample of debtors to confirm their balances independently)"
    distractors = [
        "Interviewing the receptionist to confirm customer telephone etiquette",
        "Inspecting the physical warehouse to verify whether returned goods are stacked neatly",
        "Calculating the historical depreciation on company computers used in the accounts department",
    ]
    sol = [
        "1. Direct circularisation is an essential audit procedure where independent third-party confirmations are sent to debtors.",
        "2. The debtor responds directly to the auditor, verifying the existence and valuation of the receivable balance.",
        "3. This eliminates management bias and detects fictitious debtors or suppressed collections.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Third-party external confirmation is the strongest audit evidence for receivables.",
        "Circularisation involves asking debtors to confirm their balances directly to the auditor.",
        "This confirms existence and accuracy independently of management.",
    ]
    return make_control_question(
        "46_statutory_audit_verification_of_trade_receivables",
        "Audit Verification: Circularisation of Trade Debtors",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Debtors Circularisation", 100, 100),
        misconception_tags=["audit_verification_circularisation", "substantive_testing_receivables"],
    )


def _b47_audit_verification_trade_payables(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "How do external auditors primarily test for unrecorded liabilities and ensure the completeness of Trade Creditors at year-end?"
    )
    correct = "By reconciling suppliers' monthly statements directly to the Creditors Ledger accounts and performing a search for unrecorded liabilities on post-year-end bank payments"
    distractors = [
        "By asking the directors to sign a verbal guarantee that all creditors have been recorded",
        "By re-counting all finished goods inventory in the warehouse on the balance sheet date",
        "By verifying whether the company paid PAYE and UIF on time during the financial year",
    ]
    sol = [
        "1. The primary risk for trade liabilities is understatement (completeness assertion).",
        "2. Auditors inspect external supplier statements and reconcile them with ledger accounts to spot missing invoices.",
        "3. They also examine post-year-end bank payments and goods received notes to ensure invoices belonging to the period were not omitted.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "For liabilities, the primary audit risk is understatement (completeness).",
        "Supplier statements provide external independent evidence of amounts owed.",
        "Subsequent payments after year-end are examined to detect omitted invoices.",
    ]
    return make_control_question(
        "47_statutory_audit_verification_of_trade_payables",
        "Audit Verification: Completeness of Trade Payables",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Creditors Audit Verification", 100, 100),
        misconception_tags=["audit_completeness_assertion", "unrecorded_liabilities_search"],
    )


def _b48_note_6_and_note_9_integration(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtors_control_bal = rng.choice([220_000, 260_000, 310_000])
    debtor_credit_bals = rng.choice([4_500, 6_000, 7_500])
    creditors_control_bal = rng.choice([150_000, 180_000, 210_000])
    creditor_debit_bals = rng.choice([3_200, 4_800, 5_500])
    # Note 6 Trade Receivables: Debtors Debit Balances (Control + Credit Bals) + Creditor Debit Bals
    # Gross Debtors = Control + Debtor Credit Bals
    # Trade and other payables Note 9: Creditors Credit Balances (Control + Debit Bals) + Debtor Credit Bals
    gross_debtors = debtors_control_bal + debtor_credit_bals
    gross_creditors = creditors_control_bal + creditor_debit_bals
    prompt = (
        "At year-end, the trial balance shows:\n"
        f"• Debtors Control net debit balance: {rand_fmt(debtors_control_bal)} (including credit balances of {rand_fmt(debtor_credit_bals)} in Debtors Ledger)\n"
        f"• Creditors Control net credit balance: {rand_fmt(creditors_control_bal)} (including debit balances of {rand_fmt(creditor_debit_bals)} in Creditors Ledger)\n"
        "State the correct reclassified gross balances to be disclosed under Trade Debtors (in Note 6) and Trade Creditors (in Note 9)."
    )
    correct = f"Note 6 Trade Debtors: {rand_fmt(gross_debtors)}; Note 9 Trade Creditors: {rand_fmt(gross_creditors)}"
    distractors = [
        f"Note 6 Trade Debtors: {rand_fmt(debtors_control_bal)}; Note 9 Trade Creditors: {rand_fmt(creditors_control_bal)}",
        f"Note 6 Trade Debtors: {rand_fmt(debtors_control_bal - debtor_credit_bals)}; Note 9 Trade Creditors: {rand_fmt(creditors_control_bal - creditor_debit_bals)}",
        f"Note 6 Trade Debtors: {rand_fmt(gross_creditors)}; Note 9 Trade Creditors: {rand_fmt(gross_debtors)}",
    ]
    sol = [
        f"1. Net Debtors Control = Gross Debtors Debit Balances - Credit Balances.",
        f"2. Gross Debtors Debit Balances = Net Balance ({rand_fmt(debtors_control_bal)}) + Credit Balances ({rand_fmt(debtor_credit_bals)}) = {rand_fmt(gross_debtors)}.",
        f"3. The debtor credit balances ({rand_fmt(debtor_credit_bals)}) are transferred to Note 9 (Trade and Other Payables).",
        f"4. Net Creditors Control = Gross Creditors Credit Balances - Debit Balances.",
        f"5. Gross Creditors Credit Balances = Net Balance ({rand_fmt(creditors_control_bal)}) + Debit Balances ({rand_fmt(creditor_debit_bals)}) = {rand_fmt(gross_creditors)}.",
        f"6. The creditor debit balances ({rand_fmt(creditor_debit_bals)}) are transferred to Note 6 (Trade and Other Receivables).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Debtor credit balances cannot be netted off against trade debtors; they must be added back to get gross trade debtors.",
        "Creditor debit balances cannot be netted off against trade creditors; they must be added back to get gross trade creditors.",
        "Gross Debtors = Net + Credit balances; Gross Creditors = Net + Debit balances.",
    ]
    return make_control_question(
        "48_note_6_and_note_9_integration_of_control_balances",
        "Financial Statement Disclosure: Note 6 and Note 9 Integration",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Financial Statement Reclassification", gross_debtors, gross_creditors),
        misconception_tags=["netting_off_prohibition", "note_6_and_note_9_separation"],
    )


def _b49_complex_composite_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    provisional_ctrl = rng.choice([120_000, 135_000, 150_000])
    provisional_list = provisional_ctrl - rng.choice([4_200, 6_500, 8_100])
    # Error 1: Invoice of R3 600 correctly in DJ, omitted from debtor ledger -> affects list +3 600
    err1 = 3_600
    # Error 2: Journal undercast R2 000 -> affects control +2 000
    err2 = 2_000
    # Error 3: Bad debt of R1 500 written off in journal, not in control or ledger -> affects both -1 500
    err3 = 1_500
    corrected_ctrl = provisional_ctrl + err2 - err3
    corrected_list = provisional_list + err1 - err3
    diff = abs(corrected_ctrl - corrected_list)
    prompt = (
        f"The provisional balance of Debtors Control is {rand_fmt(provisional_ctrl)} and the provisional total of the Debtors List is {rand_fmt(provisional_list)}.\n"
        "Audit adjustments:\n"
        f"1. A sales invoice of {rand_fmt(err1)} entered in the DJ was omitted from the debtor's account in the ledger.\n"
        f"2. The Debtors Journal sales column was undercast by {rand_fmt(err2)}.\n"
        f"3. An irrecoverable debt of {rand_fmt(err3)} was omitted entirely from both the control account and the debtor's ledger.\n"
        "Calculate the corrected Debtors Control Account balance."
    )
    correct = rand_fmt(corrected_ctrl)
    distractors = [
        rand_fmt(provisional_ctrl + err1 + err2 - err3),
        rand_fmt(provisional_ctrl - err2 - err3),
        rand_fmt(corrected_ctrl + 3_600),
    ]
    sol = [
        f"1. Error 1 affects ONLY the Debtors List (omitted posting from DJ to customer). No impact on control account.",
        f"2. Error 2 affects ONLY Debtors Control (journal undercast: +{rand_fmt(err2)}).",
        f"3. Error 3 affects BOTH Debtors Control (-{rand_fmt(err3)}) and the customer's ledger (-{rand_fmt(err3)}).",
        f"4. Corrected Debtors Control = {rand_fmt(provisional_ctrl)} + {rand_fmt(err2)} - {rand_fmt(err3)} = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Identify which errors affect the control account and which affect only the list.",
        "Undercast in journal: +{rand_fmt(err2)} to Control.",
        "Omitted bad debt: -{rand_fmt(err3)} to Control.",
    ]
    return make_control_question(
        "49_complex_composite_multi_error_control_reconciliation",
        "Complex Multi-Error Control Account Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Composite Reconciliation", provisional_ctrl, corrected_ctrl),
        misconception_tags=["multi_error_reconciliation", "selective_control_vs_list_posting"],
    )


def _b50_master_comprehensive_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debtors_ctrl = rng.choice([240_000, 275_000, 310_000])
    interest = rng.choice([2_500, 3_200, 4_000])
    bad_debts = rng.choice([6_500, 8_200, 9_500])
    net_debtors = debtors_ctrl + interest - bad_debts
    prov_pct = rng.choice([4, 5])
    prov_amount = int(net_debtors * prov_pct / 100)
    net_carrying_value = net_debtors - prov_amount
    prompt = (
        "Comprehensive Master Case: Trade Receivables at Year-End\n"
        f"Provisional Debtors Control debit balance: {rand_fmt(debtors_ctrl)}.\n"
        "Year-end adjustments:\n"
        f"• Charge interest on overdue customer accounts: {rand_fmt(interest)}\n"
        f"• Write off irrecoverable debt: {rand_fmt(bad_debts)}\n"
        f"• Maintain a Provision for Bad Debts of {prov_pct}% on adjusted net debtors.\n"
        "Calculate the final carrying value of Net Trade Debtors to be reported in the Balance Sheet under Note 6."
    )
    correct = rand_fmt(net_carrying_value)
    distractors = [
        rand_fmt(net_debtors),
        rand_fmt(debtors_ctrl - int(debtors_ctrl * prov_pct / 100)),
        rand_fmt(net_carrying_value + 5_000),
    ]
    sol = [
        f"1. Adjusted Debtors Control = Provisional ({rand_fmt(debtors_ctrl)}) + Interest ({rand_fmt(interest)}) - Bad debts ({rand_fmt(bad_debts)}) = {rand_fmt(net_debtors)}.",
        f"2. Required Provision for Bad Debts = {prov_pct}% of {rand_fmt(net_debtors)} = {rand_fmt(prov_amount)}.",
        f"3. Final Net Trade Debtors = Adjusted Debtors ({rand_fmt(net_debtors)}) - Provision ({rand_fmt(prov_amount)}) = {correct}.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Step 1: Calculate adjusted debtors by adding interest and subtracting bad debts.",
        "Step 2: Calculate the provision as a percentage of the adjusted debtors.",
        "Step 3: Deduct the provision from the adjusted debtors to find the net carrying value.",
    ]
    return make_control_question(
        "50_master_comprehensive_control_accounts_reconciliation_case",
        "Master Comprehensive Trade Receivables Case",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="scales",
        scales_vals=("Master Receivables Audit", debtors_ctrl, net_carrying_value),
        misconception_tags=["master_receivables_reconciliation", "comprehensive_note_6_carrying_value"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_creditors_journal_undercast_correction": _b26_cj_undercast_correction,
    "27_creditors_journal_overcast_correction": _b27_cj_overcast_correction,
    "28_creditors_individual_account_posting_error": _b28_creditors_individual_account_error,
    "29_errors_affecting_only_control_vs_only_subsidiary_creditors": _b29_errors_affecting_control_vs_ledger_creditors,
    "30_contra_entry_settlement_creditors_to_debtors": _b30_contra_entry_settlement,
    "31_debtors_list_reconciliation_schedule_compilation": _b31_debtors_list_reconciliation,
    "32_debtors_control_account_closing_balance_reconciliation": _b32_debtors_control_closing_balance_reconciliation,
    "33_creditors_list_reconciliation_schedule_compilation": _b33_creditors_list_reconciliation,
    "34_creditors_control_account_closing_balance_reconciliation": _b34_creditors_control_closing_balance_reconciliation,
    "35_provision_for_bad_debts_base_calculation": _b35_provision_for_bad_debts_base_calculation,
    "36_provision_for_bad_debts_increase_operating_expense": _b36_provision_increase_operating_expense,
    "37_provision_for_bad_debts_decrease_operating_income": _b37_provision_decrease_operating_income,
    "38_net_trade_debtors_balance_sheet_disclosure": _b38_net_trade_debtors_balance_sheet,
    "39_internal_control_credit_approval_limits": _b39_internal_control_credit_approval,
    "40_internal_control_monthly_customer_statements": _b40_internal_control_monthly_statements,
    "41_internal_control_division_of_duties_receivables": _b41_internal_control_division_of_duties,
    "42_reconstructing_missing_credit_sales_from_control": _b42_reconstructing_missing_credit_sales,
    "43_reconstructing_missing_credit_purchases_from_control": _b43_reconstructing_missing_credit_purchases,
    "44_reconstructing_missing_cash_receipts_from_debtors": _b44_reconstructing_missing_cash_receipts,
    "45_reconstructing_missing_payments_to_creditors": _b45_reconstructing_missing_payments_creditors,
    "46_statutory_audit_verification_of_trade_receivables": _b46_audit_verification_trade_receivables,
    "47_statutory_audit_verification_of_trade_payables": _b47_audit_verification_trade_payables,
    "48_note_6_and_note_9_integration_of_control_balances": _b48_note_6_and_note_9_integration,
    "49_complex_composite_multi_error_control_reconciliation": _b49_complex_composite_reconciliation,
    "50_master_comprehensive_control_accounts_reconciliation_case": _b50_master_comprehensive_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

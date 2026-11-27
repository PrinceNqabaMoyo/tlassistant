"""Grade 12 Accounting Term 2 Topic 6: Bank reconciliation.
Archetypes 26 through 50 (Pillars 2, 3 & 4: BRS Compilation, Forensic Cash Audit, Internal Controls & Master Cases).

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


def _ensure_distinct_mcq_options(opts, correct_ans):
    """Perturbs colliding numeric/formula distractors in-place so all 4 MCQ options are distinct."""
    if not isinstance(opts, list) or len(opts) < 2:
        return opts
    import re as _re
    seen = set()
    corr_s = str(correct_ans).strip() if correct_ans is not None else ""
    if corr_s:
        seen.add(corr_s.lower())
    out = []
    corr_kept = False
    for o in opts:
        s = str(o).strip()
        if s.lower() == corr_s.lower() and not corr_kept:
            corr_kept = True
            out.append(s)
            continue
        if s.lower() not in seen:
            seen.add(s.lower())
            out.append(s)
            continue
        # Perturb the first integer/decimal token in the colliding distractor
        cand = s
        for step in (1, -1, 2, -2, 3, 5, 10, 100, 1000, 5000, 10000):
            # Prefer matching larger Rand/decimal numbers cleanly
            m_rand = _re.search(r"R\s*(\d[\d\s]*\d|\d+)", s)
            if m_rand:
                raw_n = m_rand.group(1).replace(" ", "")
                val = int(raw_n)
                delta = step * (1000 if val >= 10000 else (100 if val >= 1000 else 10))
                new_val = max(0, val + delta)
                fmt_new = f"{new_val:,}".replace(",", " ")
                cand = s[:m_rand.start(1)] + fmt_new + s[m_rand.end(1):]
            else:
                m_num = _re.search(r"(-?\d+(?:[.,]|\{,\})\d+|-?\d+)", s)
                if m_num:
                    tok = m_num.group(1)
                    if "{,}" in tok or "," in tok:
                        sep = "{,}" if "{,}" in tok else ","
                        fval = float(tok.replace("{,}", ".").replace(",", "."))
                        nval = round(fval + step * 0.5, 2)
                        ntok = f"{nval:.2f}".rstrip("0").rstrip(".").replace(".", sep)
                        cand = s[:m_num.start(1)] + ntok + s[m_num.end(1):]
                    else:
                        ival = int(tok)
                        nval = ival + step
                        cand = s[:m_num.start(1)] + str(nval) + s[m_num.end(1):]
            if cand.lower() not in seen:
                break
        if cand.lower() in seen:
            # Flip sign or prefix qualifier if text-only
            cand = s.replace("Favourable", "Unadjusted").replace("Overdraft", "Adjusted") if ("Favourable" in s or "Overdraft" in s) else f"Adjusted {s}"
        seen.add(cand.lower())
        out.append(cand)
    return out


def _b26_brs_reconciliation_to_ledger(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bank_stmt_bal = rng.randint(40, 70) * 1_000  # Credit (favourable)
    out_deposit = rng.randint(15, 30) * 1_000
    out_payments = rng.randint(20, 45) * 1_000
    adj_ledger_bal = bank_stmt_bal + out_deposit - out_payments

    prompt = (
        f"The Bank Reconciliation Statement of Cape Agulhas Ltd on 28 February 2024 reflects:\n\n"
        f"| BRS Item | Amount |\n"
        f"| :--- | :--- |\n"
        f"| Credit balance per Bank Statement | {rand_fmt(bank_stmt_bal)} |\n"
        f"| Outstanding deposit | {rand_fmt(out_deposit)} |\n"
        f"| Outstanding cheques and EFTs | {rand_fmt(out_payments)} |\n\n"
        f"Refer to the BRS schedule matrix diagram. Calculate the adjusted balance of the Bank Account in the General Ledger."
    )
    correct = f"{rand_fmt(adj_ledger_bal)} (Debit / Favourable)"
    distractors = [
        f"{rand_fmt(bank_stmt_bal - out_deposit + out_payments)} (Credit / Overdraft)",
        f"{rand_fmt(bank_stmt_bal + out_payments - out_deposit)} (Debit / Favourable)",
        f"{rand_fmt(adj_ledger_bal + 5_000)} (Debit / Favourable)",
    ]
    sol = [
        f"Reconciling equation: Adjusted Ledger Balance = Bank Statement Balance ({rand_fmt(bank_stmt_bal)}) + Outstanding Deposit ({rand_fmt(out_deposit)}) - Outstanding Payments ({rand_fmt(out_payments)}).",
        f"Adjusted Ledger Balance = {rand_fmt(bank_stmt_bal)} + {rand_fmt(out_deposit)} - {rand_fmt(out_payments)} = {rand_fmt(adj_ledger_bal)}.",
        f"Because the resulting balance is positive, it represents a favourable Debit balance in the General Ledger: {correct}.",
    ]
    hints = [
        "Add outstanding deposits to the bank statement credit balance, then subtract outstanding payments.",
        f"Evaluate {rand_fmt(bank_stmt_bal)} + {rand_fmt(out_deposit)} - {rand_fmt(out_payments)} carefully and verify the Rand amount.",
        "A positive business bank balance is a Debit (asset) in the General Ledger.",
    ]
    return make_bank_recon_question(
        "26_bank_reconciliation_statement_reconciliation_to_ledger",
        "BRS Reconciliation to Adjusted Ledger Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(bank_stmt_bal, out_deposit, out_payments, adj_ledger_bal),
        misconception_tags=["brs_sign_error", "debit_credit_ledger_balance_naming"],
    )


def _b27_brs_overdraft_reconciliation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overdraft_stmt = rng.randint(30, 60) * 1_000  # Debit on bank statement
    out_deposit = rng.randint(10, 25) * 1_000
    out_payments = rng.randint(15, 35) * 1_000
    # Overdraft is negative: -overdraft + out_dep - out_pay
    net_ledger = -overdraft_stmt + out_deposit - out_payments
    overdraft_ledger = abs(net_ledger)

    prompt = (
        f"On 31 January 2024, the Bank Statement of Karoo Transport Ltd reflected an overdrawn (debit) balance "
        f"of {rand_fmt(overdraft_stmt)}. The following reconciling items were identified:\n\n"
        f"- Outstanding deposit: {rand_fmt(out_deposit)}\n"
        f"- Outstanding electronic payments: {rand_fmt(out_payments)}\n\n"
        f"Refer to the BRS schedule matrix. Calculate the final adjusted balance on the Bank Account in the General Ledger."
    )
    correct = f"Overdraft (Credit balance) of {rand_fmt(overdraft_ledger)}"
    distractors = [
        f"Favourable (Debit balance) of {rand_fmt(overdraft_ledger)}",
        f"Overdraft (Credit balance) of {rand_fmt(overdraft_stmt + out_deposit)}",
        f"Favourable (Debit balance) of {rand_fmt(overdraft_stmt - out_payments)}",
    ]
    sol = [
        f"Bank Statement Debit (Overdraft) = -{rand_fmt(overdraft_stmt)}.",
        f"+ Outstanding Deposit = +{rand_fmt(out_deposit)}.",
        f"- Outstanding Payments = -{rand_fmt(out_payments)}.",
        f"Net Ledger Balance = -{rand_fmt(overdraft_stmt)} + {rand_fmt(out_deposit)} - {rand_fmt(out_payments)} = -{rand_fmt(overdraft_ledger)}.",
        f"A negative balance means the business remains in overdraft: {correct}.",
    ]
    hints = [
        "Treat an overdraft bank statement balance as a negative number (-R...).",
        f"Calculate: -{rand_fmt(overdraft_stmt)} + {rand_fmt(out_deposit)} - {rand_fmt(out_payments)}.",
        f"Result is -{rand_fmt(overdraft_ledger)}, indicating an overdrawn (Credit) balance.",
    ]
    return make_bank_recon_question(
        "27_bank_reconciliation_statement_overdraft_reconciliation",
        "Overdraft BRS Reconciliation Calculation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(-overdraft_stmt, out_deposit, out_payments, -overdraft_ledger),
        misconception_tags=["overdraft_sign_inversion_error", "bank_statement_debit_overdraft"],
    )


def _b28_post_dated_cheque_issued(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(10, 30) * 1_000

    prompt = (
        f"On 20 February 2024, Highveld Traders issued Cheque No. 544 for {rand_fmt(cheque_val)} dated 31 March 2024 "
        f"to a creditor in payment of merchandise.\n\n"
        f"How must this post-dated cheque issued be treated in the accounting records on 28 February 2024?"
    )
    correct = "No entry is made in the CPJ until March 2024; the cheque is recorded in a post-dated cheque register and excluded from the BRS"
    distractors = [
        f"Entered in the February CPJ and listed as an outstanding cheque in the February BRS for {rand_fmt(cheque_val)}",
        f"Entered in the February CRJ as a post-dated receipt of {rand_fmt(cheque_val)}",
        f"Debited directly to Creditors Control and credited to Bank in the February General Ledger",
    ]
    sol = [
        f"A post-dated cheque issued is not legal tender until its due date (31 March 2024).",
        f"It cannot be banked or cleared by the recipient before that date.",
        f"'Therefore, under South African National Curriculum Standards, it is NOT entered in the CPJ on 28 February and is NOT shown in the February BRS.'",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A post-dated cheque issued is dated for the future and cannot be cashed yet.",
        "It must not be entered into the Cash Payments Journal until its due date arrives.",
        "It does not appear on the current month's Bank Reconciliation Statement.",
    ]
    return make_bank_recon_question(
        "28_post_dated_cheque_issued_handling",
        "Post-Dated Cheque Issued Accounting Treatment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 30_000, 40_000),
        misconception_tags=["post_dated_cheque_premature_recording", "cheque_register_vs_cpj"],
    )


def _b29_post_dated_cheque_received(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(8, 25) * 1_000

    prompt = (
        f"On 25 January 2024, customer D. Ndlovu handed the cashier a cheque for {rand_fmt(cheque_val)} dated 28 February 2024 "
        f"in settlement of his account.\n\n"
        f"What is the correct procedure for handling this post-dated cheque received during January 2024?"
    )
    correct = "Safeguard the cheque in the safe and enter it in the post-dated cheque register; record in the CRJ only on 28 February 2024"
    distractors = [
        f"Record the cheque immediately in the January CRJ and list it as an outstanding deposit in the January BRS",
        f"Deposit the cheque immediately at the bank and record it in the January CPJ",
        f"Credit Debtors Control in January and debit Suspense Account until February",
    ]
    sol = [
        f"A post-dated cheque received cannot be deposited before the date on the face of the cheque.",
        f"It is stored in the company safe and logged in the memorandum post-dated cheque register.",
        f"It is only entered in the Cash Receipts Journal and banked on its due date (28 February 2024).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Post-dated cheques received cannot be banked until the date written on them.",
        "Do not enter them into the CRJ until the maturity date.",
        "Keep in safe and record in the post-dated cheque register.",
    ]
    return make_bank_recon_question(
        "29_post_dated_cheque_received_handling",
        "Post-Dated Cheque Received Accounting Treatment",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(60_000, 25_000, 15_000, 70_000),
        misconception_tags=["post_dated_receipt_premature_crj", "safeguarding_post_dated_cheques"],
    )


def _b30_lost_cheque_replacement(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(5, 20) * 1_000

    prompt = (
        f"Supplier SteelCorp reported that Cheque No. 305 for {rand_fmt(cheque_val)} was lost in the post. "
        f"The company stopped payment at the bank and issued replacement Cheque No. 340 for the same amount.\n\n"
        f"What accounting entries must be made to record this cancellation and replacement?"
    )
    correct = f"Cancel lost Cheque 305 by entering {rand_fmt(cheque_val)} in the CRJ; record replacement Cheque 340 for {rand_fmt(cheque_val)} in the CPJ"
    distractors = [
        f"Record both Cheque 305 and Cheque 340 in the CPJ totaling {rand_fmt(cheque_val * 2)}",
        f"Make no entries in the cash books; simply alter the cheque number on the Bank Reconciliation Statement",
        f"Debit Bank and Credit Creditors Control in the General Journal with no cash book entries",
    ]
    sol = [
        f"1. Cancel the original lost cheque: Enter {rand_fmt(cheque_val)} in the CRJ (or negative CPJ) to reverse the original payment.",
        f"2. Issue the replacement cheque: Enter new Cheque 340 of {rand_fmt(cheque_val)} in the CPJ.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Cancel the lost cheque by reversing it (CRJ entry).",
        "Record the new replacement cheque as a new payment (CPJ entry).",
        "This maintains an exact audit trail of all cheque numbers.",
    ]
    return make_bank_recon_question(
        "30_lost_cheque_replacement_entry",
        "Lost Cheque Cancellation and Replacement",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, cheque_val, cheque_val, 50_000),
        misconception_tags=["lost_cheque_no_entry_error", "cancellation_and_reissue_trail"],
    )


def _b31_teeming_and_lading_fraud(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cash_val = rng.randint(15, 35) * 1_000

    prompt = (
        f"An internal audit of cash receipts revealed that cash collected from customer A on 3 February ({rand_fmt(cash_val)}) "
        f"was only deposited on 18 February when cash collected from customer B was used to cover the delay.\n\n"
        f"Which specific form of cash fraud is demonstrated by this rolling delay in banking?"
    )
    correct = "Teeming and lading (rolling of cash collections)"
    distractors = [
        "Window dressing of financial statements",
        "Capitalisation of revenue repairs expenditure",
        "Unauthorized overdraft drawing",
    ]
    sol = [
        f"Teeming and lading involves the misappropriation of a customer's cash receipt and using subsequent collections from other customers to conceal the shortage.",
        f"Comparing receipt dates with bank deposit slip dates is the primary audit technique to detect teeming and lading.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Using cash received today to cover money stolen earlier is teeming and lading.",
        "Also known as the rolling of cash collections.",
        "Detected by matching receipt book dates with bank deposit slip dates.",
    ]
    return make_bank_recon_question(
        "31_teeming_and_lading_fraud_detection",
        "Teeming and Lading Fraud Detection",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, cash_val, cash_val, 50_000),
        misconception_tags=["teeming_and_lading_definition", "cash_rolling_fraud"],
    )


def _b32_delayed_deposit_investigation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    dep_val = rng.randint(25, 65) * 1_000

    prompt = (
        f"In reviewing the previous month's Bank Reconciliation Statement (31 January 2024), an auditor notices that an "
        f"outstanding deposit of {rand_fmt(dep_val)} still does not appear on the February Bank Statement (28 February 2024).\n\n"
        f"What immediate action should the senior accountant take regarding this deposit in transit?"
    )
    correct = "Investigate the cashier and bank deposit slips immediately, as a deposit outstanding for over a month strongly indicates misappropriation of cash"
    distractors = [
        "Leave the deposit on the BRS for another 5 months until it becomes stale",
        "Write off the deposit to Bad Debts as an uncollectable debtor balance",
        "Credit the Bank Account and debit Sales to cancel the transaction quietly",
    ]
    sol = [
        f"A genuine deposit in transit clears within 1 to 3 banking days.",
        f"A deposit that remains outstanding for a full month is an extreme red flag for theft or unbanked cash.",
        f"Immediate investigation and physical inspection of deposit slips and teller stamps is required.",
    ]
    hints = [
        "Bank deposits clear within 1-3 days.",
        "A deposit missing for a month indicates cash was likely stolen and never taken to the bank.",
        "Immediate forensic investigation is required.",
    ]
    return make_bank_recon_question(
        "32_delayed_deposit_investigation_and_safeguarding",
        "Delayed Deposit Investigation Internal Control",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(40_000, dep_val, 10_000, 40_000 + dep_val - 10_000),
        misconception_tags=["delayed_deposit_stale_confusion", "cash_theft_red_flag"],
    )


def _b33_separation_of_cash_duties(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "In a well-designed internal control environment for cash management, which of the following combinations of "
        "duties must NEVER be performed by the same employee?"
    )
    correct = "Collecting cash/cheques from customers AND preparing the Bank Reconciliation Statement"
    distractors = [
        "Preparing the monthly payroll schedule AND distributing employee payslips",
        "Reconciling the creditors ledger accounts AND preparing monthly payment requisitions for senior management review",
        "Counting physical trading stock AND assisting the sales manager with customer orders",
    ]
    sol = [
        "Segregation of duties requires that employees with physical access to cash (custody) must not be involved in reconciling cash accounts (monitoring/recording).",
        "If the cashier also prepares the bank reconciliation, they can conceal cash theft by falsifying reconciling items (e.g., fictitious deposits in transit).",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "The person handling cash must not be the person checking whether all cash was banked.",
        "Cash handling and bank reconciliation must be strictly separated.",
        "This prevents fraudulent concealment of cash shortages.",
    ]
    return make_bank_recon_question(
        "33_internal_controls_separation_of_cash_duties",
        "Segregation of Duties in Cash Management",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 15_000, 55_000),
        misconception_tags=["segregation_of_duties_violation", "cash_custody_vs_reconciliation"],
    )


def _b34_dual_authorization_efts(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which internal control measure provides the strongest protection against unauthorized electronic funds transfers "
        "(EFT fraud) from a corporate online banking profile?"
    )
    correct = "Enforcing dual authorization whereby an accountant loads payments and an independent senior director approves them using digital tokens"
    distractors = [
        "Allowing the bookkeeper to hold all passwords and make payments whenever suppliers phone",
        "Printing paper copies of payment confirmations and filing them in numerical order",
        "Performing bank reconciliations once a year after the financial year-end audit",
    ]
    sol = [
        "Dual authorization (maker-checker principle) ensures that no single individual can initiate and release company funds unilaterally.",
        "An independent director verifying invoices before releasing payments prevents internal fraud and unauthorized disbursements.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Online banking security requires two separate people to complete a transaction.",
        "One person loads (maker); another approves (checker).",
        "This is dual authorization using security tokens.",
    ]
    return make_bank_recon_question(
        "34_internal_controls_dual_authorization_of_efts",
        "Dual Authorization of Corporate EFTs",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(60_000, 30_000, 20_000, 70_000),
        misconception_tags=["online_banking_security_weakness", "maker_checker_principle"],
    )


def _b35_reconstruct_bank_statement_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    adj_ledger_bal = rng.randint(45, 80) * 1_000
    out_deposit = rng.randint(15, 30) * 1_000
    out_payments = rng.randint(20, 40) * 1_000
    # Formula: adj_ledger = stmt_bal + out_dep - out_pay => stmt_bal = adj_ledger - out_dep + out_pay
    stmt_bal = adj_ledger_bal - out_deposit + out_payments

    prompt = (
        f"The final adjusted balance in the General Ledger Bank Account of Queenstown Motors Ltd on 28 February 2024 "
        f"was {rand_fmt(adj_ledger_bal)} (Debit). The BRS includes:\n\n"
        f"- Outstanding deposit: {rand_fmt(out_deposit)}\n"
        f"- Outstanding cheques / EFTs: {rand_fmt(out_payments)}\n\n"
        f"Calculate the closing balance reflected on the Bank Statement on 28 February 2024."
    )
    correct = f"{rand_fmt(stmt_bal)} (Credit)"
    distractors = [
        f"{rand_fmt(adj_ledger_bal + out_deposit - out_payments)} (Credit)",
        f"{rand_fmt(stmt_bal)} (Debit)",
        f"{rand_fmt(stmt_bal + 5_000)} (Credit)",
    ]
    sol = [
        f"Reconstruction Formula: Bank Statement Balance = Adjusted Ledger Balance - Outstanding Deposits + Outstanding Payments.",
        f"Bank Statement Balance = {rand_fmt(adj_ledger_bal)} - {rand_fmt(out_deposit)} + {rand_fmt(out_payments)} = {rand_fmt(stmt_bal)}.",
        f"Because it is positive and matches a favourable ledger balance, it is a Credit balance on the Bank Statement: {correct}.",
    ]
    hints = [
        "Work backwards from the adjusted bank balance.",
        f"Subtract the outstanding deposit of {rand_fmt(out_deposit)} and add the outstanding payments of {rand_fmt(out_payments)}.",
        f"{rand_fmt(adj_ledger_bal)} - {rand_fmt(out_deposit)} + {rand_fmt(out_payments)} = {rand_fmt(stmt_bal)}.",
    ]
    return make_bank_recon_question(
        "35_reconstructing_missing_bank_statement_balance",
        "Reconstructing Missing Bank Statement Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(stmt_bal, out_deposit, out_payments, adj_ledger_bal),
        misconception_tags=["reconstruction_algebraic_sign_error", "bank_statement_credit_favourable"],
    )


def _b36_reconstruct_adjusted_ledger_balance(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stmt_bal = rng.randint(35, 65) * 1_000
    out_dep = rng.randint(12, 28) * 1_000
    out_pay = rng.randint(18, 38) * 1_000
    adj_ledger = stmt_bal + out_dep - out_pay

    prompt = (
        f"BRS Information for Witbank Industrial on 30 June 2024:\n"
        f"- Balance per Bank Statement: {rand_fmt(stmt_bal)} (Credit)\n"
        f"- Outstanding deposit: {rand_fmt(out_dep)}\n"
        f"- Outstanding EFTs: {rand_fmt(out_pay)}\n\n"
        f"Determine the adjusted Bank Account balance in the General Ledger."
    )
    correct = rand_fmt(adj_ledger)
    distractors = [
        rand_fmt(stmt_bal - out_dep + out_pay),
        rand_fmt(stmt_bal + out_pay),
        rand_fmt(adj_ledger + 4_000),
    ]
    sol = [
        f"Adjusted Ledger Balance = Bank Statement ({rand_fmt(stmt_bal)}) + Outstanding Deposit ({rand_fmt(out_dep)}) - Outstanding Payments ({rand_fmt(out_pay)}).",
        f"Adjusted Ledger Balance = {correct}.",
    ]
    hints = [
        "Bank statement credit balance + deposit - payments = adjusted ledger balance.",
        f"Evaluate {rand_fmt(stmt_bal)} + {rand_fmt(out_dep)} - {rand_fmt(out_pay)} carefully and verify the Rand amount.",
        "Make sure to subtract the payments.",
    ]
    return make_bank_recon_question(
        "36_reconstructing_missing_adjusted_bank_account_balance",
        "Reconstructing Adjusted Bank Account Balance",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(stmt_bal, out_dep, out_pay, adj_ledger),
        misconception_tags=["brs_reconciliation_algebra", "adjusted_bank_balance_calculation"],
    )


def _b37_reconstruct_outstanding_deposit(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stmt_bal = 40_000
    out_pay = 25_000
    adj_ledger = 50_000
    # adj_ledger = stmt_bal + out_dep - out_pay => out_dep = adj_ledger - stmt_bal + out_pay = 50 000 - 40 000 + 25 000 = 35 000
    out_dep = adj_ledger - stmt_bal + out_pay

    prompt = (
        f"The accountant of Venda Timber Ltd has the following verified figures on 28 February 2024:\n\n"
        f"- Adjusted Bank Account balance in Ledger: {rand_fmt(adj_ledger)} (Debit)\n"
        f"- Balance per Bank Statement: {rand_fmt(stmt_bal)} (Credit)\n"
        f"- Outstanding cheques and EFTs: {rand_fmt(out_pay)}\n\n"
        f"Calculate the value of the Outstanding Deposit required to balance the Bank Reconciliation Statement."
    )
    correct = rand_fmt(out_dep)
    distractors = [
        rand_fmt(adj_ledger - stmt_bal - out_pay),
        rand_fmt(stmt_bal + out_pay),
        rand_fmt(out_dep + 5_000),
    ]
    sol = [
        f"BRS formula: Adjusted Ledger ({rand_fmt(adj_ledger)}) = Bank Statement ({rand_fmt(stmt_bal)}) + Outstanding Deposit - Outstanding Payments ({rand_fmt(out_pay)}).",
        f"Outstanding Deposit = {rand_fmt(adj_ledger)} - {rand_fmt(stmt_bal)} + {rand_fmt(out_pay)} = {correct}.",
    ]
    hints = [
        "Rearrange the BRS formula to solve for Outstanding Deposit.",
        f"Evaluate Deposit carefully and verify the Rand amount.",
        f"Outstanding Deposit = {correct}.",
    ]
    return make_bank_recon_question(
        "37_reconstructing_missing_outstanding_deposit",
        "Reconstructing Missing Outstanding Deposit",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(stmt_bal, out_dep, out_pay, adj_ledger),
        misconception_tags=["outstanding_deposit_reconstruction_error", "brs_balancing_figure"],
    )


def _b38_reconstruct_outstanding_payments(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stmt_bal = 60_000
    out_dep = 30_000
    adj_ledger = 55_000
    # adj_ledger = stmt_bal + out_dep - out_pay => out_pay = stmt_bal + out_dep - adj_ledger = 60 000 + 30 000 - 55 000 = 35 000
    out_pay = stmt_bal + out_dep - adj_ledger

    prompt = (
        f"The BRS of Pretoria Medical Supplies Ltd on 31 December 2024 has the following information:\n\n"
        f"- Balance per Bank Statement: {rand_fmt(stmt_bal)} (Credit)\n"
        f"- Outstanding deposit: {rand_fmt(out_dep)}\n"
        f"- Adjusted Bank Account balance: {rand_fmt(adj_ledger)} (Debit)\n\n"
        f"Determine the total of Outstanding Payments (cheques and EFTs) needed to reconcile the account."
    )
    correct = rand_fmt(out_pay)
    distractors = [
        rand_fmt(stmt_bal + out_dep + adj_ledger),
        rand_fmt(adj_ledger - stmt_bal),
        rand_fmt(out_pay + 5_000),
    ]
    sol = [
        f"BRS formula: Bank Statement ({rand_fmt(stmt_bal)}) + Outstanding Deposit ({rand_fmt(out_dep)}) - Outstanding Payments = Adjusted Ledger ({rand_fmt(adj_ledger)}).",
        f"Outstanding Payments = {rand_fmt(stmt_bal)} + {rand_fmt(out_dep)} - {rand_fmt(adj_ledger)} = {correct}.",
    ]
    hints = [
        "Outstanding Payments = Bank Statement + Deposit - Ledger Balance.",
        f"Evaluate {rand_fmt(stmt_bal)} + {rand_fmt(out_dep)} - {rand_fmt(adj_ledger)} carefully and verify the Rand amount.",
        "Make sure to subtract the ledger balance.",
    ]
    return make_bank_recon_question(
        "38_reconstructing_missing_outstanding_payments",
        "Reconstructing Missing Outstanding Payments",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(stmt_bal, out_dep, out_pay, adj_ledger),
        misconception_tags=["outstanding_payments_reconstruction_error", "brs_balancing_subtraction"],
    )


def _b39_reconstruct_provisional_totals(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    open_bal = 30_000
    final_crj = 85_000
    final_cpj = 60_000
    # Final adjusted bal = 30 000 + 85 000 - 60 000 = 55 000
    final_bal = open_bal + final_crj - final_cpj
    additional_crj = 15_000
    provisional_crj = final_crj - additional_crj  # 70 000

    prompt = (
        f"The final updated CRJ total of Bellville Ltd was {rand_fmt(final_crj)}. This included two bank statement adjustments "
        f"discovered during reconciliation: a direct deposit of R10 000 and interest earned of R5 000 (totaling {rand_fmt(additional_crj)}).\n\n"
        f"Calculate the provisional CRJ total before these bank statement entries were made."
    )
    correct = rand_fmt(provisional_crj)
    distractors = [
        rand_fmt(final_crj + additional_crj),
        rand_fmt(provisional_crj - 5_000),
        rand_fmt(final_crj),
    ]
    sol = [
        f"Provisional CRJ = Final CRJ ({rand_fmt(final_crj)}) - Adjustments ({rand_fmt(additional_crj)}).",
        f"Provisional CRJ = {rand_fmt(provisional_crj)}.",
    ]
    hints = [
        "Work backwards from the final CRJ total by subtracting the adjustments.",
        f"Evaluate {rand_fmt(final_crj)} - {rand_fmt(additional_crj)} carefully and verify the Rand amount.",
        "Subtract the additional direct deposit and interest.",
    ]
    return make_bank_recon_question(
        "39_reconstructing_provisional_crj_or_cpj_totals",
        "Reconstructing Provisional Cash Journal Totals",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(open_bal, final_crj, final_cpj, final_bal),
        misconception_tags=["provisional_crj_addition_error", "journal_reconstruction_backward"],
    )


def _b40_stale_cheque_creditor_liability(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    cheque_val = rng.randint(6, 18) * 1_000

    prompt = (
        f"When Cheque No. 614 for {rand_fmt(cheque_val)} issued to creditor BuildPro became stale and was written back "
        f"in the Cash Receipts Journal, does the company still legally owe this money to BuildPro?"
    )
    correct = f"Yes, the debt is not extinguished by a stale cheque; the liability to BuildPro remains until settled by replacement EFT or cheque"
    distractors = [
        f"No, writing back a stale cheque legally cancels the supplier's claim and converts the amount into profit",
        f"No, under the Companies Act debts older than 6 months are automatically written off",
        f"Yes, but only if BuildPro obtains a high court judgment within 14 days",
    ]
    sol = [
        f"A cheque is merely a payment instrument, not the underlying debt itself.",
        f"Although the bank will no longer honour the physical cheque after 6 months, the legal liability to the supplier remains.",
        f"Writing back the stale cheque restores the supplier's liability in the books until settled.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "A stale cheque does not wipe out a debt.",
        "The company must reissue a replacement payment to the supplier.",
        "The liability to the creditor remains until paid.",
    ]
    return make_bank_recon_question(
        "40_stale_cheque_investigation_and_creditor_liability",
        "Stale Cheque Legal and Accounting Liability",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, cheque_val, 20_000, 50_000 + cheque_val - 20_000),
        misconception_tags=["stale_cheque_debt_extinguishment_error", "creditor_liability_restoration"],
    )


def _b41_dishonoured_cheque_interest(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    debt = 20_000
    interest_rate = 12  # 12% p.a.
    months = 2
    interest_val = int(debt * (interest_rate / 100) * (months / 12))

    prompt = (
        f"Debtor S. Sithole's cheque of {rand_fmt(debt)} was dishonoured (R/D). The credit agreement permits the company "
        f"to charge {interest_rate}% p.a. overdue interest for the {months} months the account has been unpaid.\n\n"
        f"Calculate the interest to be debited to S. Sithole's account via the General Journal."
    )
    correct = rand_fmt(interest_val)
    distractors = [
        rand_fmt(int(debt * (interest_rate / 100))),
        rand_fmt(interest_val * 2),
        rand_fmt(interest_val + 200),
    ]
    sol = [
        f"Interest = Principal ({rand_fmt(debt)}) × Rate ({interest_rate}%) × Time ({months}/12).",
        f"Interest = {rand_fmt(debt)} × {interest_rate / 100:.2f} × ({months}/12) = {correct}.",
        f"General Journal Entry: Debit Debtors Control (S. Sithole) {correct}, Credit Interest on Overdue Debtors {correct}.",
    ]
    hints = [
        f"Calculate interest for {months} months at {interest_rate}% p.a.",
        f"Evaluate {rand_fmt(debt)} × 0,12 × ({months}/12) carefully and verify the Rand amount.",
        "Debit Debtors Control and Credit Interest Income.",
    ]
    return make_bank_recon_question(
        "41_dishonoured_cheque_legal_recourse_and_debtor_interest",
        "Interest Charged on Dishonoured Debtor Account",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(40_000, 10_000, 20_000, 30_000),
        misconception_tags=["overdue_interest_time_pro_rata_error", "debtors_interest_debit"],
    )


def _b42_overdraft_balance_sheet(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    overdraft_val = rng.randint(25, 75) * 1_000

    prompt = (
        f"On 28 February 2024, the adjusted Bank Account of Rustenburg Industrial Ltd had a Credit balance "
        f"of {rand_fmt(overdraft_val)} (overdraft).\n\n"
        f"How must this bank balance be presented on the Statement of Financial Position (Balance Sheet)?"
    )
    correct = f"Current Liabilities under Trade and Other Payables (or separate Bank Overdraft line) of {rand_fmt(overdraft_val)}"
    distractors = [
        f"Negative deduction from Cash and Cash Equivalents under Current Assets of ({rand_fmt(overdraft_val)})",
        f"Non-Current Liabilities under Long-Term Borrowings of {rand_fmt(overdraft_val)}",
        f"Deduction from Retained Income under Shareholders' Equity of {rand_fmt(overdraft_val)}",
    ]
    sol = [
        f"Under South African GAAP/IFRS standards, an overdrawn bank balance is a short-term external obligation.",
        f"It cannot be set off against positive petty cash or cash float to create a net negative asset.",
        f"It is disclosed under Current Liabilities (Note 9 Trade and Other Payables or separate Bank Overdraft line): {correct}.",
    ]
    hints = [
        "A bank overdraft is a Current Liability.",
        "It cannot be shown as a negative asset under Current Assets.",
        f"Disclosed under Current Liabilities for {rand_fmt(overdraft_val)}.",
    ]
    return make_bank_recon_question(
        "42_bank_overdraft_classification_on_balance_sheet",
        "Bank Overdraft Balance Sheet Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(-overdraft_val, 10_000, 20_000, -overdraft_val),
        misconception_tags=["bank_overdraft_negative_asset_error", "current_liability_classification"],
    )


def _b43_favourable_bank_balance_sheet(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    bank_val = rng.randint(40, 95) * 1_000

    prompt = (
        f"The adjusted Bank Account of Centurion Ltd reflects a Debit balance of {rand_fmt(bank_val)} on 30 June 2024.\n\n"
        f"Where is this balance presented on the Statement of Financial Position?"
    )
    correct = f"Current Assets under Cash and Cash Equivalents of {rand_fmt(bank_val)}"
    distractors = [
        f"Non-Current Assets under Financial Assets of {rand_fmt(bank_val)}",
        f"Current Liabilities under Trade and Other Payables of {rand_fmt(bank_val)}",
        f"Shareholders' Equity under Retained Income of {rand_fmt(bank_val)}",
    ]
    sol = [
        f"A debit balance on the Bank Account represents favourable liquid cash owned by the business.",
        f"It is reported under Current Assets in the Cash and Cash Equivalents line: {correct}.",
    ]
    hints = [
        "A debit balance in the Bank Account is a positive asset.",
        "It belongs under Current Assets in Cash and Cash Equivalents.",
        f"Amount: {rand_fmt(bank_val)}.",
    ]
    return make_bank_recon_question(
        "43_favourable_bank_balance_classification_on_balance_sheet",
        "Favourable Bank Balance Sheet Classification",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(bank_val, 20_000, 15_000, bank_val),
        misconception_tags=["cash_and_cash_equivalents_classification", "favourable_bank_asset"],
    )


def _b44_cash_flow_impact(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "Which of the following bank reconciliation items involves a genuine change in the actual cash position "
        "of the business as opposed to purely an internal bookkeeping record update?"
    )
    correct = "A bank charge service fee of R450 debited by the commercial bank"
    distractors = [
        "Correcting a transposition error where R5 400 was entered in the CPJ instead of R4 500",
        "An outstanding deposit of R25 000 made at the ATM on the last day of the month",
        "An unpresented cheque of R12 000 held by a creditor that has not yet been cashed",
    ]
    sol = [
        "Bank charges represent real money deducted from the bank account by the financial institution.",
        "Transposition corrections and timing differences (outstanding deposits/cheques) are administrative or timing alignment items.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Look for an item where actual money left the business bank account.",
        "Bank charges are real cash deductions made by the bank.",
        "Error corrections and outstanding cheques do not change the actual cash held by the bank.",
    ]
    return make_bank_recon_question(
        "44_net_cash_flow_impact_of_reconciling_items",
        "Net Cash Flow Impact of Reconciling Items",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 15_000, 55_000),
        misconception_tags=["cash_flow_vs_bookkeeping_adjustment", "bank_charges_cash_outflow"],
    )


def _b45_bank_confirmation_certificate(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "During the year-end statutory audit, why do external auditors obtain an independent Bank Confirmation Certificate "
        "directly from the commercial bank rather than relying solely on the bank statements provided by the company?"
    )
    correct = "To obtain independent, objective third-party verification of bank balances, overdraft facilities, guarantees, and contingent liabilities to prevent client alteration or fraud"
    distractors = [
        "To verify that the company has paid all corporate taxes owing to the South African Revenue Service",
        "To calculate the total dividends declared to ordinary shareholders during the financial year",
        "To approve the company's directors' remuneration and bonus incentives",
    ]
    sol = [
        "Auditing standards require direct external confirmation to prevent reliance on potentially manipulated internal documents.",
        "The Bank Confirmation Certificate confirms balances, loans, security ceded, and guarantees directly from the bank.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Auditors obtain confirmations directly from the bank to ensure independence.",
        "This prevents reliance on falsified client bank statements.",
        "It verifies bank balances, loans, and securities directly.",
    ]
    return make_bank_recon_question(
        "45_auditor_verification_of_bank_confirmation_certificate",
        "Auditor Verification via Bank Confirmation Certificate",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(60_000, 20_000, 15_000, 65_000),
        misconception_tags=["audit_evidence_independence", "bank_confirmation_certificate"],
    )


def _b46_comprehensive_brs_compilation(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    stmt_bal = 42_000
    dep_transit = 18_000
    cheque_1 = 9_000
    cheque_2 = 11_000
    tot_cheques = cheque_1 + cheque_2  # 20 000
    adj_ledger = stmt_bal + dep_transit - tot_cheques  # 40 000

    prompt = (
        f"On 28 February 2024, the Bank Statement of Drakensberg Traders showed a Credit balance of {rand_fmt(stmt_bal)}.\n"
        f"Outstanding items:\n"
        f"- Deposit in transit: {rand_fmt(dep_transit)}\n"
        f"- Cheque 401: {rand_fmt(cheque_1)}\n"
        f"- Cheque 408: {rand_fmt(cheque_2)}\n\n"
        f"Refer to the BRS schedule matrix diagram. What is the final balanced total of the Bank Reconciliation Statement?"
    )
    correct = f"{rand_fmt(stmt_bal + dep_transit)}"
    distractors = [
        f"{rand_fmt(adj_ledger)}",
        f"{rand_fmt(stmt_bal + tot_cheques)}",
        f"{rand_fmt(stmt_bal + dep_transit + 5_000)}",
    ]
    sol = [
        f"Credit side of BRS: Credit balance per Bank Statement ({rand_fmt(stmt_bal)}) + Outstanding Deposit ({rand_fmt(dep_transit)}) = {rand_fmt(stmt_bal + dep_transit)}.",
        f"Debit side of BRS: Outstanding Cheques ({rand_fmt(tot_cheques)}) + Adjusted Bank Balance ({rand_fmt(adj_ledger)}) = {rand_fmt(stmt_bal + dep_transit)}.",
        f"Both columns balance to {correct}.",
    ]
    hints = [
        "In a balanced BRS, total Debits must equal total Credits.",
        f"Evaluate Credit total = Bank Statement ({rand_fmt(stmt_bal)}) + Deposit ({rand_fmt(dep_transit)}) carefully and verify the Rand amount.",
        f"BRS column total = {rand_fmt(stmt_bal + dep_transit)}.",
    ]
    return make_bank_recon_question(
        "46_comprehensive_bank_reconciliation_schedule_compilation",
        "Comprehensive BRS Column Total Balancing",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(stmt_bal, dep_transit, tot_cheques, adj_ledger),
        misconception_tags=["brs_column_balancing_error", "debit_credit_equality_in_brs"],
    )


def _b47_multi_error_diagnostic(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "A bookkeeper made three simultaneous errors:\n"
        "1. Omitted bank service fees of R500 from the CPJ.\n"
        "2. Entered a direct deposit of R6 000 in the CPJ instead of the CRJ.\n"
        "3. Listed an outstanding deposit of R10 000 in the Debit column of the BRS instead of the Credit column.\n\n"
        "Which of these errors will cause the Bank Reconciliation Statement to fail to balance?"
    )
    correct = "Error 3 only (listing the outstanding deposit in the wrong column of the BRS)"
    distractors = [
        "All three errors will prevent the BRS from balancing",
        "Errors 1 and 2 only, because they affect the cash journals",
        "None of the errors will prevent the BRS from balancing",
    ]
    sol = [
        f"Errors 1 and 2 occur in the cash books: they affect the General Ledger bank balance, but once the ledger balance is entered in the BRS, the BRS will mathematically balance if prepared correctly.",
        f"Error 3 places an item on the incorrect side of the BRS itself, which creates an irreconcilable discrepancy of R20 000 on the BRS.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Journal errors affect the ledger balance, but do not prevent the BRS from balancing against the calculated ledger balance.",
        "An error in the BRS columns directly causes the BRS to fail to balance.",
        "Identify which error appears directly in the Bank Reconciliation Statement columns rather than the journals.",
    ]
    return make_bank_recon_question(
        "47_bank_reconciliation_multi_error_diagnostic",
        "Multi-Error Diagnostic in Bank Reconciliation",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(50_000, 20_000, 15_000, 55_000),
        misconception_tags=["brs_balancing_failure_cause", "journal_vs_brs_error_impact"],
    )


def _b48_unauthorized_debit_order_fraud(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    fraud_val = rng.randint(8, 25) * 1_000

    prompt = (
        f"The February bank statement shows an unauthorized debit order of {rand_fmt(fraud_val)} in favour of 'Quick Cash Loans'. "
        f"Management confirms this was an unauthorized fraudulent debit.\n\n"
        f"What is the correct immediate accounting and banking action?"
    )
    correct = f"Notify the bank within 40 days to dispute and reverse the unauthorized debit; enter in BRS as an incorrect bank debit of {rand_fmt(fraud_val)} (Credit BRS)"
    distractors = [
        f"Record the payment in the CPJ as a permanent loss of {rand_fmt(fraud_val)} with no bank dispute",
        f"Record the payment in the CRJ as an unexpected receipt of {rand_fmt(fraud_val)}",
        f"Wait until the year-end audit before notifying the bank",
    ]
    sol = [
        f"Under South African Payments Association rules (PASA), unauthorized debit orders can be disputed and immediately reversed within 40 days.",
        f"Because it is an unauthorized bank debit, the business does not accept it as an expense: it is credited in the BRS as an incorrect bank debit until reversed.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Fraudulent debit orders must be disputed with the bank immediately.",
        "Do not record as a legitimate business expense in the CPJ.",
        f"Credit in the BRS as an incorrect bank debit for {rand_fmt(fraud_val)}.",
    ]
    return make_bank_recon_question(
        "48_forensic_investigation_unauthorized_debit_orders",
        "Unauthorized Fraudulent Debit Order Forensic Action",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="matrix",
        matrix_vals=(50_000, fraud_val, 15_000, 50_000 + fraud_val - 15_000),
        misconception_tags=["fraudulent_debit_order_expense_error", "debit_order_dispute_protocol"],
    )


def _b49_year_end_audit_verification(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    prompt = (
        "At financial year-end (28 February 2024), external auditors inspect the Bank Reconciliation Statement. "
        "Which audit procedure provides substantive evidence that outstanding cheques listed on 28 February 2024 "
        "were genuine and not fictitious entries created to artificially lower the bank balance?"
    )
    correct = "Tracing the outstanding cheques to the subsequent March 2024 bank statement to confirm they actually cleared through the banking system"
    distractors = [
        "Checking that the cheques were written in blue ink by the cashier",
        "Recalculating the arithmetic sum of the Cash Receipts Journal for February",
        "Asking the company receptionist to confirm that suppliers received their letters",
    ]
    sol = [
        f"Subsequent clearance auditing is the standard audit verification test for outstanding reconciling items.",
        f"Checking that unpresented cheques actually cleared in March proves they were genuine transactions delivered to creditors before year-end.",
        f"Correct Answer: {correct}.",
    ]
    hints = [
        "Auditors inspect the next month's bank statement.",
        "If a cheque clears in March, it proves it was genuine in February.",
        "This is subsequent clearance verification.",
    ]
    return make_bank_recon_question(
        "49_annual_financial_year_end_bank_reconciliation_audit",
        "Subsequent Clearance Audit Procedure for BRS",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(60_000, 30_000, 20_000, 70_000),
        misconception_tags=["subsequent_clearance_audit_test", "fictitious_cheque_detection"],
    )


def _b50_master_comprehensive_case(seed: int) -> Dict[str, Any]:
    rng = random.Random(seed)
    draft_bank = 35_000  # Debit
    direct_deposit = 12_000  # CRJ
    interest_earned = 3_000   # CRJ
    bank_charges = 2_000      # CPJ
    stop_order = 8_000        # CPJ

    updated_crj = direct_deposit + interest_earned  # 15 000
    updated_cpj = bank_charges + stop_order          # 10 000
    adj_bank = draft_bank + updated_crj - updated_cpj  # 40 000

    prompt = (
        f"Master Case Study: Bank Reconciliation of Rustenburg Mining Equipment Ltd on 28 February 2024.\n\n"
        f"Draft Bank Account Balance before adjustments: {rand_fmt(draft_bank)} (Debit).\n\n"
        f"Adjustments from Bank Statement:\n"
        f"1. Electronic direct deposit from debtor J. Nel: {rand_fmt(direct_deposit)}\n"
        f"2. Credit interest on current account: {rand_fmt(interest_earned)}\n"
        f"3. Bank service fees and levies: {rand_fmt(bank_charges)}\n"
        f"4. Monthly insurance stop order: {rand_fmt(stop_order)}\n\n"
        f"Refer to the bank reconciliation flow diagram. Calculate the final adjusted balance of the Bank Account "
        f"in the General Ledger on 28 February 2024."
    )
    correct = rand_fmt(adj_bank)
    distractors = [
        rand_fmt(draft_bank + updated_cpj - updated_crj),
        rand_fmt(draft_bank + updated_crj),
        rand_fmt(adj_bank + 5_000),
    ]
    sol = [
        f"1. Total additions to CRJ = Direct deposit ({rand_fmt(direct_deposit)}) + Interest earned ({rand_fmt(interest_earned)}) = +{rand_fmt(updated_crj)}.",
        f"2. Total additions to CPJ = Bank charges ({rand_fmt(bank_charges)}) + Stop order ({rand_fmt(stop_order)}) = +{rand_fmt(updated_cpj)}.",
        f"3. Adjusted Bank Balance = Draft Balance ({rand_fmt(draft_bank)}) + CRJ ({rand_fmt(updated_crj)}) - CPJ ({rand_fmt(updated_cpj)}) = {correct}.",
    ]
    hints = [
        f"CRJ receipts: {rand_fmt(direct_deposit)} + {rand_fmt(interest_earned)} = +{rand_fmt(updated_crj)}.",
        f"CPJ payments: {rand_fmt(bank_charges)} + {rand_fmt(stop_order)} = +{rand_fmt(updated_cpj)}.",
        f"Adjusted Bank = {rand_fmt(draft_bank)} + {rand_fmt(updated_crj)} - {rand_fmt(updated_cpj)} = {correct}.",
    ]
    return make_bank_recon_question(
        "50_master_comprehensive_bank_reconciliation_case_study",
        "Master Comprehensive Bank Reconciliation Synthesis",
        prompt,
        correct,
        distractors,
        sol,
        hints,
        seed,
        diagram_type="flow",
        flow_vals=(draft_bank, updated_crj, updated_cpj, adj_bank),
        misconception_tags=["master_bank_recon_synthesis", "adjusted_bank_balance_multi_step"],
    )


BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_bank_reconciliation_statement_reconciliation_to_ledger": _b26_brs_reconciliation_to_ledger,
    "27_bank_reconciliation_statement_overdraft_reconciliation": _b27_brs_overdraft_reconciliation,
    "28_post_dated_cheque_issued_handling": _b28_post_dated_cheque_issued,
    "29_post_dated_cheque_received_handling": _b29_post_dated_cheque_received,
    "30_lost_cheque_replacement_entry": _b30_lost_cheque_replacement,
    "31_teeming_and_lading_fraud_detection": _b31_teeming_and_lading_fraud,
    "32_delayed_deposit_investigation_and_safeguarding": _b32_delayed_deposit_investigation,
    "33_internal_controls_separation_of_cash_duties": _b33_separation_of_cash_duties,
    "34_internal_controls_dual_authorization_of_efts": _b34_dual_authorization_efts,
    "35_reconstructing_missing_bank_statement_balance": _b35_reconstruct_bank_statement_balance,
    "36_reconstructing_missing_adjusted_bank_account_balance": _b36_reconstruct_adjusted_ledger_balance,
    "37_reconstructing_missing_outstanding_deposit": _b37_reconstruct_outstanding_deposit,
    "38_reconstructing_missing_outstanding_payments": _b38_reconstruct_outstanding_payments,
    "39_reconstructing_provisional_crj_or_cpj_totals": _b39_reconstruct_provisional_totals,
    "40_stale_cheque_investigation_and_creditor_liability": _b40_stale_cheque_creditor_liability,
    "41_dishonoured_cheque_legal_recourse_and_debtor_interest": _b41_dishonoured_cheque_interest,
    "42_bank_overdraft_classification_on_balance_sheet": _b42_overdraft_balance_sheet,
    "43_favourable_bank_balance_classification_on_balance_sheet": _b43_favourable_bank_balance_sheet,
    "44_net_cash_flow_impact_of_reconciling_items": _b44_cash_flow_impact,
    "45_auditor_verification_of_bank_confirmation_certificate": _b45_bank_confirmation_certificate,
    "46_comprehensive_bank_reconciliation_schedule_compilation": _b46_comprehensive_brs_compilation,
    "47_bank_reconciliation_multi_error_diagnostic": _b47_multi_error_diagnostic,
    "48_forensic_investigation_unauthorized_debit_orders": _b48_unauthorized_debit_order_fraud,
    "49_annual_financial_year_end_bank_reconciliation_audit": _b49_year_end_audit_verification,
    "50_master_comprehensive_bank_reconciliation_case_study": _b50_master_comprehensive_case,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

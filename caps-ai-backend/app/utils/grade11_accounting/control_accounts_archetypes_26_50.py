"""Grade 11 Accounting: Control Accounts — Archetypes 26 to 50.

Covers:
- Creditors Control Account Reconstruction & Subsidiary Ledger Balancing Continued (26–30)
- Complex Adjustments, Contra Entries & Transposition Errors (31–40)
- Diagnostic Error Matrix, Internal Control & Master Reconciliation Cases (41–50)

Strictly grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. Control accounts.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.control_accounts_common import (
    BUSINESS_NAMES,
    MONTHS_SEQUENCE,
    build_contra_entry_transfer_svg,
    build_control_account_flowchart_svg,
    build_error_correction_impact_matrix_svg,
    build_t_account_control_reconstruction_svg,
    finish,
    make_hints,
    pct_fmt,
    pick,
    rand_fmt,
)


# =====================================================================
# 26–30: CREDITORS CONTROL & SUBSIDIARY LEDGER BALANCING CONTINUED
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Correcting errors affecting only the Creditors Control account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    caj_undercast = r.randint(15, 45) * 100

    q_text = (
        f"During the reconciliation of **{biz}**'s Creditors Control Account, it is found that the **Creditors Allowances Journal (CAJ)** "
        f"column total was **undercast** (under-added) by **{rand_fmt(caj_undercast)}**. "
        f"What entry is required to rectify this error?"
    )

    options = [
        f"Debit the Creditors Control Account (reducing the liability) by {rand_fmt(caj_undercast)}; the Creditors List is NOT affected.",
        f"Credit the Creditors Control Account by {rand_fmt(caj_undercast)} and add {rand_fmt(caj_undercast)} to the Creditors List.",
        f"Deduct {rand_fmt(caj_undercast)} from the Creditors List only; the Creditors Control Account is unaffected.",
        f"Debit Trading Stock and Credit Creditors Control by {rand_fmt(caj_undercast)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Undercast CAJ Total ({biz})**\n\n"
        f"- **Why Creditors List is unaffected**: Individual debit notes were posted daily from the CAJ lines to supplier personal accounts in full.\n"
        f"- **Impact on Creditors Control**:\n"
        f"  * The CAJ total is posted to the **Debit side** of Creditors Control (reducing liabilities).\n"
        f"  * Because the total was undercast by `{rand_fmt(caj_undercast)}`, too little was debited (leaving the liability overstated).\n"
        f"- **Correction**:\n"
        f"  * **Debit Creditors Control** with `{rand_fmt(caj_undercast)}` (reducing the liability to its true figure)."
    )

    hints = make_hints(
        "Does a journal column addition error affect the individual supplier accounts? Which side of Creditors Control receives the CAJ total?",
        "CAJ total is debited to Creditors Control. Since it was under-added, Debit Creditors Control with the shortfall. The List is unaffected.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=1)
    return finish("26_correcting_errors_affecting_only_creditors_control", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Correcting errors affecting only the Creditors Ledger List."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amt = r.randint(18, 42) * 100
    double_amt = amt * 2

    q_text = (
        f"A credit purchase invoice of **{rand_fmt(amt)}** from supplier Vhembe Traders was accurately recorded in the Creditors Journal (CJ) of **{biz}**, "
        f"but when posting to Vhembe Traders' personal account in the Creditors Ledger, the clerk posted it to the **DEBIT side** instead of the Credit side. "
        f"How must this error be corrected?"
    )

    options = [
        f"Credit Vhembe Traders' personal account (and increase the Creditors List total) by {rand_fmt(double_amt)}; no entry is required in the Creditors Control Account.",
        f"Credit both the Creditors Control Account and the Creditors List by {rand_fmt(amt)}.",
        f"Debit Vhembe Traders' personal account by {rand_fmt(double_amt)}.",
        f"Debit the Creditors Control Account by {rand_fmt(double_amt)} to match the List.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Wrong-Side Posting in Creditors Ledger ({biz})**\n\n"
        f"- **Why Creditors Control is unaffected**: The invoice was accurately entered in the CJ, so the monthly CJ total posted to Creditors Control is already correct.\n"
        f"- **Impact on Supplier Personal Account (Creditors List)**:\n"
        f"  * Should have been **Credited** (`+{rand_fmt(amt)}` liability).\n"
        f"  * Was erroneously **Debited** (`-{rand_fmt(amt)}`).\n"
        f"  * Total distortion = `2 × {rand_fmt(amt)} = {rand_fmt(double_amt)}`.\n"
        f"- **Correction**:\n"
        f"  * **Credit Vhembe Traders' account** (increasing the **Creditors List**) by **{rand_fmt(double_amt)}**."
    )

    hints = make_hints(
        "Posting to the wrong side of a personal account creates a double error. Is the Control Account affected if the CJ entry was right?",
        f"No, the Control Account is fine. Credit the supplier's account on the Creditors List by double the amount ({rand_fmt(double_amt)}).",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("27_correcting_errors_affecting_only_creditors_ledger_list", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Correcting errors affecting BOTH Creditors Control and Creditors List."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ret_amt = r.randint(14, 38) * 100
    double_amt = ret_amt * 2

    q_text = (
        f"Damaged goods returned to supplier Karoo Wholesalers worth **{rand_fmt(ret_amt)}** (debit note issued) were mistakenly recorded "
        f"in the **Creditors Journal (CJ)** as a credit purchase instead of in the **Creditors Allowances Journal (CAJ)** by **{biz}**. "
        f"How must this error be rectified?"
    )

    options = [
        f"Debit (decrease) BOTH the Creditors Control Account and Karoo Wholesalers' account on the Creditors List by {rand_fmt(double_amt)}.",
        f"Debit only the Creditors Control Account by {rand_fmt(ret_amt)}; the Creditors List is unaffected.",
        f"Credit both the Creditors Control Account and the Creditors List by {rand_fmt(double_amt)}.",
        f"Debit only Karoo Wholesalers' account on the Creditors List by {rand_fmt(ret_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Allowance Entered in CJ Instead of CAJ ({biz})**\n\n"
        f"- **Diagnostic Analysis**:\n"
        f"  * Because the entry was made in the wrong journal (CJ instead of CAJ), **BOTH** the monthly total (Creditors Control) and the individual posting (Creditors List) were **Credited** (`+{rand_fmt(ret_amt)}`) instead of **Debited** (`-{rand_fmt(ret_amt)}`).\n"
        f"- **Double Reversal Required**:\n"
        f"  * First `{rand_fmt(ret_amt)}` cancels the incorrect credit purchase.\n"
        f"  * Second `{rand_fmt(ret_amt)}` records the true debit return/allowance.\n"
        f"- **Action**: **Debit (reduce) BOTH Creditors Control and the Creditors List by `{rand_fmt(double_amt)}`**."
    )

    hints = make_hints(
        "Entering a return in the CJ instead of the CAJ affects both the monthly total and the daily posting, and puts them on the wrong side!",
        f"Both Creditors Control and the Creditors List were credited instead of debited. Debit both by double the amount ({rand_fmt(double_amt)}).",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=3)
    return finish("28_correcting_errors_affecting_both_creditors_control_and_list", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Handling minor debit balances in Creditors Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    dr_bal = r.randint(900, 3200)

    q_text = (
        f"In the Creditors Ledger of **{biz}**, supplier Zululand Mills shows a temporary **DEBIT balance of {rand_fmt(dr_bal)}** at month-end. "
        f"What transaction sequence typically causes a supplier's account in the Creditors Ledger to carry a debit balance?"
    )

    options = [
        "The business paid its supplier account in full and subsequently returned defective merchandise or claimed a price allowance (CAJ), or overpaid the supplier.",
        "The business purchased additional trading stock on credit from the supplier during the final week of the month.",
        "The supplier charged overdue interest on an unpaid invoice.",
        "The business received a trade discount on a bulk credit purchase.",
    ]
    ans_idx = 0

    worked = (
        f"**Causes of Debit Balances in Creditors Ledger ({biz})**\n\n"
        f"- Normal supplier balances in the Creditors Ledger are **Credit balances** ({biz} owes the supplier).\n"
        f"- A temporary **Debit balance (`{rand_fmt(dr_bal)}`)** means the supplier now owes money or credit back to {biz} because:\n"
        f"  1. **Returns After Settlement**: {biz} settled the supplier's statement in full (CPJ) and later returned damaged goods (debited via CAJ).\n"
        f"  2. **Overpayment**: {biz} accidentally paid an invoice twice or overpaid the statement."
    )

    hints = make_hints(
        "Why would a supplier owe money back to the business?",
        "Returning goods after paying the account in full, or overpaying a supplier, results in a temporary Debit balance.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Creditors")
    return finish("29_handling_minor_debit_balances_in_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Financial statement disclosure of Creditors with debit balances."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    tot_cr_creditors = r.randint(65, 110) * 1000
    dr_creditor = r.randint(2, 5) * 1000
    net_ctrl = tot_cr_creditors - dr_creditor

    q_text = (
        f"At financial year-end, the Creditors List of **{biz}** shows suppliers with credit balances totaling **{rand_fmt(tot_cr_creditors)}** "
        f"and one supplier with a debit balance of **{rand_fmt(dr_creditor)}** (net Creditors Control balance = **{rand_fmt(net_ctrl)}**). "
        f"How must these figures be disclosed in the notes to the Statement of Financial Position (Balance Sheet)?"
    )

    options = [
        f"Disclose {rand_fmt(tot_cr_creditors)} under Trade Creditors in Note 8 (Trade and other payables), and disclose {rand_fmt(dr_creditor)} under 'Creditors with debit balances' in Note 5 (Trade and other receivables).",
        f"Disclose only the net balance of {rand_fmt(net_ctrl)} in Note 8 (Trade and other payables).",
        f"Write off the {rand_fmt(dr_creditor)} debit balance as an operating expense in the Income Statement.",
        f"Add {rand_fmt(dr_creditor)} to Inventories in Note 4.",
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Disclosure of Creditors with Debit Balances ({biz})**\n\n"
        f"- **GAAP No-Offsetting Principle**: Current Assets (receivables from suppliers) cannot be netted off against Current Liabilities (payables to suppliers).\n"
        f"- **Grossing-Up Disclosure**:\n"
        f"  1. **Note 8: Trade and Other Payables (Current Liability)**:\n"
        f"     * Trade Creditors = `{rand_fmt(net_ctrl)} + {rand_fmt(dr_creditor)} = {rand_fmt(tot_cr_creditors)}` (the gross credit liabilities).\n"
        f"  2. **Note 5: Trade and Other Receivables (Current Asset)**:\n"
        f"     * Include a line item: **Creditors with debit balances: `{rand_fmt(dr_creditor)}`**."
    )

    hints = make_hints(
        "A supplier with a debit balance owes value back to the business (an Asset). Where are short-term receivables disclosed?",
        "Gross credit balances go to Note 8 (Trade and other payables), while creditors with debit balances go to Note 5 (Trade and other receivables).",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Creditors", balance_amt=net_ctrl)
    return finish("30_financial_statement_disclosure_of_creditors_debit_balances", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: COMPLEX ADJUSTMENTS, CONTRA ENTRIES & TRANSPOSITION ERRORS
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Contra entry / Transfer between Debtors Ledger and Creditors Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    party = r.choice(["B. Cele Traders", "M. Sithole Supplies", "N. Patel Enterprises"])
    debtor_bal = r.randint(15, 35) * 100
    creditor_bal = debtor_bal + r.randint(20, 50) * 100

    q_text = (
        f"**{party}** is both a credit customer (in the Debtors Ledger with a debit balance of **{rand_fmt(debtor_bal)}**) "
        f"and a credit supplier (in the Creditors Ledger with a credit balance of **{rand_fmt(creditor_bal)}**) of **{biz}**. "
        f"Management agrees to settle the smaller balance by **contra set-off transfer**. "
        f"What is the effect of this contra transfer on the respective balances?"
    )

    options = [
        f"Both Debtors Control (and {party} in DL) and Creditors Control (and {party} in CL) decrease by {rand_fmt(debtor_bal)}, leaving a net credit balance of {rand_fmt(creditor_bal - debtor_bal)} owed to {party} in the Creditors Ledger.",
        f"Both Debtors Control (and {party} in DL) and Creditors Control (and {party} in CL) increase by {rand_fmt(debtor_bal)}, leaving a larger gross balance on both ledgers.",
        f"Debtors Control decreases by {rand_fmt(debtor_bal)} while Creditors Control increases by {rand_fmt(debtor_bal)}, doubling the net liability owed to {party}.",
        f"The Bank Account is credited with {rand_fmt(debtor_bal)} in the Cash Payments Journal while neither control account is adjusted.",
    ]
    ans_idx = 0

    worked = (
        f"**Contra Set-Off Between Debtors and Creditors Ledgers ({biz})**\n\n"
        f"- **Situation**: {party} owes {biz} `{rand_fmt(debtor_bal)}` (Asset), while {biz} owes {party} `{rand_fmt(creditor_bal)}` (Liability).\n"
        f"- Instead of exchanging cheques back and forth, the smaller debt (`{rand_fmt(debtor_bal)}`) is offset against the larger liability.\n"
        f"- **Accounting Effect**:\n"
        f"  * **Debtors Control & {party} (DL)** are **Credited** with `{rand_fmt(debtor_bal)}` (reducing the debtor balance to R0).\n"
        f"  * **Creditors Control & {party} (CL)** are **Debited** with `{rand_fmt(debtor_bal)}` (reducing the creditor liability to `{rand_fmt(creditor_bal - debtor_bal)}`)."
    )

    hints = make_hints(
        "If someone owes you R2 000 and you owe them R5 000, what happens when you offset the R2 000?",
        "Both your receivable (Debtors Control) and your payable (Creditors Control) decrease by R2 000.",
        worked,
    )

    d_spec = build_contra_entry_transfer_svg(r, entity_name=party, contra_amt=debtor_bal)
    return finish("31_contra_entry_transfer_between_debtors_and_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Journal entry for ledger contra offset."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    party = r.choice(["G. Mabaso Stores", "H. Botha Distributors", "R. Naidoo Wholesalers"])
    contra_amt = r.randint(18, 48) * 100

    q_text = (
        f"To transfer a debit balance of **{rand_fmt(contra_amt)}** from **{party}**'s account in the Debtors Ledger "
        f"to their account in the Creditors Ledger of **{biz}**, what is the exact **General Journal (GJ)** entry?"
    )

    options = [
        f"Debit Creditors Control (and {party} in Creditors Ledger) {rand_fmt(contra_amt)}; Credit Debtors Control (and {party} in Debtors Ledger) {rand_fmt(contra_amt)}.",
        f"Debit Debtors Control (and {party} in Debtors Ledger) {rand_fmt(contra_amt)}; Credit Creditors Control (and {party} in Creditors Ledger) {rand_fmt(contra_amt)}.",
        f"Debit Bank {rand_fmt(contra_amt)}; Credit Debtors Control {rand_fmt(contra_amt)}.",
        f"Debit Bad Debts {rand_fmt(contra_amt)}; Credit Creditors Control {rand_fmt(contra_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**General Journal Entry for Contra Offset ({biz})**\n\n"
        f"- **Goal**: Cancel the debtor's debit balance (`{rand_fmt(contra_amt)}`) and reduce the creditor's credit balance by the same amount.\n"
        f"- **To reduce a Debit balance in Debtors Control/Ledger**: We must **CREDIT Debtors Control** (`{rand_fmt(contra_amt)}`).\n"
        f"- **To reduce a Credit balance in Creditors Control/Ledger**: We must **DEBIT Creditors Control** (`{rand_fmt(contra_amt)}`).\n"
        f"- **Complete GJ Entry**:\n"
        f"  * **Debit**: `Creditors Control / {party} (CL)` — `{rand_fmt(contra_amt)}`\n"
        f"  * **Credit**: `Debtors Control / {party} (DL)` — `{rand_fmt(contra_amt)}`"
    )

    hints = make_hints(
        "How do you reduce a Liability (Creditors Control) and how do you reduce an Asset (Debtors Control)?",
        "Debit Creditors Control to reduce the liability; Credit Debtors Control to reduce the asset.",
        worked,
    )

    d_spec = build_contra_entry_transfer_svg(r, entity_name=party, contra_amt=contra_amt)
    return finish("32_journal_entry_for_ledger_contra_offset", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Dishonoured cheques (RD) and discount reversal in Debtors Control."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["S. Khumalo", "T. Van Zyl", "P. Moodley"])
    chq_amt = r.randint(25, 60) * 100
    disc_amt = r.choice([150, 250, 300, 400])
    tot_restored = chq_amt + disc_amt

    q_text = (
        f"A cheque for **{rand_fmt(chq_amt)}** received from debtor **{debtor}** (who had been granted **{rand_fmt(disc_amt)}** settlement discount) "
        f"is returned by the bank marked **'Refer to Drawer' (R/D)**. "
        f"How does this dishonoured cheque affect the **Debtors Control Account** and **{debtor}**'s account in the Debtors Ledger of **{biz}**?"
    )

    options = [
        f"Both Debtors Control and {debtor}'s personal account are DEBITED with a total of {rand_fmt(tot_restored)} ({rand_fmt(chq_amt)} via CPJ and {rand_fmt(disc_amt)} via GJ).",
        f"Both Debtors Control and {debtor}'s personal account are CREDITED with {rand_fmt(tot_restored)}.",
        f"Only the Debtors Control Account is debited with {rand_fmt(chq_amt)}; the discount is not reversed.",
        f"Only {debtor}'s personal account on the Debtors List is debited with {rand_fmt(tot_restored)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Dishonoured Cheque & Discount Reversal in Debtors Control ({biz})**\n\n"
        f"- **Step 1: Dishonoured Cheque (`{rand_fmt(chq_amt)}`)**:\n"
        f"  * Recorded in the **CPJ** (Bank and Debtors Control).\n"
        f"  * Posted to the **Debit side** of Debtors Control and {debtor}'s personal account.\n"
        f"- **Step 2: Cancellation of Forfeited Discount (`{rand_fmt(disc_amt)}`)**:\n"
        f"  * Recorded in the **General Journal (GJ)**: Debit Debtors Control / {debtor}, Credit Discount Allowed.\n"
        f"- **Total Effect**: Both the Debtors Control Account and the Debtors List increase (Debit) by `{rand_fmt(chq_amt)} + {rand_fmt(disc_amt)} = {rand_fmt(tot_restored)}`."
    )

    hints = make_hints(
        "When a debtor's cheque bounces, does their debt increase or decrease? What happens to the discount they were given?",
        f"Both the bounced cheque ({rand_fmt(chq_amt)} in CPJ) and the cancelled discount ({rand_fmt(disc_amt)} in GJ) are debited to Debtors Control and the debtor's personal account.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, "DEBTORS CONTROL ACCOUNT [B4]", True)
    return finish("33_dishonoured_cheques_rd_and_discount_reversal_in_debtors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Interest charged on overdue debtor accounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["V. Dube", "A. Jacobs", "L. Mokoena"])
    overdue_bal = r.choice([12000, 18000, 24000])
    rate = r.choice([10, 12, 15])
    months = r.choice([2, 3, 4])
    int_amt = int(round(overdue_bal * (rate / 100) * (months / 12)))

    q_text = (
        f"Debtor **{debtor}**'s account of **{rand_fmt(overdue_bal)}** with **{biz}** is **{months} months** overdue. "
        f"Management charges interest at **{rate}% per annum** for the {months} months. "
        f"What is the interest amount and the required General Journal entry?"
    )

    options = [
        f"Interest = {rand_fmt(int_amt)}; Debit Debtors Control (and {debtor} in DL) {rand_fmt(int_amt)}, Credit Interest on Overdue Debtors (Income) {rand_fmt(int_amt)}.",
        f"Interest = {rand_fmt(int_amt)}; Debit Interest Expense {rand_fmt(int_amt)}, Credit Debtors Control {rand_fmt(int_amt)}.",
        f"Interest = {rand_fmt(int(overdue_bal * rate / 100))}; Debit Bank, Credit Interest Income.",
        f"Interest = {rand_fmt(int_amt)}; Debit Creditors Control, Credit Debtors Control.",
    ]
    ans_idx = 0

    worked = (
        f"**Interest Charged on Overdue Debtor Account ({biz})**\n\n"
        f"- **Interest Formula**: `$I = P \\times r \\times \\frac{{m}}{{12}}$`\n"
        f"  * `$I = {rand_fmt(overdue_bal)} \\times \\frac{{{rate}}}{{100}} \\times \\frac{{{months}}}{{12}} = {rand_fmt(int_amt)}$`\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: `Debtors Control` (and `{debtor}` in Debtors Ledger) — `{rand_fmt(int_amt)}` (increases asset receivable).\n"
        f"  * **Credit**: `Interest on Overdue Debtors / Interest Income` — `{rand_fmt(int_amt)}` (increases operating/finance income)."
    )

    hints = make_hints(
        f"Calculate pro-rata interest for {months}/12 of a year, then determine whether charging a customer interest increases or decreases their debt.",
        f"Evaluate Interest = {rand_fmt(overdue_bal)} x {rate}% x ({months}/12) carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, "DEBTORS CONTROL ACCOUNT [B4]", True)
    return finish("34_interest_charged_on_overdue_debtor_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Interest charged by creditors on overdue accounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    creditor = r.choice(["Highveld Wholesalers", "Tugela Supplies", "Apex Distributors"])
    int_amt = r.randint(450, 1650)

    q_text = (
        f"Supplier **{creditor}** charged **{biz}** interest of **{rand_fmt(int_amt)}** on an overdue trade account. "
        f"How is this transaction recorded in the General Journal and posted to the ledgers?"
    )

    options = [
        f"Debit Interest on Overdue Creditors (Expense) {rand_fmt(int_amt)}; Credit Creditors Control (and {creditor} in Creditors Ledger) {rand_fmt(int_amt)}.",
        f"Debit Creditors Control {rand_fmt(int_amt)}; Credit Interest Income {rand_fmt(int_amt)}.",
        f"Debit Bank Charges {rand_fmt(int_amt)} in the CPJ; Credit Bank {rand_fmt(int_amt)}.",
        f"Debit Trading Stock {rand_fmt(int_amt)}; Credit Creditors Control {rand_fmt(int_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Interest Charged by Creditor on Overdue Account ({biz})**\n\n"
        f"- **Accounting Nature**: Interest levied by a supplier is a **Finance Cost (Expense)** that increases the liability owed to the supplier.\n"
        f"- **General Journal (GJ) Entry**:\n"
        f"  * **Debit**: `Interest on Overdue Creditors / Interest Expense` — `{rand_fmt(int_amt)}` (Expense reduces Owner's Equity).\n"
        f"  * **Credit**: `Creditors Control` (and `{creditor}` in the Creditors Ledger) — `{rand_fmt(int_amt)}` (Liability increases on Credit)."
    )

    hints = make_hints(
        "When a supplier charges interest on an unpaid bill, does the business owe the supplier more or less?",
        "The business owes more! Credit Creditors Control (and the supplier's account) and Debit Interest Expense in the General Journal.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, "CREDITORS CONTROL ACCOUNT [B8]", False)
    return finish("35_interest_charged_by_creditors_on_overdue_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Bad debts written off in control and subsidiary ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    debtor = r.choice(["K. Molefe", "D. Swart", "N. Sithole"])
    total_debt = r.choice([4000, 6000, 8000, 10000])
    cents_in_rand = r.choice([25, 30, 40])  # e.g. 30 cents in the rand received
    cash_rec = int(round(total_debt * (cents_in_rand / 100)))
    bad_debt = total_debt - cash_rec

    q_text = (
        f"Debtor **{debtor}**, who owed **{biz}** a total of **{rand_fmt(total_debt)}**, is declared insolvent. "
        f"His estate pays a final liquidation dividend of **{cents_in_rand} cents in the rand** (recorded in the CRJ), and the remaining balance must be written off as irrecoverable. "
        f"What amount is written off in the **General Journal**, and how does it affect the Debtors Control Account?"
    )

    options = [
        f"Write off {rand_fmt(bad_debt)} in the GJ: Debit Bad Debts {rand_fmt(bad_debt)}, Credit Debtors Control (and {debtor} in DL) {rand_fmt(bad_debt)}.",
        f"Write off the full {rand_fmt(total_debt)} in the GJ and ignore the liquidation dividend.",
        f"Write off {rand_fmt(cash_rec)} in the GJ by debiting Debtors Control and crediting Bad Debts.",
        f"Record {rand_fmt(bad_debt)} in the CPJ as a cash refund to the insolvent estate.",
    ]
    ans_idx = 0

    worked = (
        f"**Insolvency & Bad Debts Write-Off ({biz})**\n\n"
        f"- **Total Original Debt**: `{rand_fmt(total_debt)}`\n"
        f"- **Step 1: Liquidation Dividend Received (CRJ)**:\n"
        f"  * `{cents_in_rand}% of {rand_fmt(total_debt)} = {rand_fmt(cash_rec)}` (Debit Bank, Credit Debtors Control / {debtor}).\n"
        f"- **Step 2: Remaining Irrecoverable Balance Written Off (GJ)**:\n"
        f"  * `{rand_fmt(total_debt)} - {rand_fmt(cash_rec)} = {rand_fmt(bad_debt)}` (`{100 - cents_in_rand}` cents in the rand).\n"
        f"  * **Debit**: `Bad Debts` (Operating Expense) — `{rand_fmt(bad_debt)}`\n"
        f"  * **Credit**: `Debtors Control` (and `{debtor}` in Debtors Ledger) — `{rand_fmt(bad_debt)}`."
    )

    hints = make_hints(
        f"If the insolvent estate pays {cents_in_rand}% in cash, what percentage is lost as a bad debt?",
        f"Evaluate Cash received = {rand_fmt(cash_rec)}. Remaining {100 - cents_in_rand}% carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, "DEBTORS CONTROL ACCOUNT [B4]", True)
    return finish("36_bad_debts_written_off_in_control_and_subsidiary_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: Transposition errors divisible by 9 detection."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    pairs = [(8100, 1800), (7200, 2700), (9400, 4900), (6300, 3600)]
    true_amt, wrong_amt = pick(r, pairs)
    diff = true_amt - wrong_amt

    q_text = (
        f"When reconciling the Debtors List with the Debtors Control Account of **{biz}**, the accountant finds a discrepancy of **{rand_fmt(diff)}** "
        f"(which is exactly divisible by 9). Tracing the postings reveals that a credit sale invoice of **{rand_fmt(true_amt)}** in the DJ "
        f"was posted to the customer's account in the Debtors Ledger as **{rand_fmt(wrong_amt)}**. "
        f"How is this **transposition error** corrected?"
    )

    options = [
        f"Debit the customer's account on the Debtors List with the difference of {rand_fmt(diff)}; no entry is made in the Debtors Control Account.",
        f"Debit both the Debtors Control Account and the Debtors List with {rand_fmt(diff)}.",
        f"Credit the customer's account on the Debtors List with {rand_fmt(diff)}.",
        f"Debit the Debtors Control Account with {rand_fmt(true_amt)} and Credit the Debtors List with {rand_fmt(wrong_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Diagnostic Rule: Transposition Errors Divisible by 9 ({biz})**\n\n"
        f"- **Mathematical Law**: Whenever two adjacent digits are accidentally reversed (transposed), the resulting discrepancy (`{rand_fmt(true_amt)} - {rand_fmt(wrong_amt)} = {rand_fmt(diff)}`) is **always divisible by 9** (`{diff} / 9 = {diff // 9}`).\n"
        f"- **Where the Error Occurred**:\n"
        f"  * The invoice was entered correctly as `{rand_fmt(true_amt)}` in the DJ (so Debtors Control is correct).\n"
        f"  * The customer's personal account was debited with only `{rand_fmt(wrong_amt)}` instead of `{rand_fmt(true_amt)}`.\n"
        f"- **Correction**: **Debit the customer's account (and add to the Debtors List) by `{rand_fmt(diff)}`**."
    )

    hints = make_hints(
        "A discrepancy divisible by 9 points to inverted digits. Was the error in the journal or only in the personal account posting?",
        f"The DJ was right, so Control is unaffected. The personal account was under-debited by {rand_fmt(diff)}, so add {rand_fmt(diff)} to the Debtors List.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("37_transposition_errors_divisible_by_nine_detection", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: Sliding / decimal errors in ledger postings."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    true_amt = r.choice([2500, 4000, 6000, 8000])
    wrong_amt = true_amt // 10
    diff = true_amt - wrong_amt

    q_text = (
        f"A receipt of **{rand_fmt(true_amt)}** from a debtor was correctly entered in the CRJ of **{biz}**, "
        f"but when posting to the debtor's personal account in the Debtors Ledger, the clerk dropped a zero (a **sliding error**) "
        f"and credited the account with only **{rand_fmt(wrong_amt)}**. "
        f"What adjustment is required to reconcile the Debtors List with the Debtors Control Account?"
    )

    options = [
        f"Credit the debtor's personal account (reducing the Debtors List total) by {rand_fmt(diff)}; the Debtors Control Account is unchanged.",
        f"Debit the debtor's personal account (increasing the Debtors List total) by {rand_fmt(diff)}.",
        f"Credit the Debtors Control Account by {rand_fmt(diff)} to match the List.",
        f"Credit both the Debtors Control Account and the Debtors List by {rand_fmt(diff)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting a Sliding (Decimal Shift) Error ({biz})**\n\n"
        f"- **Nature of Sliding Error**: Shifting the decimal point or dropping a zero (`{rand_fmt(true_amt)}` recorded as `{rand_fmt(wrong_amt)}`) creates a difference (`{rand_fmt(diff)}`) that is also divisible by 9.\n"
        f"- **Impact**:\n"
        f"  * CRJ was correct $\\rightarrow$ **Debtors Control** was properly credited with `{rand_fmt(true_amt)}`.\n"
        f"  * Debtor's personal account was credited with only `{rand_fmt(wrong_amt)}` (under-credited by `{rand_fmt(diff)}`).\n"
        f"- **Correction**: **Credit the debtor's account** (subtracting `{rand_fmt(diff)}` from the **Debtors List**)."
    )

    hints = make_hints(
        "A customer receipt credits (reduces) their account. If too little was credited to their personal account, is their balance too high or too low?",
        f"Their balance on the List is too high by {rand_fmt(diff)}. Credit their personal account (reduce the Debtors List) by {rand_fmt(diff)}.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("38_sliding_decimal_errors_in_ledger_postings", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Goods returned by debtor after settlement discount."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    gross_list_price = r.choice([4000, 5000, 6000])
    trade_disc_pct = 10
    net_invoice_amt = int(round(gross_list_price * (1 - trade_disc_pct / 100)))

    q_text = (
        f"**{biz}** sold goods with a catalogue list price of **{rand_fmt(gross_list_price)}** to a debtor subject to a **{trade_disc_pct}% trade discount**. "
        f"The customer subsequently returned all the goods as defective. "
        f"What exact amount must be credited to the **Debtors Control Account** (via the DAJ) for this return?"
    )

    options = [
        f"{rand_fmt(net_invoice_amt)} (the actual net invoiced amount originally debited to the debtor after deducting the {trade_disc_pct}% trade discount).",
        f"{rand_fmt(gross_list_price)} (the full catalogue list price before trade discount).",
        f"{rand_fmt(gross_list_price + net_invoice_amt)} (combining gross and net values).",
        f"{rand_fmt(gross_list_price - net_invoice_amt)} (only the trade discount portion).",
    ]
    ans_idx = 0

    worked = (
        f"**Goods Returned After Trade Discount ({biz})**\n\n"
        f"- **Original Sale Calculation**:\n"
        f"  * Catalogue List Price: `{rand_fmt(gross_list_price)}`\n"
        f"  * Less {trade_disc_pct}% Trade Discount: `-{rand_fmt(gross_list_price - net_invoice_amt)}`\n"
        f"  * **Net Invoice Price Entered in DJ**: `{rand_fmt(net_invoice_amt)}`.\n"
        f"- **Accounting Rule for Returns**:\n"
        f"  * Because the debtor was originally debited with `{rand_fmt(net_invoice_amt)}`, the credit note in the **DAJ** must also be recorded at the exact **net invoiced value (`{rand_fmt(net_invoice_amt)}`)** so the debt is reduced to zero."
    )

    hints = make_hints(
        "At what amount was the original sale entered in the Debtors Journal: the gross catalogue price or the net price after trade discount?",
        f"Trade discounts are deducted on the invoice before recording. Both the sale (DJ) and the return (DAJ) are recorded at the net amount of {rand_fmt(net_invoice_amt)}.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, "DEBTORS CONTROL ACCOUNT [B4]", True)
    return finish("39_goods_returned_by_debtor_after_settlement_discount", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Trade discount vs Cash settlement discount in Control Accounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In the accounting records of **{biz}**, distinguish how a **Trade Discount** (bulk discount off catalogue price) "
        f"versus a **Cash Settlement Discount** (prompt payment discount within credit terms) affects the **Control Accounts**."
    )

    options = [
        "Trade discount is deducted on the invoice before any journal entry and NEVER appears in the Control Accounts; Cash settlement discount is recorded in the CRJ/CPJ and is posted directly to the Control Accounts.",
        "Both Trade discount and Cash settlement discount are posted to the General Ledger Control Accounts at month-end.",
        "Trade discount is recorded in the General Journal; Cash settlement discount is omitted from the books.",
        "Trade discount increases the Control Account balance, whereas Cash settlement discount decreases it.",
    ]
    ans_idx = 0

    worked = (
        f"**Trade Discount vs Cash Settlement Discount ({biz})**\n\n"
        f"- **1. Trade Discount (Bulk / Wholesale Discount)**:\n"
        f"  * Calculated directly on the sales or purchase invoice.\n"
        f"  * Only the **net amount** after trade discount is entered in the DJ or CJ.\n"
        f"  * **Control Account Impact**: **Never recorded** as a separate discount entry in the journals or ledger!\n"
        f"- **2. Cash Settlement Discount (Discount Allowed / Discount Received)**:\n"
        f"  * Granted when a debtor or the business pays an existing account early.\n"
        f"  * Recorded in dedicated discount columns in the **CRJ** (Discount Allowed) or **CPJ** (Discount Received) and **posted directly to the Control Accounts**."
    )

    hints = make_hints(
        "Which discount is deducted on the invoice before recording the sale, and which is granted weeks later when the account is paid early?",
        "Trade discounts are never entered in the ledger (only net invoice is recorded). Settlement discounts are recorded in CRJ/CPJ and posted to Control Accounts.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("40_trade_discount_vs_cash_settlement_discount_in_controls", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: DIAGNOSTIC ERROR MATRIX, INTERNAL CONTROL & MASTER CASES
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: 4-quadrant Error Correction Impact Matrix."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amt = r.randint(15, 45) * 100

    q_text = (
        f"In **{biz}**, a credit sale invoice of **{rand_fmt(amt)}** to debtor **M. Mokoena** was correctly entered in the Debtors Journal (DJ), "
        f"but was mistakenly posted to the personal account of debtor **N. Mabaso** in the Debtors Ledger. "
        f"In the **4-Quadrant Error Correction Matrix**, what is the impact on the **Debtors Control Account** and the **overall Debtors List Total**?"
    )

    options = [
        f"Debtors Control Account: No effect; Overall Debtors List Total: No net effect (Credit N. Mabaso -{rand_fmt(amt)} and Debit M. Mokoena +{rand_fmt(amt)}).",
        f"Debtors Control Account: Increase by {rand_fmt(amt)}; Debtors List Total: Increase by {rand_fmt(amt)}.",
        f"Debtors Control Account: No effect; Debtors List Total: Increase by {rand_fmt(amt * 2)}.",
        f"Debtors Control Account: Decrease by {rand_fmt(amt)}; Debtors List Total: No effect.",
    ]
    ans_idx = 0

    worked = (
        f"**Quadrant 4 Error: Posted to Wrong Personal Account in Same Ledger ({biz})**\n\n"
        f"- **Impact on Debtors Control Account**:\n"
        f"  * The invoice was entered correctly in the DJ, so the DJ column total is accurate $\\rightarrow$ **No effect on Debtors Control**.\n"
        f"- **Impact on Debtors List**:\n"
        f"  * N. Mabaso's account is overstated by `{rand_fmt(amt)}` $\\rightarrow$ **Credit N. Mabaso (`-{rand_fmt(amt)}`)**.\n"
        f"  * M. Mokoena's account is understated by `{rand_fmt(amt)}` $\\rightarrow$ **Debit M. Mokoena (`+{rand_fmt(amt)}`)**.\n"
        f"  * **Net Effect on Total Debtors List**: `-{rand_fmt(amt)} + {rand_fmt(amt)} = R0` (the overall list total was already equal to the Control Account!)."
    )

    hints = make_hints(
        "If R2 000 was added to Customer B instead of Customer A in the Debtors Ledger, did the sum of all customers change?",
        "No! The overall sum of the Debtors List is unchanged, and the Control Account is unchanged. Simply transfer the amount from N. Mabaso to M. Mokoena.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=4)
    return finish("41_four_quadrant_error_correction_impact_matrix", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Why Trial Balance balances when Subsidiary Ledger differs."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"At the end of the month, the **Trial Balance** of **{biz}** balances perfectly (Total Debits = Total Credits), "
        f"yet the **Debtors List** total is R4 200 less than the **Debtors Control Account** balance. "
        f"Why did the Trial Balance fail to reveal this R4 200 discrepancy?"
    )

    options = [
        "Because the Trial Balance only tests the equality of General Ledger accounts (including Debtors Control); the Subsidiary Ledgers (Debtors List) lie outside the General Ledger double-entry loop.",
        "Because the Trial Balance automatically rounds off differences smaller than R10 000.",
        "Because the Debtors Control Account is omitted from the Trial Balance.",
        "Because the accountant balanced the Trial Balance using a suspense account in the CRJ.",
    ]
    ans_idx = 0

    worked = (
        f"**Why Trial Balance Balances Despite Subsidiary Ledger Errors ({biz})**\n\n"
        f"- **Scope of the Trial Balance**:\n"
        f"  * The Trial Balance extracts balances strictly from the **General Ledger** (Balance Sheet and Nominal accounts).\n"
        f"  * Double-entry in the General Ledger is satisfied when the DJ total is debited to **Debtors Control** and credited to **Sales**.\n"
        f"- **Why the Error Was Hidden**:\n"
        f"  * The individual personal accounts in the **Debtors Ledger** are memorandum subsidiary records.\n"
        f"  * An omission or error when posting to an individual customer's account in the Debtors Ledger does not break General Ledger double-entry equilibrium."
    )

    hints = make_hints(
        "Are individual customer accounts from the Debtors Ledger included in the General Ledger Trial Balance?",
        "No. The Trial Balance only includes the General Ledger accounts (Debtors Control). Errors inside the Subsidiary Ledger don't affect the Trial Balance.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("42_why_trial_balance_balances_when_subsidiary_ledger_differs", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Control account errors causing Trial Balance discrepancy."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amt = r.randint(3, 9) * 1000

    q_text = (
        f"Which of the following errors made by the bookkeeper of **{biz}** will cause the **General Ledger Trial Balance** "
        f"to be **out of balance**, in addition to causing a discrepancy between the Debtors Control Account and the Debtors List?"
    )

    options = [
        f"The Sales column total of {rand_fmt(amt)} in the Debtors Journal was correctly credited to the Sales Account, but was never posted to the Debit side of the Debtors Control Account.",
        f"An individual invoice of {rand_fmt(amt)} in the DJ was not posted to the customer's personal account in the Debtors Ledger.",
        f"An invoice of {rand_fmt(amt)} was completely omitted from the Debtors Journal.",
        f"An invoice of {rand_fmt(amt)} for Debtor X was posted to Debtor Y's account in the Debtors Ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Errors That Break Trial Balance Equilibrium ({biz})**\n\n"
        f"- For the **Trial Balance** to be out of balance, an error must create **unequal Debits and Credits inside the General Ledger**:\n"
        f"  * Crediting **Sales** (`{rand_fmt(amt)}`) in the General Ledger while omitting the corresponding Debit to **Debtors Control** (`{rand_fmt(amt)}`) means General Ledger Credits exceed Debits by `{rand_fmt(amt)}`!\n"
        f"- **Why the other options keep the Trial Balance in balance**:\n"
        f"  * Errors restricted to the Subsidiary Ledger (omitting a personal posting or posting to the wrong debtor) do not touch the General Ledger.\n"
        f"  * Complete omission from the DJ omits both the GL Debit and GL Credit equally."
    )

    hints = make_hints(
        "What kind of error breaks the equality between Total Debits and Total Credits inside the General Ledger?",
        "Posting only one side of a journal total to the General Ledger (crediting Sales but forgetting to debit Debtors Control) causes the Trial Balance to disagree.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=1)
    return finish("43_control_account_errors_causing_trial_balance_discrepancy", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Internal controls over Debtors and credit granting."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"**{biz}** ({partners}) is experiencing rising bad debts and slow collections in its Debtors Control Account. "
        f"Which set of preventive and detective **internal control measures** should management implement over trade debtors?"
    )

    options = [
        "Perform rigorous creditworthiness screening (credit bureau checks, trade references, payslips) before opening accounts, enforce strict credit limits, dispatch monthly statements promptly, and utilize a Debtors Age Analysis.",
        "Grant unlimited credit to all walk-in customers without identity verification to maximize gross sales turnover.",
        "Stop sending monthly statements to debtors and wait for customers to calculate their own balances.",
        "Write off all balances older than 30 days as bad debts without sending reminders or charging interest.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Controls Over Trade Debtors ({biz})**\n\n"
        f"- **1. Before Granting Credit (Preventive Controls)**:\n"
        f"  * Require signed credit application forms with ID, proof of residence, bank references, and credit bureau checks.\n"
        f"  * Establish a strict **Credit Limit** and payment terms (e.g. 30 days net) for each customer.\n"
        f"- **2. During Credit Operations (Monitoring & Detective Controls)**:\n"
        f"  * Block further credit sales (DJ) to any customer who exceeds their credit limit or is overdue.\n"
        f"  * Send monthly statements promptly and compile a monthly **Debtors Age Analysis**.\n"
        f"  * Offer early settlement discounts and charge interest on overdue accounts."
    )

    hints = make_hints(
        "How does a business prevent bad debts before selling on credit, and how does it monitor collections afterward?",
        "Screen credit applicants, set credit limits, send monthly statements, and track overdue accounts with an Age Analysis.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("44_internal_controls_over_debtors_and_credit_granting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Internal controls over Creditors and three-way matching."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Before recording a credit purchase invoice in the Creditors Journal (CJ) or authorizing payment in the CPJ of **{biz}**, "
        f"what is the essential **Three-Way Match** internal control procedure over Trade Creditors?"
    )

    options = [
        "Match the Supplier's Original Invoice against the internal authorized Purchase Order and the signed Goods Received Note (GRN), and reconcile the supplier's monthly statement with the Creditors Ledger account before paying.",
        "Pay every supplier invoice immediately upon arrival by email without checking whether goods were ordered or delivered.",
        "Allow the warehouse storeman to order goods, receive deliveries, and sign EFT payment releases independently.",
        "Record credit purchases from telephonic quotes without waiting for an official tax invoice.",
    ]
    ans_idx = 0

    worked = (
        f"**Internal Controls Over Trade Creditors: The Three-Way Match ({biz})**\n\n"
        f"- **The Three-Way Document Match**:\n"
        f"  1. **Authorized Purchase Order (PO)**: Confirms that the goods were legitimately ordered by management at agreed prices.\n"
        f"  2. **Goods Received Note (GRN) / Delivery Note**: Signed by the warehouse clerk confirming that the exact quantity and quality of goods physically arrived.\n"
        f"  3. **Supplier's Tax Invoice**: Checked for arithmetic accuracy, VAT compliance, and trade discounts.\n"
        f"- **Before Payment**: Reconcile the supplier's monthly statement with their personal account in the **Creditors Ledger** to avoid paying for unrecorded returns or duplicate invoices."
    )

    hints = make_hints(
        "Which three documents must agree before a supplier's invoice is approved for recording and payment?",
        "Match the Purchase Order, Goods Received Note (delivery proof), and Supplier Invoice, then reconcile the monthly statement.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Creditors")
    return finish("45_internal_controls_over_creditors_and_three_way_matching", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Role of Debtors Age Analysis in Debtors Control management."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    tot_debtors = 100000
    curr_amt = 55000
    d30_amt = 25000
    d60_amt = 12000
    d90_amt = 8000

    q_text = (
        f"**{biz}** grants 30-day credit terms. Its **Debtors Age Analysis** for the reconciled Debtors Control total of **{rand_fmt(tot_debtors)}** shows:\n"
        f"- Current (0–30 days): **{rand_fmt(curr_amt)}** (55%)\n"
        f"- 31–60 days: **{rand_fmt(d30_amt)}** (25%)\n"
        f"- 61–90 days: **{rand_fmt(d60_amt)}** (12%)\n"
        f"- 90+ days: **{rand_fmt(d90_amt)}** (8%)\n"
        f"How does the Debtors Age Analysis complement the Debtors Control Account?"
    )

    options = [
        f"While Debtors Control gives only the aggregate lump-sum owed ({rand_fmt(tot_debtors)}), the Age Analysis breaks down each debtor's balance by time overdue, revealing that 45% ({rand_fmt(d30_amt + d60_amt + d90_amt)}) violates the 30-day credit policy and requires urgent collection action.",
        f"The Debtors Age Analysis completely replaces the Debtors Control Account in the General Ledger Trial Balance at financial year-end.",
        f"The Debtors Age Analysis is compiled solely to calculate straight-line monthly depreciation on commercial delivery vehicles.",
        f"The Debtors Age Analysis proves that 100% of credit customers are settling their outstanding accounts within the 30-day credit period.",
    ]
    ans_idx = 0

    worked = (
        f"**Role of Debtors Age Analysis vs Debtors Control ({biz})**\n\n"
        f"- **Limitation of Debtors Control**: Shows only the total balance (`{rand_fmt(tot_debtors)}`), masking how old the debts are or who is defaulting.\n"
        f"- **Diagnostic Value of Debtors Age Analysis**:\n"
        f"  * Classifies every customer's debt into time buckets: **Current**, **30 days**, **60 days**, and **90+ days**.\n"
        f"  * Reveals that `{rand_fmt(d30_amt)} + {rand_fmt(d60_amt)} + {rand_fmt(d90_amt)} = {rand_fmt(d30_amt + d60_amt + d90_amt)}` (**45%**) is overdue beyond the 30-day credit terms.\n"
        f"  * Guides targeted management action: suspend credit on 60–90+ day accounts, charge overdue interest, and hand persistent defaulters over to attorneys."
    )

    hints = make_hints(
        "What critical information does an Age Analysis show that a single Debtors Control balance cannot show?",
        "Debtors Control shows only the total owed; Age Analysis shows how long each debt has been outstanding to identify overdue accounts.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors", balance_amt=tot_debtors)
    return finish("46_role_of_debtors_age_analysis_in_debtors_control", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Role of Creditors Age Analysis in liquidity planning."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Why is preparing a monthly **Creditors Age Analysis** tied to the **Creditors Control Account** essential for "
        f"working capital and cash flow management in **{biz}**?"
    )

    options = [
        "It schedules supplier obligations by maturity (Current, 30, 60, 90 days) so the business can prioritize payments to capture early settlement discounts, avoid overdue interest penalties, and preserve its credit rating without exhausting cash reserves.",
        "It allows the business to delay paying all trade suppliers indefinitely beyond 90 days without incurring interest charges or legal credit suspension.",
        "It calculates the gross profit mark-up percentage achieved on cash sales to retail customers across all trading stock categories.",
        "It automatically writes off all unpaid supplier invoices older than 90 days in the Creditors Ledger as tax-free operating income.",
    ]
    ans_idx = 0

    worked = (
        f"**Role of Creditors Age Analysis in Cash Flow Management ({biz})**\n\n"
        f"- **Strategic Liquidity Benefits**:\n"
        f"  1. **Capturing Settlement Discounts**: Identifies invoices eligible for early payment discounts (e.g. 5% if paid within 30 days).\n"
        f"  2. **Avoiding Penalties & Credit Suspension**: Prevents accounts from slipping into 60 or 90 days where suppliers charge interest or block vital stock deliveries.\n"
        f"  3. **Optimal Cash Retention**: Ensures the business utilizes the full interest-free credit period granted by suppliers (e.g. paying on day 30 rather than day 5) to protect cash liquidity."
    )

    hints = make_hints(
        "How does knowing the age of your unpaid supplier bills help you manage cash flow and credit reputation?",
        "It helps schedule payments to earn early settlement discounts, avoid overdue interest, and maintain good supplier relationships.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Creditors")
    return finish("47_role_of_creditors_age_analysis_in_liquidity_planning", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Independent reconciliation between List and Control."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In **{biz}**, the debtors clerk who posts daily entries to the Debtors Ledger also prepares and signs off the monthly "
        f"reconciliation between the **Debtors List** and the **Debtors Control Account**. "
        f"Identify the internal control weakness in this arrangement and the proper corrective policy."
    )

    options = [
        f"Weakness: Lack of independent verification allows the clerk to conceal errors or fictitious credit notes by forcing the List total to match the Control Account; Fix: An independent senior accountant or partner ({partners}) must verify and sign off the monthly reconciliation.",
        f"Weakness: The reconciliation is performed monthly instead of once every five years; Fix: Only reconcile when SARS conducts an audit.",
        f"Weakness: Using a computerized spreadsheet; Fix: Ban all computers and use pencil entries in the ledger.",
        f"There is no weakness; having one clerk control the entire process without oversight is best practice.",
    ]
    ans_idx = 0

    worked = (
        f"**Independent Reconciliation & Supervisory Review ({biz})**\n\n"
        f"- **Internal Control Vulnerability**:\n"
        f"  * When the same clerk maintains the subsidiary ledger and performs the reconciliation without independent review, they can hide theft or laziness by manipulating the Debtors List addition ('plugging' or forcing the total).\n"
        f"- **Mandatory Corrective Policy**:\n"
        f"  * The monthly reconciliation between the **Subsidiary List** and the **General Ledger Control Account** must be independently verified and signed off by the senior accountant or managing partner ({partners})."
    )

    hints = make_hints(
        "What could a dishonest or careless clerk do if no one checks their reconciliation between the List and the Control Account?",
        "They could fake the list total to hide errors or theft. An independent supervisor must verify and sign off the reconciliation.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("48_independent_reconciliation_between_list_and_control", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Forensic audit: detecting teeming and lading in Debtors."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    stolen_amt = r.randint(45, 95) * 100

    q_text = (
        f"A forensic audit of **{biz}** is triggered after debtor S. Cele complains that his monthly statement shows an overdue balance of **{rand_fmt(stolen_amt)}**, "
        f"even though he holds a cash receipt issued 3 weeks ago. The audit reveals that the cashier pocketed the **{rand_fmt(stolen_amt)}** without entering it in the CRJ, "
        f"but credited S. Cele's account in the Debtors Ledger to keep him quiet. "
        f"How does the **Debtors Control vs Debtors List reconciliation** expose this fraud?"
    )

    options = [
        f"Because the {rand_fmt(stolen_amt)} was omitted from the CRJ, the General Ledger Debtors Control Account was NOT credited, making the Debtors Control balance {rand_fmt(stolen_amt)} HIGHER than the Debtors List total.",
        f"The Debtors List total will be {rand_fmt(stolen_amt)} higher than the Debtors Control Account balance.",
        f"Both the Debtors Control Account and the Debtors List will agree, so the reconciliation cannot detect it.",
        f"The Creditors Control Account will be out of balance by {rand_fmt(stolen_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Forensic Detection of Unrecorded Cash Receipt Fraud ({biz})**\n\n"
        f"- **What the Fraudster Did**:\n"
        f"  * Stole `{rand_fmt(stolen_amt)}` cash and omitted the receipt from the **CRJ**.\n"
        f"  * Directly credited S. Cele's personal account in the **Debtors Ledger** by `{rand_fmt(stolen_amt)}` so his statement looked paid.\n"
        f"- **How the Control Account Traps the Fraud**:\n"
        f"  * Because the receipt was omitted from the CRJ, the monthly CRJ total posted to the Credit side of **Debtors Control** did not include the `{rand_fmt(stolen_amt)}`.\n"
        f"  * Consequently, on reconciliation day, the **Debtors List total is `{rand_fmt(stolen_amt)}` LOWER than the Debtors Control Account balance**, immediately exposing the unauthorized ledger credit!"
    )

    hints = make_hints(
        "If the cashier credited the customer's personal account in the Debtors Ledger without entering the receipt in the CRJ, which account was reduced and which wasn't?",
        f"The Debtors List was reduced by {rand_fmt(stolen_amt)}, while Debtors Control (which gets its totals from the CRJ) was not reduced. The {rand_fmt(stolen_amt)} gap exposes the theft!",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("49_forensic_audit_detecting_teeming_and_lading_in_debtors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Control Accounts Master Reconciliation Problem."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    # Master coordinated case
    ctrl_pre = 74000
    # Error 1: DJ undercast by 3000 -> Control +3000
    e1_dj_under = 3000
    # Error 2: Credit sale invoice 4500 omitted from DJ completely -> Control +4500, List +4500
    e2_omitted_inv = 4500
    # Error 3: Credit note in DAJ 1200 posted to Debit side of debtor's personal account -> List -2400
    e3_daj_wrong_side = 1200
    # Error 4: Contra transfer 2000 to Creditors Ledger omitted from GJ -> Control -2000, List -2000
    e4_contra = 2000

    final_bal = ctrl_pre + e1_dj_under + e2_omitted_inv - e4_contra
    # Work backwards to set list_pre so that list_pre + e2_omitted_inv - (2 * e3_daj_wrong_side) - e4_contra == final_bal
    list_pre = final_bal - e2_omitted_inv + (2 * e3_daj_wrong_side) + e4_contra

    q_text = (
        f"**Comprehensive Master Problem ({biz} — 31 {month} 2026)**:\n"
        f"Before adjustments, the **Debtors Control Account** balance is **{rand_fmt(ctrl_pre)}** and the **Debtors List** total is **{rand_fmt(list_pre)}**.\n"
        f"Reconcile the accounts by taking into account the following four audit findings:\n"
        f"  1. The Debtors Journal (DJ) total was undercast by **{rand_fmt(e1_dj_under)}**.\n"
        f"  2. Credit invoice No. 902 for **{rand_fmt(e2_omitted_inv)}** was completely omitted from the DJ.\n"
        f"  3. A credit note of **{rand_fmt(e3_daj_wrong_side)}** was correctly entered in the DAJ, but posted to the **Debit side** of the debtor's personal account.\n"
        f"  4. A contra transfer of **{rand_fmt(e4_contra)}** offsetting a debtor's balance against their account in the Creditors Ledger was omitted from the General Journal.\n"
        f"What is the **final reconciled balance** where the Debtors Control Account equals the Debtors List?"
    )

    options = [
        f"{rand_fmt(final_bal)} for both accounts.",
        f"{rand_fmt(final_bal + e3_daj_wrong_side)} for both accounts.",
        f"{rand_fmt(ctrl_pre + e1_dj_under + e2_omitted_inv)} for both accounts.",
        f"{rand_fmt(list_pre - e3_daj_wrong_side)} for both accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Master Reconciliation Solution ({biz})**\n\n"
        f"**1. Adjusting the Debtors Control Account**:\n"
        f"- Provisional Balance: `{rand_fmt(ctrl_pre)}`\n"
        f"- (1) DJ undercast (Control only): `+{rand_fmt(e1_dj_under)}`\n"
        f"- (2) Invoice omitted from DJ (Both): `+{rand_fmt(e2_omitted_inv)}`\n"
        f"- (3) DAJ posted to wrong side of personal account (List only): `R0`\n"
        f"- (4) Contra transfer to Creditors omitted from GJ (Both): `-{rand_fmt(e4_contra)}`\n"
        f"- **Reconciled Debtors Control Balance**: `{rand_fmt(ctrl_pre)} + {rand_fmt(e1_dj_under)} + {rand_fmt(e2_omitted_inv)} - {rand_fmt(e4_contra)} = {rand_fmt(final_bal)}`\n\n"
        f"**2. Adjusting the Debtors List Total**:\n"
        f"- Provisional List Total: `{rand_fmt(list_pre)}`\n"
        f"- (1) DJ undercast (Control only): `R0`\n"
        f"- (2) Invoice omitted from DJ (Both): `+{rand_fmt(e2_omitted_inv)}`\n"
        f"- (3) Credit note debited instead of credited (Double correction `2 × {rand_fmt(e3_daj_wrong_side)}`): `-{rand_fmt(e3_daj_wrong_side * 2)}`\n"
        f"- (4) Contra transfer omitted from GJ (Both): `-{rand_fmt(e4_contra)}`\n"
        f"- **Reconciled Debtors List Total**: `{rand_fmt(list_pre)} + {rand_fmt(e2_omitted_inv)} - {rand_fmt(e3_daj_wrong_side * 2)} - {rand_fmt(e4_contra)} = {rand_fmt(final_bal)}`\n\n"
        f"**Proof**: Reconciled Control (`{rand_fmt(final_bal)}`) == Reconciled List (`{rand_fmt(final_bal)}`)!"
    )

    hints = make_hints(
        "Adjust Debtors Control for items (1), (2), and (4). Adjust the Debtors List for items (2), (3) [double amount!], and (4).",
        f"Evaluate Debtors Control = {rand_fmt(ctrl_pre)} + {rand_fmt(e1_dj_under)} + {rand_fmt(e2_omitted_inv)} - {rand_fmt(e4_contra)} carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors", balance_amt=final_bal)
    return finish("50_comprehensive_control_accounts_master_reconciliation_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_correcting_errors_affecting_only_creditors_control": arch_26,
    "27_correcting_errors_affecting_only_creditors_ledger_list": arch_27,
    "28_correcting_errors_affecting_both_creditors_control_and_list": arch_28,
    "29_handling_minor_debit_balances_in_creditors_ledger": arch_29,
    "30_financial_statement_disclosure_of_creditors_debit_balances": arch_30,
    "31_contra_entry_transfer_between_debtors_and_creditors_ledger": arch_31,
    "32_journal_entry_for_ledger_contra_offset": arch_32,
    "33_dishonoured_cheques_rd_and_discount_reversal_in_debtors": arch_33,
    "34_interest_charged_on_overdue_debtor_accounts": arch_34,
    "35_interest_charged_by_creditors_on_overdue_accounts": arch_35,
    "36_bad_debts_written_off_in_control_and_subsidiary_ledger": arch_36,
    "37_transposition_errors_divisible_by_nine_detection": arch_37,
    "38_sliding_decimal_errors_in_ledger_postings": arch_38,
    "39_goods_returned_by_debtor_after_settlement_discount": arch_39,
    "40_trade_discount_vs_cash_settlement_discount_in_controls": arch_40,
    "41_four_quadrant_error_correction_impact_matrix": arch_41,
    "42_why_trial_balance_balances_when_subsidiary_ledger_differs": arch_42,
    "43_control_account_errors_causing_trial_balance_discrepancy": arch_43,
    "44_internal_controls_over_debtors_and_credit_granting": arch_44,
    "45_internal_controls_over_creditors_and_three_way_matching": arch_45,
    "46_role_of_debtors_age_analysis_in_debtors_control": arch_46,
    "47_role_of_creditors_age_analysis_in_liquidity_planning": arch_47,
    "48_independent_reconciliation_between_list_and_control": arch_48,
    "49_forensic_audit_detecting_teeming_and_lading_in_debtors": arch_49,
    "50_comprehensive_control_accounts_master_reconciliation_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

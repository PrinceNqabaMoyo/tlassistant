"""Grade 11 Accounting: Creditors Reconciliation — Archetypes 26 to 50.

Covers:
- Creditor's Reconciliation Statement Mechanics Part 2 (26–30)
- Control Account vs Reconciliation Statement Interaction (31–40)
- Internal Control, Working Capital Optimization & Master Cases (41–50)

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
# 26–30: RECONCILIATION STATEMENT MECHANICS PART 2
# =====================================================================

def arch_26(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """26: Settlement discounts claimed not yet shown on statement (Debit entry on recon)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc = r.randint(12, 35) * 100

    q_text = (
        f"**{biz}** paid an invoice within the agreed 30-day settlement window and correctly recorded an early payment discount of **{rand_fmt(disc)}** "
        f"in the Cash Payments Journal (CPJ), debiting {supplier}'s account in the Creditors Ledger. "
        f"The monthly statement from **{supplier}** does not show this discount because payment arrived on the statement cut-off date. "
        f"How must this discount be entered on the Creditor's Reconciliation Statement?"
    )

    options = [
        f"Enter in the DEBIT column (-{rand_fmt(disc)}), reducing the balance owed on the supplier statement.",
        f"Enter in the CREDIT column (+{rand_fmt(disc)}), increasing the balance owed on the supplier statement.",
        f"Reverse the discount in the General Journal because the supplier has not yet approved it.",
        f"Credit Bank and Debit Discount Allowed in the Cash Receipts Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Settlement Discount Claimed Not Yet on Statement ({biz} / {supplier})**\n\n"
        f"- **Status in Our Books**:\n"
        f"  * We satisfied the contract terms; our Creditors Ledger account is already reduced (Debited) by {rand_fmt(disc)}.\n"
        f"- **Status on Supplier Statement**:\n"
        f"  * The supplier has not yet credited our account with the discount.\n"
        f"- **Reconciliation Adjustment**:\n"
        f"  * On the **Creditors Reconciliation Statement**, enter: *Discount claimed not on statement* $\\rightarrow$ **DEBIT column: {rand_fmt(disc)}**.\n"
        f"  * This reduces the supplier's balance to match our ledger."
    )

    hints = make_hints(
        "Does taking a discount reduce the amount owed to the supplier?",
        "Yes, discounts reduce what is owed. Enter in the Debit column on the Reconciliation Statement.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row2_desc=f"Discount of {rand_fmt(disc)} claimed in CPJ not on statement", row2_a="No Effect (in CPJ)", row2_b=f"-{rand_fmt(disc)} (Debit)")
    return finish("26_settlement_discounts_claimed_not_yet_shown_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_27(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """27: Correction of Supplier Errors: supplier erroneously debited our account with another client's invoice."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    wrong_inv = r.randint(6, 18) * 1000

    q_text = (
        f"Upon examining the statement received from **{supplier}**, the accountant of **{biz}** notices an invoice charge of **{rand_fmt(wrong_inv)}** "
        f"for goods ordered by another firm ('Mokoena Logistics'). {supplier} confirmed this was their clerical error. "
        f"How must this supplier error be treated in the month-end creditors reconciliation?"
    )

    options = [
        f"Enter in the DEBIT column (-{rand_fmt(wrong_inv)}) on the Creditors Reconciliation Statement to cancel the incorrect charge; our internal books are NOT adjusted.",
        f"Record the invoice in our Creditors Journal and claim a refund from Mokoena Logistics.",
        f"Debit Creditors Control in the GL and Credit Bank in the Cash Payments Journal.",
        f"Enter in the CREDIT column on the Creditors Reconciliation Statement.",
    ]
    ans_idx = 0

    worked = (
        f"**Supplier Error: Other Client's Invoice Debited to Us ({biz})**\n\n"
        f"- **Whose error is it?**: The error was committed by **{supplier}** on their external statement.\n"
        f"- **Should we adjust our books?**: **NO!** We never ordered or received these goods; our Creditors Ledger must not be corrupted.\n"
        f"- **Reconciliation Treatment**:\n"
        f"  * On the **Creditors Reconciliation Statement**, enter:\n"
        f"    *Less: Supplier error — invoice incorrectly debited* $\\rightarrow$ **DEBIT column: {rand_fmt(wrong_inv)}**.\n"
        f"  * Notify {supplier} in writing to reverse the charge on their next statement."
    )

    hints = make_hints(
        "Did we make the mistake or did the supplier make the mistake? Did we receive the goods?",
        "The supplier made the error. Never change our own books for supplier mistakes; adjust the Reconciliation Statement.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Supplier incorrectly debited us with invoice {rand_fmt(wrong_inv)}", row1_a="No Effect", row1_b=f"-{rand_fmt(wrong_inv)} (Debit)")
    return finish("27_correction_of_supplier_errors_debited_with_another_clients_invoice", q_text, options, ans_idx, worked, hints, d_spec)


def arch_28(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """28: Correction of Supplier Errors: supplier erroneously credited our account with another client's payment."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    wrong_credit = r.randint(8, 22) * 1000

    q_text = (
        f"The statement from **{supplier}** reflects a credit payment entry of **{rand_fmt(wrong_credit)}** with reference 'EFT-7712'. "
        f"{biz} never made this payment; the supplier admits they mistakenly credited {biz}'s account instead of another customer's account. "
        f"How must this incorrect credit be handled on the Creditor's Reconciliation Statement?"
    )

    options = [
        f"Enter in the CREDIT column (+{rand_fmt(wrong_credit)}) on the Creditors Reconciliation Statement to reinstate the true liability; our internal books are NOT adjusted.",
        f"Enter in the DEBIT column (-{rand_fmt(wrong_credit)}) on the Creditors Reconciliation Statement.",
        f"Record the payment in our Cash Payments Journal as an unexpected windfall.",
        f"Deduct {rand_fmt(wrong_credit)} from the Creditors Control account in the General Ledger.",
    ]
    ans_idx = 0

    worked = (
        f"**Supplier Error: Incorrect Credit Entry ({biz} / {supplier})**\n\n"
        f"- **Analysis**:\n"
        f"  * The supplier credited our account by mistake, making their statement balance **too low** by {rand_fmt(wrong_credit)}.\n"
        f"  * {biz} did not pay this money; our internal ledger correctly reflects what we actually owe.\n"
        f"- **Reconciliation Action**:\n"
        f"  * On the **Creditors Reconciliation Statement**, enter:\n"
        f"    *Add: Supplier error — payment incorrectly credited* $\\rightarrow$ **CREDIT column: {rand_fmt(wrong_credit)}**.\n"
        f"  * Our internal books require **no entry**."
    )

    hints = make_hints(
        "The supplier deducted money from our statement by mistake, so their statement balance is too low.",
        "Add it back on the Reconciliation Statement by placing it in the Credit column.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Supplier mistakenly credited payment of {rand_fmt(wrong_credit)}", row1_a="No Effect", row1_b=f"+{rand_fmt(wrong_credit)} (Credit)")
    return finish("28_correction_of_supplier_errors_credited_with_another_clients_payment", q_text, options, ans_idx, worked, hints, d_spec)


def arch_29(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """29: Correction of Supplier Errors: supplier duplicated an invoice on the monthly statement."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    dup_amt = r.randint(5, 15) * 1000

    q_text = (
        f"On the monthly statement from **{supplier}**, Invoice 814 for **{rand_fmt(dup_amt)}** was accidentally billed twice. "
        f"**{biz}** only received the consignment once and correctly recorded Invoice 814 once in the Creditors Journal. "
        f"How is this duplicate billing corrected on the Creditor's Reconciliation Statement?"
    )

    options = [
        f"Enter in the DEBIT column (-{rand_fmt(dup_amt)}) on the Creditors Reconciliation Statement to remove the duplicate charge; our books are NOT adjusted.",
        f"Enter in the CREDIT column (+{rand_fmt(dup_amt)}) on the Creditors Reconciliation Statement.",
        f"Record a second invoice in our Creditors Journal to balance with the statement.",
        f"Debit Bank and Credit Creditors Control in the Cash Payments Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Supplier Error: Duplicate Invoice Billing ({biz})**\n\n"
        f"- **Whose Error?**: The supplier billed the same invoice twice on their statement.\n"
        f"- **Our Books**: Correctly entered once $\\rightarrow$ **No adjustment in our ledger**.\n"
        f"- **Reconciliation Adjustment**:\n"
        f"  * Enter on **Creditors Reconciliation Statement**:\n"
        f"    *Less: Supplier error — duplicate invoice billed* $\\rightarrow$ **DEBIT column: {rand_fmt(dup_amt)}**.\n"
        f"  * This removes the fictitious second charge from the statement total."
    )

    hints = make_hints(
        "The supplier charged us twice for the same delivery. Does their statement show too much or too little?",
        "Their statement shows too much. Deduct the duplicate charge in the Debit column of the Reconciliation Statement.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz, supplier_name=supplier, matched_amt=dup_amt)
    return finish("29_correction_of_supplier_errors_duplicated_invoice_on_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_30(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """30: Balancing the Creditor's Reconciliation Statement: proving agreement with the corrected Creditor's Ledger balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    stmt_bal = r.randint(60, 95) * 1000
    inv_not_on_stmt = r.randint(8, 16) * 1000
    pay_not_on_stmt = r.randint(15, 30) * 1000
    dn_not_on_stmt = r.randint(2, 5) * 1000

    recon_bal = stmt_bal + inv_not_on_stmt - pay_not_on_stmt - dn_not_on_stmt

    q_text = (
        f"The following reconciliation schedule is compiled for **{supplier}** by **{biz}** at month-end:\n"
        f"- Balance as per Statement of Account (Credit): **{rand_fmt(stmt_bal)}**\n"
        f"- Invoice in CJ not on statement: **{rand_fmt(inv_not_on_stmt)}**\n"
        f"- Payment in CPJ not on statement: **{rand_fmt(pay_not_on_stmt)}**\n"
        f"- Debit Note in CAJ not on statement: **{rand_fmt(dn_not_on_stmt)}**\n\n"
        f"Calculate the **final balancing figure** on the Creditor's Reconciliation Statement that must agree with the Creditors Ledger account."
    )

    options = [
        rand_fmt(recon_bal),
        rand_fmt(stmt_bal + inv_not_on_stmt + pay_not_on_stmt),
        rand_fmt(recon_bal + dn_not_on_stmt),
        rand_fmt(stmt_bal - inv_not_on_stmt),
    ]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(recon_bal + len(options) * 4000))
    ans_idx = options.index(rand_fmt(recon_bal))

    worked = (
        f"**Balancing Creditor's Reconciliation Statement ({biz} / {supplier})**\n\n"
        f"- **Balance as per Supplier Statement (Cr)**: `{rand_fmt(stmt_bal)}`\n"
        f"- **Add: Invoice not on statement (Cr)**: `+{rand_fmt(inv_not_on_stmt)}`\n"
        f"- **Less: Payment not on statement (Dr)**: `-{rand_fmt(pay_not_on_stmt)}`\n"
        f"- **Less: Debit Note not on statement (Dr)**: `-{rand_fmt(dn_not_on_stmt)}`\n"
        f"- **Reconciled Balance**:\n"
        f"  $${rand_fmt(stmt_bal)} + {rand_fmt(inv_not_on_stmt)} - {rand_fmt(pay_not_on_stmt)} - {rand_fmt(dn_not_on_stmt)} = \\mathbf{{{rand_fmt(recon_bal)}}} \\text{{ (Credit)}}$$\n"
        f"- This figure must equal the corrected balance in {supplier}'s Creditors Ledger account."
    )

    hints = make_hints(
        "Start with the statement balance, add uncredited invoices, and subtract uncredited payments and debit notes.",
        f"Compute: {rand_fmt(stmt_bal)} + {rand_fmt(inv_not_on_stmt)} - {rand_fmt(pay_not_on_stmt)} - {rand_fmt(dn_not_on_stmt)}.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, ledger_bal=recon_bal, stmt_bal=stmt_bal)
    return finish("30_balancing_creditors_reconciliation_statement_with_creditors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 31–40: CONTROL ACCOUNT VS RECONCILIATION STATEMENT INTERACTION
# =====================================================================

def arch_31(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """31: Two-step reconciliation procedure: Column A (Creditors Ledger) vs Column B (Creditors Reconciliation Statement)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)

    q_text = (
        f"In South African Grade 11 Accounting examinations, creditors reconciliation questions use a standard two-column format:\n"
        f"- **Column A**: Creditor's personal account in the Creditors Ledger\n"
        f"- **Column B**: Creditor's Reconciliation Statement\n"
        f"What is the golden rule that dictates whether a discrepancy is entered into Column A or Column B?"
    )

    options = [
        "If the error or omission occurred in the business's own records (our journals), it is entered in Column A; if the error occurred on the supplier's statement or represents a timing transit difference, it is entered in Column B.",
        "All positive numbers are entered in Column A, and all negative numbers are entered in Column B.",
        "Cash transactions go to Column A, and inventory transactions go to Column B.",
        "Column A is used only during the first six months of the financial year, while Column B is used at year-end.",
    ]
    ans_idx = 0

    worked = (
        f"**The Two-Column Decision Rule ({biz})**\n\n"
        f"- **Column A (Creditors Ledger - Our Books)**:\n"
        f"  * Used when **our business** missed an entry or made a posting error in CJ, CAJ, CPJ, or GJ.\n"
        f"  * Examples: Unrecorded discount in CPJ, omitted invoice, transposition in supplier ledger.\n"
        f"- **Column B (Creditors Reconciliation Statement)**:\n"
        f"  * Used when the **supplier** made an error on their statement, OR when a **timing difference** exists (payment/returns made by us near month-end not yet on their statement).\n"
        f"- When both columns are completed, the final balance of Column A must equal the final balance of Column B."
    )

    hints = make_hints(
        "Who made the mistake, or where is the document missing?",
        "If our books were wrong/omitted, adjust Column A. If the supplier's statement was wrong/in-transit, adjust Column B.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("31_two_step_reconciliation_procedure_ledger_vs_recon_statement", q_text, options, ans_idx, worked, hints, d_spec)


def arch_32(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """32: Classifying transactions into Column A (books of business) vs Column B (statement of supplier)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    pay_amt = r.randint(10, 25) * 1000
    disc_amt = r.randint(5, 15) * 100

    q_text = (
        f"Consider two reconciling items identified between **{biz}** and **{supplier}**:\n"
        f"  * Item 1: EFT payment of {rand_fmt(pay_amt)} made on 30 June appears in our CPJ, but is not on the supplier's statement dated 26 June.\n"
        f"  * Item 2: Cash settlement discount of {rand_fmt(disc_amt)} granted on the statement was omitted from our CPJ.\n"
        f"How must these two items be classified between Column A (Creditors Ledger) and Column B (Recon Statement)?"
    )

    options = [
        f"Item 1: Column B (Debit -{rand_fmt(pay_amt)}); Item 2: Column A (Debit -{rand_fmt(disc_amt)}).",
        f"Item 1: Column A (Debit -{rand_fmt(pay_amt)}); Item 2: Column B (Debit -{rand_fmt(disc_amt)}).",
        f"Both items must be entered in Column A.",
        f"Both items must be entered in Column B.",
    ]
    ans_idx = 0

    worked = (
        f"**Classifying Reconciling Items ({biz})**\n\n"
        f"- **Item 1 (Payment not on statement)**:\n"
        f"  * Already in our CPJ $\\rightarrow$ our books are correct.\n"
        f"  * Statement is missing the payment $\\rightarrow$ **Column B (Recon Statement): Debit {rand_fmt(pay_amt)}**.\n"
        f"- **Item 2 (Discount omitted from our CPJ)**:\n"
        f"  * Our bookkeeper omitted the discount $\\rightarrow$ our books must be updated.\n"
        f"  * **Column A (Creditors Ledger): Debit {rand_fmt(disc_amt)}**."
    )

    hints = make_hints(
        "Is Item 1 missing from our books or from the statement? Is Item 2 missing from our books or from the statement?",
        "Item 1 is missing from the statement (Column B); Item 2 was omitted from our books (Column A).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier, row1_desc=f"Item 2: Discount of {rand_fmt(disc_amt)} omitted from CPJ", row1_a=f"-{rand_fmt(disc_amt)} (Debit)", row1_b="No Effect", row2_desc=f"Item 1: Payment of {rand_fmt(pay_amt)} not on statement", row2_a="No Effect", row2_b=f"-{rand_fmt(pay_amt)} (Debit)")
    return finish("32_classifying_transactions_into_column_a_vs_column_b", q_text, options, ans_idx, worked, hints, d_spec)


def arch_33(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """33: Impact of ledger corrections on the Creditors Control account in the General Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    inv_omitted = r.randint(6, 14) * 1000

    q_text = (
        f"When an unrecorded supplier invoice of **{rand_fmt(inv_omitted)}** from **{supplier}** is entered in the Creditors Ledger (Column A), "
        f"what corresponding adjustment must be made to the **Creditors Control Account** in the General Ledger of **{biz}**?"
    )

    options = [
        f"Credit Creditors Control with {rand_fmt(inv_omitted)} in the General Ledger (via General Journal or CJ supplementary total), increasing total trade payables.",
        f"Debit Creditors Control with {rand_fmt(inv_omitted)} in the General Ledger.",
        f"No adjustment is made to Creditors Control because individual supplier corrections are restricted to subsidiary ledgers.",
        f"Debit Bank and Credit Debtors Control with {rand_fmt(inv_omitted)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Impact of Ledger Corrections on Creditors Control ({biz})**\n\n"
        f"- **Equilibrium Rule**:\n"
        f"  $$\\text{{Total of Creditors List}} = \\text{{Balance of Creditors Control Account}}$$\n"
        f"- If {supplier}'s account in the Creditors Ledger is credited with {rand_fmt(inv_omitted)}, the total of the Creditors List increases by {rand_fmt(inv_omitted)}.\n"
        f"- To maintain equilibrium, the **Creditors Control Account in the General Ledger must also be Credited with {rand_fmt(inv_omitted)}**.\n"
        f"- (Adjustments made in Column B do NOT affect Creditors Control because they represent supplier errors or transit lags)."
    )

    hints = make_hints(
        "If you increase an individual supplier's account in the subsidiary ledger, must the summary control account in the GL also change?",
        "Yes, any permanent change to our ledger must also be posted to the General Ledger Control account.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("33_impact_of_ledger_corrections_on_creditors_control_account", q_text, options, ans_idx, worked, hints, d_spec)


def arch_34(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """34: Adjusting the Creditors Control account for unrecorded invoices, payments, discounts, and interest."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ctrl_pre = r.randint(110, 160) * 1000
    inv = r.randint(8, 15) * 1000
    pay = r.randint(12, 25) * 1000
    disc = r.randint(8, 18) * 100
    int_chg = r.randint(5, 12) * 100

    corr_ctrl = ctrl_pre + inv + int_chg - pay - disc

    q_text = (
        f"Before reconciliation, the **Creditors Control Account** of **{biz}** reflects a credit balance of **{rand_fmt(ctrl_pre)}**. "
        f"Creditors reconciliation audit reveals the following unrecorded items across various suppliers:\n"
        f"- Invoices omitted from CJ: **{rand_fmt(inv)}**\n"
        f"- Interest charged by suppliers omitted from books: **{rand_fmt(int_chg)}**\n"
        f"- EFT payments omitted from CPJ: **{rand_fmt(pay)}**\n"
        f"- Settlement discounts received omitted: **{rand_fmt(disc)}**\n\n"
        f"Calculate the **corrected Creditors Control balance** in the General Ledger."
    )

    options = [
        rand_fmt(corr_ctrl),
        rand_fmt(corr_ctrl + disc),
        rand_fmt(ctrl_pre + inv + pay),
        rand_fmt(corr_ctrl - int_chg),
    ]
    options = list(dict.fromkeys(options))
    while len(options) < 4:
        options.append(rand_fmt(corr_ctrl + len(options) * 5000))
    ans_idx = options.index(rand_fmt(corr_ctrl))

    worked = (
        f"**Corrected Creditors Control Balance ({biz})**\n\n"
        f"- **Preliminary Credit Balance**: `{rand_fmt(ctrl_pre)}`\n"
        f"- **Add Credits (Increases Liability)**:\n"
        f"  * Omitted Invoices: `+{rand_fmt(inv)}`\n"
        f"  * Supplier Interest: `+{rand_fmt(int_chg)}`\n"
        f"- **Less Debits (Decreases Liability)**:\n"
        f"  * Omitted Payments: `-{rand_fmt(pay)}`\n"
        f"  * Settlement Discounts: `-{rand_fmt(disc)}`\n"
        f"- **Calculation**:\n"
        f"  $${rand_fmt(ctrl_pre)} + {rand_fmt(inv)} + {rand_fmt(int_chg)} - {rand_fmt(pay)} - {rand_fmt(disc)} = \\mathbf{{{rand_fmt(corr_ctrl)}}} \\text{{ (Credit)}}$$"
    )

    hints = make_hints(
        "Credit entries increase Creditors Control; Debit entries decrease Creditors Control.",
        f"Compute: {rand_fmt(ctrl_pre)} + {rand_fmt(inv)} + {rand_fmt(int_chg)} - {rand_fmt(pay)} - {rand_fmt(disc)}.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, ledger_bal=corr_ctrl)
    return finish("34_adjusting_creditors_control_account_for_reconciliation_items", q_text, options, ans_idx, worked, hints, d_spec)


def arch_35(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """35: Reconciling the adjusted Creditors List total with the adjusted Creditors Control balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    target_bal = r.randint(125, 175) * 1000

    q_text = (
        f"After all internal adjustments and corrections are completed in **{biz}**, the total of the **Creditors List** "
        f"equals **{rand_fmt(target_bal)}**, and the balance of the **Creditors Control Account** in the General Ledger also equals **{rand_fmt(target_bal)}**. "
        f"What does this perfect equality prove, and what does it NOT prove?"
    )

    options = [
        "It proves internal arithmetic agreement between the subsidiary ledger and the general ledger control; it does not prove that unrecorded transactions in transit with suppliers have cleared.",
        "It proves that all trade suppliers have been paid in cash and zero debt remains outstanding.",
        "It proves that the commercial bank account is completely reconciled.",
        "It proves that trading stock inventory was counted with zero shrinkage or wastage.",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors List vs Control Equilibrium ({biz})**\n\n"
        f"- **What It Proves**:\n"
        f"  * Arithmetic consistency between the detailed subsidiary ledger accounts and the summary control account in the General Ledger.\n"
        f"  * All internal corrections (Column A) were correctly posted to both records.\n"
        f"- **What It Does NOT Prove**:\n"
        f"  * It does not mean our balance equals the supplier's statement balance, because **timing transit differences** (Column B) may still exist on the Creditors Reconciliation Statement."
    )

    hints = make_hints(
        "Does matching the Creditors List to the Control account mean the supplier statement agrees?",
        "No, it proves internal agreement within our books. Transit timing differences with suppliers are still reconciled on the Recon Statement.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, ledger_bal=target_bal, stmt_bal=target_bal)
    return finish("35_reconciling_adjusted_creditors_list_with_creditors_control_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_36(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """36: Accounting Equation impact of creditors reconciliation adjustments (Assets, Owner's Equity, Liabilities)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc = r.randint(12, 30) * 100

    q_text = (
        f"During creditors reconciliation in **{biz}**, an unrecorded settlement discount of **{rand_fmt(disc)}** "
        f"granted by **{supplier}** is recorded in the General Journal. "
        f"Analyze the impact of this adjustment on the **Accounting Equation ($A = E + L$)**."
    )

    options = [
        f"Assets: 0; Owner's Equity: +{rand_fmt(disc)} (Discount Received increases profit); Liabilities: -{rand_fmt(disc)} (Creditors Control decreases).",
        f"Assets: -{rand_fmt(disc)} (Bank); Owner's Equity: 0; Liabilities: -{rand_fmt(disc)} (Creditors Control).",
        f"Assets: +{rand_fmt(disc)} (Trading Stock); Owner's Equity: +{rand_fmt(disc)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity: -{rand_fmt(disc)} (Expense); Liabilities: +{rand_fmt(disc)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Accounting Equation Analysis ({biz} / {supplier})**\n\n"
        f"- **Journal Entry**:\n"
        f"  * **Debit**: Creditors Control ({supplier}) $\\rightarrow$ **{rand_fmt(disc)}**\n"
        f"  * **Credit**: Discount Received $\\rightarrow$ **{rand_fmt(disc)}**\n"
        f"- **Impact on $A = E + L$**:\n"
        f"  * **Assets ($A$)**: $0$ (No cash or physical assets changed)\n"
        f"  * **Owner's Equity ($E$)**: $+{rand_fmt(disc)}$ (Discount Received is an operating income $\\rightarrow$ increases net profit)\n"
        f"  * **Liabilities ($L$)**: $-{rand_fmt(disc)}$ (Creditors liability is reduced)\n"
        f"- **Equilibrium**: $0 = +{rand_fmt(disc)} + (-{rand_fmt(disc)}) = 0$."
    )

    hints = make_hints(
        "Does taking a discount change Bank or Stock? Does it change profit? Does it reduce debt?",
        "No asset changes ($A = 0$); income increases Equity ($+E$); liability decreases ($-L$).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("36_accounting_equation_impact_of_creditors_reconciliation_adjustments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_37(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """37: VAT implications of unrecorded supplier invoices (claiming 15% Input VAT)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    total_vat_incl = r.choice([11500, 23000, 34500, 46000])
    vat_amt = int(total_vat_incl * 15 / 115)
    cost_excl = total_vat_incl - vat_amt

    q_text = (
        f"**{biz}** is a registered VAT vendor (invoice basis). An unrecorded tax invoice of **{rand_fmt(total_vat_incl)} (VAT inclusive at 15%)** "
        f"received from **{supplier}** for merchandise is recorded during month-end reconciliation. "
        f"How must the VAT and inventory components be split in the General Journal?"
    )

    options = [
        f"Debit Trading Stock with {rand_fmt(cost_excl)}, Debit VAT Input with {rand_fmt(vat_amt)}, and Credit Creditors Control ({supplier}) with {rand_fmt(total_vat_incl)}.",
        f"Debit Trading Stock with {rand_fmt(total_vat_incl)} and Credit Creditors Control with {rand_fmt(total_vat_incl)} (VAT is ignored).",
        f"Debit VAT Output with {rand_fmt(vat_amt)}, Debit Trading Stock with {rand_fmt(cost_excl)}, and Credit Bank with {rand_fmt(total_vat_incl)}.",
        f"Debit Creditors Control with {rand_fmt(total_vat_incl)} and Credit VAT Input with {rand_fmt(vat_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT Split on Unrecorded Purchase Invoice ({biz})**\n\n"
        f"- **VAT Calculations (at 15%)**:\n"
        f"  * **VAT Input Claimable**: ${rand_fmt(total_vat_incl)} \\times \\frac{{15}}{{115}} = \\mathbf{{{rand_fmt(vat_amt)}}}$\n"
        f"  * **Trading Stock (Exclusive)**: ${rand_fmt(total_vat_incl)} - {rand_fmt(vat_amt)} = \\mathbf{{{rand_fmt(cost_excl)}}}$\n"
        f"- **Double-Entry Breakdown**:\n"
        f"  * **Debit**: Trading Stock (Asset cost) $\\rightarrow +{rand_fmt(cost_excl)}$\n"
        f"  * **Debit**: VAT Input (Current Asset / Claim from SARS) $\\rightarrow +{rand_fmt(vat_amt)}$\n"
        f"  * **Credit**: Creditors Control / {supplier} (Liability) $\\rightarrow +{rand_fmt(total_vat_incl)}$"
    )

    hints = make_hints(
        "Calculate the 15% VAT component using the 15/115 tax fraction.",
        "VAT on purchases is VAT Input (claimable from SARS, debited); the gross amount is credited to Creditors Control.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz, supplier_name=supplier, matched_amt=total_vat_incl)
    return finish("37_vat_implications_of_unrecorded_supplier_invoices", q_text, options, ans_idx, worked, hints, d_spec)


def arch_38(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """38: VAT implications of unrecorded debit notes / purchase returns (reducing Input VAT)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    total_return_incl = r.choice([2300, 4600, 6900, 9200])
    vat_amt = int(total_return_incl * 15 / 115)
    cost_excl = total_return_incl - vat_amt

    q_text = (
        f"**{biz}** returns merchandise of **{rand_fmt(total_return_incl)} (VAT inclusive at 15%)** to **{supplier}**. "
        f"When recording this purchase return in the Creditors Allowances Journal (CAJ) or General Journal, "
        f"how does the transaction affect the business's **VAT Input claim** with SARS?"
    )

    options = [
        f"VAT Input is CREDITED (reduced) by {rand_fmt(vat_amt)}, Trading Stock is credited by {rand_fmt(cost_excl)}, and Creditors Control is debited by {rand_fmt(total_return_incl)}.",
        f"VAT Input is debited by {rand_fmt(vat_amt)}, increasing the claim against SARS.",
        f"VAT Output is credited by {rand_fmt(total_return_incl)} as a deemed sale.",
        f"No VAT adjustment is permitted when goods are returned to suppliers.",
    ]
    ans_idx = 0

    worked = (
        f"**VAT on Purchase Returns / Debit Notes ({biz})**\n\n"
        f"- **Reversal of Input Tax**:\n"
        f"  * When goods were originally bought, {biz} claimed Input VAT of {rand_fmt(vat_amt)}.\n"
        f"  * Because the goods are now returned to {supplier}, {biz} cannot keep the tax deduction.\n"
        f"- **Double Entry**:\n"
        f"  * **Debit**: Creditors Control / {supplier} (Liability) $\\rightarrow -{rand_fmt(total_return_incl)}$\n"
        f"  * **Credit**: Trading Stock (Cost of goods returned) $\\rightarrow -{rand_fmt(cost_excl)}$\n"
        f"  * **Credit**: VAT Input (Reduction in tax claim) $\\rightarrow -{rand_fmt(vat_amt)}$."
    )

    hints = make_hints(
        "If you return goods, can you still claim the Input VAT from SARS?",
        "No, returning goods reverses the Input VAT previously claimed. Credit VAT Input.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("38_vat_implications_of_unrecorded_debit_notes_purchase_returns", q_text, options, ans_idx, worked, hints, d_spec)


def arch_39(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """39: Reversing settlement discounts previously claimed when payment was delayed beyond credit terms."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc = r.randint(15, 35) * 100

    q_text = (
        f"**{biz}** originally deducted an early settlement discount of **{rand_fmt(disc)}** when preparing a payment to **{supplier}**. "
        f"However, the payment was delayed and received after the discount deadline. On the statement, {supplier} disallows and re-debits the discount of {rand_fmt(disc)}. "
        f"How must this discount cancellation be recorded in {biz}'s books?"
    )

    options = [
        f"General Journal: Debit Discount Received with {rand_fmt(disc)} (cancelling income), and Credit Creditors Control ({supplier}) with {rand_fmt(disc)} (reinstating the liability).",
        f"Cash Payments Journal: Credit Bank with {rand_fmt(disc)} and Debit Trading Stock with {rand_fmt(disc)}.",
        f"Creditors Reconciliation Statement only: Enter in the Debit column.",
        f"Cash Receipts Journal: Debit Bank with {rand_fmt(disc)} and Credit Discount Allowed with {rand_fmt(disc)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Reversal of Disallowed Settlement Discount ({biz} / {supplier})**\n\n"
        f"- **Reason for Reversal**: Because {biz} missed the payment cut-off date, the discount was forfeited.\n"
        f"- **Impact on Records**:\n"
        f"  * We originally credited Discount Received (income) and debited {supplier}.\n"
        f"  * We must now **reverse** that discount and reinstate the debt owed to {supplier}.\n"
        f"- **General Journal Entry**:\n"
        f"  * **Debit**: Discount Received $\\rightarrow$ **{rand_fmt(disc)}** (reverses income)\n"
        f"  * **Credit**: Creditors Control / {supplier} (Creditors Ledger) $\\rightarrow$ **{rand_fmt(disc)}** (increases liability)."
    )

    hints = make_hints(
        "If the supplier disallows a discount, our debt increases again and the discount income must be cancelled.",
        f"Debit Discount Received and Credit Creditors Control ({supplier}).",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("39_reversing_settlement_discounts_claimed_when_payment_was_late", q_text, options, ans_idx, worked, hints, d_spec)


def arch_40(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """40: Managing disputed items: goods returned but disputed by supplier (damaged in transit / unauthorized)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disputed_amt = r.randint(4, 12) * 1000

    q_text = (
        f"**{biz}** returned merchandise of **{rand_fmt(disputed_amt)}** and entered Debit Note 220 in the CAJ. "
        f"**{supplier}** refuses to issue a credit note, claiming the goods were damaged due to negligence by {biz}'s drivers. "
        f"While the formal dispute is investigated by management, how should this disputed amount be treated during monthly reconciliation?"
    )

    options = [
        f"Keep the amount highlighted on the Creditors Reconciliation Statement as a disputed pending item; do not alter the Creditors Ledger until the dispute is formally resolved or legal liability determined.",
        f"Write off {rand_fmt(disputed_amt)} immediately as an irrecoverable Bad Debt in the General Journal and close the supplier account.",
        f"Pay {rand_fmt(disputed_amt)} immediately in cash from Petty Cash to avoid offending the supplier during monthly negotiations.",
        f"Deduct {rand_fmt(disputed_amt)} directly from the partners' personal drawings accounts as an unsubstantiated inventory loss.",
    ]
    ans_idx = 0

    worked = (
        f"**Handling Disputed Creditor Items ({biz} / {supplier})**\n\n"
        f"- **Accounting Protocol for Disputes**:\n"
        f"  * When a claim or return is contested, the business must **not alter its verified ledger records prematurely**.\n"
        f"  * The item must be clearly scheduled on the **Creditors Reconciliation Statement** as a *Disputed Debit Note pending credit note*.\n"
        f"  * Management and the purchasing department must communicate with {supplier}'s credit manager with proof of dispatch / courier waybills.\n"
        f"  * If the claim is ultimately rejected, pass a journal entry re-debiting Trading Stock and re-crediting Creditors Control."
    )

    hints = make_hints(
        "Should a business change its verified books before a legal dispute is resolved?",
        "No, keep the disputed item documented on the Reconciliation Statement while negotiations proceed.",
        worked,
    )

    d_spec = build_two_column_reconciliation_matrix_svg(r, business_name=biz, supplier_name=supplier)
    return finish("40_managing_disputed_items_on_supplier_statements", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 41–50: INTERNAL CONTROL, GOVERNANCE & MASTER CASES
# =====================================================================

def arch_41(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """41: The 3-way matching internal control rule: Purchase Requisition + Goods Received Note + Supplier Invoice."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In **{biz}**, what is the specific operational sequence and control purpose of the **three-way matching rule** "
        f"before the financial manager signs off on an EFT disbursement to a trade creditor?"
    )

    options = [
        "Matching the Purchase Order (authorized prices/quantities) with the Goods Received Note (actual delivery verified) and the Supplier's Tax Invoice (accurate billing) ensures the business only pays for valid, received, and authorized goods.",
        "Matching the bank statement with the Petty Cash voucher and the duplicate cash receipt slip.",
        "Verifying that three different bank managers authorized the payment electronically.",
        "Ensuring that the supplier has three active directors registered with the Companies and Intellectual Property Commission (CIPC).",
    ]
    ans_idx = 0

    worked = (
        f"**Three-Way Matching Internal Control ({biz})**\n\n"
        f"- **The Three Core Documents**:\n"
        f"  1. **Purchase Order (PO)**: Originates in Purchasing; proves the items and prices were formally authorized.\n"
        f"  2. **Goods Received Note (GRN)**: Originates in Warehouse; confirms physical goods were counted, inspected, and received.\n"
        f"  3. **Supplier Tax Invoice**: Originates from Vendor; details final Rand charge.\n"
        f"- **Risks Mitigated**:\n"
        f"  * Prevents paying for goods never delivered.\n"
        f"  * Prevents unauthorized pricing markups by suppliers.\n"
        f"  * Blocks fraudulent invoices submitted by rogue employees or fictitious suppliers."
    )

    hints = make_hints(
        "What three documents must be compared before authorizing payment to a creditor?",
        "Purchase Order (authorized), Delivery / Goods Received Note (received), and Supplier Invoice (billed).",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz)
    return finish("41_three_way_matching_procurement_internal_control_rule", q_text, options, ans_idx, worked, hints, d_spec)


def arch_42(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """42: Segregation of duties: separating ordering, receiving of goods, invoice verification, and EFT signing."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Which operational arrangement demonstrates sound **segregation of duties** in the procurement and creditor payment cycle of **{biz}**?"
    )

    options = [
        "The procurement officer orders goods, the warehouse clerk inspects and signs the GRN, the accounts clerk reconciles the statement, and two authorized partners release the EFT payment.",
        "A single trusted senior clerk places purchase orders, receives deliveries at the back door, and signs all payment cheques alone.",
        "The warehouse receiving clerk is given full access to the electronic banking token to pay suppliers on delivery.",
        "The external delivery driver prepares the purchase order and authorizes the bank payment on arrival.",
    ]
    ans_idx = 0

    worked = (
        f"**Segregation of Duties in Accounts Payable ({biz})**\n\n"
        f"- **Core Segregation Principle**: No single person should handle a transaction from initiation to final payment.\n"
        f"- **Proper Division**:\n"
        f"  1. **Ordering**: Procurement department (issues PO).\n"
        f"  2. **Custody / Receiving**: Warehouse receiving clerk (signs GRN).\n"
        f"  3. **Recording**: Accounts payable clerk (posts to CJ, CAJ, and performs reconciliation).\n"
        f"  4. **Authorization / Payment**: Senior partners or financial manager (dual authorization of EFTs).\n"
        f"- This prevents theft, collusion, unauthorized ordering, and fraudulent disbursements."
    )

    hints = make_hints(
        "Why shouldn't one person order goods, receive them, and authorize payments?",
        "It invites fraud and theft. Separating ordering, receiving, recording, and paying protects business cash.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz)
    return finish("42_segregation_of_duties_in_purchasing_and_disbursements", q_text, options, ans_idx, worked, hints, d_spec)


def arch_43(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """43: Preventing duplicate payments to trade creditors: marking invoices 'PAID'."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)

    q_text = (
        f"In **{biz}**, an invoice from **{supplier}** was paid twice because the original invoice was filed in the payment tray "
        f"and the supplier subsequently sent a copy invoice which was processed as a new liability. "
        f"Which simple preventative internal control prevents **duplicate invoice payments**?"
    )

    options = [
        "Stamping every original invoice 'PAID' with the EFT payment reference number and date immediately upon payment authorization, and systematically cross-referencing invoice numbers against historical ledger postings.",
        "Refusing to accept copy invoices or monthly supplier statements by email under any commercial circumstances.",
        "Paying all trade suppliers only once a year in a single lump-sum cheque on the final day of the financial year.",
        "Instructing the commercial bank to cancel all recurring monthly debit orders and EFT beneficiary profiles.",
    ]
    ans_idx = 0

    worked = (
        f"**Preventing Duplicate Supplier Payments ({biz})**\n\n"
        f"- **Vulnerability**: Suppliers often issue reminder copies or statements listing unpaid invoices. If an accounts clerk processes a copy as a new transaction, double payment occurs.\n"
        f"- **Preventative Controls**:\n"
        f"  1. **Immediate Cancellation**: Stamp invoices with a bold **'PAID'** stamp, noting EFT batch number, date, and authorizer initials.\n"
        f"  2. **Software Duplicate Blocking**: Modern ERP systems reject identical invoice numbers from the same supplier vendor master code.\n"
        f"  3. **Strict Creditors Reconciliation**: Monthly reconciliations highlight duplicate payments immediately."
    )

    hints = make_hints(
        "How do you physically and digitally mark a paper or electronic invoice so it cannot be paid a second time?",
        "Stamp it PAID with the payment reference, and use system checks to block duplicate invoice numbers.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz, supplier_name=supplier)
    return finish("43_preventing_duplicate_payments_to_trade_creditors", q_text, options, ans_idx, worked, hints, d_spec)


def arch_44(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """44: Preventing fictitious supplier fraud (ghost suppliers): independent vetting and master file authorization."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"A dishonest accounts clerk in **{biz}** created a **fictitious supplier profile ('ghost creditor')** in the accounting software "
        f"with their own personal bank details, and generated fake invoices for cleaning services. "
        f"Which internal governance control specifically prevents unauthorized creation or modification of creditor master files?"
    )

    options = [
        "Restricting creditor master file creation and bank account amendments to senior financial management with independent verification of supplier CIPC registration, tax clearance, and telephonic confirmation.",
        "Allowing all clerks unrestricted administrative access to edit supplier bank account numbers to speed up payments.",
        "Abolishing electronic banking transfers and paying all suppliers exclusively with untracked cash floats.",
        "Writing off all vendor discrepancies as miscellaneous operating expenses without audit.",
    ]
    ans_idx = 0

    worked = (
        f"**Preventing Ghost Creditor Fraud ({biz})**\n\n"
        f"- **Fraud Mechanism**: Rogue employees create a fake supplier or change a legitimate supplier's bank account details to their own personal account, funneling company cash.\n"
        f"- **Governance Safeguards**:\n"
        f"  1. **Strict Master File Access**: Only the Financial Director or Chief Accountant can create new vendors or alter banking details.\n"
        f"  2. **Call-Back Verification**: Independently phone the supplier using verified public telephone numbers (not the number on the invoice) to confirm bank details.\n"
        f"  3. **Audit Trail Exception Reports**: System automatically logs any change to creditor bank details and emails the owner/partners immediately."
    )

    hints = make_hints(
        "How do you stop an employee from putting their own bank account number into a supplier's file?",
        "Restrict access to change supplier bank details, and require independent verification and manager approval.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz)
    return finish("44_preventing_fictitious_ghost_supplier_fraud", q_text, options, ans_idx, worked, hints, d_spec)


def arch_45(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """45: Optimizing cash discounts: evaluating the effective annual interest rate of taking vs forfeiting settlement discounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    disc_pct = 5
    early_days = 10
    net_days = 30
    days_saved = net_days - early_days  # 20 days
    # Annualized approx rate: (disc_pct / (100 - disc_pct)) * (365 / days_saved)
    annual_rate = int(round((disc_pct / (100 - disc_pct)) * (365 / days_saved) * 100))

    q_text = (
        f"**{supplier}** offers credit terms of **'{disc_pct}/10 net 30'** to **{biz}** "
        f"(a {disc_pct}% cash discount if paid within 10 days, otherwise the full balance is due in 30 days). "
        f"If {biz} forfeits the discount and pays on Day 30, it is effectively borrowing money for {days_saved} days at an annualized cost of approximately **{annual_rate}% p.a.** "
        f"What should the financial manager do if the business's commercial bank overdraft rate is **12% p.a.**?"
    )

    options = [
        f"Use the bank overdraft at 12% to pay the supplier on Day 10: Earning an effective {annual_rate}% return exceeds the 12% borrowing cost, saving substantial business cash.",
        f"Delay payment until Day 60 to punish the supplier for offering confusing credit terms.",
        f"Forfeit the discount and pay on Day 30, because borrowing on overdraft is always disadvantageous regardless of interest rates.",
        f"Refuse to purchase from {supplier} and switch exclusively to cash purchases.",
    ]
    ans_idx = 0

    worked = (
        f"**Financial Evaluation of Cash Discounts ({biz})**\n\n"
        f"- **The Cost of Forfeiting Discount**:\n"
        f"  * By paying on Day 30 instead of Day 10, {biz} pays {disc_pct}% extra for just {days_saved} days of credit.\n"
        f"  * **Annualized Cost Formula**:\n"
        f"    $$\\text{{Annual Cost}} = \\frac{{{disc_pct}}}{{100 - {disc_pct}}} \\times \\frac{{365}}{{{days_saved}}} \\approx \\mathbf{{{annual_rate}\\%}} \\text{{ p.a.}}$$\n"
        f"- **Decision Logic**:\n"
        f"  * Cost of supplier credit: **{annual_rate}% p.a.**\n"
        f"  * Cost of bank overdraft: **12% p.a.**\n"
        f"  * **Recommendation**: Borrow on overdraft at 12% to capture the {annual_rate}% discount saving. Net benefit = ${annual_rate}\\% - 12\\% = {annual_rate - 12}\\%$ annual saving!"
    )

    hints = make_hints(
        "Is it better to pay a 12% bank overdraft interest rate to save a 5% discount in just 20 days (which annualizes to over 90%)?",
        "Yes, the annual return from early settlement discounts far exceeds typical bank borrowing interest rates.",
        worked,
    )

    d_spec = build_creditors_cycle_timeline_svg(r, firm_name=biz, supplier_name=supplier, discount_day=early_days, settlement_disc_pct=disc_pct)
    return finish("45_optimizing_cash_discounts_effective_annual_interest_rate", q_text, options, ans_idx, worked, hints, d_spec)


def arch_46(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """46: Managing supplier credit relationships and credit ratings."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Why is the prompt monthly reconciliation and accurate settlement of trade creditors essential for protecting **{biz}'s credit rating and supply chain continuity**?"
    )

    options = [
        "Unreconciled disputed balances lead suppliers to suspend credit lines ('stop-supply'), withhold critical raw materials, forfeit trade discounts, and report payment defaults to credit bureaus.",
        "Suppliers have the immediate legal power to liquidate partnerships without court intervention whenever an invoice is five days overdue.",
        "Credit ratings are used by SARS to calculate corporate income tax percentages.",
        "Paying creditors late is standard business practice that improves liquidity without any negative consequences.",
    ]
    ans_idx = 0

    worked = (
        f"**Strategic Supplier Relationship Management ({biz})**\n\n"
        f"- **Supply Chain Security**:\n"
        f"  * If creditors are not reconciled and paid accurately, suppliers place the account on **'Stop Supply'**.\n"
        f"  * Without inventory, trading halts and customer goodwill is destroyed.\n"
        f"- **Commercial Credit Standing**:\n"
        f"  * Credit agencies (e.g. TransUnion, Experian) track payment turnaround.\n"
        f"  * Poor payment discipline leads to lower credit limits, harsher trade terms (cash-on-delivery), and higher wholesale prices."
    )

    hints = make_hints(
        "What happens if a business continually argues with suppliers and delays payments?",
        "Suppliers stop delivering goods and damage the firm's commercial credit profile.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz)
    return finish("46_managing_supplier_credit_relationships_and_credit_ratings", q_text, options, ans_idx, worked, hints, d_spec)


def arch_47(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """47: Creditors age analysis as a tool to monitor supplier payment terms (30 days, 60 days, 90 days)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    total_cr = r.randint(150, 240) * 1000

    q_text = (
        f"How does the preparation and monthly review of a **Creditors Age Analysis** assist the financial manager of **{biz}** "
        f"in managing accounts payable of **{rand_fmt(total_cr)}**?"
    )

    options = [
        "It categorizes payables into time brackets (Current, 30 days, 60 days, 90+ days), identifying immediate payment priorities, preventing penalty interest on overdue accounts, and scheduling cash disbursements.",
        "It replaces the need for keeping a Creditors Ledger or compiling monthly reconciliations.",
        "It determines the depreciation expense deductible on delivery vehicles.",
        "It calculates the annual dividend yield payable to ordinary shareholders.",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors Age Analysis Management ({biz})**\n\n"
        f"- **Time Buckets**:\n"
        f"  * Current (0–30 days): Upcoming commitments.\n"
        f"  * 30–60 days: Maturing obligations requiring prompt settlement.\n"
        f"  * 60+ days: Overdue accounts at risk of penalty interest or credit suspension.\n"
        f"- **Working Capital Management**:\n"
        f"  * Synchronizes outgoing creditor disbursements with incoming debtor cash collections, avoiding overdraft penalties."
    )

    hints = make_hints(
        "How does breaking debt down into 30, 60, and 90 days help management plan payments?",
        "It highlights which bills are due immediately and helps prioritize cash flow to avoid penalties.",
        worked,
    )

    d_spec = build_creditors_cycle_timeline_svg(r, firm_name=biz)
    return finish("47_creditors_age_analysis_as_tool_to_monitor_supplier_terms", q_text, options, ans_idx, worked, hints, d_spec)


def arch_48(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """48: Independent supervisory review: internal auditor or financial manager reviewing and signing off monthly creditors recon."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"In **{biz}**, why is it an essential internal control for the **Financial Manager or Partner** "
        f"to independently review and formally sign off every monthly **Creditors Reconciliation Statement** prepared by accounting clerks?"
    )

    options = [
        "It ensures that reconciling items are not being rolled forward indefinitely to conceal unrecorded payments, unauthorized adjustments, or theft, and provides senior oversight before cash disbursements are authorized.",
        "It is required by the South African Police Service (SAPS) to verify monthly business turnover.",
        "It allows the financial manager to claim personal commission on supplier settlement discounts.",
        "It automatically authorizes the bank to increase the partnership's overdraft limit without collateral.",
    ]
    ans_idx = 0

    worked = (
        f"**Supervisory Sign-Off Control ({biz})**\n\n"
        f"- **The Control Objective**:\n"
        f"  * Accounts clerks may be tempted to force reconciliations by entering fictitious adjustments or leaving disputed items unresolved month after month.\n"
        f"- **Managerial Review Checklist**:\n"
        f"  1. Examine why items remain on the reconciliation statement for longer than 30 days.\n"
        f"  2. Verify that all Column A journal adjustments were actually posted to the General Ledger.\n"
        f"  3. Sign and date the reconciliation statement as proof of oversight."
    )

    hints = make_hints(
        "Why must a manager check and sign off on a clerk's reconciliation statement?",
        "To ensure errors aren't hidden, disputed items are actively chased, and cash payments are properly authorized.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz)
    return finish("48_independent_supervisory_review_of_monthly_creditors_recon", q_text, options, ans_idx, worked, hints, d_spec)


def arch_49(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """49: Diagnostic audit case: detecting duplicate invoice billing and unauthorized supplier price increases."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    price_diff = r.randint(15, 40) * 100

    q_text = (
        f"During creditors reconciliation in **{biz}**, an internal auditor notices that **{supplier}** billed an item at **R145 per unit** on their invoice and statement, "
        f"whereas the authorized Purchase Order approved by {biz}'s management specified an agreed contract price of **R125 per unit** (total unauthorized overcharge: **{rand_fmt(price_diff)}**). "
        f"What is the correct audit response?"
    )

    options = [
        f"Issue a Debit Note for {rand_fmt(price_diff)} in the CAJ (or enter as a debit claim on the Reconciliation Statement) and dispute the unauthorized price variance with {supplier} before paying.",
        f"Accept the price increase silently and adjust all previous years' purchase orders retroactively.",
        f"Pay the overcharge and write it off as an extraordinary loss in the Profit and Loss Account.",
        f"Cancel all trade relationships and file criminal fraud charges with SARS immediately.",
    ]
    ans_idx = 0

    worked = (
        f"**Audit Case: Unauthorized Price Markup ({biz} / {supplier})**\n\n"
        f"- **Three-Way Matching Defense**:\n"
        f"  * The Purchase Order constitutes a legally binding contract at R125/unit.\n"
        f"  * The supplier cannot unilaterally increase prices on the invoice without prior agreement.\n"
        f"- **Correct Procedure**:\n"
        f"  1. Issue a **Debit Note for {rand_fmt(price_diff)}** (or reduce payment by {rand_fmt(price_diff)}).\n"
        f"  2. Record the dispute on the **Creditors Reconciliation Statement**.\n"
        f"  3. Contact the supplier's sales representative with a copy of the agreed Purchase Order to demand a corrected Credit Note."
    )

    hints = make_hints(
        "If a supplier charges more than the price agreed on the purchase order, should you pay the difference?",
        "No, dispute the overcharge, issue a debit note, and adjust the reconciliation statement.",
        worked,
    )

    d_spec = build_three_way_match_procurement_svg(r, firm_name=biz, supplier_name=supplier)
    return finish("49_diagnostic_audit_case_detecting_supplier_overbilling", q_text, options, ans_idx, worked, hints, d_spec)


def arch_50(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """50: Comprehensive Creditors Reconciliation Master Case: analyzing source transactions, updating ledger and statement."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    supplier, _, _ = pick(r, SUPPLIER_NAMES)
    
    # Starting figures
    ledger_pre = r.randint(55, 80) * 1000
    stmt_pre = r.randint(65, 95) * 1000
    
    # Error 1: Invoice in CJ entered as 4,500 instead of 5,400 (understated in our books by 900 -> CL Cr +900)
    err_inv = 900
    # Error 2: Discount in CPJ omitted from our books (CL Dr -600)
    err_disc = 600
    # Corrected Ledger = ledger_pre + err_inv - err_disc
    corr_ledger = ledger_pre + err_inv - err_disc
    
    # Timing 1: Payment on 30th in CPJ not on statement (Recon Dr -15,000)
    timing_pay = 15000
    # Timing 2: Invoice on 29th in CJ not on statement (Recon Cr +8,000)
    timing_inv = 8000
    
    # Corrected Statement Recon = stmt_pre + timing_inv - timing_pay + supplier_err
    # Let supplier_err force balance:
    supplier_err = corr_ledger - (stmt_pre + timing_inv - timing_pay)

    q_text = (
        f"**Comprehensive Creditors Reconciliation Master Case ({biz})**:\n"
        f"On 31 October, the Creditors Ledger account of **{supplier}** reflects a balance of **{rand_fmt(ledger_pre)} (Credit)**, "
        f"while the monthly statement from {supplier} shows a balance of **{rand_fmt(stmt_pre)} (Debit)**.\n"
        f"Audit investigation reveals:\n"
        f"  1. An invoice was correctly billed by {supplier} as R5 400, but entered in {biz}'s CJ as R4 500 (understated by **R900**).\n"
        f"  2. An early settlement discount of **R600** granted by {supplier} was omitted from {biz}'s CPJ.\n\n"
        f"Calculate the **corrected balance in {supplier}'s account in the Creditors Ledger** (Column A) after these adjustments."
    )

    options = [
        f"{rand_fmt(corr_ledger)} (Credit): {rand_fmt(ledger_pre)} + R900 - R600.",
        f"{rand_fmt(corr_ledger + 600)} (Credit).",
        f"{rand_fmt(corr_ledger - 900)} (Credit).",
        f"{rand_fmt(ledger_pre + 1500)} (Credit).",
    ]
    ans_idx = 0

    worked = (
        f"**Comprehensive Creditors Reconciliation Schedule ({biz} / {supplier})**\n\n"
        f"1. **Adjustments in Creditor's Ledger (Column A - Our Books)**:\n"
        f"  * Preliminary Credit Balance: `{rand_fmt(ledger_pre)}`\n"
        f"  * Error 1 (Invoice understated in CJ): Credit with `+R900`\n"
        f"  * Error 2 (Discount omitted from CPJ): Debit with `-R600`\n"
        f"  * **Corrected Balance in Creditors Ledger**:\n"
        f"    `{rand_fmt(ledger_pre)} + R900 - R600 = \\mathbf{{{rand_fmt(corr_ledger)}}} \\text{{ (Credit)}}``\n\n"
        f"2. **Creditors Reconciliation Statement (Column B - Supplier Transit)**:\n"
        f"  * Reconciles external timing differences to agree perfectly with `{rand_fmt(corr_ledger)}`."
    )

    hints = make_hints(
        "Which errors belong in Column A (our books)?",
        f"Invoices understated in CJ increase our debt (+R900); discounts omitted in CPJ reduce our debt (-R600). Compute: {rand_fmt(ledger_pre)} + 900 - 600.",
        worked,
    )

    d_spec = build_creditors_reconciliation_bridge_svg(r, business_name=biz, supplier_name=supplier, ledger_bal=corr_ledger, stmt_bal=stmt_pre)
    return finish("50_comprehensive_creditors_reconciliation_master_case", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_26_50: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "26_settlement_discounts_claimed_not_yet_shown_on_statement": arch_26,
    "27_correction_of_supplier_errors_debited_with_another_clients_invoice": arch_27,
    "28_correction_of_supplier_errors_credited_with_another_clients_payment": arch_28,
    "29_correction_of_supplier_errors_duplicated_invoice_on_statement": arch_29,
    "30_balancing_creditors_reconciliation_statement_with_creditors_ledger": arch_30,
    "31_two_step_reconciliation_procedure_ledger_vs_recon_statement": arch_31,
    "32_classifying_transactions_into_column_a_vs_column_b": arch_32,
    "33_impact_of_ledger_corrections_on_creditors_control_account": arch_33,
    "34_adjusting_creditors_control_account_for_reconciliation_items": arch_34,
    "35_reconciling_adjusted_creditors_list_with_creditors_control_balance": arch_35,
    "36_accounting_equation_impact_of_creditors_reconciliation_adjustments": arch_36,
    "37_vat_implications_of_unrecorded_supplier_invoices": arch_37,
    "38_vat_implications_of_unrecorded_debit_notes_purchase_returns": arch_38,
    "39_reversing_settlement_discounts_claimed_when_payment_was_late": arch_39,
    "40_managing_disputed_items_on_supplier_statements": arch_40,
    "41_three_way_matching_procurement_internal_control_rule": arch_41,
    "42_segregation_of_duties_in_purchasing_and_disbursements": arch_42,
    "43_preventing_duplicate_payments_to_trade_creditors": arch_43,
    "44_preventing_fictitious_ghost_supplier_fraud": arch_44,
    "45_optimizing_cash_discounts_effective_annual_interest_rate": arch_45,
    "46_managing_supplier_credit_relationships_and_credit_ratings": arch_46,
    "47_creditors_age_analysis_as_tool_to_monitor_supplier_terms": arch_47,
    "48_independent_supervisory_review_of_monthly_creditors_recon": arch_48,
    "49_diagnostic_audit_case_detecting_supplier_overbilling": arch_49,
    "50_comprehensive_creditors_reconciliation_master_case": arch_50,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

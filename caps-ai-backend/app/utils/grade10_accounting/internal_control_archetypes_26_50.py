"""Grade 10 Accounting Term 2 Topic 2: Internal Control - Archetypes 26 to 50.

Grounding: curriculum_docs_auto/Accounting_Gr10/Term 2/01. Internal control.md
Subskills 26 to 50:
- 26 to 30: Cash Control Continued
  * 26: Petty cash imprest system (Fixed float amount, authorized vouchers with supporting slips)
  * 27: Cash float daily verification (Daily till float counts before trade begins)
  * 28: Safe custody and cash-in-transit (Drop safes, delay time-locks, armed CIT services)
  * 29: Bank reconciliation detective control (Monthly independent reconciliation by non-cashier)
  * 30: Surprise unannounced cash counts (Unannounced inspection of registers and petty cash box)
- 31 to 40: Debtors & Creditors Controls
  * 31: Debtors credit vetting and screening (Credit bureau checks, trade references)
  * 32: Debtors credit limits and payment terms (Enforcing limits, strict 30-day terms)
  * 33: Monthly debtor statement dispatch (Timely mailing/emailing to enable prompt verification)
  * 34: Debtors age analysis monitoring (Tracking Current, 30d, 60d, 90d, 120+ days)
  * 35: Debt collection procedures and penalties (Reminders, letters of demand, interest, attorneys)
  * 36: Prompt settlement discount incentives (Offering 5-10% discount for settlement in 10-14 days)
  * 37: Creditor procurement vetting (Approved supplier list, competitive bidding/quotes)
  * 38: Three-way matching control (Verifying Purchase Order, Goods Received Note, Supplier Invoice)
  * 39: Monthly creditor statement reconciliation (Reconciling supplier statement against Creditors Ledger)
  * 40: Optimizing creditor settlement discounts (Securing early payment discounts while managing cash)
- 41 to 50: Fixed Assets, Consumables & Systems Governance
  * 41: Fixed Asset Register maintenance (Serial numbers, location, purchase date, cost, depreciation rate)
  * 42: Physical asset tagging and verification (Barcode/RFID tagging, physical count against register)
  * 43: Asset maintenance and servicing (Preserving operating capacity and vehicle roadworthiness)
  * 44: Asset disposal authorization (Formal management approval for scrapping/trade-in)
  * 45: Fixed asset insurance coverage (Adequate coverage for land, buildings, vehicles, equipment)
  * 46: Consumable stores control (Stationery, fuel, cleaning requisitions, preventing waste)
  * 47: Information technology controls (Strong passwords, role-based user access, MFA)
  * 48: Automated data backups (Daily cloud backups, offsite disaster recovery planning)
  * 49: Internal audit function (Independent operational reviews, surprise checks, compliance)
  * 50: Comprehensive diagnostic control audit (Identifying multi-area weaknesses & remediation)
"""

from __future__ import annotations
import random
from typing import Any, Dict, List

from .internal_control_common import (
    BUSINESS_NAMES,
    OWNER_NAMES,
    EMPLOYEE_NAMES,
    PRODUCT_NAMES,
    QItem,
    T,
    pick,
    finish,
    rand_fmt,
    build_control_process_cycle_svg,
    build_separation_of_duties_matrix_svg,
    build_three_way_match_flowchart_svg,
    build_cash_control_architecture_svg,
    build_debtor_age_analysis_svg,
)


# ============================================================================
# ARCHETYPES 26–30: CASH CONTROL CONTINUED
# ============================================================================

def archetype_26_petty_cash_imprest(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    float_amt = r.choice([2000, 2500, 3000, 3500])
    spent_amt = r.randint(1200, float_amt - 400)
    remaining = float_amt - spent_amt
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"{biz} maintains a petty cash imprest system with an established float of {rand_fmt(float_amt)}. "
        f"At month-end, verified petty cash vouchers total {rand_fmt(spent_amt)}, leaving {rand_fmt(remaining)} in the cash box.\n\n"
        f"Under the Imprest System, which restorative action must the chief accountant execute?"
    )
    correct = (
        f"Issue an EFT or cheque payment for exactly {rand_fmt(spent_amt)} to reimburse the petty cashier, "
        f"restoring the cash float precisely to its agreed level of {rand_fmt(float_amt)}."
    )
    distractors = [
        f"Deposit {rand_fmt(remaining)} into the commercial bank and reduce the official float to zero.",
        f"Issue an EFT for {rand_fmt(float_amt)} to create a double float of {rand_fmt(float_amt * 2)}.",
        f"Transfer {rand_fmt(spent_amt)} directly to the owner's personal drawings account.",
    ]
    expl = (
        f"Under the Imprest System, the petty cashier is reimbursed for the exact total amount spent ({rand_fmt(spent_amt)}), "
        f"which brings the physical cash remaining ({rand_fmt(remaining)}) plus the reimbursement ({rand_fmt(spent_amt)}) "
        f"back to the fixed float ({rand_fmt(float_amt)})."
    )
    hint = "The Imprest System reimburses the exact amount spent so the float returns to its agreed baseline."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 26, "26_cash_petty_cash_imprest_system", item, "mcq", ["petty_cash_imprest"])


def archetype_27_cash_float_daily_verification(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cashier = pick(r, EMPLOYEE_NAMES)
    float_val = r.choice([500, 750, 1000, 1200])
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"Each morning before opening doors at {biz}, {cashier} is issued a cash float of {rand_fmt(float_val)} "
        f"to provide change for cash-paying customers.\n\n"
        f"Which internal control procedure must {cashier} follow before ringing up the first customer transaction?"
    )
    correct = (
        f"Count the float coins and notes in the presence of the supervisor, sign a float handover acknowledgement, "
        f"and verify that the opening drawer contains exactly {rand_fmt(float_val)}."
    )
    distractors = [
        "Take R200 from the float to buy breakfast and replace it later from the day's takings.",
        "Mix the float with unbanked sales takings left over from the previous week's trading.",
        "Store the cash float in an unlocked desk drawer while leaving the till unattended.",
    ]
    expl = (
        "Verifying the float count in the supervisor's presence and signing a handover slip establishes clear accountability. "
        "If a discrepancy is discovered at the close of trading, neither party can claim the starting float was incorrect."
    )
    hint = "Establishing joint verification and written sign-off at the start of trade fixes accountability."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 27, "27_cash_float_daily_verification", item, "mcq", ["till_float_verification"])


def archetype_28_cash_safe_custody_transit(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"{biz} accumulates substantial cash receipts during extended evening trading hours after commercial banks close.\n\n"
        f"Which combination of security controls protects overnight cash and transit to the bank?"
    )
    correct = (
        "Deposit cash immediately into a tamper-proof drop safe fitted with a delayed time-lock, and utilize "
        "an armed Cash-in-Transit (CIT) security service for bank transport."
    )
    distractors = [
        "Instruct the junior cashier to carry the cash takings home overnight in an ordinary plastic shopping bag.",
        "Hide cash envelopes under the spare tyres of delivery vans parked outside the warehouse.",
        "Leave the cash drawer open overnight with cash notes visible to show there is no safe to burglarize.",
    ]
    expl = (
        "Safeguarding physical cash requires drop safes (where staff drop cash envelopes without having the key to open the safe), "
        "delayed time-locks to prevent armed robbery, and accredited CIT armed escorts for bank deposits."
    )
    hint = "Drop safes prevent staff from accessing stored money, while CIT services protect cash during transit."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 28, "28_cash_safe_custody_and_transit", item, "mcq", ["cash_safe_custody"])


def archetype_29_bank_reconciliation_detective(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"At {biz}, management requires that a monthly Bank Reconciliation Statement be prepared promptly upon receipt "
        f"of the commercial bank statement.\n\n"
        f"Why is monthly bank reconciliation classified as an indispensable 'detective' internal control?"
    )
    correct = (
        "It independently compares internal records (Cash Receipts Journal and Cash Payments Journal) against third-party "
        "bank transactions, detecting unauthorized withdrawals, omitted deposits, and fraudulent manipulations."
    )
    distractors = [
        "It eliminates the need to pay bank charges and overdraft interest to the commercial bank.",
        "It automatically authorizes the business to issue cheques without maintaining funds in the account.",
        "It guarantees that debtors will settle their monthly accounts within 7 trading days.",
    ]
    expl = (
        "Bank reconciliation is an independent detective control. By matching the bank statement (external proof) against "
        "the CRJ and CPJ (internal books), management uncovers missing deposits, unauthorized bank debits, or bookkeeping errors."
    )
    hint = "Reconciliation compares internal books against external bank records to uncover discrepancies."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 29, "29_cash_bank_reconciliation_detective_control", item, "mcq", ["bank_reconciliation_control"])


def archetype_30_surprise_cash_counts(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_cash_control_architecture_svg(r)

    q_text = (
        f"The internal auditor at {biz} conducts unannounced, surprise cash counts of till drawers and the petty cash box "
        f"at irregular intervals.\n\n"
        f"Why are surprise cash counts more effective in deterring fraud than scheduled, pre-announced audits?"
    )
    correct = (
        "They prevent dishonest personnel from temporarily borrowing cash takings or borrowing external funds "
        "to conceal shortages immediately before a scheduled inspection."
    )
    distractors = [
        "They allow auditors to seize all cash in the enterprise and transfer it into personal private accounts.",
        "They eliminate the requirement to maintain source documents and petty cash vouchers.",
        "They exempt the business from keeping a Cash Receipts Journal during peak retail periods.",
    ]
    expl = (
        "When audits are predictable, staff can hide cash deficits by temporarily replacing stolen money with personal funds "
        "or borrowing from other registers (teeming and lading). Surprise counts catch operational reality as it is."
    )
    hint = "Unannounced surprise inspections catch unauthorized cash borrowing that would otherwise be concealed."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 30, "30_cash_surprise_unannounced_cash_counts", item, "mcq", ["surprise_cash_counts"])


# ============================================================================
# ARCHETYPES 31–40: DEBTORS & CREDITORS CONTROLS
# ============================================================================

def archetype_31_debtors_credit_vetting(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    applicant = pick(r, OWNER_NAMES)
    diag = build_debtor_age_analysis_svg(r, 60000, 25000, 10000, 4000, 1000)

    q_text = (
        f"A new retail customer, {applicant}, applies to open a {rand_fmt(50000)} monthly credit trading account at {biz}.\n\n"
        f"Which credit vetting protocol must the credit manager complete before approving the account?"
    )
    correct = (
        "Verify identity and commercial registration, obtain a registered credit bureau score, contact trade references "
        "regarding payment reliability, and assess bank statements to confirm debt-servicing capacity."
    )
    distractors = [
        "Approve the credit facility immediately based on a verbal conversation and a warm handshake.",
        "Grant credit only if the applicant agrees to pay an upfront cash bribe to the credit controller.",
        "Refuse credit to all customers under all circumstances and conduct business exclusively in cash.",
    ]
    expl = (
        "Rigorous credit vetting requires objective verification: credit bureau checks, trade references from existing suppliers, "
        "and evaluating bank statements. This ensures credit is granted only to creditworthy clients with proven payment ability."
    )
    hint = "Credit vetting requires formal credit bureau scoring, trade references, and financial assessment."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 31, "31_debtors_credit_vetting_and_screening", item, "mcq", ["credit_vetting"])


def archetype_32_debtors_credit_limits_terms(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    limit_val = r.choice([20000, 30000, 40000, 50000])
    curr_balance = limit_val - r.randint(1000, 3000)
    order_val = r.randint(8000, 15000)
    diag = build_debtor_age_analysis_svg(r, 45000, 20000, 8000, 3000, 1000)

    q_text = (
        f"A debtor at {biz} has an approved credit limit of {rand_fmt(limit_val)} and an outstanding balance of {rand_fmt(curr_balance)}. "
        f"The debtor submits a new purchase order for {rand_fmt(order_val)} on credit.\n\n"
        f"How must the dispatch and credit departments handle this order?"
    )
    correct = (
        f"Place the order on hold; the new order would increase the balance to {rand_fmt(curr_balance + order_val)}, "
        f"exceeding the {rand_fmt(limit_val)} limit; require a cash payment before releasing goods."
    )
    distractors = [
        f"Dispatch the goods immediately and increase the debtor's credit limit to {rand_fmt(100000)} without checking.",
        "Cancel all previous invoices and grant the debtor free merchandise to maintain friendly relations.",
        "Debit Trading Stock and Credit Bank for the order amount without recording the sale.",
    ]
    expl = (
        f"Enforcing credit limits is a vital preventive control. Releasing the order would push the debt to "
        f"{rand_fmt(curr_balance + order_val)}, exceeding the {rand_fmt(limit_val)} limit. Goods must not be dispatched "
        f"until the debtor settles existing debt."
    )
    hint = "Never dispatch credit orders that cause a debtor to exceed their formally approved credit limit."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 32, "32_debtors_setting_credit_limits_and_terms", item, "mcq", ["credit_limits"])


def archetype_33_debtors_monthly_statements(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_debtor_age_analysis_svg(r, 70000, 30000, 12000, 5000, 2000)

    q_text = (
        f"{biz} emails detailed monthly statements of account to all credit customers within two days of month-end.\n\n"
        f"What is the primary internal control objective of dispatching prompt monthly debtor statements?"
    )
    correct = (
        "It provides debtors with an itemized record of invoices, returns, payments, and balances due, "
        "facilitating prompt dispute resolution and accelerating timely cash collections."
    )
    distractors = [
        "It legally transfers ownership of the customer's private residence to the trading enterprise.",
        "It acts as a substitute for entering sales transactions into the Debtors Journal.",
        "It allows the enterprise to conceal unrecorded cash takings from external tax authorities.",
    ]
    expl = (
        "Prompt debtor statements notify customers of their exact debt, itemize recent transactions, and allow errors "
        "or disputed invoices to be resolved quickly before debts become overdue."
    )
    hint = "Statements allow customers to verify charges, identify errors, and settle accounts on time."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 33, "33_debtors_monthly_statement_dispatch", item, "mcq", ["debtor_statements"])


def archetype_34_debtors_age_analysis_monitoring(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    cur = r.randint(40, 70) * 1000
    d30 = r.randint(20, 35) * 1000
    d60 = r.randint(10, 20) * 1000
    d90 = r.randint(5, 12) * 1000
    d120 = r.randint(3, 8) * 1000
    diag = build_debtor_age_analysis_svg(r, cur, d30, d60, d90, d120)

    q_text = (
        f"Management at {biz} reviews the monthly Debtors Age Analysis report.\n\n"
        f"Which operational action is prompted when accounts advance into the 90-day and 120+ day categories?"
    )
    correct = (
        "Immediately freeze credit facilities, issue final demand letters, levy overdue penalty interest, "
        "and refer uncollectible accounts to credit recovery attorneys."
    )
    distractors = [
        "Offer the defaulting debtors additional credit bonuses and double their credit lines.",
        "Erase the debtors' names from the books and write off the balances without investigating recovery options.",
        "Pay the debtors a monthly cash reward for maintaining overdue accounts.",
    ]
    expl = (
        "A Debtors Age Analysis groups outstanding balances into aging categories (Current, 30d, 60d, 90d, 120d+). "
        "When accounts enter 90+ days, the default risk is severe: credit must be frozen, interest charged, and legal recovery initiated."
    )
    hint = "Overdue accounts in high aging brackets require immediate credit suspension and aggressive debt collection."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 34, "34_debtors_age_analysis_monitoring", item, "mcq", ["debtor_age_analysis"])


def archetype_35_debtors_collection_penalties(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    debtor = pick(r, OWNER_NAMES)
    overdue_amt = r.randint(15, 30) * 1000
    int_rate = r.choice([1.5, 2.0, 2.5])
    monthly_int = int(round(overdue_amt * (int_rate / 100)))
    diag = build_debtor_age_analysis_svg(r, 50000, 22000, 9000, overdue_amt, 2000)

    q_text = (
        f"Debtor {debtor} owes {rand_fmt(overdue_amt)}, which is 60 days overdue at {biz}. "
        f"Under the signed credit agreement, management charges interest at {int_rate}% per month on overdue balances "
        f"({rand_fmt(monthly_int)} interest).\n\n"
        f"How is this interest transaction recorded in the General Ledger of {biz}?"
    )
    correct = (
        f"Debit Debtors Control (Asset) {rand_fmt(monthly_int)} and Credit Interest Income (Nominal Income) {rand_fmt(monthly_int)}, "
        f"and debit {debtor}'s account in the Debtors Ledger."
    )
    distractors = [
        f"Debit Bank {rand_fmt(monthly_int)} and Credit Interest Expense {rand_fmt(monthly_int)}.",
        f"Debit Interest Income {rand_fmt(monthly_int)} and Credit Debtors Control {rand_fmt(monthly_int)}.",
        f"Debit Drawings {rand_fmt(monthly_int)} and Credit Trading Stock {rand_fmt(monthly_int)}.",
    ]
    expl = (
        f"Charging interest increases the amount owed by the customer (Debit Debtors Control / debtor's personal account) "
        f"and generates operating revenue for the enterprise (Credit Interest Income)."
    )
    hint = "Interest charged on an overdue account increases the debtor asset and increases interest revenue."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 35, "35_debtors_collection_procedures_and_penalties", item, "mcq", ["debtor_penalties"])


def archetype_36_debtors_settlement_discounts(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    disc_pct = r.choice([5, 8, 10])
    diag = build_debtor_age_analysis_svg(r, 65000, 28000, 11000, 4000, 1500)

    q_text = (
        f"{biz} offers credit customers terms of '2/10 net 30', meaning customers earn a {disc_pct}% cash settlement discount "
        f"if an invoice is fully settled within 10 days of statement date.\n\n"
        f"Why does management intentionally offer settlement discounts despite receiving less money than the invoice face value?"
    )
    correct = (
        "It accelerates cash inflows, reduces bad debt exposure, and minimizes debtor collection costs, "
        "allowing the business to reinvest cash into trading operations faster."
    )
    distractors = [
        "It forces the commercial bank to cancel the enterprise's monthly bank charges.",
        "It legally transfers responsibility for paying sales taxes to the customer's family members.",
        "It eliminates the need to prepare a Trial Balance at the end of the trading period.",
    ]
    expl = (
        "Early settlement discounts incentivize debtors to pay promptly. Receiving funds quickly reduces the risk of bad debts, "
        "curtails expensive collection procedures, and boosts working capital liquidity."
    )
    hint = "Early settlement discounts accelerate cash collections and reduce default risks."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 36, "36_debtors_prompt_settlement_discounts", item, "mcq", ["settlement_discount_debtors"])


def archetype_37_creditors_procurement_vetting(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_three_way_match_flowchart_svg(r)

    q_text = (
        f"{biz} is reviewing its procurement guidelines for purchasing warehouse inventory and supplies.\n\n"
        f"Which internal control procedure prevents purchasing staff from ordering goods from overpriced "
        f"or fictitious supplier companies?"
    )
    correct = (
        "Maintain an officially approved vendor list, require at least three independent competitive price quotations "
        "for major purchases, and mandate senior manager sign-off on Purchase Requisitions."
    )
    distractors = [
        "Allow each employee to purchase goods from any supplier and pay cash without keeping receipts.",
        "Award all supply contracts exclusively to close relatives of warehouse staff without price comparison.",
        "Place procurement orders verbally over social media without maintaining formal records.",
    ]
    expl = (
        "Effective procurement control mandates an approved supplier database, competitive bidding (obtaining multiple quotes), "
        "and written purchase requisitions approved by department heads before orders are committed."
    )
    hint = "Competitive quotations and approved supplier lists ensure competitive pricing and prevent corrupt purchasing."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 37, "37_creditors_supplier_procurement_vetting", item, "mcq", ["procurement_controls"])


def archetype_38_three_way_matching(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_three_way_match_flowchart_svg(r)

    q_text = (
        f"In the accounts payable department at {biz}, clerks perform a mandatory 'Three-Way Match' before releasing "
        f"payments to suppliers.\n\n"
        f"Which three source documents must agree in terms of items, quantities, prices, and terms?"
    )
    correct = (
        "1. The original Purchase Order (PO), 2. The warehouse Goods Received Note (GRN), and 3. The Supplier's Invoice."
    )
    distractors = [
        "1. The Cash Register Tape, 2. The Petty Cash Voucher, and 3. The Bank Deposit Slip.",
        "1. The Owner's ID Document, 2. The Vehicle Logbook, and 3. The Municipal Water Bill.",
        "1. The Trial Balance, 2. The Statement of Financial Position, and 3. The Annual Report.",
    ]
    expl = (
        "The three-way match compares: 1. Purchase Order (what was authorized), 2. Goods Received Note (what was physically delivered), "
        "and 3. Supplier Invoice (what is being billed). Only when all three agree can payment be safely released."
    )
    hint = "Look for the procurement trio: Purchase Order, Goods Received Note, and Supplier Invoice."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 38, "38_creditors_three_way_matching_control", item, "mcq", ["three_way_matching"])


def archetype_39_creditors_statement_reconciliation(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_three_way_match_flowchart_svg(r)

    q_text = (
        f"At the end of each month, {biz} receives a monthly statement of account from its major merchandise supplier.\n\n"
        f"Why must the accounts clerk reconcile the supplier's statement against the supplier's account in the Creditors Ledger?"
    )
    correct = (
        "To identify discrepancies such as unrecorded returns, omitted trade discounts, disputed pricing, or payments "
        "made in transit before releasing subsequent payments."
    )
    distractors = [
        "To calculate the personal income tax liability of the supplier's managing director.",
        "To transfer ownership of the supplier's delivery vehicles to the sole trader.",
        "To replace the requirement of recording purchases in the Creditors Journal.",
    ]
    expl = (
        "Reconciling creditor statements verifies accuracy: payments made by the business may still be in transit, "
        "goods returned on Debit Notes may not yet be credited, or invoices may contain incorrect prices. Resolving these protects funds."
    )
    hint = "Reconciliation verifies whether the supplier's record matches the internal Creditors Ledger account."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 39, "39_creditors_monthly_statement_reconciliation", item, "mcq", ["creditors_reconciliation"])


def archetype_40_creditors_settlement_discounts(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    inv_amt = r.choice([40000, 50000, 60000, 80000])
    disc_rate = r.choice([3, 5])
    savings = int(inv_amt * (disc_rate / 100))
    net_pay = inv_amt - savings
    diag = build_three_way_match_flowchart_svg(r)

    q_text = (
        f"{biz} receives an invoice for {rand_fmt(inv_amt)} from a supplier offering a {disc_rate}% discount for settlement "
        f"within 14 days ({rand_fmt(savings)} savings; net payable: {rand_fmt(net_pay)}).\n\n"
        f"How should management balance taking creditor discounts against managing enterprise cash flow?"
    )
    correct = (
        f"Settle the invoice within 14 days to capture the {rand_fmt(savings)} discount (reducing purchase cost), "
        f"provided doing so does not force the enterprise into an expensive, unbudgeted bank overdraft."
    )
    distractors = [
        "Refuse all supplier discounts because receiving discounts is considered bad business etiquette in South Africa.",
        f"Pay {rand_fmt(inv_amt * 2)} immediately to gain favor with the supplier's warehouse staff.",
        "Withhold payment for 180 days until the supplier is forced into corporate bankruptcy.",
    ]
    expl = (
        f"Settlement discounts offer substantial annualized savings ({rand_fmt(savings)} off {rand_fmt(inv_amt)}). "
        f"Management should capture discounts whenever cash balances allow, ensuring liquidity remains sufficient for operational payroll."
    )
    hint = "Settlement discounts reduce expenditure, but must be timed to protect cash liquidity."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 40, "40_creditors_optimizing_settlement_discounts", item, "mcq", ["creditor_discounts"])


# ============================================================================
# ARCHETYPES 41–50: FIXED ASSETS, CONSUMABLES & SYSTEMS GOVERNANCE
# ============================================================================

def archetype_41_fixed_asset_register(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} owns delivery vehicles, computers, and store fittings.\n\n"
        f"Which operational record is essential for exercising internal control over tangible fixed assets?"
    )
    correct = (
        "A detailed Fixed Asset Register (FAR) recording each asset's description, unique serial/asset tag number, "
        "location, responsible employee, purchase date, cost price, depreciation rate, and accumulated depreciation."
    )
    distractors = [
        "A casual handwritten notebook listing only the total purchase price of all equipment combined.",
        "An advertising brochure illustrating new equipment models available on the international market.",
        "A collection of fuel slips kept in the delivery driver's vehicle glove compartment.",
    ]
    expl = (
        "A Fixed Asset Register records granular individual asset information: serial numbers, location, cost, and depreciation. "
        "This register enables management to track physical custody, calculate depreciation accurately, and prevent asset loss."
    )
    hint = "The Fixed Asset Register maintains itemized records of every individual capital asset owned."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 41, "41_fixed_assets_register_maintenance", item, "mcq", ["fixed_asset_register"])


def archetype_42_fixed_assets_physical_tagging(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"Management at {biz} requires all newly acquired computers, office furniture, and machinery to be tagged.\n\n"
        f"Why is affixing tamper-evident barcode or RFID asset tags a vital internal control measure?"
    )
    correct = (
        "It facilitates rapid, reliable physical verification of assets against the Fixed Asset Register and deters "
        "unauthorized removal, asset swapping, or personal theft of business property."
    )
    distractors = [
        "It increases the market selling price of second-hand furniture by 50% immediately upon purchase.",
        "It automatically deducts depreciation expenses from the customer's monthly accounts.",
        "It legally prevents the South African Revenue Service from inspecting company financial books.",
    ]
    expl = (
        "Asset tags uniquely identify each asset. Physical periodic audits can scan tags against the register to confirm that "
        "assets are present, properly located, and have not been swapped with older, broken personal equipment."
    )
    hint = "Unique asset tags facilitate verification counts and deter asset theft or unauthorized swapping."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 42, "42_fixed_assets_physical_tagging_and_verification", item, "mcq", ["asset_tagging"])


def archetype_43_fixed_assets_maintenance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"{biz} operates a fleet of five delivery vehicles.\n\n"
        f"Why is implementing a strict, scheduled preventative vehicle maintenance program an internal control necessity?"
    )
    correct = (
        "It prevents costly mechanical breakdowns, extends the operational lifespan of the vehicles, preserves residual "
        "resale value, and ensures roadworthiness and safety compliance."
    )
    distractors = [
        "It guarantees that vehicles will never consume fuel during long-distance delivery trips.",
        "It allows the enterprise to record routine oil changes as capital additions in the Balance Sheet.",
        "It exempts the enterprise from paying municipal licensing and vehicle registration fees.",
    ]
    expl = (
        "Preventative maintenance preserves capital assets. Regular servicing prevents major catastrophic breakdowns, "
        "curtails expensive emergency repairs, extends useful economic lifespan, and maintains driver safety."
    )
    hint = "Regular servicing prevents expensive mechanical failure and preserves capital asset value."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 43, "43_fixed_assets_maintenance_and_servicing", item, "mcq", ["asset_maintenance"])


def archetype_44_fixed_assets_disposal_authorization(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"A workshop manager at {biz} wishes to scrap a damaged piece of machinery and sell the metal parts to a scrap dealer.\n\n"
        f"Which internal control authorization protocol must be executed before the asset can be removed from premises?"
    )
    correct = (
        "Complete a formal Asset Disposal Requisition detailing asset tag, carrying value, and disposal reason, "
        "and obtain written authorization from the owner or senior management before releasing the asset."
    )
    distractors = [
        "Allow the workshop manager to remove the asset immediately and pocket the cash scrap proceeds personally.",
        "Leave the asset outside the building gate at night so that anyone passing by can take it.",
        "Alter the general ledger by deleting the machinery account without managerial knowledge.",
    ]
    expl = (
        "Asset disposal requires formal authorization. Without senior management sign-off on disposal forms, employees could "
        "fictitiously declare fully functional assets as 'broken' or 'scrapped' and steal or sell them for personal gain."
    )
    hint = "Formal written managerial approval is required before any capital asset can be scrapped or sold."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 44, "44_fixed_assets_disposal_authorization", item, "mcq", ["asset_disposal_controls"])


def archetype_45_fixed_assets_adequate_insurance(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    fleet_val = r.randint(4, 8) * 100000
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} owns land, buildings, and delivery vehicles valued at {rand_fmt(fleet_val)}.\n\n"
        f"What is the internal control risk of under-insuring fixed assets or failing to update insurance replacement values annually?"
    )
    correct = (
        "In the event of fire, storm, or catastrophic disaster, the insurance average clause will penalize the payout, "
        "leaving the enterprise without sufficient capital to rebuild or replace essential operating infrastructure."
    )
    distractors = [
        "The commercial bank will immediately freeze customer savings accounts across the province.",
        "The South African Revenue Service will double the Value Added Tax rate charged to retail consumers.",
        "The enterprise will be forbidden from employing delivery drivers under national transport regulations.",
    ]
    expl = (
        "Under-insurance exposes the business to catastrophic risk. If assets are insured below their true replacement cost, "
        "insurers invoke the average condition, paying only a fraction of any claim, potentially bankrupting the business."
    )
    hint = "Failing to update insurance replacement values leaves the business financially exposed after disasters."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 45, "45_fixed_assets_adequate_insurance", item, "mcq", ["asset_insurance"])


def archetype_46_consumable_stores_controls(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"At {biz}, expenses for consumable goods (stationery, cleaning chemicals, packaging supplies, and fuel) "
        f"have risen sharply over the past semester.\n\n"
        f"Which internal control measures should management institute to eliminate waste and pilferage of consumable goods?"
    )
    correct = (
        "Appoint a single designated storekeeper, keep consumables in a locked storeroom, require authorized internal "
        "requisition notes for all issues, and conduct regular physical counts of consumable stores on hand."
    )
    distractors = [
        "Leave all stationery cartons and cleaning chemicals in open hallways for staff to take whenever they want.",
        "Stop buying printer paper and cleaning supplies entirely, forcing staff to bring their own supplies.",
        "Charge employees a cash fee every time they drink a glass of municipal tap water at work.",
    ]
    expl = (
        "Consumable stores (stationery, cleaning materials, fuel) are easily pilfered if left uncontrolled. A designated "
        "custodian, locked storage, formal written requisitions, and count records curb waste and theft."
    )
    hint = "Appointing a storekeeper, requiring written requisitions, and maintaining locked stores protects consumables."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 46, "46_consumable_goods_stores_control", item, "mcq", ["consumables_control"])


def archetype_47_it_security_passwords_roles(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"{biz} utilizes computerized accounting software to maintain journals, ledgers, and financial records.\n\n"
        f"Which information technology internal control ensures that employees can only access data appropriate to their job duties?"
    )
    correct = (
        "Role-based user access permissions enforced through unique individual usernames, complex passwords, and multi-factor authentication (MFA)."
    )
    distractors = [
        "Configuring all computers to use an identical administrator password shared with all staff members.",
        "Disabling password protection on all terminals so that employees can switch workstations without logging in.",
        "Allowing cashiers to freely edit and delete past transaction records in the General Ledger.",
    ]
    expl = (
        "Role-based permissions ensure that staff only have access to functions necessary for their role (e.g. cashiers capture sales "
        "but cannot alter ledger entries or delete invoices). Individual login credentials ensure auditable accountability."
    )
    hint = "Role-based access and individual secure credentials restrict unauthorized data access and modification."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 47, "47_it_controls_passwords_and_permissions", item, "mcq", ["it_access_controls"])


def archetype_48_it_automated_data_backups(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"{biz} stores all accounting ledgers, debtor files, and inventory records digitally on its primary server.\n\n"
        f"Which backup procedure provides the most robust protection against ransomware, server hardware failure, or office fire?"
    )
    correct = (
        "Perform automated daily incremental backups with encrypted offsite cloud storage, supplemented by periodic "
        "restoration tests to verify data recoverability."
    )
    distractors = [
        "Copy files onto an unencrypted USB flash drive once every two years and leave it next to the server.",
        "Print out every computer screen by hand on dot-matrix printer paper and store the paper under the office kettle.",
        "Assume that computer hard drives never fail and delete all historical financial records at the end of each week.",
    ]
    expl = (
        "Digital financial records must be safeguarded with automated daily backups stored offsite (or in secure cloud repositories). "
        "Conducting periodic test restores ensures that in the event of hardware disaster or cyberattack, records can be restored quickly."
    )
    hint = "Automated offsite/cloud backups and regular test restorations ensure complete disaster recovery."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 48, "48_it_controls_automated_data_backups", item, "mcq", ["data_backups"])


def archetype_49_internal_audit_reviews(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    diag = build_control_process_cycle_svg(r)

    q_text = (
        f"Management at {biz} appoints an independent internal compliance officer to audit operational workflows.\n\n"
        f"What is the primary role of the internal audit function in supporting internal control?"
    )
    correct = (
        "To objectively examine and evaluate whether existing internal control measures are operating effectively in practice, "
        "identify emerging compliance risks, and recommend improvements."
    )
    distractors = [
        "To take over daily sales cashier duties whenever regular retail cashiers take tea breaks.",
        "To replace the sole proprietor as the legal owner of all business trading profits.",
        "To issue marketing advertisements in local newspapers promoting new merchandise discounts.",
    ]
    expl = (
        "The internal audit function acts as an ongoing appraisal mechanism. Auditors independently test whether employees follow "
        "prescribed control policies, identify control failures, and suggest operational refinements."
    )
    hint = "Internal audit evaluates whether control procedures are being followed effectively and recommends enhancements."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 49, "49_internal_audit_independent_reviews", item, "mcq", ["internal_audit"])


def archetype_50_comprehensive_diagnostic_audit(seed: int, mode: str = "compound") -> Dict[str, Any]:
    r = random.Random(seed)
    biz = pick(r, BUSINESS_NAMES)
    owner = pick(r, OWNER_NAMES)
    cashier = pick(r, EMPLOYEE_NAMES)
    diag = build_separation_of_duties_matrix_svg(r)

    q_text = (
        f"A comprehensive internal control diagnostic review of {biz} uncovers the following situation:\n"
        f"- Cashier {cashier} collects cash from customers, issues informal handwritten receipts only upon request, "
        f"pays small delivery expenses directly from the cash drawer, and balances the till alone at night without supervision.\n\n"
        f"Which set of immediate remedial actions must {owner} mandate to establish sound internal control?"
    )
    correct = (
        "1. Require pre-numbered receipts/till slips for all sales; 2. Strictly prohibit paying expenses out of unbanked till receipts; "
        "3. Enforce 100% daily banking intact; 4. Require joint supervisor till reconciliations and independent bank reconciliations."
    )
    distractors = [
        "1. Increase the cashier's daily cash float; 2. Stop using cash registers; 3. Cease preparing bank deposit slips.",
        "1. Dismiss all retail customers who request till slips; 2. Allow any employee to take money from the till for personal loans.",
        "1. Write off all future cash receipts as bad debts; 2. Instruct the cashier to deposit takings into a personal savings account.",
    ]
    expl = (
        "The diagnostic reveals multiple severe breaches: failure to issue receipts, paying expenses from unbanked takings, "
        "lack of segregation, and absence of independent till reconciliation. Implementing immediate till slips, intact banking, "
        "and supervisory oversight restores control."
    )
    hint = "Enforce immediate source documents, 100% intact banking, and supervisory reconciliation to restore control."
    item = T(q_text, correct, distractors, expl, hint, diagram_spec=diag)
    return finish(seed, 50, "50_comprehensive_diagnostic_control_audit", item, "mcq", ["diagnostic_audit"])


# ============================================================================
# EXPORT REGISTRY BUILDERS 26–50
# ============================================================================

BUILDERS_26_50: Dict[str, Any] = {
    "26_cash_petty_cash_imprest_system": archetype_26_petty_cash_imprest,
    "27_cash_float_daily_verification": archetype_27_cash_float_daily_verification,
    "28_cash_safe_custody_and_transit": archetype_28_cash_safe_custody_transit,
    "29_cash_bank_reconciliation_detective_control": archetype_29_bank_reconciliation_detective,
    "30_cash_surprise_unannounced_cash_counts": archetype_30_surprise_cash_counts,
    "31_debtors_credit_vetting_and_screening": archetype_31_debtors_credit_vetting,
    "32_debtors_setting_credit_limits_and_terms": archetype_32_debtors_credit_limits_terms,
    "33_debtors_monthly_statement_dispatch": archetype_33_debtors_monthly_statements,
    "34_debtors_age_analysis_monitoring": archetype_34_debtors_age_analysis_monitoring,
    "35_debtors_collection_procedures_and_penalties": archetype_35_debtors_collection_penalties,
    "36_debtors_prompt_settlement_discounts": archetype_36_debtors_settlement_discounts,
    "37_creditors_supplier_procurement_vetting": archetype_37_creditors_procurement_vetting,
    "38_creditors_three_way_matching_control": archetype_38_three_way_matching,
    "39_creditors_monthly_statement_reconciliation": archetype_39_creditors_statement_reconciliation,
    "40_creditors_optimizing_settlement_discounts": archetype_40_creditors_settlement_discounts,
    "41_fixed_assets_register_maintenance": archetype_41_fixed_asset_register,
    "42_fixed_assets_physical_tagging_and_verification": archetype_42_fixed_assets_physical_tagging,
    "43_fixed_assets_maintenance_and_servicing": archetype_43_fixed_assets_maintenance,
    "44_fixed_assets_disposal_authorization": archetype_44_fixed_assets_disposal_authorization,
    "45_fixed_assets_adequate_insurance": archetype_45_fixed_assets_adequate_insurance,
    "46_consumable_goods_stores_control": archetype_46_consumable_stores_controls,
    "47_it_controls_passwords_and_permissions": archetype_47_it_security_passwords_roles,
    "48_it_controls_automated_data_backups": archetype_48_it_automated_data_backups,
    "49_internal_audit_independent_reviews": archetype_49_internal_audit_reviews,
    "50_comprehensive_diagnostic_control_audit": archetype_50_comprehensive_diagnostic_audit,
}

SUBSKILLS_26_50: List[str] = list(BUILDERS_26_50.keys())

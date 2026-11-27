"""Grade 11 Accounting Term 2 Topic 12: Internal Control — Archetypes 26 to 50.

Covers:
- Internal Control over Inventories continued (26–30)
- Internal Control over Debtors & Credit Management (31–40)
- Internal Control over Fixed Assets, Payroll, IT & Master Case (41–50)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 2/01. Internal Control.md and the COSO framework.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.internal_control_common import (
    BUSINESS_NAMES,
    build_coso_pyramid_svg,
    build_fraud_vulnerability_matrix_svg,
    build_internal_control_cycle_flow_svg,
    finish,
    make_hints,
    md_table,
    pct_fmt,
    pick,
    rand_fmt,
    ratio_fmt,
    shuffle_options,
)


# =====================================================================
# 26–30: INTERNAL CONTROL OVER INVENTORIES & TRADING STOCK (CONTINUED)
# =====================================================================

def arch_26(seed: int, **kw: Any) -> Dict[str, Any]:
    """26: Physical stocktaking procedures: count teams of two, blind count sheets, freezing stock movements."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** in {city} prepares for its annual financial year-end physical stocktaking. "
        f"Which combination of procedures ensures that the inventory count is accurate and prevents fraudulent manipulation?"
    )
    ans = (
        "Freeze all stock movements during the count, use count teams of two (one counting and one independent checker), "
        "issue pre-numbered blind count sheets (with descriptions but zero pre-printed quantities), and perform recount checks on discrepancies."
    )
    wrongs = [
        "Allow warehouse storemen to count their own stock alone without supervision while customer dispatches continue uninterrupted.",
        "Print the computer ledger quantities on stock sheets so counters can copy the numbers down quickly to save time.",
        "Estimate total stock by glancing at warehouse shelves from the manager's office window.",
        "Discard physical stock sheets immediately after counting so warehouse staff cannot be blamed for missing items.",
        "Conduct stocktaking only once every five years to avoid disrupting retail sales trading hours.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Standard Procedures for Physical Stocktaking**\n\n"
        f"1. **Freeze Inventory Movements**: Receiving and dispatch bays are shut down during counting.\n"
        f"2. **Independent Count Teams**: Pairs composed of one warehouse staff and one independent office clerk.\n"
        f"3. **Blind Count Sheets**: Counters must count physical items without knowing what the computer ledger expects.\n"
        f"4. **Pre-Numbered Sheets**: All sheets accounted for to prevent suppressed count sheets.\n"
        f"5. **Dual Sign-Off**: Counters sign each completed sheet."
    )
    h = make_hints(
        "Counters should work in pairs, stock movement must freeze, and sheets should not show computer quantities.",
        "Freeze movements, use teams of two, and utilize pre-numbered blind count sheets.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("26_physical_stocktaking_procedures_blind_counts", q, opts, ai, worked, h, d)


def arch_27(seed: int, **kw: Any) -> Dict[str, Any]:
    """27: Investigating trading stock deficit: physical count < perpetual inventory balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    book_val = r.randint(60, 95) * 10000
    deficit_val = r.randint(25, 60) * 1000
    phys_val = book_val - deficit_val

    q = (
        f"At year-end, the computer inventory records of **{biz}** reflect Trading Stock of **{rand_fmt(book_val)}**. "
        f"A thorough physical stock count reveals actual stock on hand worth **{rand_fmt(phys_val)}**.\n\n"
        f"Calculate the **Trading Stock Deficit** and identify the most probable internal control breakdowns that caused it."
    )
    ans_str = rand_fmt(deficit_val)
    ans = (
        f"Deficit of {ans_str}: caused by customer shoplifting, employee theft/pilferage at loading docks, "
        f"unrecorded inventory breakages or spoilage, and supplier deliveries accepted with short quantities."
    )
    wrongs = [
        f"Surplus of {ans_str}: caused by suppliers delivering bonus merchandise without issuing purchase invoices.",
        f"Deficit of {rand_fmt(deficit_val + 15000)}: caused exclusively by changes in the national prime interest rate.",
        f"Deficit of {ans_str}: caused by debtors paying their accounts early to take advantage of settlement discounts.",
        f"Zero discrepancy: stock differences under 10% are automatically balanced by the commercial bank.",
        f"Surplus of {rand_fmt(deficit_val * 2)}: caused by charging 15% VAT on credit sales.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Trading Stock Deficit Analysis**\n\n"
        f"- Perpetual Book Inventory: {rand_fmt(book_val)}\n"
        f"- Physical Stock Count: {rand_fmt(phys_val)}\n"
        f"- **Deficit**: ${rand_fmt(book_val)} - {rand_fmt(phys_val)} = \\mathbf{{{ans_str}}}$\n\n"
        f"**General Ledger Entry**:\n"
        f"- Dr Trading Stock Deficit (Operating Expense): {ans_str}\n"
        f"- Cr Trading Stock (Asset): {ans_str}\n\n"
        f"**Remedial Controls**: Tighten security bag searches, install CCTV over loading docks, and enforce strict "
        f"investigation of all damaged stock write-offs."
    )
    h = make_hints(
        f"Subtract physical count from book stock: {rand_fmt(book_val)} - {rand_fmt(phys_val)}.",
        f"Trading stock deficit is {ans_str}, representing missing stock due to theft, damage, or unrecorded shrinkage.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Moderate", "Critical", "Low", "Low", biz)
    return finish("27_trading_stock_deficit_shrinkage_investigation", q, opts, ai, worked, h, d)


def arch_28(seed: int, **kw: Any) -> Dict[str, Any]:
    """28: Investigating trading stock surplus: physical count > perpetual inventory balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    book_val = r.randint(50, 80) * 10000
    surplus_val = r.randint(15, 35) * 1000
    phys_val = book_val + surplus_val

    q = (
        f"Following the annual inventory count at **{biz}**, actual stock on hand is valued at **{rand_fmt(phys_val)}**, "
        f"whereas the General Ledger Trading Stock account reflects **{rand_fmt(book_val)}**.\n\n"
        f"Calculate the **Trading Stock Surplus** and identify the underlying accounting/operational error."
    )
    ans_str = rand_fmt(surplus_val)
    ans = (
        f"Surplus of {ans_str}: caused by received supplier deliveries not yet recorded in the Creditors Journal, "
        f"customer returns physically received but not entered in Debtors Allowances, or miscounting during stocktake."
    )
    wrongs = [
        f"Deficit of {ans_str}: caused by rampant warehouse burglary and staff shoplifting.",
        f"Surplus of {rand_fmt(surplus_val + 20000)}: caused by calculating pro-rata depreciation on trading inventory.",
        f"Surplus of {ans_str}: caused by employees stealing cash from the petty cash imprest box.",
        f"Deficit of {rand_fmt(surplus_val - 5000)}: caused by bank charges deducted on the monthly bank statement.",
        f"Zero discrepancy: surplus stock is classified as owner equity and discarded from the Balance Sheet.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Trading Stock Surplus Analysis**\n\n"
        f"- Physical Stock Count: {rand_fmt(phys_val)}\n"
        f"- Perpetual Book Inventory: {rand_fmt(book_val)}\n"
        f"- **Surplus**: ${rand_fmt(phys_val)} - {rand_fmt(book_val)} = \\mathbf{{{ans_str}}}$\n\n"
        f"**General Ledger Entry**:\n"
        f"- Dr Trading Stock (Asset): {ans_str}\n"
        f"- Cr Trading Stock Surplus (Other Operating Income): {ans_str}\n\n"
        f"**Root Causes**: A surplus usually reflects documentation lags (omitted purchase invoices or unrecorded sales returns) "
        f"rather than 'free' goods."
    )
    h = make_hints(
        f"Subtract book stock from physical count: {rand_fmt(phys_val)} - {rand_fmt(book_val)}.",
        f"Surplus of {ans_str} caused by unrecorded supplier invoices, customer returns, or double counting.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("28_trading_stock_surplus_causes_and_investigation", q, opts, ai, worked, h, d)


def arch_29(seed: int, **kw: Any) -> Dict[str, Any]:
    """29: Managing slow-moving and obsolete stock: timely markdowns, clearance procedures, scrap authorization."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    stock_val = r.randint(40, 80) * 1000

    q = (
        f"An inventory audit of **{biz}** identifies **{rand_fmt(stock_val)}** worth of seasonal merchandise "
        f"that has remained unsold in the warehouse for over 18 months, taking up valuable shelf space.\n\n"
        f"Which managerial control procedure should be adopted to resolve this problem?"
    )
    ans = (
        "Implement progressive promotional markdowns or clearance sales to recover cash liquidity, conduct an inventory "
        "aging review, and require formal written partner approval before scrapping or donating unsellable items."
    )
    wrongs = [
        "Increase selling prices by 100% to ensure that when an item finally sells, it covers all 18 months of storage costs.",
        "Conceal the obsolete stock behind new boxes so external auditors do not observe it during annual stocktaking.",
        "Allow warehouse workers to take the stock home freely without any management authorization or documentation.",
        "Reclassify the obsolete stock as non-current fixed assets and depreciate it over 20 years.",
        "Order double the quantity from the supplier to dilute the average cost per unit in the books.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Management of Obsolete and Slow-Moving Inventory**\n\n"
        f"- **Risks of Holding Dead Stock**: Consumes warehouse space, incurs insurance and holding costs, "
        f"and deteriorates physically or becomes technologically obsolete.\n"
        f"- **Remedial Controls**:\n"
        f"  1. **Aging Reports**: Review inventory velocity monthly.\n"
        f"  2. **Discount Clearance**: Mark down prices to cost or near-cost to inject cash back into working capital.\n"
        f"  3. **Formal Scrapping**: Write off unsellable stock with partner authorization per the Lower of Cost and Net Realizable Value rule."
    )
    h = make_hints(
        "Run clearance sales to get cash back, track inventory age, and require partner approval to scrap items.",
        "Hold clearance sales, monitor stock aging, and require partner approval for scrapping obsolete items.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 5, biz)
    return finish("29_managing_slow_moving_and_obsolete_stock", q, opts, ai, worked, h, d)


def arch_30(seed: int, **kw: Any) -> Dict[str, Any]:
    """30: Division of duties in procurement: buyer, receiving clerk, storekeeper, and accounts payable clerk."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"To establish robust internal control over the purchasing cycle, **{biz}** assigns roles to four staff members. "
        f"Which assignment of duties strictly upholds the **Segregation of Duties** principle?"
    )
    ans = (
        "Employee A places purchase orders with approved suppliers; Employee B inspects incoming goods and signs GRNs; "
        "Employee C stores inventory in the warehouse; and Employee D matches invoices and processes payments in accounting."
    )
    wrongs = [
        "Employee A orders goods, receives delivery at the dock, stores items in the warehouse, and pays the supplier.",
        "Employee A and Employee B jointly operate the cash register while the managing partner handles all bookkeeping alone.",
        "Employee A receives supplier goods and immediately issues payment cheques before purchase orders are drawn up.",
        "Suppliers are permitted to enter the warehouse unassisted, stock shelves, and transfer funds directly from the firm's bank account.",
        "Employee A issues payment invoices to themselves and collects supplier settlement discounts in personal bank accounts.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Segregation of Duties across the Procurement Cycle**\n\n"
        f"A sound purchasing control architecture separates four distinct functions across separate individuals:\n"
        f"1. **Purchasing Agent**: Issues approved Purchase Orders to vetted suppliers.\n"
        f"2. **Receiving Clerk**: Counts and checks physical goods, issuing Goods Received Notes (GRN).\n"
        f"3. **Storekeeper**: Safekeeps inventory inside locked warehouse racks.\n"
        f"4. **Accounts Payable Clerk**: Performs 3-way match and loads electronic payments.\n\n"
        f"This prevents purchasing goods from fictitious suppliers or stealing inventory on arrival."
    )
    h = make_hints(
        "Ordering, receiving, storing, and paying must each be done by different people.",
        "Separate buyer (PO), receiving clerk (GRN), storekeeper (custody), and accounts payable (payment).",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("30_division_of_duties_in_procurement_cycle", q, opts, ai, worked, h, d)


# =====================================================================
# 31–40: INTERNAL CONTROL OVER DEBTORS & CREDIT MANAGEMENT
# =====================================================================

def arch_31(seed: int, **kw: Any) -> Dict[str, Any]:
    """31: Credit vetting and customer approval procedures: credit bureau checks, trade references."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"A new commercial client applies to buy R60 000 of goods on 30-day credit from **{biz}** in {city}. "
        f"Which internal control procedure must the credit controller complete before approving the account?"
    )
    ans = (
        "Require a signed credit application form, perform a registered credit bureau check (ITC/Experian), "
        "verify bank code references, and contact trade suppliers to evaluate payment track record."
    )
    wrongs = [
        "Approve the credit facility immediately based on the customer's expensive luxury motor vehicle.",
        "Allow the customer to take the goods on credit provided they verbally promise to pay at month-end.",
        "Ask the warehouse storekeeper to decide whether the customer looks trustworthy.",
        "Grant unlimited credit facilities to all applicants to maximize sales turnover targets.",
        "Charge the customer a 50% cash administration fee and waive all credit verification checks.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Credit Vetting & Due Diligence Procedures**\n\n"
        f"Before opening a debtor account:\n"
        f"1. **Formal Application**: Business registration, VAT number, director IDs, and financial statements.\n"
        f"2. **Credit Bureau Checks**: Screen for previous court judgments, defaults, or bad debt listings.\n"
        f"3. **Trade References**: Phone existing trade creditors to confirm whether the applicant pays within 30 days.\n"
        f"4. **Bank Code**: Request a bank rating (e.g. Code C: *Good for the amount in the ordinary course of business*)."
    )
    h = make_hints(
        "Look for credit bureau checks, trade references, bank codes, and signed application forms.",
        "Credit application, credit bureau check, trade references, and bank code verification.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("31_credit_vetting_and_customer_approval_procedures", q, opts, ai, worked, h, d)


def arch_32(seed: int, **kw: Any) -> Dict[str, Any]:
    """32: Setting and enforcing credit limits for each approved debtor."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    limit_amt = pick(r, [30000, 50000, 75000, 100000])

    q = (
        f"Debtor *K. Sithole* has an approved credit limit of **{rand_fmt(limit_amt)}** and an outstanding balance "
        f"of **{rand_fmt(limit_amt - 2000)}**. Sithole places a new order for **{rand_fmt(15000)}**.\n\n"
        f"How should the automated accounting system and sales department handle this order under proper internal controls?"
    )
    ans = (
        f"The accounting software should automatically block the order because the new total ({rand_fmt(limit_amt + 13000)}) "
        f"exceeds the authorized credit limit of {rand_fmt(limit_amt)}; goods must not be dispatched until the debtor settles existing debt."
    )
    wrongs = [
        "Process and dispatch the order immediately, automatically doubling the credit limit without credit manager approval.",
        "Cancel the debtor's account and report the customer to the South African Police Service for fraud.",
        "Deliver the goods and instruct the delivery driver to collect cash from random neighbors.",
        "Write off the existing debt of the customer as an irrecoverable bad debt immediately.",
        "Reclassify the sale as an unrecorded owner drawing to bypass the credit software limit.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Enforcement of Debtor Credit Limits**\n\n"
        f"- Approved Credit Limit: {rand_fmt(limit_amt)}\n"
        f"- Current Outstanding Balance: {rand_fmt(limit_amt - 2000)}\n"
        f"- New Order: {rand_fmt(15000)}\n"
        f"- Projected Balance: ${rand_fmt(limit_amt - 2000)} + {rand_fmt(15000)} = \\mathbf{{{rand_fmt(limit_amt + 13000)}}}$ (Breaches Limit!)\n\n"
        f"**Control Action**: Automated system freeze. Goods cannot be packed or dispatched until Sithole makes a payment "
        f"or the credit manager officially approves a credit limit extension after formal review."
    )
    h = make_hints(
        f"Adding {rand_fmt(15000)} to the current balance exceeds the {rand_fmt(limit_amt)} limit. System must block the order.",
        f"System blocks the order automatically; no dispatch until the debtor pays down existing balance.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Low", "Low", "Critical", "Low", biz)
    return finish("32_setting_and_enforcing_debtor_credit_limits", q, opts, ai, worked, h, d)


def arch_33(seed: int, **kw: Any) -> Dict[str, Any]:
    """33: Credit authorization before sales order processing: credit controller approval before dispatch."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"At **{biz}**, warehouse dispatch clerks regularly pack and ship credit orders directly from sales reps' "
        f"order slips without routing through the Credit Department. What major financial hazard does this create?"
    )
    ans = (
        "Goods will be dispatched to customers whose accounts are severely overdue, over-limit, or in default, "
        "substantially increasing bad debt write-offs and starving the business of cash."
    )
    wrongs = [
        "The warehouse will run out of cardboard boxes and shipping labels.",
        "Cost of sales will automatically convert into interest expense on the Income Statement.",
        "Debtors will be legally entitled to claim ownership of the partnership's delivery vehicles.",
        "The South African Reserve Bank will revoke the partnership's commercial trading license.",
        "The firm will be required to pay 100% corporate income tax on all uncollected sales.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Credit Department Clearance Before Order Dispatch**\n\n"
        f"- **Vulnerability**: Sales representatives work on commission and are incentivized to sell volume, "
        f"regardless of whether the customer can actually pay!\n"
        f"- **Control Rule**: Warehouse dispatch clerks must NEVER release goods without a validated **Sales Order** "
        f"electronically approved by the **Credit Controller** confirming account standing and available credit."
    )
    h = make_hints(
        "Sales reps want commission; credit controllers protect cash flow. Dispatch needs credit approval.",
        "Releasing goods without credit checks leads to defaults and high bad debt write-offs.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("33_credit_authorization_before_sales_dispatch", q, opts, ai, worked, h, d)


def arch_34(seed: int, **kw: Any) -> Dict[str, Any]:
    """34: Invoicing controls: ensuring duplicate tax invoices match dispatch delivery notes (PODs)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"When credit customers dispute invoices from **{biz}**, claiming they never received the items billed, "
        f"which source document provides the **conclusive legal proof of delivery (POD)**?"
    )
    ans = (
        "A signed Delivery Note / Proof of Delivery (POD) signed and date-stamped by the customer or their authorized "
        "receiving agent at the time of physical delivery, matching the duplicate Tax Invoice."
    )
    wrongs = [
        "The salesman's handwritten diary entry stating that the customer seemed happy on the telephone.",
        "The customer's original credit application submitted three years ago.",
        "The General Ledger Debtors Control account monthly balancing line.",
        "The partner drawings journal entry recorded in the General Journal.",
        "A copy of the supplier's price list downloaded from the internet.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Proof of Delivery (POD) & Invoicing Controls**\n\n"
        f"- In trade credit disputes, the burden of proof rests on the seller.\n"
        f"- A Tax Invoice alone only proves billing, not delivery.\n"
        f"- A signed, dated **Delivery Note (POD)** confirming quantity and received condition is legally enforceable "
        f"evidence in court to recover unpaid debts."
    )
    h = make_hints(
        "What document proves that the customer physically received the items? A signed delivery note (POD).",
        "Signed Delivery Note / Proof of Delivery (POD) matched to the duplicate Tax Invoice.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("34_invoicing_controls_matching_dispatch_notes", q, opts, ai, worked, h, d)


def arch_35(seed: int, **kw: Any) -> Dict[str, Any]:
    """35: Prompt dispatch of monthly debtor statements by email/post."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** dispatches debtor statements only once every six months to save postage and administrative time. "
        f"Why is this practice considered disastrous for internal control over debtors?"
    )
    ans = (
        "Debtors delay payments until statements are received, errors and unauthorized debits go undetected for months, "
        "cash flow dries up, and debts become uncollectable through prescription and customer business closures."
    )
    wrongs = [
        "Debtors are legally entitled to receive all merchandise for free if statements are delayed past 7 days.",
        "SARS will penalize the business by converting all credit sales into donations.",
        "Commercial banks automatically cancel debtor checking accounts if monthly statements are omitted.",
        "The business will be required to calculate diminishing balance depreciation on debtor balances.",
        "Debtors will automatically be appointed as managing partners in the business.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Importance of Prompt Monthly Debtor Statements**\n\n"
        f"Monthly statements are both an **operational catalyst** and an **external detective control**:\n"
        f"1. **Payment Trigger**: Most commercial businesses only pay suppliers against monthly statements.\n"
        f"2. **Error Detection**: Customers immediately spot and dispute overcharges, wrong discounts, or missing credits.\n"
        f"3. **Fraud Prevention**: Prevents clerks from concealing *teeming-and-lading* fraud.\n"
        f"Statements should be emailed automatically on the 25th or last day of every calendar month."
    )
    h = make_hints(
        "Monthly statements prompt customers to pay on time and catch billing errors immediately.",
        "Monthly statements speed up cash collections and enable immediate detection of billing errors and fraud.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("35_prompt_monthly_debtor_statements", q, opts, ai, worked, h, d)


def arch_36(seed: int, **kw: Any) -> Dict[str, Any]:
    """36: Monthly reconciliation of Debtors Ledger subsidiary accounts with the Debtors Control account in the General Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    gl_ctrl = r.randint(40, 70) * 10000
    dl_diff = r.randint(5, 18) * 1000
    dl_total = gl_ctrl + dl_diff

    q = (
        f"At month-end, the bookkeeper of **{biz}** finds that the **Debtors Control Account** in the General Ledger "
        f"reflects a balance of **{rand_fmt(gl_ctrl)}**, while the total of the **Debtors List** (subsidiary ledger) "
        f"equals **{rand_fmt(dl_total)}**.\n\n"
        f"What is the internal control purpose of this monthly reconciliation, and what action must be taken?"
    )
    ans = (
        f"The reconciliation is an independent detective control verifying that individual customer balances agree with the "
        f"summary control account; the bookkeeper must trace the {rand_fmt(dl_diff)} discrepancy (errors in journal additions, "
        f"omitted postings, or posting to the wrong side) and correct them immediately."
    )
    wrongs = [
        f"The bookkeeper should force the figures to balance by writing off {rand_fmt(dl_diff)} as interest expense on the bank overdraft.",
        "The difference should be ignored because subsidiary ledger balances never match control accounts in commercial accounting.",
        "The bookkeeper should immediately declare the business insolvent and notify the Master of the High Court.",
        "The Debtors Control account should be deleted entirely from the General Ledger to avoid future reconciliations.",
        "The bookkeeper should credit the difference directly to the Sales account to inflate gross profit.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Debtors Reconciliation Detective Control**\n\n"
        f"- Debtors Control Balance: {rand_fmt(gl_ctrl)}\n"
        f"- Debtors List Total: {rand_fmt(dl_total)}\n"
        f"- Discrepancy: ${rand_fmt(dl_total)} - {rand_fmt(gl_ctrl)} = \\mathbf{{{rand_fmt(dl_diff)}}}$\n\n"
        f"**Control Function**: Proves mathematical accuracy and completeness of credit sales, receipts, and returns postings. "
        f"Discrepancies indicate posting errors, unposted journals, or fraudulent alterations in individual debtor cards."
    )
    h = make_hints(
        "Debtors Control in the General Ledger must equal the Debtors List total. Find and fix errors.",
        f"Reconciliation detects posting errors. The {rand_fmt(dl_diff)} difference must be traced and corrected.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("36_monthly_debtors_ledger_and_control_reconciliation", q, opts, ai, worked, h, d)


def arch_37(seed: int, **kw: Any) -> Dict[str, Any]:
    """37: Active monitoring of Debtors Age Analysis: identifying 60-day, 90-day, and 120-day overdue accounts."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)
    tot_debtors = 500000
    current_amt = 250000
    d30 = 120000
    d60 = 80000
    d90_plus = 50000

    table = [
        ["Debtors Portfolio", "Current (30 Days)", "60 Days Overdue", "90 Days Overdue", "120+ Days Overdue", "Total Balance"],
        ["Total Debtors Outstanding", rand_fmt(current_amt), rand_fmt(d30), rand_fmt(d60), rand_fmt(d90_plus), rand_fmt(tot_debtors)],
        ["% of Total Portfolio", "50%", "24%", "16%", "10%", "100%"],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"The credit manager of **{biz}** in {city} reviews the monthly Debtors Age Analysis:\n\n"
        f"{md}\n\n"
        f"What key vulnerability is revealed, and what immediate control action is necessary?"
    )
    ans = (
        f"Half of the debt portfolio ({rand_fmt(d30 + d60 + d90_plus)} / 50%) is overdue past standard 30-day terms, "
        f"with {rand_fmt(d90_plus)} (10%) at severe risk of default; management must place all 60+ day accounts on immediate "
        f"credit stop and hand over 90+ day debtors to attorneys for collection."
    )
    wrongs = [
        "The age analysis indicates perfect performance because 100% of accounts are listed on computer records.",
        "Management should reward 90+ day debtors by extending their credit limits by an additional 50%.",
        "The business should write off the entire R500 000 portfolio as bad debts immediately.",
        "Management should cancel all cash sales and focus exclusively on recruiting more 120-day debtors.",
        "The age analysis proves that all credit customers will pay within 7 days.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Debtors Age Analysis Evaluation**\n\n"
        f"- Standard Credit Terms: 30 days\n"
        f"- Overdue Debt: ${rand_fmt(d30)} + {rand_fmt(d60)} + {rand_fmt(d90_plus)} = \\mathbf{{{rand_fmt(d30 + d60 + d90_plus)}}}$ (50% of total)\n"
        f"- **Critical Danger**: Debtors in the 90+ day category ({rand_fmt(d90_plus)}) have a high probability of becoming uncollectable.\n\n"
        f"**Control Response**:\n"
        f"1. Freeze credit facilities for all accounts overdue past 60 days.\n"
        f"2. Issue final letters of demand.\n"
        f"3. Hand over 90+ day chronic defaulters to debt collection attorneys."
    )
    h = make_hints(
        "Calculate the total overdue debt past 30 days and look at the 90+ day risk category.",
        "50% of debt is overdue; freeze credit on 60+ day accounts and hand over 90+ day accounts to collection attorneys.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Low", "Low", "Critical", "Low", biz)
    return finish("37_debtors_age_analysis_overdue_monitoring", q, opts, ai, worked, h, d)


def arch_38(seed: int, **kw: Any) -> Dict[str, Any]:
    """38: Credit escalation protocol: reminder letters, telephone follow-ups, stop-supply orders on overdue accounts."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"To manage overdue credit accounts systematically, **{biz}** implements a **credit escalation protocol**. "
        f"Which sequence of internal control actions represents the correct professional escalation procedure?"
    )
    ans = (
        "Day 35: Friendly SMS/email reminder -> Day 45: Telephone follow-up by credit controller -> "
        "Day 60: Formal letter of demand and immediate stop-supply (freeze account) -> Day 90: Handover to collection attorneys."
    )
    wrongs = [
        "Day 1: Handover to police -> Day 30: Apology letter -> Day 60: Granting additional free merchandise -> Day 90: Double credit limit.",
        "Day 30: Write off debt immediately as bad debt without contacting customer -> Day 60: Ask customer for a referral.",
        "Day 10: Slash debtor's car tires -> Day 30: Threaten customer on social media -> Day 60: Physical confrontation.",
        "Day 60: Ignore account -> Day 120: Send an invoice without prices -> Day 180: Re-evaluate next year.",
        "Day 30: Forgive 100% of debt under customer goodwill policy -> Day 60: Open new account.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Professional Credit Escalation Protocol**\n\n"
        f"A progressive protocol protects customer goodwill while safeguarding company cash:\n"
        f"1. **Stage 1 (Day 35)**: Courteous reminder (automated SMS/email with statement attached).\n"
        f"2. **Stage 2 (Day 45)**: Personal phone call to identify reasons for delay and agree on payment plan.\n"
        f"3. **Stage 3 (Day 60)**: **Credit Freeze / Stop Supply** — warehouse system blocks all orders; formal registered final demand.\n"
        f"4. **Stage 4 (Day 90)**: Legal collection handover and credit bureau blacklisting."
    )
    h = make_hints(
        "Escalate progressively: friendly reminder -> phone call -> freeze account/demand -> legal handover.",
        "SMS reminder -> Phone follow-up -> Stop-supply letter of demand -> Legal attorney handover.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 5, biz)
    return finish("38_credit_escalation_protocol_and_stop_supply", q, opts, ai, worked, h, d)


def arch_39(seed: int, **kw: Any) -> Dict[str, Any]:
    """39: Charging interest on overdue debtor accounts as an incentive for prompt payment."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    overdue_amt = pick(r, [20000, 30000, 40000, 50000])
    int_rate_pm = 2.0
    interest_charged = int(round(overdue_amt * int_rate_pm / 100))

    q = (
        f"Debtor *T. Nkosi* owes **{rand_fmt(overdue_amt)}** to **{biz}**, which has been overdue for 60 days. "
        f"In terms of the signed credit contract and the National Credit Act, the partnership levies interest at "
        f"**{pct_fmt(int_rate_pm)} per month** on overdue amounts. Calculate the interest to be charged for this month "
        f"and state the General Journal entry."
    )
    ans_str = rand_fmt(interest_charged)
    ans = (
        f"Interest = {ans_str}: Dr Debtor T. Nkosi (Debtors Ledger & Debtors Control) {ans_str}, "
        f"Cr Interest on Overdue Debtors / Interest Income {ans_str}."
    )
    wrongs = [
        f"Interest = {ans_str}: Dr Interest Expense {ans_str}, Cr Bank {ans_str}.",
        f"Interest = {rand_fmt(interest_charged * 12)}: Dr Sales {rand_fmt(interest_charged * 12)}, Cr Debtors Control {rand_fmt(interest_charged * 12)}.",
        f"Interest = {rand_fmt(interest_charged // 2)}: Dr Bad Debts {rand_fmt(interest_charged // 2)}, Cr Provision for Bad Debts {rand_fmt(interest_charged // 2)}.",
        f"Interest = R0: Charging interest on commercial debt is prohibited in South Africa.",
        f"Interest = {ans_str}: Dr Bank {ans_str}, Cr Interest Income {ans_str}.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Charging Interest on Overdue Debtors**\n\n"
        f"- Overdue Debt: {rand_fmt(overdue_amt)}\n"
        f"- Monthly Interest Rate: {pct_fmt(int_rate_pm)}\n"
        f"- **Interest Charged**: ${rand_fmt(overdue_amt)} \\times \\frac{{{int_rate_pm}}}{{100}} = \\mathbf{{{ans_str}}}$\n\n"
        f"**General Journal Entry**:\n"
        f"- **Debit**: Debtors Control / T. Nkosi (Increases debtor asset balance): {ans_str}\n"
        f"- **Credit**: Interest Income (Operating Income in Income Statement): {ans_str}\n\n"
        f"**Control Purpose**: Compensates the business for lost cash flow and penalizes late payers."
    )
    h = make_hints(
        f"Multiply {rand_fmt(overdue_amt)} by {int_rate_pm}%. Debit debtor, credit interest income.",
        f"Evaluate Interest carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("39_charging_interest_on_overdue_debtor_accounts", q, opts, ai, worked, h, d)


def arch_40(seed: int, **kw: Any) -> Dict[str, Any]:
    """40: Formal authorization procedures for writing off bad debts: requiring partner approval, legal handover."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    bad_debt_amt = r.randint(15, 45) * 1000

    q = (
        f"A junior credit clerk at **{biz}** writes off a **{rand_fmt(bad_debt_amt)}** debtor balance as a 'Bad Debt' "
        f"without notifying anyone. Two weeks later, it is discovered the debtor is the clerk's brother-in-law.\n\n"
        f"Which internal control procedure was violated, and what control rule must be enforced?"
    )
    ans = (
        "Lack of formal write-off authorization: bad debts must NEVER be written off by credit clerks; "
        "every write-off requires a written investigation report, proof of exhausted legal collection, and formal sign-off by the partners."
    )
    wrongs = [
        "The clerk was required to pay the debtor's account personally using the petty cash imprest float.",
        "Bad debts can only be authorized by the South African Revenue Service (SARS) Commissioner.",
        "The clerk should have depreciated the debtor balance over five years using the straight-line method.",
        "Writing off bad debts is illegal under the South African National Credit Act.",
        "The clerk should have recorded the write-off in the Cash Payments Journal instead of the General Journal.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Internal Control over Bad Debt Write-Offs**\n\n"
        f"- **Vulnerability**: Writing off a debtor account closes the debt, removing it from active collection. "
        f"Corrupt clerks can write off accounts for friends/family or write off accounts after pocketing customer cash payments!\n"
        f"- **Compulsory Control**:\n"
        f"  1. Credit clerks have **zero write-off authority**.\n"
        f"  2. Attorney liquidation or sheriff's *nulla bona* return required as documentary proof.\n"
        f"  3. Mandatory dual approval and signature by **senior partners** before General Journal entry is processed."
    )
    h = make_hints(
        "Only partners or senior management may authorize writing off bad debts, after legal steps fail.",
        "Bad debt write-offs require partner approval and legal proof to prevent corrupt employee write-offs.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("40_formal_authorization_for_bad_debts_write_off", q, opts, ai, worked, h, d)


# =====================================================================
# 41–50: INTERNAL CONTROL OVER FIXED ASSETS, PAYROLL, IT & MASTER CASE
# =====================================================================

def arch_41(seed: int, **kw: Any) -> Dict[str, Any]:
    """41: Maintenance and periodic updating of the Fixed Asset Register."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** in {city} owns machinery, delivery vehicles, and computer equipment. "
        f"Which document serves as the primary internal control tool for tracking individual tangible assets?"
    )
    ans = (
        "The Fixed Asset Register: recording unique asset ID tags, serial numbers, date of purchase, location, "
        "cost price, depreciation method, annual depreciation, accumulated depreciation, and carrying value."
    )
    wrongs = [
        "The Bank Reconciliation Statement compiled monthly from the commercial bank statement.",
        "The Debtors Age Analysis detailing 30-day, 60-day, and 90-day outstanding customer balances.",
        "The Cash Receipts Journal capturing cash sales and debtor payments.",
        "The VAT 201 Return submitted bi-monthly to the South African Revenue Service.",
        "The Petty Cash Voucher book containing petty cash slips.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**The Fixed Asset Register as an Internal Control Instrument**\n\n"
        f"The General Ledger only shows high-level totals (e.g. *Equipment R500 000*). "
        f"The **Fixed Asset Register** maintains an individual detailed ledger card for every single asset:\n"
        f"- Asset ID & Serial Number\n"
        f"- Location and Assigned Employee\n"
        f"- Purchase Date and Cost Price (including delivery & installation)\n"
        f"- Depreciation Rate and Annual Depreciation Calculation\n"
        f"- Carrying Value at financial year-end."
    )
    h = make_hints(
        "What register tracks every individual vehicle, machine, and computer?",
        "The Fixed Asset Register tracks asset serial numbers, cost, depreciation, and location.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("41_fixed_asset_register_maintenance_and_updates", q, opts, ai, worked, h, d)


def arch_42(seed: int, **kw: Any) -> Dict[str, Any]:
    """42: Physical tagging/barcoding/RFID of all business equipment and vehicles."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** purchases 20 new high-performance laptops for administrative staff. "
        f"Which immediate physical control procedure must be executed before handing the laptops to employees?"
    )
    ans = (
        "Affix permanent tamper-evident barcode/asset tags with unique asset numbers, record serial numbers in the "
        "Fixed Asset Register, and obtain signed employee custody asset acceptance forms."
    )
    wrongs = [
        "Instruct employees to take the laptops home immediately without recording serial numbers or names.",
        "Expensing the entire purchase as stationery in the Cash Payments Journal to avoid asset recording.",
        "Scratch off the manufacturer serial numbers to prevent thieves from identifying laptop models.",
        "Sell the laptops to employees on credit and write off the balances as trading stock deficits.",
        "Allow employees to swap laptops among themselves freely without notifying IT administration.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Physical Asset Tagging & Custody Control**\n\n"
        f"To prevent fixed asset theft and unauthorized removal:\n"
        f"1. **Tamper-Evident Asset Tags**: Affixed to equipment, linking the physical asset to the register.\n"
        f"2. **Serial Number Logging**: Capture exact manufacturer numbers.\n"
        f"3. **Signed Asset Custody Agreement**: Holds specific employees personally accountable for equipment assigned to them."
    )
    h = make_hints(
        "Attach tamper-evident asset barcode tags and log serial numbers and signed employee custody forms.",
        "Affix permanent barcode tags, log serial numbers in the asset register, and obtain signed custody forms.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("42_physical_tagging_and_barcoding_of_fixed_assets", q, opts, ai, worked, h, d)


def arch_43(seed: int, **kw: Any) -> Dict[str, Any]:
    """43: Annual physical count and inspection of fixed assets against the asset register to detect ghost/stolen assets."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"During the annual fixed asset audit at **{biz}**, the audit team physically inspects all equipment. "
        f"They discover that three industrial generators listed on the register with a carrying value of R120 000 "
        f"are not physically present on the premises. What are these called, and what control failure occurred?"
    )
    ans = (
        "'Ghost assets' (assets recorded in books but physically absent); caused by failure to conduct regular physical "
        "asset verifications, failure to report asset disposals/scrappings, or undetected asset theft."
    )
    wrongs = [
        "Goodwill assets; caused by calculating depreciation using the diminishing balance method instead of cost price.",
        "Liquid assets; caused by converting non-current liabilities into bank overdrafts.",
        "Fictitious input VAT; caused by failing to claim VAT refunds from the South African Revenue Service.",
        "Trading stock surplus; caused by receiving unrecorded supplier merchandise at the warehouse dock.",
        "Imprest floats; caused by over-reimbursing the petty cash voucher box.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Ghost Assets & Physical Fixed Asset Audits**\n\n"
        f"- **Ghost Assets**: Non-existent equipment that remains on the books, distorting the Balance Sheet and "
        f"causing the firm to pay unnecessary insurance premiums and property taxes.\n"
        f"- **Root Cause**: Failure to conduct an **annual physical inspection** comparing physical assets with the "
        f"Fixed Asset Register, and failure to process Asset Disposal entries when equipment is stolen or scrapped."
    )
    h = make_hints(
        "Assets in the books that do not physically exist are called ghost assets.",
        "Ghost assets: caused by failing to perform physical asset counts and unrecorded disposals/theft.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Low", "Low", "Low", "Critical", biz)
    return finish("43_annual_physical_count_of_fixed_assets", q, opts, ai, worked, h, d)


def arch_44(seed: int, **kw: Any) -> Dict[str, Any]:
    """44: Formal authorization for capital asset acquisitions, disposals, and trade-ins."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    asset_cost = r.randint(25, 60) * 10000

    q = (
        f"A branch manager at **{biz}** orders a new delivery vehicle costing **{rand_fmt(asset_cost)}** without "
        f"consulting the partners. Which internal control policy was breached?"
    )
    ans = (
        "Capital expenditure authorization policy: acquisitions, disposals, or trade-ins of high-value fixed assets "
        "require formal capital budget approval and written authorization by the partners/board."
    )
    wrongs = [
        "The National Credit Act policy requiring all commercial delivery vehicles to be painted white.",
        "The Basic Conditions of Employment Act regulation regarding employee weekend travel allowances.",
        "The Historical Cost Principle requiring assets to be purchased exclusively at auctions.",
        "The Petty Cash Imprest policy requiring vehicles to be purchased using petty cash vouchers.",
        "The Value Added Tax Act regulation prohibiting partnerships from purchasing motor vehicles.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Capital Expenditure (CapEx) Authorization Controls**\n\n"
        f"- Fixed assets require substantial financial capital ({rand_fmt(asset_cost)}) and carry long-term depreciation, "
        f"insurance, and maintenance commitments.\n"
        f"- **Control Rule**: Branch managers only have authority for operational expense budgets (cleaning, fuel).\n"
        f"- Capital purchases must be supported by business feasibility studies, comparative supplier quotes, and "
        f"formal **written partner authorization**."
    )
    h = make_hints(
        "Big capital asset purchases require partner/board authorization, not branch manager discretion.",
        "Capital expenditure authorization policy: high-value fixed assets require written partner/board approval.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("44_capital_expenditure_authorization_procedures", q, opts, ai, worked, h, d)


def arch_45(seed: int, **kw: Any) -> Dict[str, Any]:
    """45: Payroll controls: biometric clocking systems, supervisory approval of overtime hours."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"**{biz}** in {city} experiences soaring overtime wage costs. An investigation discovers that warehouse employees "
        f"frequently clock in and out on cardboard punch-cards for absent colleagues (*buddy punching*).\n\n"
        f"Which internal control upgrade will completely eliminate buddy punching and unearned overtime?"
    )
    ans = (
        "Install biometric (fingerprint/facial recognition) clocking systems integrated with payroll software, and require "
        "written pre-approval from supervisors before any overtime hours can be worked."
    )
    wrongs = [
        "Abolish all attendance tracking and allow workers to state their hours verbally at month-end.",
        "Pay all employees in cash banknotes at the end of each shift without checking time cards.",
        "Replace all full-time employees with unpaid volunteers to eliminate wage expenses.",
        "Double the overtime hourly rate so workers voluntarily choose to leave work earlier.",
        "Instruct the security guard to punch all employee timecards on behalf of staff.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Biometric Payroll Controls & Time Management**\n\n"
        f"1. **Biometric Clocking**: Fingerprint or facial recognition ensures that only the actual physical employee "
        f"can register clock-in and clock-out times, eliminating *buddy punching*.\n"
        f"2. **Overtime Pre-Authorization**: Overtime must be justified by operational deadlines and pre-approved in "
        f"writing by departmental supervisors before shifts commence.\n"
        f"3. **Automated Payroll Integration**: Biometric hours feed directly into payroll software, preventing manual clerical inflation."
    )
    h = make_hints(
        "What technology stops coworkers from punching cards for each other? Biometric scanning.",
        "Biometric clocking systems (fingerprint/face) and mandatory supervisory overtime pre-approval.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 3, biz)
    return finish("45_payroll_controls_biometric_clocking_and_overtime", q, opts, ai, worked, h, d)


def arch_46(seed: int, **kw: Any) -> Dict[str, Any]:
    """46: Separation of payroll preparation from actual salary disbursement (preventing 'ghost' employees)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"A payroll clerk at **{biz}** adds two fictitious names (*ghost employees*) to the monthly payroll spreadsheet "
        f"and links the bank accounts to personal family accounts. The clerk prints the EFT file and pays the salaries.\n\n"
        f"Which fundamental internal control failure allowed this fraud to succeed?"
    )
    ans = (
        "Failure to segregate payroll preparation from disbursement: the person compiling the payroll should NEVER "
        "have authorization to approve or release bank payments; an independent manager must verify personnel records and approve payroll."
    )
    wrongs = [
        "Failure to charge 15% Value-Added Tax on monthly gross salary and wage payments to permanent staff.",
        "Failure to calculate straight-line annual depreciation on employee salary and overtime expenses.",
        "Failure to conduct bi-monthly physical inventory stocktakes on issued employee factory uniforms.",
        "Failure to register fictitious ghost employees with the Unemployment Insurance Fund (UIF) portal.",
        "Failure to require payroll clerks to take compulsory annual leave during December retail holidays.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Ghost Employee Fraud & Payroll Segregation of Duties**\n\n"
        f"- **Ghost Employee Fraud**: Creating fictitious names on payroll or retaining terminated employees on the system "
        f"to divert salary payments into private accounts.\n"
        f"- **Essential Segregation of Duties**:\n"
        f"  1. **HR Department**: Authorizes new hires, wage rates, and terminations.\n"
        f"  2. **Payroll Clerk**: Compiles hours and calculates gross/net pay.\n"
        f"  3. **Finance Manager / Partner**: Independently verifies payroll list against actual active staff and authorizes EFT bank transfer."
    )
    h = make_hints(
        "The person preparing the payroll must not be the person who authorizes bank payments.",
        "Segregate payroll preparation from payment authorization; independent management review prevents ghost employees.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 2, biz)
    return finish("46_separation_of_payroll_preparation_from_disbursement", q, opts, ai, worked, h, d)


def arch_47(seed: int, **kw: Any) -> Dict[str, Any]:
    """47: Independent verification of payroll calculations (PAYE, UIF, pension, net pay)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"Before monthly staff salaries are released at **{biz}**, which independent detective control "
        f"must the financial manager execute?"
    )
    ans = (
        "Perform independent recalculations of statutory deductions (PAYE tax tables, 1% UIF, SDL) and voluntary "
        "deductions, reconcile total gross salaries against net pay plus deductions, and verify against employee contracts."
    )
    wrongs = [
        "Distribute net monthly salaries without deducting PAYE or UIF to avoid submitting monthly EMP201 returns to SARS.",
        "Allow individual employees to calculate and self-report their own monthly income tax and pension deductions.",
        "Deduct a flat 50% income tax rate across all employees regardless of their annual earnings tax brackets or rebates.",
        "Destroy all printed salary payslips immediately after EFT release to protect employee personal privacy.",
        "Transfer all employee pension fund contributions directly into the personal bank accounts of the business partners.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Independent Payroll Verification Control**\n\n"
        f"The financial manager must verify:\n"
        f"1. **Mathematical Accuracy**: $\\text{{Gross Salaries}} - \\text{{Total Deductions}} = \\text{{Net Salaries}}$\n"
        f"2. **Statutory Compliance**: Verify SARS PAYE tax brackets, 1% employee UIF contribution, and Skills Development Levies (SDL).\n"
        f"3. **Proof of Payment**: Ensure tax deductions are paid over to SARS via EMP201 return by the 7th of the following month."
    )
    h = make_hints(
        "Independently verify PAYE, UIF, gross pay, deductions, and net pay before signing off.",
        "Recalculate statutory deductions (PAYE, UIF), check math accuracy, and verify against contracts.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 4, biz)
    return finish("47_independent_verification_of_payroll_calculations", q, opts, ai, worked, h, d)


def arch_48(seed: int, **kw: Any) -> Dict[str, Any]:
    """48: IT general controls: access passwords, role-based user permissions, prompt deactivation of former staff."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q = (
        f"A disgruntled bookkeeper resigns from **{biz}**. Three weeks later, someone logs into the accounting server "
        f"remotely, deletes sales records, and alters debtor balances. Which IT internal control failure caused this breach?"
    )
    ans = (
        "Failure of IT user account management: IT administration failed to immediately deactivate the former employee's "
        "network and accounting software access permissions, and shared generic passwords were used."
    )
    wrongs = [
        "Failure to install high-speed fiber internet connections in the accounting and payroll department.",
        "Failure to replace all desktop accounting workstations with mobile tablet computers every thirty days.",
        "Failure to calculate straight-line annual depreciation on commercial accounting software licences.",
        "Failure to submit bi-monthly VAT 201 declarations and tax invoices to the South African Revenue Service.",
        "Failure to pay the resigned bookkeeper an unbudgeted three-month voluntary severance bonus.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**IT Access Security & User Deactivation Controls**\n\n"
        f"Key IT general controls include:\n"
        f"1. **Immediate Account Revocation**: IT access must be terminated the moment an employee departs or resigns.\n"
        f"2. **Role-Based Access Control (RBAC)**: Users only access modules necessary for their specific job (Least Privilege Principle).\n"
        f"3. **Individual Logins**: Zero shared passwords; unique credentials ensure tamper-proof audit trails for all data edits."
    )
    h = make_hints(
        "Immediately deactivate system access when staff leave, and never share generic passwords.",
        "Failed to deactivate former employee's user account immediately upon resignation; shared generic passwords.",
        worked,
    )
    d = build_coso_pyramid_svg(r, 3, biz)
    return finish("48_it_general_controls_passwords_and_user_permissions", q, opts, ai, worked, h, d)


def arch_49(seed: int, **kw: Any) -> Dict[str, Any]:
    """49: Disaster recovery and business continuity planning: emergency backup power, cloud software redundancy."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    q = (
        f"A severe municipal power surge and localized fire at **{biz}** in {city} destroys the on-site computer server. "
        f"Which combination of controls guarantees that the business can recover its accounting records without permanent data loss?"
    )
    ans = (
        "Automated daily encrypted cloud backups stored off-site, an uninterruptible power supply (UPS) and backup generator, "
        "and a tested formal Disaster Recovery and Business Continuity Plan."
    )
    wrongs = [
        "Keeping all accounting files on a single USB memory stick plugged permanently into the front desk computer.",
        "Printing paper copies of all ledgers and storing them in an unlocked cardboard box next to the server.",
        "Relying on staff to remember daily transactions and reconstruct the books from memory.",
        "Shutting down the business permanently and declaring bankruptcy following the power failure.",
        "Filing an insurance claim for trading stock deficits instead of recovering accounting data.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Disaster Recovery & Business Continuity Planning (BCP)**\n\n"
        f"To protect business operations against disasters (fire, floods, cyber attacks):\n"
        f"1. **Cloud / Off-Site Backups**: Encrypted backups sent to remote cloud data centers daily.\n"
        f"2. **Power Protection**: Uninterruptible Power Supply (UPS) protects hardware during load shedding / surges.\n"
        f"3. **Regular Restoration Testing**: Testing backup files quarterly to ensure they restore correctly."
    )
    h = make_hints(
        "Look for automated off-site cloud backups, UPS backup power, and a tested Disaster Recovery Plan.",
        "Automated encrypted cloud backups, UPS power protection, and a tested Disaster Recovery Plan.",
        worked,
    )
    d = build_internal_control_cycle_flow_svg(r, 1, biz)
    return finish("49_disaster_recovery_and_offsite_cloud_backups", q, opts, ai, worked, h, d)


def arch_50(seed: int, **kw: Any) -> Dict[str, Any]:
    """50: Comprehensive Master Case: evaluating a commercial business experiencing multiple control breakdowns."""
    r = random.Random(seed)
    biz, partners, city = pick(r, BUSINESS_NAMES)

    table = [
        ["Operational Area", "Identified Internal Control Breakdown", "Vulnerability / Risk"],
        ["Cash Receipts", "Cashiers bank cash only on Friday afternoons; unbanked cash kept in open tills", "Cash skimming, armed robbery, unrecorded cash theft"],
        ["Procurement", "Storekeeper orders stock directly on telephone and accepts deliveries alone", "Kickbacks, fictitious supplier billing, short deliveries"],
        ["Trade Debtors", "Sales reps dispatch goods on credit without credit vetting or limits", "Defaulting debtors, runaway bad debt write-offs"],
        ["Fixed Assets", "Laptops and tools have no asset tags; asset register not updated in 3 years", "Ghost assets, untracked employee theft, insurance invalidation"],
        ["Payroll", "Cardboard timecards punched manually; payroll clerk pays salaries without review", "Buddy punching, unearned overtime, ghost employees"],
    ]
    md = md_table(table[0], table[1:])

    q = (
        f"**MASTER CASE: COMPREHENSIVE INTERNAL CONTROL AUDIT REPORT**\n\n"
        f"An internal control evaluation of **{biz}** ({city}) uncovers systemic breakdowns across five core operational areas:\n\n"
        f"{md}\n\n"
        f"As senior accounting consultant, which prioritized remedial action plan should be submitted to the partners?"
    )
    ans = (
        "Enforce daily intact banking and drop safes; mandate 3-way matching (PO, GRN, Invoice) with segregated purchasing duties; "
        "implement credit vetting with automated software credit limit locks; tag all fixed assets and reconcile the asset register; "
        "and install biometric clocking with independent partner payroll payment sign-off."
    )
    wrongs = [
        "Abolish all internal accounting controls and convert the partnership into an informal cash-only street vendor stall without journals.",
        "Dismiss all current warehouse and office employees without investigation and instruct the partners to perform every operational task alone.",
        "Triple all retail selling prices across all stock lines to offset internal theft while eliminating credit sales and supplier accounts.",
        "Declare the partnership legally insolvent and immediately petition the Master of the High Court for forced liquidation.",
        "Ignore the internal audit findings because formal internal controls apply only to large multinational corporations listed on the JSE.",
    ]
    opts, ai = shuffle_options(r, ans, wrongs)
    worked = (
        f"**Master Case Comprehensive Internal Control Remediation Plan**\n\n"
        f"1. **Cash**: Enforce **daily intact banking**, install drop safes, and segregate cashiering from bookkeeping.\n"
        f"2. **Inventory & Procurement**: Enforce **segregation of duties** (buyer vs receiver vs storeman vs accounts payable); enforce the **3-way match**.\n"
        f"3. **Debtors**: Mandatory **credit bureau vetting**, automated software **credit limit locks**, and monthly debtor reconciliations.\n"
        f"4. **Fixed Assets**: Tag all equipment with barcode tags, update the **Fixed Asset Register**, and conduct annual physical counts.\n"
        f"5. **Payroll**: Implement **biometric clocking** to stop buddy punching, and separate payroll calculation from EFT payment release."
    )
    h = make_hints(
        "Look for the comprehensive remedial plan addressing cash, procurement, debtors, fixed assets, and payroll.",
        "Daily intact banking, 3-way match, credit vetting and limits, asset tagging, and biometric payroll controls.",
        worked,
    )
    d = build_fraud_vulnerability_matrix_svg(r, "Critical", "Critical", "Critical", "Critical", biz)
    return finish("50_master_case_internal_control_audit_and_remedial_report", q, opts, ai, worked, h, d)


# =====================================================================
# REGISTRY EXPORT
# =====================================================================

_FUNCS = [
    arch_26, arch_27, arch_28, arch_29, arch_30,
    arch_31, arch_32, arch_33, arch_34, arch_35,
    arch_36, arch_37, arch_38, arch_39, arch_40,
    arch_41, arch_42, arch_43, arch_44, arch_45,
    arch_46, arch_47, arch_48, arch_49, arch_50,
]

_KEYS = [
    "26_physical_stocktaking_procedures_blind_counts",
    "27_trading_stock_deficit_shrinkage_investigation",
    "28_trading_stock_surplus_causes_and_investigation",
    "29_managing_slow_moving_and_obsolete_stock",
    "30_division_of_duties_in_procurement_cycle",
    "31_credit_vetting_and_customer_approval_procedures",
    "32_setting_and_enforcing_debtor_credit_limits",
    "33_credit_authorization_before_sales_dispatch",
    "34_invoicing_controls_matching_dispatch_notes",
    "35_prompt_monthly_debtor_statements",
    "36_monthly_debtors_ledger_and_control_reconciliation",
    "37_debtors_age_analysis_overdue_monitoring",
    "38_credit_escalation_protocol_and_stop_supply",
    "39_charging_interest_on_overdue_debtor_accounts",
    "40_formal_authorization_for_bad_debts_write_off",
    "41_fixed_asset_register_maintenance_and_updates",
    "42_physical_tagging_and_barcoding_of_fixed_assets",
    "43_annual_physical_count_of_fixed_assets",
    "44_capital_expenditure_authorization_procedures",
    "45_payroll_controls_biometric_clocking_and_overtime",
    "46_separation_of_payroll_preparation_from_disbursement",
    "47_independent_verification_of_payroll_calculations",
    "48_it_general_controls_passwords_and_user_permissions",
    "49_disaster_recovery_and_offsite_cloud_backups",
    "50_master_case_internal_control_audit_and_remedial_report",
]

BUILDERS_26_50: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_26_50: List[str] = list(_KEYS)

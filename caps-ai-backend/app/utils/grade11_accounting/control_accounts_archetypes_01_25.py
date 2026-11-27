"""Grade 11 Accounting: Control Accounts — Archetypes 01 to 25.

Covers:
- Control Accounts Principles & Architecture (01–10)
- Debtors Control Account Reconstruction & Subsidiary Ledger Balancing (11–20)
- Creditors Control Account Reconstruction & Subsidiary Ledger Balancing (21–25)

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
# 01–10: CONTROL ACCOUNTS PRINCIPLES & ARCHITECTURE
# =====================================================================

def arch_01(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """01: Concept and purpose of control accounts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    bal = r.randint(55, 130) * 1000

    q_text = (
        f"**{biz}** ({partners}) maintains both a General Ledger and separate Debtors and Creditors Subsidiary Ledgers. "
        f"Which statement best explains the fundamental accounting purpose of maintaining **Control Accounts** (Debtors Control and Creditors Control) in the General Ledger?"
    )

    options = [
        "They act as summary batch accounts in the General Ledger that provide an independent arithmetic check on the accuracy of the individual personal accounts in the Subsidiary Ledgers, keep the General Ledger uncluttered, and enable rapid preparation of the Trial Balance.",
        "They replace the need to keep individual customer and supplier accounts so the business only needs to track overall totals.",
        "They are temporary nominal accounts closed off to the Profit and Loss Account at the end of every month.",
        "They are external bank statements sent by SARS to verify Value Added Tax on credit transactions.",
    ]
    ans_idx = 0

    worked = (
        f"**Purpose of Control Accounts ({biz})**\n\n"
        f"- **Definition**: A Control Account is a summary account in the General Ledger that records in total (via monthly journal column totals) the exact same transactions posted individually on a daily basis to the personal accounts in the **Subsidiary Ledger**.\n"
        f"- **Core Advantages**:\n"
        f"  1. **Internal Check & Error Detection**: The closing balance of Debtors Control must equal the sum of the Debtors List; any discrepancy immediately alerts management to bookkeeping errors or fraud.\n"
        f"  2. **Avoids General Ledger Clutter**: Keeps hundreds of individual personal customer and supplier accounts out of the General Ledger and Trial Balance.\n"
        f"  3. **Segregation of Duties**: The senior accountant maintains the General Ledger Control Accounts while junior clerks manage the Subsidiary Ledgers."
    )

    hints = make_hints(
        "Why keep a summary total account in the General Ledger when individual accounts already exist in the Subsidiary Ledger?",
        "Control accounts provide an independent total check against the list of personal accounts and prevent clutter in the Trial Balance.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors", balance_amt=bal)
    return finish("01_concept_and_purpose_of_control_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_02(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """02: Debtors Control Account nature and normal balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    bal = r.randint(45, 95) * 1000

    q_text = (
        f"In the General Ledger of **{biz}**, the **Debtors Control Account [B4]** has a closing balance of **{rand_fmt(bal)}**. "
        f"How is the Debtors Control Account classified in the accounting equation, and what is its normal balance side?"
    )

    options = [
        f"Current Asset; normal DEBIT balance of {rand_fmt(bal)} (increased on Debit, decreased on Credit).",
        f"Current Liability; normal CREDIT balance of {rand_fmt(bal)} (increased on Credit, decreased on Debit).",
        f"Owner's Equity / Operating Income; normal CREDIT balance of {rand_fmt(bal)}.",
        f"Non-Current Financial Asset; normal DEBIT balance amortized over 5 years.",
    ]
    ans_idx = 0

    worked = (
        f"**Nature of Debtors Control Account ({biz})**\n\n"
        f"- **Classification**: Trade debtors are customers who bought goods on credit and owe money to {biz} $\\rightarrow$ **Current Asset** (expected to be converted into cash within 30–90 days).\n"
        f"- **Posting Rules**:\n"
        f"  * **Debit Side (+)**: Increases when customers owe more (Credit sales, dishonoured RD cheques, interest charged).\n"
        f"  * **Credit Side (-)**: Decreases when customers owe less (Cash receipts, discount allowed, returns/allowances, bad debts written off).\n"
        f"- **Normal Balance**: Always carries a **normal DEBIT balance** (`{rand_fmt(bal)}`)."
    )

    hints = make_hints(
        "Do debtors owe money to the business, or does the business owe money to debtors?",
        "Debtors owe money to the business, making Debtors Control a Current Asset with a normal Debit balance.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="DEBTORS CONTROL ACCOUNT [B4]", is_debtors=True, open_bal=bal)
    return finish("02_debtors_control_account_nature_and_normal_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_03(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """03: Creditors Control Account nature and normal balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    bal = r.randint(35, 85) * 1000

    q_text = (
        f"In the General Ledger of **{biz}**, the **Creditors Control Account [B8]** reflects a month-end balance of **{rand_fmt(bal)}**. "
        f"What is the accounting classification and normal balance rule for the Creditors Control Account?"
    )

    options = [
        f"Current Liability; normal CREDIT balance of {rand_fmt(bal)} (increased on Credit, decreased on Debit).",
        f"Current Asset; normal DEBIT balance of {rand_fmt(bal)} (increased on Debit, decreased on Credit).",
        f"Operating Expense; normal DEBIT balance closed off to the Trading Account.",
        f"Non-Current Liability; normal CREDIT balance payable after 10 years.",
    ]
    ans_idx = 0

    worked = (
        f"**Nature of Creditors Control Account ({biz})**\n\n"
        f"- **Classification**: Trade creditors are suppliers from whom {biz} purchased stock or equipment on credit $\\rightarrow$ **Current Liability** (short-term obligation payable within 30–60 days).\n"
        f"- **Posting Rules**:\n"
        f"  * **Credit Side (+)**: Increases when the business owes suppliers more (Credit purchases in CJ, interest charged in GJ).\n"
        f"  * **Debit Side (-)**: Decreases when the business owes suppliers less (Payments & discount received in CPJ, returns/allowances in CAJ).\n"
        f"- **Normal Balance**: Always carries a **normal CREDIT balance** (`{rand_fmt(bal)}`)."
    )

    hints = make_hints(
        "Creditors are suppliers to whom the business owes money. Is an amount owed an Asset or a Liability?",
        "Amounts owed to suppliers are Current Liabilities, which increase on the Credit side and have a normal Credit balance.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="CREDITORS CONTROL ACCOUNT [B8]", is_debtors=False, open_bal=bal)
    return finish("03_creditors_control_account_nature_and_normal_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_04(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """04: Segregation of duties enabled by control accounts."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"How does the implementation of **Control Accounts** in the General Ledger of **{biz}** strengthen internal control "
        f"through the principle of **Division of Labour (Segregation of Duties)**?"
    )

    options = [
        "The senior accountant maintains the General Ledger Control Accounts while separate debtors/creditors clerks post to the Subsidiary Ledgers; collusion would be required to conceal unauthorized adjustments or theft.",
        "It allows a single clerk to manage cash receipts, credit sales, and bad debt write-offs without any supervisory review.",
        "It shifts all bookkeeping responsibility onto the external customers and suppliers.",
        "It eliminates the need to issue source documents such as credit invoices and credit notes.",
    ]
    ans_idx = 0

    worked = (
        f"**Segregation of Duties via Control Accounts ({biz})**\n\n"
        f"- **Workflow Division**:\n"
        f"  * **Debtors/Creditors Clerks**: Post individual daily invoices, credit notes, and receipts directly from source documents to personal accounts in the Subsidiary Ledgers.\n"
        f"  * **Senior Accountant**: Posts monthly column totals from the Subsidiary Journals to the General Ledger Control Accounts.\n"
        f"- **Internal Control Benefit**:\n"
        f"  * If a debtors clerk fraudulently alters or reduces a friend's personal account balance in the Debtors Ledger without a genuine journal entry, the **Debtors List total** will no longer equal the **Debtors Control Account balance** at month-end!"
    )

    hints = make_hints(
        "Who posts to the Subsidiary Ledger vs who posts to the General Ledger Control Account?",
        "Separating the subsidiary ledger clerk from the general ledger accountant creates an independent cross-check that exposes unauthorized alterations.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("04_segregation_of_duties_enabled_by_control_accounts", q_text, options, ans_idx, worked, hints, d_spec)


def arch_05(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """05: Daily subsidiary posting vs monthly batch posting."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)

    q_text = (
        f"Contrast the **timing and frequency of postings** from the Subsidiary Journals (such as the Debtors Journal and Cash Receipts Journal) "
        f"to the **Debtors Ledger** versus to the **Debtors Control Account** in **{biz}** during {month}."
    )

    options = [
        f"Individual transactions are posted DAILY to personal accounts in the Debtors Ledger; column totals are posted MONTHLY (at the end of {month}) to the Debtors Control Account.",
        f"Both individual transactions and column totals are posted only once a year at financial year-end.",
        f"Column totals are posted daily to the Debtors Ledger; individual invoices are posted monthly to the Debtors Control Account.",
        f"Postings to the Debtors Ledger are optional, whereas postings to the Debtors Control Account happen weekly.",
    ]
    ans_idx = 0

    worked = (
        f"**Daily Personal Posting vs Monthly Batch Posting ({biz})**\n\n"
        f"- **Subsidiary Ledgers (Debtors Ledger & Creditors Ledger)**:\n"
        f"  * Updated **DAILY** from individual source documents/journal lines.\n"
        f"  * Why: The business must know a customer's exact up-to-date balance every day to enforce credit limits and answer account queries.\n"
        f"- **General Ledger Control Accounts (Debtors Control & Creditors Control)**:\n"
        f"  * Updated **MONTHLY** (on the final day of {month}) using the **column totals** of the subsidiary journals.\n"
        f"  * Why: Summarizes an entire month of activity into a single batch line per journal."
    )

    hints = make_hints(
        "How often do you need to know an individual customer's balance vs how often are journal columns totaled?",
        "Individual accounts in the subsidiary ledger are posted daily; journal column totals are posted to the control account at month-end.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("05_daily_subsidiary_posting_vs_monthly_batch_posting", q_text, options, ans_idx, worked, hints, d_spec)


def arch_06(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """06: Posting sources for Debtors Control Debit side."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When compiling the **Debtors Control Account** in the General Ledger of **{biz}**, which combination of transactions "
        f"and subsidiary journal sources is posted exclusively to the **DEBIT side** (increasing total trade receivables)?"
    )

    options = [
        "Credit sales (DJ), Dishonoured cheques / R/D (CPJ), Interest charged on overdue accounts (GJ), and Cancelled discount on R/D cheques (GJ).",
        "Cash received from debtors (CRJ), Discount allowed (CRJ), Debtors allowances (DAJ), and Bad debts written off (GJ).",
        "Credit purchases of merchandise (CJ), Payments to creditors (CPJ), and Discount received (CPJ).",
        "Cash sales of merchandise (CRJ) and Trade discounts granted on cash purchases.",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Control Account: Debit Side Posting Sources ({biz})**\n\n"
        f"- Because **Debtors Control** is an **Asset**, every transaction that **increases** the amount owed by customers is **DEBITED**:\n"
        f"  1. **Balance b/d**: Opening debit balance at the start of the month.\n"
        f"  2. **Sales (DJ)**: Total credit sales from the Debtors Journal.\n"
        f"  3. **Bank (CPJ)**: Dishonoured (R/D) cheques returned by the bank and petty cash/refunds paid to debtors.\n"
        f"  4. **Journal Debits (GJ)**: Interest charged on overdue accounts, cancellation of discount allowed on dishonoured cheques, and correction of under-charged errors."
    )

    hints = make_hints(
        "Debtors Control is an Asset. What transactions make customers owe the business MORE money?",
        "Credit sales (DJ), bounced R/D cheques (CPJ), and overdue interest/cancelled discounts (GJ) all increase debt on the Debit side.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="DEBTORS CONTROL ACCOUNT [B4]", is_debtors=True)
    return finish("06_debtors_control_debit_side_posting_sources", q_text, options, ans_idx, worked, hints, d_spec)


def arch_07(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """07: Posting sources for Debtors Control Credit side."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Which combination of transactions and subsidiary journal totals is posted to the **CREDIT side** "
        f"of the **Debtors Control Account** in the General Ledger of **{biz}** (decreasing total trade receivables)?"
    )

    options = [
        "Receipts from debtors (CRJ Bank), Discount allowed (CRJ), Returns and rebates (DAJ), Bad debts written off (GJ), and Contra transfers to Creditors (GJ).",
        "Credit sales of trading stock (DJ), Interest charged on overdue debtors (GJ), and Dishonoured R/D cheques (CPJ).",
        "Cash sales of goods (CRJ) and Bad debts recovered from previously written-off customers (CRJ).",
        "Credit purchases from suppliers (CJ) and Returns to suppliers (CAJ).",
    ]
    ans_idx = 0

    worked = (
        f"**Debtors Control Account: Credit Side Posting Sources ({biz})**\n\n"
        f"- Because **Debtors Control** is an **Asset**, every transaction that **reduces** what customers owe is **CREDITED**:\n"
        f"  1. **Bank and Discount Allowed (CRJ)**: Cash/EFT payments received from debtors plus prompt settlement discounts.\n"
        f"  2. **Debtors Allowances (DAJ)**: Goods returned by customers or price rebates granted as per credit notes.\n"
        f"  3. **Journal Credits (GJ)**: Bad debts written off as irrecoverable, contra set-off transfers to Creditors Control, and correction of overcharges.\n"
        f"- *Exam Trap*: **Bad Debts Recovered** is NEVER entered in Debtors Control (the debt was already written off; it goes to CRJ Bank and Bad Debts Recovered income)."
    )

    hints = make_hints(
        "What events reduce the amount that credit customers owe to the business?",
        "Customer payments & discounts (CRJ), returns/allowances (DAJ), and bad debts written off (GJ) are credited to Debtors Control.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="DEBTORS CONTROL ACCOUNT [B4]", is_debtors=True)
    return finish("07_debtors_control_credit_side_posting_sources", q_text, options, ans_idx, worked, hints, d_spec)


def arch_08(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """08: Posting sources for Creditors Control Credit side."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"When compiling the **Creditors Control Account** in the General Ledger of **{biz}**, which items are posted "
        f"to the **CREDIT side** (increasing total trade payables owed to suppliers)?"
    )

    options = [
        "Opening Credit Balance b/d, Total credit purchases of stock, assets, and consumables (CJ), and Interest charged by suppliers on overdue accounts (GJ).",
        "Payments made to suppliers (CPJ Bank), Discount received (CPJ), and Goods returned to suppliers (CAJ).",
        "Credit sales to customers (DJ) and Returns by customers (DAJ).",
        "Cash purchases of trading stock (CPJ) and Petty cash payments for stationery (PCJ).",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors Control Account: Credit Side Posting Sources ({biz})**\n\n"
        f"- Because **Creditors Control** is a **Current Liability**, every transaction that **increases** what {biz} owes suppliers is **CREDITED**:\n"
        f"  1. **Balance b/d**: Opening credit liability at the beginning of the month.\n"
        f"  2. **Sundry Purchases (CJ)**: Total credit purchases of trading stock, equipment, stationery, repairs, and services from the Creditors Journal.\n"
        f"  3. **Journal Credits (GJ)**: Interest charged by suppliers on overdue accounts, and corrections of understated supplier invoices."
    )

    hints = make_hints(
        "Creditors Control is a Liability. On which side do liabilities increase, and what makes you owe suppliers more?",
        "Liabilities increase on the Credit side: credit purchases (CJ) and interest charged by creditors (GJ).",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="CREDITORS CONTROL ACCOUNT [B8]", is_debtors=False)
    return finish("08_creditors_control_credit_side_posting_sources", q_text, options, ans_idx, worked, hints, d_spec)


def arch_09(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """09: Posting sources for Creditors Control Debit side."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    q_text = (
        f"Which combination of transactions and subsidiary journal sources is posted to the **DEBIT side** "
        f"of the **Creditors Control Account** in the General Ledger of **{biz}** (reducing the liability owed to suppliers)?"
    )

    options = [
        "Payments to creditors (CPJ Bank), Settlement discount received (CPJ), Returns/allowances granted by suppliers (CAJ), and Contra transfers from Debtors Control (GJ).",
        "Total credit purchases of merchandise and equipment (CJ) and Interest charged by creditors (GJ).",
        "Cash purchases of merchandise (CPJ) and Drawings of trading stock by the partners (GJ).",
        "Receipts from trade debtors (CRJ) and Bad debts written off (GJ).",
    ]
    ans_idx = 0

    worked = (
        f"**Creditors Control Account: Debit Side Posting Sources ({biz})**\n\n"
        f"- Because **Creditors Control** is a **Liability**, every transaction that **reduces** the debt owed to suppliers is **DEBITED**:\n"
        f"  1. **Bank and Discount Received (CPJ)**: Cheques/EFTs paid to creditors plus early settlement discounts earned.\n"
        f"  2. **Creditors Allowances (CAJ)**: Damaged goods returned to suppliers or overcharges deducted via debit/credit notes.\n"
        f"  3. **Journal Debits (GJ)**: Contra set-off transfers against Debtors Control and correction of over-credited supplier invoices."
    )

    hints = make_hints(
        "What events reduce the amount that the business owes to its credit suppliers?",
        "Payments & discounts received (CPJ), returns/allowances (CAJ), and contra transfers (GJ) are debited to Creditors Control.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="CREDITORS CONTROL ACCOUNT [B8]", is_debtors=False)
    return finish("09_creditors_control_debit_side_posting_sources", q_text, options, ans_idx, worked, hints, d_spec)


def arch_10(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """10: Balancing Debtors Control and Creditors Control at month-end."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    dc_bal = r.randint(60, 110) * 1000
    cc_bal = r.randint(40, 85) * 1000

    q_text = (
        f"At the end of {month}, the accountant of **{biz}** balances both Control Accounts in the General Ledger. "
        f"Debtors Control has a final net balance of **{rand_fmt(dc_bal)}**, and Creditors Control has a final net balance of **{rand_fmt(cc_bal)}**. "
        f"How are the closing (`Balance c/d`) and new opening (`Balance b/d`) entries positioned in each account?"
    )

    options = [
        f"Debtors Control: Balance c/d on Credit side, Balance b/d on Debit side ({rand_fmt(dc_bal)}); Creditors Control: Balance c/d on Debit side, Balance b/d on Credit side ({rand_fmt(cc_bal)}).",
        f"Debtors Control: Balance c/d on Debit side, Balance b/d on Credit side; Creditors Control: Balance c/d on Credit side, Balance b/d on Debit side.",
        f"Both accounts have Balance c/d on the Credit side and Balance b/d on the Debit side.",
        f"Both accounts are closed off to the Profit and Loss account with zero balances brought down.",
    ]
    ans_idx = 0

    worked = (
        f"**Balancing Control Accounts at Month-End ({biz})**\n\n"
        f"- **Debtors Control Account (Normal Debit Asset)**:\n"
        f"  * Debit total exceeds Credit total by `{rand_fmt(dc_bal)}`.\n"
        f"  * To equalize the columns on 31 {month}, enter **Balance c/d on the Credit side** (`{rand_fmt(dc_bal)}`).\n"
        f"  * On day 1 of the next month, bring down **Balance b/d on the Debit side** (`{rand_fmt(dc_bal)}`).\n"
        f"- **Creditors Control Account (Normal Credit Liability)**:\n"
        f"  * Credit total exceeds Debit total by `{rand_fmt(cc_bal)}`.\n"
        f"  * To equalize the columns on 31 {month}, enter **Balance c/d on the Debit side** (`{rand_fmt(cc_bal)}`).\n"
        f"  * On day 1 of the next month, bring down **Balance b/d on the Credit side** (`{rand_fmt(cc_bal)}`)."
    )

    hints = make_hints(
        "Remember: Balance c/d goes on the smaller side to make totals equal; Balance b/d goes on the larger (normal) side.",
        "Debtors Control has a normal Debit balance b/d (so c/d is on Credit). Creditors Control has a normal Credit balance b/d (so c/d is on Debit).",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(r, account_title="DEBTORS CONTROL ACCOUNT [B4]", is_debtors=True, open_bal=dc_bal)
    return finish("10_balancing_debtors_and_creditors_control_month_end", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 11–20: DEBTORS CONTROL RECONSTRUCTION & SUBSIDIARY LEDGER BALANCING
# =====================================================================

def arch_11(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """11: Reconstructing Debtors Control: calculating missing Opening Balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(35, 75) * 1000
    sales = r.randint(90, 150) * 1000
    rd_chq = r.randint(2, 6) * 1000
    rec_disc = r.randint(80, 120) * 1000
    allow = r.randint(4, 9) * 1000
    bad_debts = r.randint(2, 5) * 1000
    close_bal = open_bal + sales + rd_chq - (rec_disc + allow + bad_debts)

    q_text = (
        f"Reconstruct the **Debtors Control Account** of **{biz}** for {month} to determine the missing **Opening Balance on 1 {month}** from the following figures:\n"
        f"- Credit Sales (DJ): **{rand_fmt(sales)}**\n"
        f"- Dishonoured R/D Cheques (CPJ): **{rand_fmt(rd_chq)}**\n"
        f"- Bank & Discount Allowed (CRJ): **{rand_fmt(rec_disc)}**\n"
        f"- Debtors Allowances (DAJ): **{rand_fmt(allow)}**\n"
        f"- Bad Debts written off (GJ): **{rand_fmt(bad_debts)}**\n"
        f"- Closing Debit Balance on 31 {month}: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(open_bal)} (Debit balance on 1 {month}).",
        f"{rand_fmt(close_bal + sales - rec_disc)} (Debit balance on 1 {month}).",
        f"{rand_fmt(open_bal + rd_chq * 2)} (Debit balance on 1 {month}).",
        f"{rand_fmt(rec_disc + allow + bad_debts)} (Credit balance on 1 {month}).",
    ]
    ans_idx = 0

    tot_cr = rec_disc + allow + bad_debts + close_bal
    known_dr = sales + rd_chq

    worked = (
        f"**Reconstructing Missing Opening Debtors Balance ({biz})**\n\n"
        f"- **Step 1: Sum all Credit side entries (including Closing Balance c/d)**:\n"
        f"  * Bank & Discount (CRJ): `{rand_fmt(rec_disc)}`\n"
        f"  * Debtors Allowances (DAJ): `{rand_fmt(allow)}`\n"
        f"  * Bad Debts (GJ): `{rand_fmt(bad_debts)}`\n"
        f"  * Closing Balance c/d: `{rand_fmt(close_bal)}`\n"
        f"  * **Total Credits (= Total Debits)**: `{rand_fmt(tot_cr)}`\n"
        f"- **Step 2: Subtract known Debit additions**:\n"
        f"  * Known Debits = Credit Sales (`{rand_fmt(sales)}`) + R/D Cheques (`{rand_fmt(rd_chq)}`) = `{rand_fmt(known_dr)}`\n"
        f"  * **Opening Balance b/d**: `{rand_fmt(tot_cr)} - {rand_fmt(known_dr)} = {rand_fmt(open_bal)}`."
    )

    hints = make_hints(
        "In a T-Account, Total Debits must equal Total Credits. Sum the Credit side (including Balance c/d) and subtract known Debits.",
        f"Evaluate Total Credits carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "DEBTORS CONTROL ACCOUNT [B4]", True, open_bal, sales, rd_chq, rec_disc, allow, bad_debts
    )
    return finish("11_reconstructing_debtors_control_missing_opening_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_12(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """12: Reconstructing Debtors Control: calculating missing Credit Sales."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(40, 70) * 1000
    sales = r.randint(110, 180) * 1000
    int_gj = r.randint(1, 4) * 1000
    rec_disc = r.randint(95, 140) * 1000
    allow = r.randint(5, 10) * 1000
    bad_debts = r.randint(2, 6) * 1000
    close_bal = open_bal + sales + int_gj - (rec_disc + allow + bad_debts)

    q_text = (
        f"From the following information for **{biz}** during {month}, calculate the missing **Total Credit Sales (DJ)** figure:\n"
        f"- Opening Debtors Control balance: **{rand_fmt(open_bal)}**\n"
        f"- Interest charged on overdue accounts (GJ): **{rand_fmt(int_gj)}**\n"
        f"- Cash receipts & discount allowed (CRJ): **{rand_fmt(rec_disc)}**\n"
        f"- Returns & allowances (DAJ): **{rand_fmt(allow)}**\n"
        f"- Bad debts written off (GJ): **{rand_fmt(bad_debts)}**\n"
        f"- Closing Debtors Control balance: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(sales)}",
        f"{rand_fmt(sales - allow - bad_debts)}",
        f"{rand_fmt(rec_disc + close_bal)}",
        f"{rand_fmt(sales + open_bal)}",
    ]
    ans_idx = 0

    tot_cr = rec_disc + allow + bad_debts + close_bal

    worked = (
        f"**Calculating Missing Credit Sales from Debtors Control ({biz})**\n\n"
        f"- **Equilibrium Equation**:\n"
        f"  `$\\text{{Opening Balance}} + \\text{{Credit Sales}} + \\text{{Interest}} = \\text{{Receipts/Discount}} + \\text{{Allowances}} + \\text{{Bad Debts}} + \\text{{Closing Balance}}$`\n"
        f"- **Total Credit Side**:\n"
        f"  * `{rand_fmt(rec_disc)} + {rand_fmt(allow)} + {rand_fmt(bad_debts)} + {rand_fmt(close_bal)} = {rand_fmt(tot_cr)}`\n"
        f"- **Solve for Credit Sales (DJ)**:\n"
        f"  * `\\text{{Credit Sales}} = {rand_fmt(tot_cr)} - ({rand_fmt(open_bal)} + {rand_fmt(int_gj)}) = {rand_fmt(sales)}`."
    )

    hints = make_hints(
        "Use the Debtors Control equilibrium: Opening + Credit Sales + Other Debits = Total Credits + Closing Balance.",
        f"Evaluate Total Credit side carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "DEBTORS CONTROL ACCOUNT [B4]", True, open_bal, sales, int_gj, rec_disc, allow, bad_debts
    )
    return finish("12_reconstructing_debtors_control_missing_credit_sales", q_text, options, ans_idx, worked, hints, d_spec)


def arch_13(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """13: Reconstructing Debtors Control: calculating missing Collections from Debtors."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(50, 85) * 1000
    sales = r.randint(120, 190) * 1000
    rd_chq = r.randint(3, 7) * 1000
    rec_bank = r.randint(100, 150) * 1000
    disc_allowed = r.randint(3, 6) * 1000
    allow = r.randint(4, 9) * 1000
    close_bal = open_bal + sales + rd_chq - (rec_bank + disc_allowed + allow)

    q_text = (
        f"Determine the actual **Cash Receipts from Debtors (CRJ Bank column)** for **{biz}** during {month} given:\n"
        f"- Opening Debtors Control balance: **{rand_fmt(open_bal)}**\n"
        f"- Credit Sales (DJ): **{rand_fmt(sales)}**\n"
        f"- Dishonoured Cheques (CPJ): **{rand_fmt(rd_chq)}**\n"
        f"- Discount Allowed to debtors (CRJ): **{rand_fmt(disc_allowed)}**\n"
        f"- Debtors Allowances (DAJ): **{rand_fmt(allow)}**\n"
        f"- Closing Debtors Control balance: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(rec_bank)}",
        f"{rand_fmt(rec_bank + disc_allowed)}",
        f"{rand_fmt(rec_bank - rd_chq)}",
        f"{rand_fmt(open_bal + sales - close_bal)}",
    ]
    ans_idx = 0

    tot_dr = open_bal + sales + rd_chq
    other_cr = disc_allowed + allow + close_bal

    worked = (
        f"**Calculating Missing Collections from Debtors ({biz})**\n\n"
        f"- **Step 1: Calculate Total Debit Side**:\n"
        f"  * `{rand_fmt(open_bal)} + {rand_fmt(sales)} + {rand_fmt(rd_chq)} = {rand_fmt(tot_dr)}`\n"
        f"- **Step 2: Sum Known Credit Items + Closing Balance**:\n"
        f"  * Discount Allowed (`{rand_fmt(disc_allowed)}`) + Allowances (`{rand_fmt(allow)}`) + Closing Balance (`{rand_fmt(close_bal)}`) = `{rand_fmt(other_cr)}`\n"
        f"- **Step 3: Solve for Cash Receipts (CRJ Bank)**:\n"
        f"  * `{rand_fmt(tot_dr)} - {rand_fmt(other_cr)} = {rand_fmt(rec_bank)}`."
    )

    hints = make_hints(
        "Find Total Debits first, then subtract all known Credit items (including Discount Allowed, Allowances, and Closing Balance).",
        f"Evaluate Total Debits carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "DEBTORS CONTROL ACCOUNT [B4]", True, open_bal, sales, rd_chq, rec_bank + disc_allowed, allow, 0
    )
    return finish("13_reconstructing_debtors_control_missing_collections", q_text, options, ans_idx, worked, hints, d_spec)


def arch_14(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """14: Debtors List extraction from Subsidiary Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    d1 = r.randint(12, 28) * 1000
    d2 = r.randint(15, 35) * 1000
    d3 = r.randint(8, 22) * 1000
    d4_cr = r.randint(1, 3) * 1000  # minor credit balance
    net_list = d1 + d2 + d3 - d4_cr

    q_text = (
        f"At month-end, the individual personal accounts in the **Debtors Ledger** of **{biz}** show the following balances:\n"
        f"- Debtor A. Adams: **{rand_fmt(d1)}** (Debit)\n"
        f"- Debtor B. Botha: **{rand_fmt(d2)}** (Debit)\n"
        f"- Debtor C. Cele: **{rand_fmt(d3)}** (Debit)\n"
        f"- Debtor D. Dlamini: **{rand_fmt(d4_cr)}** (Credit — overpayment)\n"
        f"What is the **net total of the Debtors List** that must reconcile with the General Ledger Debtors Control Account?"
    )

    options = [
        f"{rand_fmt(net_list)} (Net Debit total: sum of debit balances {rand_fmt(d1 + d2 + d3)} less credit balance {rand_fmt(d4_cr)}).",
        f"{rand_fmt(d1 + d2 + d3 + d4_cr)} (Adding all balances regardless of Debit or Credit signs).",
        f"{rand_fmt(d1 + d2 + d3)} (Ignoring credit balances completely).",
        f"{rand_fmt(d4_cr)} (Only the credit balance is transferred to the Control Account).",
    ]
    ans_idx = 0

    worked = (
        f"**Extracting the Debtors List Total ({biz})**\n\n"
        f"- When extracting the **List of Debtors** from the Debtors Ledger:\n"
        f"  * **Debit Balances (+)**:\n"
        f"    - A. Adams: `{rand_fmt(d1)}`\n"
        f"    - B. Botha: `{rand_fmt(d2)}`\n"
        f"    - C. Cele: `{rand_fmt(d3)}`\n"
        f"    - Subtotal Debits: `{rand_fmt(d1 + d2 + d3)}`\n"
        f"  * **Less Credit Balance (-)**:\n"
        f"    - D. Dlamini (overpayment): `-{rand_fmt(d4_cr)}`\n"
        f"  * **Net Debtors List Total**: `{rand_fmt(d1 + d2 + d3)} - {rand_fmt(d4_cr)} = {rand_fmt(net_list)}`.\n"
        f"- Because all entries in the journals were posted to the single Debtors Control account, the Control Account balance equals the **net** total (`{rand_fmt(net_list)}`)."
    )

    hints = make_hints(
        "How does a credit balance (overpayment) in a debtor's account affect the net total of the Debtors List?",
        "Debit balances are added together, and any credit balance in the Debtors Ledger is subtracted to match the net Control Account.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors", balance_amt=net_list)
    return finish("14_debtors_list_extraction_from_subsidiary_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_15(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """15: Reconciling Debtors List total with Debtors Control account balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ctrl_pre = r.randint(65, 95) * 1000
    dj_undercast = r.randint(2, 5) * 1000
    omitted_posting = r.randint(3, 6) * 1000
    true_bal = ctrl_pre + dj_undercast
    list_pre = true_bal - omitted_posting

    q_text = (
        f"Before reconciliation, **{biz}**'s Debtors Control Account balance is **{rand_fmt(ctrl_pre)}**, while the Debtors List total is **{rand_fmt(list_pre)}**. "
        f"An investigation reveals two errors:\n"
        f"  1. The Debtors Journal (DJ) total was **undercast** (under-added) by **{rand_fmt(dj_undercast)}**.\n"
        f"  2. An invoice of **{rand_fmt(omitted_posting)}** was correctly entered in the DJ, but was **never posted** to the customer's personal account in the Debtors Ledger.\n"
        f"What is the **true reconciled balance** of both the Debtors Control Account and the Debtors List?"
    )

    options = [
        f"{rand_fmt(true_bal)} (Debtors Control: {rand_fmt(ctrl_pre)} + {rand_fmt(dj_undercast)}; Debtors List: {rand_fmt(list_pre)} + {rand_fmt(omitted_posting)}).",
        f"{rand_fmt(ctrl_pre - dj_undercast)} for both accounts.",
        f"{rand_fmt(list_pre + dj_undercast + omitted_posting)} for both accounts.",
        f"{rand_fmt(ctrl_pre)} (no adjustments are needed).",
    ]
    ans_idx = 0

    worked = (
        f"**Reconciling Debtors Control & Debtors List ({biz})**\n\n"
        f"- **Error 1 (DJ total undercast by {rand_fmt(dj_undercast)})**:\n"
        f"  * Individual invoices were posted daily to the Debtors List correctly, so the List is unaffected.\n"
        f"  * Only the monthly batch total posted to **Debtors Control** was too low $\\rightarrow$ **Add `{rand_fmt(dj_undercast)}` to Debtors Control**:\n"
        f"    `{rand_fmt(ctrl_pre)} + {rand_fmt(dj_undercast)} = {rand_fmt(true_bal)}`.\n"
        f"- **Error 2 (Invoice of {rand_fmt(omitted_posting)} omitted from personal account)**:\n"
        f"  * Because it was entered in the DJ, it is already included in the DJ total (Control Account).\n"
        f"  * Only the **Debtors List** missed the posting $\\rightarrow$ **Add `{rand_fmt(omitted_posting)}` to Debtors List**:\n"
        f"    `{rand_fmt(list_pre)} + {rand_fmt(omitted_posting)} = {rand_fmt(true_bal)}`.\n"
        f"- **Reconciled Equilibrium**: Both equal **{rand_fmt(true_bal)}**!"
    )

    hints = make_hints(
        "Which error affects the batch total (Control Account) and which affects the individual posting (Debtors List)?",
        "Undercasting the DJ affects only Debtors Control. Omitting an individual posting from the DJ affects only the Debtors List.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=1)
    return finish("15_reconciling_debtors_list_with_debtors_control_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_16(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """16: Correcting errors affecting only the Debtors Control account."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    daj_overcast = r.randint(15, 45) * 100

    q_text = (
        f"While reconciling the control accounts of **{biz}**, the bookkeeper discovers that the **Debtors Allowances Journal (DAJ)** column total "
        f"was **overcast** (over-added) by **{rand_fmt(daj_overcast)}**. "
        f"How must this error be corrected?"
    )

    options = [
        f"Debit the Debtors Control Account (and Credit Debtors Allowances) with {rand_fmt(daj_overcast)}; the Debtors List is NOT affected.",
        f"Credit the Debtors Control Account with {rand_fmt(daj_overcast)} and deduct {rand_fmt(daj_overcast)} from the Debtors List.",
        f"Add {rand_fmt(daj_overcast)} to the Debtors List only; the Debtors Control Account is already correct.",
        f"Debit the Bank Account and Credit the Debtors List with {rand_fmt(daj_overcast)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Overcast DAJ Total ({biz})**\n\n"
        f"- **Why the Debtors List is unaffected**: Individual credit notes were posted daily from the DAJ lines to personal accounts using their true amounts.\n"
        f"- **Effect on Debtors Control**:\n"
        f"  * The DAJ total is posted to the **Credit side** of Debtors Control (and Debit side of Debtors Allowances).\n"
        f"  * Because the total was overcast by `{rand_fmt(daj_overcast)}`, Debtors Control was **credited with too much** (understating the asset balance).\n"
        f"- **Correction**:\n"
        f"  * **Debit Debtors Control** with `{rand_fmt(daj_overcast)}` (restoring the asset balance).\n"
        f"  * **Credit Debtors Allowances** with `{rand_fmt(daj_overcast)}`."
    )

    hints = make_hints(
        "Does a column total addition error affect individual personal postings? Which side of Debtors Control receives the DAJ total?",
        "DAJ total is credited to Debtors Control. Since too much was credited, Debit Debtors Control to fix it. List is unchanged.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=1)
    return finish("16_correcting_errors_affecting_only_debtors_control", q_text, options, ans_idx, worked, hints, d_spec)


def arch_17(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """17: Correcting errors affecting only the Debtors Ledger List."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amt = r.randint(12, 35) * 100
    double_amt = amt * 2

    q_text = (
        f"A credit sale invoice of **{rand_fmt(amt)}** to customer P. Pillay was correctly entered in the Debtors Journal (DJ) of **{biz}**, "
        f"but when posting to P. Pillay's personal account in the Debtors Ledger, the clerk mistakenly posted it to the **CREDIT side** instead of the Debit side. "
        f"How is this error corrected?"
    )

    options = [
        f"Debit P. Pillay's account in the Debtors Ledger (and increase the Debtors List total) by {rand_fmt(double_amt)}; no entry is made in the Debtors Control Account.",
        f"Debit P. Pillay's account in the Debtors Ledger by {rand_fmt(amt)} and Debit Debtors Control by {rand_fmt(amt)}.",
        f"Credit the Debtors Control Account by {rand_fmt(double_amt)} to match the Debtors List.",
        f"Record a new invoice of {rand_fmt(double_amt)} in the Debtors Journal.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Wrong-Side Posting in Debtors Ledger ({biz})**\n\n"
        f"- **Why Debtors Control is unaffected**: The invoice was correctly recorded in the DJ, so the monthly DJ total posted to Debtors Control is 100% accurate.\n"
        f"- **Impact on P. Pillay's Personal Account (Debtors List)**:\n"
        f"  * Should have been **Debited** (`+{rand_fmt(amt)}`).\n"
        f"  * Was mistakenly **Credited** (`-{rand_fmt(amt)}`).\n"
        f"  * This created a double error of `{rand_fmt(amt)} + {rand_fmt(amt)} = {rand_fmt(double_amt)}`!\n"
        f"- **Correction**:\n"
        f"  * **Debit P. Pillay's personal account** (and add to the **Debtors List**) by **{rand_fmt(double_amt)}**:\n"
        f"    - First `{rand_fmt(amt)}` cancels the erroneous credit.\n"
        f"    - Second `{rand_fmt(amt)}` records the true debit sale."
    )

    hints = make_hints(
        "If an entry is correct in the journal, is the Control Account affected? What happens when you credit instead of debit?",
        "Posting to the wrong side creates a discrepancy of DOUBLE the amount (2 x R" + str(amt) + ") in the Debtors List only.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("17_correcting_errors_affecting_only_debtors_ledger_list", q_text, options, ans_idx, worked, hints, d_spec)


def arch_18(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """18: Correcting errors affecting BOTH Debtors Control and Debtors List."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inv_amt = r.randint(25, 65) * 100

    q_text = (
        f"During the month-end audit of **{biz}**, it is discovered that credit sales invoice No. 714 for **{rand_fmt(inv_amt)}** "
        f"issued to debtor L. Mthembu was misplaced in a desk drawer and **completely omitted from the Debtors Journal (DJ)**. "
        f"What is the required correction for the Control Account and the Debtors List?"
    )

    options = [
        f"Increase (Debit) BOTH the Debtors Control Account and L. Mthembu's account on the Debtors List by {rand_fmt(inv_amt)}.",
        f"Increase only the Debtors Control Account by {rand_fmt(inv_amt)}; the Debtors List is unaffected.",
        f"Increase only the Debtors List by {rand_fmt(inv_amt)}; the Debtors Control Account is unaffected.",
        f"Decrease both the Debtors Control Account and the Debtors List by {rand_fmt(inv_amt)}.",
    ]
    ans_idx = 0

    worked = (
        f"**Correcting Complete Omission from Subsidiary Journal ({biz})**\n\n"
        f"- **Diagnostic Rule (Quadrant 3)**: When a source document is omitted from a subsidiary journal (or entered at the wrong amount in the journal), the error flows into **BOTH**:\n"
        f"  1. The individual daily posting to the **Subsidiary Ledger (Debtors List)**, AND\n"
        f"  2. The monthly column total posted to the **General Ledger Control Account**.\n"
        f"- **Correction**:\n"
        f"  * Record the omitted invoice (`{rand_fmt(inv_amt)}`) in the DJ / General Journal:\n"
        f"  * **Debtors Control Account**: Debit `+{rand_fmt(inv_amt)}`\n"
        f"  * **Debtors List (L. Mthembu)**: Debit `+{rand_fmt(inv_amt)}`."
    )

    hints = make_hints(
        "If an invoice was never written into the Debtors Journal, did it ever reach the personal account or the monthly total?",
        "It missed both! Therefore, both the Debtors Control Account and the Debtors List must be increased (debited).",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=3)
    return finish("18_correcting_errors_affecting_both_debtors_control_and_list", q_text, options, ans_idx, worked, hints, d_spec)


def arch_19(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """19: Handling minor credit balances in Debtors Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cr_bal = r.randint(800, 2800)

    q_text = (
        f"In the Debtors Ledger of **{biz}**, customer K. Naidoo's personal account shows an unusual **CREDIT balance of {rand_fmt(cr_bal)}** at month-end. "
        f"Which business occurrence legitimately causes a debtor's account to have a credit balance?"
    )

    options = [
        "The customer settled their account in full and subsequently returned damaged goods (credit note issued in DAJ), or overpaid their account.",
        "The customer purchased additional merchandise on credit without paying their previous balance.",
        "The customer's cheque was returned by the bank dishonoured (marked Refer to Drawer).",
        "The business charged overdue interest on the customer's unpaid balance.",
    ]
    ans_idx = 0

    worked = (
        f"**Causes of Credit Balances in Debtors Ledger ({biz})**\n\n"
        f"- Normally, debtors have **Debit balances** (they owe money to {biz}).\n"
        f"- However, a temporary **Credit balance (`{rand_fmt(cr_bal)}`)** arises when `{biz}` owes money/credit back to the customer due to:\n"
        f"  1. **Returns After Settlement**: The debtor paid their full account, and later returned defective goods (credited via DAJ).\n"
        f"  2. **Overpayment**: The debtor accidentally transferred more than the invoice amount.\n"
        f"  3. **Advance Deposit**: The customer paid a cash deposit in advance for special-order goods not yet invoiced."
    )

    hints = make_hints(
        "What would make the business owe money to a customer instead of the customer owing the business?",
        "Overpaying an account, returning goods after paying in full, or paying an advance deposit creates a credit balance.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors")
    return finish("19_handling_minor_credit_balances_in_debtors_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_20(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """20: Financial statement disclosure of Debtors with credit balances."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    tot_dr_debtors = r.randint(75, 120) * 1000
    cr_debtor = r.randint(2, 5) * 1000
    net_ctrl = tot_dr_debtors - cr_debtor

    q_text = (
        f"At financial year-end, the Debtors List of **{biz}** consists of customers with debit balances totaling **{rand_fmt(tot_dr_debtors)}** "
        f"and one customer with a credit balance of **{rand_fmt(cr_debtor)}** (net Debtors Control balance = **{rand_fmt(net_ctrl)}**). "
        f"Under South African GAAP (No Offsetting / Prudence rule), how must these balances be disclosed in the notes to the Balance Sheet?"
    )

    options = [
        f"Disclose {rand_fmt(tot_dr_debtors)} under Trade Debtors in Note 5 (Trade and other receivables), and disclose {rand_fmt(cr_debtor)} under 'Debtors with credit balances' in Note 8 (Trade and other payables).",
        f"Disclose only the net figure of {rand_fmt(net_ctrl)} in Note 5 (Trade and other receivables) and ignore the credit balance.",
        f"Write off the {rand_fmt(cr_debtor)} credit balance to Bad Debts Recovered in the Income Statement.",
        f"Deduct {rand_fmt(cr_debtor)} from Petty Cash in Note 6 (Cash and cash equivalents).",
    ]
    ans_idx = 0

    worked = (
        f"**Balance Sheet Disclosure of Debtors with Credit Balances ({biz})**\n\n"
        f"- **GAAP Rule Against Offsetting**: Assets and Liabilities must NEVER be netted off against each other in published financial statements.\n"
        f"- **Grossing-Up Disclosure**:\n"
        f"  1. **Note 5: Trade and Other Receivables (Current Asset)**:\n"
        f"     * Trade Debtors = `{rand_fmt(net_ctrl)} + {rand_fmt(cr_debtor)} = {rand_fmt(tot_dr_debtors)}` (the full gross debit balances).\n"
        f"  2. **Note 8: Trade and Other Payables (Current Liability)**:\n"
        f"     * Include a line item: **Debtors with credit balances: `{rand_fmt(cr_debtor)}`** (because the business owes this credit back to the customer)."
    )

    hints = make_hints(
        "Can you hide a liability inside an asset note on the Balance Sheet?",
        "No! Gross debit balances go to Trade and other receivables (Note 5), while credit balances in the Debtors Ledger are disclosed under Trade and other payables (Note 8).",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Debtors", balance_amt=net_ctrl)
    return finish("20_financial_statement_disclosure_of_debtors_credit_balances", q_text, options, ans_idx, worked, hints, d_spec)


# =====================================================================
# 21–25: CREDITORS CONTROL RECONSTRUCTION & SUBSIDIARY LEDGER BALANCING
# =====================================================================

def arch_21(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """21: Reconstructing Creditors Control: calculating missing Opening Balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(30, 65) * 1000
    purch_cj = r.randint(85, 140) * 1000
    int_gj = r.randint(1, 3) * 1000
    pay_disc = r.randint(75, 115) * 1000
    allow_caj = r.randint(3, 8) * 1000
    close_bal = open_bal + purch_cj + int_gj - (pay_disc + allow_caj)

    q_text = (
        f"Reconstruct the **Creditors Control Account** of **{biz}** for {month} to find the missing **Opening Credit Balance on 1 {month}**:\n"
        f"- Total Credit Purchases (CJ): **{rand_fmt(purch_cj)}**\n"
        f"- Interest charged by suppliers (GJ): **{rand_fmt(int_gj)}**\n"
        f"- Payments & Discount Received (CPJ): **{rand_fmt(pay_disc)}**\n"
        f"- Returns & Allowances (CAJ): **{rand_fmt(allow_caj)}**\n"
        f"- Closing Credit Balance on 31 {month}: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(open_bal)} (Credit balance on 1 {month}).",
        f"{rand_fmt(close_bal + purch_cj - pay_disc)} (Credit balance on 1 {month}).",
        f"{rand_fmt(open_bal + allow_caj * 2)} (Debit balance on 1 {month}).",
        f"{rand_fmt(pay_disc + allow_caj)} (Credit balance on 1 {month}).",
    ]
    ans_idx = 0

    tot_dr = pay_disc + allow_caj + close_bal
    known_cr = purch_cj + int_gj

    worked = (
        f"**Reconstructing Missing Opening Creditors Balance ({biz})**\n\n"
        f"- **Step 1: Sum all Debit side entries (including Closing Balance c/d)**:\n"
        f"  * Bank & Discount Received (CPJ): `{rand_fmt(pay_disc)}`\n"
        f"  * Creditors Allowances (CAJ): `{rand_fmt(allow_caj)}`\n"
        f"  * Closing Balance c/d: `{rand_fmt(close_bal)}`\n"
        f"  * **Total Debits (= Total Credits)**: `{rand_fmt(tot_dr)}`\n"
        f"- **Step 2: Subtract known Credit additions**:\n"
        f"  * Known Credits = Purchases (`{rand_fmt(purch_cj)}`) + Interest (`{rand_fmt(int_gj)}`) = `{rand_fmt(known_cr)}`\n"
        f"  * **Opening Balance b/d**: `{rand_fmt(tot_dr)} - {rand_fmt(known_cr)} = {rand_fmt(open_bal)}`."
    )

    hints = make_hints(
        "In Creditors Control, Balance c/d is on the Debit side. Sum the Debit side and subtract known Credit additions.",
        f"Evaluate Total Debit side carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "CREDITORS CONTROL ACCOUNT [B8]", False, open_bal, purch_cj, int_gj, pay_disc, allow_caj, 0
    )
    return finish("21_reconstructing_creditors_control_missing_opening_balance", q_text, options, ans_idx, worked, hints, d_spec)


def arch_22(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """22: Reconstructing Creditors Control: calculating missing Credit Purchases."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(40, 75) * 1000
    purch_cj = r.randint(95, 165) * 1000
    pay_disc = r.randint(80, 130) * 1000
    allow_caj = r.randint(4, 9) * 1000
    contra_gj = r.randint(2, 5) * 1000
    close_bal = open_bal + purch_cj - (pay_disc + allow_caj + contra_gj)

    q_text = (
        f"Calculate the missing **Total Credit Purchases (CJ)** for **{biz}** during {month} from the following Creditors Control data:\n"
        f"- Opening Creditors Control balance: **{rand_fmt(open_bal)}**\n"
        f"- Payments & Discount Received (CPJ): **{rand_fmt(pay_disc)}**\n"
        f"- Creditors Allowances (CAJ): **{rand_fmt(allow_caj)}**\n"
        f"- Contra transfers from Debtors Ledger (GJ): **{rand_fmt(contra_gj)}**\n"
        f"- Closing Creditors Control balance: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(purch_cj)}",
        f"{rand_fmt(purch_cj - allow_caj - contra_gj)}",
        f"{rand_fmt(pay_disc + close_bal)}",
        f"{rand_fmt(purch_cj + open_bal)}",
    ]
    ans_idx = 0

    tot_dr = pay_disc + allow_caj + contra_gj + close_bal

    worked = (
        f"**Calculating Missing Credit Purchases from Creditors Control ({biz})**\n\n"
        f"- **Equilibrium Equation**:\n"
        f"  `$\\text{{Opening Balance}} + \\text{{Credit Purchases (CJ)}} = \\text{{Payments/Discount}} + \\text{{Allowances}} + \\text{{Contra}} + \\text{{Closing Balance}}$`\n"
        f"- **Total Debit Side**:\n"
        f"  * `{rand_fmt(pay_disc)} + {rand_fmt(allow_caj)} + {rand_fmt(contra_gj)} + {rand_fmt(close_bal)} = {rand_fmt(tot_dr)}`\n"
        f"- **Solve for Credit Purchases (CJ)**:\n"
        f"  * `\\text{{Credit Purchases}} = {rand_fmt(tot_dr)} - {rand_fmt(open_bal)} = {rand_fmt(purch_cj)}`."
    )

    hints = make_hints(
        "Sum all Debit entries in Creditors Control (including Closing Balance c/d) and subtract the Opening Credit Balance.",
        f"Evaluate Total Debit side carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "CREDITORS CONTROL ACCOUNT [B8]", False, open_bal, purch_cj, 0, pay_disc, allow_caj, contra_gj
    )
    return finish("22_reconstructing_creditors_control_missing_credit_purchases", q_text, options, ans_idx, worked, hints, d_spec)


def arch_23(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """23: Reconstructing Creditors Control: calculating missing Payments to Creditors."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    month, _, _ = pick(r, MONTHS_SEQUENCE)
    open_bal = r.randint(45, 80) * 1000
    purch_cj = r.randint(100, 160) * 1000
    pay_bank = r.randint(85, 130) * 1000
    disc_rec = r.randint(3, 6) * 1000
    allow_caj = r.randint(4, 8) * 1000
    close_bal = open_bal + purch_cj - (pay_bank + disc_rec + allow_caj)

    q_text = (
        f"Determine the actual **Cash / EFT Payments to Creditors (CPJ Bank column)** for **{biz}** during {month} given:\n"
        f"- Opening Creditors Control balance: **{rand_fmt(open_bal)}**\n"
        f"- Credit Purchases (CJ): **{rand_fmt(purch_cj)}**\n"
        f"- Discount Received from creditors (CPJ): **{rand_fmt(disc_rec)}**\n"
        f"- Returns & Allowances (CAJ): **{rand_fmt(allow_caj)}**\n"
        f"- Closing Creditors Control balance: **{rand_fmt(close_bal)}**"
    )

    options = [
        f"{rand_fmt(pay_bank)}",
        f"{rand_fmt(pay_bank + disc_rec)}",
        f"{rand_fmt(pay_bank - allow_caj)}",
        f"{rand_fmt(open_bal + purch_cj - close_bal)}",
    ]
    ans_idx = 0

    tot_cr = open_bal + purch_cj
    known_dr = disc_rec + allow_caj + close_bal

    worked = (
        f"**Calculating Missing Payments to Creditors ({biz})**\n\n"
        f"- **Step 1: Calculate Total Credit Side**:\n"
        f"  * Opening Balance (`{rand_fmt(open_bal)}`) + Credit Purchases (`{rand_fmt(purch_cj)}`) = `{rand_fmt(tot_cr)}`\n"
        f"- **Step 2: Sum Known Debit Items + Closing Balance**:\n"
        f"  * Discount Received (`{rand_fmt(disc_rec)}`) + Allowances (`{rand_fmt(allow_caj)}`) + Closing Balance (`{rand_fmt(close_bal)}`) = `{rand_fmt(known_dr)}`\n"
        f"- **Step 3: Isolate Cash Payments (CPJ Bank)**:\n"
        f"  * `{rand_fmt(tot_cr)} - {rand_fmt(known_dr)} = {rand_fmt(pay_bank)}`."
    )

    hints = make_hints(
        "Find Total Credits first, then subtract Discount Received, Allowances, and the Closing Balance.",
        f"Evaluate Total Credits carefully and verify the Rand or percentage value.",
        worked,
    )

    d_spec = build_t_account_control_reconstruction_svg(
        r, "CREDITORS CONTROL ACCOUNT [B8]", False, open_bal, purch_cj, 0, pay_bank + disc_rec, allow_caj, 0
    )
    return finish("23_reconstructing_creditors_control_missing_payments", q_text, options, ans_idx, worked, hints, d_spec)


def arch_24(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """24: Creditors List extraction from Subsidiary Ledger."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    c1 = r.randint(15, 32) * 1000
    c2 = r.randint(18, 38) * 1000
    c3 = r.randint(10, 24) * 1000
    c4_dr = r.randint(1, 3) * 1000  # minor debit balance
    net_list = c1 + c2 + c3 - c4_dr

    q_text = (
        f"The individual supplier accounts in the **Creditors Ledger** of **{biz}** reflect the following balances at month-end:\n"
        f"- Supplier Alpha Ltd: **{rand_fmt(c1)}** (Credit)\n"
        f"- Supplier Beta Wholesalers: **{rand_fmt(c2)}** (Credit)\n"
        f"- Supplier Gamma Mills: **{rand_fmt(c3)}** (Credit)\n"
        f"- Supplier Delta Distributors: **{rand_fmt(c4_dr)}** (Debit — goods returned after full settlement)\n"
        f"What is the **net total of the Creditors List** that must reconcile with the Creditors Control Account?"
    )

    options = [
        f"{rand_fmt(net_list)} (Net Credit total: sum of credit balances {rand_fmt(c1 + c2 + c3)} less debit balance {rand_fmt(c4_dr)}).",
        f"{rand_fmt(c1 + c2 + c3 + c4_dr)} (Adding all supplier balances together irrespective of sign).",
        f"{rand_fmt(c1 + c2 + c3)} (Excluding any supplier with a debit balance).",
        f"{rand_fmt(c4_dr)} (Only the debit balance is reconciled).",
    ]
    ans_idx = 0

    worked = (
        f"**Extracting the Creditors List Total ({biz})**\n\n"
        f"- In the **Creditors Ledger**, normal balances are **Credit balances** (liabilities owed to suppliers):\n"
        f"  * **Credit Balances (+)**:\n"
        f"    - Alpha Ltd: `{rand_fmt(c1)}`\n"
        f"    - Beta Wholesalers: `{rand_fmt(c2)}`\n"
        f"    - Gamma Mills: `{rand_fmt(c3)}`\n"
        f"    - Subtotal Credits: `{rand_fmt(c1 + c2 + c3)}`\n"
        f"  * **Less Debit Balance (-)**:\n"
        f"    - Delta Distributors: `-{rand_fmt(c4_dr)}`\n"
        f"  * **Net Creditors List Total**: `{rand_fmt(c1 + c2 + c3)} - {rand_fmt(c4_dr)} = {rand_fmt(net_list)}`."
    )

    hints = make_hints(
        "Normal creditor balances are Credits. How does a minor Debit balance in the Creditors Ledger affect the net list total?",
        "Sum all Credit balances and subtract any Debit balance to arrive at the net Creditors List total.",
        worked,
    )

    d_spec = build_control_account_flowchart_svg(r, business_name=biz, control_type="Creditors", balance_amt=net_list)
    return finish("24_creditors_list_extraction_from_subsidiary_ledger", q_text, options, ans_idx, worked, hints, d_spec)


def arch_25(seed: int, **kwargs: Any) -> Dict[str, Any]:
    """25: Reconciling Creditors List total with Creditors Control balance."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    ctrl_pre = r.randint(55, 85) * 1000
    cj_overcast = r.randint(2, 4) * 1000
    unposted_cpj = r.randint(3, 6) * 1000
    true_bal = ctrl_pre - cj_overcast
    list_pre = true_bal + unposted_cpj

    q_text = (
        f"On 31 May, **{biz}**'s Creditors Control Account shows a credit balance of **{rand_fmt(ctrl_pre)}**, while the Creditors List total is **{rand_fmt(list_pre)}**. "
        f"Two errors are discovered:\n"
        f"  1. The Creditors Journal (CJ) column total was **overcast** by **{rand_fmt(cj_overcast)}**.\n"
        f"  2. An EFT payment of **{rand_fmt(unposted_cpj)}** to a supplier was correctly entered in the CPJ, but was **not posted** to the supplier's personal account in the Creditors Ledger.\n"
        f"Calculate the **true reconciled balance** for both the Creditors Control Account and the Creditors List."
    )

    options = [
        f"{rand_fmt(true_bal)} for both accounts.",
        f"{rand_fmt(ctrl_pre + cj_overcast)} for both accounts.",
        f"{rand_fmt(list_pre + unposted_cpj)} for both accounts.",
        f"{rand_fmt(ctrl_pre - unposted_cpj)} for both accounts.",
    ]
    ans_idx = 0

    worked = (
        f"**Reconciling Creditors Control & Creditors List ({biz})**\n\n"
        f"- **Error 1 (CJ total overcast by {rand_fmt(cj_overcast)})**:\n"
        f"  * Affects **Creditors Control only** (Credited with too much).\n"
        f"  * Debit (reduce) Creditors Control: `{rand_fmt(ctrl_pre)} - {rand_fmt(cj_overcast)} = {rand_fmt(true_bal)}`.\n"
        f"- **Error 2 (Payment of {rand_fmt(unposted_cpj)} not posted to supplier account)**:\n"
        f"  * Already included in CPJ total (so Creditors Control is already reduced).\n"
        f"  * Affects **Creditors List only** $\\rightarrow$ Debit (reduce) the supplier's account on the List:\n"
        f"    `{rand_fmt(list_pre)} - {rand_fmt(unposted_cpj)} = {rand_fmt(true_bal)}`.\n"
        f"- **Reconciled Balance**: Both equal **{rand_fmt(true_bal)}**!"
    )

    hints = make_hints(
        "Overcasting the CJ inflated the Control Account. Omitting a payment from a supplier's personal account left the List too high.",
        f"Subtract {rand_fmt(cj_overcast)} from Creditors Control, and subtract {rand_fmt(unposted_cpj)} from the Creditors List.",
        worked,
    )

    d_spec = build_error_correction_impact_matrix_svg(r, active_quadrant=2)
    return finish("25_reconciling_creditors_list_with_creditors_control_balance", q_text, options, ans_idx, worked, hints, d_spec)


# Register builders
BUILDERS_01_25: Dict[str, Callable[[int], Dict[str, Any]]] = {
    "01_concept_and_purpose_of_control_accounts": arch_01,
    "02_debtors_control_account_nature_and_normal_balance": arch_02,
    "03_creditors_control_account_nature_and_normal_balance": arch_03,
    "04_segregation_of_duties_enabled_by_control_accounts": arch_04,
    "05_daily_subsidiary_posting_vs_monthly_batch_posting": arch_05,
    "06_debtors_control_debit_side_posting_sources": arch_06,
    "07_debtors_control_credit_side_posting_sources": arch_07,
    "08_creditors_control_credit_side_posting_sources": arch_08,
    "09_creditors_control_debit_side_posting_sources": arch_09,
    "10_balancing_debtors_and_creditors_control_month_end": arch_10,
    "11_reconstructing_debtors_control_missing_opening_balance": arch_11,
    "12_reconstructing_debtors_control_missing_credit_sales": arch_12,
    "13_reconstructing_debtors_control_missing_collections": arch_13,
    "14_debtors_list_extraction_from_subsidiary_ledger": arch_14,
    "15_reconciling_debtors_list_with_debtors_control_balance": arch_15,
    "16_correcting_errors_affecting_only_debtors_control": arch_16,
    "17_correcting_errors_affecting_only_debtors_ledger_list": arch_17,
    "18_correcting_errors_affecting_both_debtors_control_and_list": arch_18,
    "19_handling_minor_credit_balances_in_debtors_ledger": arch_19,
    "20_financial_statement_disclosure_of_debtors_credit_balances": arch_20,
    "21_reconstructing_creditors_control_missing_opening_balance": arch_21,
    "22_reconstructing_creditors_control_missing_credit_purchases": arch_22,
    "23_reconstructing_creditors_control_missing_payments": arch_23,
    "24_creditors_list_extraction_from_subsidiary_ledger": arch_24,
    "25_reconciling_creditors_list_with_creditors_control_balance": arch_25,
}

SUBSKILLS_01_25: List[str] = list(BUILDERS_01_25.keys())

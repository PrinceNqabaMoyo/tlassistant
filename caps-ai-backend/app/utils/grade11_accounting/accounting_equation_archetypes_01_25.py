"""Grade 11 Accounting: The Accounting Equation — Archetypes 01 to 25.

Covers:
- Fundamental Concepts, Elements & Source Documents (01–10)
- Cash Transactions & Tabular Analysis A = O + L (11–20)
- Credit Transactions & Allowances A = O + L (21–25)

Grounded in curriculum_docs_auto/Accounting_Gr11/Term 1/01. The accounting equation.md.
Zero synthetic shims. Fully compliant with 6-pillar contract.
"""

from __future__ import annotations

import random
from typing import Any, Callable, Dict, List

from app.utils.grade11_accounting.accounting_equation_common import (
    BUSINESS_NAMES,
    build_accounting_equation_scales_svg,
    build_equity_expansion_cycle_svg,
    build_financial_elements_classification_wheel_svg,
    build_tabular_equation_analysis_grid_svg,
    finish,
    make_hints,
    md_table,
    money_options,
    pct_fmt,
    pick,
    rand_fmt,
    shuffle_options,
)


# =====================================================================
# 01–10: FUNDAMENTAL CONCEPTS, ELEMENTS & SOURCE DOCUMENTS
# =====================================================================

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


def arch_01(seed: int, **kw: Any) -> Dict[str, Any]:
    """01: Fundamental accounting equation variations (A = O + L, O = A - L, L = A - O)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    assets = r.randint(45, 95) * 10000
    liab = r.randint(12, 35) * 10000
    equity = assets - liab

    q = (
        f"**{biz}** ({partners}) compiles its trial balance at month-end. "
        f"Total Assets are calculated at {rand_fmt(assets)} and Total Liabilities at {rand_fmt(liab)}. "
        f"Using the fundamental accounting equation ($A = O + L$), calculate the **Owner's Equity (Net Worth)** of the business."
    )
    opts, ai = money_options(r, equity, [assets + liab, assets, liab + 50000])
    worked = (
        f"**The Fundamental Accounting Equation ($A = O + L$)**\n\n"
        f"- Basic Equation: $Assets = Owner's Equity + Liabilities$\n"
        f"- Transposed to solve for Equity: $Owner's Equity = Assets - Liabilities$\n"
        f"- Calculation: {rand_fmt(assets)} - {rand_fmt(liab)} = **{rand_fmt(equity)}**\n\n"
        f"Owner's Equity represents the owner's residual interest in the assets after deducting all liabilities."
    )
    h = make_hints(
        "Subtract what the business owes (Liabilities) from what it owns (Assets).",
        f"Evaluate Owner's Equity carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_accounting_equation_scales_svg(r, assets, equity, liab, biz)
    return finish("01_fundamental_equation_algebraic_variations", q, opts, ai, worked, h, d)


def arch_02(seed: int, **kw: Any) -> Dict[str, Any]:
    """02: Classification of financial elements into Non-Current/Current Assets, Equity, and Liabilities."""
    r = random.Random(seed)
    biz, _, city = pick(r, BUSINESS_NAMES)

    elements = [
        ("Delivery vehicle", "Non-Current Asset (Tangible Fixed Asset)"),
        ("Trading stock", "Current Asset (Working Capital)"),
        ("Creditors Control", "Current Liability (Trade Payable)"),
        ("Mortgage Loan (15-year facility)", "Non-Current Liability (Long-Term Borrowing)"),
        ("Capital", "Owner's Equity (Capital Contribution)"),
        ("Bank Overdraft", "Current Liability (Short-Term Credit)"),
    ]
    elem, correct_cls = pick(r, elements)

    q = (
        f"**{biz}** of {city} is classifying its ledger accounts into the basic financial statements categories. "
        f"Under which accounting element is **{elem}** correctly classified?"
    )
    all_classes = [
        "Non-Current Asset (Tangible Fixed Asset)",
        "Current Asset (Working Capital)",
        "Current Liability (Trade Payable)",
        "Non-Current Liability (Long-Term Borrowing)",
        "Owner's Equity (Capital Contribution)",
        "Current Liability (Short-Term Credit)",
    ]
    wrongs = [c for c in all_classes if c != correct_cls][:3]
    opts, ai = shuffle_options(r, correct_cls, wrongs)

    worked = (
        f"**Classification of Financial Statement Elements**\n\n"
        + md_table(
            ["Element", "Definition / Criteria", f"Example in {biz}"],
            [
                ["Non-Current Assets", "Resources held for use > 12 months (not for resale)", "Vehicles, Equipment, Land & Buildings"],
                ["Current Assets", "Cash or items convertible to cash within 12 months", "Stock, Debtors, Bank"],
                ["Owner's Equity", "Owner's net financial claim against the business", "Capital, Current Accounts, Profit"],
                ["Current Liabilities", "Obligations due and payable within 12 months", "Creditors, Bank Overdraft, Short-term loan"],
                ["Non-Current Liabilities", "Debts repayable after more than 12 months", "Mortgage Bond, Long-term Loan"],
            ],
        )
        + f"\n\n**{elem}** is classified as: **{correct_cls}**."
    )
    h = make_hints(
        "Is this item owned by the business, owed to third parties, or part of the owner's net investment?",
        f"Evaluate the timeframe (within 12 months vs longer than 12 months) for {elem}.",
        worked,
    )
    d = build_financial_elements_classification_wheel_svg(r)
    return finish("02_classification_of_financial_elements", q, opts, ai, worked, h, d)


def arch_03(seed: int, **kw: Any) -> Dict[str, Any]:
    """03: Source document identification: Cash transactions (Receipt, EFT, CRT, Deposit Slip)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    scenarios = [
        ("Direct electronic funds transfer (EFT) payment to a supplier", "Bank statement / EFT payment confirmation advice"),
        ("Cash received from daily till point sales to shoppers", "Cash register tape (CRT) / Till roll summary"),
        ("Rent payment received in cash from a tenant", "Duplicate receipt issued to the tenant"),
        ("Deposit of cash takings at the commercial bank branch", "Stamped deposit slip / Bank teller receipt"),
    ]
    scenario, correct_doc = pick(r, scenarios)

    q = (
        f"The internal auditor of **{biz}** is verifying source documents supporting cash entries. "
        f"Which source document provides authentic primary evidence for: **{scenario}**?"
    )
    all_docs = [
        "Bank statement / EFT payment confirmation advice",
        "Cash register tape (CRT) / Till roll summary",
        "Duplicate receipt issued to the tenant",
        "Stamped deposit slip / Bank teller receipt",
        "Duplicate tax invoice issued to a credit customer",
        "Debit note sent to a supplier for returned goods",
    ]
    wrongs = [d for d in all_docs if d != correct_doc][:3]
    opts, ai = shuffle_options(r, correct_doc, wrongs)

    worked = (
        f"**Source Document Mapping for Cash Transactions**\n\n"
        + md_table(
            ["Transaction", "Primary Source Document", "Subsidiary Journal"],
            [
                ["Cash received from tenant/debtor", "Duplicate Receipt", "Cash Receipts Journal (CRJ)"],
                ["Daily over-the-counter cash sales", "Cash Register Tape (CRT)", "Cash Receipts Journal (CRJ)"],
                ["EFT payment via online banking", "EFT Confirmation Advice / Bank Statement", "Cash Payments Journal (CPJ)"],
                ["Cash deposited at the bank", "Stamped Deposit Slip", "Internal Verification"],
            ],
        )
    )
    h = make_hints(
        "Every journal entry requires an original voucher or duplicate internal document.",
        f"Identify the document generated when {scenario.lower()} occurs.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, scenario, correct_doc, "CRJ/CPJ", "Bank", "Account", "+/-", "+/-", "0")
    return finish("03_source_document_identification_cash_transactions", q, opts, ai, worked, h, d)


def arch_04(seed: int, **kw: Any) -> Dict[str, Any]:
    """04: Source document identification: Credit & adjustment vouchers (Tax Invoice, Debit Note, Credit Note)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    scenarios = [
        ("Merchandise purchased on credit from a registered supplier", "Original Tax Invoice from supplier"),
        ("Merchandise sold on credit to an approved debtor", "Duplicate Tax Invoice issued by the business"),
        ("Damaged goods returned by a customer for allowance", "Duplicate Credit Note issued to debtor"),
        ("Defective goods returned by our business to a creditor", "Debit Note sent to creditor"),
        ("Owner withdrawing merchandise for personal use", "Journal Voucher (JV)"),
    ]
    scenario, correct_doc = pick(r, scenarios)

    q = (
        f"When recording transactions in the subsidiary journals of **{biz}**, the bookkeeper must cite "
        f"the authentic source document. Which source document authenticates: **{scenario}**?"
    )
    all_docs = [
        "Original Tax Invoice from supplier",
        "Duplicate Tax Invoice issued by the business",
        "Duplicate Credit Note issued to debtor",
        "Debit Note sent to creditor",
        "Journal Voucher (JV)",
        "Cash Register Tape (CRT)",
    ]
    wrongs = [d for d in all_docs if d != correct_doc][:3]
    opts, ai = shuffle_options(r, correct_doc, wrongs)

    worked = (
        f"**Source Document Mapping for Credit & Internal Transactions**\n\n"
        + md_table(
            ["Transaction Type", "Authentic Source Document", "Journal"],
            [
                ["Credit Purchases", "Original Tax Invoice", "Creditors Journal (CJ)"],
                ["Credit Sales", "Duplicate Tax Invoice", "Debtors Journal (DJ)"],
                ["Debtor Returns / Allowances", "Duplicate Credit Note", "Debtors Allowances Journal (DAJ)"],
                ["Returns to Supplier", "Debit Note", "Creditors Allowances Journal (CAJ)"],
                ["Drawings / Internal Adjustments", "Journal Voucher (JV)", "General Journal (GJ)"],
            ],
        )
    )
    h = make_hints(
        "Remember: Our business keeps duplicates of documents it issues, and originals of documents it receives.",
        f"Match {scenario} with its authentic document.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, scenario, correct_doc, "CJ/DJ/DAJ/GJ", "Account Dr", "Account Cr", "+/-", "+/-", "+/-")
    return finish("04_source_document_identification_credit_transactions", q, opts, ai, worked, h, d)


def arch_05(seed: int, **kw: Any) -> Dict[str, Any]:
    """05: Primary subsidiary journal determination based on transaction nature."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    txns = [
        ("Payment of municipal rates and electricity via online banking", "Cash Payments Journal (CPJ)"),
        ("Credit purchase of stationery from a supplier", "Creditors Journal (CJ)"),
        ("Sale of merchandise on 30-day account to a customer", "Debtors Journal (DJ)"),
        ("Price reduction granted to customer for damaged goods", "Debtors Allowances Journal (DAJ)"),
        ("Return of defective goods to a creditor", "Creditors Allowances Journal (CAJ)"),
        ("Year-end adjustment for annual depreciation on vehicles", "General Journal (GJ)"),
        ("Buying tea and milk for staff using the office cash tin", "Petty Cash Journal (PCJ)"),
        ("Receipt of monthly rent from tenant via direct deposit", "Cash Receipts Journal (CRJ)"),
    ]
    txn, correct_jrnl = pick(r, txns)

    q = (
        f"In which subsidiary journal must the accountant of **{biz}** record the following transaction:\n"
        f"**'{txn}'**?"
    )
    all_jrnls = [
        "Cash Receipts Journal (CRJ)", "Cash Payments Journal (CPJ)",
        "Debtors Journal (DJ)", "Debtors Allowances Journal (DAJ)",
        "Creditors Journal (CJ)", "Creditors Allowances Journal (CAJ)",
        "Petty Cash Journal (PCJ)", "General Journal (GJ)",
    ]
    wrongs = [j for j in all_jrnls if j != correct_jrnl][:3]
    opts, ai = shuffle_options(r, correct_jrnl, wrongs)

    worked = (
        f"**Subsidiary Journal Determination ({biz})**\n\n"
        f"- Transaction: '{txn}'\n"
        f"- Nature: Cash outflow, credit transaction, internal journal adjustment, or petty cash?\n"
        f"- **Correct Journal**: **{correct_jrnl}**.\n\n"
        f"Each subsidiary journal groups similar source documents to maintain orderly ledger posting."
    )
    h = make_hints(
        "Is this transaction cash in (CRJ), cash out (CPJ), on credit (DJ/CJ), an allowance (DAJ/CAJ), petty cash (PCJ), or a non-routine adjustment (GJ)?",
        f"Classify '{txn}'.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, txn, "Voucher", correct_jrnl[:3], "Dr Account", "Cr Account", "+/-", "+/-", "+/-")
    return finish("05_subsidiary_journal_determination_rules", q, opts, ai, worked, h, d)


def arch_06(seed: int, **kw: Any) -> Dict[str, Any]:
    """06: General Ledger debit and credit rules for Assets, Owner's Equity, and Liabilities."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)

    rules = [
        ("Assets", "Increase on DEBIT (+), Decrease on CREDIT (-)"),
        ("Owner's Equity (Capital & Income)", "Increase on CREDIT (+), Decrease on DEBIT (-)"),
        ("Owner's Equity (Drawings & Expenses)", "Increase on DEBIT (-) [reduces equity], Decrease on CREDIT (+)"),
        ("Liabilities", "Increase on CREDIT (+), Decrease on DEBIT (-)"),
    ]
    category, correct_rule = pick(r, rules)

    q = (
        f"Under the South African double-entry accounting framework used by **{biz}**, "
        f"which rule correctly governs debit and credit entries for **{category}**?"
    )
    wrongs = [
        "Increase on CREDIT (+), Decrease on DEBIT (-)",
        "Increase on DEBIT (+), Decrease on CREDIT (-)",
        "Entries are always made on the debit side regardless of increase or decrease",
    ]
    wrongs = [w for w in wrongs if w != correct_rule]
    if len(wrongs) < 3:
        wrongs.append("Debited when paid in cash, credited when acquired on credit")
    opts, ai = shuffle_options(r, correct_rule, wrongs[:3])

    worked = (
        f"**Double-Entry Debit and Credit Master Rules**\n\n"
        + md_table(
            ["Financial Element", "Debit Side Effect", "Credit Side Effect", "Normal Balance"],
            [
                ["Assets", "INCREASE (+)", "DECREASE (-)", "Debit Balance"],
                ["Liabilities", "DECREASE (-)", "INCREASE (+)", "Credit Balance"],
                ["Owner's Equity (Capital)", "DECREASE (-)", "INCREASE (+)", "Credit Balance"],
                ["Owner's Equity (Drawings)", "INCREASE (-) [reduces equity]", "DECREASE (+)", "Debit Balance"],
                ["Income (expands equity)", "DECREASE (-)", "INCREASE (+)", "Credit Balance"],
                ["Expenses (reduces equity)", "INCREASE (-) [reduces profit]", "DECREASE (+)", "Debit Balance"],
            ],
        )
    )
    h = make_hints(
        "Remember DEALER mnemonic: Dividends/Drawings, Expenses, Assets increase on Debit; Liabilities, Equity, Revenue increase on Credit.",
        f"State the rule for {category}.",
        worked,
    )
    d = build_financial_elements_classification_wheel_svg(r)
    return finish("06_general_ledger_debit_credit_rules", q, opts, ai, worked, h, d)


def arch_07(seed: int, **kw: Any) -> Dict[str, Any]:
    """07: Dual aspect concept: Every transaction affects at least two accounts preserving equilibrium."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(15, 45) * 1000

    q = (
        f"**{biz}** buys office equipment for {rand_fmt(amount)} cash. "
        f"Explain how the **dual aspect concept** ensures that the accounting equation ($A = O + L$) remains in equilibrium."
    )
    correct = (
        f"One asset (Equipment) increases by {rand_fmt(amount)} while another asset (Bank) decreases by {rand_fmt(amount)}, "
        f"resulting in a net change of R0 on Total Assets, leaving Equity and Liabilities unchanged."
    )
    wrongs = [
        f"Assets increase by {rand_fmt(amount)} and Owner's Equity increases by {rand_fmt(amount)} because equipment is capital.",
        f"Liabilities increase by {rand_fmt(amount)} because cash was removed from the commercial bank account.",
        f"The transaction creates an imbalance that must be corrected at year-end via the General Journal.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**The Dual Aspect Principle ($A = O + L$)**\n\n"
        f"- Transaction: Bought Equipment for {rand_fmt(amount)} cash.\n"
        f"- Double Entry: Debit Equipment (Asset +), Credit Bank (Asset -).\n"
        f"- **Equation Impact**:\n"
        f"  * Assets: +{rand_fmt(amount)} (Equipment) - {rand_fmt(amount)} (Bank) = **R0 net change**\n"
        f"  * Owner's Equity: **R0**\n"
        f"  * Liabilities: **R0**\n"
        f"- Conclusion: $A (0) = O (0) + L (0)$. Equilibrium is perfectly maintained."
    )
    h = make_hints(
        "Did total assets grow, shrink, or merely change form?",
        "An asset-swap transaction changes the composition of assets without changing the total.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Bought equipment for {rand_fmt(amount)} cash", "CRT / EFT", "CPJ", "Equipment", "Bank", "0", "0", "0")
    return finish("07_dual_aspect_concept_preserving_equilibrium", q, opts, ai, worked, h, d)


def arch_08(seed: int, **kw: Any) -> Dict[str, Any]:
    """08: Size-altering transactions vs asset-swap / liability-swap transactions."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(20, 60) * 1000

    q = (
        f"Which of the following transactions completed by **{biz}** results in a **change in the TOTAL VALUE of the accounting equation** ($A = O + L$), "
        f"rather than merely an asset-swap or liability-swap?"
    )
    correct = f"Partner contributes {rand_fmt(amount)} cash to expand the business capital."
    wrongs = [
        f"Purchased merchandise for {rand_fmt(amount)} cash from a supplier.",
        f"Received {rand_fmt(amount)} cash from a debtor in settlement of account.",
        f"Transferred {rand_fmt(amount)} from the current bank account into a 32-day notice deposit.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Size-Altering vs Swap Transactions**\n\n"
        + md_table(
            ["Transaction", "Impact on Elements", "Type of Transaction"],
            [
                ["Capital Contribution", "Assets (+), Equity (+)", "**Size Altering (Total A expands)**"],
                ["Cash purchase of stock", "Trading Stock (+), Bank (-)", "Asset Swap (Net change A = 0)"],
                ["Debtor pays account", "Bank (+), Debtors Control (-)", "Asset Swap (Net change A = 0)"],
                ["Transfer to Fixed Deposit", "Fixed Deposit (+), Bank (-)", "Asset Swap (Net change A = 0)"],
            ],
        )
    )
    h = make_hints(
        "Look for a transaction where new resources enter from outside, rather than exchanging one asset for another.",
        "Capital contributions and borrowings expand the balance sheet size.",
        worked,
    )
    d = build_accounting_equation_scales_svg(r, 600000, 450000, 150000, biz)
    return finish("08_size_altering_versus_swap_transactions", q, opts, ai, worked, h, d)


def arch_09(seed: int, **kw: Any) -> Dict[str, Any]:
    """09: Concept of Net Worth / Owner's Equity expansion (Capital + Profit - Drawings)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    open_cap = r.randint(25, 45) * 10000
    income = r.randint(40, 70) * 10000
    expenses = r.randint(25, 45) * 10000
    profit = income - expenses
    drawings = r.randint(6, 14) * 10000
    closing_eq = open_cap + profit - drawings

    q = (
        f"For the financial year, **{biz}** ({partners}) records:\n"
        f"- Capital on 1 March: {rand_fmt(open_cap)}\n"
        f"- Total Operating Income: {rand_fmt(income)}\n"
        f"- Total Operating Expenses: {rand_fmt(expenses)}\n"
        f"- Partner Drawings: {rand_fmt(drawings)}\n"
        f"Calculate the **Owner's Equity** at the end of the financial year."
    )
    opts, ai = money_options(r, closing_eq, [
        open_cap + profit,
        open_cap + income - expenses + drawings,
        closing_eq - 20000,
    ])
    worked = (
        f"**Owner's Equity Expansion Cycle**\n\n"
        f"- Net Profit = Total Income ({rand_fmt(income)}) - Total Expenses ({rand_fmt(expenses)}) = **{rand_fmt(profit)}**\n"
        f"- Closing Equity = Opening Capital ({rand_fmt(open_cap)}) + Net Profit ({rand_fmt(profit)}) - Drawings ({rand_fmt(drawings)})\n"
        f"- Calculation: {rand_fmt(open_cap)} + {rand_fmt(profit)} - {rand_fmt(drawings)} = **{rand_fmt(closing_eq)}**."
    )
    h = make_hints(
        "Profit increases equity; drawings reduce equity.",
        f"Evaluate Net Profit = {rand_fmt(income)} - {rand_fmt(expenses)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_equity_expansion_cycle_svg(r, open_cap, profit, drawings)
    return finish("09_owners_equity_net_worth_expansion_cycle", q, opts, ai, worked, h, d)


def arch_10(seed: int, **kw: Any) -> Dict[str, Any]:
    """10: Linking Profit (Income - Expenses) to Owner's Equity in A = O + L."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inc_amt = r.randint(8, 20) * 10000
    exp_amt = r.randint(4, 12) * 10000
    net_diff = inc_amt - exp_amt

    q = (
        f"During the month, **{biz}** generated {rand_fmt(inc_amt)} in cash sales and service revenue, "
        f"and paid {rand_fmt(exp_amt)} in operating expenses. Assuming no other transactions, "
        f"what is the exact impact of these operating activities on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets increase by {rand_fmt(net_diff)}, Owner's Equity increases by {rand_fmt(net_diff)}, Liabilities: 0."
    wrongs = [
        f"Assets increase by {rand_fmt(inc_amt)}, Owner's Equity increases by {rand_fmt(exp_amt)}, Liabilities: 0.",
        f"Assets decrease by {rand_fmt(net_diff)}, Liabilities increase by {rand_fmt(net_diff)}, Equity: 0.",
        f"Assets increase by {rand_fmt(inc_amt + exp_amt)}, Owner's Equity increases by {rand_fmt(inc_amt)}, Liabilities: {rand_fmt(exp_amt)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Operating Profit Flow through the Equation ($A = O + L$)**\n\n"
        f"- Cash Inflow (Revenue): Bank (Assets) +{rand_fmt(inc_amt)}, Income (Equity) +{rand_fmt(inc_amt)}\n"
        f"- Cash Outflow (Expenses): Bank (Assets) -{rand_fmt(exp_amt)}, Expense (Equity) -{rand_fmt(exp_amt)}\n"
        f"- **Net Effect**:\n"
        f"  * Assets (Bank): +{rand_fmt(inc_amt)} - {rand_fmt(exp_amt)} = **+{rand_fmt(net_diff)}**\n"
        f"  * Owner's Equity (Net Profit): +{rand_fmt(inc_amt)} - {rand_fmt(exp_amt)} = **+{rand_fmt(net_diff)}**\n"
        f"  * Liabilities: **0**\n\n"
        f"Equilibrium: $\\Delta A (+{rand_fmt(net_diff)}) = \\Delta O (+{rand_fmt(net_diff)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Net income expands Bank (Assets) and increases Owner's Equity by the profit earned.",
        f"Evaluate Net change = Revenue ({rand_fmt(inc_amt)}) - Expenses ({rand_fmt(exp_amt)}) carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, "Operating revenues minus operating expenses", "CRJ / CPJ", "Summary", "Bank", "Equity", f"+{rand_fmt(net_diff)}", f"+{rand_fmt(net_diff)}", "0")
    return finish("10_relationship_between_profit_and_equity_change", q, opts, ai, worked, h, d)


# =====================================================================
# 11–20: CASH TRANSACTIONS & TABULAR ANALYSIS (A = O + L)
# =====================================================================

def arch_11(seed: int, **kw: Any) -> Dict[str, Any]:
    """11: Capital contribution in cash: Bank (Asset +), Capital (Equity +)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(20, 50) * 10000

    q = (
        f"Partner S. Mokoena deposited {rand_fmt(amount)} directly into the business bank account of **{biz}** "
        f"as an additional capital contribution. "
        f"Which tabular analysis correctly represents this transaction in the accounting equation?"
    )
    correct = f"Doc: Receipt/Bank Statement | Journal: CRJ | Dr Bank | Cr Capital | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0"
    wrongs = [
        f"Doc: EFT / Cheque | Journal: CPJ | Dr Capital | Cr Bank | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
        f"Doc: Invoice | Journal: CJ | Dr Bank | Cr Creditors Control | Assets: +{rand_fmt(amount)} | Equity: 0 | Liab: +{rand_fmt(amount)}",
        f"Doc: Receipt | Journal: CRJ | Dr Drawings | Cr Bank | Assets: -{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Tabular Analysis: Cash Capital Contribution**\n\n"
        + md_table(
            ["Source Doc", "Journal", "Account Debited", "Account Credited", "Assets", "Equity", "Liabilities"],
            [["Receipt / Bank Stmt", "CRJ", "Bank", "Capital", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0"]],
        )
    )
    h = make_hints(
        "Money enters the bank account (Bank debited, Asset +); owner's investment increases (Capital credited, Equity +).",
        "Source document is a Receipt or Bank Statement recorded in the CRJ.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Capital contribution of {rand_fmt(amount)}", "Receipt", "CRJ", "Bank", "Capital", f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("11_capital_contribution_cash_tabular_analysis", q, opts, ai, worked, h, d)


def arch_12(seed: int, **kw: Any) -> Dict[str, Any]:
    """12: Cash purchase of trading stock: Bank (Asset -), Trading Stock (Asset +) -> Net A: 0."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(12, 35) * 1000

    q = (
        f"**{biz}** purchased merchandise for {rand_fmt(amount)} cash via EFT from a wholesaler. "
        f"What is the net effect of this transaction on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets: 0 net effect (+{rand_fmt(amount)} Stock, -{rand_fmt(amount)} Bank), Owner's Equity: 0, Liabilities: 0."
    wrongs = [
        f"Assets: -{rand_fmt(amount)}, Owner's Equity: -{rand_fmt(amount)}, Liabilities: 0.",
        f"Assets: +{rand_fmt(amount)}, Owner's Equity: 0, Liabilities: +{rand_fmt(amount)}.",
        f"Assets: -{rand_fmt(amount)}, Owner's Equity: 0, Liabilities: -{rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Cash Purchase of Merchandise**\n\n"
        f"- Source Document: Cash Invoice / EFT Advice\n"
        f"- Subsidiary Journal: Cash Payments Journal (CPJ)\n"
        f"- Account Debited: Trading Stock (Asset increases: +{rand_fmt(amount)})\n"
        f"- Account Credited: Bank (Asset decreases: -{rand_fmt(amount)})\n"
        f"- **Net Assets**: +{rand_fmt(amount)} - {rand_fmt(amount)} = **R0**\n"
        f"- **Owner's Equity**: **0** (purchasing inventory is not an expense; it is an asset swap)\n"
        f"- **Liabilities**: **0**."
    )
    h = make_hints(
        "Trading stock is an asset, not an expense at purchase.",
        "One asset increases (Trading Stock) while another decreases (Bank). Net change is zero.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Purchased trading stock for {rand_fmt(amount)} cash", "EFT", "CPJ", "Trading Stock", "Bank", "0", "0", "0")
    return finish("12_cash_purchase_merchandise_trading_stock_analysis", q, opts, ai, worked, h, d)


def arch_13(seed: int, **kw: Any) -> Dict[str, Any]:
    """13: Cash purchase of fixed assets: Bank (Asset -), Equipment (Asset +) -> Net A: 0."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(25, 75) * 1000

    q = (
        f"**{biz}** paid {rand_fmt(amount)} via EFT for a new industrial computer network (Equipment). "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Debit Equipment / Credit Bank | Assets: 0 (+{rand_fmt(amount)} Equipment, -{rand_fmt(amount)} Bank) | Equity: 0 | Liab: 0"
    wrongs = [
        f"Debit Bank / Credit Equipment | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
        f"Debit Equipment / Credit Creditors Control | Assets: +{rand_fmt(amount)} | Equity: 0 | Liab: +{rand_fmt(amount)}",
        f"Debit Expenses / Credit Bank | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Cash Purchase of Fixed Tangible Asset**\n\n"
        + md_table(
            ["Doc", "Journal", "Account Debited", "Account Credited", "Assets Effect", "Equity Effect", "Liab Effect"],
            [["EFT Advice", "CPJ", "Equipment", "Bank", f"0 (+{rand_fmt(amount)} / -{rand_fmt(amount)})", "0", "0"]],
        )
    )
    h = make_hints(
        "Capital expenditure transforms cash into equipment.",
        "Debit Equipment (Asset +); Credit Bank (Asset -).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Bought equipment for {rand_fmt(amount)} cash", "EFT", "CPJ", "Equipment", "Bank", "0", "0", "0")
    return finish("13_cash_purchase_fixed_tangible_asset_analysis", q, opts, ai, worked, h, d)


def arch_14(seed: int, **kw: Any) -> Dict[str, Any]:
    """14: Cash sales of trading stock: Dual effect (Selling price + Cost price)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    cost = r.randint(10, 25) * 1000
    markup = pick(r, [25, 50, 75, 100])
    selling = cost + (cost * markup // 100)
    profit = selling - cost

    q = (
        f"**{biz}** sold merchandise for **{rand_fmt(selling)} cash** (Cost of Sales was **{rand_fmt(cost)}**). "
        f"What is the combined net effect on the accounting equation elements ($A = O + L$)?"
    )
    correct = f"Assets increase by {rand_fmt(profit)} (+{rand_fmt(selling)} Bank, -{rand_fmt(cost)} Stock); Equity increases by {rand_fmt(profit)} (Profit); Liabilities: 0."
    wrongs = [
        f"Assets increase by {rand_fmt(selling)}; Equity increases by {rand_fmt(selling)}; Liabilities: 0.",
        f"Assets decrease by {rand_fmt(cost)}; Equity decreases by {rand_fmt(cost)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(selling + cost)}; Equity: 0; Liabilities: +{rand_fmt(profit)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Dual Effect of Cash Sales**\n\n"
        + md_table(
            ["Component", "Journal Entry", "Assets", "Owner's Equity", "Liabilities"],
            [
                ["1. Selling Price", "Dr Bank / Cr Sales (CRJ)", f"+{rand_fmt(selling)}", f"+{rand_fmt(selling)} (Income)", "0"],
                ["2. Cost Price", "Dr Cost of Sales / Cr Stock (CRJ)", f"-{rand_fmt(cost)}", f"-{rand_fmt(cost)} (Expense)", "0"],
                ["**Net Combined Effect**", "", f"**+{rand_fmt(profit)}**", f"**+{rand_fmt(profit)} (Gross Profit)**", "**0**"],
            ],
        )
    )
    h = make_hints(
        "Sales involve two transactions: receiving selling price cash, and releasing stock at cost.",
        f"Evaluate Net Asset change = +{rand_fmt(selling)} (Bank) - {rand_fmt(cost)} (Stock) carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Cash sales {rand_fmt(selling)} (Cost {rand_fmt(cost)})", "CRT", "CRJ", "Bank / Cost of Sales", "Sales / Stock", f"+{rand_fmt(profit)}", f"+{rand_fmt(profit)}", "0")
    return finish("14_cash_sales_dual_effect_selling_and_cost_price", q, opts, ai, worked, h, d)


def arch_15(seed: int, **kw: Any) -> Dict[str, Any]:
    """15: Payment of operating expenses: Bank (Asset -), Expense (Equity -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    expense_name = pick(r, ["Rent Expense", "Salaries & Wages", "Electricity and Water", "Telephone and Internet"])
    amount = r.randint(6, 25) * 1000

    q = (
        f"**{biz}** paid **{rand_fmt(amount)}** via EFT for **{expense_name}**. "
        f"How does this payment affect the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Bank); Owner's Equity decreases by {rand_fmt(amount)} (Expense reduces profit); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Operating Expense Payment ({expense_name})**\n\n"
        f"- Source Doc: EFT Payment Confirmation\n"
        f"- Subsidiary Journal: Cash Payments Journal (CPJ)\n"
        f"- Account Debited: {expense_name} (Expense reduces Owner's Equity: -{rand_fmt(amount)})\n"
        f"- Account Credited: Bank (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Equation Check: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Expenses reduce profit and therefore reduce Owner's Equity. Bank decreases.",
        f"Assets: -{rand_fmt(amount)}; Equity: -{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Paid {expense_name} {rand_fmt(amount)}", "EFT", "CPJ", expense_name, "Bank", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("15_payment_of_operating_expenses_tabular_analysis", q, opts, ai, worked, h, d)


def arch_16(seed: int, **kw: Any) -> Dict[str, Any]:
    """16: Receipt of operating income: Bank (Asset +), Income (Equity +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    inc_type = pick(r, ["Rent Income", "Commission Income", "Interest on Fixed Deposit"])
    amount = r.randint(5, 18) * 1000

    q = (
        f"**{biz}** received **{rand_fmt(amount)}** directly into its bank account for **{inc_type}**. "
        f"Which statement correctly reflects this transaction in the accounting equation?"
    )
    correct = f"Debit Bank / Credit {inc_type} | Assets: +{rand_fmt(amount)} | Owner's Equity: +{rand_fmt(amount)} | Liabilities: 0."
    wrongs = [
        f"Debit {inc_type} / Credit Bank | Assets: -{rand_fmt(amount)} | Owner's Equity: -{rand_fmt(amount)} | Liabilities: 0.",
        f"Debit Bank / Credit Debtors Control | Assets: 0 | Owner's Equity: +{rand_fmt(amount)} | Liabilities: 0.",
        f"Debit Bank / Credit Creditors Control | Assets: +{rand_fmt(amount)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Receipt of Operating Income ({inc_type})**\n\n"
        f"- Source Doc: Bank Statement / Duplicate Receipt\n"
        f"- Journal: Cash Receipts Journal (CRJ)\n"
        f"- Debit: Bank (Asset +{rand_fmt(amount)})\n"
        f"- Credit: {inc_type} (Income increases profit and Owner's Equity +{rand_fmt(amount)})\n"
        f"- Liabilities: 0."
    )
    h = make_hints(
        "Cash received increases Bank (Asset +); income increases profit and equity (Equity +).",
        f"Assets: +{rand_fmt(amount)}; Equity: +{rand_fmt(amount)}; Liabilities: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Received {inc_type} {rand_fmt(amount)}", "Bank Stmt", "CRJ", "Bank", inc_type, f"+{rand_fmt(amount)}", f"+{rand_fmt(amount)}", "0")
    return finish("16_receipt_of_operating_income_tabular_analysis", q, opts, ai, worked, h, d)


def arch_17(seed: int, **kw: Any) -> Dict[str, Any]:
    """17: Cash drawings by owner: Bank (Asset -), Drawings (Equity -)."""
    r = random.Random(seed)
    biz, partners, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(4, 15) * 1000

    q = (
        f"Partner L. Dlamini drew **{rand_fmt(amount)} cash** via EFT from **{biz}** for personal living expenses. "
        f"What is the effect on the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Bank); Owner's Equity decreases by {rand_fmt(amount)} (Drawings); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets: 0; Owner's Equity: 0; Liabilities: 0 (internal transfer).",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Cash Drawings by Partner / Owner**\n\n"
        f"- Source Doc: EFT Advice / Cheque Counterfoil\n"
        f"- Journal: Cash Payments Journal (CPJ)\n"
        f"- Debit: Drawings (Equity decreases: -{rand_fmt(amount)})\n"
        f"- Credit: Bank (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Equation: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (-{rand_fmt(amount)}) + \\Delta L (0)$."
    )
    h = make_hints(
        "Drawings are not a business expense, but they directly reduce Owner's Equity.",
        "Bank decreases (Asset -); Drawings decreases equity (Equity -).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Owner drew {rand_fmt(amount)} cash", "EFT", "CPJ", "Drawings", "Bank", f"-{rand_fmt(amount)}", f"-{rand_fmt(amount)}", "0")
    return finish("17_cash_drawings_by_owner_tabular_analysis", q, opts, ai, worked, h, d)


def arch_18(seed: int, **kw: Any) -> Dict[str, Any]:
    """18: Payment to a creditor via EFT: Bank (Asset -), Creditors Control (Liability -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, ["Apex Suppliers", "Coastal Fabrics", "Highveld Ltd", "Impala Hardware"])
    amount = r.randint(15, 45) * 1000

    q = (
        f"**{biz}** paid **{rand_fmt(amount)}** via EFT to **{supplier}** in full settlement of account. "
        f"How does this payment affect the accounting equation?"
    )
    correct = f"Assets decrease by {rand_fmt(amount)} (Bank); Liabilities decrease by {rand_fmt(amount)} (Creditors Control); Owner's Equity: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(amount)}; Owner's Equity decreases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(amount)}; Liabilities increase by {rand_fmt(amount)}; Equity: 0.",
        f"Assets: 0; Liabilities decrease by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Payment to Creditor ({supplier})**\n\n"
        f"- Source Doc: EFT confirmation / Receipt\n"
        f"- Journal: Cash Payments Journal (CPJ)\n"
        f"- Debit: Creditors Control (Liability decreases: -{rand_fmt(amount)})\n"
        f"- Credit: Bank (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Owner's Equity: 0 (settling a debt does not affect profit or equity)\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (0) + \\Delta L (-{rand_fmt(amount)})$."
    )
    h = make_hints(
        "Paying a creditor reduces the money in the bank and clears the debt owed.",
        f"Assets: -{rand_fmt(amount)}; Liabilities: -{rand_fmt(amount)}; Equity: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Paid creditor {supplier} {rand_fmt(amount)}", "EFT", "CPJ", "Creditors Control", "Bank", f"-{rand_fmt(amount)}", "0", f"-{rand_fmt(amount)}")
    return finish("18_payment_to_creditor_eft_tabular_analysis", q, opts, ai, worked, h, d)


def arch_19(seed: int, **kw: Any) -> Dict[str, Any]:
    """19: Receipt from a debtor in settlement of account: Bank (Asset +), Debtors Control (Asset -) -> Net A: 0."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["T. Sibiya", "P. Naidoo", "C. Meyer", "J. Van Rooyen"])
    amount = r.randint(8, 22) * 1000

    q = (
        f"**{biz}** received **{rand_fmt(amount)}** via electronic transfer from debtor **{customer}** in payment of their account. "
        f"What is the effect of this transaction on the accounting equation?"
    )
    correct = f"Assets: 0 net effect (+{rand_fmt(amount)} Bank, -{rand_fmt(amount)} Debtors Control); Owner's Equity: 0; Liabilities: 0."
    wrongs = [
        f"Assets increase by {rand_fmt(amount)}; Owner's Equity increases by {rand_fmt(amount)}; Liabilities: 0.",
        f"Assets decrease by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
        f"Assets increase by {rand_fmt(amount)}; Liabilities decrease by {rand_fmt(amount)}; Equity: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Receipt from Debtor ({customer})**\n\n"
        f"- Source Doc: Duplicate Receipt / Bank Statement\n"
        f"- Journal: Cash Receipts Journal (CRJ)\n"
        f"- Debit: Bank (Asset increases: +{rand_fmt(amount)})\n"
        f"- Credit: Debtors Control (Asset decreases: -{rand_fmt(amount)})\n"
        f"- **Net Assets**: +{rand_fmt(amount)} - {rand_fmt(amount)} = **R0**\n"
        f"- Owner's Equity: 0 (profit was already recognized when the sale took place)\n"
        f"- Liabilities: 0."
    )
    h = make_hints(
        "Collecting from a debtor replaces an account receivable with cash. Both are assets.",
        "Asset swap: Bank increases, Debtors Control decreases. Net change is zero.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Received {rand_fmt(amount)} from debtor {customer}", "Receipt", "CRJ", "Bank", "Debtors Control", "0", "0", "0")
    return finish("19_receipt_from_debtor_settlement_tabular_analysis", q, opts, ai, worked, h, d)


def arch_20(seed: int, **kw: Any) -> Dict[str, Any]:
    """20: Establishing and replenishing petty cash imprest: Bank (Asset -), Petty Cash (Asset +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    imprest = r.randint(2, 6) * 1000

    q = (
        f"**{biz}** established an imprest petty cash float of **{rand_fmt(imprest)}** by cashing an EFT voucher. "
        f"Which entry records this transaction in the accounting equation?"
    )
    correct = f"Doc: EFT / Cheque | Journal: CPJ | Dr Petty Cash | Cr Bank | Assets: 0 (+{rand_fmt(imprest)} / -{rand_fmt(imprest)}) | Equity: 0 | Liab: 0"
    wrongs = [
        f"Doc: Petty Cash Voucher | Journal: PCJ | Dr Expenses | Cr Petty Cash | Assets: -{rand_fmt(imprest)} | Equity: -{rand_fmt(imprest)} | Liab: 0",
        f"Doc: Receipt | Journal: CRJ | Dr Bank | Cr Capital | Assets: +{rand_fmt(imprest)} | Equity: +{rand_fmt(imprest)} | Liab: 0",
        f"Doc: Journal Voucher | Journal: GJ | Dr Petty Cash | Cr Creditors Control | Assets: +{rand_fmt(imprest)} | Equity: 0 | Liab: +{rand_fmt(imprest)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Establishing Petty Cash Float (Asset Swap)**\n\n"
        f"- Source Doc: EFT / Cheque Counterfoil\n"
        f"- Subsidiary Journal: Cash Payments Journal (CPJ)\n"
        f"- Debit: Petty Cash (Asset increases: +{rand_fmt(imprest)})\n"
        f"- Credit: Bank (Asset decreases: -{rand_fmt(imprest)})\n"
        f"- Net Assets: **0** (transferring cash from bank into cash box)\n"
        f"- Equity: 0; Liabilities: 0."
    )
    h = make_hints(
        "Both Bank and Petty Cash are current assets.",
        "Debit Petty Cash; Credit Bank. Net asset change is zero.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Established petty cash float of {rand_fmt(imprest)}", "EFT", "CPJ", "Petty Cash", "Bank", "0", "0", "0")
    return finish("20_establishing_petty_cash_imprest_analysis", q, opts, ai, worked, h, d)


# =====================================================================
# 21–25: CREDIT TRANSACTIONS & TABULAR ANALYSIS (A = O + L)
# =====================================================================

def arch_21(seed: int, **kw: Any) -> Dict[str, Any]:
    """21: Credit purchases of trading stock: Trading Stock (Asset +), Creditors Control (Liability +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, ["Apex Wholesalers", "Coastal Suppliers", "Highveld Ltd", "Rand Millers"])
    amount = r.randint(18, 55) * 1000

    q = (
        f"**{biz}** bought trading stock on credit for **{rand_fmt(amount)}** from **{supplier}**. "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Debit Trading Stock / Credit Creditors Control | Assets: +{rand_fmt(amount)} | Owner's Equity: 0 | Liabilities: +{rand_fmt(amount)}"
    wrongs = [
        f"Debit Purchases / Credit Bank | Assets: -{rand_fmt(amount)} | Owner's Equity: -{rand_fmt(amount)} | Liabilities: 0",
        f"Debit Creditors Control / Credit Trading Stock | Assets: -{rand_fmt(amount)} | Owner's Equity: 0 | Liabilities: -{rand_fmt(amount)}",
        f"Debit Trading Stock / Credit Capital | Assets: +{rand_fmt(amount)} | Owner's Equity: +{rand_fmt(amount)} | Liabilities: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Credit Purchase of Trading Stock ({supplier})**\n\n"
        f"- Source Doc: Original Tax Invoice\n"
        f"- Subsidiary Journal: Creditors Journal (CJ)\n"
        f"- Debit: Trading Stock (Asset increases: +{rand_fmt(amount)})\n"
        f"- Credit: Creditors Control (Liability increases: +{rand_fmt(amount)})\n"
        f"- Owner's Equity: 0\n"
        f"- Equilibrium: $\\Delta A (+{rand_fmt(amount)}) = \\Delta O (0) + \\Delta L (+{rand_fmt(amount)})$."
    )
    h = make_hints(
        "Buying on credit increases goods on hand (Assets +) and increases debt owed (Liabilities +).",
        f"Debit Trading Stock; Credit Creditors Control. Assets: +{rand_fmt(amount)}; Liabilities: +{rand_fmt(amount)}.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Credit purchase of stock {rand_fmt(amount)} from {supplier}", "Orig Invoice", "CJ", "Trading Stock", "Creditors Control", f"+{rand_fmt(amount)}", "0", f"+{rand_fmt(amount)}")
    return finish("21_credit_purchase_of_trading_stock_analysis", q, opts, ai, worked, h, d)


def arch_22(seed: int, **kw: Any) -> Dict[str, Any]:
    """22: Credit purchase of equipment or consumable stores: Equipment (Asset +), Creditors Control (Liability +)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    amount = r.randint(25, 80) * 1000

    q = (
        f"**{biz}** acquired new workshop equipment on credit for **{rand_fmt(amount)}** from a vendor. "
        f"How is this transaction recorded in the subsidiary journals and accounting equation?"
    )
    correct = f"Doc: Original Invoice | Journal: CJ | Dr Equipment | Cr Creditors Control | Assets: +{rand_fmt(amount)} | Equity: 0 | Liabilities: +{rand_fmt(amount)}"
    wrongs = [
        f"Doc: Duplicate Invoice | Journal: DJ | Dr Debtors Control | Cr Sales | Assets: +{rand_fmt(amount)} | Equity: +{rand_fmt(amount)} | Liab: 0",
        f"Doc: Cheque Counterfoil | Journal: CPJ | Dr Equipment | Cr Bank | Assets: 0 | Equity: 0 | Liab: 0",
        f"Doc: Original Invoice | Journal: CJ | Dr Creditors Control | Cr Equipment | Assets: -{rand_fmt(amount)} | Equity: 0 | Liab: -{rand_fmt(amount)}",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Credit Purchase of Fixed Asset (Equipment)**\n\n"
        + md_table(
            ["Source Doc", "Journal", "Account Debited", "Account Credited", "Assets", "Owner's Equity", "Liabilities"],
            [["Original Invoice", "CJ", "Equipment", "Creditors Control", f"+{rand_fmt(amount)}", "0", f"+{rand_fmt(amount)}"]],
        )
    )
    h = make_hints(
        "Equipment is an asset; acquiring it on credit creates a liability.",
        "Assets increase (+); Liabilities increase (+).",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Credit purchase of equipment {rand_fmt(amount)}", "Orig Invoice", "CJ", "Equipment", "Creditors Control", f"+{rand_fmt(amount)}", "0", f"+{rand_fmt(amount)}")
    return finish("22_credit_purchase_of_equipment_analysis", q, opts, ai, worked, h, d)


def arch_23(seed: int, **kw: Any) -> Dict[str, Any]:
    """23: Credit sales of trading stock to a debtor: dual effect (Selling price + Cost price)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["B. Khumalo", "N. Sithole", "S. Botha", "M. Cele"])
    cost = r.randint(12, 30) * 1000
    markup = pick(r, [25, 50, 75])
    selling = cost + (cost * markup // 100)
    profit = selling - cost

    q = (
        f"**{biz}** sold merchandise on credit to debtor **{customer}** for **{rand_fmt(selling)}** (Cost price: **{rand_fmt(cost)}**). "
        f"What is the net combined effect on the accounting equation elements?"
    )
    correct = f"Assets increase by {rand_fmt(profit)} (+{rand_fmt(selling)} Debtors, -{rand_fmt(cost)} Stock); Equity increases by {rand_fmt(profit)} (Profit); Liabilities: 0."
    wrongs = [
        f"Assets increase by {rand_fmt(selling)}; Equity increases by {rand_fmt(selling)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(selling)}; Liabilities increase by {rand_fmt(cost)}; Equity: +{rand_fmt(profit)}.",
        f"Assets: 0; Equity increases by {rand_fmt(profit)}; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Credit Sales Dual Entry (DJ)**\n\n"
        + md_table(
            ["Component", "Double Entry", "Assets", "Owner's Equity", "Liabilities"],
            [
                ["1. Selling Price", "Dr Debtors Control / Cr Sales", f"+{rand_fmt(selling)} (Debtor)", f"+{rand_fmt(selling)} (Sales Income)", "0"],
                ["2. Cost Price", "Dr Cost of Sales / Cr Trading Stock", f"-{rand_fmt(cost)} (Stock)", f"-{rand_fmt(cost)} (Expense)", "0"],
                ["**Net Combined Effect**", "", f"**+{rand_fmt(profit)}**", f"**+{rand_fmt(profit)} (Gross Profit)**", "**0**"],
            ],
        )
    )
    h = make_hints(
        "Credit sales record a debtor claim and simultaneously reduce trading inventory.",
        f"Evaluate Net Asset change = +{rand_fmt(selling)} (Debtors) - {rand_fmt(cost)} (Stock) carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Credit sales {rand_fmt(selling)} to {customer}", "Dup Invoice", "DJ", "Debtors Control / Cost of Sales", "Sales / Stock", f"+{rand_fmt(profit)}", f"+{rand_fmt(profit)}", "0")
    return finish("23_credit_sales_dual_effect_tabular_analysis", q, opts, ai, worked, h, d)


def arch_24(seed: int, **kw: Any) -> Dict[str, Any]:
    """24: Goods returned by debtor (allowance granted): dual effect (selling price reduction & stock return)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    customer = pick(r, ["Dlamini Stores", "Khumalo Cafe", "Pillay Traders"])
    selling = r.randint(4, 10) * 1000
    cost = selling * 100 // 150  # 50% markup
    loss = selling - cost

    q = (
        f"Debtor **{customer}** returned damaged merchandise to **{biz}**: selling price was **{rand_fmt(selling)}** "
        f"and the cost price was **{rand_fmt(cost)}**. Goods were returned to stock. "
        f"What is the net combined effect on the accounting equation elements?"
    )
    correct = f"Assets decrease by {rand_fmt(loss)} (-{rand_fmt(selling)} Debtors, +{rand_fmt(cost)} Stock); Equity decreases by {rand_fmt(loss)} (Reversed Profit); Liabilities: 0."
    wrongs = [
        f"Assets decrease by {rand_fmt(selling)}; Equity decreases by {rand_fmt(selling)}; Liabilities: 0.",
        f"Assets increase by {rand_fmt(cost)}; Equity increases by {rand_fmt(cost)}; Liabilities: 0.",
        f"Assets: 0; Equity: 0; Liabilities: 0.",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Goods Returned by Debtor (DAJ)**\n\n"
        + md_table(
            ["Component", "Double Entry", "Assets", "Owner's Equity", "Liabilities"],
            [
                ["1. Reversal of Selling Price", "Dr Debtors Allowances / Cr Debtors Control", f"-{rand_fmt(selling)}", f"-{rand_fmt(selling)} (Income reduced)", "0"],
                ["2. Restoring Goods to Stock", "Dr Trading Stock / Cr Cost of Sales", f"+{rand_fmt(cost)}", f"+{rand_fmt(cost)} (Expense reduced)", "0"],
                ["**Net Combined Effect**", "", f"**-{rand_fmt(loss)}**", f"**-{rand_fmt(loss)} (Profit reversed)**", "**0**"],
            ],
        )
    )
    h = make_hints(
        "Returns reverse the original sale: debtor balance falls, stock rises at cost, profit decreases.",
        f"Evaluate Net Asset effect = -{rand_fmt(selling)} + {rand_fmt(cost)} carefully and verify the Rand or percentage value.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Debtor returned goods {rand_fmt(selling)} (cost {rand_fmt(cost)})", "Credit Note", "DAJ", "Debtors Allowances / Stock", "Debtors / Cost of Sales", f"-{rand_fmt(loss)}", f"-{rand_fmt(loss)}", "0")
    return finish("24_debtor_returns_dual_effect_tabular_analysis", q, opts, ai, worked, h, d)


def arch_25(seed: int, **kw: Any) -> Dict[str, Any]:
    """25: Goods returned to creditor (debit note): Creditors Control (Liability -), Trading Stock (Asset -)."""
    r = random.Random(seed)
    biz, _, _ = pick(r, BUSINESS_NAMES)
    supplier = pick(r, ["Apex Ltd", "Coastal Wholesalers", "Highveld Suppliers"])
    amount = r.randint(4, 15) * 1000

    q = (
        f"**{biz}** returned defective merchandise costing **{rand_fmt(amount)}** to creditor **{supplier}**. "
        "Check how each transaction affects Assets, Owner's Equity, and Liabilities (A = OE + L) and verify debit/credit sides."
    )
    correct = f"Doc: Debit Note | Journal: CAJ | Dr Creditors Control | Cr Trading Stock | Assets: -{rand_fmt(amount)} | Equity: 0 | Liabilities: -{rand_fmt(amount)}"
    wrongs = [
        f"Doc: Credit Note | Journal: CJ | Dr Trading Stock | Cr Creditors Control | Assets: +{rand_fmt(amount)} | Equity: 0 | Liab: +{rand_fmt(amount)}",
        f"Doc: Debit Note | Journal: CAJ | Dr Trading Stock | Cr Creditors Control | Assets: -{rand_fmt(amount)} | Equity: -{rand_fmt(amount)} | Liab: 0",
        f"Doc: Invoice | Journal: CPJ | Dr Bank | Cr Trading Stock | Assets: 0 | Equity: 0 | Liab: 0",
    ]
    opts, ai = shuffle_options(r, correct, wrongs)

    worked = (
        f"**Goods Returned to Creditor ({supplier})**\n\n"
        f"- Source Doc: Debit Note\n"
        f"- Subsidiary Journal: Creditors Allowances Journal (CAJ)\n"
        f"- Debit: Creditors Control (Liability decreases: -{rand_fmt(amount)})\n"
        f"- Credit: Trading Stock (Asset decreases: -{rand_fmt(amount)})\n"
        f"- Owner's Equity: 0\n"
        f"- Equilibrium: $\\Delta A (-{rand_fmt(amount)}) = \\Delta O (0) + \\Delta L (-{rand_fmt(amount)})$."
    )
    h = make_hints(
        "Returning goods to a supplier reduces the stock on our shelves and reduces what we owe them.",
        f"Assets: -{rand_fmt(amount)}; Liabilities: -{rand_fmt(amount)}; Equity: 0.",
        worked,
    )
    d = build_tabular_equation_analysis_grid_svg(r, f"Returned defective stock {rand_fmt(amount)} to {supplier}", "Debit Note", "CAJ", "Creditors Control", "Trading Stock", f"-{rand_fmt(amount)}", "0", f"-{rand_fmt(amount)}")
    return finish("25_creditor_returns_debit_note_tabular_analysis", q, opts, ai, worked, h, d)


_FUNCS = [
    arch_01, arch_02, arch_03, arch_04, arch_05,
    arch_06, arch_07, arch_08, arch_09, arch_10,
    arch_11, arch_12, arch_13, arch_14, arch_15,
    arch_16, arch_17, arch_18, arch_19, arch_20,
    arch_21, arch_22, arch_23, arch_24, arch_25,
]

_KEYS = [
    "01_fundamental_equation_algebraic_variations",
    "02_classification_of_financial_elements",
    "03_source_document_identification_cash_transactions",
    "04_source_document_identification_credit_transactions",
    "05_subsidiary_journal_determination_rules",
    "06_general_ledger_debit_credit_rules",
    "07_dual_aspect_concept_preserving_equilibrium",
    "08_size_altering_versus_swap_transactions",
    "09_owners_equity_net_worth_expansion_cycle",
    "10_relationship_between_profit_and_equity_change",
    "11_capital_contribution_cash_tabular_analysis",
    "12_cash_purchase_merchandise_trading_stock_analysis",
    "13_cash_purchase_fixed_tangible_asset_analysis",
    "14_cash_sales_dual_effect_selling_and_cost_price",
    "15_payment_of_operating_expenses_tabular_analysis",
    "16_receipt_of_operating_income_tabular_analysis",
    "17_cash_drawings_by_owner_tabular_analysis",
    "18_payment_to_creditor_eft_tabular_analysis",
    "19_receipt_from_debtor_settlement_tabular_analysis",
    "20_establishing_petty_cash_imprest_analysis",
    "21_credit_purchase_of_trading_stock_analysis",
    "22_credit_purchase_of_equipment_analysis",
    "23_credit_sales_dual_effect_tabular_analysis",
    "24_debtor_returns_dual_effect_tabular_analysis",
    "25_creditor_returns_debit_note_tabular_analysis",
]

BUILDERS_01_25: Dict[str, Callable[..., Dict[str, Any]]] = dict(zip(_KEYS, _FUNCS))
SUBSKILLS_01_25: List[str] = list(_KEYS)
